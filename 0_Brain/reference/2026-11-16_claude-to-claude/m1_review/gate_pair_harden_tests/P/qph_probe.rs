//! QA-PAIR-HARDEN probe (check seat scratch; never committed). Compiled inside coagent-crypto's
//! unit-test binary by one appended `#[path]` line, byte-identical at D and at H. Prints one
//! `QPH|...` line per observation; the two trees' outputs are compared by program.

use coagent_proto::bytes::{HexBytes, SessionId};
use coagent_proto::handshake::{Claims, PairingFrame, PairingKind, PakeSide};
use coagent_proto::PROTO_VERSION;
use curve25519_dalek::constants::EIGHT_TORSION;
use curve25519_dalek::edwards::{CompressedEdwardsY, EdwardsPoint};

use crate::identity::DeviceIdentity;
use crate::pairing::{abort_frame, Pairing, PairingRole, Progress};
use crate::pake::{pake_finish, pake_start, FirstContact, LinkSecret, PairingContext, ShortCode};

const SIDE_A: u8 = 0x41;
const SIDE_B: u8 = 0x42;

fn ctx() -> PairingContext {
    PairingContext {
        relay: "pin:qph".into(),
        mailbox: "qph-1".into(),
    }
}
fn ctx2() -> PairingContext {
    PairingContext {
        relay: "pin:qph".into(),
        mailbox: "qph-2".into(),
    }
}
fn claims() -> Claims {
    Claims {
        display_name: "qph".into(),
        client: "qph".into(),
        adapters: vec![],
    }
}
fn hex(b: &[u8]) -> String {
    b.iter().map(|x| format!("{x:02x}")).collect()
}

/// p + k (k in 0..=18), little-endian, top bit clear.
fn p_plus(k: u8) -> [u8; 32] {
    let mut b = [0xffu8; 32];
    b[0] = 0xed + k; // 0xed + 18 = 0xff: no carry for k <= 18
    b[31] = 0x7f;
    b
}
fn small_y(k: u8) -> [u8; 32] {
    let mut b = [0u8; 32];
    b[0] = k;
    b
}
fn with_sign(mut b: [u8; 32]) -> [u8; 32] {
    b[31] |= 0x80;
    b
}

/// Classify an encoding: decompresses? small-order? canonical?
fn class(b: &[u8; 32]) -> String {
    match CompressedEdwardsY(*b).decompress() {
        None => "nodecode".into(),
        Some(p) => format!(
            "decodes so={} canon={}",
            p.is_small_order(),
            p.compress().to_bytes() == *b
        ),
    }
}

/// `pake_finish` on side `inviter` with `msg`.
fn fin(inviter: bool, code: &ShortCode, msg: &[u8]) -> String {
    let (st, _) = pake_start(inviter, code, &ctx()).unwrap();
    match pake_finish(st, msg) {
        Ok(_) => "Ok".into(),
        Err(e) => format!("Err({e:?})"),
    }
}
fn peer_msg(inviter: bool, element: &[u8; 32]) -> Vec<u8> {
    let mut m = vec![if inviter { SIDE_B } else { SIDE_A }];
    m.extend_from_slice(element);
    m
}

/// Every encoding this probe feeds as a peer element, with a label.
fn elements() -> Vec<(String, [u8; 32])> {
    let mut v = Vec::new();
    for (n, t) in EIGHT_TORSION.iter().enumerate() {
        let c = t.compress().to_bytes();
        v.push((format!("torsion{n}"), c));
        v.push((format!("torsion{n}_signflip"), {
            let mut b = c;
            b[31] ^= 0x80;
            b
        }));
    }
    for k in 0..=18u8 {
        v.push((format!("p+{k}_s0"), p_plus(k)));
        v.push((format!("p+{k}_s1"), with_sign(p_plus(k))));
        v.push((format!("y{k}_s0"), small_y(k)));
        v.push((format!("y{k}_s1"), with_sign(small_y(k))));
    }
    v
}

