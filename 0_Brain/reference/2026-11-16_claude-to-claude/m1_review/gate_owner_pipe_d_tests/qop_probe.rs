//! QA probe (scratch only, never committed): the owner channel against the orders' required results.
//! Prints one line per case: CASE|group|name|required|observed|EQ or DIFF. Nothing here asserts.
#![cfg(unix)]
mod op_support;
mod p1p_support;
use op_support::*;
use p1p_support::*;
use serde_json::{json, Value};
use std::fs;
use std::io::{Read, Write};
use std::os::unix::net::UnixListener;
use std::process::Stdio;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::Arc;
use std::time::{Duration, Instant};

fn ms(n: u64) -> Duration {
    Duration::from_millis(n)
}
fn case(group: &str, name: &str, want: &str, got: &str) {
    let v = if want == got { "EQ" } else { "DIFF" };
    println!("CASE|{group}|{name}|{want}|{got}|{v}");
}
fn closed_reason(run: &Run, i: usize) -> Option<String> {
    channel_lines(run, i)
        .iter()
        .find_map(|l| l.strip_prefix("owner channel closed: ").map(str::to_string))
}
fn watch_word(run: &Run, i: usize) -> Vec<String> {
    let p = "owner channel: the socket file at the daemon's name is not the one it bound (";
    channel_lines(run, i)
        .iter()
        .filter_map(|l| l.strip_prefix(p).map(|w| w.trim_end_matches(')').to_string()))
        .collect()
}
fn alive_now(run: &mut Run, i: usize) -> bool {
    match run.daemons[i].child.as_mut() {
        Some(c) => c.try_wait().unwrap().is_none(),
        None => false,
    }
}
fn gates(run: &Run, i: usize, plain: usize) -> &'static str {
    let r = std::panic::catch_unwind(std::panic::AssertUnwindSafe(|| assert_gates_like(run, i, plain)));
    if r.is_ok() {
        "gates"
    } else {
        "GATE-DIFFERS"
    }
}
fn with_spaces(mut b: Vec<u8>, n: usize) -> Vec<u8> {
    while b.len() < n {
        b.push(b' ');
    }
    b
}
fn set(n: &str, kv: &[(&str, Value)]) -> Vec<u8> {
    let mut b = ack_body(1, n);
    for (k, v) in kv {
        b[*k] = v.clone();
    }
    framed(b.to_string().as_bytes())
}
fn unset(n: &str, k: &str) -> Vec<u8> {
    let mut b = ack_body(1, n);
    b.as_object_mut().unwrap().remove(k);
    framed(b.to_string().as_bytes())
}
fn text(n: &str, t: &str) -> Vec<u8> {
    framed(t.replace("NONCE", n).as_bytes())
}
fn other_nonce(n: &str) -> String {
    n.chars().rev().map(|c| if c == '0' { '1' } else { '0' }).collect()
}

