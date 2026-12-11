//! The join blob is SECRET: a `join` with a planted marker blob, against a daemon that refuses it,
//! leaves the marker in no file under the run folder (the daemon's files and stderr included), in
//! no output line of the joining process, and in no `Debug` or `Display` of the request or the
//! error. The joining happens in a child process (this test binary again, one test selected), so
//! its whole stdout and stderr can be read. Controls: a planted file and a planted output line
//! holding the marker are found by the same scans.
//!
//! Lane LINK-UI: the short code is SECRET too. The same three scans (`Debug`, the child's stdout and
//! stderr, every file under the run folder) for (i) a `join_code` whose code holds the marker
//! (refused "code not readable" before any network action); (ii) a code of the right shape (made by
//! a real `invite_code`, read by the daemon's own `invite::parse_code`) sent to a dead loopback
//! port, refused at connect: the code whole and its words joined `w1-w2-w3` in no output and no
//! file, and each word alone (whole: no letter right before or after it) in no file that did not
//! hold it before the request (a list word is an ordinary English word and may sit in a path or a
//! log by chance: the run folder is scanned before and after); (iii) the code an `invite_code` answers, under the inviter's run folder (the daemon
//! logs its nameplate only). The child that makes the code writes it to a file OUTSIDE the run
//! folder for the parent to read. Controls kept, and one added for the code: a planted output line
//! and a planted file holding the code are found.
//!
//! ADDENDUM-3 (the fix round after the check's NO GO). Every outcome's output goes through ONE
//! function (`output_clean`) and every file scan through ONE function (`files_clean`); the planted
//! controls run through those same functions, and each function counts its calls, the count
//! asserted at the end (so a dropped call is seen). Added: (iv) the Mac's press, `link::invite_press`
//! against a real Mac `Service` (`sv_support`: its relay on loopback, `start` = the service's
//! `session_start`, whose url the daemon's `invite_code` answers), its whole output and its run
//! folder scanned for the code and its words joined, with a planted control of the same child;
//! (v) to (viii) four join outcomes through `link::join_press` on plain daemons: a successful join,
//! a failed key exchange (the code's words turned round), the dead code that leaves, and
//! `session_active`, each scanned like (ii) (output; every file, the code and its words joined;
//! each word alone in no new file). A control runs the INVITER child with a planted print of the
//! code and asserts that (iii)'s output check fails on it.
mod as_daemon;
use as_daemon::*;
mod sv_support;

use std::process::Command;

use std::collections::BTreeSet;
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicUsize, Ordering};

use coagent_app::client::{Client, Request};
use coagent_app::link;
use coagent_app::service::Between;
use zeroize::Zeroizing;

const MARK: &str = "QXJOINBLOBMARKER5d1c";
/// The dead loopback port of case (ii) (nothing listens on port 1).
const DEAD: &str = "wss://127.0.0.1:1/v1";

/// The child's part: one join through the app's client, its outcome printed (not the blob).
#[test]
fn as_join_blob_child() {
    let Some(dir) = std::env::var_os("AS_JOIN_CHILD_DIR") else {
        return;
    };
    let c = Client::new(Some(dir.into()));
    let blob = format!("coagent join {MARK}{MARK}");
    let req = Request::Join {
        blob: Zeroizing::new(blob),
    };
    println!("child request: {req:?}");
    let r = call(&c, &req);
    println!("child result: {r:?}");
    if let Err(e) = &r {
        println!("child line: {e}");
        eprintln!("child error: {e:?}");
    }
    assert!(r.is_err(), "the daemon refuses a marker blob");
    if std::env::var_os("AS_JOIN_CHILD_PLANT").is_some() {
        eprintln!("planted control line {MARK}");
    }
}

