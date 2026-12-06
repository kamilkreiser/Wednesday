//! OPUS-READ-PAIR-CODE probes P-2 and P-3 (added file; not product code). Each test prints what it
//! saw (`--nocapture`) and asserts only what the probe was named to establish.
use coagent_crypto::identity::DeviceIdentity;
use coagent_crypto::pairing::{Pairing, PairingRole, Progress};
use coagent_crypto::pake::{FirstContact, PairingContext, ShortCode};
use coagent_proto::bytes::{HexBytes, SessionId};
use coagent_proto::handshake::{Claims, PairingFrame, PairingKind, PakeSide};

fn claims(n: &str) -> Claims {
    Claims {
        display_name: n.into(),
        client: "probe".into(),
        adapters: vec![],
    }
}

fn ctx(pin: &str, np: u32) -> PairingContext {
    PairingContext {
        relay: format!("pin:{pin}"),
        mailbox: np.to_string(),
    }
}

fn inviter(code: &ShortCode, c: &PairingContext) -> (Pairing, Vec<PairingFrame>) {
    Pairing::start(
        PairingRole::Inviter,
        &DeviceIdentity::generate().unwrap(),
        &FirstContact::Code(code.clone()),
        c,
        claims("Mac owner name"),
        Some(SessionId([7; 32])),
    )
    .unwrap()
}

fn joiner(code: &ShortCode, c: &PairingContext) -> (Pairing, Vec<PairingFrame>) {
    Pairing::start(
        PairingRole::Joiner,
        &DeviceIdentity::generate().unwrap(),
        &FirstContact::Code(code.clone()),
        c,
        claims("PC owner name"),
        None,
    )
    .unwrap()
}

fn sends(p: Result<Progress, coagent_crypto::CryptoError>) -> Result<Vec<PairingFrame>, String> {
    match p {
        Ok(Progress::Send(v)) => Ok(v),
        Ok(Progress::Paired { send, .. }) => {
            let mut v = send;
            v.push(PairingFrame {
                v: 0,
                kind: PairingKind::Abort,
                side: None,
                bytes: HexBytes(b"PAIRED-MARK".to_vec()),
            });
            Ok(v)
        }
        Err(e) => Err(format!("{e:?}")),
    }
}

fn is_paired(v: &[PairingFrame]) -> bool {
    v.iter().any(|f| f.bytes.0 == b"PAIRED-MARK")
}

fn strip(v: Vec<PairingFrame>) -> Vec<PairingFrame> {
    v.into_iter()
        .filter(|f| f.bytes.0 != b"PAIRED-MARK")
        .collect()
}

/// Drive two pairings to the end, delivering every frame; returns a trace of each step.
fn run_pair(
    mut i: Pairing,
    i_first: Vec<PairingFrame>,
    mut j: Pairing,
    j_first: Vec<PairingFrame>,
) -> Vec<String> {
    let mut trace = vec![];
    let mut to_j = i_first;
    let mut to_i = j_first;
    for _round in 0..8 {
        if to_j.is_empty() && to_i.is_empty() {
            break;
        }
        let mut next_to_i = vec![];
        for f in to_j.drain(..) {
            match sends(j.handle(&f)) {
                Ok(v) => {
                    trace.push(format!(
                        "joiner <- {:?}: ok, sends {:?}{}",
                        f.kind,
                        v.iter().filter(|x| x.bytes.0 != b"PAIRED-MARK").map(|x| x.kind).collect::<Vec<_>>(),
                        if is_paired(&v) { " PAIRED" } else { "" }
                    ));
                    next_to_i.extend(strip(v));
                }
                Err(e) => trace.push(format!("joiner <- {:?}: ERROR {e}", f.kind)),
            }
        }
        let mut next_to_j = vec![];
        for f in to_i.drain(..) {
            match sends(i.handle(&f)) {
                Ok(v) => {
                    trace.push(format!(
                        "inviter <- {:?}: ok, sends {:?}{}",
                        f.kind,
                        v.iter().filter(|x| x.bytes.0 != b"PAIRED-MARK").map(|x| x.kind).collect::<Vec<_>>(),
                        if is_paired(&v) { " PAIRED" } else { "" }
                    ));
                    next_to_j.extend(strip(v));
                }
                Err(e) => trace.push(format!("inviter <- {:?}: ERROR {e}", f.kind)),
            }
        }
        to_i = next_to_i;
        to_j = next_to_j;
    }
    trace
}

const PIN_A: &str = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa";
const PIN_B: &str = "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb";

