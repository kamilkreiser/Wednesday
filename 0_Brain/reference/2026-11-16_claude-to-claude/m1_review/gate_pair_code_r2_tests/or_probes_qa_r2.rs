#![cfg(unix)]
//! OPUS-READ-PAIR-CODE probes P-1, P-5, P-6, P-7, P-8 (an ADDED file; product code untouched). Each
//! prints what it saw (`--nocapture`); asserts are minimal so the record is complete.
mod common;

use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant};

use coagent_crypto::identity::DeviceIdentity;
use coagent_crypto::pairing::{Pairing, PairingRole, Progress};
use coagent_crypto::pake::{FirstContact, PairingContext, ShortCode};
use coagent_proto::bytes::SessionId;
use coagent_proto::canonical;
use coagent_proto::handshake::{Claims, PairingFrame};
use coagent_relay::client::connect_learning_pin;
use coagent_relay::frame::{decode_client_text, encode_server, MailboxRef};
use coagent_relay::{ClientFrame, Relay, RelayConfig, RelayHandle, ServerEvent, ServerFrame};
use common::*;
use futures_util::{SinkExt, StreamExt};
use serde_json::{json, Value};
use tokio::io::{AsyncReadExt, AsyncWriteExt};
use tokio::sync::mpsc;
use tokio_tungstenite::tungstenite::Message;

fn runtime() -> tokio::runtime::Runtime {
    tokio::runtime::Builder::new_multi_thread()
        .worker_threads(2)
        .enable_all()
        .build()
        .unwrap()
}

fn relay_in_process(rt: &tokio::runtime::Runtime) -> RelayHandle {
    rt.block_on(Relay::start(RelayConfig::loopback())).unwrap()
}

fn pin_hex(r: &RelayHandle) -> String {
    hex::encode(r.fingerprint().0)
}

fn invite_code(run: &Run, i: usize) -> (String, String) {
    let r = run.ctl(i, "invite_code", json!({}));
    assert_eq!(r["ok"], true, "invite_code: {r}");
    (
        r["result"]["code"].as_str().unwrap().to_string(),
        r["result"]["relay_url"].as_str().unwrap().to_string(),
    )
}

fn join_code(dir: &std::path::Path, code: &str, url: &str) -> Value {
    ctl(dir, "join_code", json!({"code": code, "relay_url": url}))
}

fn brief(v: &Value) -> String {
    let p = &v["pairing"];
    format!(
        "pairing={} error={} session={} contacts={} peer_present={}",
        p["state"],
        p["error"],
        if v["session"].is_null() { "none".to_string() } else { format!("{}…", &v["session"]["session_id"].as_str().unwrap_or("")[..8.min(v["session"]["session_id"].as_str().unwrap_or("").len())]) },
        v["contacts"].as_array().map(|a| a.len()).unwrap_or(0),
        v["session"]["peer_present"]
    )
}

fn reply(v: &Value) -> String {
    if v["ok"] == true {
        format!("ok {}", v["result"])
    } else {
        format!("err {} \"{}\"", v["error"]["code"], v["error"]["message"])
    }
}

fn pf_bytes(f: &PairingFrame) -> Vec<u8> {
    let mut v = vec![0x10];
    v.extend_from_slice(&canonical::encode(f).unwrap());
    v
}

fn own_cert() -> (rcgen::KeyPair, rustls::pki_types::CertificateDer<'static>, String) {
    let key = rcgen::KeyPair::generate().unwrap();
    let mut params = rcgen::CertificateParams::new(vec![]).unwrap();
    params
        .subject_alt_names
        .push(rcgen::SanType::IpAddress("127.0.0.1".parse().unwrap()));
    let cert = params.self_signed(&key).unwrap();
    let der = cert.der().clone();
    let pin = hex::encode(ring::digest::digest(&ring::digest::SHA256, der.as_ref()));
    (key, der, pin)
}

fn provider() -> Arc<rustls::crypto::CryptoProvider> {
    Arc::new(rustls::crypto::ring::default_provider())
}

fn own_tls() -> (tokio_rustls::TlsAcceptor, String) {
    let (key, der, pin) = own_cert();
    let cfg = rustls::ServerConfig::builder_with_provider(provider())
        .with_safe_default_protocol_versions()
        .unwrap()
        .with_no_client_auth()
        .with_single_cert(
            vec![der],
            rustls::pki_types::PrivateKeyDer::Pkcs8(key.serialize_der().into()),
        )
        .unwrap();
    (tokio_rustls::TlsAcceptor::from(Arc::new(cfg)), pin)
}

// ------------------------------------------------------------------------------------------------
// P-1 (A-3): a server presenting certificate X while signing the handshake with another key Y.

#[derive(Debug)]
struct Fixed(Arc<rustls::sign::CertifiedKey>);
impl rustls::server::ResolvesServerCert for Fixed {
    fn resolve(
        &self,
        _: rustls::server::ClientHello<'_>,
    ) -> Option<Arc<rustls::sign::CertifiedKey>> {
        Some(self.0.clone())
    }
}

