//! QA-SCANNER-WIRE probe (scratch only, never committed). Plays every case of $QSW_CASES through the
//! real `coagent-hook` against one real `coagentd --gate` and writes one JSON line per case to
//! $QSW_OUT: the hook's exit code, stdout, stderr, and the activity lines the case added.
mod la_support;
mod p1p_support;
use p1p_support::*;
use serde_json::{json, Value};
use std::io::Write;

#[test]
fn qsw_probes() {
    let cases = std::env::var("QSW_CASES").expect("QSW_CASES");
    let out = std::env::var("QSW_OUT").expect("QSW_OUT");
    let mut run = Run::new("qsw_probes");
    let args = run.gate_args();
    let h = run.daemon("h", args);
    let dir = run.dir(h);
    let ws = run.ws.display().to_string();
    let root = run.root.display().to_string();
    let sid = "0b5e55ed-0000-4000-8000-00000000qsw1";
    let mut f = std::fs::File::create(&out).unwrap();
    writeln!(f, "{}", json!({"meta": {"root": root, "ws": ws}})).unwrap();
    let mut last_seq = 0u64;
    for line in std::fs::read_to_string(&cases).unwrap().lines() {
        let c: Value = serde_json::from_str(line).unwrap();
        let raw = c["raw"]
            .as_str()
            .unwrap()
            .replace("@CWD@", &ws)
            .replace("@SID@", sid);
        let o = hook_raw(&dir, raw.as_bytes());
        let (lines, _) = la_support::lines(&dir);
        let new: Vec<Value> = lines
            .into_iter()
            .filter(|l| l["seq"].as_u64().unwrap_or(0) > last_seq)
            .collect();
        if let Some(l) = new.last() {
            last_seq = l["seq"].as_u64().unwrap_or(last_seq);
        }
        writeln!(
            f,
            "{}",
            json!({"id": c["id"], "code": o.code, "stdout": o.stdout, "stderr": o.stderr, "act": new, "ms": o.elapsed.as_millis() as u64})
        )
        .unwrap();
    }
    let stderr = run.all_stderr();
    writeln!(f, "{}", json!({"daemon_stderr": stderr})).unwrap();
    run.finish(&[]);
}