/// P-2 (A-13): a party WITHOUT the words in the inviter's seat (an impostor relay at the typed
/// address) gets the PC's Noise msg2 and its `Pairing::handle` accepts it: it decrypted the PC's
/// hello and verified the PC's device keys, before any proof of the words.
#[test]
fn p2a_codeless_inviter_reads_the_joiners_hello() {
    let real = ShortCode::generate(42).unwrap();
    let guess = ShortCode::generate(42).unwrap();
    let c = ctx(PIN_B, 42); // the PC binds the impostor's pin; the impostor uses the same text
    let (i, i1) = inviter(&guess, &c);
    let (j, j1) = joiner(&real, &c);
    let t = run_pair(i, i1, j, j1);
    for l in &t {
        println!("P-2a {l}");
    }
    assert!(
        t.iter().any(|l| l.starts_with("inviter <- Noise: ok, sends [Noise]")),
        "the codeless inviter accepted msg2 (hello decrypted and verified)"
    );
    assert!(t.iter().any(|l| l.starts_with("joiner <- Noise: ERROR")), "the PC fails at msg3");
    assert!(!t.iter().any(|l| l.contains("PAIRED")));
}

/// P-2 (A-27): Noise XXpsk3 with two different PSKs (a joiner-seat attacker without the words):
/// the responder's `read_message` of msg3 fails, but is the initiator's static key known to it?
#[test]
fn p2b_xxpsk3_msg3_static_before_psk() {
    let pattern = "Noise_XXpsk3_25519_ChaChaPoly_BLAKE2s";
    let b = || snow::Builder::new(pattern.parse().unwrap());
    let ik = b().generate_keypair().unwrap();
    let rk = b().generate_keypair().unwrap();
    let mut ini = b()
        .local_private_key(&ik.private)
        .unwrap()
        .psk(3, &[1u8; 32])
        .unwrap()
        .prologue(b"coagent-pairing-v1")
        .unwrap()
        .build_initiator()
        .unwrap();
    let mut res = b()
        .local_private_key(&rk.private)
        .unwrap()
        .psk(3, &[2u8; 32])
        .unwrap()
        .prologue(b"coagent-pairing-v1")
        .unwrap()
        .build_responder()
        .unwrap();
    let mut m = [0u8; 1024];
    let mut p = [0u8; 1024];
    let n = ini.write_message(&[], &mut m).unwrap();
    res.read_message(&m[..n], &mut p).unwrap();
    let n = res.write_message(b"joiner hello", &mut m).unwrap();
    let got = ini.read_message(&m[..n], &mut p).unwrap();
    println!("P-2b msg2 payload read by an initiator with ANOTHER psk: {:?}", String::from_utf8_lossy(&p[..got]));
    let n = ini.write_message(b"inviter hello", &mut m).unwrap();
    let r = res.read_message(&m[..n], &mut p);
    println!("P-2b responder read msg3 with another psk: {:?}", r.as_ref().map(|_| ()).map_err(|e| e.to_string()));
    let rs = res.get_remote_static().map(|s| s.to_vec());
    println!(
        "P-2b responder's remote static after the failed msg3: {} (initiator static {})",
        rs.as_ref().map(hex::encode).unwrap_or("none".into()),
        hex::encode(&ik.public)
    );
    assert!(r.is_err());
    assert_eq!(&p[..got], b"joiner hello");
}

/// P-3 (A-1, A-2): the right words, contexts that differ only in the pin (a relay that is not the
/// Mac's). And the positive control: same pin.
#[test]
fn p3a_pin_mismatch_fails_on_both_sides() {
    let code = ShortCode::generate(42).unwrap();
    let (i, i1) = inviter(&code, &ctx(PIN_A, 42));
    let (j, j1) = joiner(&code, &ctx(PIN_B, 42));
    let t = run_pair(i, i1, j, j1);
    for l in &t {
        println!("P-3a mismatch {l}");
    }
    assert!(!t.iter().any(|l| l.contains("PAIRED")));
    let (i, i1) = inviter(&code, &ctx(PIN_A, 42));
    let (j, j1) = joiner(&code, &ctx(PIN_A, 42));
    let t = run_pair(i, i1, j, j1);
    for l in &t {
        println!("P-3a control {l}");
    }
    assert_eq!(t.iter().filter(|l| l.contains("PAIRED")).count(), 2);
}

fn pake_frame(side: PakeSide, bytes: Vec<u8>) -> PairingFrame {
    PairingFrame {
        v: 1,
        kind: PairingKind::PakeMsg,
        side: Some(side),
        bytes: HexBytes(bytes),
    }
}

