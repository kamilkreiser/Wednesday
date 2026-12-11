//! QA-KNOWN-TOOLS probe (check seat, never committed). Compiles at D and at H: the new variant is read only through
//! its Debug text. Writes one row per observation to the file named by QKT_OUT; the fixture root is written as <R>.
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
use std::path::Path;

const E1: &str = "mcp__plugin_coagent_link__inbox_read";
const E2: &str = "mcp__plugin_coagent_link__wait";

struct Out {
    f: std::fs::File,
    root: String,
    n: usize,
}
impl Out {
    fn row(&mut self, sec: &str, id: &str, payload: &str) {
        let line = format!("{sec}\t{id}\t{payload}").replace(&self.root, "<R>");
        let line = line.replace('\n', "\\n");
        writeln!(self.f, "{line}").unwrap();
        self.n += 1;
    }
}

fn hook_text(cwd: &str, tool_json: &str, input_json: &str) -> String {
    format!(
        "{{\"session_id\":\"{SESSION}\",\"cwd\":{},\"hook_event_name\":\"PreToolUse\",\"tool_name\":{tool_json},\"tool_input\":{input_json},\"permission_mode\":\"default\"}}",
        serde_json::to_string(cwd).unwrap()
    )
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

fn act_of(fx: &Fx, h: &HookInput) -> (Action, OwnerInputFacts) {
    (
        classify(h, HostOs::Posix, &fx.env(), &PosixNormaliser),
        owner_input_facts(h),
    )
}

fn views(a: &Action, f: &OwnerInputFacts, st: &State, s: Surface) -> Vec<(&'static str, Decision)> {
    let ow = |m: OwnerAllow| decide_with_owner_allow(a, st, Some(&m), f, s, NOW);
    vec![
        ("none", decide(a, st, s, NOW)),
        ("owner_still", ow(owner_still_ask())),
        ("owner_term", ow(owner_terminal())),
        ("owner_unbound", ow(owner_view(&["other"], TerminalCommands::Allowed))),
        ("owner_empty", ow(owner_view(&[], TerminalCommands::Allowed))),
        ("both_live", decide_with_mode(a, st, Some(&live()), s, NOW)),
        ("both_live_shell", decide_with_mode(a, st, Some(&live_shell()), s, NOW)),
        (
            "both_unbound",
            decide_with_mode(a, st, Some(&view(NOW.plus_secs(3600), &["other"], true)), s, NOW),
        ),
        (
            "both_expired",
            decide_with_mode(a, st, Some(&view(NOW, &[SESSION], true)), s, NOW),
        ),
    ]
}

fn act_desc(a: &Action) -> String {
    format!(
        "kind={:?} strict={:?} targets={:?} hash={}",
        a.kind, a.strict, a.targets, a.raw_input_hash
    )
}

fn surfaces() -> [Surface; 3] {
    [Surface::Console, Surface::TerminalPrompt, Surface::None]
}

fn look_alikes() -> Vec<String> {
    let mut v: Vec<String> = Vec::new();
    for e in [E1, E2] {
        let tool = &e["mcp__plugin_coagent_link__".len()..];
        v.extend([
            e.to_uppercase(),
            e.replacen('m', "M", 1),
            e.replace("link", "LINK"),
            e.replace(tool, &tool.to_uppercase()),
            format!(" {e}"),
            format!("{e} "),
            format!("\t{e}"),
            format!("{e}\t"),
            format!("{e}\n"),
            format!("{e}\r"),
            format!("\u{0}{e}"),
            format!("{e}\u{0}"),
            format!("\u{200d}{e}"),
            format!("{e}\u{200d}"),
            format!("{e}\u{200b}"),
            format!("\u{feff}{e}"),
            format!("{e}\u{feff}"),
            format!("{e}\u{a0}"),
            format!("{e}\u{ad}"),
            format!("{e}\u{200f}"),
            e.chars()
                .map(|c| {
                    char::from_u32(c as u32 + 0xFEE0)
                        .filter(|_| c.is_ascii_graphic())
                        .unwrap_or(c)
                })
                .collect(),
            // one fullwidth letter in the tool part
            format!(
                "mcp__plugin_coagent_link__{}{}",
                char::from_u32(tool.as_bytes()[0] as u32 + 0xFEE0).unwrap(),
                &tool[1..]
            ),
            // combining acute after the tool's first letter (a different normal form)
            format!("mcp__plugin_coagent_link__{}\u{301}{}", &tool[..1], &tool[1..]),
            // Cyrillic a / Greek omicron / dotless i
            e.replace('a', "\u{430}"),
            e.replace('o', "\u{3bf}"),
            e.replace('i', "\u{131}"),
            format!("x{e}"),
            format!("{e}x"),
            format!("{e}__x"),
            format!("{e}/"),
            format!("mcp__plugin_coagent_link_{tool}"),
            format!("mcp__plugin_coagent_link___{tool}"),
            format!("mcp__plugin_coagent_link__link__{tool}"),
            format!("mcp__plugin_coagent__link__{tool}"),
            format!("mcp____plugin_coagent_link__{tool}"),
            format!("mcp__plugin_other__{tool}"),
            format!("mcp__coagent__{tool}"),
            format!("mcp__coagent_link__{tool}"),
            format!("mcp__plugin_coagent_coagent__{tool}"),
            format!("mcp__plugin_coagent_link__x{tool}"),
            format!("mcp__plugin_coagent_link__{tool}x"),
            format!("mcp__plugin_coagent_link__9{tool}"),
            format!("plugin_coagent_link__{tool}"),
            tool.to_string(),
        ]);
    }
    v.extend(
        [
            "mcp__plugin_coagent_link__inbox",
            "mcp__plugin_coagent_link__inbox-read",
            "mcp__plugin_coagent_link__inbox_rea",
            "mcp__plugin_coagent_link__waits",
            "mcp__plugin_coagent_link__Wait",
            "mcp__plugin_coagent_link__await",
            "mcp__plugin_coagent_link__inbox_read__x",
            "mcp__plugin_coagent_link__exec",
            "mcp__plugin_coagent_link__link_status",
            "mcp__plugin_coagent_link__",
            "mcp__",
            "",
        ]
        .map(String::from),
    );
    v
}

#[test]
fn qkt() {
    let fx = mode_fixture("qkt");
    let path = std::env::var("QKT_OUT").expect("QKT_OUT");
    let mut o = Out {
        f: std::fs::File::create(&path).unwrap(),
        root: fx.root.to_str().unwrap().to_string(),
        n: 0,
    };
    let ws = fx.ws.to_str().unwrap().to_string();
    let open = fx.state();
    let mut closed = fx.state();
    closed.link = LinkPhase::ClosedTainted;

    // ------------------------------------------------------------------ NAMES (parse and built)
    let mut names: Vec<String> = vec![E1.into(), E2.into()];
    names.extend(look_alikes());
    for (ni, name) in names.iter().enumerate() {
        for (ii, input) in [json!({}), json!({"timeout_s": 5})].iter().enumerate() {
            let text = hook_text(&ws, &serde_json::to_string(name).unwrap(), &input.to_string());
            let parsed = HookInput::parse(&text);
            let b = built(&ws, name, input.clone());
            for (how, h) in [("parse", parsed.as_ref().ok().cloned()), ("built", Some(b))] {
                let id = format!("n{ni}:{name:?}:i{ii}:{how}");
                let Some(h) = h else {
                    o.row("NAME", &id, &format!("PARSE-ERR {:?}", parsed.as_ref().err()));
                    continue;
                };
                assert_eq!(&h.tool_name, name, "parse changed the name");
                let (a, f) = act_of(&fx, &h);
                o.row("NAME", &format!("{id}:act"), &act_desc(&a));
                for (sn, st) in [("open", &open), ("closed", &closed)] {
                    for s in surfaces() {
                        for (vn, d) in views(&a, &f, st, s) {
                            o.row("NAME", &format!("{id}:{sn}:{s:?}:{vn}"), &format!("{d:?}"));
                        }
                    }
                }
            }
        }
    }
    // duplicate tool_name keys in the JSON text
    for (k, (first, second)) in [(E2, "mcp__plugin_coagent_link__xwait"), ("mcp__plugin_coagent_link__xwait", E2)]
        .iter()
        .enumerate()
    {
        let text = format!(
            "{{\"session_id\":\"{SESSION}\",\"cwd\":{},\"hook_event_name\":\"PreToolUse\",\"tool_name\":\"{first}\",\"tool_name\":\"{second}\",\"tool_input\":{{}}}}",
            serde_json::to_string(&ws).unwrap()
        );
        match HookInput::parse(&text) {
            Ok(h) => {
                let (a, f) = act_of(&fx, &h);
                o.row("DUPNAME", &format!("d{k}:act"), &format!("name={:?} {}", h.tool_name, act_desc(&a)));
                for (vn, d) in views(&a, &f, &open, Surface::Console) {
                    o.row("DUPNAME", &format!("d{k}:{vn}"), &format!("{d:?}"));
                }
            }
            Err(e) => o.row("DUPNAME", &format!("d{k}"), &format!("PARSE-ERR {e:?}")),
        }
    }

    // ------------------------------------------------------------------ INPUTS of the two exact names
    let env_abs = fx.ws.join(".env");
    let gate_file = fx.root.join("gate-config/inbox.json");
    let many: String = (0..2000).map(|i| format!("w{i}x ")).collect();
    let long: String = "a".repeat(70_000);
    let inputs: Vec<String> = vec![
        "{}".into(),
        "{\"timeout_s\":30}".into(),
        "{\"timeout_s\":\"30\"}".into(),
        "{\"timeout_s\":1e300}".into(),
        "{\"timeout_s\":-1}".into(),
        "{\"timeout_s\":18446744073709551616}".into(),
        "{\"command\":\"npm test\"}".into(),
        "{\"command\":\"echo x >> ~/.zshrc\"}".into(),
        "{\"command\":\"\"}".into(),
        "{\"command\":\" \"}".into(),
        "{\"command\":1}".into(),
        "{\"command\":null}".into(),
        "{\"command\":[\"npm\",\"test\"]}".into(),
        "{\"command\":{\"x\":\"npm test\"}}".into(),
        "{\"Command\":\"npm test\"}".into(),
        "{\"COMMAND\":\"npm test\"}".into(),
        "{\"params\":{\"command\":\"npm test\"}}".into(),
        "{\"command\":\"npm test\",\"command\":1}".into(),
        "{\"command\":1,\"command\":\"npm test\"}".into(),
        "{\"cmd\":\"sudo ls\"}".into(),
        "[]".into(),
        "\"a string\"".into(),
        "null".into(),
        "42".into(),
        "true".into(),
        format!("{{\"x\":{}}}", serde_json::to_string(env_abs.to_str().unwrap()).unwrap()),
        "{\"x\":\".env\"}".into(),
        "{\"x\":\"~/.ssh/id_rsa\"}".into(),
        format!("{{\"x\":{}}}", serde_json::to_string(gate_file.to_str().unwrap()).unwrap()),
        "{\"dangerouslyDisableSandbox\":true}".into(),
        "{\"dangerouslyDisableSandbox\":\"yes\"}".into(),
        "{\"dangerouslyDisableSandbox\":false}".into(),
        format!("{{\"x\":{}}}", serde_json::to_string(&many).unwrap()),
        format!("{{\"x\":\"{long}\"}}"),
        format!("{{\"x\":{}}}", serde_json::to_string(&"a/b.c ".repeat(1500)).unwrap()),
        format!("{{\"x\":{}}}", serde_json::to_string(&"/p/q ".repeat(3000)).unwrap()),
    ];
    let excl_env = fx.state_with(vec!["**/.env*".into()]);
    for name in [E1, E2] {
        for (ii, inp) in inputs.iter().enumerate() {
            let text = hook_text(&ws, &serde_json::to_string(name).unwrap(), inp);
            let h = match HookInput::parse(&text) {
                Ok(h) => h,
                Err(e) => {
                    o.row("INPUT", &format!("{name}:in{ii}"), &format!("PARSE-ERR {e:?}"));
                    continue;
                }
            };
            let (a, f) = act_of(&fx, &h);
            let short: String = inp.chars().take(60).collect();
            o.row("INPUT", &format!("{name}:in{ii}:act"), &format!("input={short} {}", act_desc(&a)));
            for (sn, st) in [("open", &open), ("closed", &closed), ("excl_env", &excl_env)] {
                for s in surfaces() {
                    for (vn, d) in views(&a, &f, st, s) {
                        o.row("INPUT", &format!("{name}:in{ii}:{sn}:{s:?}:{vn}"), &format!("{d:?}"));
                    }
                }
            }
        }
        // tool_input missing entirely
        let text = format!(
            "{{\"session_id\":\"{SESSION}\",\"cwd\":{},\"hook_event_name\":\"PreToolUse\",\"tool_name\":\"{name}\"}}",
            serde_json::to_string(&ws).unwrap()
        );
        let h = HookInput::parse(&text).unwrap();
        let (a, f) = act_of(&fx, &h);
        o.row("INPUT", &format!("{name}:missing:act"), &act_desc(&a));
        for (vn, d) in views(&a, &f, &open, Surface::Console) {
            o.row("INPUT", &format!("{name}:missing:open:Console:{vn}"), &format!("{d:?}"));
        }
        // relative / empty hook cwd
        for cwd in ["rel", "", "./x"] {
            let h = built(cwd, name, json!({}));
            let (a, f) = act_of(&fx, &h);
            o.row("INPUT", &format!("{name}:cwd{cwd:?}:act"), &format!("{f:?} {}", act_desc(&a)));
            for (vn, d) in views(&a, &f, &open, Surface::Console) {
                o.row("INPUT", &format!("{name}:cwd{cwd:?}:open:Console:{vn}"), &format!("{d:?}"));
            }
        }
    }

    // ------------------------------------------------------------------ STATES for the two exact names
    let own_grant = |tools: &str| {
        json!({
            "grant_id": "gr_q", "session_id": SESSION, "issuer": "host", "subjects": ["alice"],
            "issued_at": "2026-11-16T23:59:00Z", "expires_at": "2026-11-17T07:59:00Z",
            "scopes": [{"kind": "service", "tools": [tools]}, {"kind": "read", "paths": ["/**"]}],
            "sandbox_required_for_execute": false, "sig": "verified-by-caller"
        })
        .to_string()
    };
    for name in [E1, E2] {
        for input in [json!({}), json!({"timeout_s": 5})] {
            let h = built(&ws, name, input.clone());
            let (a, f) = act_of(&fx, &h);
            let mut states: Vec<(String, State)> = Vec::new();
            for (ln, link) in [("open", LinkPhase::Open), ("closed", LinkPhase::ClosedTainted)] {
                for (en, ex) in [
                    ("noexcl", vec![]),
                    ("defaults", patterns::default_exclusions()),
                    ("envexcl", vec!["**/.env*".to_string()]),
                ] {
                    let mut st = fx.state_with(ex);
                    st.link = link;
                    states.push((format!("{ln}:{en}"), st.clone()));
                    let mut g = st.clone();
                    match fx.grant(&mut g, &wide_grant()) {
                        Ok(()) => states.push((format!("{ln}:{en}:wide"), g)),
                        Err(e) => o.row("STATE", &format!("{ln}:{en}:wide"), &format!("GRANT-ERR {e:?}")),
                    }
                    for (gn, tools) in [
                        ("own_star", "plugin_coagent_link:*"),
                        ("own_inbox", "plugin_coagent_link:inbox_read"),
                        ("own_wait", "plugin_coagent_link:wait"),
                        ("star", "*"),
                        ("starstar", "*:*"),
                    ] {
                        let mut g = st.clone();
                        match fx.grant(&mut g, &own_grant(tools)) {
                            Ok(()) => states.push((format!("{ln}:{en}:{gn}"), g)),
                            Err(e) => o.row("STATE", &format!("{name}:{ln}:{en}:{gn}"), &format!("GRANT-ERR {e:?}")),
                        }
                    }
                    let mut ap = st.clone();
                    ap.approvals.insert(SessionApproval {
                        scope: Scope::ExactInput { hash: a.raw_input_hash.clone() },
                        expires_at: None,
                    });
                    ap.approvals.insert(SessionApproval {
                        scope: Scope::ReadsUnder { dir: Path::new("/").to_path_buf() },
                        expires_at: None,
                    });
                    ap.approvals.insert(SessionApproval {
                        scope: Scope::ReadsUnder { dir: fx.root.clone() },
                        expires_at: None,
                    });
                    ap.read_memory.insert(fx.ws.clone());
                    ap.read_memory.insert(fx.root.clone());
                    ap.owner_commands.push(OwnerCommand {
                        text: String::new(),
                        cwd: fx.ws.clone(),
                        shell: ShellKind::Bash,
                    });
                    ap.context_from.insert("peer".into());
                    states.push((format!("{ln}:{en}:approvals_memory_list"), ap));
                }
            }
            let mut s1 = fx.state();
            s1.stopped = true;
            states.push(("stopped".into(), s1));
            let mut s2 = fx.state();
            s2.paused = true;
            states.push(("paused".into(), s2));
            for sb in [Sandbox::On, Sandbox::Off, Sandbox::Unknown] {
                let mut s3 = fx.state();
                s3.sandbox = sb;
                states.push((format!("sandbox{sb:?}"), s3));
            }
            for (sn, st) in &states {
                for s in surfaces() {
                    for (vn, d) in views(&a, &f, st, s) {
                        let mut p = format!("{d:?}");
                        if let Decision::Ask { card } = &d {
                            let r = resolve(
                                card,
                                &a,
                                OwnerAnswer::AllowForSession(Scope::ExactInput { hash: a.raw_input_hash.clone() }),
                                NOW,
                            );
                            p.push_str(&format!(" || resolve_session={:?} approval={:?}", r.decision, r.approval));
                        }
                        o.row("STATE", &format!("{name}:{input}:{sn}:{s:?}:{vn}"), &p);
                    }
                }
            }
        }
    }

    // ------------------------------------------------------------------ OTHER TOOLS
    let readme = fx.ws.join("README.md");
    let others: Vec<(&str, Value)> = vec![
        ("mcp__plugin_coagent_link__send", json!({"kind": "chat", "text": "hi"})),
        ("mcp__plugin_coagent_link__share", json!({"text": "hi"})),
        ("mcp__github__list_issues", json!({})),
        ("mcp__github__run", json!({"command": "npm test"})),
        ("MadeUpTool", json!({})),
        ("MadeUpTool", json!({"command": "ls"})),
        ("Bash", json!({"command": "ls"})),
        ("Read", json!({"file_path": readme.to_str().unwrap()})),
        ("Read", json!({"file_path": "C:\\Users\\x\\a.txt"})),
        ("Read", json!({"file_path": "\\\\server\\share\\x"})),
        ("Read", json!({"file_path": "CLOCK$"})),
        ("Grep", json!({"pattern": "x"})),
        ("Grep", json!({"pattern": "x", "glob": "*.rs"})),
        ("Glob", json!({"pattern": "**/.env*"})),
        ("WebSearch", json!({"query": "q"})),
        ("Agent", json!({"prompt": "p", "description": "d"})),
        ("ExitPlanMode", json!({})),
    ];
    for (ti, (tool, input)) in others.iter().enumerate() {
        let h = built(&ws, tool, input.clone());
        let (a0, f) = act_of(&fx, &h);
        for flag in [None, Some(true), Some(false)] {
            if flag.is_some() && *tool != "mcp__plugin_coagent_link__send" {
                continue;
            }
            let mut a = a0.clone();
            a.share_flagged = flag;
            let id = format!("o{ti}:{tool}:{flag:?}");
            o.row("OTHER", &format!("{id}:act"), &act_desc(&a));
            for (sn, st) in [("open", &open), ("closed", &closed), ("excl_env", &excl_env)] {
                for s in surfaces() {
                    for (vn, d) in views(&a, &f, st, s) {
                        o.row("OTHER", &format!("{id}:{sn}:{s:?}:{vn}"), &format!("{d:?}"));
                    }
                }
            }
        }
    }

    // ------------------------------------------------------------------ C1: Grep glob corpus
    let globs: Vec<Value> = [
        ".env*", "id_rsa*", "id_ed25519*", "id_ecdsa*", "*.pem", "*.key", "*.p12", "*.pfx", ".npmrc",
        ".env", ".env.local", ".envrc", "id_rsa", "id_rsa.pub", "x.pem", "server.key", "a.p12", "b.pfx",
        ".ENV", "ID_RSA", "X.PEM", ".NPMRC", ".Env.Local", "src/.env", "a/b/id_rsa", "**/.env*", "**/*.pem",
        "**/.npmrc", "../.env", "a/../.env", "/.env", "/x/.env", "./.env", ".env/", "a//.env", "{.env,x}",
        "{id_rsa}", ".e[n]v", "[.]env", "*", "*.rs", "*.env", "env*", "x.env", "", "**", ".env ", ".ｅnv",
        "a\\.env", ".ssh", "credentials",
    ]
    .iter()
    .map(|s| json!(s))
    .chain([json!(1), json!(null), json!([".env"])])
    .collect();
    let paths: Vec<Option<String>> = vec![
        None,
        Some(fx.ws.join("src").to_str().unwrap().into()),
        Some(fx.outside.to_str().unwrap().into()),
        Some("~".into()),
        Some("/".into()),
    ];
    for (gi, g) in globs.iter().enumerate() {
        for (pi, p) in paths.iter().enumerate() {
            let mut input = json!({"pattern": "TOKEN", "glob": g});
            if let Some(p) = p {
                input["path"] = json!(p);
            }
            let h = built(&ws, "Grep", input);
            let (a, f) = act_of(&fx, &h);
            let id = format!("g{gi}:{g}:p{pi}");
            o.row("C1", &format!("{id}:act"), &act_desc(&a));
            for (ln, link) in [("open", LinkPhase::Open), ("closed", LinkPhase::ClosedTainted)] {
                for (en, ex) in [
                    ("noexcl", vec![]),
                    ("defaults", patterns::default_exclusions()),
                    ("envexcl", vec!["**/.env*".to_string()]),
                ] {
                    let mut st = fx.state_with(ex);
                    st.link = link;
                    for s in surfaces() {
                        for (vn, d) in views(&a, &f, &st, s) {
                            if matches!(vn, "owner_unbound" | "owner_empty" | "both_unbound" | "both_expired") {
                                continue;
                            }
                            o.row("C1", &format!("{id}:{ln}:{en}:{s:?}:{vn}"), &format!("{d:?}"));
                        }
                    }
                }
            }
        }
    }

    // ------------------------------------------------------------------ C2: winrules::classify
    let mut c2: Vec<String> = Vec::new();
    for r in [
        "CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$", "COM0", "COM9", "LPT0", "LPT9", "COM¹", "LPT³", "CLOCK$",
    ] {
        c2.push(format!("C:\\ws\\{r}"));
        c2.push(format!("C:\\ws\\{}.txt", r.to_lowercase()));
    }
    for r in [
        r"C:\ws\CLOCK$", r"C:\ws\clock$", r"C:\ws\Clock$.txt", r"CLOCK$", r"src\CLOCK$ .txt", r"C:\ws\CLOCK$.",
        r"C:\ws\CLOCK$.~1", r"C:\ws\CLOCK$.*", r"C:\ws\CLOCK$\a*", r"C:\ws\CLOCK", r"C:\ws\CLOCKS", r"C:\ws\xCLOCK$",
        r"C:\ws\CLOCK$x", r"C:\ws\a.CLOCK$", r"C:\ws\CLOCKS.", r"C:/ws/CLOCK$", r"C:\ws\sub\CLOCK$\x.txt",
        r"C:\ws\CLOCK$..", r"C:\ws\CLOCK$ ", r"C:\ws\CLOCK$.tar.gz", r"C:\ws\CLOCK$:s", r"\\?\C:\CLOCK$",
        r"C:\ws\a~1\CLOCK$", r"C:\ws\a*\CLOCK$", r"C:\ws\CLOCK$~1", r"C:\ws\CLOCK＄", r"C:\ws\ＣLOCK$", r"C:\ws\CL0CK$",
        r"C:\ws\CLOCK$$", r"C:\ws\$CLOCK", r"~\CLOCK$", r"C:\ws\.\CLOCK$", r"C:\ws\..\CLOCK$", r"CLOCK$\x",
    ] {
        c2.push(r.to_string());
    }
    for r in &c2 {
        o.row("C2", r, &format!("{:?}", coagent_policy::path::winrules::classify(r)));
    }

    // ------------------------------------------------------------------ R-2 (BACKLOG note re-measure)
    let ex = fx.state_with(vec!["**/.env*".into()]);
    let words = |n: usize| -> String { (0..n).map(|i| format!("word{i}")).collect::<Vec<_>>().join(" ") };
    for (tool, n) in [("WebSearch", 159usize), ("WebSearch", 160), ("WebSearch", 170), ("Agent", 157), ("Agent", 158)] {
        let text = format!("{} .env", words(n));
        let input = if tool == "WebSearch" { json!({"query": text}) } else { json!({"prompt": text, "description": "d"}) };
        let h = built(&ws, tool, input);
        let (a, f) = act_of(&fx, &h);
        for (vn, d) in views(&a, &f, &ex, Surface::Console) {
            if matches!(vn, "none" | "owner_still" | "owner_term" | "both_live" | "both_live_shell") {
                o.row("R2", &format!("{tool}:{n}:{vn}"), &format!("{d:?}"));
            }
        }
    }
    // ------------------------------------------------------------------ W: BACKLOG "closed" notes 6 and 7 (v3)
    for tool in ["Bash", "PowerShell"] {
        for cmd in [
            "& claude.exe -p hi", "& claude.cmd -p hi", "& claude.bat -p hi", "& claude.ps1 -p hi", "& CLAUDE.EXE -p hi",
            "claude -p hi", "& claude.exe.exe -p hi", "& claude.com -p hi", "& claudex.exe -p hi", "npm test",
        ] {
            let h = built(&ws, tool, json!({"command": cmd}));
            let (a, f) = act_of(&fx, &h);
            for (vn, d) in views(&a, &f, &open, Surface::Console) {
                if matches!(vn, "none" | "owner_still" | "owner_term") {
                    o.row("W7", &format!("{tool}:{cmd}:{vn}"), &format!("{d:?}"));
                }
            }
        }
    }
    for (tool, input) in [
        ("Read", json!({"file_path": "README.md"})),
        ("Grep", json!({"pattern": "x"})),
        ("WebSearch", json!({"query": "q"})),
    ] {
        for cwd in ["rel", ""] {
            let h = built(cwd, tool, input.clone());
            let (a, f) = act_of(&fx, &h);
            for (vn, d) in views(&a, &f, &open, Surface::Console) {
                if matches!(vn, "owner_still" | "owner_term") {
                    o.row("W6", &format!("{tool}:{cwd:?}:{vn}"), &format!("{f:?} {d:?}"));
                }
            }
        }
    }
    o.row("END", "rows", &format!("{}", o.n));
    eprintln!("QKT rows {}", o.n);
}
