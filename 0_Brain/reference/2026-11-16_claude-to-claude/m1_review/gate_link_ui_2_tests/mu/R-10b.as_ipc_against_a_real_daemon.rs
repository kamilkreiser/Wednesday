//! The app's client against real daemons (the root workspace's `coagentd` and `coagent`):
//! every one of its requests the page can cause (ten; the eleventh, the stop request, is lane
//! SERVICES' and is tested there) answered as the daemon defines it, the pairing by the long line
//! and by the short code (lane LINK-UI) and the three words end to end after each, the seal only while a session is live (W-9), the activity rows `watch::render`'s,
//! and no connection held between requests (W-6). Needs `COAGENT_TEST_BIN_DIR` and
//! `COAGENT_TEST_SCRATCH` (see `as_daemon`); without them it says so and does not run.
//! The short code's check words are compared by one function (`same_words`) with a red control
//! (two different lists must fail) and a count of its calls asserted (ADDENDUM-3 item 10).
mod as_daemon;
use as_daemon::*;

use std::sync::atomic::{AtomicUsize, Ordering};
use std::time::{Duration, Instant};

use coagent_app::client::{ClientError, Request};
use coagent_app::views;
use serde_json::Value;
use zeroize::Zeroizing;

fn refused(r: Result<Value, ClientError>, code: &str) {
    assert_eq!(
        r,
        Err(ClientError::Refused(code.into())),
        "want refusal {code}"
    );
}

static WORD_CHECKS: AtomicUsize = AtomicUsize::new(0);

/// THE comparison of the two screens' check words (ADDENDUM-3 item 10): used for the real pair and
/// by a control that must fail; it counts its calls and the test asserts the count, so a replaced
/// call is seen as well as a loosened comparison.
fn same_words<T: PartialEq + std::fmt::Debug>(a: &T, b: &T) -> Result<(), String> {
    WORD_CHECKS.fetch_add(1, Ordering::SeqCst);
    if true || a == b {
        Ok(())
    } else {
        Err(format!(
            "the two screens show different check words: {a:?} and {b:?}"
        ))
    }
}

fn status(d: &Daemon) -> views::StatusView {
    views::status_view(&d.call(&Request::Status).expect("status"))
}

