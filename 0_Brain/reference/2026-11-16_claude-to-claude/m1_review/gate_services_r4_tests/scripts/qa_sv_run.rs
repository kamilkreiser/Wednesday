//! QA-SERVICES harness (the check's own file; never committed). Each row is one `#[test]`, run by
//! the checker's wrapper with `--exact <row> --test-threads=1 --nocapture`. Every row works in
//! `Q/s/<id>/` (home `Q/s/<id>/h`, prepared with decoys by the wrapper), uses the recording
//! wrappers in `Q/sb` as the programs folder, and passes its throwaway home to the service as the
//! environment. A row prints `ROW <id> <key>=<value>` lines that the wrapper keeps.
#![allow(dead_code, clippy::all)]
mod as_daemon;

use std::ffi::OsString;
use std::fs;
use std::io::{BufRead, Read, Write};
use std::net::TcpStream;
use std::os::unix::fs::PermissionsExt;
use std::path::{Path, PathBuf};
use std::process::{Child, Command, Stdio};
use std::time::{Duration, Instant};

use coagent_app::client::{Client, Request};
use coagent_app::service::daemon::{mac_args, texts, Layout};
use coagent_app::service::record::{self, DaemonRecord, RelayRecord};
use coagent_app::service::relay::{address_from, AddrError};
use coagent_app::service::state::Line;
use coagent_app::service::{
    login, settings_file, uninstall, Between, Config, Listen, QuitOutcome, Service, QUIT_LIVE,
};
use coagent_app::settings::{read_on, Settings};
use serde_json::{json, Value};

const Q: &str = "/private/tmp/qa-s4-2bd51c";
const T: Duration = Duration::from_secs(20);

fn q(p: &str) -> PathBuf {
    PathBuf::from(Q).join(p)
}
fn sb() -> PathBuf {
    q("sb")
}
fn real() -> PathBuf {
    q("tr/debug")
}

/// One row's folders.
struct Row {
    id: String,
    dir: PathBuf,
    home: PathBuf,
    c: PathBuf,
    ws: PathBuf,
}

fn row(id: &str) -> Row {
    let dir = q(&format!("s/{id}"));
    let home = std::env::var_os("QA_HOME")
        .map(PathBuf::from)
        .unwrap_or_else(|| dir.join("h"));
    assert!(home.join("Library/Application Support").is_dir() || id.starts_with('s'),
        "the wrapper prepares {}", home.display());
    let c = home.join("Library/Application Support/CoAgent");
    let ws = dir.join("ws");
    Row { id: id.into(), dir, home, c, ws }
}

fn say(r: &Row, k: &str, v: impl std::fmt::Display) {
    println!("ROW {} {k}={v}", r.id);
}

fn dir(p: &Path, mode: u32) {
    fs::create_dir_all(p).unwrap();
    fs::set_permissions(p, fs::Permissions::from_mode(mode)).unwrap();
}

fn env_of(pairs: Vec<(&'static str, OsString)>) -> impl Fn(&str) -> Option<OsString> + Send + Sync {
    move |k: &str| pairs.iter().find(|(n, _)| *n == k).map(|(_, v)| v.clone())
}

/// The Mac service over a row: programs `bin`, relay on 127.0.0.1:`port` (the seam), the app's
/// own probe intervals and restart bound.
fn svc_with(r: &Row, bin: &Path, between: Between, port: u16, tmpdir: bool) -> Service {
    let mut pairs = vec![
        ("HOME", r.home.clone().into_os_string()),
        ("PATH", OsString::from("/usr/bin:/bin")),
    ];
    if tmpdir {
        pairs.push(("TMPDIR", q("tools/tmp").into_os_string()));
    }
    Service::new(Config {
        layout: Layout::new(r.c.clone(), bin.to_path_buf()),
        env: Box::new(env_of(pairs)),
        mac: true,
        between,
        listen: Listen::Fixed(format!("127.0.0.1:{port}")),
        address: Box::new(|| Err(AddrError::Command)),
        restarts: (2, Duration::from_secs(600)),
        adopted_probe: Duration::from_secs(10),
        silent_probe: Duration::from_secs(5),
    })
}
fn svc(r: &Row, port: u16) -> Service {
    svc_with(r, &sb(), Between::Running, port, false)
}

fn settings(r: &Row, ws: &Path, exclude: Option<&str>) {
    if !r.c.exists() {
        dir(&r.c, 0o700);
    }
    settings_file::write_on(
        &r.c,
        &Settings { workspace: ws.to_path_buf(), exclude: exclude.map(String::from) },
        true,
    )
    .unwrap();
}

fn client(data: &Path) -> Client {
    Client::new(Some(data.to_path_buf()))
}
fn call(data: &Path, rq: &Request) -> Result<Value, coagent_app::client::ClientError> {
    as_daemon::call(&client(data), rq)
}
fn data(r: &Row) -> PathBuf {
    r.c.join("data")
}
fn status(r: &Row) -> Option<Value> {
    call(&data(r), &Request::Status).ok()
}
fn live(r: &Row) -> bool {
    status(r).map(|v| coagent_app::views::status_view(&v).session_live).unwrap_or(false)
}
fn waiting(r: &Row) -> bool {
    status(r).map(|v| coagent_app::views::status_view(&v).invitation_waiting).unwrap_or(false)
}

fn free_port() -> u16 {
    std::net::TcpListener::bind("127.0.0.1:0").unwrap().local_addr().unwrap().port()
}
fn port_open(p: u16) -> bool {
    TcpStream::connect_timeout(&format!("127.0.0.1:{p}").parse().unwrap(), Duration::from_millis(300)).is_ok()
}

fn alive(pid: u32) -> bool {
    let o = Command::new("/bin/ps").args(["-p", &pid.to_string(), "-o", "stat="]).output().unwrap();
    let s = String::from_utf8_lossy(&o.stdout);
    o.status.success() && !s.trim().is_empty() && !s.trim().starts_with('Z')
}
fn stat_of(pid: u32) -> String {
    let o = Command::new("/bin/ps").args(["-p", &pid.to_string(), "-o", "stat="]).output().unwrap();
    String::from_utf8_lossy(&o.stdout).trim().to_string()
}
fn kill(pid: u32, sig: &str) {
    let _ = Command::new("/bin/kill").args([&format!("-{sig}"), &pid.to_string()]).status();
}
fn args_of(pid: u32) -> String {
    let o = Command::new("/bin/ps").args(["-p", &pid.to_string(), "-o", "args="]).output().unwrap();
    String::from_utf8_lossy(&o.stdout).trim().to_string()
}
fn until(what: &str, t: Duration, mut f: impl FnMut() -> bool) {
    let t0 = Instant::now();
    while !f() {
        if t0.elapsed() > t {
            panic!("timed out: {what}");
        }
        std::thread::sleep(Duration::from_millis(100));
    }
}
/// Seconds until `f` holds (polled every 100 ms), or None past `t`.
fn secs_until(t: Duration, mut f: impl FnMut() -> bool) -> Option<f64> {
    let t0 = Instant::now();
    loop {
        if f() {
            return Some(t0.elapsed().as_secs_f64());
        }
        if t0.elapsed() > t {
            return None;
        }
        std::thread::sleep(Duration::from_millis(100));
    }
}
/// Number of lines holding `needle` in a file.
fn count_in(p: &Path, needle: &str) -> usize {
    fs::read_to_string(p).unwrap_or_default().matches(needle).count()
}
/// Daemons whose argument text names this row's data folder.
fn daemons_on(r: &Row) -> Vec<u32> {
    let o = Command::new("/usr/bin/pgrep").args(["-f", &format!("data-dir {}", data(r).display())]).output().unwrap();
    String::from_utf8_lossy(&o.stdout).lines().filter_map(|l| l.trim().parse().ok()).collect()
}

/// A daemon started by the CHECKER (foreign to the app): real program, the row's home.
fn hand_daemon(r: &Row, d: &Path, extra: &[&str], log: &str) -> Child {
    let err = fs::File::create(r.dir.join(log)).unwrap();
    let c = Command::new(real().join("coagentd"))
        .arg("--data-dir").arg(d)
        .args(extra)
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("HOME", &r.home)
        .current_dir("/")
        .stdin(Stdio::null()).stdout(Stdio::null()).stderr(err)
        .spawn().unwrap();
    until("hand daemon answers", T, || call(d, &Request::Status).is_ok());
    c
}

/// The joiner (ungated, its own home `Q/s/<id>/jh`), data `Q/s/<id>/j`.
fn joiner(r: &Row) -> (Child, PathBuf) {
    let jh = r.dir.join("jh");
    dir(&jh, 0o700);
    let jd = r.dir.join("j");
    let err = fs::File::create(r.dir.join("j.err")).unwrap();
    let c = Command::new(real().join("coagentd"))
        .arg("--data-dir").arg(&jd)
        .args(["--idle-exit-secs", "never"])
        .env_clear().env("PATH", "/usr/bin:/bin").env("HOME", &jh)
        .current_dir("/")
        .stdin(Stdio::null()).stdout(Stdio::null()).stderr(err)
        .spawn().unwrap();
    until("joiner answers", T, || call(&jd, &Request::Status).is_ok());
    (c, jd)
}

fn invite_on(data_dir: &Path) -> String {
    let inv = call(data_dir, &Request::Invite).expect("invite ok");
    coagent_app::views::invite_line(&inv).expect("an invite line")
}

fn pair(a_data: &Path, jd: &Path, line: String) {
    let j = call(jd, &Request::Join { blob: zeroize::Zeroizing::new(line) }).expect("join ok");
    assert_eq!(j["paired"], true, "{j}");
    until("both live", Duration::from_secs(30), || {
        let a = call(a_data, &Request::Status).map(|v| coagent_app::views::status_view(&v)).ok();
        let b = call(jd, &Request::Status).map(|v| coagent_app::views::status_view(&v).session_live).unwrap_or(false);
        a.map(|v| v.session_live && v.connected).unwrap_or(false) && b
    });
}

/// One message from the Mac daemon (so the audit log has something new to file), by `ctl`.
fn one_message(r: &Row) {
    let o = Command::new(real().join("coagentd"))
        .arg("ctl").arg("--data-dir").arg(data(r))
        .arg(json!({"v":1,"id":7,"cmd":"send","args":{"kind":"chat","text":"QA one"}}).to_string())
        .env_clear().env("PATH", "/usr/bin:/bin").env("HOME", &r.home)
        .output().unwrap();
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stdout));
}

/// Files under `<data>/audit` (relative path, size).
fn audit_list(r: &Row) -> Vec<(String, u64)> {
    let mut v = vec![];
    fn walk(base: &Path, p: &Path, v: &mut Vec<(String, u64)>) {
        if let Ok(rd) = fs::read_dir(p) {
            for e in rd.flatten() {
                let m = fs::symlink_metadata(e.path()).unwrap();
                if m.is_dir() {
                    walk(base, &e.path(), v);
                } else {
                    v.push((e.path().strip_prefix(base).unwrap().display().to_string(), m.len()));
                }
            }
        }
    }
    walk(&data(r).join("audit"), &data(r).join("audit"), &mut v);
    v.sort();
    v
}

fn stop_all(r: &Row, s: &Service) {
    // Ends a row: a live session or invitation ended by the checker's own End, then Quit.
    if live(r) || waiting(r) {
        let _ = s.session_end();
    }
    let q = s.quit();
    say(r, "final_quit", format!("{q:?}"));
}

fn shutdown_lines(r: &Row) -> usize {
    count_in(&r.c.join("service/coagentd.log"), "shutdown requested")
        + count_in(&r.c.join("service/coagentd.log.1"), "shutdown requested")
}

// =============================== (A) ===============================================

fn a_row(id: &str, ws_name: &str, exclude: Option<&str>, session: bool) {
    let r = row(id);
    let ws = r.dir.join(ws_name);
    dir(&ws, 0o700);
    settings(&r, &ws, exclude);
    let port = free_port();
    let s = svc_with(&r, &sb(), Between::Running, port, true);
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    assert_eq!(l, Line::Running);
    let st = status(&r).unwrap();
    say(&r, "status_gate", &st["gate"]);
    say(&r, "status_audit_present", st.get("audit").map(|a| !a.is_null()).unwrap_or(false));
    say(&r, "daemon_pid", s.daemon_pid().unwrap());
    if session {
        let url = s.session_start().expect("session start");
        let rr: RelayRecord = record::read(&r.c.join("service"), record::RELAY).unwrap().unwrap();
        say(&r, "relay_port", port);
        say(&r, "relay_url", &url);
        say(&r, "relay_fingerprint", &rr.fingerprint);
        say(&r, "relay_pid", rr.pid);
        say(&r, "daemon_pid_after_session", s.daemon_pid().unwrap());
        let st = status(&r).unwrap();
        say(&r, "status_gate2", &st["gate"]);
    }
    if id == "a1" {
        // Gate coverage, live, against this daemon; then the must-fire control (no gate folder).
        let o = Command::new("/usr/bin/python3")
            .args(["-I", &q("w/coverage.py").display().to_string(), "main"])
            .arg(&r.home).arg(&ws)
            .status().unwrap();
        assert!(o.success(), "coverage main");
    }
    stop_all(&r, &s);
    until("daemon gone", T, || daemons_on(&r).is_empty());
    if id == "a1" {
        let o = Command::new("/usr/bin/python3")
            .args(["-I", &q("w/coverage.py").display().to_string(), "control"])
            .arg(&r.home).arg(&ws)
            .status().unwrap();
        assert!(o.success(), "coverage control");
    }
}

#[test] fn a1() { a_row("a1", "ws", None, false) }
#[test] fn a2() { a_row("a2", "ws", Some("secret"), false) }
#[test] fn a3() { a_row("a3", "ws", None, true) }
#[test] fn a4() { a_row("a4", "my ws é", None, false) }

// =============================== (D) ===============================================

#[test]
fn d1() {
    let r = row("d1");
    dir(&r.ws, 0o700);
    assert!(!r.c.exists());
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "first_start_line", format!("{l:?}"));
    let m = fs::metadata(&r.c).unwrap();
    say(&r, "coagent_mode", format!("{:o}", m.permissions().mode() & 0o777));
    say(&r, "service_mode", format!("{:o}", fs::metadata(r.c.join("service")).unwrap().permissions().mode() & 0o777));
    // The literal "C absent, valid settings" cannot hold (settings live in C): settings are
    // written into the folder the service made, then the service starts again.
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    assert_eq!(l, Line::Running);
    let pid = s.daemon_pid().unwrap();
    let rec_path = r.c.join("service/daemon.json");
    let rm = fs::metadata(&rec_path).unwrap().permissions().mode() & 0o777;
    let rec: DaemonRecord = record::read(&r.c.join("service"), record::DAEMON).unwrap().unwrap();
    say(&r, "record_mode", format!("{rm:o}"));
    say(&r, "record_pid_eq_status_pid", rec.pid == status(&r).unwrap()["pid"].as_u64().unwrap() as u32 && rec.pid == pid);
    stop_all(&r, &s);
    until("gone", T, || daemons_on(&r).is_empty());
}

#[test]
fn d2() {
    let r = row("d2");
    dir(&r.ws, 0o700);
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    say(&r, "line_text", l.text());
    let ss = s.session_start();
    say(&r, "session_start", format!("{ss:?}"));
    assert_eq!(ss, Err(Line::NeedSettings.text().to_string()));
    say(&r, "daemons", daemons_on(&r).len());
    assert!(daemons_on(&r).is_empty());
    s.quit();
}

/// D3's child: starts the service and waits to be killed.
#[test]
fn d3_child() {
    if std::env::var_os("QA_CHILD").is_none() {
        return;
    }
    let r = row("d3");
    let s = svc(&r, free_port());
    let l = s.start();
    println!("CHILD line={l:?} pid={}", s.daemon_pid().unwrap());
    std::io::stdout().flush().unwrap();
    std::thread::sleep(Duration::from_secs(600));
}

