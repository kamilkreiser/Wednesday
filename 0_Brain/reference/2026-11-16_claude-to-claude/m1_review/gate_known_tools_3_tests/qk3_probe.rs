//! QA-KNOWN-TOOLS-3 probe (scratch copy only). Reads rows from QK3_IN, writes one TSV line a row to QK3_OUT.
#![cfg(unix)]
mod bypass_common;
mod common;
mod owner_common;
use bypass_common::*;
use coagent_policy::*;
use common::*;
use owner_common::*;
use serde_json::Value;
use std::io::Write;
use std::path::Path;

fn every_view(a: &Action, f: &OwnerInputFacts, st: &State, s: Surface, bound: &str) -> Vec<(&'static str, Decision)> {
    let b = [bound];
    let own = |t| owner_view(&b, t);
    let both = |v| view(NOW.plus_secs(3600), &b, v);
    vec![
        ("none", decide(a, st, s, NOW)),
        ("own_ask", with_owner_facts(a, f, st, &own(TerminalCommands::StillAsk), s)),
        ("own_all", with_owner_facts(a, f, st, &own(TerminalCommands::Allowed), s)),
        ("both_live", decide_with_mode(a, st, Some(&both(false)), s, NOW)),
        ("both_shell", decide_with_mode(a, st, Some(&both(true)), s, NOW)),
    ]
}

#[test]
fn qk3_rows() {
    let fx = mode_fixture("qk3");
    let ws = fx.ws.to_str().unwrap().to_string();
    let rows = std::fs::read_to_string(std::env::var("QK3_IN").unwrap()).unwrap();
    let mut out = std::io::BufWriter::new(std::fs::File::create(std::env::var("QK3_OUT").unwrap()).unwrap());
    let root = fx.root.to_str().unwrap().to_string();
    let mut n = 0u64;
    let strs = |v: &Value| -> Vec<String> { v.as_array().unwrap().iter().map(|x| x.as_str().unwrap().to_string()).collect() };
    for line in rows.lines() {
        let r: Value = serde_json::from_str(line).unwrap();
        let id = r["id"].as_str().unwrap();
        let tool = r["tool"].as_str().unwrap();
        let raw = r["raw"].as_str().unwrap();
        let sets = r["sets"].as_object().unwrap();
        for c in strs(&r["cwds"]) {
            let cwd = c.replace("<ws>", &ws);
            let hook = format!(
                "{{\"session_id\":{},\"cwd\":{},\"hook_event_name\":\"PreToolUse\",\"tool_name\":{},\"tool_input\":{},\"permission_mode\":\"default\"}}",
                serde_json::to_string(SESSION).unwrap(), serde_json::to_string(&cwd).unwrap(), serde_json::to_string(tool).unwrap(), raw
            );
            let h = HookInput::parse(&hook).unwrap();
            let a = classify(&h, HostOs::Posix, &fx.env(), &PosixNormaliser);
            let f = owner_input_facts(&h);
            let v: Value = serde_json::from_str(raw).unwrap();
            let tg = format!("{:?}", a.targets).replace(&root, "<FX>");
            writeln!(out, "INPUT\t{id}\t{c}\t{cwd}\t{}\t{:?}\t{tg}", coagent_policy::hash::input_hash(tool, &cwd, &v), a.strict).unwrap();
            for (sn, pats) in sets {
                let mut st = fx.state_with(if pats.is_string() { patterns::default_exclusions() } else { strs(pats) });
                for l in strs(&r["links"]) {
                    st.link = if l == "Tainted" { LinkPhase::ClosedTainted } else { LinkPhase::Open };
                    st.stopped = l == "Stopped";
                    st.paused = l == "Paused";
                    for bound in strs(&r["bound"]) {
                        for sf in strs(&r["surf"]) {
                            let s = match sf.as_str() { "Console" => Surface::Console, "Prompt" => Surface::TerminalPrompt, _ => Surface::None };
                            for (vn, d) in every_view(&a, &f, &st, s, &bound) {
                                let d = format!("{d:?}").replace(&root, "<FX>");
                                writeln!(out, "ROW\t{id}\t{c}\t{sn}\t{l}\t{bound}\t{sf}\t{vn}\t{d}").unwrap();
                                n += 1;
                            }
                        }
                    }
                }
            }
        }
    }
    let _ = Path::new("");
    out.flush().unwrap();
    eprintln!("REACH QK3: {n} rows");
}
