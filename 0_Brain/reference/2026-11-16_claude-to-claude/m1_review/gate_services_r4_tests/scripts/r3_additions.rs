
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
        _ => panic!("row {id}"),
    }
}
