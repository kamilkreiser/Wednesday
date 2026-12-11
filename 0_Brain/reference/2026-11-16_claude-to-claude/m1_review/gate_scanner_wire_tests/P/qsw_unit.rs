//! QA-SCANNER-WIRE unit-level probes at H only (scratch, never committed).
//! (1) `share_verdict(&tool_input, coagent_scanner::scan)` for every share case of $QSW_CASES -> $QSW_UNIT_OUT.
//! (2) scanner failures: a scan fn that panics on the first / a middle / the last text of a call, and
//!     one whose panic is a real str-slicing panic over a text; run with --nocapture, stderr captured.
use coagent_daemon::gate::share_verdict;
use coagent_scanner::Verdict;
use serde_json::{json, Value};
use std::io::Write;
use std::sync::atomic::{AtomicUsize, Ordering};

static N: AtomicUsize = AtomicUsize::new(0);
static AT: AtomicUsize = AtomicUsize::new(usize::MAX);

fn scan_panics_at(t: &str) -> Verdict {
    let i = N.fetch_add(1, Ordering::SeqCst);
    if i == AT.load(Ordering::SeqCst) {
        panic!("QSW planted failure on text {i}");
    }
    coagent_scanner::scan(t)
}

fn scan_slices(t: &str) -> Verdict {
    // a real std slicing panic over the scanned text when it starts with a 2-byte char
    let head = &t[0..1];
    coagent_scanner::scan(head)
}

#[test]
fn qsw_unit_share_verdict_on_cases() {
    let cases = std::env::var("QSW_CASES").expect("QSW_CASES");
    let out = std::env::var("QSW_UNIT_OUT").expect("QSW_UNIT_OUT");
    let mut f = std::fs::File::create(out).unwrap();
    for line in std::fs::read_to_string(cases).unwrap().lines() {
        let c: Value = serde_json::from_str(line).unwrap();
        let id = c["id"].as_str().unwrap();
        if !(id.starts_with("send.") || id.starts_with("share.")) {
            continue;
        }
        let raw = c["raw"].as_str().unwrap().replace("@CWD@", "/w").replace("@SID@", "s");
        let v: Value = match serde_json::from_str(&raw) {
            Ok(v) => v,
            Err(e) => {
                writeln!(f, "{}", json!({"id": id, "parse_error": e.to_string()})).unwrap();
                continue;
            }
        };
        let ti = v.get("tool_input").cloned().unwrap_or(Value::Null);
        let sv = share_verdict(&ti, coagent_scanner::scan);
        writeln!(f, "{}", json!({"id": id, "share_verdict": format!("{sv:?}")})).unwrap();
    }
}

#[test]
fn qsw_unit_panics() {
    let three = json!({"audience": "people", "kind": "chat", "text": "please review the plan"});
    let flagged_last = json!({"audience": "people", "kind": "chat", "text": format!("{}{}", "q7", "Ab3".repeat(10))});
    for (name, input) in [("three clean", &three), ("two clean then flagged", &flagged_last)] {
        for at in [0usize, 1, 2] {
            N.store(0, Ordering::SeqCst);
            AT.store(at, Ordering::SeqCst);
            let r = share_verdict(input, scan_panics_at);
            eprintln!("QSWRESULT {name}: panic on text {at} of 3 -> {r:?} (texts scanned before/at the panic: {})", N.load(Ordering::SeqCst));
        }
    }
    N.store(0, Ordering::SeqCst);
    AT.store(usize::MAX, Ordering::SeqCst);
    eprintln!("QSWRESULT three clean, no panic -> {:?}", share_verdict(&three, scan_panics_at));
    eprintln!("QSWRESULT two clean then flagged, no panic -> {:?}", share_verdict(&flagged_last, scan_panics_at));
    let slicing = json!({"kind": "chat", "text": "\u{e9}tude QSWMARK-secretish-tail the rest of the text"});
    eprintln!("QSWRESULT slicing panic -> {:?}", share_verdict(&slicing, scan_slices));
}