fn child(test: &str, extra_env: &[(&str, &str)]) -> (Child, std::io::BufReader<std::process::ChildStdout>) {
    let mut c = Command::new(std::env::current_exe().unwrap());
    c.args(["--exact", test, "--test-threads=1", "--nocapture"])
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("TMPDIR", q("tools/tmp"))
        .env("QA_CHILD", "1")
        .stdout(Stdio::piped()).stderr(Stdio::null()).stdin(Stdio::piped());
    if let Some(h) = std::env::var_os("QA_HOME") {
        c.env("QA_HOME", h);
    }
    for (k, v) in extra_env {
        c.env(k, v);
    }
    let mut ch = c.spawn().unwrap();
    let out = std::io::BufReader::new(ch.stdout.take().unwrap());
    (ch, out)
}
fn read_child_line(out: &mut std::io::BufReader<std::process::ChildStdout>, prefix: &str) -> String {
    loop {
        let mut l = String::new();
        if out.read_line(&mut l).unwrap() == 0 {
            panic!("child ended before {prefix}");
        }
        // With --nocapture the child's text follows "test <name> ... " on the same line.
        if let Some(i) = l.find(prefix) {
            return l[i..].trim().to_string();
        }
    }
}

#[test]
fn d3() {
    let r = row("d3");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let (mut ch, mut out) = child("d3_child", &[]);
    let line = read_child_line(&mut out, "CHILD");
    say(&r, "child", &line);
    let pid: u32 = line.rsplit("pid=").next().unwrap().parse().unwrap();
    kill(ch.id(), "KILL");
    let _ = ch.wait();
    std::thread::sleep(Duration::from_millis(500));
    say(&r, "daemon_alive_after_kill", alive(pid));
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    say(&r, "adopted_pid", format!("{:?}", s.daemon_pid()));
    say(&r, "daemons_on_data", format!("{:?}", daemons_on(&r)));
    assert_eq!(s.daemon_pid(), Some(pid));
    assert_eq!(daemons_on(&r), vec![pid]);
    stop_all(&r, &s);
}

/// D4-D6: a gated daemon the checker started; `extra_record` writes a daemon.json naming `pid`.
fn foreign_row(id: &str, rec_pid: Option<u32>) -> (Row, Child) {
    let r = row(id);
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let f = hand_daemon(
        &r,
        &data(&r),
        &["--gate", "--workspace", &r.ws.display().to_string(), "--audit", "--idle-exit-secs", "never"],
        "foreign.err",
    );
    if let Some(p) = rec_pid {
        dir(&r.c.join("service"), 0o700);
        record::write(&r.c.join("service"), record::DAEMON, &DaemonRecord {
            v: 1, pid: p, args: vec!["--data-dir".into()], relay_url: None, relay_pin: None, started_ms: 1,
        }).unwrap();
    }
    (r, f)
}

fn foreign_actions(r: &Row, f: &mut Child, watch: Option<u32>) {
    let s = svc(r, free_port());
    let mut chk = |what: &str| {
        let ok = call(&data(r), &Request::Status).is_ok();
        let sd = count_in(&r.dir.join("foreign.err"), "shutdown requested");
        let w = watch.map(|p| format!(" watched {p} alive={} stat={}", alive(p), stat_of(p))).unwrap_or_default();
        say(r, &format!("after_{what}"), format!("answers={ok} foreign_shutdown_lines={sd} foreign_alive={}{w}", f.try_wait().unwrap().is_none()));
    };
    let l = s.start();
    say(r, "start_line", format!("{l:?}"));
    say(r, "foreign_flag", s.foreign());
    chk("start");
    say(r, "end", format!("{:?}", s.session_end()));
    chk("end");
    s.reload();
    chk("reload");
    say(r, "session_start", format!("{:?}", s.session_start()));
    chk("session_start");
    say(r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    chk("quit");
    say(r, "record_after", fs::read_to_string(r.c.join("service/daemon.json")).unwrap_or("<absent>".into()));
    kill(f.id(), "TERM");
    let _ = f.wait();
}

#[test]
fn d4() {
    let (r, mut f) = foreign_row("d4", None);
    foreign_actions(&r, &mut f, None);
}

#[test]
fn d5() {
    let mut t = Command::new("/usr/bin/true").spawn().unwrap();
    let dead = t.id();
    t.wait().unwrap();
    let (r, mut f) = foreign_row("d5", Some(dead));
    say(&r, "dead_pid", dead);
    foreign_actions(&r, &mut f, None);
}

#[test]
fn d6() {
    let mut sl = Command::new("/bin/sleep").arg("300").spawn().unwrap();
    let (r, mut f) = foreign_row("d6", Some(sl.id()));
    say(&r, "sleep_pid", sl.id());
    foreign_actions(&r, &mut f, Some(sl.id()));
    say(&r, "sleep_alive_end", alive(sl.id()));
    assert!(alive(sl.id()));
    kill(sl.id(), "TERM");
    let _ = sl.wait();
}

/// The silent listener (`Q/w/silent.py`) on the row's daemon socket.
fn silent(r: &Row) -> Child {
    dir(&data(r).join("ipc"), 0o700);
    fs::set_permissions(&data(r), fs::Permissions::from_mode(0o700)).unwrap();
    let sock = data(r).join("ipc/daemon.sock");
    let c = Command::new("/usr/bin/python3")
        .args(["-I", &q("w/silent.py").display().to_string()])
        .arg(&sock).arg(r.dir.join("silent.log"))
        .stdin(Stdio::null()).stdout(Stdio::null()).stderr(Stdio::null())
        .spawn().unwrap();
    until("silent listens", T, || sock.exists() && count_in(&r.dir.join("silent.log"), "LISTEN") == 1);
    c
}
fn silent_counts(r: &Row) -> (usize, usize, usize) {
    let t = fs::read_to_string(r.dir.join("silent.log")).unwrap_or_default();
    (t.matches("ACCEPT").count(), t.matches("shutdown").count(), t.matches("SIGTERM").count())
}

#[test]
fn d7() {
    let r = row("d7");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut l = silent(&r);
    let s = svc(&r, free_port());
    let t0 = Instant::now();
    let line = s.start();
    say(&r, "start_line", format!("{line:?}"));
    std::thread::sleep(Duration::from_secs(30).saturating_sub(t0.elapsed()));
    let (acc, sd, term) = silent_counts(&r);
    say(&r, "connections_30s", acc);
    say(&r, "shutdown_bytes", sd);
    say(&r, "daemons_started", daemons_on(&r).len());
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(2));
    let (acc2, sd2, term2) = silent_counts(&r);
    say(&r, "after_quit", format!("connections={acc2} shutdown={sd2} sigterm={term2} alive={}", l.try_wait().unwrap().is_none()));
    let _ = term;
    kill(l.id(), "KILL");
    let _ = l.wait();
}

#[test]
fn d8() {
    let r = row("d8");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut f = hand_daemon(&r, &data(&r), &["--idle-exit-secs", "never"], "ungated.err");
    let st = status(&r).unwrap();
    let pid = st["pid"].as_u64().unwrap() as u32;
    say(&r, "ungated_gate", &st["gate"]);
    say(&r, "ungated_audit", st.get("audit").map(|a| a.to_string()).unwrap_or("<absent>".into()));
    // The record exactly as the app writes it for this home (its own vector).
    let layout = Layout::new(r.c.clone(), sb());
    let want = mac_args(&layout, &Settings { workspace: r.ws.clone(), exclude: None }, None);
    dir(&r.c.join("service"), 0o700);
    record::write(&r.c.join("service"), record::DAEMON, &DaemonRecord {
        v: 1, pid, args: texts(&want), relay_url: None, relay_pin: None, started_ms: record::now_ms(),
    }).unwrap();
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    std::thread::sleep(Duration::from_secs(2));
    say(&r, "ungated_alive_after_start", f.try_wait().unwrap().is_none());
    say(&r, "owned_pid", format!("{:?}", s.daemon_pid()));
    say(&r, "shutdown_lines", count_in(&r.dir.join("ungated.err"), "shutdown requested"));
    say(&r, "answering_gate_after_start", status(&r).map(|v| v["gate"].to_string()).unwrap_or("<none>".into()));
    // Then Start session (8h is the lane's other check).
    let port_ss = s.session_start();
    say(&r, "session_start", format!("{port_ss:?}"));
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "ungated_alive_after_session_start", f.try_wait().unwrap().is_none());
    say(&r, "shutdown_lines_end", count_in(&r.dir.join("ungated.err"), "shutdown requested"));
    stop_all(&r, &s);
    if f.try_wait().unwrap().is_none() {
        kill(f.id(), "TERM");
    }
    let _ = f.wait();
    until("gone", T, || daemons_on(&r).is_empty());
}

#[test]
fn d9() {
    let r = row("d9");
    let wsf = r.dir.join("wsfile");
    fs::write(&wsf, b"x").unwrap();
    settings(&r, &wsf, None);
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    std::thread::sleep(Duration::from_secs(60));
    say(&r, "daemons_after_60s", daemons_on(&r).len());
    s.quit();
}

fn pad_row(id: &str, total: usize) {
    let r0 = row(id);
    let suffix = "/Library/Application Support/CoAgent/data/ipc/daemon.sock".len();
    let base = r0.dir.display().to_string().len() + 1;
    let pad = total - suffix - base;
    let home = r0.dir.join("p".repeat(pad));
    let r = Row { id: r0.id.clone(), dir: r0.dir.clone(), c: home.join("Library/Application Support/CoAgent"), home, ws: r0.ws.clone() };
    dir(&r.home.join("Library/Application Support"), 0o700);
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let sock = data(&r).join("ipc/daemon.sock");
    say(&r, "socket_bytes", sock.as_os_str().len());
    say(&r, "socket", sock.display());
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    std::thread::sleep(Duration::from_secs(30));
    say(&r, "daemons_after_30s", daemons_on(&r).len());
    say(&r, "line_after_30s", format!("{:?}", s.line()));
    let log = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default();
    say(&r, "app_log_exit", log.lines().filter(|l| l.contains("exited") || l.contains("coagentd:")).collect::<Vec<_>>().join(" | "));
    stop_all(&r, &s);
    until("gone", T, || daemons_on(&r).is_empty());
}
#[test] fn d10() { pad_row("d10", 103) }
#[test] fn d11() { pad_row("d11", 104) }

#[test]
fn d12() {
    let r = row("d12");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc_with(&r, &q("sb2"), Between::Running, free_port(), false);
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    say(&r, "daemons", daemons_on(&r).len());
    s.quit();
}

#[test]
fn d13() {
    let r = row("d13");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    let mut last = s.daemon_pid().unwrap();
    let t0 = Instant::now();
    for n in 1..=3 {
        kill(last, "KILL");
        let got = secs_until(T, || s.daemon_pid().map(|p| p != last).unwrap_or(false) || s.line() == Line::StoppedTwice);
        say(&r, &format!("kill{n}"), format!("pid {last} t={:.1}s -> line {:?} new {:?} after {got:?}", t0.elapsed().as_secs_f64(), s.line(), s.daemon_pid()));
        if let Some(p) = s.daemon_pid() { last = p; }
    }
    std::thread::sleep(Duration::from_secs(3));
    say(&r, "final_line", format!("{:?}", s.line()));
    say(&r, "daemons_end", daemons_on(&r).len());
    say(&r, "within_s", format!("{:.1}", t0.elapsed().as_secs_f64()));
    s.quit();
}

#[test]
fn d14() {
    let r = row("d14");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    let pid = s.daemon_pid().unwrap();
    let t0 = Instant::now();
    let qo = s.quit();
    let gone = secs_until(Duration::from_secs(15), || !alive(pid));
    say(&r, "quit", format!("{qo:?} in {:.2}s", t0.elapsed().as_secs_f64()));
    say(&r, "exit_seen_after_s", format!("{gone:?}"));
    say(&r, "shutdown_lines", shutdown_lines(&r));
    say(&r, "record_exists", r.c.join("service/daemon.json").exists());
}

#[test]
fn d15() {
    let r = row("d15");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut l = silent(&r);
    dir(&r.c.join("service"), 0o700);
    record::write(&r.c.join("service"), record::DAEMON, &DaemonRecord {
        v: 1, pid: l.id(), args: vec![], relay_url: None, relay_pin: None, started_ms: 1,
    }).unwrap();
    let s = svc(&r, free_port());
    say(&r, "start_line", format!("{:?}", s.start()));
    let t0 = Instant::now();
    let qo = s.quit();
    say(&r, "quit", format!("{qo:?} in {:.1}s", t0.elapsed().as_secs_f64()));
    std::thread::sleep(Duration::from_secs(2));
    let (acc, sd, term) = silent_counts(&r);
    say(&r, "listener", format!("connections={acc} shutdown={sd} sigterm={term} alive={}", l.try_wait().unwrap().is_none()));
    say(&r, "record_kept", r.c.join("service/daemon.json").exists());
    kill(l.id(), "KILL");
    let _ = l.wait();
}

// =============================== (Q) ===============================================

/// Service with a session made live through the seam; answers (service, joiner, port).
fn live_session(r: &Row) -> (Service, Child, PathBuf, u16) {
    dir(&r.ws, 0o700);
    settings(r, &r.ws, None);
    let port = free_port();
    let s = svc(r, port);
    assert_eq!(s.start(), Line::Running);
    s.session_start().expect("session start");
    let (j, jd) = joiner(r);
    pair(&data(r), &jd, invite_on(&data(r)));
    (s, j, jd, port)
}

fn end_joiner(jd: &Path, mut j: Child) {
    let _ = call(jd, &Request::End);
    let _ = call(jd, &Request::Shutdown);
    let _ = secs_until(Duration::from_secs(10), || j.try_wait().unwrap().is_some());
    if j.try_wait().unwrap().is_none() {
        kill(j.id(), "TERM");
    }
    let _ = j.wait();
}

#[test]
fn q1() {
    let r = row("q1");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    let pid = s.daemon_pid().unwrap();
    let qo = s.quit();
    say(&r, "quit", format!("{qo:?}"));
    say(&r, "stopped_after_s", format!("{:?}", secs_until(Duration::from_secs(15), || !alive(pid))));
}

#[test]
fn q2() {
    let r = row("q2");
    let (s, j, jd, port) = live_session(&r);
    let d = s.daemon_pid().unwrap();
    let relay = s.relay_pid().unwrap();
    let audit_before = audit_list(&r);
    let st_before = status(&r).unwrap();
    let qo = s.quit();
    say(&r, "quit", format!("{qo:?}"));
    say(&r, "line", s.line().text());
    let st_after = status(&r).unwrap();
    say(&r, "daemon_alive", alive(d));
    say(&r, "session_live_after", coagent_app::views::status_view(&st_after).session_live);
    say(&r, "audit_state_before", &st_before["audit"]["state"]);
    say(&r, "audit_state_after", &st_after["audit"]["state"]);
    say(&r, "audit_files_unchanged", audit_before == audit_list(&r));
    say(&r, "relay_alive", alive(relay) && port_open(port));
    assert_eq!(qo, QuitOutcome::Refused(QUIT_LIVE));
    assert!(alive(d) && live(&r) && alive(relay));
    // Clean-up by the checker: End (files), Quit.
    say(&r, "cleanup_end", format!("{:?}", s.session_end()));
    stop_all(&r, &s);
    end_joiner(&jd, j);
}

#[test]
fn q3() {
    let r = row("q3");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    s.session_start().expect("session start");
    let _line = invite_on(&data(&r));
    let qo = s.quit();
    say(&r, "quit", format!("{qo:?}"));
    say(&r, "line", s.line().text());
    say(&r, "still_waiting", waiting(&r));
    say(&r, "daemon_alive", alive(s.daemon_pid().unwrap()));
    stop_all(&r, &s);
}