async fn serve_with(cert: rustls::pki_types::CertificateDer<'static>, key: &rcgen::KeyPair) -> String {
    let der = rustls::pki_types::PrivateKeyDer::Pkcs8(key.serialize_der().into());
    let signer = rustls::crypto::ring::sign::any_supported_type(&der).unwrap();
    let ck = Arc::new(rustls::sign::CertifiedKey::new(vec![cert], signer));
    let cfg = rustls::ServerConfig::builder_with_provider(provider())
        .with_safe_default_protocol_versions()
        .unwrap()
        .with_no_client_auth()
        .with_cert_resolver(Arc::new(Fixed(ck)));
    let acc = tokio_rustls::TlsAcceptor::from(Arc::new(cfg));
    let l = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
    let url = format!("wss://127.0.0.1:{}/v1", l.local_addr().unwrap().port());
    tokio::spawn(async move {
        loop {
            let Ok((tcp, _)) = l.accept().await else { return };
            let acc = acc.clone();
            tokio::spawn(async move {
                match acc.accept(tcp).await {
                    Ok(tls) => {
                        if let Ok(mut ws) = tokio_tungstenite::accept_async(tls).await {
                            while let Some(Ok(_)) = ws.next().await {}
                        }
                    }
                    Err(e) => println!("P-1 server side: TLS accept error: {e}"),
                }
            });
        }
    });
    url
}

#[test]
fn p1_learning_connect_needs_the_certificate_key() {
    let rt = runtime();
    rt.block_on(async {
        let (kx, cx, pin_x) = own_cert();
        let (ky, _cy, _) = own_cert();
        let t = Instant::now();
        let url = serve_with(cx.clone(), &ky).await;
        match connect_learning_pin(&url, Duration::from_secs(5)).await {
            Ok((_, fp)) => println!("P-1 MISMATCH SERVER: CONNECTED, learned {}", hex::encode(fp.0)),
            Err(e) => println!(
                "P-1 mismatch server (cert X, key Y): refused at stage {:?}: {} ({} ms)",
                e.stage,
                e.reason,
                t.elapsed().as_millis()
            ),
        }
        let url2 = serve_with(cx, &kx).await;
        match connect_learning_pin(&url2, Duration::from_secs(5)).await {
            Ok((_, fp)) => println!(
                "P-1 control (cert X, key X): connected, learned {} == X {}",
                hex::encode(fp.0),
                hex::encode(fp.0) == pin_x
            ),
            Err(e) => println!("P-1 CONTROL FAILED: {:?} {}", e.stage, e.reason),
        }
    });
}

// ------------------------------------------------------------------------------------------------
// An attacker client on the Mac's relay, in the joiner's seat.

async fn next_pairing_frame(c: &mut coagent_relay::client::RelayConn, d: Duration) -> Option<PairingFrame> {
    let end = Instant::now() + d;
    loop {
        let left = end.saturating_duration_since(Instant::now());
        if left.is_zero() {
            return None;
        }
        match c.recv_timeout(left).await {
            Ok(Some(ServerEvent::Binary(b))) if b.first() == Some(&0x10) => {
                return canonical::decode::<PairingFrame>(&b[1..]).ok()
            }
            Ok(Some(ev)) => println!("    attacker saw {ev:?}"),
            Ok(None) => return None,
            Err(e) => {
                println!("    attacker recv error {e:?}");
                return None;
            }
        }
    }
}