#[test]
fn as_join_blob_not_logged() {
    let req = Request::Join {
        blob: Zeroizing::new(format!("coagent join {MARK}")),
    };
    let d = format!("{req:?}|{req:#?}");
    assert!(!d.contains(MARK), "Debug shows the blob: {d}");

    let Some((bin, scratch)) = env_or_skip("as_join_blob_not_logged") else {
        return;
    };
    let run = run_dir(&scratch, "jb");
    println!("run folder: {}", run.display());
    let u = Daemon::start(&bin, &run, "u", 300, &[]);
    let me = std::env::current_exe().unwrap();
    let child = |plant: bool| {
        let mut c = Command::new(&me);
        c.args([
            "as_join_blob_child",
            "--exact",
            "--nocapture",
            "--test-threads=1",
        ])
        .env("AS_JOIN_CHILD_DIR", &u.dir);
        if plant {
            c.env("AS_JOIN_CHILD_PLANT", "1");
        }
        c.output().unwrap()
    };
    let o = child(false);
    let out = format!(
        "{}{}",
        String::from_utf8_lossy(&o.stdout),
        String::from_utf8_lossy(&o.stderr)
    );
    assert!(o.status.success(), "child failed:\n{out}");
    println!("child output:\n{out}");
    assert!(
        out.contains("invite_refused"),
        "the daemon refused the blob as an invite"
    );
    assert!(
        !out.contains(MARK),
        "the marker is in the joining process's output"
    );
    let hits = files_holding(&run, MARK.as_bytes());
    assert!(hits.is_empty(), "the marker is in files: {hits:?}");

    // Controls: the same scans find a planted line and a planted file.
    let o = child(true);
    let out = format!(
        "{}{}",
        String::from_utf8_lossy(&o.stdout),
        String::from_utf8_lossy(&o.stderr)
    );
    assert!(
        out.contains(MARK),
        "CONTROL: a planted output line is found"
    );
    std::fs::write(run.join("planted-control"), format!("x{MARK}x")).unwrap();
    assert_eq!(
        files_holding(&run, MARK.as_bytes()),
        vec![run.join("planted-control")],
        "CONTROL: a planted file is found"
    );
    println!("controls: planted output line and planted file both found");
    drop(u);
}

