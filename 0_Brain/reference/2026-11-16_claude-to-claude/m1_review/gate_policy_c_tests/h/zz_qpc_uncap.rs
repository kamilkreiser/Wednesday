//! QA-POLICY-C (C-4): at main, scan B's canonical-window work and the second reading's NEW work with no bound, for
//! W-2's row and the row of kind K, through the public `shell::scan_free_text` (the check's own file).
use coagent_policy::*;
use serde_json::{json, Value};
#[test]
fn qpc_uncap() {
    for (name, p) in [("W-2 [\"x[-/a/a/…\"] 594", json!([format!("x[-{}", "/a".repeat(594))])),
                      ("kind K {\"text\":\"x[-/a/a/…\"} 420", json!({ "text": format!("x[-{}", "/a".repeat(420)) }))] {
        let url = "https://example.com/".to_string();
        let a = shell::scan_execute(&url, ShellKind::Bash).pieces;
        let canon: String = serde_json::to_string(&p).unwrap().chars().take(action::MAX_FREE_TEXT_CHARS).collect();
        let extra = canon.replace(['[', ']'], " ");
        let c = shell::scan_free_text(&[(url.clone(), true), (canon.clone(), true)], &a, usize::MAX - 1, u64::MAX - 1);
        let all = shell::scan_free_text(&[(url.clone(), true), (canon.clone(), true), (extra, true)], &a, usize::MAX - 1, u64::MAX - 1);
        let new: Vec<&String> = all.pieces.iter().skip(c.pieces.len()).collect();
        let comps: Vec<usize> = new.iter().map(|q| q.split(['/', '\\']).filter(|x| !x.is_empty()).count()).collect();
        let _: &Value = &p;
        println!("QPC-UNCAP {name}: canonical chars {} canonical work {} pieces {}; extra NEW work {} pieces {} components {} (max {})",
            canon.chars().count(), c.work, c.pieces.len(), all.work - c.work, new.len(), comps.iter().sum::<usize>(), comps.iter().max().unwrap_or(&0));
    }
}