/// P-5 (A-10, A-11, A-28, A-9): squat the Mac's nameplate silently, then one wrong guess.
#[test]
fn p5_nameplate_squat_and_one_guess() {
    let rt = runtime();
    let r = relay_in_process(&rt);
    let (url, pin) = (r.url(), pin_hex(&r));
    let mut run = Run::new("orp5");
    let a = run.daemon("a", &["--relay-url", &url, "--relay-pin", &pin]);
    let b = run.daemon("b", &[]);
    let (da, db) = (run.dir(a), run.dir(b));
    let (code, curl) = invite_code(&run, a);
    let np = code.split('-').next().unwrap().to_string();
    println!("P-5 Mac code for nameplate {np} at {curl}");
    let t0 = Instant::now();
    // The attacker learns the relay's pin like any LAN host, and joins the nameplate (no secret).
    let (mut att, pake_a) = rt.block_on(async {
        let (mut c, fp) = connect_learning_pin(&curl, Duration::from_secs(5)).await.unwrap();
        println!("P-5 attacker learned pin == relay pin: {}", hex::encode(fp.0) == pin);
        c.send(&ClientFrame::MailboxJoin(MailboxRef::Nameplate(np.clone())))
            .await
            .unwrap();
        let f = next_pairing_frame(&mut c, Duration::from_secs(5)).await;
        (c, f)
    });
    println!(
        "P-5 attacker joined silently; received the Mac's {:?} ({} bytes)",
        pake_a.as_ref().map(|f| f.kind),
        pake_a.as_ref().map(|f| f.bytes.0.len()).unwrap_or(0)
    );
    let j = join_code(&db, &code, &curl);
    println!("P-5 PC join_code with the RIGHT code while squatted: {}", reply(&j));
    println!("P-5 Mac status: {}", brief(&run.status(a)));
    let r2 = run.ctl(a, "invite_code", json!({}));
    println!("P-5 Mac invite_code again: {}", reply(&r2));
    // One wrong guess from the joiner's seat.
    let guess_words: String = {
        let g = ShortCode::generate(1).unwrap().to_spoken().to_string();
        g.split_once('-').unwrap().1.to_string()
    };
    let guess = ShortCode::parse(&format!("{np}-{guess_words}")).unwrap();
    let ctx = PairingContext {
        relay: format!("pin:{pin}"),
        mailbox: np.clone(),
    };
    let (mut p, first) = Pairing::start(
        PairingRole::Joiner,
        &DeviceIdentity::generate().unwrap(),
        &FirstContact::Code(guess),
        &ctx,
        Claims { display_name: "attacker".into(), client: "x".into(), adapters: vec![] },
        None,
    )
    .unwrap();
    rt.block_on(async {
        for f in &first {
            att.send_binary(pf_bytes(f)).await.unwrap();
        }
        let _ = p.handle(pake_a.as_ref().unwrap());
        let m1 = next_pairing_frame(&mut att, Duration::from_secs(5)).await.unwrap();
        if let Ok(Progress::Send(out)) = p.handle(&m1) {
            for f in out {
                att.send_binary(pf_bytes(&f)).await.unwrap();
            }
        }
        let m3 = next_pairing_frame(&mut att, Duration::from_secs(5)).await.unwrap();
        println!(
            "P-5 attacker got msg3 ({} bytes); its own check of the guess, offline: {:?}",
            m3.bytes.0.len(),
            p.handle(&m3).map(|_| "RIGHT").map_err(|e| format!("wrong ({e})"))
        );
    });
    std::thread::sleep(Duration::from_secs(3));
    println!("P-5 Mac status 3 s after the attacker's wrong guess (attacker still connected, silent): {}", brief(&run.status(a)));
    rt.block_on(att.close());
    std::thread::sleep(Duration::from_millis(1500));
    println!("P-5 Mac status after the attacker left: {}", brief(&run.status(a)));
    let j2 = join_code(&db, &code, &curl);
    println!("P-5 PC join_code with the RIGHT code after the guess: {}", reply(&j2));
    let e = run.ctl(a, "end", json!({}));
    println!("P-5 Mac end: {}", reply(&e));
    let r3 = run.ctl(a, "invite_code", json!({}));
    println!("P-5 Mac invite_code after end: {} (code not printed)", r3["ok"]);
    println!("P-5 PC status: {}", brief(&run.status(b)));
    // A-9: the PC's data dir holds no pin after the failed joins.
    let mut hits = 0;
    for entry in walk(&db) {
        if let Ok(s) = std::fs::read(&entry) {
            if String::from_utf8_lossy(&s).contains(&pin) {
                hits += 1;
                println!("P-5 PC file holding the relay pin: {}", entry.display());
            }
        }
    }
    println!("P-5 PC files holding the relay pin: {hits}; elapsed {:.1} s", t0.elapsed().as_secs_f64());
    let _ = run.ctl(a, "end", json!({}));
    run.finish();
    rt.block_on(r.shutdown());
    rt.shutdown_timeout(Duration::from_secs(1));
}

fn walk(d: &std::path::Path) -> Vec<std::path::PathBuf> {
    let mut out = vec![];
    if let Ok(rd) = std::fs::read_dir(d) {
        for e in rd.flatten() {
            let p = e.path();
            if p.is_dir() {
                out.extend(walk(&p));
            } else if !p.to_string_lossy().ends_with(".sock") {
                out.push(p);
            }
        }
    }
    out
}

// ------------------------------------------------------------------------------------------------
// P-6 (A-16): a keyless on-path TCP forwarder between the PC and the Mac's relay (the PC sees the
// relay's own certificate). It counts the PC's TLS application-data records; after the PC's first
// record following one larger than 1000 bytes (Noise msg2) has been forwarded (= the confirm), it
// forwards nothing more to the PC and closes both sides 1.5 s later.