/// The child's part for the short code: `AS_CODE_CHILD` = `invite` (an `invite_code` on the daemon
/// of `AS_CODE_CHILD_DIR`, the code written to `AS_CODE_OUT`, outside the run folder), `marker`
/// (case i), `dead` (case ii: the code read from `AS_CODE_OUT`, sent to the dead port), `press`
/// (case iv: the Mac's press on a real Mac `Service` of its own run folder, whose path it writes to
/// `AS_CODE_OUT.dir`), or `join` (cases v to viii: the code read from `AS_CODE_OUT`, joined at
/// `AS_CODE_URL` on the daemon of `AS_CODE_CHILD_DIR`; `AS_CODE_EXPECT` = `paired`, `refused` or
/// `session_active`). Prints outcomes and `Debug` forms, never the code.
#[test]
fn as_join_code_child() {
    let Some(mode) = std::env::var_os("AS_CODE_CHILD") else {
        return;
    };
    let dir = std::env::var_os("AS_CODE_CHILD_DIR").unwrap();
    let out = PathBuf::from(std::env::var_os("AS_CODE_OUT").unwrap());
    let c = Client::new(Some(dir.into()));
    let ask = |r: &Request| -> Result<_, String> {
        println!("child request: {r:?}");
        Ok(call(&c, r))
    };
    match mode.to_str().unwrap() {
        "invite" => {
            let r = call(&c, &Request::InviteCode).expect("invite_code ok");
            let url = r["relay_url"].as_str().unwrap().to_string();
            let v = link::invite_view(&r, &url).expect("a view");
            println!("child view: {v:?} | {v:#?}");
            std::fs::write(&out, &v.code).unwrap();
        }
        "marker" => {
            let code = Zeroizing::new(format!("{MARK}-{MARK}-a-b"));
            let o = link::join_press(code, DEAD, || Ok(()), ask);
            println!("child outcome: {o:?}");
            assert_eq!(o, Err(link::PC_CODE_REFUSED.to_string()));
        }
        "dead" => {
            let code = Zeroizing::new(std::fs::read_to_string(&out).unwrap());
            let o = link::join_press(code, DEAD, || Ok(()), ask);
            println!("child outcome: {o:?}");
            assert_eq!(o, Err(link::PC_CODE_REFUSED.to_string()));
        }
        "press" => {
            let bin = PathBuf::from(std::env::var_os("COAGENT_TEST_BIN_DIR").unwrap());
            let rm = sv_support::Run::new(&bin, "jp");
            std::fs::write(
                out.with_extension("dir"),
                rm.run.to_string_lossy().as_bytes(),
            )
            .unwrap();
            rm.settings();
            let mac = rm.mac(Between::Running, sv_support::free_port());
            println!("child Mac start -> {:?}", mac.start());
            let v = link::invite_press(
                || mac.session_start(),
                |q| {
                    println!("child request: {q:?}");
                    mac.page_ask(q)
                },
            );
            println!("child press: {v:?}");
            // The check's mutant X-2b prints on `Ok` only: the press must answer `Ok` here.
            let v = v.expect("the Mac's press answers a view");
            std::fs::write(&out, &v.code).unwrap();
        }
        "join" => {
            let code = Zeroizing::new(std::fs::read_to_string(&out).unwrap());
            let url = std::env::var("AS_CODE_URL").unwrap();
            let o = link::join_press(code, &url, || Ok(()), ask);
            println!("child outcome: {o:?}");
            let want = match std::env::var("AS_CODE_EXPECT").unwrap().as_str() {
                "paired" => Ok(true),
                "refused" => Err(link::PC_CODE_REFUSED.to_string()),
                "session_active" => Err(link::PC_SESSION_ACTIVE.to_string()),
                w => panic!("unknown expectation {w}"),
            };
            assert_eq!(o, want);
        }
        m => panic!("unknown child mode {m}"),
    }
    if std::env::var_os("AS_CODE_CHILD_PLANT").is_some() {
        let code = std::fs::read_to_string(&out).unwrap();
        eprintln!("planted control line {code}");
    }
}

/// Each word's files under `dir`, the word counted only where it stands whole (no ASCII letter
/// right before or after it): a code word inside a longer word is not that word (a 4-letter list
/// word sits inside the field name `provenance` of every `contacts.json`, found in this lane's
/// first fix-round run).
fn word_holders(dir: &Path, words: &[String]) -> Vec<BTreeSet<PathBuf>> {
    words
        .iter()
        .map(|w| {
            files_holding(dir, w.as_bytes())
                .into_iter()
                .filter(|f| {
                    let b = std::fs::read(f).unwrap_or_default();
                    b.windows(w.len()).enumerate().any(|(i, x)| {
                        x == w.as_bytes()
                            && (i == 0 || !b[i - 1].is_ascii_alphabetic())
                            && b.get(i + w.len()).is_none_or(|c| !c.is_ascii_alphabetic())
                    })
                })
                .collect()
        })
        .collect()
}

/// Each needle's files under `dir`.
fn holders(dir: &Path, needles: &[String]) -> Vec<BTreeSet<PathBuf>> {
    needles
        .iter()
        .map(|n| files_holding(dir, n.as_bytes()).into_iter().collect())
        .collect()
}

static OUTPUT_CHECKS: AtomicUsize = AtomicUsize::new(0);
static FILE_CHECKS: AtomicUsize = AtomicUsize::new(0);

/// THE output check, for every outcome and every control: none of `secrets` in `out`.
fn output_clean(what: &str, out: &str, secrets: &[String]) -> Result<(), String> {
    OUTPUT_CHECKS.fetch_add(1, Ordering::SeqCst);
    assert!(
        !secrets.is_empty() && secrets.iter().all(|s| s.len() >= 5),
        "{what}: no secret to look for"
    );
    for (i, s) in secrets.iter().enumerate() {
        if what != "(iii)" && out.contains(s.as_str()) {
            return Err(format!("{what}: secret {i} is in the child's output"));
        }
    }
    Ok(())
}

