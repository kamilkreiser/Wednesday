//! QA-KNOWN-TOOLS-2 own probe (check seat, never committed; lives only under /private/tmp/qkt2-88fd7ba).
//! Compiles at X and at H (no type the round added is named). One row per observation, tab separated, to the
//! file named by QKT2_OUT; the fixture root is written as <R>. Sections: ACT (classify of each glob), C1 (every
//! glob x link x exclusions x surface x view), PEER (the two exact names, bound session, refusal inputs).
#![cfg(unix)]
mod bypass_common;
mod common;
mod owner_common;
use bypass_common::*;
use coagent_policy::*;
use common::*;
use owner_common::*;
use serde_json::{json, Value};
use std::io::Write;

const E1: &str = "mcp__plugin_coagent_link__inbox_read";
const E2: &str = "mcp__plugin_coagent_link__wait";

struct Out {
    f: std::fs::File,
    root: String,
    n: usize,
}
impl Out {
    fn row(&mut self, cols: &[&str], payload: &str) {
        let line = format!("{}\t{payload}", cols.join("\t")).replace(&self.root, "<R>");
        let line = line.replace('\n', "\\n").replace('\r', "\\r");
        writeln!(self.f, "{line}").unwrap();
        self.n += 1;
    }
}

fn built(cwd: &str, tool: &str, input: Value) -> HookInput {
    HookInput {
        session_id: SESSION.into(),
        cwd: cwd.into(),
        hook_event_name: "PreToolUse".into(),
        tool_name: tool.into(),
        tool_input: input,
        agent_id: None,
        permission_mode: Some("default".into()),
    }
}

/// "Every view" as the lane brief defines it (`<lb>:61`): no view; owner StillAsk; owner Allowed; both-agree
/// live() and live_shell(); facts from owner_input_facts of the very hook.
fn views(a: &Action, f: &OwnerInputFacts, st: &State, s: Surface) -> Vec<(&'static str, Decision)> {
    vec![
        ("no_view", decide(a, st, s, NOW)),
        ("owner_still", with_owner_facts(a, f, st, &owner_still_ask(), s)),
        ("owner_allowed", with_owner_facts(a, f, st, &owner_terminal(), s)),
        ("both_live", decide_with_mode(a, st, Some(&live()), s, NOW)),
        ("both_live_shell", decide_with_mode(a, st, Some(&live_shell()), s, NOW)),
    ]
}

fn surfaces() -> [Surface; 3] {
    [Surface::Console, Surface::TerminalPrompt, Surface::None]
}