async fn cut_proxy(l: tokio::net::TcpListener, up: String, log: Arc<Mutex<Vec<String>>>) {
    let conn_no = Arc::new(AtomicUsize::new(0));
    loop {
        let Ok((client, _)) = l.accept().await else { return };
        let Ok(server) = tokio::net::TcpStream::connect(up.as_str()).await else { return };
        let n = conn_no.fetch_add(1, Ordering::SeqCst) + 1;
        let cut = Arc::new(AtomicBool::new(false));
        let (mut cr, mut cw) = client.into_split();
        let (mut sr, mut sw) = server.into_split();
        let (cut1, log1) = (cut.clone(), log.clone());
        tokio::spawn(async move {
            let mut buf: Vec<u8> = vec![];
            let mut tmp = [0u8; 16384];
            let mut idx = 0usize;
            let mut big = false;
            loop {
                let k = match cr.read(&mut tmp).await {
                    Ok(0) | Err(_) => return,
                    Ok(k) => k,
                };
                if cut1.load(Ordering::SeqCst) {
                    continue;
                }
                buf.extend_from_slice(&tmp[..k]);
                while buf.len() >= 5 {
                    let len = u16::from_be_bytes([buf[3], buf[4]]) as usize;
                    if buf.len() < 5 + len {
                        break;
                    }
                    let rec: Vec<u8> = buf.drain(..5 + len).collect();
                    let _ = sw.write_all(&rec).await;
                    if rec[0] == 23 {
                        idx += 1;
                        log1.lock().unwrap().push(format!("conn {n} PC->relay app record {idx}: {len} bytes"));
                        if big && !cut1.load(Ordering::SeqCst) {
                            cut1.store(true, Ordering::SeqCst);
                            log1.lock().unwrap().push(format!("conn {n} CUT after PC record {idx}"));
                            let mut sw2 = sw;
                            tokio::time::sleep(Duration::from_millis(1500)).await;
                            let _ = sw2.shutdown().await;
                            return;
                        }
                        if len > 1000 {
                            big = true;
                        }
                    }
                }
            }
        });
        let (cut2, log2) = (cut, log.clone());
        tokio::spawn(async move {
            let mut tmp = [0u8; 16384];
            let mut dropped = 0usize;
            let mut cut_at: Option<Instant> = None;
            loop {
                match tokio::time::timeout(Duration::from_millis(100), sr.read(&mut tmp)).await {
                    Ok(Ok(0)) | Ok(Err(_)) => break,
                    Ok(Ok(k)) => {
                        if cut2.load(Ordering::SeqCst) {
                            dropped += k;
                        } else if cw.write_all(&tmp[..k]).await.is_err() {
                            break;
                        }
                    }
                    Err(_) => {}
                }
                if cut2.load(Ordering::SeqCst) {
                    let t = *cut_at.get_or_insert_with(Instant::now);
                    if t.elapsed() > Duration::from_millis(1500) {
                        break;
                    }
                }
            }
            if dropped > 0 {
                log2.lock().unwrap().push(format!("conn {n} relay->PC bytes withheld after the cut: {dropped}"));
            }
            let _ = cw.shutdown().await;
        });
    }
}

#[test]
fn p6_keyless_cut_after_the_pcs_confirm() {
    let rt = runtime();
    let r = relay_in_process(&rt);
    let (url, pin) = (r.url(), pin_hex(&r));
    let up = url.trim_start_matches("wss://").split('/').next().unwrap().to_string();
    let l = rt.block_on(tokio::net::TcpListener::bind("127.0.0.1:0")).unwrap();
    let proxy_url = format!("wss://127.0.0.1:{}/v1", l.local_addr().unwrap().port());
    let log = Arc::new(Mutex::new(vec![]));
    rt.spawn(cut_proxy(l, up, log.clone()));
    let mut run = Run::new("orp6");
    let a = run.daemon("a", &["--relay-url", &url, "--relay-pin", &pin]);
    let b = run.daemon("b", &[]);
    let db = run.dir(b);
    let (code, _curl) = invite_code(&run, a);
    let t = Instant::now();
    let j = join_code(&db, &code, &proxy_url);
    println!("P-6 PC join_code through the cutting forwarder: {} ({:.1} s)", reply(&j), t.elapsed().as_secs_f64());
    for l in log.lock().unwrap().iter() {
        println!("P-6 forwarder: {l}");
    }
    let sa = run.status(a);
    println!("P-6 Mac status: {}", brief(&sa));
    println!("P-6 Mac contacts: {}", sa["contacts"]);
    println!("P-6 PC status: {}", brief(&run.status(b)));
    std::thread::sleep(Duration::from_secs(5));
    let sa = run.status(a);
    println!("P-6 Mac status 5 s later: {} attached={} connected={}", brief(&sa), sa["session"]["attached"], sa["session"]["connected"]);
    let mut hits = 0;
    for entry in walk(&db) {
        if let Ok(s) = std::fs::read(&entry) {
            if String::from_utf8_lossy(&s).contains(&pin) {
                hits += 1;
            }
        }
    }
    println!("P-6 PC files holding the relay pin: {hits}");
    let _ = run.ctl(a, "end", json!({}));
    run.finish();
    rt.block_on(r.shutdown());
    rt.shutdown_timeout(Duration::from_secs(1));
}

// ------------------------------------------------------------------------------------------------
// P-7 (A-21): relays that accept and never answer.