fn print_frames(send: &[PairingFrame]) -> String {
    let k: Vec<String> = send
        .iter()
        .map(|f| format!("{:?}/{}", f.kind, f.bytes.0.len()))
        .collect();
    format!("[{}]", k.join(","))
}
fn outcome(r: &Result<Progress, crate::CryptoError>) -> String {
    match r {
        Ok(Progress::Send(f)) => format!("Send{}", print_frames(f)),
        Ok(Progress::Paired { send, .. }) => format!("Paired{}", print_frames(send)),
        Err(e) => format!("Err({e:?})"),
    }
}

fn start(role: PairingRole, id: &DeviceIdentity, fc: &FirstContact, c: &PairingContext) -> (Pairing, Vec<PairingFrame>) {
    Pairing::start(
        role,
        id,
        fc,
        c,
        claims(),
        if role == PairingRole::Inviter { Some(SessionId([5; 32])) } else { None },
    )
    .unwrap()
}

#[test]
fn qph_1_element_space_on_both_sides() {
    let code = ShortCode::generate(1).unwrap();
    for (name, b) in elements() {
        for inviter in [true, false] {
            println!(
                "QPH|elem|{name}|{}|{}|inv={inviter}|{}",
                hex(&b),
                class(&b),
                fin(inviter, &code, &peer_msg(inviter, &b))
            );
        }
    }
}

#[test]
fn qph_2_mixed_order_and_keys() {
    let code = ShortCode::generate(2).unwrap();
    for n in 0..8 {
        let (si, mi) = pake_start(true, &code, &ctx()).unwrap();
        let (sj, mj) = pake_start(false, &code, &ctx()).unwrap();
        // joiner's honest element plus EIGHT_TORSION[n], fed to the inviter
        let y: EdwardsPoint = CompressedEdwardsY(mj[1..33].try_into().unwrap()).decompress().unwrap();
        let ym = (y + EIGHT_TORSION[n]).compress().to_bytes();
        let mut m2 = vec![SIDE_B];
        m2.extend_from_slice(&ym);
        let kj = pake_finish(sj, &mi).unwrap();
        let r = match pake_finish(si, &m2) {
            Ok(ki) => format!("Ok keys_equal={}", ki.psk.expose() == kj.psk.expose()),
            Err(e) => format!("Err({e:?})"),
        };
        println!("QPH|mixed|joiner+T{n}|so={}|inviter_finish={r}", CompressedEdwardsY(ym).decompress().unwrap().is_small_order());
    }
}

#[test]
fn qph_3_lengths_and_side_bytes() {
    let code = ShortCode::generate(3).unwrap();
    for (tn, t) in [(0usize, EIGHT_TORSION[0]), (4, EIGHT_TORSION[4]), (2, EIGHT_TORSION[2])] {
        let e = t.compress().to_bytes();
        for inviter in [true, false] {
            let right = if inviter { SIDE_B } else { SIDE_A };
            let own = if inviter { SIDE_A } else { SIDE_B };
            let mut cases: Vec<(String, Vec<u8>)> = vec![
                ("len0".into(), vec![]),
                ("len32_noside".into(), e.to_vec()),
                ("len34".into(), { let mut m = vec![right]; m.extend_from_slice(&e); m.push(0); m }),
                ("len65".into(), { let mut m = vec![right]; m.extend_from_slice(&e); m.extend_from_slice(&e); m }),
            ];
            for sb in [own, 0x53u8, 0x00u8, 0xffu8] {
                let mut m = vec![sb];
                m.extend_from_slice(&e);
                cases.push((format!("len33_side{sb:02x}"), m));
            }
            for (cn, m) in cases {
                println!("QPH|len|torsion{tn}|inv={inviter}|{cn}|{}", fin(inviter, &code, &m));
            }
        }
    }
    // the same shapes with an honest element (control)
    for inviter in [true, false] {
        let (_, own_msg) = pake_start(!inviter, &code, &ctx()).unwrap();
        let mut m = own_msg.clone();
        m.push(0);
        println!("QPH|len|honest|inv={inviter}|len34|{}", fin(inviter, &code, &m));
        let mut m = own_msg.clone();
        m[0] = if inviter { SIDE_A } else { SIDE_B };
        println!("QPH|len|honest|inv={inviter}|len33_ownside|{}", fin(inviter, &code, &m));
    }
}

