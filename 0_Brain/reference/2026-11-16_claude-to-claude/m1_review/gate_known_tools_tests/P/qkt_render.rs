//! QA-KNOWN-TOOLS render probe (check seat, never committed): the daemon's one-line prompt text for the no-view card
//! of each exact own peer-read name and of one look-alike. Starts no program. Fixture root printed as <R>.
use coagent_daemon::gate::render_card;
use coagent_policy::*;
use serde_json::json;

#[test]
fn qkt_render() {
    let root = std::path::PathBuf::from(std::env::var("COAGENT_TEST_TMP").expect("COAGENT_TEST_TMP"))
        .join(format!("qkt-render-{}", std::process::id()));
    let ws = root.join("ws");
    let home = root.join("home");
    std::fs::create_dir_all(&ws).unwrap();
    std::fs::create_dir_all(&home).unwrap();
    let ws = std::fs::canonicalize(&ws).unwrap();
    let home = std::fs::canonicalize(&home).unwrap();
    let rs = ws.parent().unwrap().to_str().unwrap().to_string();
    let st = State::new(
        StateConfig {
            session_id: "sess-1".into(),
            host: HostOs::Posix,
            env: Env { home: home.clone() },
            workspace_roots: vec![ws.clone()],
            exclusions: vec![],
            extra_gate_dirs: vec![],
            approval_timeout_secs: 300,
        },
        &PosixNormaliser,
    )
    .unwrap();
    for name in [
        "mcp__plugin_coagent_link__inbox_read",
        "mcp__plugin_coagent_link__wait",
        "mcp__plugin_coagent_link__xwait",
    ] {
        for input in [json!({}), json!({"timeout_s": 5})] {
            let text = json!({"session_id": "sess-1", "cwd": ws.to_str().unwrap(), "hook_event_name": "PreToolUse",
                "tool_name": name, "tool_input": input, "permission_mode": "default"})
            .to_string();
            let h = HookInput::parse(&text).unwrap();
            let a = classify(&h, HostOs::Posix, &Env { home: home.clone() }, &PosixNormaliser);
            for s in [Surface::Console, Surface::TerminalPrompt] {
                match decide(&a, &st, s, Timestamp(1_794_873_600)) {
                    Decision::Ask { card } => {
                        println!("QKT-RENDER\t{name}\t{input}\t{s:?}\t{}", render_card(&card).replace(&rs, "<R>"))
                    }
                    other => println!("QKT-RENDER\t{name}\t{input}\t{s:?}\tNOT-ASK {other:?}"),
                }
            }
        }
    }
}
