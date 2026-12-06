#![cfg(unix)]
//! QA-PAIR-CODE checker's tools (NOT part of the product; lives only in the checker's copy Q/hp).
//! One test function, `qa_tool`, driven by environment variables:
//! * QA_MODE=fwd   : the forwarding double D. Listens on QA_LISTEN (e.g. 127.0.0.1:5000 or [::1]:5000)
//!   with its OWN self-signed certificate; for each WebSocket client opens one connection to the
//!   real relay with `connect_pinned(QA_UP_URL, QA_UP_PIN)` and forwards every message both ways
//!   unchanged. Records every TCP accept, TLS accept, WS accept and every message (direction,
//!   text|binary, size, first 64 bytes hex) as JSON lines to QA_REC.
//! * QA_MODE=probe : connect_pinned(QA_UP_URL, QA_UP_PIN), send `mailbox.join` by nameplate
//!   QA_NAMEPLATE, record every event to QA_REC, hold the connection until QA_STOP exists, then close.
//! * QA_MODE=reach : connect_pinned(QA_UP_URL, QA_UP_PIN) once; record ok/err to QA_REC.
//! In every mode: writes QA_READY (own pin, address) when listening/connected; stops when the file
//! QA_STOP exists.

use std::io::Write;
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant};

use coagent_relay::client::connect_pinned;
use coagent_relay::frame::{encode_server, MailboxRef};
use coagent_relay::{ClientFrame, Fingerprint, ServerEvent};
use futures_util::{SinkExt, StreamExt};
use tokio_tungstenite::tungstenite::Message;

type Rec = Arc<Mutex<std::fs::File>>;

fn rec(r: &Rec, v: serde_json::Value) {
    let mut f = r.lock().unwrap();
    let _ = writeln!(f, "{v}");
    let _ = f.flush();
}

fn head64(b: &[u8]) -> String {
    hex::encode(&b[..b.len().min(64)])
}

fn env(k: &str) -> String {
    std::env::var(k).unwrap_or_else(|_| panic!("{k} not set"))
}

fn pin_of(h: &str) -> Fingerprint {
    let h = h.trim().trim_start_matches("sha256:").replace(':', "").to_lowercase();
    let mut a = [0u8; 32];
    hex::decode_to_slice(&h, &mut a).expect("pin hex");
    Fingerprint(a)
}

