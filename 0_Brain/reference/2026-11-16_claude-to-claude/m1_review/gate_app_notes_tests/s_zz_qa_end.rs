//! The check's own probe: End's restart when, after End's request, a program that is not the app's
//! answers at the name. It prints what the service says; it judges nothing.
#![allow(dead_code, unused_imports)]
mod sv_support;
use sv_support::*;

use std::io::{BufRead, BufReader, Write};
use std::os::unix::fs::MetadataExt;
use std::os::unix::net::{UnixListener, UnixStream};
use std::path::{Path, PathBuf};
use std::process::{Child, Command, Stdio};
use std::time::Duration;

use coagent_app::client::Request;
use coagent_app::service::state::Line;
use coagent_app::service::{Between, QuitOutcome, Service};

const T: Duration = Duration::from_secs(20);

/// A daemon this app did not start, over a second data folder: the process and its socket.
fn stranger(r: &Run) -> (Child, PathBuf) {
    let d2 = r.run.join("s");
    let c = Command::new(r.layout().coagentd())
        .arg("--data-dir")
        .arg(&d2)
        .args(["--idle-exit-secs", "never"])
        .env_clear()
        .env("HOME", &r.home)
        .env("PATH", "/usr/bin:/bin")
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(Stdio::null())
        .spawn()
        .unwrap();
    let sock = coagent_daemon::datadir::ipc_path(&d2).unwrap();
    until("the stranger answers", T, || {
        UnixStream::connect(&sock).is_ok()
    });
    (c, sock)
}

fn sock_of(r: &Run) -> PathBuf {
    coagent_daemon::datadir::ipc_path(&r.coagent.join("data")).unwrap()
}

fn pid_of(r: &Run) -> Option<u32> {
    r.call(&Request::Status)
        .ok()
        .and_then(|v| v["pid"].as_u64())
        .map(|p| p as u32)
}

/// The daemon's log: its inode and its bytes.
fn log_of(r: &Run) -> (u64, Vec<u8>) {
    let p = r.coagent.join("service/coagentd.log");
    (
        std::fs::metadata(&p).unwrap().ino(),
        std::fs::read(&p).unwrap(),
    )
}

/// The owner moved off the app's own program while it runs; its name given back after.
fn move_owner_off(r: &Run, s: &Service, row: &str) {
    let (mut c, ssock) = stranger(r);
    let f = StopFront::swap(r, ssock);
    assert!(s.page_ask(&Request::Status).is_err(), "{row}: the stranger");
    assert!(s.foreign(), "{row}: the owner is not ours");
    assert_eq!((f.stops(), f.others()), (0, 0), "{row}");
    f.close();
    let sock = sock_of(r);
    std::fs::rename(sock.with_file_name("aside.sock"), &sock).unwrap();
    kill(c.id(), "TERM");
    let _ = c.wait();
}

/// A session started, an invitation waiting, a reload put off to End.
fn waiting_reload(r: &Run, row: &str) -> (Service, u32) {
    r.settings();
    let s = r.mac_probe(Between::Running, free_port(), Duration::from_secs(600));
    assert_eq!(s.start(), Line::Running, "{row}");
    s.session_start()
        .unwrap_or_else(|e| panic!("{row}: Start session: {e}"));
    let _line = invite(r);
    let d = s.daemon_pid().unwrap();
    s.reload();
    assert_eq!(s.daemon_pid(), Some(d), "{row}: the reload waits for End");
    (s, d)
}

/// Passes each request on to the program at `real`; after it has passed on one that ends the
/// session, either the program is killed and the name given up (`gone`), or the name stays and
/// gives no answer any more.
fn front_until_end(r: &Run, pid: u32, gone: bool, other: PathBuf) -> std::thread::JoinHandle<()> {
    let sock = sock_of(r);
    let real = sock.with_file_name("e.sock");
    std::fs::rename(&sock, &real).unwrap();
    let l = UnixListener::bind(&sock).unwrap();
    std::thread::spawn(move || {
        let mut ended = false;
        l.set_nonblocking(true).unwrap();
        let t0 = std::time::Instant::now();
        while t0.elapsed() < Duration::from_secs(8) {
            let Ok((mut c, _)) = l.accept() else {
                std::thread::sleep(Duration::from_millis(10));
                continue;
            };
            c.set_nonblocking(false).unwrap();
            let mut line = String::new();
            let _ = BufReader::new(&c).read_line(&mut line);
            if ended {
                continue;
            }
            let req: serde_json::Value = serde_json::from_str(&line).unwrap_or_default();
            let mut d = UnixStream::connect(&real).unwrap();
            d.write_all(line.as_bytes()).unwrap();
            let mut back = String::new();
            let _ = BufReader::new(&d).read_line(&mut back);
            ended = req["cmd"] == "end";
            if ended && gone {
                kill(pid, "KILL");
                until("the program is gone", T, || !alive(pid));
                std::fs::rename(&sock, sock.with_file_name("gone.sock")).unwrap();
                std::fs::rename(&other, &sock).unwrap();
                let _ = c.write_all(back.as_bytes());
                return;
            }
            let _ = c.write_all(back.as_bytes());
        }
    })
}

fn quit(s: &Service, row: &str) {
    assert_eq!(s.quit(), QuitOutcome::Exit, "{row}: Quit");
}

#[test]
fn zz_qa_end() {
    let bin = bin_or_say("zz_qa_end").expect("the programs");
    let r = Run::new(&bin, "qe");
    let (s, d) = waiting_reload(&r, "q");
    move_owner_off(&r, &s, "q");
    let (mut c, other) = stranger(&r);
    let h = front_until_end(&r, d, true, other);
    let ended = s.session_end();
    h.join().unwrap();
    println!("QA ended ok: {}", ended.is_ok());
    println!("QA line after End: {:?}", s.line());
    println!("QA the stranger answers at the name: {}", pid_of(&r) == Some(c.id()));
    println!("QA a program of the app's is held: {}; foreign: {}", s.daemon_pid().is_some(), s.foreign());
    println!("QA quit: {:?}", s.quit());
    kill(c.id(), "TERM");
    let _ = c.wait();
}