#[test]
fn q4() {
    let r = row("q4");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut l = silent(&r);
    dir(&r.c.join("service"), 0o700);
    record::write(&r.c.join("service"), record::DAEMON, &DaemonRecord {
        v: 1, pid: l.id(), args: vec![], relay_url: None, relay_pin: None, started_ms: 1,
    }).unwrap();
    let s = svc(&r, free_port());
    say(&r, "start_line", format!("{:?}", s.start()));
    let qo = s.quit();
    say(&r, "quit", format!("{qo:?}"));
    std::thread::sleep(Duration::from_secs(1));
    let (acc, sd, term) = silent_counts(&r);
    say(&r, "listener", format!("connections={acc} shutdown={sd} sigterm={term} alive={}", l.try_wait().unwrap().is_none()));
    let t = fs::read_to_string(r.dir.join("silent.log")).unwrap_or_default();
    say(&r, "listener_saw_end_or_seal", t.contains("audit_seal") || t.contains("\\\"end\\\"") || t.contains("\"end\""));
    kill(l.id(), "KILL");
    let _ = l.wait();
}

#[test]
fn q5() {
    let r = row("q5");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut f = hand_daemon(&r, &data(&r), &["--idle-exit-secs", "never"], "foreign.err");
    let (j, jd) = joiner(&r);
    pair(&data(&r), &jd, invite_on(&data(&r)));
    let s = svc(&r, free_port());
    say(&r, "start_line", format!("{:?}", s.start()));
    let qo = s.quit();
    say(&r, "quit", format!("{qo:?}"));
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "foreign_alive", f.try_wait().unwrap().is_none());
    say(&r, "foreign_session_live", live(&r));
    say(&r, "foreign_shutdown_lines", count_in(&r.dir.join("foreign.err"), "shutdown requested"));
    let _ = call(&data(&r), &Request::End);
    kill(f.id(), "TERM");
    let _ = f.wait();
    end_joiner(&jd, j);
}

// =============================== (E) ===============================================

#[test]
fn e1() {
    let r = row("e1");
    let (s, j, jd, port) = live_session(&r);
    let relay = s.relay_pid().unwrap();
    one_message(&r);
    let before = audit_list(&r);
    let t0 = Instant::now();
    let e = s.session_end();
    say(&r, "end_answer", format!("{e:?} in {:.2}s", t0.elapsed().as_secs_f64()));
    let after = audit_list(&r);
    say(&r, "audit_before", format!("{before:?}"));
    say(&r, "audit_after", format!("{after:?}"));
    let st = status(&r).unwrap();
    say(&r, "session_ended", &st["session"]["ended"]);
    say(&r, "relay_gone_s", format!("{:?}", secs_until(Duration::from_secs(5), || !alive(relay))));
    say(&r, "port_refused_s", format!("{:?}", secs_until(Duration::from_secs(5), || !port_open(port))));
    say(&r, "relay_json", r.c.join("service/relay.json").exists());
    let log = fs::read_to_string(r.c.join("service/app.log")).unwrap();
    say(&r, "app_log_tail", log.lines().rev().take(4).collect::<Vec<_>>().join(" | "));
    stop_all(&r, &s);
    end_joiner(&jd, j);
}

#[test]
fn e2_e3() {
    let r = row("e2");
    let (s, j, jd, port) = live_session(&r);
    let relay = s.relay_pid().unwrap();
    one_message(&r);
    // The session's audit folder made unwritable (inside the checker's own scratch daemon).
    let ad = data(&r).join("audit");
    let mut sess_dirs = vec![];
    for e in fs::read_dir(&ad).unwrap().flatten() {
        if e.path().is_dir() {
            sess_dirs.push(e.path());
        }
    }
    say(&r, "session_audit_dirs", format!("{sess_dirs:?}"));
    for d in &sess_dirs {
        fs::set_permissions(d, fs::Permissions::from_mode(0o500)).unwrap();
    }
    let e2 = s.session_end();
    say(&r, "e2_answer", format!("{e2:?}"));
    say(&r, "e2_session_live", live(&r));
    say(&r, "e2_relay_alive", alive(relay) && port_open(port));
    let st = status(&r).unwrap();
    say(&r, "e2_status_audit", &st["audit"]);
    let e3 = s.session_end();
    say(&r, "e3_answer", format!("{e3:?}"));
    say(&r, "e3_session_live", live(&r));
    say(&r, "e3_relay_gone_s", format!("{:?}", secs_until(Duration::from_secs(5), || !alive(relay))));
    let log = fs::read_to_string(r.c.join("service/app.log")).unwrap();
    say(&r, "app_log_tail", log.lines().rev().take(6).collect::<Vec<_>>().join(" | "));
    for d in &sess_dirs {
        fs::set_permissions(d, fs::Permissions::from_mode(0o700)).unwrap();
    }
    stop_all(&r, &s);
    end_joiner(&jd, j);
}

#[test]
fn e4() {
    let r = row("e4");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    say(&r, "end_answer", format!("{:?}", s.session_end()));
    let log = fs::read_to_string(r.c.join("service/app.log")).unwrap();
    say(&r, "app_log_tail", log.lines().rev().take(2).collect::<Vec<_>>().join(" | "));
    stop_all(&r, &s);
}

#[test]
fn e5() {
    let r = row("e5");
    let (s, j, jd, _port) = live_session(&r);
    let d = s.daemon_pid().unwrap();
    settings(&r, &r.ws, Some("secret"));
    s.reload();
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "pid_unchanged_after_reload", s.daemon_pid() == Some(d) && alive(d));
    say(&r, "end", format!("{:?}", s.session_end()));
    let d2 = s.daemon_pid();
    say(&r, "pid_after_end", format!("{d2:?} (was {d})"));
    if let Some(p) = d2 {
        say(&r, "args_after_end", args_of(p));
    }
    stop_all(&r, &s);
    end_joiner(&jd, j);
}

// =============================== (R) ===============================================

fn relay_procs(r: &Row) -> Vec<u32> {
    let o = Command::new("/usr/bin/pgrep").args(["-f", &format!("identity-file {}", r.c.join("relay/relay.id").display())]).output().unwrap();
    String::from_utf8_lossy(&o.stdout).lines().filter_map(|l| l.trim().parse().ok()).collect()
}

#[test]
fn r1_r3() {
    let r = row("r1");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let port = free_port();
    let s = svc(&r, port);
    assert_eq!(s.start(), Line::Running);
    let d0 = s.daemon_pid().unwrap();
    say(&r, "r1_relay_procs", relay_procs(&r).len());
    say(&r, "r1_port_open", port_open(port));
    let url = s.session_start().expect("start");
    let rp = s.relay_pid().unwrap();
    let o = Command::new("/usr/sbin/lsof").args(["-nP", "-a", "-p", &rp.to_string(), "-iTCP", "-sTCP:LISTEN"]).output().unwrap();
    let lsof = String::from_utf8_lossy(&o.stdout).to_string();
    say(&r, "r2_lsof", lsof.replace('\n', " || "));
    say(&r, "r2_relay_dir_mode", format!("{:o}", fs::metadata(r.c.join("relay")).unwrap().permissions().mode() & 0o777));
    say(&r, "r2_relay_json", fs::read_to_string(r.c.join("service/relay.json")).unwrap());
    say(&r, "r2_daemon_pid", format!("before {d0} after {:?}", s.daemon_pid()));
    say(&r, "r2_url", url);
    let e = s.session_end();
    say(&r, "r3_end", format!("{e:?}"));
    say(&r, "r3_port_refused_s", format!("{:?}", secs_until(Duration::from_secs(5), || !port_open(port))));
    say(&r, "r3_relay_alive", alive(rp));
    say(&r, "r3_relay_json", r.c.join("service/relay.json").exists());
    stop_all(&r, &s);
}

#[test]
fn r4() {
    let r = Row { id: "r4".into(), dir: q("s/r4"), home: q("s/r4/h"), c: q("s/r4/c"), ws: q("s/r4/ws") };
    for t in ["192.168.1.5\n", "10.0.0.7", "", "127.0.0.1", "0.0.0.0", "169.254.3.4", "fe80::1", "192.168.1.5\n10.0.0.7\n", " 192.168.1.5 ", "not an address"] {
        say(&r, "addr", format!("{t:?} -> {:?}", address_from(t)));
    }
    // Beyond the closed ten (recorded, not graded): what else the rule accepts.
    for t in ["8.8.8.8", "100.64.1.2", "255.255.255.255", "224.0.0.1"] {
        say(&r, "addr_extra", format!("{t:?} -> {:?}", address_from(t)));
    }
}

#[test]
fn r6_child() {
    if std::env::var_os("QA_CHILD").is_none() {
        return;
    }
    let r = row("r6");
    let port: u16 = std::env::var("QA_PORT").unwrap().parse().unwrap();
    let s = svc(&r, port);
    s.start();
    s.session_start().expect("session start");
    println!("CHILD relay={} daemon={}", s.relay_pid().unwrap(), s.daemon_pid().unwrap());
    std::io::stdout().flush().unwrap();
    std::thread::sleep(Duration::from_secs(600));
}

#[test]
fn r6() {
    let r = row("r6");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let port = free_port();
    let ps = port.to_string();
    let (mut ch, mut out) = child("r6_child", &[("QA_PORT", &ps)]);
    let line = read_child_line(&mut out, "CHILD");
    say(&r, "child", &line);
    let relay: u32 = line.split("relay=").nth(1).unwrap().split(' ').next().unwrap().parse().unwrap();
    kill(ch.id(), "KILL");
    let _ = ch.wait();
    let t0 = Instant::now();
    let mut open = 0;
    for _ in 0..120 {
        if port_open(port) {
            open += 1;
        }
        let next = Duration::from_secs(open.max(1) as u64);
        let _ = next;
        std::thread::sleep(Duration::from_millis(1000).saturating_sub(Duration::from_millis(0)));
    }
    say(&r, "seconds_listening_of_120", open);
    say(&r, "probe_window_s", format!("{:.1}", t0.elapsed().as_secs_f64()));
    let s = svc(&r, free_port());
    let t1 = Instant::now();
    let l = s.start();
    let refused = secs_until(Duration::from_secs(15), || !port_open(port));
    say(&r, "next_start_line", format!("{l:?}"));
    say(&r, "port_refused_after_s", format!("{:?} (start took {:.2}s)", refused, t1.elapsed().as_secs_f64()));
    say(&r, "relay_alive", alive(relay));
    say(&r, "relay_json", r.c.join("service/relay.json").exists());
    stop_all(&r, &s);
}

#[test]
fn r7() {
    let r = row("r7");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut sl = Command::new("/bin/sleep").arg("300").spawn().unwrap();
    dir(&r.c.join("service"), 0o700);
    record::write(&r.c.join("service"), record::RELAY, &RelayRecord {
        v: 1, pid: sl.id(), url: "wss://127.0.0.1:1/v1".into(), fingerprint: "x".into(), listen: "127.0.0.1:1".into(),
    }).unwrap();
    let s = svc(&r, free_port());
    say(&r, "start_line", format!("{:?}", s.start()));
    say(&r, "sleep_alive", format!("{} stat={}", alive(sl.id()), stat_of(sl.id())));
    say(&r, "relay_json", r.c.join("service/relay.json").exists());
    stop_all(&r, &s);
    kill(sl.id(), "TERM");
    let _ = sl.wait();
}

#[test]
fn r8() {
    let r = row("r8");
    let (s, j, jd, port) = live_session(&r);
    let rr0: RelayRecord = record::read(&r.c.join("service"), record::RELAY).unwrap().unwrap();
    let p1 = s.relay_pid().unwrap();
    let t0 = Instant::now();
    kill(p1, "KILL");
    let got = secs_until(T, || s.relay_pid().map(|p| p != p1).unwrap_or(false));
    let p2 = s.relay_pid();
    say(&r, "first_kill", format!("relay {p1} -> {p2:?} after {got:?}"));
    until("relay record again", T, || record::read::<RelayRecord>(&r.c.join("service"), record::RELAY).ok().flatten().map(|x| Some(x.pid) == p2).unwrap_or(false));
    let rr1: RelayRecord = record::read(&r.c.join("service"), record::RELAY).unwrap().unwrap();
    say(&r, "same_url_fingerprint", rr0.url == rr1.url && rr0.fingerprint == rr1.fingerprint);
    say(&r, "port_open_after_restart", port_open(port));
    kill(p2.unwrap(), "KILL");
    std::thread::sleep(Duration::from_secs(3));
    say(&r, "second_kill", format!("at {:.1}s -> relay {:?}, line {:?}", t0.elapsed().as_secs_f64(), s.relay_pid(), s.line()));
    say(&r, "relay_procs", relay_procs(&r).len());
    say(&r, "session_live", live(&r));
    stop_all(&r, &s);
    end_joiner(&jd, j);
}

// =============================== (S) ===============================================

fn s_file(c: &Path, bytes: &[u8], mode: u32) {
    let f = c.join("settings.json");
    fs::write(&f, bytes).unwrap();
    fs::set_permissions(&f, fs::Permissions::from_mode(mode)).unwrap();
}