fn own_tls() -> (tokio_rustls::TlsAcceptor, String) {
    let key = rcgen::KeyPair::generate().unwrap();
    let mut params = rcgen::CertificateParams::new(vec!["localhost".into()]).unwrap();
    params
        .subject_alt_names
        .push(rcgen::SanType::IpAddress("127.0.0.1".parse().unwrap()));
    let cert = params.self_signed(&key).unwrap();
    let der = cert.der().clone();
    let pin = hex::encode(ring::digest::digest(&ring::digest::SHA256, der.as_ref()));
    let cfg = rustls::ServerConfig::builder_with_provider(Arc::new(
        rustls::crypto::ring::default_provider(),
    ))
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

fn stop_path() -> std::path::PathBuf {
    std::path::PathBuf::from(env("QA_STOP"))
}

async fn wait_stop() {
    while !stop_path().exists() {
        tokio::time::sleep(Duration::from_millis(100)).await;
    }
}

async fn fwd(r: Rec) {
    let (acceptor, pin) = own_tls();
    let listen = env("QA_LISTEN");
    let up_url = env("QA_UP_URL");
    let up_pin = pin_of(&env("QA_UP_PIN"));
    let l = tokio::net::TcpListener::bind(listen.as_str()).await.expect("bind");
    let addr = l.local_addr().unwrap();
    std::fs::write(env("QA_READY"), format!("{pin} {addr}\n")).unwrap();
    rec(&r, serde_json::json!({"ev":"listening","addr":addr.to_string(),"pin":pin}));
    let t0 = Instant::now();
    let mut n = 0u32;
    loop {
        let acc = tokio::select! {
            a = l.accept() => a,
            _ = wait_stop() => return,
        };
        let Ok((tcp, peer)) = acc else { return };
        n += 1;
        let c = n;
        let (acceptor, up_url, r) = (acceptor.clone(), up_url.clone(), r.clone());
        rec(&r, serde_json::json!({"ev":"tcp_accept","conn":c,"peer":peer.to_string(),"t_ms":t0.elapsed().as_millis() as u64}));
        tokio::spawn(async move {
            let tls = match acceptor.accept(tcp).await {
                Ok(t) => t,
                Err(e) => {
                    rec(&r, serde_json::json!({"ev":"tls_fail","conn":c,"why":e.to_string()}));
                    return;
                }
            };
            {
                let (_, sc) = tls.get_ref();
                rec(&r, serde_json::json!({"ev":"tls_accept","conn":c,"sni":sc.server_name()}));
            }
            let ws = match tokio_tungstenite::accept_async(tls).await {
                Ok(w) => w,
                Err(e) => {
                    rec(&r, serde_json::json!({"ev":"ws_fail","conn":c,"why":e.to_string()}));
                    return;
                }
            };
            rec(&r, serde_json::json!({"ev":"ws_accept","conn":c}));
            let mut up = match connect_pinned(&up_url, up_pin, Duration::from_secs(5)).await {
                Ok(u) => u,
                Err(e) => {
                    rec(&r, serde_json::json!({"ev":"up_fail","conn":c,"why":e.to_string()}));
                    return;
                }
            };
            rec(&r, serde_json::json!({"ev":"up_ok","conn":c}));
            let (mut sink, mut stream) = ws.split();
            loop {
                tokio::select! {
                    m = stream.next() => match m {
                        Some(Ok(Message::Text(t))) => {
                            rec(&r, serde_json::json!({"ev":"msg","conn":c,"dir":"up","kind":"text","size":t.len(),"head":head64(t.as_bytes()),"text":t.as_str()}));
                            if up.send_raw_text(t.as_str()).await.is_err() { rec(&r, serde_json::json!({"ev":"up_send_fail","conn":c})); return; }
                        }
                        Some(Ok(Message::Binary(b))) => {
                            rec(&r, serde_json::json!({"ev":"msg","conn":c,"dir":"up","kind":"binary","size":b.len(),"head":head64(&b),"all":hex::encode(&b)}));
                            if up.send_binary(b.to_vec()).await.is_err() { rec(&r, serde_json::json!({"ev":"up_send_fail","conn":c})); return; }
                        }
                        Some(Ok(other)) => {
                            rec(&r, serde_json::json!({"ev":"msg_other","conn":c,"dir":"up","what":format!("{other:?}").chars().take(60).collect::<String>()}));
                        }
                        x => { rec(&r, serde_json::json!({"ev":"client_closed","conn":c,"how":format!("{x:?}").chars().take(80).collect::<String>()})); up.close().await; return; }
                    },
                    e = up.recv() => match e {
                        Ok(ServerEvent::Control(f)) => {
                            let t = encode_server(&f);
                            rec(&r, serde_json::json!({"ev":"msg","conn":c,"dir":"down","kind":"text","size":t.len(),"head":head64(t.as_bytes()),"text":t}));
                            if sink.send(Message::text(t)).await.is_err() { return; }
                        }
                        Ok(ServerEvent::Binary(b)) => {
                            rec(&r, serde_json::json!({"ev":"msg","conn":c,"dir":"down","kind":"binary","size":b.len(),"head":head64(&b),"all":hex::encode(&b)}));
                            if sink.send(Message::binary(b)).await.is_err() { return; }
                        }
                        x => { rec(&r, serde_json::json!({"ev":"up_closed","conn":c,"how":format!("{x:?}").chars().take(80).collect::<String>()})); let _ = sink.close().await; return; }
                    },
                }
            }
        });
    }
}

async fn probe(r: Rec) {
    let up_url = env("QA_UP_URL");
    let up_pin = pin_of(&env("QA_UP_PIN"));
    let n = env("QA_NAMEPLATE");
    let mut up = match connect_pinned(&up_url, up_pin, Duration::from_secs(5)).await {
        Ok(u) => u,
        Err(e) => {
            rec(&r, serde_json::json!({"ev":"up_fail","why":e.to_string()}));
            std::fs::write(env("QA_READY"), "fail\n").unwrap();
            return;
        }
    };
    up.send(&ClientFrame::MailboxJoin(MailboxRef::Nameplate(n.clone())))
        .await
        .unwrap();
    rec(&r, serde_json::json!({"ev":"sent_join","nameplate":n}));
    std::fs::write(env("QA_READY"), "joined\n").unwrap();
    loop {
        tokio::select! {
            e = up.recv() => match e {
                Ok(ServerEvent::Control(f)) => rec(&r, serde_json::json!({"ev":"down","text":encode_server(&f)})),
                Ok(ServerEvent::Binary(b)) => rec(&r, serde_json::json!({"ev":"down_bin","size":b.len(),"head":head64(&b)})),
                x => { rec(&r, serde_json::json!({"ev":"closed","how":format!("{x:?}").chars().take(80).collect::<String>()})); break; }
            },
            _ = wait_stop() => break,
        }
    }
    up.close().await;
    rec(&r, serde_json::json!({"ev":"probe_closed"}));
}

async fn reach(r: Rec) {
    let up_url = env("QA_UP_URL");
    let up_pin = pin_of(&env("QA_UP_PIN"));
    match connect_pinned(&up_url, up_pin, Duration::from_secs(5)).await {
        Ok(mut u) => {
            rec(&r, serde_json::json!({"ev":"reach_ok"}));
            u.close().await;
        }
        Err(e) => rec(&r, serde_json::json!({"ev":"reach_fail","why":e.to_string(),"pin_mismatch":e.pin_mismatch})),
    }
    std::fs::write(env("QA_READY"), "done\n").unwrap();
}

#[test]
fn qa_tool() {
    let Ok(mode) = std::env::var("QA_MODE") else {
        return; // not driven: nothing to do (so a plain `cargo test` of this copy stays inert)
    };
    let f = std::fs::OpenOptions::new()
        .create(true)
        .append(true)
        .open(env("QA_REC"))
        .unwrap();
    let r: Rec = Arc::new(Mutex::new(f));
    let rt = tokio::runtime::Builder::new_multi_thread()
        .worker_threads(2)
        .enable_all()
        .build()
        .unwrap();
    match mode.as_str() {
        "fwd" => rt.block_on(fwd(r)),
        "probe" => rt.block_on(probe(r)),
        "reach" => rt.block_on(reach(r)),
        m => panic!("unknown QA_MODE {m}"),
    }
    rt.shutdown_timeout(Duration::from_secs(1));
}
