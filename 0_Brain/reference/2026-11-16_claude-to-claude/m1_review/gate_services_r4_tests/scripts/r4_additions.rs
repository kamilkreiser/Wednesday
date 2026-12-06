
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
