//! QA-SCANNER-WIRE-2 probe (scratch only, never committed): share_verdict on inputs no lane test holds.
use coagent_daemon::gate::share_verdict;
use coagent_scanner::{scan, Verdict};
use serde_json::json;

fn clean(n: usize) -> String {
    let w = ["the", "build", "is", "green", "now", "please", "review", "plan", "next", "step"];
    let mut t = String::new();
    let mut i = 0;
    while t.len() < n {
        t.push_str(w[i % w.len()]);
        t.push(' ');
        i += 7;
    }
    t.truncate(n);
    t
}
fn scan_panics_on_kaboom(t: &str) -> Verdict {
    if t.contains("kaboom") {
        panic!("probe panic")
    }
    scan(t)
}

#[test]
fn qsw2_probe() {
    let tok = format!("{}{}", "q7", "Xb".repeat(14)); // a run of 30, letter + digit
    let bearer = format!("{}{} {}", "Bear", "er", "q7Rk2Lm9Np4T");
    let long_tok = format!("{tok}\n{}", clean(2000));
    let long_bear = format!("{bearer}\n{}", clean(30000));
    let mid = format!("{}\n{bearer}\n{}", clean(3000), clean(3000));
    let utf = format!("{}{bearer}\n{}", "é".repeat(600), clean(1500)); // multi-byte prefix
    for (name, t) in [("token_then_2000_clean", &long_tok), ("bearer_then_30000_clean", &long_bear), ("bearer_mid_of_6000", &mid), ("bearer_after_1200B_of_e_acute_then_1500", &utf)] {
        assert_ne!(scan(t), Verdict::Clean, "fixture {name} is flagged by the scanner");
        let v = share_verdict(&json!({"kind": "chat", "text": t}), scan);
        println!("PROBE real-scanner {name} len={} -> {:?}", t.len(), v);
    }
    // Y2: a flagged text in `kind` (scanned first, name order) and a panicking text in `text`.
    let v = share_verdict(&json!({"kind": tok, "text": "kaboom now"}), scan_panics_on_kaboom);
    println!("PROBE flagged-kind_then_panic-text -> {:?}", v);
    let v = share_verdict(&json!({"kind": "chat", "re": "kaboom now", "text": tok}), scan_panics_on_kaboom);
    println!("PROBE panic-re_then_flagged-text -> {:?}", v);
    let v = share_verdict(&json!({"kind": tok.clone(), "re": "the plan", "text": "kaboom now"}), scan_panics_on_kaboom);
    println!("PROBE flagged-kind_clean-re_panic-text -> {:?}", v);
    let v = share_verdict(&json!({"kind": tok, "text": "the build is green"}), scan);
    println!("PROBE flagged-kind_clean-text real -> {:?}", v);
}