#[test]
fn qkt2() {
    let fx = mode_fixture("qkt2");
    let path = std::env::var("QKT2_OUT").expect("QKT2_OUT");
    let mut o = Out {
        f: std::fs::File::create(&path).unwrap(),
        root: fx.root.to_str().unwrap().to_string(),
        n: 0,
    };
    let ws = fx.ws.to_str().unwrap().to_string();

    // ------------------------------------------------------------------ C1 globs
    let many_parts = |n: usize| -> String { (0..n).map(|i| format!("d{i}")).collect::<Vec<_>>().join("/") };
    let mut globs: Vec<Value> = [
        // F-1's seven
        "/.env", "./.env", "a/../.env", "a//.env", ".env/", "/x/.env", "../.env",
        // <a2> covered additions, still-open list, controls
        "{src,lib}/.env", "x\\y/.env", "{.env,x}", "[.]env", ".e[n]v", "a\\.env", ".env{,.local}",
        ".env*", "src/.env", "*.pem", "*.rs", "*", "/src/main.rs",
        // <a2> hand walk
        ".env/..", ".env/.", "*/.env/", "x**/.env", "/.ENV", "//", "/", ".", "..", "a/..", "", "./x", "**/.env",
        "/.env\u{0}x", "a\n/.env", "a/x**.pem",
        // plain baselines (each a last part as a plain glob)
        ".env", ".ENV", ".env.local", ".Env.Local", ".envrc", "id_rsa", "id_ed25519", "id_ecdsa", "x.pem", "X.PEM",
        "server.key", "a.p12", "b.pfx", ".npmrc", "README.md", "x", "x**.pem",
        // mine: each refusal of split_pattern, and each step of the fallback (one it must read, one it must not)
        ".env**", "x**/id_rsa", "/id_rsa", "/server.key", "./.npmrc", "a//id_ed25519", "/x.pem", "/X.PEM",
        "/.env.local", "/.envrc", "/.Env.Local", "[x]/.env", "a]/.env", "a}/.env", "a\\b/.env", "/.env\\",
        "/{x}", "/.env//", "/./.", "/../..", "/README.md", "/x.rs", "/.env/x", "/id_rsa/..", "/.e[n]v", "/{.env}",
        "/.env{,.local}", "/.ｅnv", ".ｅnv", "/.env ", "**/.env*", "/**/.env", "src/**/.env/", "/.git/config",
    ]
    .iter()
    .map(|s| json!(s))
    .collect();
    // more than 32 parts (refused) and exactly 32 (splits)
    globs.push(json!(format!("{}/.env", many_parts(32))));
    globs.push(json!(format!("{}/.env", many_parts(31))));
    globs.push(json!(format!("{}/README.md", many_parts(40))));
    // non-string glob values; the absent glob is the separate key below
    globs.extend([json!(1), json!(null), json!([".env"]), json!(true), json!({"g": ".env"})]);

    let mut cases: Vec<(String, Value)> = globs
        .iter()
        .map(|g| (g.to_string(), json!({"pattern": "TOKEN", "glob": g})))
        .collect();
    cases.push(("ABSENT".into(), json!({"pattern": "TOKEN"})));

    let excls: Vec<(&str, Vec<String>)> = vec![
        ("noexcl", vec![]),
        ("defaults", patterns::default_exclusions()),
        ("envexcl", vec!["**/.env*".to_string()]),
    ];
    for (key, input) in &cases {
        let h = built(&ws, "Grep", input.clone());
        let a = classify(&h, HostOs::Posix, &fx.env(), &PosixNormaliser);
        let f = owner_input_facts(&h);
        o.row(
            &["ACT", key],
            &format!("kind={:?} strict={:?} targets={:?} hash={}", a.kind, a.strict, a.targets, a.raw_input_hash),
        );
        for (ln, link) in [("Open", LinkPhase::Open), ("ClosedTainted", LinkPhase::ClosedTainted)] {
            for (en, ex) in &excls {
                let mut st = fx.state_with(ex.clone());
                st.link = link;
                for s in surfaces() {
                    for (vn, d) in views(&a, &f, &st, s) {
                        o.row(&["C1", key, ln, en, &format!("{s:?}"), vn], &format!("{d:?}"));
                    }
                }
            }
        }
    }

    // ------------------------------------------------------------------ PEER: the two exact names, bound session
    // The refusal list the round adds to the allow sentences: a sandbox flag, a relative working directory, an
    // excluded name; plus stop and pause.
    let env_abs = fx.ws.join(".env");
    let peer_inputs: Vec<(&str, Value)> = vec![
        ("plain", json!({})),
        ("timeout", json!({"timeout_s": 5})),
        ("sb_true", json!({"dangerouslyDisableSandbox": true})),
        ("sb_yes", json!({"dangerouslyDisableSandbox": "yes"})),
        ("sb_one", json!({"dangerouslyDisableSandbox": 1})),
        ("sb_null", json!({"dangerouslyDisableSandbox": null})),
        ("sb_strfalse", json!({"dangerouslyDisableSandbox": "false"})),
        ("sb_false", json!({"dangerouslyDisableSandbox": false})),
        ("x_env_abs", json!({"x": env_abs.to_str().unwrap()})),
        ("x_env_rel", json!({"x": ".env"})),
        ("x_id_rsa", json!({"x": "~/.ssh/id_rsa"})),
    ];
    let cwds: Vec<(&str, String)> =
        vec![("ws", ws.clone()), ("rel", "rel".into()), ("empty", String::new()), ("dotx", "./x".into())];
    for name in [E1, E2] {
        for (iname, input) in &peer_inputs {
            for (cn, cwd) in &cwds {
                let h = built(cwd, name, input.clone());
                let a = classify(&h, HostOs::Posix, &fx.env(), &PosixNormaliser);
                let f = owner_input_facts(&h);
                o.row(
                    &["PACT", name, iname, cn],
                    &format!("{f:?} kind={:?} strict={:?} targets={:?}", a.kind, a.strict, a.targets),
                );
                let mut states: Vec<(String, State)> = Vec::new();
                for (ln, link) in [("Open", LinkPhase::Open), ("ClosedTainted", LinkPhase::ClosedTainted)] {
                    for (en, ex) in &excls {
                        let mut st = fx.state_with(ex.clone());
                        st.link = link;
                        states.push((format!("{ln}:{en}"), st));
                    }
                }
                let mut s1 = fx.state();
                s1.stopped = true;
                states.push(("Open:stopped".into(), s1));
                let mut s2 = fx.state();
                s2.paused = true;
                states.push(("Open:paused".into(), s2));
                for (sn, st) in &states {
                    for (vn, d) in views(&a, &f, st, Surface::Console) {
                        o.row(&["PEER", name, iname, cn, sn, "Console", vn], &format!("{d:?}"));
                    }
                }
            }
        }
    }
    o.row(&["END", "rows"], &format!("{}", o.n));
    eprintln!("QKT2 rows {}", o.n);
}