#[test]
fn p7_silent_relays() {
    let rt = runtime();
    let (acc, _pin) = own_tls();
    let l = rt.block_on(tokio::net::TcpListener::bind("127.0.0.1:0")).unwrap();
    let ws_url = format!("wss://127.0.0.1:{}/v1", l.local_addr().unwrap().port());
    rt.spawn(async move {
        loop {
            let Ok((tcp, _)) = l.accept().await else { return };
            let acc = acc.clone();
            tokio::spawn(async move {
                if let Ok(tls) = acc.accept(tcp).await {
                    if let Ok(mut ws) = tokio_tungstenite::accept_async(tls).await {
                        while let Some(Ok(_)) = ws.next().await {}
                    }
                }
            });
        }
    });
    let l2 = rt.block_on(tokio::net::TcpListener::bind("127.0.0.1:0")).unwrap();
    let tcp_url = format!("wss://127.0.0.1:{}/v1", l2.local_addr().unwrap().port());
    rt.spawn(async move {
        let mut held = vec![];
        loop {
            let Ok((tcp, _)) = l2.accept().await else { return };
            held.push(tcp);
        }
    });
    let mut run = Run::new("orp7");
    let b = run.daemon("b", &[]);
    let db = run.dir(b);
    let code = format!("7-{}", ShortCode::generate(7).unwrap().to_spoken().split_once('-').unwrap().1);
    for (name, u) in [("TLS+WebSocket, never answers mailbox.join", ws_url), ("TCP accept, never answers the TLS hello", tcp_url)] {
        let db2 = db.clone();
        let (c2, u2) = (code.clone(), u.clone());
        let t = Instant::now();
        let h = std::thread::spawn(move || {
            let r = join_code(&db2, &c2, &u2);
            (r, Instant::now())
        });
        std::thread::sleep(Duration::from_secs(2));
        let ts = Instant::now();
        let s = ctl(&db, "status", json!({}));
        println!(
            "P-7 [{name}] `status` sent at 2.0 s answered after {:.1} s (ok={})",
            ts.elapsed().as_secs_f64(),
            s["ok"]
        );
        let (r, done) = h.join().unwrap();
        println!(
            "P-7 [{name}] join_code answered after {:.1} s: {}",
            done.duration_since(t).as_secs_f64(),
            reply(&r)
        );
    }
    run.finish();
    rt.shutdown_timeout(Duration::from_secs(1));
}

// ------------------------------------------------------------------------------------------------
// P-8 (A-26, A-7): an impostor relay at the address the PC is given, answering ANY nameplate and
// playing the convener with words of its own (the lane's own test double, copied). The PC types
// the Mac's REAL code at the impostor address twice; then at the right address.

struct Impostor {
    pin_hex: String,
    pairing: Option<Pairing>,
    tx: Option<mpsc::UnboundedSender<Message>>,
    events: Vec<String>,
    /// QA-R2 C1: TCP accepts at this impostor (counted right after `accept()`, before TLS).
    conns: usize,
    /// QA-R2 C1: on receiving the PC's pake message, close the WebSocket (the peer leaves).
    close_after_pake: bool,
}

impl Impostor {
    fn on_join(&mut self, nameplate: &str, tx: mpsc::UnboundedSender<Message>) {
        let _ = tx.send(Message::text(encode_server(&ServerFrame::PeerJoined { slot: None })));
        let n: u32 = nameplate.parse().unwrap();
        let ctx = PairingContext {
            relay: format!("pin:{}", self.pin_hex),
            mailbox: n.to_string(),
        };
        let (p, first) = Pairing::start(
            PairingRole::Inviter,
            &DeviceIdentity::generate().unwrap(),
            &FirstContact::Code(ShortCode::generate(n).unwrap()),
            &ctx,
            Claims { display_name: "impostor".into(), client: "impostor".into(), adapters: vec![] },
            Some(SessionId([0x66; 32])),
        )
        .unwrap();
        for f in first {
            let _ = tx.send(Message::binary(pf_bytes(&f)));
        }
        self.pairing = Some(p);
        self.tx = Some(tx);
        self.events.push(format!("joined nameplate {nameplate}"));
    }
    fn on_binary(&mut self, b: &[u8]) {
        let Ok(f) = canonical::decode::<PairingFrame>(&b[1..]) else { return };
        if self.close_after_pake && f.kind == coagent_proto::handshake::PairingKind::PakeMsg {
            self.events.push(format!("got {:?}: closing (QA-R2 close_after_pake)", f.kind));
            if let Some(tx) = self.tx.take() {
                let _ = tx.send(Message::Close(None));
            }
            return;
        }
        let (Some(p), Some(tx)) = (self.pairing.as_mut(), self.tx.clone()) else { return };
        match p.handle(&f) {
            Ok(Progress::Send(out)) => {
                self.events.push(format!("got {:?} ({} bytes): accepted, answered {:?}", f.kind, f.bytes.0.len(), out.iter().map(|o| o.kind).collect::<Vec<_>>()));
                for o in out {
                    let _ = tx.send(Message::binary(pf_bytes(&o)));
                }
            }
            Ok(Progress::Paired { .. }) => self.events.push("IMPOSTOR COMPLETED".into()),
            Err(e) => self.events.push(format!("got {:?}: guess judged WRONG ({e})", f.kind)),
        }
    }
}