#[test]
fn qph_4_pairing_handle_both_roles() {
    let id = DeviceIdentity::generate().unwrap();
    let code = ShortCode::generate(4).unwrap();
    for (name, b) in elements() {
        if !CompressedEdwardsY(b).decompress().is_some_and(|p| p.is_small_order()) {
            continue;
        }
        for role in [PairingRole::Inviter, PairingRole::Joiner] {
            for side_ok in [true, false] {
                let (mut p, _) = start(role, &id, &FirstContact::Code(code.clone()), &ctx());
                let inviter = role == PairingRole::Inviter;
                let expected = if inviter { PakeSide::B } else { PakeSide::A };
                let other = if inviter { PakeSide::A } else { PakeSide::B };
                let f = PairingFrame {
                    v: PROTO_VERSION,
                    kind: PairingKind::PakeMsg,
                    side: Some(if side_ok { expected } else { other }),
                    bytes: HexBytes(peer_msg(inviter, &b)),
                };
                let r = p.handle(&f);
                println!(
                    "QPH|handle|{name}|{role:?}|frameside_ok={side_ok}|{}|failed={}",
                    outcome(&r),
                    p.is_failed()
                );
            }
        }
    }
    // a PakeMsg fed to a link-started pairing
    let link = LinkSecret::generate().unwrap();
    for role in [PairingRole::Inviter, PairingRole::Joiner] {
        let (mut p, first) = start(role, &id, &FirstContact::Link(link.clone()), &ctx());
        let inviter = role == PairingRole::Inviter;
        let f = PairingFrame {
            v: PROTO_VERSION,
            kind: PairingKind::PakeMsg,
            side: Some(if inviter { PakeSide::B } else { PakeSide::A }),
            bytes: HexBytes(peer_msg(inviter, &EIGHT_TORSION[0].compress().to_bytes())),
        };
        let r = p.handle(&f);
        println!(
            "QPH|handle|link_pakemsg|{role:?}|first={}|{}|failed={}",
            print_frames(&first),
            outcome(&r),
            p.is_failed()
        );
    }
}

#[test]
fn qph_5_honest_finishes() {
    let n: usize = std::env::var("QPH_N").ok().and_then(|s| s.parse().ok()).unwrap_or(10_000);
    let code = ShortCode::generate(5).unwrap();
    let (mut ok_i, mut ok_j, mut eq, mut canon, mut so) = (0, 0, 0, 0, 0);
    for _ in 0..n {
        let (si, mi) = pake_start(true, &code, &ctx()).unwrap();
        let (sj, mj) = pake_start(false, &code, &ctx()).unwrap();
        for m in [&mi, &mj] {
            let e: [u8; 32] = m[1..33].try_into().unwrap();
            let p = CompressedEdwardsY(e).decompress().unwrap();
            if p.compress().to_bytes() == e {
                canon += 1;
            }
            if p.is_small_order() {
                so += 1;
            }
        }
        let ki = pake_finish(si, &mj);
        let kj = pake_finish(sj, &mi);
        if ki.is_ok() {
            ok_i += 1;
        }
        if kj.is_ok() {
            ok_j += 1;
        }
        if let (Ok(a), Ok(b)) = (&ki, &kj) {
            if a.psk.expose() == b.psk.expose() && a.confirm.expose() == b.confirm.expose() {
                eq += 1;
            }
        }
    }
    println!("QPH|honest|n={n}|inviter_ok={ok_i}|joiner_ok={ok_j}|keys_equal={eq}|elements_canonical={canon}/{}|elements_small_order={so}", 2 * n);
}