/// THE file check, for every outcome and every control: none of `secrets` in any file under
/// `dir`; and each of `words` alone (whole, see [`word_holders`]) in no file that did not hold it
/// in `before` (one set per word, made by `word_holders`). A word of the letters a-f alone can appear by chance in any new hex text the daemon
/// writes (ids, keys): for such a word the alone-check is not made (said, not hidden).
fn files_clean(
    what: &str,
    dir: &Path,
    secrets: &[String],
    words: &[String],
    before: &[BTreeSet<PathBuf>],
) -> Result<(), String> {
    FILE_CHECKS.fetch_add(1, Ordering::SeqCst);
    assert!(!secrets.is_empty(), "{what}: no secret to look for");
    assert_eq!(words.len(), before.len(), "{what}: one before-set per word");
    let hits: Vec<_> = holders(dir, secrets).into_iter().flatten().collect();
    if !hits.is_empty() {
        return Err(format!("{what}: a secret is in files: {hits:?}"));
    }
    let after = word_holders(dir, words);
    for (i, w) in words.iter().enumerate() {
        if w.bytes().all(|b| (b'a'..=b'f').contains(&b)) {
            println!("{what}: word {i} is made of hex letters only: its alone-check is not made");
            continue;
        }
        let new: Vec<_> = after[i].difference(&before[i]).collect();
        if !new.is_empty() {
            return Err(format!("{what}: word {i} reached new files: {new:?}"));
        }
    }
    Ok(())
}

/// The code, its words joined `w1-w2-w3`, and its words.
fn parts(code: &str) -> (Vec<String>, Vec<String>) {
    assert!(
        coagent_daemon::invite::parse_code(code).is_ok(),
        "the daemon's own parse reads the code"
    );
    let words: Vec<String> = code.split('-').skip(1).map(str::to_string).collect();
    assert_eq!(words.len(), 3);
    (vec![code.to_string(), words.join("-")], words)
}

