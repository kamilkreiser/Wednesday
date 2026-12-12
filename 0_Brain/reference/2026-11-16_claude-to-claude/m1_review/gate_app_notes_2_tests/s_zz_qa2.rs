//! The second check's own probe. It asks and prints; it judges nothing. Rows come from files named by
//! the environment, so one build serves every row.
#![allow(dead_code)]
mod sv_support;
use sv_support::*;

use std::ffi::OsString;
use std::io::{BufRead, BufReader, Write};
use std::os::unix::net::{UnixListener, UnixStream};
use std::path::{Path, PathBuf};
use std::process::{Child, Command, Stdio};
use std::time::Duration;

use coagent_app::client::Request;
use coagent_app::plugin::Os;
use coagent_app::service::daemon::Layout;
use coagent_app::service::state::Line;
use coagent_app::service::workfolder::refused;
use coagent_app::service::{Between, Service};
use coagent_app::settings::Settings;

const T: Duration = Duration::from_secs(20);

fn table(var: &str) -> Vec<Vec<String>> {
    let Some(f) = std::env::var_os(var) else {
        println!("{var} not set");
        return vec![];
    };
    std::fs::read_to_string(f)
        .unwrap()
        .lines()
        .filter(|l| !l.is_empty())
        .map(|l| l.split('\t').map(str::to_string).collect())
        .collect()
}

/// name, work, HOME or -, CLAUDE_CONFIG_DIR or -, CoAgent folder.
#[test]
fn zz_rules() {
    for r in table("QA2_RULES") {
        let env = |k: &str| -> Option<OsString> {
            match k {
                "HOME" if r[2] != "-" => Some(OsString::from(&r[2])),
                "CLAUDE_CONFIG_DIR" if r[3] != "-" => Some(OsString::from(&r[3])),
                _ => None,
            }
        };
        let got = refused(Os::Mac, Path::new(&r[1]), &env, Path::new(&r[4]));
        println!("\nQA\t{}\t{:?}", r[0], got);
    }
}

/// out, claude, plug-in folder, work folder.
#[test]
fn zz_emit() {
    for r in table("QA2_EMIT") {
        let b = coagent_app::launch::plan::mac_script(
            Path::new(&r[1]),
            Path::new(&r[2]),
            Path::new(&r[3]),
        )
        .unwrap();
        std::fs::write(&r[0], &b).unwrap();
        println!("\nQA\temitted\t{}\t{}", r[0], b.len());
    }
}

/// name, HOME or -, COAGENT_APP_DATA_DIR or -.
#[test]
fn zz_layout() {
    for r in table("QA2_LAYOUT") {
        let env = |k: &str| -> Option<OsString> {
            match k {
                "HOME" if r[1] != "-" => Some(OsString::from(&r[1])),
                "COAGENT_APP_DATA_DIR" if r[2] != "-" => Some(OsString::from(&r[2])),
                _ => None,
            }
        };
        match Layout::from_env(&env, PathBuf::from("/nowhere")) {
            Ok(l) => {
                let usual = Path::new(&r[1]).join("Library/Application Support/CoAgent");
                println!("\nQA\t{}\tkept {:?}\tequals the usual folder by path: {}", r[0], l.coagent, l.coagent == usual);
            }
            Err(_) => println!("\nQA\t{}\tno data folder: no service", r[0]),
        }
    }
}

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
    until("the stranger answers", T, || UnixStream::connect(&sock).is_ok());
    (c, sock)
}

fn sock_of(r: &Run) -> PathBuf {
    coagent_daemon::datadir::ipc_path(&r.coagent.join("data")).unwrap()
}

fn move_owner_off(r: &Run, s: &Service) {
    let (mut c, ssock) = stranger(r);
    let f = StopFront::swap(r, ssock);
    println!("\nQA\tthe page is refused over the stranger: {}", s.page_ask(&Request::Status).is_err());
    println!("QA\tnot ours before End: {}", s.foreign());
    f.close();
    let sock = sock_of(r);
    std::fs::rename(sock.with_file_name("aside.sock"), &sock).unwrap();
    kill(c.id(), "TERM");
    let _ = c.wait();
}

fn waiting_reload(r: &Run) -> (Service, u32) {
    r.settings();
    let s = r.mac_probe(Between::Running, free_port(), Duration::from_secs(600));
    assert_eq!(s.start(), Line::Running);
    s.session_start().unwrap_or_else(|e| panic!("Start session: {e}"));
    let _line = invite(r);
    let d = s.daemon_pid().unwrap();
    s.reload();
    assert_eq!(s.daemon_pid(), Some(d));
    (s, d)
}

