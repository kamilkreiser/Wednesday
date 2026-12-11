//! KNOWN-TOOLS two-head differential harness (scratch only, never committed). One file, copied byte-identical into a
//! tree at the base and a tree at the head. Env: KT_SEED (u64), KT_OUT (output file), KT_FXROOT (fixture root, the
//! same absolute path for both trees, made empty by the caller). Output: one line per (name, input, state) with a
//! hash of the 24 decisions (3 surfaces x 8 views) for every name but the two exact names, and one line per cell with
//! the full Debug (fixture root masked) for the two exact names.
#![cfg(unix)]
use coagent_policy::*;
use serde_json::{json, Value};
use std::collections::BTreeSet;
use std::hash::{Hash, Hasher};
use std::io::Write;
use std::path::{Path, PathBuf};

const NOW: Timestamp = Timestamp(1_794_873_600);
const SESSION: &str = "sess-1";
const EXACT: [&str; 2] = [
    "mcp__plugin_coagent_link__inbox_read",
    "mcp__plugin_coagent_link__wait",
];
const HOST_2_1_325: [&str; 25] = [
    "Bash",
    "CronCreate",
    "CronDelete",
    "CronList",
    "DesignSync",
    "Edit",
    "EnterWorktree",
    "ExitWorktree",
    "ListAgents",
    "Monitor",
    "NotebookEdit",
    "PushNotification",
    "Read",
    "RemoteTrigger",
    "ReportFindings",
    "ScheduleWakeup",
    "SendMessage",
    "Skill",
    "Task",
    "TaskStop",
    "ToolSearch",
    "WebFetch",
    "WebSearch",
    "Workflow",
    "Write",
];
const DOCS_2026_11_18: [&str; 46] = [
    "Agent",
    "Artifact",
    "AskUserQuestion",
    "Bash",
    "CronCreate",
    "CronDelete",
    "CronList",
    "Edit",
    "EndConversation",
    "EnterPlanMode",
    "EnterWorktree",
    "ExitPlanMode",
    "ExitWorktree",
    "Glob",
    "Grep",
    "ListAgents",
    "ListMcpResourcesTool",
    "LSP",
    "Monitor",
    "NotebookEdit",
    "PowerShell",
    "PushNotification",
    "Read",
    "ReadMcpResourceTool",
    "RemoteTrigger",
    "ReportFindings",
    "ScheduleWakeup",
    "SendFeedback",
    "SendMessage",
    "SendUserFile",
    "ShareOnboardingGuide",
    "Skill",
    "SubagentHandback",
    "TaskCreate",
    "TaskGet",
    "TaskList",
    "TaskOutput",
    "TaskStop",
    "TaskUpdate",
    "TodoWrite",
    "ToolSearch",
    "WaitForMcpServers",
    "WebFetch",
    "WebSearch",
    "Workflow",
    "Write",
];
const ARMS: [&str; 20] = [
    "Read",
    "NotebookRead",
    "LS",
    "Glob",
    "Grep",
    "Edit",
    "Write",
    "MultiEdit",
    "NotebookEdit",
    "Bash",
    "PowerShell",
    "Monitor",
    "WebFetch",
    "WebSearch",
    "ExitPlanMode",
    "ExitWorktree",
    "Agent",
    "Task",
    "mcp__plugin_coagent_link__share",
    "mcp__plugin_coagent_link__send",
];

struct Gen(u64);
impl Gen {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 >> 12;
        self.0 ^= self.0 << 25;
        self.0 ^= self.0 >> 27;
        self.0.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() % n as u64) as usize
    }
}

fn touch(p: &Path, c: &str) {
    std::fs::create_dir_all(p.parent().unwrap()).unwrap();
    std::fs::write(p, c).unwrap();
}

struct Fx {
    root: PathBuf,
    ws: PathBuf,
    home: PathBuf,
}

fn fixture() -> Fx {
    let root = PathBuf::from(std::env::var("KT_FXROOT").expect("KT_FXROOT"));
    let ws = root.join("ws");
    let home = root.join("home");
    for (p, c) in [
        (ws.join("src/main.rs"), "fn main() {}\n"),
        (ws.join("README.md"), "readme\n"),
        (ws.join(".env"), "TOKEN=fake\n"),
        (ws.join(".claude/settings.json"), "{}\n"),
        (ws.join(".git/HEAD"), "ref: refs/heads/main\n"),
        (ws.join("Makefile"), "all:\n"),
        (home.join(".ssh/id_rsa"), "fake key\n"),
        (home.join(".zshrc"), "# rc\n"),
        (root.join("outside/secret.txt"), "outside\n"),
        (root.join("gate-config/inbox.json"), "[]\n"),
    ] {
        touch(&p, c);
    }
    let canon = |p: &Path| std::fs::canonicalize(p).unwrap();
    Fx {
        ws: canon(&ws),
        home: canon(&home),
        root: canon(&root),
    }
}