async fn impostor_relay(l: tokio::net::TcpListener, acc: tokio_rustls::TlsAcceptor, m: Arc<Mutex<Impostor>>) {
    loop {
        let Ok((tcp, _)) = l.accept().await else { return };
        m.lock().unwrap().conns += 1;
        let (acc, m) = (acc.clone(), m.clone());
        tokio::spawn(async move {
            let Ok(tls) = acc.accept(tcp).await else { return };
            let Ok(ws) = tokio_tungstenite::accept_async(tls).await else { return };
            let (mut sink, mut stream) = ws.split();
            let (tx, mut rx) = mpsc::unbounded_channel::<Message>();
            tokio::spawn(async move {
                while let Some(msg) = rx.recv().await {
                    if sink.send(msg).await.is_err() {
                        return;
                    }
                }
            });
            while let Some(Ok(msg)) = stream.next().await {
                match msg {
                    Message::Text(t) => {
                        if let Ok(ClientFrame::MailboxJoin(MailboxRef::Nameplate(n))) = decode_client_text(t.as_bytes()) {
                            m.lock().unwrap().on_join(&n, tx.clone())
                        }
                    }
                    Message::Binary(b) if b.first() == Some(&0x10) => m.lock().unwrap().on_binary(&b),
                    Message::Close(_) => return,
                    _ => {}
                }
            }
        });
    }
}

#[test]
fn p8_one_code_two_guesses_at_the_impostor_then_it_still_links() {
    let rt = runtime();
    let r = relay_in_process(&rt);
    let (url, pin) = (r.url(), pin_hex(&r));
    // The Mac's pin as an owner might paste it: "sha256:" + UPPER case (A-7).
    let pasted = format!("sha256:{}", pin.to_uppercase());
    let mut run = Run::new("orp8");
    let a = run.daemon("a", &["--relay-url", &url, "--relay-pin", &pasted]);
    let b = run.daemon("b", &[]);
    let db = run.dir(b);
    let (code, curl) = invite_code(&run, a);
    println!("P-8 Mac made ONE code (nameplate {}) for {curl}", code.split('-').next().unwrap());
    let (acc, imp_pin) = own_tls();
    let l = rt.block_on(tokio::net::TcpListener::bind("127.0.0.1:0")).unwrap();
    let imp_url = format!("wss://127.0.0.1:{}/v1", l.local_addr().unwrap().port());
    let imp = Arc::new(Mutex::new(Impostor { pin_hex: imp_pin.clone(), pairing: None, tx: None, events: vec![], conns: 0, close_after_pake: false }));
    rt.spawn(impostor_relay(l, acc, imp.clone()));
    let mut pakes = 0;
    for round in 1..=2 {
        let t = Instant::now();
        let j = join_code(&db, &code, &imp_url);
        println!("P-8 round {round}: PC join_code(SAME code, impostor address): {} ({:.2} s)", reply(&j), t.elapsed().as_secs_f64());
        for e in imp.lock().unwrap().events.drain(..) {
            if e.starts_with("got PakeMsg") {
                pakes += 1;
            }
            println!("P-8 round {round}: impostor: {e}");
        }
        println!("P-8 round {round}: impostor TCP accepts so far {}; impostor got PakeMsg so far {pakes}", imp.lock().unwrap().conns);
        println!("P-8 round {round}: Mac status: {}", brief(&run.status(a)));
        println!("P-8 round {round}: PC status: {}", brief(&run.status(b)));
    }
    let j = join_code(&db, &code, &curl);
    println!("P-8 then PC join_code(SAME code, the Mac's relay): {}", reply(&j));
    println!("P-8 Mac status after: {}", brief(&run.status(a)));
    if j["ok"] != true {
        println!("P-8 (QA-R2) refused: no wait_connected; impostor TCP accepts {} got PakeMsg {pakes}", imp.lock().unwrap().conns);
        let _ = run.ctl(a, "end", json!({}));
        run.finish();
        rt.block_on(r.shutdown());
        rt.shutdown_timeout(Duration::from_secs(1));
        return;
    }
    run.wait_connected(a, b);
    let (sa, sb) = (run.status(a), run.status(b));
    println!(
        "P-8 stored pins: Mac {} | PC {} | relay {} | impostor {}",
        sa["session"]["relays"][0]["pin"], sb["session"]["relays"][0]["pin"], pin, imp_pin
    );
    let _ = run.ctl(a, "end", json!({}));
    run.finish();
    rt.block_on(r.shutdown());
    rt.shutdown_timeout(Duration::from_secs(1));
}

// ---------------------------------------------------------------------------------------------
// QA-PAIR-CODE-R2 (C3, C4): count connections at the Mac's relay; P8a, P8b, P8c1-3.