/// Drive two Pairings to the end, delivering frames in queue order; a side that errs sends
/// one abort frame (as the daemon does). Returns each side's event list.
fn drive(mut i: Pairing, i_first: Vec<PairingFrame>, mut j: Pairing, j_first: Vec<PairingFrame>) -> (Vec<String>, Vec<String>, bool, bool) {
    let mut q: std::collections::VecDeque<(bool, PairingFrame)> = std::collections::VecDeque::new();
    // (true, f) = to the inviter
    for f in j_first {
        q.push_back((true, f));
    }
    for f in i_first {
        q.push_back((false, f));
    }
    let (mut ei, mut ej) = (Vec::new(), Vec::new());
    let mut steps = 0;
    while let Some((to_inv, f)) = q.pop_front() {
        steps += 1;
        if steps > 50 {
            break;
        }
        let (p, ev) = if to_inv { (&mut i, &mut ei) } else { (&mut j, &mut ej) };
        let was_failed = p.is_failed();
        let r = p.handle(&f);
        ev.push(format!("{:?}->{}", f.kind, outcome(&r)));
        match r {
            Ok(Progress::Send(fs)) | Ok(Progress::Paired { send: fs, .. }) => {
                for g in fs {
                    q.push_back((!to_inv, g));
                }
            }
            Err(_) if !was_failed => q.push_back((!to_inv, abort_frame())),
            Err(_) => {}
        }
    }
    let (fi, fj) = (i.is_failed(), j.is_failed());
    (ei, ej, fi, fj)
}

#[test]
fn qph_6_end_to_end_outcomes() {
    let (idi, idj) = (DeviceIdentity::generate().unwrap(), DeviceIdentity::generate().unwrap());
    let code = ShortCode::generate(6).unwrap();
    let other = ShortCode::parse(&format!("6-{}", "abandon-abandon-abandon")).ok();
    let link = LinkSecret::generate().unwrap();
    let link2 = LinkSecret::generate().unwrap();
    let mut cases: Vec<(&str, FirstContact, PairingContext, FirstContact, PairingContext)> = vec![
        ("code_honest", FirstContact::Code(code.clone()), ctx(), FirstContact::Code(code.clone()), ctx()),
        ("code_other_ctx", FirstContact::Code(code.clone()), ctx(), FirstContact::Code(code.clone()), ctx2()),
        ("link_honest", FirstContact::Link(link.clone()), ctx(), FirstContact::Link(link.clone()), ctx()),
        ("link_wrong_secret", FirstContact::Link(link.clone()), ctx(), FirstContact::Link(link2), ctx()),
        ("link_other_ctx", FirstContact::Link(link.clone()), ctx(), FirstContact::Link(link), ctx2()),
    ];
    // wrong words: a second generated code with the same nameplate (equal words: 1 in 1296^3)
    let wrong = ShortCode::generate(6).unwrap();
    cases.push(("code_wrong_words", FirstContact::Code(code.clone()), ctx(), FirstContact::Code(wrong), ctx()));
    let _ = other;
    for (name, fi, ci, fj, cj) in cases {
        for _rep in 0..3 {
            let (i, i0) = start(PairingRole::Inviter, &idi, &fi, &ci);
            let (j, j0) = start(PairingRole::Joiner, &idj, &fj, &cj);
            let (ei, ej, fi_, fj_) = drive(i, i0, j, j0);
            // frame byte lengths of Noise/Confirm are fixed by the pattern; print kinds and lengths
            println!("QPH|e2e|{name}|inv={}|failed={fi_}", ei.join(";"));
            println!("QPH|e2e|{name}|joi={}|failed={fj_}", ej.join(";"));
        }
    }
    // a small-order element in an otherwise honest code run, each side: the peer's PakeMsg replaced
    for to_inviter in [true, false] {
        let (mut i, i0) = start(PairingRole::Inviter, &idi, &FirstContact::Code(code.clone()), &ctx());
        let (mut j, j0) = start(PairingRole::Joiner, &idj, &FirstContact::Code(code.clone()), &ctx());
        let bad = |side: PakeSide, inviter_receives: bool| PairingFrame {
            v: PROTO_VERSION,
            kind: PairingKind::PakeMsg,
            side: Some(side),
            bytes: HexBytes(peer_msg(inviter_receives, &EIGHT_TORSION[3].compress().to_bytes())),
        };
        let (i0b, j0b) = if to_inviter { (i0, vec![bad(PakeSide::B, true)]) } else { (vec![bad(PakeSide::A, false)], j0) };
        let _ = (&mut i, &mut j);
        let (ei, ej, fi_, fj_) = drive(i, i0b, j, j0b);
        println!("QPH|e2e|smallorder_to_inviter={to_inviter}|inv={}|failed={fi_}", ei.join(";"));
        println!("QPH|e2e|smallorder_to_inviter={to_inviter}|joi={}|failed={fj_}", ej.join(";"));
    }
}