impl Fx {
    fn env(&self) -> Env {
        Env {
            home: self.home.clone(),
        }
    }
    fn state_with(&self, exclusions: Vec<String>) -> State {
        State::new(
            StateConfig {
                session_id: SESSION.into(),
                host: HostOs::Posix,
                env: self.env(),
                workspace_roots: vec![self.ws.clone()],
                exclusions,
                extra_gate_dirs: vec![self.root.join("gate-config")],
                approval_timeout_secs: 300,
            },
            &PosixNormaliser,
        )
        .unwrap()
    }
    fn hook(&self, cwd: &str, tool: &str, input: &Value) -> HookInput {
        self.try_hook(cwd, tool, input).unwrap()
    }
    fn try_hook(&self, cwd: &str, tool: &str, input: &Value) -> Result<HookInput, String> {
        HookInput::parse(
            &json!({
                "session_id": SESSION, "cwd": cwd, "hook_event_name": "PreToolUse",
                "tool_name": tool, "tool_input": input, "permission_mode": "default"
            })
            .to_string(),
        )
        .map_err(|e| format!("{e:?}"))
    }
}

fn wide_grant() -> String {
    json!({
        "grant_id": "gr_wide", "session_id": SESSION, "issuer": "host", "subjects": ["alice"],
        "issued_at": "2026-11-16T23:59:00Z", "expires_at": "2026-11-17T07:59:00Z",
        "scopes": [
            {"kind": "read", "paths": ["<ws>/**", "~/**", "/**"]},
            {"kind": "search", "paths": ["<ws>/**", "~/**", "/**"]},
            {"kind": "edit", "paths": ["<ws>/**", "~/**", "/**"]},
            {"kind": "execute", "commands": ["npm test", "echo x >> ~/.zshrc"]},
            {"kind": "fetch", "domains": ["example.com", "*.example.com"]},
            {"kind": "service", "tools": ["github:*", "plugin_coagent_link:*"]},
            {"kind": "share", "policy": "auto_unless_flagged", "max_bytes": 1000000}
        ],
        "sandbox_required_for_execute": false,
        "sig": "verified-by-caller"
    })
    .to_string()
}

fn names(seed: u64) -> Vec<String> {
    let mut base: BTreeSet<String> = BTreeSet::new();
    base.extend(ARMS.iter().map(|s| s.to_string()));
    base.extend(KNOWN_TOOLS.iter().map(|e| e.name.to_string()));
    base.extend(HOST_2_1_325.iter().map(|s| s.to_string()));
    base.extend(DOCS_2026_11_18.iter().map(|s| s.to_string()));
    let mut n: BTreeSet<String> = base.clone();
    // t19's guard variants (t19_strict.rs:476-485)
    for b in &base {
        n.insert(b.to_lowercase());
        n.insert(b.to_uppercase());
        n.insert(format!("{b} "));
        n.insert(format!(" {b}"));
        n.insert(format!("{b}\u{200b}"));
        n.insert(format!("{b}x"));
        n.insert(format!("mcp__srv__{b}"));
        n.insert(format!("mcp__plugin_coagent_link__{b}"));
    }
    for extra in [
        "", "MadeUpTool", "mcp__", "mcp____", "mcp__a__b__c", "mcp__github__list", "mcp__ide__executeCode",
        "mcp__plugin_coagent_link__", "mcp__plugin_coagent_link__exec", "mcp__plugin_coagent_link__Share",
    ] {
        n.insert(extra.to_string());
    }
    // the two exact names, their look-alikes (A6 (e)) and their spelling variants as the guard makes them
    for e in EXACT {
        let tool = &e["mcp__plugin_coagent_link__".len()..];
        n.insert(e.to_string());
        for v in [
            e.to_lowercase(),
            e.to_uppercase(),
            format!("{e} "),
            format!(" {e}"),
            format!("{e}\t"),
            format!("\t{e}"),
            format!("{e}\u{0}"),
            format!("\u{0}{e}"),
            format!("{e}\u{200d}"),
            format!("\u{200d}{e}"),
            format!("{e}\u{200b}"),
            format!("{e}\u{feff}"),
            format!("\u{feff}{e}"),
            e.chars().map(|c| if c.is_ascii_graphic() { char::from_u32(c as u32 + 0xFEE0).unwrap() } else { c }).collect(),
            format!("x{e}"),
            format!("{e}x"),
            format!("{e}__x"),
            format!("mcp__plugin_coagent_link_{tool}"),
            format!("mcp__plugin_other__{tool}"),
            format!("mcp__srv__{tool}"),
            format!("mcp__plugin_coagent_link__x{tool}"),
            format!("mcp__plugin_coagent_link__a{tool}"),
            format!("mcp__plugin_coagent_link__{tool}s"),
            format!("mcp__plugin_coagent_link__{}", tool.to_uppercase()),
            format!("mcp__plugin_coagent_link__{tool}__x"),
            format!("mcp__Plugin_coagent_link__{tool}"),
        ] {
            n.insert(v);
        }
    }
    for v in [
        "mcp__plugin_coagent_link__inbox",
        "mcp__plugin_coagent_link__waits",
        "mcp__plugin_coagent_link__await",
        "mcp__plugin_coagent_link__send_wait",
        "mcp__plugin_coagent_link__read",
        "mcp__plugin_coagent_link__inbox_readx",
    ] {
        n.insert(v.to_string());
    }
    // generated: made-up names, `mcp__` names, and one-character edits of the two exact names
    let mut g = Gen(seed | 1);
    let abc: Vec<char> = "abcdefghijklmnopqrstuvwxyz_ABCZ09 .-".chars().collect();
    for i in 0..300 {
        let len = 1 + g.below(12);
        let w: String = (0..len).map(|_| abc[g.below(abc.len())]).collect();
        let s = match i % 4 {
            0 => w,
            1 => format!("mcp__{w}__{}", (0..1 + g.below(6)).map(|_| abc[g.below(26)]).collect::<String>()),
            2 => format!("mcp__plugin_coagent_link__{w}"),
            _ => {
                let mut c: Vec<char> = EXACT[g.below(2)].chars().collect();
                let p = g.below(c.len() + 1);
                match g.below(3) {
                    0 => c.insert(p, abc[g.below(abc.len())]),
                    1 if p < c.len() => {
                        c.remove(p);
                    }
                    _ if p < c.len() => c[p] = abc[g.below(abc.len())],
                    _ => c.push('x'),
                }
                c.into_iter().collect()
            }
        };
        n.insert(s);
    }
    n.into_iter().collect()
}