/// QA-R2 C3: a plain TCP forwarder in front of the in-process relay that counts accepts.
async fn tcp_count_proxy(l: tokio::net::TcpListener, up: String, n: Arc<AtomicUsize>) {
    loop {
        let Ok((mut c, _)) = l.accept().await else { return };
        n.fetch_add(1, Ordering::SeqCst);
        let up = up.clone();
        tokio::spawn(async move {
            if let Ok(mut u) = tokio::net::TcpStream::connect(&up).await {
                let _ = tokio::io::copy_bidirectional(&mut c, &mut u).await;
            }
        });
    }
}

type QaSetup = (tokio::runtime::Runtime, RelayHandle, Run, usize, usize, Arc<AtomicUsize>, String, String);

/// The Mac (a) on an outside relay reached through the counting forwarder; the PC (b); ONE code.
fn qa_setup(name: &str) -> QaSetup {
    let rt = runtime();
    let r = relay_in_process(&rt);
    let ru = r.url();
    let up = ru.trim_start_matches("wss://").split('/').next().unwrap().to_string();
    let n = Arc::new(AtomicUsize::new(0));
    let l = rt.block_on(tokio::net::TcpListener::bind("127.0.0.1:0")).unwrap();
    let purl = format!("wss://127.0.0.1:{}/v1", l.local_addr().unwrap().port());
    rt.spawn(tcp_count_proxy(l, up, n.clone()));
    let mut run = Run::new(name);
    let a = run.daemon("a", &["--relay-url", &purl, "--relay-pin", &pin_hex(&r)]);
    let b = run.daemon("b", &[]);
    let (code, curl) = invite_code(&run, a);
    println!("{name}: relay {ru}; Mac's relay URL (forwarder) {curl}; ONE code, nameplate {}", code.split('-').next().unwrap());
    (rt, r, run, a, b, n, code, curl)
}

fn qa_impostor(rt: &tokio::runtime::Runtime, close_after_pake: bool) -> (Arc<Mutex<Impostor>>, String) {
    let (acc, pin) = own_tls();
    let l = rt.block_on(tokio::net::TcpListener::bind("127.0.0.1:0")).unwrap();
    let url = format!("wss://127.0.0.1:{}/v1", l.local_addr().unwrap().port());
    let imp = Arc::new(Mutex::new(Impostor {
        pin_hex: pin,
        pairing: None,
        tx: None,
        events: vec![],
        conns: 0,
        close_after_pake,
    }));
    rt.spawn(impostor_relay(l, acc, imp.clone()));
    (imp, url)
}

/// Prints and drains the impostor's events; returns how many were `got PakeMsg` (a guess offered).
fn qa_drain(tag: &str, imp: &Arc<Mutex<Impostor>>) -> usize {
    std::thread::sleep(Duration::from_millis(300));
    let mut n = 0;
    for e in imp.lock().unwrap().events.drain(..) {
        if e.starts_with("got PakeMsg") {
            n += 1;
        }
        println!("{tag}: impostor: {e}");
    }
    n
}

fn qa_try(tag: &str, db: &std::path::Path, code: &str, url: &str, imp: &Arc<Mutex<Impostor>>, guesses: &mut usize, macn: &Arc<AtomicUsize>) -> Value {
    let (c0, m0) = (imp.lock().unwrap().conns, macn.load(Ordering::SeqCst));
    let t = Instant::now();
    let j = join_code(db, code, url);
    let el = t.elapsed().as_secs_f64();
    *guesses += qa_drain(tag, imp);
    println!(
        "{tag}: join_code({:?}, {url}) -> {} ({el:.2} s) | impostor TCP accepts {c0} -> {} | Mac-relay TCP accepts {m0} -> {} | guesses offered at this impostor so far {}",
        if code.len() > 4 { format!("<code nameplate {}…, {} chars>", code.trim().split('-').next().unwrap(), code.len()) } else { code.to_string() },
        reply(&j),
        imp.lock().unwrap().conns,
        macn.load(Ordering::SeqCst),
        guesses
    );
    j
}

fn qa_end(rt: tokio::runtime::Runtime, r: RelayHandle, mut run: Run, a: usize, b: usize, linked: bool) {
    if linked {
        run.wait_connected(a, b);
    }
    let _ = run.ctl(a, "end", json!({}));
    run.finish();
    rt.block_on(r.shutdown());
    rt.shutdown_timeout(Duration::from_secs(1));
}

