//! QA-LINK-UI probe P-1 (never committed). The joining process's whole stdout+stderr (a child: this
//! binary again) and every file under the run folder (daemons' files, logs and homes) scanned for
//! the code whole and its words joined, after each join outcome two scratch daemons on loopback
//! give: (a) paired, (b) pairing failed (words turned round), (c) refused before any network action
//! (address refused), (d) session_active, (e) dead code, (f) dead port. Control: planted line + file.
mod as_daemon;
use as_daemon::*;

use std::path::{Path, PathBuf};
use std::process::Command;
use std::time::Duration;

use coagent_app::client::{Client, Request};
use coagent_app::link;
use zeroize::Zeroizing;

const DEAD: &str = "wss://127.0.0.1:1/v1";

fn turned(code: &str) -> String {
    let p: Vec<&str> = code.split('-').collect();
    format!("{}-{}-{}-{}", p[0], p[2], p[3], p[1])
}

#[test]
fn qlk_child() {
    let Some(mode) = std::env::var_os("QLK_MODE") else { return };
    let dir = std::env::var_os("QLK_DIR").unwrap();
    let out = PathBuf::from(std::env::var_os("QLK_OUT").unwrap());
    let c = Client::new(Some(dir.into()));
    let ask = |r: &Request| -> Result<_, String> {
        println!("child request: {r:?} | {r:#?}");
        let a = call(&c, r);
        println!("child answer: {a:?}");
        Ok(a)
    };
    let mode = mode.to_str().unwrap().to_string();
    if mode == "invite" {
        let r = call(&c, &Request::InviteCode).expect("invite_code");
        let url = r["relay_url"].as_str().unwrap().to_string();
        let v = link::invite_view(&r, &url).expect("view");
        println!("child view: {v:?} | {v:#?}");
        let _ = r; // the client's Value (BACKLOG 1: not wiped) dropped here
        std::fs::write(&out, format!("{}\n{}", v.code, v.address)).unwrap();
    } else {
        let s = std::fs::read_to_string(&out).unwrap();
        let (code, addr) = s.split_once('\n').unwrap();
        let (code, addr) = match mode.as_str() {
            "join" | "session" => (code.to_string(), addr.to_string()),
            "turned" | "deadcode" => (turned(code), addr.to_string()),
            "refuse" => (code.to_string(), "not an address".to_string()),
            "deadport" => (code.to_string(), DEAD.to_string()),
            m => panic!("mode {m}"),
        };
        let o = link::join_press(Zeroizing::new(code.clone()), &addr, || Ok(()), ask);
        println!("child outcome: {o:?}");
        if std::env::var_os("QLK_PLANT").is_some() {
            eprintln!("planted control line {code}");
        }
    }
}

fn child(me: &Path, mode: &str, dir: &Path, out: &Path, plant: bool) -> String {
    let mut c = Command::new(me);
    c.args(["qlk_child", "--exact", "--nocapture", "--test-threads=1"])
        .env("QLK_MODE", mode)
        .env("QLK_DIR", dir)
        .env("QLK_OUT", out);
    if plant {
        c.env("QLK_PLANT", "1");
    }
    let o = c.output().unwrap();
    let t = format!("{}{}", String::from_utf8_lossy(&o.stdout), String::from_utf8_lossy(&o.stderr));
    assert!(o.status.success(), "child {mode} failed:\n{t}");
    t
}

/// Prints, for each needle (by index, never its text), whether the output and which files hold it.
fn scan(tag: &str, text: &str, run: &Path, needles: &[String]) -> usize {
    let mut hits = 0;
    for (i, n) in needles.iter().enumerate() {
        let in_out = text.contains(n.as_str());
        let files = files_holding(run, n.as_bytes());
        hits += in_out as usize + files.len();
        println!("QLK {tag} needle {i} ({} bytes): output {} | files {:?}", n.len(), in_out, files);
    }
    hits
}

fn outcome(text: &str) -> String {
    text.lines().filter(|l| l.starts_with("child outcome")).collect::<Vec<_>>().join(" / ")
}