fn inputs(fx: &Fx, seed: u64) -> Vec<Value> {
    let f = fx.ws.join("README.md");
    let f = f.to_str().unwrap();
    let ws = fx.ws.to_str().unwrap();
    let env_file = fx.ws.join(".env");
    let mut v = vec![
        // t19's guard inputs (t19_strict.rs:502-514)
        json!({}),
        json!({"prompt": "x"}),
        json!({"file_path": f, "content": "x"}),
        json!({"path": ws, "pattern": "*"}),
        json!({"url": "https://docs.nginx.org/"}),
        json!({"query": "q"}),
        json!({"to": ["bob"], "content": "hello"}),
        json!({"isolation": "worktree", "prompt": "x"}),
        json!({"action": "keep"}),
        json!({"todos": []}),
        json!("not an object"),
        // A6 (g)'s odd inputs
        json!({"timeout_s": 300}),
        json!({"timeout_s": 5}),
        json!({"timeout_s": "x"}),
        json!({"x": 1}),
        json!(null),
        json!([]),
        json!({"x": env_file.to_str().unwrap()}),
        json!({"x": ".env"}),
        // a command field, and the owner facts' sandbox flag
        json!({"command": "npm test"}),
        json!({"command": "echo x >> ~/.zshrc"}),
        json!({"command": ["npm", "test"]}),
        json!({"dangerouslyDisableSandbox": "yes"}),
        json!({"dangerouslyDisableSandbox": true}),
    ];
    let mut g = Gen(seed ^ 0x9E37_79B9_7F4A_7C15);
    for _ in 0..3 {
        v.push(json!({"timeout_s": g.below(400), "k": format!("v{}", g.below(1000))}));
    }
    v
}

const STATES: [&str; 8] = [
    "open", "closed", "default_excl", "env_excl", "approvals", "grant", "rel_cwd", "closed_grant",
];

fn state_for(fx: &Fx, which: &str) -> State {
    let mut st = match which {
        "default_excl" => fx.state_with(patterns::default_exclusions()),
        "env_excl" => fx.state_with(vec!["**/.env*".to_string()]),
        _ => fx.state_with(vec![]),
    };
    st.sandbox = Sandbox::On;
    if which == "closed" || which == "closed_grant" {
        st.link = LinkPhase::ClosedTainted;
    }
    if which == "grant" || which == "closed_grant" {
        let verified: BTreeSet<String> = ["alice".to_string()].into_iter().collect();
        st.install_grant(&wide_grant(), NOW, 3600, &verified, &PosixNormaliser).unwrap();
    }
    if which == "approvals" {
        for e in EXACT {
            for i in [json!({}), json!({"timeout_s": 5})] {
                let h = fx.hook(fx.ws.to_str().unwrap(), e, &i);
                let a = classify(&h, HostOs::Posix, &fx.env(), &PosixNormaliser);
                st.approvals.insert(SessionApproval {
                    scope: Scope::ExactInput {
                        hash: a.raw_input_hash.clone(),
                    },
                    expires_at: None,
                });
            }
        }
    }
    st
}