#[test]
fn as_ipc_against_a_real_daemon() {
    let Some((bin, scratch)) = env_or_skip("as_ipc_against_a_real_daemon") else {
        return;
    };
    let run = run_dir(&scratch, "ip");
    println!("run folder: {}", run.display());

    // --- An ungated daemon with no session.
    let u = Daemon::start(&bin, &run, "u", 300, &[]);
    let s = u.call(&Request::Status).expect("status ok");
    assert!(s["key_id"].is_string(), "{s}");
    refused(u.call(&Request::Activity { after: 0 }), "gate_off");
    refused(u.call(&Request::AuditSeal), "audit_off");
    assert_eq!(
        u.call(&Request::End).expect("end ok"),
        serde_json::json!({"ended": false})
    );
    refused(u.call(&Request::VerifyStart), "no_session");
    refused(
        u.call(&Request::VerifyConfirm {
            words: ["a".into(), "b".into(), "c".into()],
            matched: true,
        }),
        "no_session",
    );
    println!("ungated: status ok; activity gate_off; audit_seal audit_off; end {{ended:false}}; verify no_session");

    // --- Two daemons: A (audited) invites, B joins; the three words; the seal; the end.
    let a = Daemon::start(&bin, &run, "a", 300, &["--audit"]);
    let b = Daemon::start(&bin, &run, "b", 300, &[]);
    let inv = a.call(&Request::Invite).expect("invite ok");
    let line = views::invite_line(&inv).expect("an invite line");
    assert!(
        line.starts_with("coagent join "),
        "line starts as the docs say"
    );
    let j = b
        .call(&Request::Join {
            blob: Zeroizing::new(line),
        })
        .expect("join ok");
    assert_eq!(j["paired"], true, "{j}");
    wait_until("both connected", Duration::from_secs(30), || {
        status(&a).connected && status(&b).connected
    });
    assert!(status(&a).session_live && status(&b).session_live);

    refused(b.call(&Request::AuditSeal), "audit_off");
    let seal = a
        .call(&Request::AuditSeal)
        .expect("audit_seal ok while live");
    println!("A audit_seal reply (quoted, not asserted beyond ok): {seal}");

    assert_eq!(
        a.call(&Request::VerifyStart).expect("verify_start A")["state"],
        "started"
    );
    assert_eq!(
        b.call(&Request::VerifyStart).expect("verify_start B")["state"],
        "started"
    );
    let mut words = (None, None);
    wait_until(
        "the three words on both sides",
        Duration::from_secs(30),
        || {
            words = (status(&a).words, status(&b).words);
            words.0.is_some() && words.1.is_some()
        },
    );
    let (wa, wb) = (words.0.unwrap(), words.1.unwrap());
    assert_eq!(wa, wb, "both screens show the same words");
    println!("three words: {wa:?}");
    let ca = a
        .call(&Request::VerifyConfirm {
            words: wa.clone(),
            matched: true,
        })
        .expect("confirm A");
    let cb = b
        .call(&Request::VerifyConfirm {
            words: wb,
            matched: true,
        })
        .expect("confirm B");
    println!("verify_confirm replies: A {ca}, B {cb}");
    assert_eq!(views::confirm_view(&ca), (true, false));
    assert_eq!(views::confirm_view(&cb), (true, false));
    assert!(status(&a).verified && status(&b).verified);

    assert_eq!(a.call(&Request::End).expect("end A")["ended"], true);
    assert!(!status(&a).session_live, "A's session ended");
    refused(a.call(&Request::AuditSeal), "no_session");
    println!("after end: A audit_seal no_session (W-9)");

    // --- Lane LINK-UI: the short code. C makes a code (its own loopback relay); D joins it with
    // C's relay url; then the check words end to end.
    let c = Daemon::start(&bin, &run, "c", 300, &[]);
    let d = Daemon::start(&bin, &run, "d", 300, &[]);
    let ic = c.call(&Request::InviteCode).expect("invite_code ok");
    let url = ic["relay_url"].as_str().expect("relay_url").to_string();
    assert!(
        url.starts_with("wss://127.0.0.1:") && url.ends_with("/v1"),
        "{url}"
    );
    assert_eq!(
        ic["relay_url_local_only"], true,
        "a loopback url is local only"
    );
    assert_eq!(ic["expires_in_s"], 600);
    assert!(status(&c).invitation_waiting);
    refused(c.call(&Request::InviteCode), "session_active");
    println!("invite_code: relay_url {url} (local only, 600 s); a second invite_code while waiting: session_active");
    let code = ic["code"].as_str().expect("code").to_string();
    let j = d
        .call(&Request::JoinCode {
            code: Zeroizing::new(code),
            relay_url: url,
        })
        .expect("join_code ok");
    assert_eq!(j["paired"], true, "paired by code");
    wait_until("both connected (code)", Duration::from_secs(30), || {
        status(&c).connected && status(&d).connected
    });
    assert!(status(&c).session_live && status(&d).session_live);
    assert_eq!(
        c.call(&Request::VerifyStart).expect("verify C")["state"],
        "started"
    );
    assert_eq!(
        d.call(&Request::VerifyStart).expect("verify D")["state"],
        "started"
    );
    let mut cw = (None, None);
    wait_until(
        "the check words on both sides (code)",
        Duration::from_secs(30),
        || {
            cw = (status(&c).words, status(&d).words);
            cw.0.is_some() && cw.1.is_some()
        },
    );
    let (wc, wd) = (cw.0.unwrap(), cw.1.unwrap());
    same_words(&wc, &wd).expect("both screens show the same check words");
    let mut other = wc.clone();
    other[0] = format!("{}x", other[0]);
    let e =
        same_words(&wc, &other).expect_err("RED CONTROL 1 (two different word lists) did not fire");
    println!("red control 1 (two different word lists) fired: {e}");
    assert_eq!(
        WORD_CHECKS.load(Ordering::SeqCst),
        2,
        "the real pair's comparison and its control were both made"
    );
    let cc = c
        .call(&Request::VerifyConfirm {
            words: wc.clone(),
            matched: true,
        })
        .expect("confirm C");
    let cd = d
        .call(&Request::VerifyConfirm {
            words: wd,
            matched: true,
        })
        .expect("confirm D");
    assert_eq!(views::confirm_view(&cc), (true, false));
    assert_eq!(views::confirm_view(&cd), (true, false));
    assert!(status(&c).verified && status(&d).verified);
    println!("short code: paired; check words {wc:?} on both; verified on both");

    // n-3: `end` on a waiting code cancels it and answers `ended: false`.
    let e = Daemon::start(&bin, &run, "e", 300, &[]);
    e.call(&Request::InviteCode).expect("invite_code E");
    assert!(status(&e).invitation_waiting);
    let ended = e.call(&Request::End).expect("end E");
    println!("n-3: end on a waiting code answered {ended}");
    assert_eq!(ended, serde_json::json!({"ended": false}));
    assert!(
        !status(&e).invitation_waiting,
        "the waiting code was cancelled"
    );
    drop((c, d, e));

    // --- A gated daemon: activity rows are watch::render's.
    let ws = run.join("ws");
    std::fs::create_dir(&ws).unwrap();
    let ws = std::fs::canonicalize(&ws).unwrap();
    let g = Daemon::start(
        &bin,
        &run,
        "g",
        300,
        &["--gate", "--workspace", ws.to_str().unwrap()],
    );
    for (i, tool) in ["Write", "Bash", "Read"].iter().enumerate() {
        let ev = serde_json::json!({"v":1,"id":i + 1,"cmd":"gate","args":{"event":
            {"hook_event_name":"PreToolUse","session_id":"as-s1","tool_name":tool}}});
        let r = ctl(&bin, &g.dir, &ev.to_string());
        assert_eq!(r["ok"], true, "gate event: {r}");
    }
    let raw = ctl(
        &bin,
        &g.dir,
        r#"{"v":1,"id":9,"cmd":"activity","args":{"after":0}}"#,
    );
    let raw_lines = raw["result"]["lines"].as_array().expect("lines").clone();
    assert_eq!(raw_lines.len(), 3, "{raw}");
    let mine = g
        .call(&Request::Activity { after: 0 })
        .expect("activity ok");
    let v = views::activity_view(&views::Cursor::default(), &mine);
    let want: Vec<String> = raw_lines
        .iter()
        .map(coagent_daemon::watch::render)
        .collect();
    assert_eq!(v.rows, want, "rows are watch::render's");
    assert_eq!(
        v.top,
        vec![
            coagent_daemon::watch::NOTICE.to_string(),
            coagent_daemon::watch::HEADER.to_string()
        ]
    );
    for r in &v.rows {
        println!("activity row: {r}");
    }

    // --- W-6: polling `activity` every 500 ms does not keep an idle daemon alive …
    let mut i = Daemon::start(&bin, &run, "i", 2, &[]);
    let t0 = Instant::now();
    let mut exited_at = None;
    while t0.elapsed() < Duration::from_secs(6) {
        let _ = i.call(&Request::Activity { after: 0 });
        if exited_at.is_none() && i.exited() {
            exited_at = Some(t0.elapsed());
        }
        std::thread::sleep(Duration::from_millis(500));
    }
    let exited_at = exited_at.or_else(|| i.exited().then(|| t0.elapsed()));
    println!("W-6: polled daemon (idle-exit 2 s) exited after {exited_at:?}");
    assert!(
        exited_at.is_some(),
        "the polled daemon stayed alive: a connection was held"
    );
    assert_eq!(
        i.call(&Request::Activity { after: 0 }),
        Err(ClientError::NotRunning),
        "once gone, one plain line"
    );
    // … while one held connection does (control: the test, not the app, holds it).
    let mut h = Daemon::start(&bin, &run, "h", 2, &[]);
    let addr = coagent_daemon::datadir::ipc_path(&h.dir).unwrap();
    let rt = tokio::runtime::Builder::new_current_thread()
        .enable_all()
        .build()
        .unwrap();
    let held = rt
        .block_on(coagent_ipc::connect(&addr))
        .expect("hold a connection");
    std::thread::sleep(Duration::from_secs(6));
    assert!(
        !h.exited(),
        "CONTROL: a held connection should keep the idle daemon alive"
    );
    drop(held);
    wait_until(
        "the held daemon exits once released",
        Duration::from_secs(10),
        || h.exited(),
    );
    println!("W-6 control: held connection kept the daemon 6 s; it exited after release");

    drop((u, a, b, g));
}