/// Passes requests to the app's own program; when one that ends the session has passed, does `then`
/// and passes the later ones to what `then` answers (or still to the same program).
fn front(
    r: &Run,
    then: impl FnOnce() -> Option<PathBuf> + Send + 'static,
) -> std::thread::JoinHandle<Vec<String>> {
    let sock = sock_of(r);
    let real = sock.with_file_name("e.sock");
    std::fs::rename(&sock, &real).unwrap();
    let l = UnixListener::bind(&sock).unwrap();
    std::thread::spawn(move || {
        let mut then = Some(then);
        let mut to = real;
        let mut later = vec![];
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
            let req: serde_json::Value = serde_json::from_str(&line).unwrap_or_default();
            let cmd = req["cmd"].as_str().unwrap_or("").to_string();
            if then.is_none() {
                later.push(cmd.clone());
            }
            let mut back = String::new();
            if let Ok(mut d) = UnixStream::connect(&to) {
                let _ = d.write_all(line.as_bytes());
                let _ = BufReader::new(&d).read_line(&mut back);
            }
            if cmd == "end" {
                if let Some(f) = then.take() {
                    if let Some(o) = f() {
                        to = o;
                    }
                }
            }
            let _ = c.write_all(back.as_bytes());
        }
        later
    })
}

fn tell(r: &Run, s: &Service, ended_ok: bool, ino: u64, later: Vec<String>) {
    use std::os::unix::fs::MetadataExt;
    let p = r.coagent.join("service/coagentd.log");
    println!("\nQA\tEnd answered Ok: {ended_ok}");
    println!("QA\tline after End: {:?}", s.line());
    println!("QA\ta program is held: {}", s.daemon_pid().is_some());
    println!("QA\tcoagentd.log is the same file (nothing started): {}", std::fs::metadata(p).unwrap().ino() == ino);
    println!("QA\tsent after End: {later:?}");
}

fn ino(r: &Run) -> u64 {
    use std::os::unix::fs::MetadataExt;
    std::fs::metadata(r.coagent.join("service/coagentd.log")).unwrap().ino()
}

/// The stranger met with no record of a program on the disk.
#[test]
fn zz_end_no_record() {
    let bin = bin_or_say("zz_end_no_record").expect("the programs");
    let r = Run::new(&bin, "qn");
    let (s, d) = waiting_reload(&r);
    move_owner_off(&r, &s);
    let (mut c, other) = stranger(&r);
    let i = ino(&r);
    let rec = r.coagent.join("service/daemon.json");
    let h = front(&r, move || {
        kill(d, "KILL");
        until("the program is gone", T, || !alive(d));
        std::fs::rename(&rec, rec.with_file_name("aside.json")).unwrap();
        Some(other)
    });
    let ok = s.session_end().is_ok();
    let line_now = s.line();
    println!("\nQA\tno record at the look: {}", !r.coagent.join("service/daemon.json").exists());
    println!("QA\tline at once: {line_now:?}");
    let later = h.join().unwrap();
    tell(&r, &s, ok, i, later);
    println!("QA\tQuit: {:?}", s.quit());
    kill(c.id(), "TERM");
    let _ = c.wait();
}

/// The app's own program, not held, still answers with the recorded pid when the restart looks, but
/// the saved settings have changed since End's look: it is not adoptable.
#[test]
fn zz_end_other_settings() {
    let bin = bin_or_say("zz_end_other_settings").expect("the programs");
    let r = Run::new(&bin, "qs");
    let (s, d) = waiting_reload(&r);
    move_owner_off(&r, &s);
    let i = ino(&r);
    let ws2 = r.run.join("ws2");
    dir(&ws2, 0o700);
    let co = r.coagent.clone();
    let h = front(&r, move || {
        coagent_app::service::settings_file::write_on(
            &co,
            &Settings {
                workspace: ws2,
                exclude: None,
            },
            true,
        )
        .unwrap();
        None
    });
    let ok = s.session_end().is_ok();
    println!("\nQA\tline at once: {:?}", s.line());
    println!("QA\theld at once: {:?}", s.daemon_pid().map(|p| p == d));
    let later = h.join().unwrap();
    tell(&r, &s, ok, i, later);
    println!("QA\tthe program still runs: {}", alive(d));
    println!("QA\tQuit: {:?}", s.quit());
    kill(d, "TERM");
}