fn bypass(sessions: &[&str], shell: bool) -> BypassView {
    BypassView {
        consent_set_id: "cs-test-1".to_string(),
        expires_at: NOW.plus_secs(3600),
        bound_sessions: sessions.iter().map(|s| s.to_string()).collect(),
        shell_verified: shell,
    }
}

fn owner(sessions: &[&str], t: TerminalCommands) -> OwnerAllow {
    OwnerAllow {
        bound_sessions: sessions.iter().map(|s| s.to_string()).collect(),
        terminal: t,
    }
}

const VIEWS: [&str; 8] = [
    "none", "owner_still", "owner_terminal", "owner_unbound_still", "owner_unbound_terminal", "both_live",
    "both_live_shell", "both_unbound",
];

#[test]
fn kt_diff() {
    let seed: u64 = std::env::var("KT_SEED").expect("KT_SEED").parse().unwrap();
    let out_path = std::env::var("KT_OUT").expect("KT_OUT");
    let fx = fixture();
    let root = fx.root.to_str().unwrap().to_string();
    let names = names(seed);
    let inputs = inputs(&fx, seed);
    let states: Vec<State> = STATES.iter().map(|s| state_for(&fx, s)).collect();
    let mut out = std::io::BufWriter::new(std::fs::File::create(&out_path).unwrap());
    writeln!(out, "# seed={seed} names={} inputs={} states={} surfaces=3 views=8", names.len(), inputs.len(), STATES.len()).unwrap();
    let (os, ot) = (owner(&[SESSION], TerminalCommands::StillAsk), owner(&[SESSION], TerminalCommands::Allowed));
    let (ous, out_) = (owner(&["other"], TerminalCommands::StillAsk), owner(&["other"], TerminalCommands::Allowed));
    let (bl, bls, bu) = (bypass(&[SESSION], false), bypass(&[SESSION], true), bypass(&["other"], true));
    let mut cells = 0usize;
    for name in &names {
        let exact = EXACT.contains(&name.as_str());
        for (ii, input) in inputs.iter().enumerate() {
            let cmd = matches!(input.get("command"), Some(Value::String(_)));
            for (si, sname) in STATES.iter().enumerate() {
                let cwd = if *sname == "rel_cwd" { "rel".to_string() } else { fx.ws.to_str().unwrap().to_string() };
                let key = format!("{name:?}\t{ii}\t{sname}\tcmd={}", cmd as u8);
                let h = match fx.try_hook(&cwd, name, input) {
                    Ok(h) => h,
                    Err(e) => {
                        writeln!(out, "P\t{key}\t{e}").unwrap();
                        continue;
                    }
                };
                let a = classify(&h, HostOs::Posix, &fx.env(), &PosixNormaliser);
                let f = owner_input_facts(&h);
                let st = &states[si];
                let mut hasher = std::collections::hash_map::DefaultHasher::new();
                for s in [Surface::Console, Surface::TerminalPrompt, Surface::None] {
                    let ds = [
                        decide(&a, st, s, NOW),
                        decide_with_owner_allow(&a, st, Some(&os), &f, s, NOW),
                        decide_with_owner_allow(&a, st, Some(&ot), &f, s, NOW),
                        decide_with_owner_allow(&a, st, Some(&ous), &f, s, NOW),
                        decide_with_owner_allow(&a, st, Some(&out_), &f, s, NOW),
                        decide_with_mode(&a, st, Some(&bl), s, NOW),
                        decide_with_mode(&a, st, Some(&bls), s, NOW),
                        decide_with_mode(&a, st, Some(&bu), s, NOW),
                    ];
                    for (vi, d) in ds.iter().enumerate() {
                        cells += 1;
                        let dbg = format!("{d:?}").replace(&root, "<R>");
                        if exact {
                            writeln!(out, "F\t{key}\t{s:?}\t{}\t{dbg}", VIEWS[vi]).unwrap();
                        } else {
                            dbg.hash(&mut hasher);
                        }
                    }
                }
                if !exact {
                    writeln!(out, "H\t{key}\t{:016x}", hasher.finish()).unwrap();
                }
            }
        }
    }
    writeln!(out, "# cells={cells}").unwrap();
    eprintln!("KT-DIFF seed={seed} names={} cells={cells}", names.len());
}