#[test]
fn qlk_probe() {
    let Some((bin, scratch)) = env_or_skip("qlk_probe") else { panic!("QLK: no env") };
    let me = std::env::current_exe().unwrap();
    let run = run_dir(&scratch, "qp");
    println!("QLK run folder {}", run.display());
    let mut total = 0;
    let ho = |n: &str| scratch.join(format!("{}-{n}", run.file_name().unwrap().to_string_lossy()));
    let read = |p: &Path| {
        let s = std::fs::read_to_string(p).unwrap();
        let code = s.split_once('\n').unwrap().0.to_string();
        let joined = code.split('-').skip(1).collect::<Vec<_>>().join("-");
        let t = turned(&code);
        let tj = t.split('-').skip(1).collect::<Vec<_>>().join("-");
        vec![code, joined, t, tj]
    };

    // (a) paired
    let a = Daemon::start(&bin, &run, "a", 300, &[]);
    let b = Daemon::start(&bin, &run, "b", 300, &[]);
    let oa = ho("a");
    let inv = child(&me, "invite", &a.dir, &oa, false);
    let na = read(&oa);
    total += scan("a-invite-child", &inv, &run, &na[..2]);
    let j = child(&me, "join", &b.dir, &oa, false);
    println!("QLK (a) {}", outcome(&j));
    assert!(outcome(&j).contains("Ok(true)"), "(a) not paired: {}", outcome(&j));
    wait_until("both connected", Duration::from_secs(30), || {
        a.call(&Request::Status).map(|v| v["session"]["connected"] == true).unwrap_or(false)
            && b.call(&Request::Status).map(|v| v["session"]["connected"] == true).unwrap_or(false)
    });
    std::thread::sleep(Duration::from_secs(3));
    total += scan("a-paired", &j, &run, &na[..2]);

    // (b) pairing failed, (e) dead code, (f) dead port, (c) refused before network, (d) session_active
    let c = Daemon::start(&bin, &run, "c", 300, &[]);
    let d = Daemon::start(&bin, &run, "d", 300, &[]);
    let oc = ho("c");
    let inv = child(&me, "invite", &c.dir, &oc, false);
    let nc = read(&oc);
    total += scan("c-invite-child", &inv, &run, &nc[..2]);
    let t = child(&me, "turned", &d.dir, &oc, false);
    println!("QLK (b) {}", outcome(&t));
    std::thread::sleep(Duration::from_secs(3));
    let dlog = std::fs::read_to_string(run.join("d.stderr")).unwrap_or_default();
    println!("QLK (b) d.stderr names pairing FAILED: {}", dlog.contains("pairing FAILED"));
    total += scan("b-pake-failed", &t, &run, &nc);
    let e = child(&me, "deadcode", &d.dir, &oc, false);
    println!("QLK (e) {}", outcome(&e));
    total += scan("e-dead-code", &e, &run, &nc);
    let f = child(&me, "deadport", &d.dir, &oc, false);
    println!("QLK (f) {}", outcome(&f));
    total += scan("f-dead-port", &f, &run, &nc);
    let g = child(&me, "refuse", &d.dir, &oc, false);
    println!("QLK (c) {}", outcome(&g));
    total += scan("c-refused-before-network", &g, &run, &nc);
    let x = Daemon::start(&bin, &run, "x", 300, &[]);
    let ox = ho("x");
    let inv = child(&me, "invite", &x.dir, &ox, false);
    let nx = read(&ox);
    total += scan("x-invite-child", &inv, &run, &nx[..2]);
    let s = child(&me, "session", &x.dir, &ox, false);
    println!("QLK (d) {}", outcome(&s));
    total += scan("d-session-active", &s, &run, &nx[..2]);
    println!("QLK TOTAL HITS {total}");

    // Control: a planted output line and a planted file are found by the same scans.
    let p = child(&me, "refuse", &d.dir, &oc, true);
    std::fs::write(run.join("qlk-planted"), format!("x{}x", nc[0])).unwrap();
    let ctl = scan("CONTROL", &p, &run, &nc[..1]);
    println!("QLK CONTROL HITS {ctl}");
    assert!(ctl >= 2, "CONTROL did not fire");
    drop((a, b, c, d, x));
    assert_eq!(total, 0, "QLK: the code was found");
}