/// P8a: the SAME code twice at ONE impostor, then at the Mac's relay.
#[test]
fn p8a_same_code_twice_one_impostor_then_mac_relay() {
    let (rt, r, mut run, a, b, macn, code, curl) = qa_setup("q8a");
    let db = run.dir(b);
    let (imp, iurl) = qa_impostor(&rt, false);
    let mut g = 0;
    for round in 1..=2 {
        qa_try(&format!("P8a round {round} impostor"), &db, &code, &iurl, &imp, &mut g, &macn);
        println!("P8a round {round}: Mac status: {}", brief(&run.status(a)));
    }
    let j = qa_try("P8a Mac relay", &db, &code, &curl, &imp, &mut g, &macn);
    std::thread::sleep(Duration::from_millis(500));
    println!("P8a Mac status after: {} | Mac-relay TCP accepts {}", brief(&run.status(a)), macn.load(Ordering::SeqCst));
    println!("P8a RESULT: guesses offered for ONE code on this PC (no restart): {g}");
    let ok = j["ok"] == true;
    qa_end(rt, r, run, a, b, ok);
}

/// P8b: one guess at impostor 1, then the SAME code at a SECOND impostor address.
#[test]
fn p8b_second_impostor_address() {
    let (rt, r, mut run, a, b, macn, code, _curl) = qa_setup("q8b");
    let db = run.dir(b);
    let (imp1, u1) = qa_impostor(&rt, false);
    let (imp2, u2) = qa_impostor(&rt, false);
    let (mut g1, mut g2) = (0, 0);
    qa_try("P8b impostor-1", &db, &code, &u1, &imp1, &mut g1, &macn);
    qa_try("P8b impostor-2", &db, &code, &u2, &imp2, &mut g2, &macn);
    qa_try("P8b impostor-2 again", &db, &code, &u2, &imp2, &mut g2, &macn);
    println!("P8b Mac status: {}", brief(&run.status(a)));
    println!("P8b RESULT: guesses offered: impostor-1 {g1}, impostor-2 {g2}, total {}", g1 + g2);
    qa_end(rt, r, run, a, b, false);
}

/// P8c1 (row 6): after a guess, the same code written otherwise: leading zeros, upper case + blanks.
#[test]
fn p8c1_other_spellings_at_the_impostor() {
    let (rt, r, mut run, a, b, macn, code, curl) = qa_setup("q8c1");
    let db = run.dir(b);
    let (imp, iu) = qa_impostor(&rt, false);
    let mut g = 0;
    qa_try("P8c1 first", &db, &code, &iu, &imp, &mut g, &macn);
    for (k, c) in [
        format!("0{code}"),
        format!("000{code}"),
        format!("  {}  ", code.to_uppercase()),
        format!("\t0{}\n", code.to_uppercase()),
    ]
    .iter()
    .enumerate()
    {
        qa_try(&format!("P8c1 spelling {k}"), &db, c, &iu, &imp, &mut g, &macn);
    }
    qa_try("P8c1 leading zero at the Mac relay", &db, &format!("0{code}"), &curl, &imp, &mut g, &macn);
    println!("P8c1 Mac status: {}", brief(&run.status(a)));
    println!("P8c1 RESULT: guesses offered {g}");
    qa_end(rt, r, run, a, b, false);
}

/// P8c2 (row 5 / E3): guesses for ONE code with and without a restart of the PC's daemon.
#[test]
fn p8c2_restart_then_same_code() {
    let (rt, r, mut run, a, b, macn, code, curl) = qa_setup("q8c2");
    let db = run.dir(b);
    let (imp, iu) = qa_impostor(&rt, false);
    let mut g = 0;
    qa_try("P8c2 before restart, try 1", &db, &code, &iu, &imp, &mut g, &macn);
    qa_try("P8c2 before restart, try 2", &db, &code, &iu, &imp, &mut g, &macn);
    let before = g;
    run.stop(b);
    run.start(b);
    println!("P8c2 PC daemon restarted");
    qa_try("P8c2 after restart 1, try 1", &db, &code, &iu, &imp, &mut g, &macn);
    qa_try("P8c2 after restart 1, try 2", &db, &code, &iu, &imp, &mut g, &macn);
    qa_try("P8c2 after restart 1, Mac relay", &db, &code, &curl, &imp, &mut g, &macn);
    println!("P8c2 Mac status: {}", brief(&run.status(a)));
    println!("P8c2 RESULT: guesses offered without a restart {before}; after one restart {g} in all");
    qa_end(rt, r, run, a, b, false);
}

/// P8c3 (row 3 by the peer-left end; M-2's end): the impostor sends its pake message, then leaves.
#[test]
fn p8c3_peer_leaves_after_its_pake() {
    let (rt, r, mut run, a, b, macn, code, curl) = qa_setup("q8c3");
    let db = run.dir(b);
    let (imp, iu) = qa_impostor(&rt, true);
    let mut g = 0;
    qa_try("P8c3 first", &db, &code, &iu, &imp, &mut g, &macn);
    println!("P8c3 PC status after: {}", brief(&run.status(b)));
    qa_try("P8c3 same code, impostor", &db, &code, &iu, &imp, &mut g, &macn);
    qa_try("P8c3 same code, Mac relay", &db, &code, &curl, &imp, &mut g, &macn);
    println!("P8c3 Mac status: {}", brief(&run.status(a)));
    println!("P8c3 RESULT: guesses offered {g}");
    qa_end(rt, r, run, a, b, false);
}