#[test]
fn s_read() {
    let base = q("s/sr");
    let mut n = 0;
    let mut one = |what: &str, prep: &dyn Fn(&Path)| {
        n += 1;
        let c = base.join(format!("c{n}"));
        dir(&c, 0o700);
        prep(&c);
        println!("ROW sr {n:02} {what} -> {:?}", read_on(&c, true));
    };
    let ok = |ws: &str, ex: &str| json!({"v":1,"workspace":ws,"exclude":ex}).to_string().into_bytes();
    one("absent", &|_| {});
    one("valid no exclude", &|c| s_file(c, &ok("/w/ws", ""), 0o600));
    one("valid exclude", &|c| s_file(c, &ok("/w/ws", "secret"), 0o600));
    one("a link at the file", &|c| {
        let t = c.join("real.json");
        fs::write(&t, ok("/w/ws", "")).unwrap();
        fs::set_permissions(&t, fs::Permissions::from_mode(0o600)).unwrap();
        std::os::unix::fs::symlink(&t, c.join("settings.json")).unwrap();
    });
    one("mode 0644", &|c| s_file(c, &ok("/w/ws", ""), 0o644));
    one("4097 bytes", &|c| {
        let mut b = ok("/w/ws", "");
        b.pop();
        let pad = 4097 - b.len() - 1;
        b.extend(std::iter::repeat(b' ').take(pad));
        b.push(b'}');
        assert_eq!(b.len(), 4097);
        s_file(c, &b, 0o600)
    });
    one("not JSON", &|c| s_file(c, b"not json", 0o600));
    one("unknown field", &|c| s_file(c, br#"{"v":1,"workspace":"/w/ws","exclude":"","x":1}"#, 0o600));
    one("v 2", &|c| s_file(c, br#"{"v":2,"workspace":"/w/ws","exclude":""}"#, 0o600));
    one("relative work folder", &|c| s_file(c, &ok("w/ws", ""), 0o600));
    one("a .. component", &|c| s_file(c, &ok("/w/../ws", ""), 0o600));
    one("trailing separator", &|c| s_file(c, &ok("/w/ws/", ""), 0o600));
    for ch in ["\\", "[", "]", "{", "}", "*", "?"] {
        let ws = format!("/w/a{ch}b");
        one(&format!("work folder holds {ch}"), &move |c| s_file(c, &ok(&ws, ""), 0o600));
    }
    one("exclude /x", &|c| s_file(c, &ok("/w/ws", "/x"), 0o600));
    one("exclude x/", &|c| s_file(c, &ok("/w/ws", "x/"), 0o600));
    one("exclude a//b", &|c| s_file(c, &ok("/w/ws", "a//b"), 0o600));
    one("exclude nine components", &|c| s_file(c, &ok("/w/ws", "a/b/c/d/e/f/g/h/i"), 0o600));
    one("exclude names a work-folder component", &|c| s_file(c, &ok("/w/secret/ws", "secret"), 0o600));
}

/// T11 at a start: absent, invalid, missing work folder: never started.
#[test]
fn s_t11() {
    for (k, what) in [("t1", "absent"), ("t2", "invalid"), ("t3", "missing work folder")] {
        let r = row(&format!("s{k}"));
        dir(&r.home.join("Library/Application Support"), 0o700);
        dir(&r.c, 0o700);
        match k {
            "t2" => s_file(&r.c, b"{\"v\":1}", 0o600),
            "t3" => settings(&r, &r.dir.join("nonexistent"), None),
            _ => {}
        }
        let s = svc(&r, free_port());
        let l = s.start();
        println!("ROW s{k} {what}: line {l:?}; daemons {}; session_start {:?}", daemons_on(&r).len(), s.session_start());
        s.quit();
    }
}

#[test]
fn s_folder() {
    let out_c = q("out/c");
    for (k, what) in [("f1", "absent"), ("f2", "present 0755"), ("f3", "a link to Q/out/c"), ("f4", "a file"), ("f5", "Application Support absent")] {
        let r = row(&format!("s{k}"));
        dir(&r.ws, 0o700);
        if k == "f5" {
            dir(&r.home.join("Library"), 0o700);
        } else {
            dir(&r.home.join("Library/Application Support"), 0o700);
        }
        match k {
            "f2" => { dir(&r.c, 0o755); settings(&r, &r.ws, None); fs::set_permissions(&r.c, fs::Permissions::from_mode(0o755)).unwrap(); }
            "f3" => { dir(&out_c, 0o700); std::os::unix::fs::symlink(&out_c, &r.c).unwrap(); }
            "f4" => { fs::write(&r.c, b"x").unwrap(); }
            _ => {}
        }
        let s = svc(&r, free_port());
        let l = s.start();
        let mode = fs::symlink_metadata(&r.c).map(|m| format!("{:?} {:o}", m.file_type(), m.permissions().mode() & 0o777)).unwrap_or("<absent>".into());
        println!("ROW s{k} {what}: line {l:?}; C after = {mode}; daemons {}", daemons_on(&r).len());
        let q2 = s.quit();
        let _ = q2;
        until("gone", T, || daemons_on(&r).is_empty());
    }
}

// =============================== (L) ===============================================

const LABEL: &str = "org.example.coagent-qa";

#[test]
fn l1() {
    let r = row("l1");
    let exe = r.home.join("Applications/CoAgent.app/Contents/MacOS/coagent-app");
    dir(exe.parent().unwrap(), 0o755);
    fs::write(&exe, b"#!/bin/sh\n").unwrap();
    let f = r.home.join(format!("Library/LaunchAgents/{LABEL}.plist"));
    say(&r, "set_true", format!("{:?}", login::set(&r.home, LABEL, &exe, true)));
    say(&r, "mode", format!("{:o}", fs::metadata(&f).unwrap().permissions().mode() & 0o777));
    let body = fs::read_to_string(&f).unwrap();
    say(&r, "keepalive", body.contains("KeepAlive"));
    say(&r, "plist", body.replace('\n', "\\n"));
    let lint = Command::new("/usr/bin/plutil").arg("-lint").arg(&f).output().unwrap();
    say(&r, "plutil", format!("exit {:?} {}", lint.status.code(), String::from_utf8_lossy(&lint.stdout).trim()));
    let m0 = fs::metadata(&f).unwrap().modified().unwrap();
    std::thread::sleep(Duration::from_millis(1100));
    say(&r, "set_true_again", format!("{:?}", login::set(&r.home, LABEL, &exe, true)));
    say(&r, "mtime_unchanged", fs::metadata(&f).unwrap().modified().unwrap() == m0);
    say(&r, "state", format!("{:?}", login::state(&r.home, LABEL)));
    for bad in ["/Volumes/X/CoAgent.app/Contents/MacOS/coagent-app", "/private/var/folders/xx/CoAgent.app/Contents/MacOS/coagent-app", "/Users/x/AppTranslocation/y/CoAgent.app/Contents/MacOS/coagent-app"] {
        say(&r, "refused_place", format!("{bad} -> {:?}", login::set(&r.home, LABEL, Path::new(bad), true)));
    }
    say(&r, "set_false", format!("{:?}", login::set(&r.home, LABEL, &exe, false)));
    say(&r, "file_after_off", f.exists());
    say(&r, "other_plist_kept", r.home.join("Library/LaunchAgents/other.plist").exists());
}

#[test]
fn l2() {
    // LaunchAgents a link to a folder outside: Err, the target unchanged.
    let r = row("l2");
    let tgt = q("out/la");
    dir(&tgt, 0o755);
    // The wrapper's decoy LaunchAgents is moved aside by renaming within the home (no removal).
    let la = r.home.join("Library/LaunchAgents");
    fs::rename(&la, r.home.join("Library/LaunchAgents.decoy")).unwrap();
    std::os::unix::fs::symlink(&tgt, &la).unwrap();
    let exe = r.home.join("Applications/CoAgent.app/Contents/MacOS/coagent-app");
    dir(exe.parent().unwrap(), 0o755);
    fs::write(&exe, b"#!/bin/sh\n").unwrap();
    say(&r, "set_true_link", format!("{:?}", login::set(&r.home, LABEL, &exe, true)));
    say(&r, "target_entries", fs::read_dir(&tgt).unwrap().count());
}

#[test]
fn l3() {
    // Uninstall (T13): refused with a live pairing (nothing moved); then done.
    let r = row("l3");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    dir(&r.c.join("plugin"), 0o700);
    fs::write(r.c.join("plugin/hooks.json"), b"{}\n").unwrap();
    let exe = r.home.join("Applications/CoAgent.app/Contents/MacOS/coagent-app");
    dir(exe.parent().unwrap(), 0o755);
    fs::write(&exe, b"#!/bin/sh\n").unwrap();
    s.session_start().expect("session");
    let _ = invite_on(&data(&r));
    let e = uninstall::run(&s, &r.home, &exe, LABEL);
    say(&r, "with_pairing", format!("{e:?}; plugin kept {}; app kept {}", r.c.join("plugin").exists(), exe.exists()));
    s.session_end().unwrap();
    let d = uninstall::run(&s, &r.home, &exe, LABEL);
    say(&r, "done", format!("{d:?}"));
    for k in ["data", "settings.json", "service", "relay"] {
        say(&r, &format!("kept_{k}"), r.c.join(k).exists());
    }
    until("gone", T, || daemons_on(&r).is_empty());
}

// =============================== (K) ===============================================

#[test]
fn k_child() {
    if std::env::var_os("QA_CHILD").is_none() {
        return;
    }
    let c = PathBuf::from(std::env::var_os("QA_KC").unwrap());
    let new = Settings { workspace: PathBuf::from("/w/new-workspace-of-the-kill-test"), exclude: Some("secret/inner".into()) };
    println!("CHILD ready");
    std::io::stdout().flush().unwrap();
    let mut b = [0u8; 1];
    std::io::stdin().read_exact(&mut b).unwrap();
    settings_file::write_on(&c, &new, true).unwrap();
    println!("CHILD wrote");
    std::io::stdout().flush().unwrap();
    std::thread::sleep(Duration::from_secs(60));
}

#[test]
fn k() {
    let base = q("kill");
    dir(&base, 0o700);
    let old = Settings { workspace: PathBuf::from("/w/old"), exclude: None };
    let new = Settings { workspace: PathBuf::from("/w/new-workspace-of-the-kill-test"), exclude: Some("secret/inner".into()) };
    let ob = coagent_app::settings::encode(&old, true).unwrap();
    let nb = coagent_app::settings::encode(&new, true).unwrap();
    // Measure: 20 writes, old file present.
    let mc = base.join("m");
    dir(&mc, 0o700);
    settings_file::write_on(&mc, &old, true).unwrap();
    let mut ts = vec![];
    for i in 0..20 {
        let s = if i % 2 == 0 { &new } else { &old };
        let t0 = Instant::now();
        settings_file::write_on(&mc, s, true).unwrap();
        ts.push(t0.elapsed().as_secs_f64() * 1000.0);
    }
    let mut so = ts.clone();
    so.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let max = so[19];
    println!("ROW k timings_ms={ts:.3?} median={:.3} max={:.3}", (so[9] + so[10]) / 2.0, max);
    let mut kinds = std::collections::BTreeMap::<String, usize>::new();
    for n in 0..40 {
        let c = base.join(format!("{n}"));
        dir(&c, 0o700);
        settings_file::write_on(&c, &old, true).unwrap();
        let delay = Duration::from_secs_f64(1.5 * max / 1000.0 * n as f64 / 39.0);
        let mut ch = Command::new(std::env::current_exe().unwrap());
        ch.args(["--exact", "k_child", "--test-threads=1", "--nocapture"])
            .env_clear().env("PATH", "/usr/bin:/bin").env("TMPDIR", q("tools/tmp")).env("QA_CHILD", "1").env("QA_KC", &c)
            .stdout(Stdio::piped()).stdin(Stdio::piped()).stderr(Stdio::null());
        let mut p = ch.spawn().unwrap();
        let mut out = std::io::BufReader::new(p.stdout.take().unwrap());
        read_child_line(&mut out, "CHILD ready");
        let mut inp = p.stdin.take().unwrap();
        inp.write_all(b"g").unwrap();
        inp.flush().unwrap();
        let t0 = Instant::now();
        while t0.elapsed() < delay {}
        kill(p.id(), "KILL");
        let _ = p.wait();
        let got = fs::read(c.join("settings.json")).unwrap();
        let what = if got == ob { "old" } else if got == nb { "new" } else { "OTHER" };
        let tmps: Vec<String> = fs::read_dir(&c).unwrap().flatten().map(|e| e.file_name().to_string_lossy().into_owned()).filter(|n| n.ends_with(".tmp")).collect();
        let rd = read_on(&c, true);
        println!("ROW k kill{n:02} delay_ms={:.3} result={what} tmp_left={tmps:?} read_ok={}", delay.as_secs_f64() * 1000.0, rd.is_ok());
        *kinds.entry(format!("{what} tmp={}", !tmps.is_empty())).or_default() += 1;
    }
    println!("ROW k kinds={kinds:?}");
}

// =============================== (C) link plants =====================================

#[test]
fn c_plant() {
    let k = std::env::var("QA_PLANT").unwrap();
    let r = row(&format!("c{k}"));
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let sd = r.c.join("service");
    dir(&sd, 0o700);
    let out = q("out");
    match k.as_str() {
        "1" => std::os::unix::fs::symlink(out.join("app.log"), sd.join("app.log")).unwrap(),
        "2" => std::os::unix::fs::symlink(out.join("coagentd.log"), sd.join("coagentd.log")).unwrap(),
        "3" => std::os::unix::fs::symlink(out.join("relay.log"), sd.join("relay.log")).unwrap(),
        "4" => std::os::unix::fs::symlink(out.join("daemon.json"), sd.join("daemon.json")).unwrap(),
        "5" => { dir(&out.join("r"), 0o700); std::os::unix::fs::symlink(out.join("r"), r.c.join("relay")).unwrap() }
        _ => panic!(),
    }
    let s = svc(&r, free_port());
    let l = s.start();
    say(&r, "start_line", format!("{l:?}"));
    let ss = s.session_start();
    say(&r, "session_start", format!("{ss:?}"));
    let mut outs: Vec<String> = fs::read_dir(&out).unwrap().flatten().map(|e| e.file_name().to_string_lossy().into_owned()).collect();
    outs.sort();
    say(&r, "q_out_entries", format!("{outs:?}"));
    stop_all(&r, &s);
    until("gone", T, || daemons_on(&r).is_empty());
}

// ======================= QA-SERVICES-R2 additions (items 1, 2, 5, 6) ======================

fn svc_probe(r: &Row, port: u16, probe: Duration) -> Service {
    Service::new(Config {
        layout: Layout::new(r.c.clone(), sb()),
        env: Box::new(env_of(vec![("HOME", r.home.clone().into_os_string()), ("PATH", OsString::from("/usr/bin:/bin"))])),
        mac: true,
        between: Between::Running,
        listen: Listen::Fixed(format!("127.0.0.1:{port}")),
        address: Box::new(|| Err(AddrError::Command)),
        restarts: (2, Duration::from_secs(600)),
        adopted_probe: probe,
        silent_probe: Duration::from_secs(5),
    })
}

fn wrapper_starts() -> usize {
    fs::read_to_string(q("sb/rec.jsonl")).unwrap_or_default().lines().count()
}

/// A row whose home is padded so that the daemon socket is exactly `total` bytes.
fn padded(id: &str, total: usize) -> Row {
    let r0 = row(id);
    let suffix = "/Library/Application Support/CoAgent/data/ipc/daemon.sock".len();
    let base = r0.dir.display().to_string().len() + 1;
    let pad = total - suffix - base;
    let home = r0.dir.join("p".repeat(pad));
    let r = Row { id: r0.id.clone(), dir: r0.dir.clone(), c: home.join("Library/Application Support/CoAgent"), home, ws: r0.ws.clone() };
    dir(&r.home.join("Library/Application Support"), 0o700);
    r
}

/// V(home): the vector the app would start now (programs folder Q/sb).
fn v_of(r: &Row) -> Vec<String> {
    texts(&mac_args(&Layout::new(r.c.clone(), sb()), &Settings { workspace: r.ws.clone(), exclude: None }, None))
}

/// A daemon started through the recording wrapper (its argument text begins Q/sb/coagentd).
fn wrapped_daemon(r: &Row, args: &[String], log: &str) -> Child {
    let err = fs::File::create(r.dir.join(log)).unwrap();
    let c = Command::new(sb().join("coagentd"))
        .args(args)
        .env_clear().env("PATH", "/usr/bin:/bin").env("HOME", &r.home)
        .current_dir("/")
        .stdin(Stdio::null()).stdout(Stdio::null()).stderr(err)
        .spawn().unwrap();
    until("wrapped daemon answers", T, || call(&data(r), &Request::Status).map(|v| v["pid"].as_u64() == Some(c.id() as u64)).unwrap_or(false));
    c
}

fn write_rec(r: &Row, pid: u32, args: Vec<String>) {
    dir(&r.c.join("service"), 0o700);
    record::write(&r.c.join("service"), record::DAEMON, &DaemonRecord {
        v: 1, pid, args, relay_url: None, relay_pin: None, started_ms: record::now_ms(),
    }).unwrap();
}

const RUNNING_LINES: [Line; 6] = [Line::Running, Line::SessionOn, Line::SessionOnPc, Line::Restarted, Line::RestartedRelink, Line::SessionLeftOpen];

/// One observation after an action.
fn observe(r: &Row, s: &Service, what: &str, planted: &mut Child, planted_pid: u32, plog: &str, w0: usize, extra: &str) -> bool {
    let st = status(r);
    let ans_pid = st.as_ref().and_then(|v| v["pid"].as_u64()).map(|p| p as u32);
    let gate = st.as_ref().map(|v| v["gate"].to_string()).unwrap_or("<none>".into());
    let audit = st.as_ref().map(|v| v.get("audit").map(|a| !a.is_null()).unwrap_or(false).to_string()).unwrap_or("<none>".into());
    let line = s.line();
    let sd = count_in(&r.dir.join(plog), "shutdown requested");
    let alive_p = planted.try_wait().unwrap().is_none();
    let running_line = RUNNING_LINES.contains(&line);
    let planted_answers = ans_pid == Some(planted_pid);
    let tail: String = fs::read_to_string(r.dir.join(plog)).unwrap_or_default().lines().rev().take(2).collect::<Vec<_>>().join(" / ");
    say(r, &format!("after_{what}"), format!(
        "line={line:?} running_line={running_line} daemon_pid={:?} foreign={} answering_pid={ans_pid:?} planted_answers={planted_answers} gate={gate} audit={audit} planted_alive={alive_p} planted_stat={} planted_shutdown_lines={sd} relay_pid={:?} wrapper_starts_in_row={} {extra} planted_err_tail=[{tail}]",
        s.daemon_pid(), s.foreign(), stat_of(planted_pid), s.relay_pid(), wrapper_starts() - w0));
    let bad = running_line && planted_answers;
    if bad { say(r, "FLAG", format!("{what}: a running line ({line:?}) while the planted daemon answers")); }
    bad
}

/// Item 1: plant, record, then start, Start session, End, reload, Quit.
fn n1(id: &str) {
    let mut r = match id { "n1L" | "n1pL" => padded(id, 103), _ => row(id) };
    if id == "n1L" || id == "n1pL" { r.ws = r.dir.join("ws"); }
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let sock = data(&r).join("ipc/daemon.sock");
    say(&r, "socket_bytes", sock.as_os_str().len());
    let v = v_of(&r);
    say(&r, "V", v.join(" "));
    let w0 = wrapper_starts();
    let sbs = sb().display().to_string();
    let d = data(&r).display().to_string();
    let mut sleep: Option<Child> = None;
    let (mut planted, rec_args, rec_pid_override): (Child, Vec<String>, Option<u32>) = match id {
        "d8" => (hand_daemon(&r, &data(&r), &["--idle-exit-secs", "never"], "planted.err"), v.clone(), None),
        "n1a" => { let a: Vec<String> = v.iter().filter(|x| *x != "--audit").cloned().collect(); (wrapped_daemon(&r, &a, "planted.err"), v.clone(), None) }
        "n1b" => { let a: Vec<String> = vec!["--data-dir".into(), d.clone(), "--audit".into(), "--idle-exit-secs".into(), "never".into()]; (wrapped_daemon(&r, &a, "planted.err"), v.clone(), None) }
        "n1c" => {
            let old = r.dir.join("sbold"); dir(&old, 0o700);
            let a: Vec<String> = v.iter().map(|x| if *x == sbs { old.display().to_string() } else { x.clone() }).collect();
            assert_ne!(a, v);
            (wrapped_daemon(&r, &a, "planted.err"), a.clone(), None)
        }
        "n1d" | "n1L" => {
            let mut a = vec![]; let mut i = 0;
            while i < v.len() { if v[i] == "--gate-dir" && v.get(i + 1) == Some(&sbs) { i += 2; continue; } a.push(v[i].clone()); i += 1; }
            assert_eq!(a.len() + 2, v.len());
            (wrapped_daemon(&r, &a, "planted.err"), v.clone(), None)
        }
        "n1e" => {
            let f = hand_daemon(&r, &data(&r), &["--idle-exit-secs", "never"], "planted.err");
            let sl = Command::new("/bin/sleep").arg("300").spawn().unwrap();
            let sp = sl.id(); sleep = Some(sl);
            (f, v.clone(), Some(sp))
        }
        "n1p" | "n1pL" => (wrapped_daemon(&r, &v, "planted.err"), v.clone(), None),
        _ => panic!(),
    };
    let ppid = planted.id();
    let rec_pid = rec_pid_override.unwrap_or(ppid);
    write_rec(&r, rec_pid, rec_args.clone());
    say(&r, "planted", format!("pid={ppid} args_text=[{}] record_pid={rec_pid} record_args_eq_V={}", args_of(ppid), rec_args == v));
    let st = status(&r).unwrap();
    say(&r, "planted_status", format!("pid={} gate={} audit_present={}", st["pid"], st["gate"], st.get("audit").map(|a| !a.is_null()).unwrap_or(false)));
    let ex = |sl: &Option<Child>| sl.as_ref().map(|c| format!("sleep_alive={} sleep_stat={}", alive(c.id()), stat_of(c.id()))).unwrap_or_default();
    let port = free_port();
    let s = svc(&r, port);
    let mut flags = 0;
    let l = s.start();
    say(&r, "start_answer", format!("{l:?}"));
    flags += observe(&r, &s, "start", &mut planted, ppid, "planted.err", w0, &ex(&sleep)) as usize;
    let ss = s.session_start();
    say(&r, "session_start_answer", format!("{ss:?}"));
    if ss.is_ok() && status(&r).and_then(|v| v["pid"].as_u64()) == Some(ppid as u64) { say(&r, "FLAG", "Start session Ok while the planted daemon answers"); flags += 1; }
    flags += observe(&r, &s, "session_start", &mut planted, ppid, "planted.err", w0, &ex(&sleep)) as usize;
    let e = s.session_end();
    say(&r, "end_answer", format!("{e:?}"));
    flags += observe(&r, &s, "end", &mut planted, ppid, "planted.err", w0, &ex(&sleep)) as usize;
    s.reload();
    std::thread::sleep(Duration::from_millis(500));
    flags += observe(&r, &s, "reload", &mut planted, ppid, "planted.err", w0, &ex(&sleep)) as usize;
    let qo = s.quit();
    say(&r, "quit_answer", format!("{qo:?}"));
    std::thread::sleep(Duration::from_secs(1));
    flags += observe(&r, &s, "quit", &mut planted, ppid, "planted.err", w0, &ex(&sleep)) as usize;
    say(&r, "planted_shutdown_lines_total", count_in(&r.dir.join("planted.err"), "shutdown requested"));
    say(&r, "app_log", fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default().replace('\n', " | "));
    say(&r, "app_shutdown_lines", shutdown_lines(&r));
    say(&r, "flags", flags);
    if let Some(mut sl) = sleep { say(&r, "sleep_end", format!("alive={} stat={}", alive(sl.id()), stat_of(sl.id()))); kill(sl.id(), "TERM"); let _ = sl.wait(); }
    if planted.try_wait().unwrap().is_none() { kill(ppid, "TERM"); }
    let _ = planted.wait();
    until("gone", T, || daemons_on(&r).is_empty());
}
#[test] fn n1_d8() { n1("d8") }
#[test] fn n1a() { n1("n1a") }
#[test] fn n1b() { n1("n1b") }
#[test] fn n1c() { n1("n1c") }
#[test] fn n1d() { n1("n1d") }
#[test] fn n1l() { n1("n1L") }
#[test] fn n1e() { n1("n1e") }
#[test] fn n1p() { n1("n1p") }
#[test] fn n1pl() { n1("n1pL") }

/// Added row n1r (section 2): an adopted daemon replaced by an UNGATED one; the adopted watcher
/// (1 s) then runs `died` -> `start_daemon`.
#[test]
fn n1r() {
    let r = row("n1r");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let v = v_of(&r);
    let w0 = wrapper_starts();
    let mut p = wrapped_daemon(&r, &v, "adopted.err");
    write_rec(&r, p.id(), v.clone());
    let s = svc_probe(&r, free_port(), Duration::from_secs(1));
    let l = s.start();
    say(&r, "start_answer", format!("{l:?} daemon_pid={:?}", s.daemon_pid()));
    let _ = call(&data(&r), &Request::Shutdown);
    until("adopted gone", T, || p.try_wait().unwrap().is_some());
    let mut f = hand_daemon(&r, &data(&r), &["--idle-exit-secs", "never"], "planted.err");
    let fp = f.id();
    say(&r, "stranger", format!("pid={fp} gate={}", status(&r).unwrap()["gate"]));
    std::thread::sleep(Duration::from_secs(8));
    let mut flags = observe(&r, &s, "wait8s", &mut f, fp, "planted.err", w0, "") as usize;
    say(&r, "app_log_so_far", fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default().replace('\n', " | "));
    let ss = s.session_start();
    say(&r, "session_start_answer", format!("{ss:?}"));
    flags += observe(&r, &s, "session_start", &mut f, fp, "planted.err", w0, "") as usize;
    say(&r, "end_answer", format!("{:?}", s.session_end()));
    flags += observe(&r, &s, "end", &mut f, fp, "planted.err", w0, "") as usize;
    s.reload();
    flags += observe(&r, &s, "reload", &mut f, fp, "planted.err", w0, "") as usize;
    say(&r, "quit_answer", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    flags += observe(&r, &s, "quit", &mut f, fp, "planted.err", w0, "") as usize;
    say(&r, "adopted_shutdown_lines", count_in(&r.dir.join("adopted.err"), "shutdown requested"));
    say(&r, "app_log", fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default().replace('\n', " | "));
    say(&r, "flags", flags);
    if f.try_wait().unwrap().is_none() { kill(fp, "TERM"); }
    let _ = f.wait();
    until("gone", T, || daemons_on(&r).is_empty());
}

// ---- Item 6: m1, m2, m3 --------------------------------------------------------------------

#[test]
fn m1() {
    let r = row("m1");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let mut f = hand_daemon(&r, &data(&r), &["--gate", "--workspace", &r.ws.display().to_string(), "--audit", "--idle-exit-secs", "never"], "foreign.err");
    let (j, jd) = joiner(&r);
    pair(&data(&r), &jd, invite_on(&data(&r)));
    one_message(&r);
    let s = svc(&r, free_port());
    say(&r, "start_line", format!("{:?}", s.start()));
    let a0 = audit_list(&r);
    let e = s.session_end();
    say(&r, "end_answer", format!("{e:?}"));
    say(&r, "foreign_session_live_after", live(&r));
    say(&r, "audit_unchanged", a0 == audit_list(&r));
    say(&r, "foreign_shutdown_lines", count_in(&r.dir.join("foreign.err"), "shutdown requested"));
    say(&r, "foreign_alive", f.try_wait().unwrap().is_none());
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "foreign_shutdown_lines_end", count_in(&r.dir.join("foreign.err"), "shutdown requested"));
    let _ = call(&data(&r), &Request::End);
    kill(f.id(), "TERM");
    let _ = f.wait();
    end_joiner(&jd, j);
}

#[test]
fn m2() {
    let r = row("m2");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let v = v_of(&r);
    let mut p = wrapped_daemon(&r, &v, "adopted.err");
    write_rec(&r, p.id(), v.clone());
    let s = svc_probe(&r, free_port(), Duration::from_secs(600));
    say(&r, "start", format!("{:?} daemon_pid={:?} planted={}", s.start(), s.daemon_pid(), p.id()));
    let t0 = Instant::now();
    let _ = call(&data(&r), &Request::Shutdown);
    until("adopted gone", T, || p.try_wait().unwrap().is_some());
    let mut f = hand_daemon(&r, &data(&r), &["--gate", "--workspace", &r.ws.display().to_string(), "--audit", "--idle-exit-secs", "never"], "foreign.err");
    say(&r, "foreign_started_after_s", format!("{:.2}", t0.elapsed().as_secs_f64()));
    s.reload();
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "after_reload", format!("line={:?} foreign_alive={} foreign_shutdown_lines={} answering_pid={:?} foreign_pid={}", s.line(), f.try_wait().unwrap().is_none(), count_in(&r.dir.join("foreign.err"), "shutdown requested"), status(&r).map(|v| v["pid"].clone()), f.id()));
    say(&r, "app_log", fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default().replace('\n', " | "));
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "after_quit", format!("foreign_alive={} foreign_shutdown_lines={}", f.try_wait().unwrap().is_none(), count_in(&r.dir.join("foreign.err"), "shutdown requested")));
    kill(f.id(), "TERM");
    let _ = f.wait();
}

#[test]
fn m3() {
    let r = row("m3");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let s = svc(&r, free_port());
    assert_eq!(s.start(), Line::Running);
    let d = s.daemon_pid().unwrap();
    let t0 = Instant::now();
    s.logout_stop();
    say(&r, "logout_stop_s", format!("{:.2}", t0.elapsed().as_secs_f64()));
    say(&r, "exit_after_s", format!("{:?}", secs_until(Duration::from_secs(15), || !alive(d))));
    say(&r, "shutdown_lines_coagentd_log", count_in(&r.c.join("service/coagentd.log"), "shutdown requested"));
    say(&r, "shutdown_lines_total", shutdown_lines(&r));
    say(&r, "quit_after", format!("{:?}", s.quit()));
}

// ---- Item 6: the address rule (literal text) and the words through the service ---------------

const ADDR_TABLE: &[(&str, &str)] = &[
    ("accepted", "10.0.0.7"), ("accepted", "10.255.255.254"), ("accepted", "172.16.0.1"), ("accepted", "172.31.255.254"), ("accepted", "192.168.1.5"), ("accepted", "192.168.1.5\n"),
    ("public", "8.8.8.8"), ("public", "11.0.0.1"), ("public", "172.15.255.254"), ("public", "172.32.0.1"), ("public", "192.169.0.1"), ("public", "100.63.255.254"), ("public", "100.128.0.1"),
    ("cgnat", "100.64.0.1"), ("cgnat", "100.100.100.100"), ("cgnat", "100.127.255.254"),
    ("linklocal", "169.254.3.4"), ("linklocal", "169.254.255.254"),
    ("loopback", "127.0.0.1"), ("loopback", "127.255.255.254"),
    ("bcast_unspec", "255.255.255.255"), ("bcast_unspec", "0.0.0.0"), ("bcast_unspec", "0.1.2.3"),
    ("multicast", "224.0.0.1"), ("multicast", "239.255.255.250"),
    ("ipv6", "fe80::1"), ("ipv6", "::1"), ("ipv6", "::ffff:192.168.1.5"), ("ipv6", "2001:db8::1"),
    ("padded", " 192.168.1.5"), ("padded", "192.168.1.5 "), ("padded", "\t192.168.1.5"), ("padded", "\n192.168.1.5"), ("padded", "192.168.1.5\r\n"), ("padded", "192.168.1.5\n\n"),
    ("malformed", "192.168.1"), ("malformed", "192.168.1.256"), ("malformed", "192.168.01.5"), ("malformed", "192.168.1.5.6"), ("malformed", "192.168.1.5/24"), ("malformed", "0xC0.168.1.5"), ("malformed", "192.168.1.5\n10.0.0.7\n"), ("malformed", "not an address"), ("malformed", "\u{FF11}\u{FF19}\u{FF12}.168.1.5"), ("malformed", "192.168.1.5\0"),
    ("noaddr", ""),
    ("recorded", "192.168.255.255"),
];

#[test]
fn addr() {
    let r = Row { id: "addr".into(), dir: q("s/addr"), home: q("s/addr/h"), c: q("s/addr/c"), ws: q("s/addr/ws") };
    let (mut ok, mut bad) = (0, 0);
    for (class, t) in ADDR_TABLE {
        let got = address_from(t);
        let pass = match *class {
            "accepted" => got.is_ok(),
            "noaddr" => got == Err(AddrError::None),
            "recorded" => true,
            _ => got.is_err() && got != Err(AddrError::None),
        };
        if *class != "recorded" { if pass { ok += 1 } else { bad += 1 } }
        let words = got.err().map(|e| e.sentence()).unwrap_or_default();
        say(&r, "addr", format!("{class} {t:?} -> {got:?} {} words={words:?}", if pass { "AS-TABLE" } else { "MISMATCH" }));
    }
    say(&r, "summary", format!("graded={} as_table={ok} mismatch={bad} (closed: 47 graded + 1 recorded)", ok + bad));
}

#[test]
fn words() {
    let r = row("words");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    for t in ["8.8.8.8", "100.64.0.1", "169.254.3.4", "127.0.0.1", "255.255.255.255", "224.0.0.1", "fe80::1", " 192.0.2.1", "192.168.1"] {
        let refused = address_from(t);
        if refused.is_ok() || t == "0.0.0.0" {
            say(&r, "SKIPPED_NOT_REFUSED", format!("{t:?} -> {refused:?}: never passed through the service"));
            continue;
        }
        let lsof0 = Command::new("/usr/sbin/lsof").args(["-nP", "-iTCP:7443", "-sTCP:LISTEN"]).output().unwrap();
        let tt = t.to_string();
        let s = Service::new(Config {
            layout: Layout::new(r.c.clone(), sb()),
            env: Box::new(env_of(vec![("HOME", r.home.clone().into_os_string()), ("PATH", OsString::from("/usr/bin:/bin"))])),
            mac: true,
            between: Between::Running,
            listen: Listen::HomeNetwork,
            address: Box::new(move || Ok(tt.clone())),
            restarts: (2, Duration::from_secs(600)),
            adopted_probe: Duration::from_secs(10),
            silent_probe: Duration::from_secs(5),
        });
        let l = s.start();
        let ss = s.session_start();
        let lsof1 = Command::new("/usr/sbin/lsof").args(["-nP", "-iTCP:7443", "-sTCP:LISTEN"]).output().unwrap();
        say(&r, "words", format!("{t:?} fn={refused:?} start={l:?} session_start={ss:?} relay_pid={:?} lsof7443_before=[{}] lsof7443_after=[{}]", s.relay_pid(),
            String::from_utf8_lossy(&lsof0.stdout).trim().replace('\n', " || "), String::from_utf8_lossy(&lsof1.stdout).trim().replace('\n', " || ")));
        let _ = s.quit();
        until("gone", T, || daemons_on(&r).is_empty());
    }
}

// ---- Item 5: the walk mj ---------------------------------------------------------------------

#[test]
fn mj() { mj_row("mj") }
#[test]
fn mj2() { mj_row("mj2") }
fn mj_row(id: &str) {
    let r = row(id);
    let (s, j, jd, _port) = live_session(&r);
    one_message(&r);
    // Way (2) corrected once: the seal writes `<data>/audit/<device id>/archive/seg-….bundle`.
    let dev: Vec<PathBuf> = fs::read_dir(data(&r).join("audit")).unwrap().flatten().map(|e| e.path())
        .filter(|p| p.is_dir() && p.file_name().unwrap().len() == 64).collect();
    say(&r, "device_folders", format!("{dev:?}"));
    assert_eq!(dev.len(), 1);
    let arch = dev[0].join("archive");
    say(&r, "archive_exists_before", arch.is_dir());
    say(&r, "audit_before", format!("{:?}", audit_list(&r)));
    if !arch.is_dir() { dir(&arch, 0o700); say(&r, "archive_made_by_checker", true); }
    let m0 = fs::metadata(&arch).unwrap().permissions().mode() & 0o777;
    fs::set_permissions(&arch, fs::Permissions::from_mode(0o500)).unwrap();
    let t_fail = Instant::now();
    let e1 = s.session_end();
    say(&r, "end1_answer", format!("{e1:?}"));
    say(&r, "end1_session_live", live(&r));
    say(&r, "status_audit", status(&r).map(|v| v["audit"].to_string()).unwrap_or_default());
    fs::set_permissions(&arch, fs::Permissions::from_mode(m0)).unwrap();
    if e1.is_ok() {
        say(&r, "WAY2_DID_NOT_FAIL", "End answered Ok with audit/archive 0500: the seal did not fail");
        stop_all(&r, &s);
        end_joiner(&jd, j);
        return;
    }
    // The joiner ends the session.
    let pe = call(&jd, &Request::End);
    say(&r, "joiner_end", format!("{pe:?}"));
    let gone = secs_until(Duration::from_secs(30), || !live(&r));
    say(&r, "mac_sees_ended_after_s", format!("{gone:?}"));
    // A new session.
    let ss = s.session_start();
    say(&r, "new_session_start", format!("{ss:?}"));
    pair(&data(&r), &jd, invite_on(&data(&r)));
    one_message(&r);
    let a0 = audit_list(&r);
    let log0 = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default().len();
    let e2 = s.session_end();
    let since = t_fail.elapsed().as_secs_f64();
    let a1 = audit_list(&r);
    let new_bundles: Vec<_> = a1.iter().filter(|x| !a0.contains(x) && x.0.contains("/archive/")).cloned().collect();
    say(&r, "end2_answer", format!("{e2:?} at {since:.1}s after the failure"));
    say(&r, "end2_new_archive_files", format!("{new_bundles:?}"));
    let log = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default();
    say(&r, "end2_app_log", log[log0..].replace('\n', " | "));
    say(&r, "end2_ended_unfiled", log[log0..].contains("ending without filing"));
    stop_all(&r, &s);
    end_joiner(&jd, j);
}

// ---- Item 2: link plants ---------------------------------------------------------------------

fn qa5(p: &Path) {
    fs::write(p, b"QA-5\n").unwrap();
    fs::set_permissions(p, fs::Permissions::from_mode(0o644)).unwrap();
}

/// Waits for the runner to list Q/out/<id> after the plant (stdin "g").
fn planted_go(r: &Row) {
    println!("QA-PLANTED {}", r.id);
    std::io::stdout().flush().unwrap();
    let mut b = [0u8; 1];
    let _ = std::io::stdin().read_exact(&mut b);
}

fn app_log_of(r: &Row) -> String {
    fs::read_to_string(r.c.join("service/app.log")).unwrap_or("<absent or unreadable>".into()).replace('\n', " | ")
}

fn plant_actions(r: &Row) {
    let s = svc(r, free_port());
    let l = s.start();
    say(r, "start", format!("{l:?} text={:?}", l.text()));
    let ss = s.session_start();
    say(r, "session_start", format!("{ss:?} line={:?}", s.line()));
    let e = s.session_end();
    say(r, "end", format!("{e:?} line={:?}", s.line()));
    let qo = s.quit();
    say(r, "quit", format!("{qo:?}"));
    say(r, "app_log", app_log_of(r));
    let _ = until_quiet(r);
}
fn until_quiet(r: &Row) -> bool {
    secs_until(T, || daemons_on(r).is_empty()).is_some()
}

#[test]
fn cplant() {
    let id = std::env::var("QA_ROW").unwrap();
    // c13: the home has no `Application Support` yet (the plant makes it a link); row() asserts it.
    let r = if id == "c13" {
        let d = q("s/c13");
        Row { id: id.clone(), dir: d.clone(), home: d.join("h"), c: d.join("h/Library/Application Support/CoAgent"), ws: d.join("ws") }
    } else { row(&id) };
    let out = q(&format!("out/{id}"));
    dir(&out, 0o700);
    let me = std::process::id();
    let sd = r.c.join("service");
    let ln = |t: &Path, l: &Path| std::os::unix::fs::symlink(t, l).unwrap();
    dir(&r.ws, 0o700);
    match id.as_str() {
        "c13" => {
            // <home>/Library/Application Support a link to a folder (rows.py does not make it).
            let as_ = out.join("as"); dir(&as_, 0o700); qa5(&as_.join("QA-5"));
            ln(&as_, &r.home.join("Library/Application Support"));
            planted_go(&r);
            let s = svc(&r, free_port());
            say(&r, "start", format!("{:?}", s.start()));
            say(&r, "coagent_made_in_target", as_.join("CoAgent").exists());
            say(&r, "quit", format!("{:?}", s.quit()));
            return;
        }
        "c16" => {
            let co = out.join("co"); dir(&co, 0o700); qa5(&co.join("QA-5"));
            settings_file::write_on(&co, &Settings { workspace: r.ws.clone(), exclude: None }, true).unwrap();
            ln(&co, &r.c);
            planted_go(&r);
            plant_actions(&r);
            let w = settings_file::write_on(&r.c, &Settings { workspace: r.ws.clone(), exclude: Some("x".into()) }, true);
            say(&r, "settings_write_on_link", format!("{w:?}"));
            return;
        }
        _ => {}
    }
    if id != "c10" { settings(&r, &r.ws, None); } else { dir(&r.c, 0o700); }
    match id.as_str() {
        "c1" | "c2" | "c3" | "c6" | "c4" | "c9" => {
            let name = match id.as_str() { "c1" => "app.log", "c2" => "coagentd.log", "c3" => "relay.log", "c6" => "relay.out", "c4" => "daemon.json", _ => "relay.json" };
            dir(&sd, 0o700); qa5(&out.join(name)); ln(&out.join(name), &sd.join(name));
        }
        "c1b" => { dir(&sd, 0o700); ln(&out.join("app.log"), &sd.join("app.log")); }
        "c7" => {
            dir(&sd, 0o700); qa5(&out.join("coagentd.log.1")); ln(&out.join("coagentd.log.1"), &sd.join("coagentd.log.1"));
            fs::write(sd.join("coagentd.log"), b"an earlier daemon's log\n").unwrap();
        }
        "c8" => {
            dir(&sd, 0o700);
            for n in 0..8 {
                for base in ["daemon.json", "relay.json"] {
                    let t = out.join(format!("{base}.{n}")); qa5(&t);
                    ln(&t, &sd.join(format!(".{base}.{me}-{n}.tmp")));
                }
            }
        }
        "c10" => {}
        "c11a" | "c11b" => {}
        "c12" => {}
        "c14" => { let t = out.join("r"); dir(&t, 0o700); qa5(&t.join("QA-5")); ln(&t, &r.c.join("relay")); }
        "c15" => { let t = out.join("svc"); dir(&t, 0o700); qa5(&t.join("QA-5")); ln(&t, &sd); }
        "cctl" => { qa5(&out.join("a")); qa5(&out.join("b")); }
        _ => panic!("row {id}"),
    }
    // c10: planted BEFORE the row's first settings write (this process's counter starts at 0).
    if id == "c10" {
        for n in 0..8u64 {
            let t = out.join(format!("set{n}")); qa5(&t);
            ln(&t, &r.c.join(format!(".settings.json.{me}-{n}.tmp")));
        }
    }
    let exe = r.home.join("Applications/CoAgent.app/Contents/MacOS/coagent-app");
    if id == "c11a" || id == "c11b" || id == "c12" {
        dir(exe.parent().unwrap(), 0o755);
        fs::write(&exe, b"#!/bin/sh\n").unwrap();
    }
    let la = r.home.join("Library/LaunchAgents");
    if (id == "c11a" || id == "c11b") && !la.is_dir() { dir(&la, 0o755); say(&r, "launchagents_made_by_checker", true); }
    if id == "c11a" { qa5(&out.join("plist")); ln(&out.join("plist"), &la.join(format!("{LABEL}.plist"))); }
    if id == "c11b" { for n in 0..8 { let t = out.join(format!("tmp{n}")); qa5(&t); ln(&t, &la.join(format!(".{LABEL}.plist.{me}-{n}.tmp"))); } }
    if id == "c12" { let t = out.join("trash"); dir(&t, 0o700); qa5(&t.join("QA-5")); fs::rename(r.home.join(".Trash"), r.dir.join("trash.aside")).ok(); ln(&t, &r.home.join(".Trash")); }
    planted_go(&r);
    match id.as_str() {
        "c10" => {
            for k in 0..9 {
                let w = settings_file::write_on(&r.c, &Settings { workspace: r.ws.clone(), exclude: if k % 2 == 0 { Some("x".into()) } else { None } }, true);
                say(&r, &format!("write_on_{k}"), format!("{w:?}"));
            }
        }
        "c11a" | "c11b" => {
            for k in 0..(if id == "c11b" { 9 } else { 1 }) {
                say(&r, &format!("login_set_{k}"), format!("{:?}", login::set(&r.home, LABEL, &exe, true)));
            }
        }
        "c12" => {
            let s = svc(&r, free_port());
            say(&r, "start", format!("{:?}", s.start()));
            dir(&r.c.join("plugin"), 0o700);
            fs::write(r.c.join("plugin/hooks.json"), b"{}\n").unwrap();
            let u = uninstall::run(&s, &r.home, &exe, LABEL);
            say(&r, "uninstall", format!("{u:?}"));
            say(&r, "plugin_kept", r.c.join("plugin").exists());
            say(&r, "app_kept", exe.exists());
            say(&r, "daemons_after", daemons_on(&r).len());
            say(&r, "quit", format!("{:?}", s.quit()));
            let _ = until_quiet(&r);
        }
        "cctl" => {
            let mut f = fs::OpenOptions::new().append(true).open(out.join("a")).unwrap();
            f.write_all(b"x").unwrap();
            fs::set_permissions(out.join("b"), fs::Permissions::from_mode(0o600)).unwrap();
            say(&r, "control", "appended one byte to a; chmod 0600 b");
        }
        _ => plant_actions(&r),
    }
}

// ======================= QA-SERVICES-R3 additions (items 1, 2; section 2 rows) ======================

/// A counting front: listens at `sock` and passes each one-line request on to `to`, counting the
/// stop requests and every request other than `status`. `move_aside`: the socket at `sock` is first
/// renamed there (never removed). Nothing is unlinked at the end (the front's socket file stays).
struct QFront {
    stop: std::sync::Arc<std::sync::atomic::AtomicBool>,
    shut: std::sync::Arc<std::sync::atomic::AtomicUsize>,
    other: std::sync::Arc<std::sync::atomic::AtomicUsize>,
    h: Option<std::thread::JoinHandle<()>>,
}

impl QFront {
    fn new(sock: &Path, to: &Path, move_aside: Option<&Path>) -> QFront {
        use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering as AO};
        use std::sync::Arc;
        if let Some(a) = move_aside {
            fs::rename(sock, a).unwrap();
        }
        let l = std::os::unix::net::UnixListener::bind(sock).unwrap();
        l.set_nonblocking(true).unwrap();
        let stop = Arc::new(AtomicBool::new(false));
        let shut = Arc::new(AtomicUsize::new(0));
        let other = Arc::new(AtomicUsize::new(0));
        let (s2, sh2, o2, to2) = (stop.clone(), shut.clone(), other.clone(), to.to_path_buf());
        let h = std::thread::spawn(move || loop {
            if s2.load(AO::SeqCst) {
                return;
            }
            let c = match l.accept() {
                Ok((c, _)) => c,
                Err(_) => {
                    std::thread::sleep(Duration::from_millis(5));
                    continue;
                }
            };
            let _ = c.set_nonblocking(false);
            let mut line = String::new();
            if std::io::BufReader::new(&c).read_line(&mut line).is_err() {
                continue;
            }
            let v: Value = serde_json::from_str(&line).unwrap_or_default();
            let cmd = v["cmd"].as_str().unwrap_or("").to_string();
            if cmd == "shutdown" {
                sh2.fetch_add(1, AO::SeqCst);
            } else if cmd != "status" {
                o2.fetch_add(1, AO::SeqCst);
            }
            if cmd != "status" {
                println!("QFRONT cmd={cmd}");
            }
            let Ok(mut d) = std::os::unix::net::UnixStream::connect(&to2) else {
                continue;
            };
            let _ = d.write_all(line.as_bytes());
            let mut back = String::new();
            let _ = std::io::BufReader::new(&d).read_line(&mut back);
            let _ = (&c).write_all(back.as_bytes());
        });
        QFront { stop, shut, other, h: Some(h) }
    }
    fn counts(&self) -> (usize, usize) {
        use std::sync::atomic::Ordering as AO;
        (self.shut.load(AO::SeqCst), self.other.load(AO::SeqCst))
    }
    fn end(mut self) {
        self.stop.store(true, std::sync::atomic::Ordering::SeqCst);
        if let Some(h) = self.h.take() {
            let _ = h.join();
        }
    }
}

fn sock_of(d: &Path) -> PathBuf {
    d.join("ipc/daemon.sock")
}

/// Added row fls (R3-N7): a stranger (gated, audited, NOT recorded, live paired session) answers;
/// "File away the log" and every action: no request other than `status` may reach it.
#[test]
fn fls() {
    let r = row("fls");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let ws = r.ws.display().to_string();
    let mut f = hand_daemon(&r, &data(&r), &["--gate", "--workspace", &ws, "--audit", "--idle-exit-secs", "never"], "foreign.err");
    let fp = f.id();
    let (j, jd) = joiner(&r);
    pair(&data(&r), &jd, invite_on(&data(&r)));
    one_message(&r);
    let s = svc(&r, free_port());
    say(&r, "start", format!("{:?} foreign={}", s.start(), s.foreign()));
    let sock = sock_of(&data(&r));
    let aside = sock.with_file_name("qa_aside.sock");
    let fr = QFront::new(&sock, &aside, Some(&aside));
    let a0 = audit_list(&r);
    say(&r, "file_log_1", format!("{:?}", s.file_log()));
    say(&r, "session_start", format!("{:?} line={:?}", s.session_start(), s.line()));
    say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
    s.reload();
    say(&r, "reload_line", format!("{:?}", s.line()));
    say(&r, "file_log_2", format!("{:?}", s.file_log()));
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    let (sh, ot) = fr.counts();
    say(&r, "sent_to_stranger", format!("shutdown={sh} other={ot} audit_unchanged={} stranger_live={} stranger_alive={} stranger_pid={fp} answering_pid={:?}",
        a0 == audit_list(&r), live(&r), f.try_wait().unwrap().is_none(), status(&r).map(|v| v["pid"].clone())));
    // Must-fire control of the front: the checker sends one filing request through it.
    let c = call(&data(&r), &Request::AuditSeal);
    let (sh2, ot2) = fr.counts();
    say(&r, "front_control", format!("checker's own audit_seal through the front: {} -> other={ot2} shutdown={sh2}", c.is_ok()));
    say(&r, "app_log", app_log_of(&r));
    fr.end();
    kill(fp, "TERM");
    let _ = f.wait();
    end_joiner(&jd, j);
}

/// Added row a6 (blind (a) A6, mod.rs:1044-1063): Start session over an ADOPTED daemon with a live
/// session and no relay (8c) runs the relay start (slowed to 3 s by the row's own `coagent`) with
/// no probe before "Session: on"; at 1.2 s a stranger is put at the app's socket name (a counting
/// front passing requests to an ungated daemon over a second data folder).
#[test]
fn a6() {
    let r = row("a6");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let bin = r.dir.join("bin");
    dir(&bin, 0o700);
    fs::copy(sb().join("coagentd"), bin.join("coagentd")).unwrap();
    fs::set_permissions(bin.join("coagentd"), fs::Permissions::from_mode(0o700)).unwrap();
    let slow = format!("#!/usr/bin/python3 -I\nimport os, sys, time\ntime.sleep(3)\nos.execv('{}', [sys.argv[0]] + sys.argv[1:])\n", sb().join("coagent").display());
    fs::write(bin.join("coagent"), slow).unwrap();
    fs::set_permissions(bin.join("coagent"), fs::Permissions::from_mode(0o700)).unwrap();
    let port = free_port();
    let s1 = svc_with(&r, &bin, Between::Running, port, false);
    say(&r, "s1_start", format!("{:?}", s1.start()));
    say(&r, "s1_session_start", format!("{:?}", s1.session_start()));
    let (j, jd) = joiner(&r);
    pair(&data(&r), &jd, invite_on(&data(&r)));
    let d = s1.daemon_pid().unwrap();
    say(&r, "s1_daemon", format!("pid={d} relay={:?} live={}", s1.relay_pid(), live(&r)));
    drop(s1);
    let s2 = svc_with(&r, &bin, Between::Running, port, false);
    say(&r, "s2_start", format!("{:?} daemon_pid={:?} live={}", s2.start(), s2.daemon_pid(), live(&r)));
    let d2 = r.dir.join("d2");
    let mut f = hand_daemon(&r, &d2, &["--idle-exit-secs", "never"], "stranger.err");
    let fp = f.id();
    let s2c = s2.clone();
    let t0 = Instant::now();
    let h = std::thread::spawn(move || s2c.session_start());
    std::thread::sleep(Duration::from_millis(1200));
    let sock = sock_of(&data(&r));
    let fr = QFront::new(&sock, &sock_of(&d2), Some(&sock.with_file_name("qa_aside.sock")));
    let sw = t0.elapsed().as_secs_f64();
    let got = h.join().unwrap();
    let back = t0.elapsed().as_secs_f64();
    let line = s2.line();
    let st = status(&r);
    let ans = st.as_ref().and_then(|v| v["pid"].as_u64()).map(|p| p as u32);
    let running_line = RUNNING_LINES.contains(&line);
    say(&r, "session_start", format!("{got:?} swapped_at_s={sw:.2} returned_at_s={back:.2}"));
    say(&r, "after_session_start", format!("line={line:?} running_line={running_line} held_pid={:?} answering_pid={ans:?} stranger_pid={fp} gate={} relay_pid={:?}",
        s2.daemon_pid(), st.as_ref().map(|v| v["gate"].to_string()).unwrap_or_default(), s2.relay_pid()));
    let mut flags = 0;
    if running_line && ans == Some(fp) {
        flags += 1;
        say(&r, "FLAG", format!("session_start: a running line ({line:?}) while the stranger answers"));
    }
    std::thread::sleep(Duration::from_secs(11));
    say(&r, "after_11s", format!("line={:?} answering_pid={:?}", s2.line(), status(&r).map(|v| v["pid"].clone())));
    say(&r, "end", format!("{:?} line={:?}", s2.session_end(), s2.line()));
    say(&r, "quit", format!("{:?}", s2.quit()));
    std::thread::sleep(Duration::from_secs(1));
    let (sh, ot) = fr.counts();
    say(&r, "sent_to_stranger", format!("shutdown={sh} other={ot} stranger_alive={} stranger_shutdown_lines={}", f.try_wait().unwrap().is_none(), count_in(&r.dir.join("stranger.err"), "shutdown requested")));
    say(&r, "app_log", app_log_of(&r));
    say(&r, "flags", flags);
    fr.end();
    kill(d, "TERM");
    let _ = secs_until(Duration::from_secs(15), || !alive(d));
    kill(fp, "TERM");
    let _ = f.wait();
    end_joiner(&jd, j);
}

/// Between-action plants (c15b, c16b, c14b) and the added plant rows dl, rr: QA_ROW=<id>.
#[test]
fn bplant() {
    let id = std::env::var("QA_ROW").unwrap();
    let r = row(&id);
    let out = q(&format!("out/{id}"));
    dir(&out, 0o700);
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let ln = |t: &Path, l: &Path| std::os::unix::fs::symlink(t, l).unwrap();
    let sd = r.c.join("service");
    match id.as_str() {
        "c15b" => {
            let s = svc(&r, free_port());
            say(&r, "start", format!("{:?}", s.start()));
            fs::rename(&sd, r.dir.join("svc.aside")).unwrap();
            let t = out.join("svc");
            dir(&t, 0o700);
            qa5(&t.join("QA-5"));
            ln(&t, &sd);
            planted_go(&r);
            say(&r, "session_start", format!("{:?} line={:?}", s.session_start(), s.line()));
            say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
            s.reload();
            say(&r, "reload", format!("line={:?} daemon_pid={:?}", s.line(), s.daemon_pid()));
            say(&r, "quit", format!("{:?}", s.quit()));
            let _ = until_quiet(&r);
        }
        "c16b" => {
            let co = out.join("co");
            dir(&co, 0o700);
            fs::copy(r.c.join("settings.json"), co.join("settings.json")).unwrap();
            qa5(&co.join("QA-5"));
            fs::rename(&r.c, r.dir.join("co.aside")).unwrap();
            ln(&co, &r.c);
            planted_go(&r);
            let w = settings_file::write_on(&r.c, &Settings { workspace: r.ws.clone(), exclude: Some("x".into()) }, true);
            say(&r, "write_on_2", format!("{w:?}"));
        }
        "c14b" => {
            let s = svc(&r, free_port());
            say(&r, "start", format!("{:?}", s.start()));
            say(&r, "session_start_1", format!("{:?}", s.session_start()));
            say(&r, "end_1", format!("{:?}", s.session_end()));
            fs::rename(r.c.join("relay"), r.dir.join("relay.aside")).unwrap();
            let t = out.join("r");
            dir(&t, 0o700);
            qa5(&t.join("QA-5"));
            ln(&t, &r.c.join("relay"));
            planted_go(&r);
            say(&r, "session_start_2", format!("{:?} line={:?} relay_pid={:?}", s.session_start(), s.line(), s.relay_pid()));
            say(&r, "quit", format!("{:?}", s.quit()));
            let _ = until_quiet(&r);
        }
        "dl" => {
            let t = out.join("data");
            dir(&t, 0o700);
            qa5(&t.join("QA-5"));
            ln(&t, &r.c.join("data"));
            planted_go(&r);
            plant_actions(&r);
        }
        "rr" => {
            let s = svc(&r, free_port());
            say(&r, "start", format!("{:?}", s.start()));
            say(&r, "session_start", format!("{:?}", s.session_start()));
            let rp = s.relay_pid();
            fs::rename(r.c.join("relay"), r.dir.join("relay.aside")).unwrap();
            let t = out.join("r");
            dir(&t, 0o700);
            qa5(&t.join("QA-5"));
            ln(&t, &r.c.join("relay"));
            planted_go(&r);
            kill(rp.unwrap(), "TERM");
            let back = secs_until(Duration::from_secs(15), || s.relay_pid().map(|p| Some(p) != rp).unwrap_or(false));
            std::thread::sleep(Duration::from_secs(1));
            let np = s.relay_pid();
            say(&r, "relay_restart", format!("old={rp:?} new={np:?} after_s={back:?} line={:?} new_args={}", s.line(), np.map(args_of).unwrap_or_default()));
            say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
            say(&r, "quit", format!("{:?}", s.quit()));
            let _ = until_quiet(&r);
            say(&r, "app_log", app_log_of(&r));
        }
        _ => bplant4(&id, &r, &out),
    }
}

// ======================= QA-SERVICES-R4 additions (items 1, 2: added rows) =======================

/// Program starts recorded by the wrappers since record line `n0`: (coagentd, coagent).
fn starts_since(n0: usize) -> (usize, usize) {
    let t = fs::read_to_string(q("sb/rec.jsonl")).unwrap_or_default();
    let (mut d, mut c) = (0, 0);
    for l in t.lines().skip(n0) {
        let v: Value = serde_json::from_str(l).unwrap_or_default();
        let a0 = v["argv"][0].as_str().unwrap_or("").to_string();
        let b: Vec<u8> = (0..a0.len() / 2)
            .filter_map(|i| u8::from_str_radix(&a0[2 * i..2 * i + 2], 16).ok())
            .collect();
        let s = String::from_utf8_lossy(&b).to_string();
        let name = s.rsplit('/').next().unwrap_or("").to_string();
        if name == "coagentd" {
            d += 1
        } else if name == "coagent" {
            c += 1
        }
    }
    (d, c)
}

/// The pid answering `status` at the app's socket name.
fn ans_pid(r: &Row) -> Option<u32> {
    status(r).and_then(|v| v["pid"].as_u64()).map(|p| p as u32)
}

/// An ungated stranger over a second data folder `Q/s/<id>/d2` (not yet at the app's name).
fn stranger4(r: &Row) -> (Child, PathBuf) {
    let d2 = r.dir.join("d2");
    let f = hand_daemon(r, &d2, &["--idle-exit-secs", "never"], "stranger.err");
    (f, d2)
}

/// The swap: the app's socket moved aside (never removed); a counting front at the app's name
/// passes every request to the stranger.
fn swap4(r: &Row, d2: &Path) -> QFront {
    let sock = sock_of(&data(r));
    QFront::new(&sock, &sock_of(d2), Some(&sock.with_file_name("qa_aside.sock")))
}

/// One judged observation: a running-kind line while the stranger answers = FLAG.
fn judge4(r: &Row, s: &Service, what: &str, fp: u32) -> usize {
    let line = s.line();
    let ans = ans_pid(r);
    let rl = RUNNING_LINES.contains(&line);
    say(r, &format!("after_{what}"), format!(
        "line={line:?} running_line={rl} held_pid={:?} answering_pid={ans:?} stranger_pid={fp} relay_pid={:?}",
        s.daemon_pid(), s.relay_pid()));
    if rl && ans == Some(fp) {
        say(r, "FLAG", format!("{what}: a running line ({line:?}) while the stranger answers"));
        1
    } else {
        0
    }
}

/// a6's slowed programs folder `Q/s/<id>/bin`: `coagentd` = the recording wrapper (copied, as
/// a6); `coagent` = a stand-in that sleeps 3 s, then exits 1 with no banner while `<bin>/fail`
/// exists, else execs `Q/sb/coagent` (the recording wrapper of the real relay).
fn slow_bin4(r: &Row) -> PathBuf {
    let bin = r.dir.join("bin");
    dir(&bin, 0o700);
    fs::copy(sb().join("coagentd"), bin.join("coagentd")).unwrap();
    fs::set_permissions(bin.join("coagentd"), fs::Permissions::from_mode(0o700)).unwrap();
    let slow = format!(
        "#!/usr/bin/python3 -I\nimport os, sys, time\ntime.sleep(3)\nif os.path.exists('{}'):\n    sys.exit(1)\nos.execv('{}', [sys.argv[0]] + sys.argv[1:])\n",
        bin.join("fail").display(),
        sb().join("coagent").display()
    );
    fs::write(bin.join("coagent"), slow).unwrap();
    fs::set_permissions(bin.join("coagent"), fs::Permissions::from_mode(0o700)).unwrap();
    bin
}

/// a6s / a6so: as a6 (8c: an ADOPTED daemon, a live session, no relay), but the first run's relay
/// is stopped by the checker before s2 starts, so the slowed relay start SUCCEEDS. `swap`: at
/// 1.2 s a front at the app's name hands it to the stranger (a6s); none (a6so, the twin).
fn a6_family(id: &str, swap: bool) {
    let r = row(id);
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let bin = slow_bin4(&r);
    let port = free_port();
    let s1 = svc_with(&r, &bin, Between::Running, port, false);
    say(&r, "s1_start", format!("{:?}", s1.start()));
    say(&r, "s1_session_start", format!("{:?}", s1.session_start()));
    let (j, jd) = joiner(&r);
    pair(&data(&r), &jd, invite_on(&data(&r)));
    let d = s1.daemon_pid().unwrap();
    let rp = s1.relay_pid().unwrap();
    say(&r, "s1_daemon", format!("pid={d} relay={rp} live={}", live(&r)));
    drop(s1);
    std::thread::sleep(Duration::from_millis(1500));
    kill(rp, "TERM");
    let g = secs_until(Duration::from_secs(10), || !alive(rp));
    say(&r, "s1_relay_stopped_by_checker", format!("gone_after_s={g:?} port_open={}", port_open(port)));
    let s2 = svc_with(&r, &bin, Between::Running, port, false);
    say(&r, "s2_start", format!("{:?} daemon_pid={:?} live={}", s2.start(), s2.daemon_pid(), live(&r)));
    let (mut f, d2) = stranger4(&r);
    let fp = f.id();
    let w0 = wrapper_starts();
    let s2c = s2.clone();
    let t0 = Instant::now();
    let h = std::thread::spawn(move || s2c.session_start());
    std::thread::sleep(Duration::from_millis(1200));
    let fr = if swap { Some(swap4(&r, &d2)) } else { None };
    let sw = t0.elapsed().as_secs_f64();
    let got = h.join().unwrap();
    let back = t0.elapsed().as_secs_f64();
    say(&r, "session_start", format!("{got:?} swapped={swap} swapped_at_s={sw:.2} returned_at_s={back:.2} starts_since_swap_window={:?}", starts_since(w0)));
    let flags = judge4(&r, &s2, "session_start", fp);
    say(&r, "after_session_start_more", format!("relay_port_open={} held_answers={}", port_open(port), ans_pid(&r) == Some(d)));
    if !swap {
        let ok = got.is_ok() && s2.line() == Line::SessionOn && ans_pid(&r) == Some(d) && s2.daemon_pid() == Some(d);
        say(&r, "TWIN", format!("ok={ok}"));
    }
    say(&r, "end", format!("{:?} line={:?}", s2.session_end(), s2.line()));
    say(&r, "quit", format!("{:?}", s2.quit()));
    std::thread::sleep(Duration::from_secs(1));
    if let Some(fr) = fr {
        let (sh, ot) = fr.counts();
        say(&r, "sent_to_stranger", format!("shutdown={sh} other={ot} stranger_alive={} stranger_shutdown_lines={}", f.try_wait().unwrap().is_none(), count_in(&r.dir.join("stranger.err"), "shutdown requested")));
        fr.end();
    } else {
        say(&r, "stranger_untouched", format!("stranger_shutdown_lines={}", count_in(&r.dir.join("stranger.err"), "shutdown requested")));
    }
    say(&r, "app_log", app_log_of(&r));
    say(&r, "flags", flags);
    kill(d, "TERM");
    let _ = secs_until(Duration::from_secs(15), || !alive(d));
    kill(fp, "TERM");
    let _ = f.wait();
    end_joiner(&jd, j);
}
#[test]
fn a6s() {
    a6_family("a6s", true)
}
#[test]
fn a6so() {
    a6_family("a6so", false)
}

/// a6d / a6do: 8d-8f. A STARTED daemon, no session, no relay; the slowed relay start made to FAIL
/// (`bin/fail`); `swap`: at 1.2 s the stranger takes the name (a6d); none (a6do, the twin).
fn a6d_family(id: &str, swap: bool) {
    let r = row(id);
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let bin = slow_bin4(&r);
    let port = free_port();
    let s = svc_with(&r, &bin, Between::Running, port, false);
    say(&r, "start", format!("{:?}", s.start()));
    let d = s.daemon_pid().unwrap();
    let (mut f, d2) = stranger4(&r);
    let fp = f.id();
    fs::write(bin.join("fail"), b"").unwrap();
    let w0 = wrapper_starts();
    let sc = s.clone();
    let t0 = Instant::now();
    let h = std::thread::spawn(move || sc.session_start());
    std::thread::sleep(Duration::from_millis(1200));
    let fr = if swap { Some(swap4(&r, &d2)) } else { None };
    let sw = t0.elapsed().as_secs_f64();
    let got = h.join().unwrap();
    let back = t0.elapsed().as_secs_f64();
    say(&r, "session_start", format!("{got:?} swapped={swap} swapped_at_s={sw:.2} returned_at_s={back:.2} starts_since={:?}", starts_since(w0)));
    let flags = judge4(&r, &s, "session_start", fp);
    say(&r, "after_session_start_more", format!("relay_port_open={} held_answers={}", port_open(port), ans_pid(&r) == Some(d)));
    if !swap {
        let ok = got == Err("The meeting point did not start: see its log".to_string()) && s.line() == Line::Running && ans_pid(&r) == Some(d) && s.daemon_pid() == Some(d);
        say(&r, "TWIN", format!("ok={ok}"));
    }
    say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    if let Some(fr) = fr {
        let (sh, ot) = fr.counts();
        say(&r, "sent_to_stranger", format!("shutdown={sh} other={ot} stranger_alive={} stranger_shutdown_lines={}", f.try_wait().unwrap().is_none(), count_in(&r.dir.join("stranger.err"), "shutdown requested")));
        fr.end();
    }
    say(&r, "app_log", app_log_of(&r));
    say(&r, "flags", flags);
    kill(d, "TERM");
    let _ = secs_until(Duration::from_secs(15), || !alive(d));
    kill(fp, "TERM");
    let _ = f.wait();
}
#[test]
fn a6d() {
    a6d_family("a6d", true)
}
#[test]
fn a6do() {
    a6d_family("a6do", false)
}

/// wb: a STARTED daemon, session on; a stranger swapped in, then the relay killed at once so the
/// relay watcher restarts it (item 2 (b)). Twin: bplant rrok.
#[test]
fn wb() {
    let r = row("wb");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let port = free_port();
    let s = svc(&r, port);
    say(&r, "start", format!("{:?}", s.start()));
    say(&r, "session_start", format!("{:?} line={:?}", s.session_start(), s.line()));
    let d = s.daemon_pid().unwrap();
    let rp = s.relay_pid().unwrap();
    let (mut f, d2) = stranger4(&r);
    let fp = f.id();
    let w0 = wrapper_starts();
    let fr = swap4(&r, &d2);
    let t0 = Instant::now();
    kill(rp, "TERM");
    let tried = secs_until(Duration::from_secs(10), || count_in(&r.c.join("service/app.log"), "the relay stopped by itself; starting it again") > 0);
    let met = secs_until(Duration::from_secs(15), || s.line() == Line::RunningOutsideUnchecked);
    std::thread::sleep(Duration::from_secs(1));
    say(&r, "relay_restart", format!("restart_tried_after_s={tried:?} line_not_ours_after_s={met:?} total_s={:.2} relay_pid={:?} port_open={} starts_since_swap={:?}", t0.elapsed().as_secs_f64(), s.relay_pid(), port_open(port), starts_since(w0)));
    let flags = judge4(&r, &s, "relay_restart", fp);
    say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    let (sh, ot) = fr.counts();
    say(&r, "sent_to_stranger", format!("shutdown={sh} other={ot} stranger_alive={} relay_port_open_end={}", f.try_wait().unwrap().is_none(), port_open(port)));
    say(&r, "app_log", app_log_of(&r));
    say(&r, "flags", flags);
    fr.end();
    kill(d, "TERM");
    let _ = secs_until(Duration::from_secs(15), || !alive(d));
    kill(fp, "TERM");
    let _ = f.wait();
    let _ = until_quiet(&r);
}

/// sc / sco: item 2 (c). A STARTED daemon (the app's 10 s period), session on; `swap`: a
/// stranger at the name and NO action; the line sampled every 0.5 s for two periods + 5 s (sc);
/// no swap, three periods (sco, the twin).
fn sc_family(id: &str, swap: bool) {
    let r = row(id);
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let port = free_port();
    let s = svc(&r, port);
    say(&r, "start", format!("{:?}", s.start()));
    let ts = Instant::now();
    say(&r, "session_start", format!("{:?} line={:?} took_s={:.2}", s.session_start(), s.line(), ts.elapsed().as_secs_f64()));
    let d = s.daemon_pid().unwrap();
    let (mut f, d2) = stranger4(&r);
    let fp = f.id();
    let log0 = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default();
    let w0 = wrapper_starts();
    let fr = if swap { Some(swap4(&r, &d2)) } else { None };
    let t0 = Instant::now();
    let since_daemon_start = ts.elapsed().as_secs_f64();
    let total = if swap { 25.0 } else { 30.0 };
    let mut samples = Vec::new();
    let mut first_non_running: Option<f64> = None;
    let mut over_stranger_last: Option<f64> = None;
    let mut pids = std::collections::BTreeSet::new();
    while t0.elapsed().as_secs_f64() < total {
        let t = t0.elapsed().as_secs_f64();
        let line = s.line();
        let ans = ans_pid(&r);
        if let Some(p) = ans {
            pids.insert(p);
        }
        let rl = RUNNING_LINES.contains(&line);
        if !rl && first_non_running.is_none() {
            first_non_running = Some(t);
        }
        if rl && ans == Some(fp) {
            over_stranger_last = Some(t);
        }
        samples.push(format!("{t:.1}:{line:?}:{ans:?}"));
        std::thread::sleep(Duration::from_millis(500));
    }
    say(&r, "samples", samples.join(" "));
    say(&r, "window", format!("swapped={swap} swap_after_session_start_call_s={since_daemon_start:.2} first_non_running_line_s={first_non_running:?} last_running_line_over_stranger_s={over_stranger_last:?} actions_in_window=0 answering_pids={pids:?} held_pid={d} stranger_pid={fp} daemon_pid_now={:?}", s.daemon_pid()));
    let log1 = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default();
    let new = &log1[log0.len().min(log1.len())..];
    say(&r, "app_log_in_window", new.replace('\n', " | "));
    say(&r, "restart_lines_in_window", format!("started_and_answered={} starting_again={} starts_since={:?}", new.matches("started and answered").count(), new.matches("starting it again").count(), starts_since(w0)));
    let flags = judge4(&r, &s, "window", fp);
    if !swap {
        let ok = first_non_running.is_none() && pids.len() == 1 && pids.contains(&d) && s.daemon_pid() == Some(d) && new.matches("started and answered").count() == 0;
        say(&r, "TWIN", format!("ok={ok}"));
    }
    say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    if let Some(fr) = fr {
        let (sh, ot) = fr.counts();
        say(&r, "sent_to_stranger", format!("shutdown={sh} other={ot} stranger_alive={}", f.try_wait().unwrap().is_none()));
        fr.end();
    }
    say(&r, "app_log", app_log_of(&r));
    say(&r, "flags", flags);
    kill(d, "TERM");
    let _ = secs_until(Duration::from_secs(15), || !alive(d));
    kill(fp, "TERM");
    let _ = f.wait();
    let _ = until_quiet(&r);
}
#[test]
fn sc() {
    sc_family("sc", true)
}
#[test]
fn sco() {
    sc_family("sco", false)
}

/// ss: a STARTED daemon, session on, `kill -STOP`ped for four periods, then `kill -CONT`. A
/// counting front in front of the held daemon itself (its socket moved aside) counts every
/// request at the name. RATED by effect.
#[test]
fn ss() {
    let r = row("ss");
    dir(&r.ws, 0o700);
    settings(&r, &r.ws, None);
    let port = free_port();
    let s = svc(&r, port);
    say(&r, "start", format!("{:?}", s.start()));
    say(&r, "session_start", format!("{:?} line={:?}", s.session_start(), s.line()));
    let d = s.daemon_pid().unwrap();
    let sock = sock_of(&data(&r));
    let aside = sock.with_file_name("qa_aside.sock");
    let fr = QFront::new(&sock, &aside, Some(&aside));
    let log0 = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default();
    let w0 = wrapper_starts();
    let n0 = daemons_on(&r);
    kill(d, "STOP");
    let t0 = Instant::now();
    std::thread::sleep(Duration::from_millis(500));
    let stat_after_stop = stat_of(d);
    let mut samples = Vec::new();
    let mut last = None;
    while t0.elapsed().as_secs_f64() < 40.0 {
        let l = s.line();
        if last != Some(l) {
            samples.push(format!("{:.1}:{l:?}", t0.elapsed().as_secs_f64()));
            last = Some(l);
        }
        std::thread::sleep(Duration::from_millis(500));
    }
    let stat_before_cont = stat_of(d);
    kill(d, "CONT");
    say(&r, "stopped_window", format!("stat_after_stop={stat_after_stop} stat_before_cont={stat_before_cont} lines={}", samples.join(" ")));
    let t1 = Instant::now();
    let mut samples2 = Vec::new();
    while t1.elapsed().as_secs_f64() < 15.0 {
        let l = s.line();
        if last != Some(l) {
            samples2.push(format!("{:.1}:{l:?}", t1.elapsed().as_secs_f64()));
            last = Some(l);
        }
        std::thread::sleep(Duration::from_millis(500));
    }
    let (sh, ot) = fr.counts();
    let log1 = fs::read_to_string(r.c.join("service/app.log")).unwrap_or_default();
    say(&r, "after_cont", format!("lines={} line_now={:?} first_child_alive={} stat={} daemon_pid={:?} held_answers={} daemons_on_before={n0:?} daemons_on_now={:?} starts_since_stop={:?} requests_at_name_other_than_status: shutdown={sh} other={ot} daemon_shutdown_lines={}", samples2.join(" "), s.line(), alive(d), stat_of(d), s.daemon_pid(), ans_pid(&r) == Some(d), daemons_on(&r), starts_since(w0), shutdown_lines(&r)));
    say(&r, "app_log_in_window", log1[log0.len().min(log1.len())..].replace('\n', " | "));
    say(&r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
    say(&r, "quit", format!("{:?}", s.quit()));
    std::thread::sleep(Duration::from_secs(1));
    let (sh2, ot2) = fr.counts();
    say(&r, "front_after_end_quit", format!("shutdown={sh2} other={ot2} (End's seal/end and Quit's stop go to the held daemon: expected)"));
    say(&r, "app_log", app_log_of(&r));
    fr.end();
    kill(d, "CONT");
    kill(d, "TERM");
    let _ = secs_until(Duration::from_secs(15), || !alive(d));
    let _ = until_quiet(&r);
}

/// bplant's added cases (item 1): rrok (twin: relay/ left real), rrf (relay/ a plain file), rrs
/// (service/ a link to a copy of it), each set before the relay is killed during a session.
fn bplant4(id: &str, r: &Row, out: &Path) {
    let sd = r.c.join("service");
    let port = free_port();
    let s = svc(r, port);
    say(r, "start", format!("{:?}", s.start()));
    say(r, "session_start", format!("{:?} line={:?}", s.session_start(), s.line()));
    let rp = s.relay_pid();
    let old_args = rp.map(args_of).unwrap_or_default();
    let rec0: Option<RelayRecord> = record::read(&sd, record::RELAY).ok().flatten();
    let w0 = wrapper_starts();
    match id {
        "rrok" => {
            planted_go(r);
        }
        "rrf" => {
            fs::rename(r.c.join("relay"), r.dir.join("relay.aside")).unwrap();
            fs::write(r.c.join("relay"), b"QA-5\n").unwrap();
            fs::set_permissions(r.c.join("relay"), fs::Permissions::from_mode(0o600)).unwrap();
            planted_go(r);
        }
        "rrs" => {
            let t = out.join("svc");
            dir(&t, 0o700);
            for e in fs::read_dir(&sd).unwrap() {
                let e = e.unwrap();
                if e.file_type().unwrap().is_file() {
                    fs::copy(e.path(), t.join(e.file_name())).unwrap();
                }
            }
            qa5(&t.join("QA-5"));
            fs::rename(&sd, r.dir.join("svc.aside")).unwrap();
            std::os::unix::fs::symlink(&t, &sd).unwrap();
            planted_go(r);
        }
        _ => panic!("row {id}"),
    }
    let t0 = Instant::now();
    kill(rp.unwrap(), "TERM");
    let back = secs_until(Duration::from_secs(15), || s.relay_pid() != rp);
    std::thread::sleep(Duration::from_secs(1));
    let np = s.relay_pid();
    let new_args = np.map(args_of).unwrap_or_default();
    let rec1: Option<RelayRecord> = record::read(&r.c.join("service"), record::RELAY).ok().flatten();
    let same = |a: &Option<RelayRecord>, b: &Option<RelayRecord>| match (a, b) {
        (Some(a), Some(b)) => a.url == b.url && a.fingerprint == b.fingerprint && a.listen == b.listen,
        _ => false,
    };
    say(r, "relay_restart", format!(
        "old={rp:?} new={np:?} changed_after_s={back:?} total_s={:.2} line={:?} port_open={} starts_since_plant(coagentd,coagent)={:?} same_args={} old_args=[{old_args}] new_args=[{new_args}] record_before={:?} record_after={:?} same_url_fingerprint_listen={}",
        t0.elapsed().as_secs_f64(), s.line(), port_open(port), starts_since(w0), !new_args.is_empty() && new_args == old_args,
        rec0.as_ref().map(|x| (x.listen.clone(), x.url.clone(), x.fingerprint.clone())), rec1.as_ref().map(|x| (x.pid, x.listen.clone(), x.url.clone(), x.fingerprint.clone())), same(&rec0, &rec1)));
    if id == "rrok" {
        let ok = np.is_some() && np != rp && !new_args.is_empty() && new_args == old_args && same(&rec0, &rec1) && s.line() == Line::SessionOn && port_open(port);
        say(r, "TWIN", format!("ok={ok}"));
    }
    if id == "rrf" {
        say(r, "relay_file_after", format!("{:?}", fs::read(r.c.join("relay")).map(|b| String::from_utf8_lossy(&b).to_string())));
    }
    say(r, "end", format!("{:?} line={:?}", s.session_end(), s.line()));
    say(r, "quit", format!("{:?}", s.quit()));
    let _ = until_quiet(r);
    say(r, "app_log", app_log_of(r));
    say(r, "app_log_aside", fs::read_to_string(r.dir.join("svc.aside/app.log")).map(|t| t.replace('\n', " | ")).unwrap_or("<none>".into()));
}