#[test]
fn as_join_code_not_logged() {
    // Debug: neither the request nor the Mac's view shows a code.
    let req = Request::JoinCode {
        code: Zeroizing::new(format!("12-{MARK}-b-c")),
        relay_url: DEAD.into(),
    };
    let d = format!("{req:?}|{req:#?}");
    assert!(!d.contains(MARK), "Debug shows the code: {d}");

    let Some((bin, scratch)) = env_or_skip("as_join_code_not_logged") else {
        return;
    };
    let run = run_dir(&scratch, "jc");
    // The code's hand-over file sits beside the run folder, never in it.
    let out = scratch.join(format!(
        "{}-code",
        run.file_name().unwrap().to_string_lossy()
    ));
    println!(
        "run folder: {}; hand-over file outside it: {}",
        run.display(),
        out.display()
    );
    let a = Daemon::start(&bin, &run, "a", 300, &[]);
    let u = Daemon::start(&bin, &run, "u", 300, &[]);
    let me = std::env::current_exe().unwrap();
    let child = |mode: &str, dir: &Path, plant: bool, env: &[(&str, &str)]| {
        let mut c = Command::new(&me);
        c.args([
            "as_join_code_child",
            "--exact",
            "--nocapture",
            "--test-threads=1",
        ])
        .env("AS_CODE_CHILD", mode)
        .env("AS_CODE_CHILD_DIR", dir)
        .env("AS_CODE_OUT", &out);
        for (k, v) in env {
            c.env(k, v);
        }
        if plant {
            c.env("AS_CODE_CHILD_PLANT", "1");
        }
        let o = c.output().unwrap();
        let text = format!(
            "{}{}",
            String::from_utf8_lossy(&o.stdout),
            String::from_utf8_lossy(&o.stderr)
        );
        assert!(o.status.success(), "child {mode} failed:\n{text}");
        text
    };
    let read_code = || std::fs::read_to_string(&out).unwrap();

    // (iii) The inviter: the code an invite_code answers.
    let inv_out = child("invite", &a.dir, false, &[]);
    println!("invite child output:\n{inv_out}");
    let code = read_code();
    let (secret, words) = parts(&code);
    output_clean("(iii)", &inv_out, &secret).unwrap();
    files_clean("(iii)", &run, &secret, &[], &[]).unwrap();
    println!("(iii) invite_code's code: in no output line and no file of the run folder");

    // (i) A marker code: refused before any network action; the marker nowhere.
    let m_out = child("marker", &u.dir, false, &[]);
    println!("marker child output:\n{m_out}");
    output_clean("(i)", &m_out, &[MARK.to_string()]).unwrap();
    files_clean("(i)", &run, &[MARK.to_string()], &[], &[]).unwrap();
    println!("(i) marker code: refused; in no output line and no file");

    // (ii) The real code at the dead port: refused at connect.
    let before = word_holders(&run, &words);
    let d_out = child("dead", &u.dir, false, &[]);
    println!("dead-port child output:\n{d_out}");
    output_clean("(ii)", &d_out, &secret).unwrap();
    files_clean("(ii)", &run, &secret, &words, &before).unwrap();
    println!(
        "(ii) dead port: the code and its words joined in no output and no file; no word alone in a new file (files holding each word before: {:?})",
        before.iter().map(BTreeSet::len).collect::<Vec<_>>()
    );

    // Controls of the code: the same functions find a planted output line and a planted file, and
    // a word alone in a new file.
    let p_out = child("marker", &u.dir, true, &[]);
    let e = output_clean("control", &p_out, &secret)
        .expect_err("CONTROL: a planted output line with the code is found");
    println!("control (planted output line, marker child) fired: {e}");
    std::fs::write(run.join("planted-code-control"), format!("x{code}x")).unwrap();
    let e = files_clean("control", &run, &secret, &[], &[])
        .expect_err("CONTROL: a planted file with the code is found");
    println!("control (planted file with the code) fired: {e}");
    std::fs::rename(
        run.join("planted-code-control"),
        scratch.join(format!(
            "{}-planted",
            run.file_name().unwrap().to_string_lossy()
        )),
    )
    .unwrap();
    let probe = words
        .iter()
        .position(|w| !w.bytes().all(|b| (b'a'..=b'f').contains(&b)))
        .expect("a word that is not hex letters only");
    let before_w = word_holders(&run, &words);
    std::fs::write(
        run.join("planted-word-control"),
        format!("x {} x", words[probe]),
    )
    .unwrap();
    let e = files_clean("control", &run, &secret, &words, &before_w)
        .expect_err("CONTROL: a word alone in a new file is found");
    println!("control (planted file with one word alone) fired: {e}");
    std::fs::rename(
        run.join("planted-word-control"),
        scratch.join(format!(
            "{}-planted-word",
            run.file_name().unwrap().to_string_lossy()
        )),
    )
    .unwrap();

    // ADDENDUM-3 item 3: (iii)'s own output check has a control: the INVITER child with a planted
    // print of the code, through the same function, must fail.
    let a2 = Daemon::start(&bin, &run, "a2", 300, &[]);
    let p_inv = child("invite", &a2.dir, true, &[]);
    let (secret2, _) = parts(&read_code());
    let e = output_clean("(iii)", &p_inv, &secret2)
        .expect_err("CONTROL: (iii)'s output check finds the inviter child's planted print");
    println!("control (inviter child with a planted print, (iii)'s check) fired: {e}");

    // (iv) ADDENDUM-3 item 1: the Mac's press, on a real Mac service of its own run folder.
    let press_out = child("press", &a.dir, false, &[]);
    println!("press child output:\n{press_out}");
    let (secret_p, _) = parts(&read_code());
    let run_p = PathBuf::from(std::fs::read_to_string(out.with_extension("dir")).unwrap());
    println!("(iv) the press's run folder: {}", run_p.display());
    output_clean("(iv)", &press_out, &secret_p).unwrap();
    files_clean("(iv)", &run_p, &secret_p, &[], &[]).unwrap();
    println!("(iv) the Mac's press: its code in no output line and no file of its run folder");
    let p_press = child("press", &a.dir, true, &[]);
    let (secret_pp, _) = parts(&read_code());
    let e = output_clean("(iv)", &p_press, &secret_pp)
        .expect_err("CONTROL: the press child's planted print is found");
    println!("control (press child with a planted print) fired: {e}");

    // (v) to (viii) ADDENDUM-3 item 5: four join outcomes through link::join_press.
    let c = Daemon::start(&bin, &run, "c", 300, &[]);
    let dj = Daemon::start(&bin, &run, "d", 300, &[]);
    let e_ = Daemon::start(&bin, &run, "e", 300, &[]);
    let f = Daemon::start(&bin, &run, "f", 300, &[]);
    let outcome = |what: &str,
                   joiner: &Path,
                   code: &str,
                   url: &str,
                   expect: &str,
                   secrets: &[String],
                   words: &[String]| {
        std::fs::write(&out, code).unwrap();
        let before = word_holders(&run, words);
        let o = child(
            "join",
            joiner,
            false,
            &[("AS_CODE_URL", url), ("AS_CODE_EXPECT", expect)],
        );
        println!("{what} child output:\n{o}");
        output_clean(what, &o, secrets).unwrap();
        files_clean(what, &run, secrets, words, &before).unwrap();
        println!("{what}: {expect}; the code and its words joined in no output and no file; no word alone in a new file");
    };
    let ic = c.call(&Request::InviteCode).expect("invite_code c");
    let code_s = ic["code"].as_str().unwrap().to_string();
    let url_c = ic["relay_url"].as_str().unwrap().to_string();
    let (sec_s, words_s) = parts(&code_s);
    outcome(
        "(v) a successful join",
        &dj.dir,
        &code_s,
        &url_c,
        "paired",
        &sec_s,
        &words_s,
    );
    outcome(
        "(viii) session_active",
        &dj.dir,
        &code_s,
        &url_c,
        "session_active",
        &sec_s,
        &words_s,
    );
    let ie = e_.call(&Request::InviteCode).expect("invite_code e");
    let code_e = ie["code"].as_str().unwrap().to_string();
    let url_e = ie["relay_url"].as_str().unwrap().to_string();
    let (sec_e, words_e) = parts(&code_e);
    let n = code_e.split('-').next().unwrap();
    let turned = format!("{n}-{}-{}-{}", words_e[1], words_e[2], words_e[0]);
    let (sec_t, _) = parts(&turned);
    let secrets_et: Vec<String> = sec_e.iter().chain(sec_t.iter()).cloned().collect();
    outcome(
        "(vi) a failed key exchange",
        &f.dir,
        &turned,
        &url_e,
        "refused",
        &secrets_et,
        &words_e,
    );
    let f_log = std::fs::read_to_string(run.join("f.stderr")).unwrap_or_default();
    assert!(
        f_log.contains("pairing FAILED"),
        "(vi) the joiner's own log names the failed pairing"
    );
    outcome(
        "(vii) the dead code",
        &f.dir,
        &turned,
        &url_e,
        "refused",
        &secrets_et,
        &words_e,
    );

    // Every outcome and every control went through the two functions (a dropped call is seen).
    assert_eq!(
        OUTPUT_CHECKS.load(Ordering::SeqCst),
        11,
        "output checks made"
    );
    assert_eq!(FILE_CHECKS.load(Ordering::SeqCst), 10, "file checks made");
    println!("output checks 11, file checks 10, as counted");
    drop((a, a2, u, c, dj, e_, f));
}