/// P-3 (A-18, A-29): reorder, doubles, reflection, side flip, odd elements.
#[test]
fn p3b_reorder_double_reflect() {
    let code = ShortCode::generate(42).unwrap();
    let c = ctx(PIN_A, 42);
    // (1) the inviter's pake delivered twice to the joiner.
    let (_i, i1) = inviter(&code, &c);
    let (mut j, _j1) = joiner(&code, &c);
    println!("P-3b (1) first pake A: {:?}", sends(j.handle(&i1[0])).map(|v| v.len()));
    println!("P-3b (1) same pake A again: {:?}", sends(j.handle(&i1[0])).map(|v| v.len()));
    println!("P-3b (1) joiner failed after: {}", j.is_failed());
    // (2) Noise msg1 before any pake.
    let (mut i, i1) = inviter(&code, &c);
    let (mut j, j1) = joiner(&code, &c);
    let msg1 = strip(sends(i.handle(&j1[0])).unwrap());
    let (mut j2, _) = joiner(&code, &c);
    println!("P-3b (2) Noise msg1 before pake: {:?}", sends(j2.handle(&msg1[0])).map(|v| v.len()));
    // (3) reflection: the inviter's own pake A back to it (side A) -> wrong side.
    let (mut i3, i3f) = inviter(&code, &c);
    println!("P-3b (3) own pake A reflected: {:?}", sends(i3.handle(&i3f[0])).map(|v| v.len()));
    // (4) reflection with the side flipped to B (the bytes are A's element).
    let (mut i4, i4f) = inviter(&code, &c);
    let flipped = pake_frame(PakeSide::B, i4f[0].bytes.0.clone());
    let r4 = sends(i4.handle(&flipped));
    println!("P-3b (4) own element as side B: {:?}", r4.as_ref().map(|v| v.iter().map(|f| f.kind).collect::<Vec<_>>()));
    // (5) odd SPAKE2 elements as side B: the identity point, all zero, a wrong length.
    let mut ident = i4f[0].bytes.0.clone();
    println!("P-3b pake message length {} first byte {:#x}", ident.len(), ident[0]);
    for (name, bytes) in [
        ("identity (y=1)", {
            let mut v = vec![ident[0] ^ 0x03]; // side byte of B ('B' = 0x42 vs 'A' = 0x41)
            let mut y = vec![0u8; 32];
            y[0] = 1;
            v.extend(y);
            v
        }),
        ("all zero", {
            let mut v = vec![ident[0] ^ 0x03];
            v.extend(vec![0u8; 32]);
            v
        }),
        ("short", vec![0x42, 1, 2, 3]),
    ] {
        let (mut ii, _) = inviter(&code, &c);
        let r = sends(ii.handle(&pake_frame(PakeSide::B, bytes)));
        println!("P-3b (5) {name}: {:?}", r.as_ref().map(|v| v.iter().map(|f| f.kind).collect::<Vec<_>>()));
    }
    ident.clear();
    // (6) a pake after msg1 on the inviter (two pakes from the joiner).
    let r6 = sends(i.handle(&j1[0]));
    println!("P-3b (6) second pake B to the inviter after msg1: {:?}", r6.map(|v| v.len()));
    // finish j normally to show it is untouched by the above
    let _ = sends(j.handle(&_i_dummy()));
}

fn _i_dummy() -> PairingFrame {
    PairingFrame {
        v: 1,
        kind: PairingKind::Abort,
        side: None,
        bytes: HexBytes(vec![]),
    }
}

/// P-3 (A-19): frames of pairing 1 replayed into pairing 2 with the SAME words and the SAME context
/// (a recycled nameplate on the same relay).
#[test]
fn p3c_replay_from_an_earlier_run() {
    let code = ShortCode::generate(42).unwrap();
    let c = ctx(PIN_A, 42);
    // Run 1, recording what the joiner sent.
    let (mut i1, i1f) = inviter(&code, &c);
    let (mut j1, j1f) = joiner(&code, &c);
    let mut joiner_sent = j1f.clone();
    let mut to_j = i1f;
    let mut to_i = j1f;
    for _ in 0..6 {
        let mut ni = vec![];
        for f in to_j.drain(..) {
            if let Ok(v) = sends(j1.handle(&f)) {
                let v = strip(v);
                joiner_sent.extend(v.clone());
                ni.extend(v);
            }
        }
        let mut nj = vec![];
        for f in to_i.drain(..) {
            if let Ok(v) = sends(i1.handle(&f)) {
                nj.extend(strip(v));
            }
        }
        to_i = ni;
        to_j = nj;
    }
    println!(
        "P-3c run 1 joiner frames: {:?}",
        joiner_sent.iter().map(|f| f.kind).collect::<Vec<_>>()
    );
    // Run 2: a fresh inviter with the same words and context gets run 1's joiner frames in order.
    let (mut i2, _i2f) = inviter(&code, &c);
    for f in &joiner_sent {
        let r = sends(i2.handle(f));
        println!(
            "P-3c run 2 inviter <- replayed {:?}: {:?}",
            f.kind,
            r.map(|v| v.iter().map(|x| x.kind).collect::<Vec<_>>())
        );
    }
    assert!(i2.is_failed());
}