#[test]
fn p_frames() {
    let mut run = Run::new("qop_frames");
    let a = run.gate_args();
    let plain = run.daemon("p", a);
    let args = gated_flag(&run);
    type Make = Box<dyn Fn(&str) -> Vec<Vec<u8>>>;
    const MAL: &str = "malformed frame";
    const UNK: &str = "unknown frame";
    const ORD: &str = "frame out of order";
    const BIG: &str = "frame over the size bound";
    const NON: &str = "wrong boot nonce";
    const END: &str = "end of input";
    // name, the writes (a pause between two; a last empty write closes stdin), required
    let cases: Vec<(&str, Make, &str)> = vec![
        ("good", Box::new(|n| vec![ack(1, n)]), "state 1"),
        ("good two", Box::new(|n| vec![ack(1, n), ack(2, n)]), "state 1, state 2"),
        ("length 0", Box::new(|_| vec![vec![0; 4]]), MAL),
        ("length 1", Box::new(|_| vec![framed(b"x")]), MAL),
        ("length 4096 good", Box::new(|n| vec![framed(&with_spaces(ack_body(1, n).to_string().into_bytes(), 4096))]), "state 1"),
        ("length 4096 text", Box::new(|_| vec![framed(&[b'a'; 4096])]), MAL),
        ("length 4097 alone", Box::new(|_| vec![4097u32.to_be_bytes().to_vec()]), BIG),
        ("length 4097 good body", Box::new(|n| vec![framed(&with_spaces(ack_body(1, n).to_string().into_bytes(), 4097))]), BIG),
        ("length u32::MAX", Box::new(|_| vec![vec![0xff; 4]]), BIG),
        ("not UTF-8", Box::new(|_| vec![framed(&[0xff, 0xfe, 0xfd])]), MAL),
        ("an array", Box::new(|_| vec![framed(b"[1]")]), MAL),
        ("two values", Box::new(|n| vec![text(n, r#"{"v":1,"seq":1,"type":"hello_ack","proto":1,"boot_nonce":"NONCE"} {}"#)]), MAL),
        ("v absent", Box::new(|n| vec![unset(n, "v")]), UNK),
        ("v string", Box::new(|n| vec![set(n, &[("v", json!("1"))])]), UNK),
        ("v 2", Box::new(|n| vec![set(n, &[("v", json!(2))])]), UNK),
        ("type absent", Box::new(|n| vec![unset(n, "type")]), UNK),
        ("type number", Box::new(|n| vec![set(n, &[("type", json!(1))])]), UNK),
        ("type hello", Box::new(|n| vec![set(n, &[("type", json!("hello"))])]), UNK),
        ("extra key", Box::new(|n| vec![set(n, &[("x", json!(1))])]), MAL),
        ("seq absent", Box::new(|n| vec![unset(n, "seq")]), MAL),
        ("proto absent", Box::new(|n| vec![unset(n, "proto")]), MAL),
        ("nonce absent", Box::new(|n| vec![unset(n, "boot_nonce")]), MAL),
        ("seq string", Box::new(|n| vec![set(n, &[("seq", json!("1"))])]), MAL),
        ("seq 1.5", Box::new(|n| vec![set(n, &[("seq", json!(1.5))])]), MAL),
        ("seq 0", Box::new(|n| vec![set(n, &[("seq", json!(0))])]), ORD),
        ("seq 2 first", Box::new(|n| vec![ack(2, n)]), ORD),
        ("seq u64::MAX", Box::new(|n| vec![ack(u64::MAX, n)]), ORD),
        ("seq repeated", Box::new(|n| vec![ack(1, n), ack(1, n)]), "state 1, frame out of order"),
        ("seq skipped", Box::new(|n| vec![ack(1, n), ack(3, n)]), "state 1, frame out of order"),
        ("proto 0", Box::new(|n| vec![set(n, &[("proto", json!(0))])]), MAL),
        ("proto string", Box::new(|n| vec![set(n, &[("proto", json!("1"))])]), MAL),
        ("proto u64::MAX", Box::new(|n| vec![set(n, &[("proto", json!(u64::MAX))])]), "state 1"),
        ("nonce empty", Box::new(|n| vec![set(n, &[("boot_nonce", json!(""))])]), NON),
        ("nonce 31 of 32", Box::new(|n| vec![set(n, &[("boot_nonce", json!(n[..31]))])]), NON),
        ("nonce other, 32 long", Box::new(|n| vec![set(n, &[("boot_nonce", json!(other_nonce(n)))])]), NON),
        ("nonce last digit changed", Box::new(|n| { let e = if n.ends_with('0') { "1" } else { "0" }; vec![set(n, &[("boot_nonce", json!(format!("{}{e}", &n[..31])))])] }), NON),
        ("nonce in capitals", Box::new(|n| vec![set(n, &[("boot_nonce", json!(n.to_uppercase()))])]), NON),
        ("nonce number", Box::new(|n| vec![set(n, &[("boot_nonce", json!(5))])]), MAL),
        ("duplicated key, last right", Box::new(|n| vec![text(n, r#"{"v":1,"seq":9,"seq":1,"type":"hello_ack","proto":1,"boot_nonce":"NONCE"}"#)]), "state 1"),
        ("order: v before type", Box::new(|n| vec![set(n, &[("v", json!(2)), ("x", json!(1)), ("seq", json!(9))])]), UNK),
        ("order: keys before seq", Box::new(|n| vec![set(n, &[("x", json!(1)), ("seq", json!(9))])]), MAL),
        ("order: seq before nonce", Box::new(|n| vec![set(n, &[("boot_nonce", json!("00")), ("seq", json!(9))])]), ORD),
        ("split in the length", Box::new(|n| { let f = ack(1, n); vec![f[..2].to_vec(), f[2..].to_vec()] }), "state 1"),
        ("split in the body", Box::new(|n| { let f = ack(1, n); vec![f[..9].to_vec(), f[9..60].to_vec(), f[60..].to_vec()] }), "state 1"),
        ("end in the length", Box::new(|_| vec![vec![0, 0], vec![]]), END),
        ("end in the body", Box::new(|n| vec![ack(1, n)[..20].to_vec(), vec![]]), END),
        ("end at once", Box::new(|_| vec![vec![]]), END),
        ("good, then end", Box::new(|n| vec![ack(1, n), vec![]]), "state 1, end of input"),
    ];
    for (k, (name, make, want)) in cases.iter().enumerate() {
        let mut d = piped(&mut run, &format!("f{k}"), &args);
        let n = nonce_of(&d.hello());
        let mut got: Vec<String> = vec![];
        let writes = make(&n);
        for w in &writes {
            if w.is_empty() {
                d.stdin = None;
            } else {
                let _ = d.stdin.as_mut().unwrap().write_all(w);
            }
            std::thread::sleep(ms(120));
        }
        let t0 = Instant::now();
        while t0.elapsed() < ms(1000) {
            if let Some(f) = d.out.frame(ms(50)) {
                if f["type"] == "state" && f["channel"] == "open" && f["socket"] == "ours" {
                    got.push(format!("state {}", f["re"]));
                } else {
                    got.push(f.to_string());
                }
            }
            if closed_reason(&run, d.i).is_some() || (want.starts_with("state") && got.len() == want.split(", ").count() && !want.contains("frame") && !want.contains("end")) {
                break;
            }
        }
        if let Some(r) = closed_reason(&run, d.i) {
            got.push(r);
            // nothing is written or read after a close: a good frame gets no answer
            if let Some(s) = d.stdin.as_mut() {
                let _ = s.write_all(&ack(1, &n));
            }
            if let Some(f) = d.out.frame(ms(300)) {
                got.push(format!("AFTER CLOSE {f}"));
            }
        }
        let n_closed = channel_lines(&run, d.i).iter().filter(|l| l.starts_with("owner channel closed")).count();
        if n_closed > 1 {
            got.push(format!("{n_closed} closed lines"));
        }
        let life = if alive_now(&mut run, d.i) { "alive" } else { "DEAD" };
        let g = gates(&run, d.i, plain);
        case("frames", name, &format!("{want}; alive; gates"), &format!("{}; {life}; {g}", got.join(", ")));
        run.crash(d.i);
    }

    // Before the hello: written at once after the spawn.
    for (name, seq, want) in [("ack before the hello", 1u64, "unexpected frame"), ("ack before the hello, seq 2", 2, ORD)] {
        let mut d = piped(&mut run, &format!("e{seq}"), &args);
        d.write(&ack(seq, &rand_hex(16)));
        ready(&run, d.i, START);
        std::thread::sleep(ms(500));
        let f = d.out.frame(ms(300)).map(|f| f.to_string()).unwrap_or("no frame".into());
        let got = format!("{}; {f}; {}", closed_reason(&run, d.i).unwrap_or("open".into()), gates(&run, d.i, plain));
        case("frames", name, &format!("{want}; no frame; gates"), &got);
        run.crash(d.i);
    }
    // stdin is /dev/null.
    let i = launch(&mut run, "null", &args, Stdio::null(), Stdio::piped());
    ready(&run, i, START);
    std::thread::sleep(ms(500));
    let got = format!("{}; {}", closed_reason(&run, i).unwrap_or("open".into()), gates(&run, i, plain));
    case("frames", "stdin /dev/null", "end of input; gates", &got);
    run.crash(i);

    // An ack and the end of input in one go: how often the state still comes.
    let mut with_state = 0;
    for k in 0..20 {
        let mut d = piped(&mut run, &format!("l{k}"), &args);
        let n = nonce_of(&d.hello());
        d.write(&ack(1, &n));
        d.stdin = None;
        if d.out.frame(ms(500)).is_some() {
            with_state += 1;
        }
        run.crash(d.i);
    }
    println!("INFO|frames|ack and end of input together: state came in {with_state} of 20");
    run.crash(plain);
}

#[test]
fn p_hello() {
    let mut run = Run::new("qop_hello");
    let gated = gated_flag(&run);
    for (kind, args) in [("gated", gated.clone()), ("ungated", vec![FLAG.to_string()])] {
        let mut d = piped(&mut run, &kind[..1], &args);
        let h = d.hello();
        let id = file_id(&sock(&run, d.i));
        let n = nonce_of(&h);
        let keys: Vec<&String> = h.as_object().unwrap().keys().collect();
        let ok = keys.len() == 9 && h["pid"] == d.pid && id_in(&h) == id && h["seq"] == 1 && h["proto"] == 1 && h["v"] == 1
            && n.len() == 32 && n.bytes().all(|c| c.is_ascii_digit() || (b'a'..=b'f').contains(&c));
        case("hello", kind, "true", &ok.to_string());
        run.crash(d.i);
        let stale = file_id(&sock(&run, d.i));
        let mut e = piped(&mut run, &kind[..1], &args);
        let h = e.hello();
        let now = file_id(&sock(&run, e.i));
        case("hello", &format!("{kind}, stale file of a killed daemon"), "its own", if id_in(&h) == now && now != stale { "its own" } else { "ANOTHER" });
        // a second daemon on the same folder
        let mut f = piped(&mut run, &kind[..1], &args);
        let fr = f.out.frame(ms(3000)).map(|f| f.to_string()).unwrap_or("no hello".into());
        let code = if alive_now(&mut run, f.i) { None } else { run.daemons[f.i].child.as_mut().unwrap().wait().unwrap().code() };
        case("hello", &format!("{kind}, a second daemon"), "no hello; exit Some(1)", &format!("{fr}; exit {code:?}"));
        case("hello", &format!("{kind}, the first one lives"), "true", &alive_now(&mut run, e.i).to_string());
        run.crash(f.i);
        run.crash(e.i);
    }
    // another program's plain listener at the name
    stub_daemon(&run.root.join("stub"), None);
    let theirs = file_id(&run.root.join("stub/ipc/daemon.sock"));
    let mut d = piped(&mut run, "stub", &gated);
    let got = match d.out.frame(ms(5000)) {
        Some(h) if id_in(&h) == file_id(&sock(&run, d.i)) && id_in(&h) != theirs => "hello, its own file",
        Some(_) => "hello, ANOTHER file",
        None => "no hello",
    };
    println!("INFO|hello|a plain listener already at the name: {got}; alive {}", alive_now(&mut run, d.i));
    run.crash(d.i);
    // a regular file and a link at the name
    for kind in ["file", "link"] {
        let ipc = run.root.join(kind).join("ipc");
        fs::create_dir_all(&ipc).unwrap();
        for p in [run.root.join(kind), ipc.clone()] {
            use std::os::unix::fs::PermissionsExt;
            fs::set_permissions(&p, fs::Permissions::from_mode(0o700)).unwrap();
        }
        if kind == "file" {
            fs::write(ipc.join("daemon.sock"), b"x").unwrap();
        } else {
            std::os::unix::fs::symlink(run.root.join("stub/ipc/daemon.sock"), ipc.join("daemon.sock")).unwrap();
        }
        let mut d = piped(&mut run, kind, &gated);
        let fr = d.out.frame(ms(3000)).map(|f| f.to_string()).unwrap_or("no hello".into());
        case("hello", &format!("a {kind} at the name"), "no hello; alive false", &format!("{fr}; alive {}", alive_now(&mut run, d.i)));
        run.crash(d.i);
    }
    // the socket renamed away the moment it is complete: not confirmed within 15 s
    for k in 0..6 {
        let name = format!("u{k}");
        let path = run.root.join(&name).join("ipc/daemon.sock");
        let aside = path.with_file_name("aside.sock");
        let t0 = Instant::now();
        let mut d = piped(&mut run, &name, &gated);
        while t0.elapsed() < ms(5000) && !complete(&path) {}
        fs::rename(&path, &aside).unwrap();
        if d.out.frame(ms(700)).is_some() {
            println!("INFO|hello|unconfirmed, try {k}: the confirm was faster");
            run.crash(d.i);
            continue;
        }
        let t1 = t0.elapsed();
        while closed_reason(&run, d.i).is_none() && t0.elapsed() < ms(20_000) {
            std::thread::sleep(ms(20));
        }
        let at = t0.elapsed();
        println!("INFO|hello|unconfirmed, try {k}: renamed by {t1:?}; line after {at:?}");
        fs::rename(&aside, &path).unwrap();
        let in_bound = (14_900..16_500).contains(&(at.as_millis() as u64));
        let st = ready(&run, d.i, ms(3000));
        case("hello", "not confirmed within 15 s", "socket not confirmed; in 15 s true; alive true; status true; no frame",
            &format!("{}; in 15 s {in_bound}; alive {}; status {st}; {}", closed_reason(&run, d.i).unwrap_or("open".into()), alive_now(&mut run, d.i),
                d.out.frame(ms(200)).map(|f| f.to_string()).unwrap_or("no frame".into())));
        run.crash(d.i);
        break;
    }
}

/// The daemon's bind is complete: a socket of mode 0600.
fn complete(p: &std::path::Path) -> bool {
    use std::os::unix::fs::{FileTypeExt, PermissionsExt};
    fs::symlink_metadata(p).is_ok_and(|m| m.file_type().is_socket() && m.permissions().mode() & 0o777 == 0o600)
}

#[test]
fn p_watch() {
    let mut run = Run::new("qop_watch");
    let a = run.gate_args();
    let plain = run.daemon("p", a);
    let args = gated_flag(&run);
    let names = ["gone", "once", "twice", "sock", "file", "link", "dir", "ipcgone", "ipcdir", "ipcfile", "ipcshut", "closed"];
    for (k, what) in names.iter().enumerate() {
        let mut d = piped(&mut run, &format!("w{k}"), &args);
        let n = nonce_of(&d.hello());
        let p = sock(&run, d.i);
        let ipc = p.parent().unwrap().to_path_buf();
        let aside = p.with_file_name("a.sock");
        let moved = ipc.with_file_name("ipc2");
        let mut held: Vec<UnixListener> = vec![];
        let mut bound = ms(4000);
        let away = |w: u64| {
            fs::rename(&p, &aside).unwrap();
            std::thread::sleep(ms(w));
            fs::rename(&aside, &p).unwrap();
        };
        let t0 = Instant::now();
        let want = match *what {
            "gone" => { fs::rename(&p, &aside).unwrap(); bound = ms(6000); "missing" }
            "once" => { away(1200); bound = ms(5000); "nothing" }
            "twice" => { away(1200); std::thread::sleep(ms(3000)); away(1200); bound = ms(4000); "nothing" }
            "sock" => { fs::rename(&p, &aside).unwrap(); held.push(UnixListener::bind(&p).unwrap()); "replaced" }
            "file" => { fs::rename(&p, &aside).unwrap(); fs::write(&p, b"x").unwrap(); "not_socket" }
            "link" => { fs::rename(&p, &aside).unwrap(); std::os::unix::fs::symlink(&aside, &p).unwrap(); "not_socket" }
            "dir" => { fs::rename(&p, &aside).unwrap(); fs::create_dir(&p).unwrap(); "not_socket" }
            "ipcgone" => { fs::rename(&ipc, &moved).unwrap(); bound = ms(6000); "missing" }
            "ipcdir" => { fs::rename(&ipc, &moved).unwrap(); fs::create_dir(&ipc).unwrap(); held.push(UnixListener::bind(&p).unwrap()); "replaced" }
            "ipcfile" => { fs::rename(&ipc, &moved).unwrap(); fs::write(&ipc, b"x").unwrap(); bound = ms(6000); "nothing" }
            "ipcshut" => { mode(&ipc, 0); bound = ms(6000); "nothing" }
            _ => { d.stdin = None; std::thread::sleep(ms(300)); fs::rename(&p, &aside).unwrap(); held.push(UnixListener::bind(&p).unwrap()); "nothing" }
        };
        let f = d.out.frame(bound);
        let after = t0.elapsed();
        let got = match &f {
            Some(f) if f["type"] == "socket_taken" => {
                let r = f["reason"].as_str().unwrap().to_string();
                let id_ok = if r == "missing" { f["sock_dev"].is_null() && f["sock_ino"].is_null() } else { id_in(f) == file_id(&p) };
                if id_ok { r } else { format!("{r} WITH A WRONG IDENTITY") }
            }
            Some(f) => f.to_string(),
            None => "nothing".into(),
        };
        std::thread::sleep(ms(200));
        let word = watch_word(&run, d.i);
        let want_word: Vec<String> = match (*what, want) {
            ("closed", _) => vec!["replaced".into()],
            (_, "nothing") => vec![],
            (_, "not_socket") => vec!["not a socket".into()],
            (_, w) => vec![w.into()],
        };
        // the state after it
        let mut st = "-".to_string();
        if d.stdin.is_some() {
            d.write(&ack(1, &n));
            st = d.out.frame(ms(1000)).map(|f| f["socket"].as_str().unwrap_or("?").to_string()).unwrap_or("no state".into());
        }
        let want_st = if *what == "closed" { "-" } else if want == "nothing" { "ours" } else { "taken" };
        // put everything back, and gate
        drop(held);
        let back = |p: &std::path::Path| { let _ = fs::rename(p, p.with_extension("theirs")); };
        match *what {
            "gone" => fs::rename(&aside, &p).unwrap(),
            "sock" | "file" | "link" | "dir" | "closed" => { back(&p); fs::rename(&aside, &p).unwrap(); }
            "ipcgone" => fs::rename(&moved, &ipc).unwrap(),
            "ipcdir" | "ipcfile" => { back(&ipc); fs::rename(&moved, &ipc).unwrap(); }
            "ipcshut" => mode(&ipc, 0o700),
            _ => {}
        }
        let g = gates(&run, d.i, plain);
        println!("INFO|watch|{what}: first frame after {after:?}");
        case("watch", what, &format!("{want}; log {want_word:?}; state {want_st}; alive true; gates"),
            &format!("{got}; log {word:?}; state {st}; alive {}; {g}", alive_now(&mut run, d.i)));
        run.crash(d.i);
    }
    // orderly stops, also with the file away less than the grace before
    for (k, what) in ["ctl shutdown", "SIGTERM", "SIGTERM while away", "SIGTERM after a short absence"].iter().enumerate() {
        let mut d = piped(&mut run, &format!("s{k}"), &args);
        d.hello();
        std::thread::sleep(ms(1300));
        let p = sock(&run, d.i);
        let aside = p.with_file_name("a.sock");
        match k {
            0 => { run.ctl(d.i, "shutdown", json!({})); }
            2 => { fs::rename(&p, &aside).unwrap(); std::thread::sleep(ms(1500)); }
            3 => { fs::rename(&p, &aside).unwrap(); std::thread::sleep(ms(1300)); fs::rename(&aside, &p).unwrap(); std::thread::sleep(ms(1500)); }
            _ => {}
        }
        let t0 = Instant::now();
        if k == 0 { run.daemons[d.i].child.as_mut().unwrap().wait().unwrap(); run.daemons[d.i].child = None; } else { run.stop(d.i); }
        let el = t0.elapsed();
        let f = d.out.frame(ms(2000)).map(|f| f.to_string()).unwrap_or("no frame".into());
        println!("INFO|watch|{what}: exit after {el:?}");
        case("watch", what, "no frame; log []", &format!("{f}; log {:?}", watch_word(&run, d.i)));
    }
    run.crash(plain);
}

fn mode(p: &std::path::Path, m: u32) {
    use std::os::unix::fs::PermissionsExt;
    fs::set_permissions(p, fs::Permissions::from_mode(m)).unwrap();
}

fn read_one(r: &mut impl Read) -> Value {
    let (mut len, mut body) = ([0u8; 4], vec![]);
    r.read_exact(&mut len).unwrap();
    body.resize(u32::from_be_bytes(len) as usize, 0);
    r.read_exact(&mut body).unwrap();
    serde_json::from_slice(&body).unwrap()
}

/// Fill the pipe until a write blocks; returns the bytes that went in.
fn fill(w: &std::io::PipeWriter) -> usize {
    let n = Arc::new(AtomicUsize::new(0));
    let (mut f, m) = (w.try_clone().unwrap(), n.clone());
    std::thread::spawn(move || {
        while f.write_all(&[0u8; 1]).is_ok() {
            m.fetch_add(1, Ordering::SeqCst);
        }
    });
    let mut last = usize::MAX;
    while last != n.load(Ordering::SeqCst) {
        last = n.load(Ordering::SeqCst);
        std::thread::sleep(ms(300));
    }
    last
}

#[test]
fn p_stall() {
    let mut run = Run::new("qop_stall");
    let a = run.gate_args();
    let plain = run.daemon("p", a);
    let args = gated_flag(&run);
    // The stalled write is a `state`, not the `hello`.
    let (mut r, w) = std::io::pipe().unwrap();
    let own = w.try_clone().unwrap();
    let i = launch(&mut run, "late", &args, Stdio::piped(), Stdio::from(w));
    let n = nonce_of(&read_one(&mut r));
    let filled = fill(&own);
    println!("INFO|stall|an unread pipe took {filled} bytes");
    let mut sin = run.daemons[i].child.as_mut().unwrap().stdin.take().unwrap();
    let t0 = Instant::now();
    sin.write_all(&ack(1, &n)).unwrap();
    let mut worst = Duration::ZERO;
    let mut blocked = 0;
    let s = cc_session();
    let mut at = None;
    while t0.elapsed() < ms(10_000) {
        let o = hook(&run.dir(i), &write_event(&s, &run.ws, &run.ws.join("a.txt"), "default"));
        worst = worst.max(o.elapsed);
        if o.stderr.trim_end() == BLOCKED {
            blocked += 1;
        }
        if at.is_none() && closed_reason(&run, i).is_some() {
            at = Some(t0.elapsed());
        }
        if at.is_some() && t0.elapsed() > ms(4000) {
            break;
        }
        std::thread::sleep(ms(50));
    }
    println!("INFO|stall|a stalled `state`: line after {at:?}; slowest hook answer {worst:?}; BLOCKED {blocked}");
    let in_bound = at.is_some_and(|t| t >= ms(1900) && t <= ms(3250));
    case("stall", "a `state` that stalls", "stdout stalled; in 2 s (+ step) true; alive true; gates",
        &format!("{}; in 2 s (+ step) {in_bound}; alive {}; {}", closed_reason(&run, i).unwrap_or("open".into()), alive_now(&mut run, i), gates(&run, i, plain)));
    run.crash(i);
    drop((r, own));

    // A reader that pauses for less than the bound.
    for pause in [600u64, 1500] {
        let (mut r, w) = std::io::pipe().unwrap();
        let own = w.try_clone().unwrap();
        let i = launch(&mut run, &format!("z{pause}"), &args, Stdio::piped(), Stdio::from(w));
        let n = nonce_of(&read_one(&mut r));
        let cap = fill(&own);
        let mut sin = run.daemons[i].child.as_mut().unwrap().stdin.take().unwrap();
        sin.write_all(&ack(1, &n)).unwrap();
        std::thread::sleep(ms(pause));
        let stop = Arc::new(AtomicBool::new(false));
        let st = stop.clone();
        std::thread::spawn(move || {
            let mut b = vec![0u8; 4096];
            while !st.load(Ordering::SeqCst) && r.read(&mut b).is_ok_and(|n| n > 0) {}
        });
        std::thread::sleep(ms(1500));
        case("stall", &format!("a reader that pauses {pause} ms (pipe full at {cap})"), "open; alive true; gates",
            &format!("{}; alive {}; {}", closed_reason(&run, i).unwrap_or("open".into()), alive_now(&mut run, i), gates(&run, i, plain)));
        stop.store(true, Ordering::SeqCst);
        run.crash(i);
    }

    // The reader goes away after the hello; the next frame finds it.
    let (mut r, w) = std::io::pipe().unwrap();
    let i = launch(&mut run, "bye", &args, Stdio::piped(), Stdio::from(w));
    let n = nonce_of(&read_one(&mut r));
    drop(r);
    std::thread::sleep(ms(300));
    let mut sin = run.daemons[i].child.as_mut().unwrap().stdin.take().unwrap();
    sin.write_all(&ack(1, &n)).unwrap();
    std::thread::sleep(ms(1000));
    case("stall", "the reader gone after the hello", "stdout gone; alive true; gates",
        &format!("{}; alive {}; {}", closed_reason(&run, i).unwrap_or("open".into()), alive_now(&mut run, i), gates(&run, i, plain)));
    run.crash(i);
    // The reader gone before the start.
    let (r, w) = std::io::pipe().unwrap();
    drop(r);
    let i = launch(&mut run, "gone", &args, Stdio::piped(), Stdio::from(w));
    ready(&run, i, START);
    std::thread::sleep(ms(1500));
    case("stall", "the reader gone before the start", "stdout gone; alive true; gates",
        &format!("{}; alive {}; {}", closed_reason(&run, i).unwrap_or("open".into()), alive_now(&mut run, i), gates(&run, i, plain)));
    run.crash(i);
    // EPIPE, not a death
    let (r, mut w) = std::io::pipe().unwrap();
    drop(r);
    println!("INFO|stall|a write with no reader: {:?}", w.write_all(b"x").map_err(|e| (e.kind(), e.raw_os_error())));
    run.crash(plain);
}

/// 20 hook events at once at a flagged daemon with its channel open, five rounds; then an orderly stop.
#[test]
fn p_burst() {
    let mut run = Run::new("qop_burst");
    let a = run.gate_args();
    let plain = run.daemon("p", a);
    let args = gated_flag(&run);
    let mut d = piped(&mut run, "d", &args);
    let n = nonce_of(&d.hello());
    d.write(&ack(1, &n));
    let _ = d.out.frame(ms(1000));
    for (who, dir) in [("no flag", run.dir(plain)), ("flag", run.dir(d.i))] {
        let (mut worst, mut blocked, mut other) = (Duration::ZERO, 0, 0);
        for _ in 0..5 {
            let ws = run.ws.clone();
            let outs: Vec<HookOut> = std::thread::scope(|t| {
                let hs: Vec<_> = (0..20)
                    .map(|k| {
                        let (ws, dir) = (&ws, &dir);
                        t.spawn(move || {
                            let f = if k % 2 == 0 { "a.txt" } else { "secret/x.txt" };
                            hook(dir, &write_event(&cc_session(), ws, &ws.join(f), "default"))
                        })
                    })
                    .collect();
                hs.into_iter().map(|h| h.join().unwrap()).collect()
            });
            for (k, o) in outs.iter().enumerate() {
                worst = worst.max(o.elapsed);
                if o.stderr.trim_end() == BLOCKED {
                    blocked += 1;
                } else if o.decision() != if k % 2 == 0 { "ask" } else { "deny" } {
                    other += 1;
                }
            }
        }
        println!("INFO|burst|{who}: 100 hook events, 20 at once: slowest {worst:?}, BLOCKED {blocked}, wrong decision {other}");
        case("burst", who, "BLOCKED 0; wrong 0", &format!("BLOCKED {blocked}; wrong {other}"));
    }
    for (who, i) in [("no flag", plain), ("flag", d.i)] {
        let t0 = Instant::now();
        run.ctl(i, "shutdown", json!({}));
        let c = run.daemons[i].child.as_mut().unwrap().wait().unwrap();
        let el = t0.elapsed();
        run.daemons[i].child = None;
        println!("INFO|burst|{who}: shutdown to exit {el:?}, code {:?}", c.code());
        case("burst", &format!("{who}: an orderly exit under 1.5 s"), "true", &(el < ms(1500)).to_string());
    }
}

/// A racer that moves a stand-in socket in and out of the name in a loop while the daemon confirms.
#[test]
fn p_racer() {
    let mut run = Run::new("qop_racer");
    let args = gated_flag(&run);
    let (mut own, mut theirs, mut none) = (0, 0, 0);
    for k in 0..60 {
        let name = format!("r{k}");
        let mut d = piped(&mut run, &name, &args);
        let p = sock(&run, d.i);
        let (aside, stand) = (p.with_file_name("a.sock"), p.with_file_name("b.sock"));
        let t0 = Instant::now();
        while t0.elapsed() < ms(5000) && !complete(&p) {}
        let mine = file_id(&p);
        let _l = UnixListener::bind(&stand).unwrap();
        let other = file_id(&stand);
        let stop = Arc::new(AtomicBool::new(false));
        let (s, pp, aa, ss) = (stop.clone(), p.clone(), aside.clone(), stand.clone());
        let t = std::thread::spawn(move || {
            let mut turns = 0u64;
            while !s.load(Ordering::SeqCst) {
                let _ = fs::rename(&pp, &aa);
                let _ = fs::rename(&ss, &pp);
                let _ = fs::rename(&pp, &ss);
                let _ = fs::rename(&aa, &pp);
                turns += 1;
            }
            turns
        });
        match d.out.frame(ms(4000)) {
            Some(h) if id_in(&h) == mine => own += 1,
            Some(h) if id_in(&h) == other => theirs += 1,
            Some(h) => println!("INFO|racer|neither: {h}"),
            None => none += 1,
        }
        stop.store(true, Ordering::SeqCst);
        let _ = t.join().unwrap();
        run.crash(d.i);
    }
    println!("INFO|racer|60 starts: hello names the daemon's file {own}, the stand-in {theirs}, no hello {none}");
}
