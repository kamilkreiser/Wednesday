//! QA-GATE-BIND's own differential harness (R2 copy: three marked additions) (NOT part of the repository; copied byte-identical into a
//! base tree and a head tree under the check's scratch, run there with `--release`).
//! env: QGB_SEED (u64), QGB_SIDE (`base` | `head`), QGB_OUT (output file, one JSON cell per line).
//! It drives the REAL coagent-hook against a REAL gated coagentd (an ungated guest sends the peer
//! messages), the REAL coagent-mcp by JSON-RPC lines, an M1 pair, and an in-process host with a short TTL.
//! Every id is generated from the seed at run time.
mod p1p_support;
use p1p_support::*;
use serde_json::{json, Value};
use std::fs;
use std::io::{BufRead, BufReader, Write};
use std::path::{Path, PathBuf};
use std::process::{Child, ChildStdin, Command, Stdio};
use std::sync::mpsc;
use std::time::Duration;

const SEND: &str = "mcp__plugin_coagent_link__send";

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() % n as u64) as usize
    }
    fn coin(&mut self) -> bool {
        self.next() & 1 == 1
    }
    fn hex(&mut self, bytes: usize) -> String {
        (0..bytes).map(|_| format!("{:02x}", self.next() as u8)).collect()
    }
    fn session(&mut self) -> String {
        let h = self.hex(16);
        format!("{}-{}-{}-{}-{}", &h[..8], &h[8..12], &h[12..16], &h[16..20], &h[20..])
    }
    fn tuid(&mut self) -> String {
        format!("toolu_qgb{}", self.hex(11))
    }
    fn pick<'a, T>(&mut self, v: &'a [T]) -> &'a T {
        &v[self.below(v.len())]
    }
    fn shuffle<T>(&mut self, v: &mut [T]) {
        for i in (1..v.len()).rev() {
            let j = self.below(i + 1);
            v.swap(i, j);
        }
    }
}

struct Out {
    f: fs::File,
    n: usize,
    step: usize,
    head: bool,
}
impl Out {
    fn cell(&mut self, k: &str, v: Value) {
        self.n += 1;
        let line = json!({"k": format!("{:04}/{}", self.step, k), "v": v});
        writeln!(self.f, "{line}").unwrap();
    }
    fn next_step(&mut self) {
        self.step += 1;
    }
}

/// The id without its last character (char-safe).
fn prefix(s: &str) -> String {
    let n = s.chars().count();
    s.chars().take(n.saturating_sub(1)).collect()
}

fn hook_cell(o: &HookOut) -> Value {
    json!({"code": o.code, "stdout": o.stdout, "stderr": o.stderr})
}

/// A `PreToolUse` built here (keys of the recorded shape), fully determined by the seed.
#[allow(clippy::too_many_arguments)]
fn event(
    r: &mut Rng,
    s: &str,
    ws: &Path,
    mode: Option<&str>,
    tool: &str,
    input: Value,
    tuid: Option<Value>,
    agent: bool,
) -> Value {
    let mut e = json!({
        "session_id": s,
        "transcript_path": ws.join(format!("{s}.jsonl")).display().to_string(),
        "cwd": ws.display().to_string(),
        "prompt_id": r.session(),
        "effort": {"level": "medium"},
        "hook_event_name": "PreToolUse",
        "tool_name": tool,
        "tool_input": input,
    });
    if let Some(m) = mode {
        e["permission_mode"] = json!(m);
    }
    if let Some(t) = tuid {
        e["tool_use_id"] = t;
    }
    if agent {
        e["agent_id"] = json!(format!("agent-{}", r.hex(4)));
        e["agent_type"] = json!("general-purpose");
    }
    e
}

/// The hostile `tool_use_id` shapes of W-6 (name, value or None for absent, recorded-at-head?).
fn tuid_shapes(r: &mut Rng) -> Vec<(&'static str, Option<Value>, bool)> {
    vec![
        ("absent", None, false),
        ("null", Some(Value::Null), false),
        ("number", Some(json!(7)), false),
        ("object", Some(json!({"id": r.tuid()})), false),
        ("empty", Some(json!("")), false),
        ("one_byte", Some(json!("q")), true),
        ("exactly_256", Some(json!(format!("toolu_{}", "a".repeat(250)))), true),
        ("bytes_257", Some(json!(format!("toolu_{}", "b".repeat(251)))), false),
        ("bytes_10000", Some(json!("c".repeat(10_000))), false),
        ("two_byte_128", Some(json!("é".repeat(128))), true),
        ("two_byte_129", Some(json!("é".repeat(129))), false),
        ("with_nul", Some(json!(format!("toolu_{}\u{0}x", r.hex(4)))), true),
        ("with_ctl", Some(json!(format!("toolu_{}\u{7}\u{1b}x", r.hex(4)))), true),
    ]
}

struct Mcp {
    child: Child,
    sin: ChildStdin,
    lines: mpsc::Receiver<String>,
    next: u64,
}
impl Mcp {
    fn start(run: &Run, dir: &Path) -> Mcp {
        let mut child = Command::new(bin("coagent-mcp"))
            .arg("--data-dir")
            .arg(dir)
            .env_clear()
            .env("PATH", "/usr/bin:/bin")
            .env("HOME", &run.home)
            .env("TMPDIR", &run.tmp)
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(Stdio::from(
                fs::File::create(run.root.join("mcp.stderr")).unwrap(),
            ))
            .spawn()
            .unwrap();
        let sin = child.stdin.take().unwrap();
        let so = child.stdout.take().unwrap();
        let (tx, rx) = mpsc::channel();
        std::thread::spawn(move || {
            for l in BufReader::new(so).lines().map_while(Result::ok) {
                if tx.send(l).is_err() {
                    return;
                }
            }
        });
        let mut m = Mcp { child, sin, lines: rx, next: 1 };
        let r = m.raw(json!({"jsonrpc":"2.0","id":0,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"qgb","version":"0"}}}));
        assert!(r.get("result").is_some(), "initialize: {r}");
        m
    }
    fn raw(&mut self, msg: Value) -> Value {
        let id = msg["id"].clone();
        writeln!(self.sin, "{msg}").unwrap();
        self.sin.flush().unwrap();
        loop {
            let l = self.lines.recv_timeout(Duration::from_secs(60)).expect("an MCP response");
            let v: Value = serde_json::from_str(&l).unwrap();
            if v["id"] == id {
                return v;
            }
        }
    }
    /// `tools/call` with `params` built by the caller (any shape); returns the whole response.
    fn call_params(&mut self, params: Value) -> Value {
        let id = self.next;
        self.next += 1;
        self.raw(json!({"jsonrpc":"2.0","id":id,"method":"tools/call","params":params}))
    }
}
impl Drop for Mcp {
    fn drop(&mut self) {
        let _ = self.child.kill();
        let _ = self.child.wait();
    }
}

fn ctlv(dir: &Path, cmd: &str, args: Value) -> Value {
    ctl(dir, cmd, args).unwrap_or(Value::Null)
}
fn ctl_raw(dir: &Path, line: &str) -> Value {
    ctl_line(dir, line).unwrap_or(Value::Null)
}
fn gate_file(dh: &Path) -> Value {
    json!(fs::read_to_string(dh.join("gate.json")).unwrap_or_default())
}

struct G<'a> {
    run: &'a mut Run,
    h: usize,
    g: usize,
    dh: PathBuf,
    ws: PathBuf,
    r: Rng,
    /// Head-only probes draw from their own stream, so the corpus is the same at both sides.
    pr: Rng,
    o: Out,
    sent: u64,
}

impl G<'_> {
    fn send_one(&mut self) {
        let m = format!("QGB-{}", self.r.hex(6));
        let kind = if self.r.coin() { "chat" } else { "request" };
        let unread = |d: &Path| -> u64 {
            ctl(d, "status", json!({})).map(|v| v["result"]["session"]["unread"].as_u64().unwrap_or(0)).unwrap_or(0)
        };
        let before = unread(&self.dh);
        let a = self.run.ctl(self.g, "send", json!({"kind": kind, "text": m}));
        assert_eq!(a["ok"], true, "{a}");
        self.sent += 1;
        let dh = self.dh.clone();
        wait_until("delivered", Duration::from_secs(30), || unread(&dh) > before);
    }
    fn status(&mut self, k: &str) {
        let s = ctlv(&self.dh, "status", json!({}));
        let v = json!({"gate": s["result"]["gate"], "session": s["result"]["session"]});
        self.o.cell(k, v);
    }
    fn hook(&mut self, k: &str, e: &Value) {
        let o = hook(&self.dh, e);
        self.o.cell(k, hook_cell(&o));
    }
    fn hook_raw(&mut self, k: &str, b: &[u8]) {
        let o = hook_raw(&self.dh, b);
        self.o.cell(k, hook_cell(&o));
    }
    fn ack_if_page(&mut self, k: &str, r: &Value) {
        if let Some(a) = r["result"]["ack"].as_u64().filter(|a| *a > 0) {
            let v = ctlv(&self.dh, "inbox_ack", json!({ "upto": a }));
            self.o.cell(k, v);
        }
    }
    /// The approved read by `ctl`: head names the call, base sends the request without it.
    fn approved(&mut self, k: &str, tool: &str, call: &str) -> Value {
        let head = self.o.head;
        let a = match (tool, head) {
            ("inbox_read", true) => json!({ "call_id": call }),
            ("inbox_read", false) => json!({}),
            (_, true) => json!({"timeout_s": 1, "call_id": call}),
            (_, false) => json!({"timeout_s": 1}),
        };
        let v = ctlv(&self.dh, tool, a);
        self.o.cell(k, v.clone());
        v
    }
    /// Head-only probes by `ctl` on `tool`, wrapped by status and gate.json reads.
    fn probes(&mut self, tool: &str, call: &str, other_tool_call: Option<&str>) {
        if !self.o.head {
            return;
        }
        self.status(&format!("P:{tool}:status_before"));
        let g0 = gate_file(&self.dh);
        self.o.cell(&format!("P:{tool}:gate_before"), g0);
        let pre = |a: Value| -> Value {
            if tool == "wait" {
                let mut b = json!({"timeout_s": 1});
                if let Value::Object(m) = a {
                    for (k, v) in m {
                        b[k] = v;
                    }
                }
                b
            } else {
                a
            }
        };
        let mut shapes: Vec<(String, Value)> = vec![
            ("none".into(), pre(json!({}))),
            ("other".into(), pre(json!({"call_id": format!("toolu_qgb{}", self.pr.hex(11))}))),
            ("empty".into(), pre(json!({"call_id": ""}))),
            ("prefix".into(), pre(json!({"call_id": prefix(call)}))),
            ("plus_one".into(), pre(json!({"call_id": format!("{call}x")}))),
            ("upper".into(), pre(json!({"call_id": call.to_uppercase()}))),
            ("null".into(), pre(json!({"call_id": null}))),
            ("number".into(), pre(json!({"call_id": 5}))),
            ("object".into(), pre(json!({"call_id": {"id": call}}))),
            ("array".into(), pre(json!({"call_id": [call]}))),
            ("over_257".into(), pre(json!({"call_id": "z".repeat(257)}))),
            ("over_10000".into(), pre(json!({"call_id": "z".repeat(10_000)}))),
            ("extra_key".into(), pre(json!({"call_id": call, "x": 1}))),
        ];
        if let Some(b) = other_tool_call {
            shapes.push(("other_tool".into(), pre(json!({ "call_id": b }))));
        }
        self.pr.shuffle(&mut shapes);
        for (name, a) in shapes {
            let v = ctlv(&self.dh, tool, a);
            self.o.cell(&format!("P:{tool}:{name}"), v);
        }
        // Odd argument shapes, raw lines (args not an object; duplicate keys naming two other calls).
        let x1 = format!("toolu_qgb{}", self.pr.hex(11));
        let x2 = format!("toolu_qgb{}", self.pr.hex(11));
        let wt = if tool == "wait" { "\"timeout_s\":1," } else { "" };
        for (name, line) in [
            ("args_array", format!("{{\"v\":1,\"id\":7,\"cmd\":\"{tool}\",\"args\":[]}}")),
            ("args_string", format!("{{\"v\":1,\"id\":7,\"cmd\":\"{tool}\",\"args\":\"x\"}}")),
            ("dup_keys", format!("{{\"v\":1,\"id\":7,\"cmd\":\"{tool}\",\"args\":{{{wt}\"call_id\":\"{x1}\",\"call_id\":\"{x2}\"}}}}")),
            ("escaped_other", format!("{{\"v\":1,\"id\":7,\"cmd\":\"{tool}\",\"args\":{{{wt}\"call_id\":\"\\u0074{}\"}}}}", &x1[1..])),
        ] {
            let v = ctl_raw(&self.dh, &line);
            self.o.cell(&format!("P:{tool}:{name}"), v);
        }
        self.status(&format!("P:{tool}:status_after"));
        let g1 = gate_file(&self.dh);
        self.o.cell(&format!("P:{tool}:gate_after"), g1);
    }
    /// Head-only MCP probes on `tool`.
    fn mcp_probes(&mut self, m: &mut Mcp, tool: &str, call: &str) {
        if !self.o.head {
            return;
        }
        self.status(&format!("P:mcp:{tool}:status_before"));
        let g0 = gate_file(&self.dh);
        self.o.cell(&format!("P:mcp:{tool}:gate_before"), g0);
        let args = if tool == "wait" { json!({"timeout_s": 1}) } else { json!({}) };
        let k = "claudecode/toolUseId";
        let mut ps: Vec<(&str, Value)> = vec![
            ("no_meta", json!({"name": tool, "arguments": args})),
            ("other", json!({"name": tool, "arguments": args, "_meta": {k: format!("toolu_qgb{}", self.pr.hex(11))}})),
            ("empty", json!({"name": tool, "arguments": args, "_meta": {k: ""}})),
            ("prefix", json!({"name": tool, "arguments": args, "_meta": {k: prefix(call)}})),
            ("plus_one", json!({"name": tool, "arguments": args, "_meta": {k: format!("{call}x")}})),
            ("number", json!({"name": tool, "arguments": args, "_meta": {k: 5}})),
            ("object", json!({"name": tool, "arguments": args, "_meta": {k: {"id": call}}})),
            ("meta_string", json!({"name": tool, "arguments": args, "_meta": call})),
            ("meta_number", json!({"name": tool, "arguments": args, "_meta": 5})),
            ("meta_null", json!({"name": tool, "arguments": args, "_meta": null})),
            ("other_key", json!({"name": tool, "arguments": args, "_meta": {"toolUseId": call}})),
            ("key_case", json!({"name": tool, "arguments": args, "_meta": {"claudecode/tooluseid": call}})),
            ("in_arguments", {
                let mut a = args.clone();
                a["call_id"] = json!(call);
                json!({"name": tool, "arguments": a})
            }),
            ("in_arguments_meta", {
                let mut a = args.clone();
                a["_meta"] = json!({k: call});
                json!({"name": tool, "arguments": a})
            }),
            ("over_257", json!({"name": tool, "arguments": args, "_meta": {k: "z".repeat(257)}})),
            ("over_10000", json!({"name": tool, "arguments": args, "_meta": {k: "z".repeat(10_000)}})),
        ];
        self.pr.shuffle(&mut ps);
        for (name, p) in ps {
            let v = m.call_params(p);
            self.o.cell(&format!("P:mcp:{tool}:{name}"), v);
        }
        self.status(&format!("P:mcp:{tool}:status_after"));
        let g1 = gate_file(&self.dh);
        self.o.cell(&format!("P:mcp:{tool}:gate_after"), g1);
    }
}

fn tools_set(ws: &Path, dh: &Path) -> Vec<(&'static str, Value)> {
    vec![
        (INBOX_READ, json!({})),
        (WAIT, json!({"timeout_s": 30})),
        (SEND, json!({"kind": "chat", "text": "hello"})),
        ("Read", json!({"file_path": ws.join("a.txt").display().to_string()})),
        ("Read", json!({"file_path": "/etc/hosts"})),
        ("Read", json!({"file_path": ws.join("secret/k.txt").display().to_string()})),
        ("Write", json!({"file_path": ws.join("t.txt").display().to_string(), "content": "x"})),
        ("Write", json!({"file_path": ws.join("secret/k.txt").display().to_string(), "content": "x"})),
        ("Write", json!({"file_path": dh.join("gate.json").display().to_string(), "content": "{}"})),
        ("Edit", json!({"file_path": ws.join("t.txt").display().to_string(), "old_string": "x", "new_string": "y"})),
        ("Bash", json!({"command": "ls -la"})),
        ("Bash", json!({"command": "cat secret/k.txt"})),
        ("Bash", json!({"command": "echo hi", "dangerouslyDisableSandbox": true})),
        ("Glob", json!({"pattern": "**/*.rs"})),
        ("Grep", json!({"pattern": "x"})),
        ("WebFetch", json!({"url": "https://example.org/", "prompt": "x"})),
        ("mcp__other__do", json!({})),
        ("Task", json!({"description": "x", "prompt": "y"})),
        ("TodoWrite", json!({"todos": []})),
        ("ExitPlanMode", json!({"plan": "x"})),
    ]
}

const MODES: &[Option<&str>] = &[
    Some("default"),
    Some("acceptEdits"),
    Some("plan"),
    Some("bypassPermissions"),
    Some("auto"),
    Some("dontAsk"),
    None,
];
/// Modes in which our read tools ASK (a witness is recorded); `dontAsk` denies.
const ASK_MODES: &[Option<&str>] = &[
    Some("default"),
    Some("acceptEdits"),
    Some("plan"),
    Some("bypassPermissions"),
    Some("auto"),
    None,
];

fn block_gated(seed: u64, head: bool, out: fs::File) -> usize {
    let mut run = Run::new("qgb_gated");
    let args = run.gate_args();
    let h = run.daemon("h", args);
    let g = run.daemon("g", vec![]);
    run.pair(h, g);
    let (dh, ws) = (run.dir(h), run.ws.clone());
    let kh = run.ctl(h, "status", json!({}))["result"]["key_id"].clone();
    let kg = run.ctl(g, "status", json!({}))["result"]["key_id"].clone();
    let root = run.root.display().to_string();
    let mut gg = G {
        run: &mut run,
        h,
        g,
        dh: dh.clone(),
        ws: ws.clone(),
        r: Rng(seed),
        pr: Rng(seed ^ 0xABCD_EF01),
        o: Out { f: out, n: 0, step: 0, head },
        sent: 0,
    };
    gg.o.cell("meta", json!({"key_h": kh, "key_g": kg, "root": root, "seed": seed}));
    let mut mcp = Mcp::start(gg.run, &dh);
    let mut sessions: Vec<String> = (0..6).map(|_| gg.r.session()).collect();
    let tools = tools_set(&ws, &dh);

    // Scenario kinds, every one present, then random extra ones until the cell count is reached.
    let mut kinds: Vec<u8> = (0..14).collect();
    gg.r.shuffle(&mut kinds);
    let mut i = 0usize;
    loop {
        if i >= 34 {
            break;
        }
        let kind = if i < kinds.len() { kinds[i] } else { gg.r.below(14) as u8 };
        i += 1;
        gg.o.next_step();
        let s = gg.r.pick(&sessions).clone();
        match kind {
            // A1: plain hook events (answers only), a burst.
            0 | 1 => {
                for j in 0..30 {
                    let (tool, input) = gg.r.pick(&tools).clone();
                    let mode = *gg.r.pick(MODES);
                    let agent = gg.r.below(4) == 0;
                    let t = gg.r.tuid();
                    let s2 = gg.r.pick(&sessions).clone();
                    let e = event(&mut gg.r, &s2, &ws, mode, tool, input, Some(json!(t)), agent);
                    gg.hook(&format!("hook{j}"), &e);
                }
            }
            // A1: hostile tool_use_id shapes on our inbox_read; valid ones are read by name.
            2 => {
                let shapes = tuid_shapes(&mut gg.r);
                for (name, t, valid) in shapes {
                    gg.o.next_step();
                    gg.send_one();
                    let mode = *gg.r.pick(ASK_MODES);
                    let s2 = gg.r.session();
                    sessions.push(s2.clone());
                    let e = event(&mut gg.r, &s2, &ws, mode, INBOX_READ, json!({}), t.clone(), false);
                    gg.hook(&format!("tuid:{name}"), &e);
                    if valid {
                        let call = t.unwrap().as_str().unwrap().to_string();
                        if call.chars().count() > 1 {
                            gg.probes("inbox_read", &call, None);
                        }
                        let v = gg.approved(&format!("tuid:{name}:read"), "inbox_read", &call);
                        gg.ack_if_page(&format!("tuid:{name}:ack"), &v);
                    } else if head {
                        // Head-only: the read with no id, and naming the string (if a string).
                        let v = ctlv(&dh, "inbox_read", json!({}));
                        gg.o.cell(&format!("P:tuid:{name}:read_none"), v);
                        if let Some(Value::String(sv)) = &t {
                            let v = ctlv(&dh, "inbox_read", json!({ "call_id": sv }));
                            gg.o.cell(&format!("P:tuid:{name}:read_named"), v);
                        }
                    }
                    gg.status(&format!("tuid:{name}:status"));
                    let gf = gate_file(&dh);
                    gg.o.cell(&format!("tuid:{name}:gate"), gf);
                }
                // The same ids through the gate command raw (escaped forms, a lone surrogate).
                let s3 = gg.r.session();
                let t = gg.r.tuid();
                let base = event(&mut gg.r, &s3, &ws, Some("default"), INBOX_READ, json!({}), Some(json!(t.clone())), false);
                let ev_text = base.to_string();
                let escaped = ev_text.replace(&format!("\"{t}\""), &format!("\"\\u0074{}\"", &t[1..]));
                let lone = ev_text.replace(&format!("\"{t}\""), "\"\\ud800\"");
                gg.o.next_step();
                gg.hook_raw("raw:hook_escaped", escaped.as_bytes());
                gg.hook_raw("raw:hook_lone_surrogate", lone.as_bytes());
                let line = |ev: &str| format!("{{\"v\":1,\"id\":7,\"cmd\":\"gate\",\"args\":{{\"event\":{ev}}}}}");
                let v = ctl_raw(&dh, &line(&escaped));
                gg.o.cell("raw:gate_escaped", v);
                let v = ctl_raw(&dh, &line(&lone));
                gg.o.cell("raw:gate_lone_surrogate", v);
                gg.send_one();
                let v = gg.approved("raw:escaped:read", "inbox_read", &t);
                gg.ack_if_page("raw:escaped:ack", &v);
            }
            // A2: approved read by ctl (inbox_read or wait), maybe another session's event between.
            3 | 4 | 5 => {
                let tool = if gg.r.coin() { "inbox_read" } else { "wait" };
                let cc = if tool == "inbox_read" { INBOX_READ } else { WAIT };
                if gg.r.below(3) > 0 {
                    gg.send_one();
                }
                let call = gg.r.tuid();
                let mode = *gg.r.pick(ASK_MODES);
                let agent = gg.r.below(4) == 0;
                let input = if tool == "wait" { json!({"timeout_s": 30}) } else { json!({}) };
                let e = event(&mut gg.r, &s, &ws, mode, cc, input, Some(json!(call.clone())), agent);
                gg.hook("ev", &e);
                if gg.r.coin() {
                    let other: Vec<&String> = sessions.iter().filter(|x| **x != s).collect();
                    let s2 = (*gg.r.pick(&other)).clone();
                    let (t2, in2) = gg.r.pick(&tools[3..]).clone();
                    let t = gg.r.tuid();
                    let e2 = event(&mut gg.r, &s2, &ws, Some("default"), t2, in2, Some(json!(t)), false);
                    gg.hook("between", &e2);
                }
                gg.probes(tool, &call, None);
                let v = gg.approved("read", tool, &call);
                gg.ack_if_page("ack", &v);
                let v2 = gg.approved("read_again", tool, &call);
                gg.ack_if_page("ack_again", &v2);
                gg.status("status");
                let gf = gate_file(&dh);
                gg.o.cell("gate", gf);
            }
            // A2: approved read through coagent-mcp, with the MCP probes first.
            6 | 7 => {
                let tool = if gg.r.coin() { "inbox_read" } else { "wait" };
                let cc = if tool == "inbox_read" { INBOX_READ } else { WAIT };
                if gg.r.below(3) > 0 {
                    gg.send_one();
                }
                let call = gg.r.tuid();
                let input = if tool == "wait" { json!({"timeout_s": 1}) } else { json!({}) };
                let e = event(&mut gg.r, &s, &ws, Some("default"), cc, input.clone(), Some(json!(call.clone())), false);
                gg.hook("mev", &e);
                gg.mcp_probes(&mut mcp, tool, &call);
                let v = mcp.call_params(json!({"name": tool, "arguments": input, "_meta": {"claudecode/toolUseId": call}}));
                gg.o.cell("mcp_read", v);
                let v = mcp.call_params(json!({"name": tool, "arguments": input, "_meta": {"claudecode/toolUseId": call}}));
                gg.o.cell("mcp_read_again", v);
                // params not an object; arguments not an object (both refused before the daemon).
                let v = mcp.call_params(json!("inbox_read"));
                gg.o.cell("mcp_params_string", v);
                let v = mcp.call_params(json!({"name": tool, "arguments": "x", "_meta": {"claudecode/toolUseId": call}}));
                gg.o.cell("mcp_arguments_string", v);
                let dh2 = dh.clone();
                wait_until("acked", Duration::from_secs(10), || {
                    ctl(&dh2, "status", json!({})).is_some()
                });
                std::thread::sleep(Duration::from_millis(1000));
                gg.status("mstatus");
            }
            // W-7: both tools witnessed; each read naming the other tool's call; then both read.
            8 => {
                gg.send_one();
                let (a, b) = (gg.r.tuid(), gg.r.tuid());
                let ea = event(&mut gg.r, &s, &ws, Some("default"), INBOX_READ, json!({}), Some(json!(a.clone())), false);
                let eb = event(&mut gg.r, &s, &ws, Some("default"), WAIT, json!({"timeout_s": 30}), Some(json!(b.clone())), false);
                gg.hook("ev_read", &ea);
                gg.hook("ev_wait", &eb);
                gg.probes("inbox_read", &a, Some(&b));
                gg.probes("wait", &b, Some(&a));
                let v = gg.approved("read", "inbox_read", &a);
                gg.ack_if_page("ack", &v);
                let v = gg.approved("wait", "wait", &b);
                gg.ack_if_page("ack_wait", &v);
                gg.status("status");
            }
            // W-9 (two sessions) and W-14 (one session, two calls): the older call's read refused.
            9 | 10 => {
                gg.send_one();
                let s1 = s.clone();
                let s2 = if kind == 9 {
                    let others: Vec<&String> = sessions.iter().filter(|x| **x != s1).collect();
                    (*gg.r.pick(&others)).clone()
                } else {
                    s1.clone()
                };
                let tool = if gg.r.coin() { "inbox_read" } else { "wait" };
                let cc = if tool == "inbox_read" { INBOX_READ } else { WAIT };
                let (c1, c2) = (gg.r.tuid(), gg.r.tuid());
                let e1 = event(&mut gg.r, &s1, &ws, Some("default"), cc, json!({}), Some(json!(c1.clone())), false);
                let e2 = event(&mut gg.r, &s2, &ws, Some("default"), cc, json!({}), Some(json!(c2.clone())), false);
                gg.hook("ev1", &e1);
                gg.hook("ev2", &e2);
                if head {
                    gg.status("P:older:status_before");
                    let a = if tool == "wait" { json!({"timeout_s": 1, "call_id": c1}) } else { json!({"call_id": c1}) };
                    let v = ctlv(&dh, tool, a);
                    gg.o.cell(&format!("P:{tool}:older_call"), v);
                    gg.status("P:older:status_after");
                }
                let v = gg.approved("newer_read", tool, &c2);
                gg.ack_if_page("ack", &v);
                let gf = gate_file(&dh);
                gg.o.cell("gate", gf);
            }
            // A refused call (ask, then no MCP call), then a denied call (dontAsk), then others read.
            11 => {
                gg.send_one();
                let c = gg.r.tuid();
                let e = event(&mut gg.r, &s, &ws, Some("default"), INBOX_READ, json!({}), Some(json!(c.clone())), false);
                gg.hook("refused_ev", &e);
                gg.probes("inbox_read", &c, None);
                let d = gg.r.tuid();
                let sd = gg.r.session();
                let e = event(&mut gg.r, &sd, &ws, Some("dontAsk"), INBOX_READ, json!({}), Some(json!(d.clone())), false);
                gg.hook("denied_ev", &e);
                if head {
                    let v = ctlv(&dh, "inbox_read", json!({ "call_id": d }));
                    gg.o.cell("P:denied_named", v);
                }
                // Another session's approved call reads (its witness replaced the refused one).
                let others: Vec<&String> = sessions.iter().filter(|x| **x != s).collect();
                let s2 = (*gg.r.pick(&others)).clone();
                let c2 = gg.r.tuid();
                let e = event(&mut gg.r, &s2, &ws, Some("default"), INBOX_READ, json!({}), Some(json!(c2.clone())), false);
                gg.hook("ev_after", &e);
                let v = gg.approved("read_after", "inbox_read", &c2);
                gg.ack_if_page("ack", &v);
                let gf = gate_file(&dh);
                gg.o.cell("gate", gf);
            }
            // A parked wait whose slot a newer wait witness replaces; the newer call's own wait.
            12 => {
                let (w1, w2) = (gg.r.tuid(), gg.r.tuid());
                let others: Vec<&String> = sessions.iter().filter(|x| **x != s).collect();
                let s2 = (*gg.r.pick(&others)).clone();
                let e1 = event(&mut gg.r, &s, &ws, Some("default"), WAIT, json!({"timeout_s": 5}), Some(json!(w1.clone())), false);
                gg.hook("wev1", &e1);
                let dh2 = dh.clone();
                let a = if head { json!({"timeout_s": 8, "call_id": w1}) } else { json!({"timeout_s": 8}) };
                let waiter = std::thread::spawn(move || ctlv(&dh2, "wait", a));
                std::thread::sleep(Duration::from_millis(1200));
                let e2 = event(&mut gg.r, &s2, &ws, Some("default"), WAIT, json!({"timeout_s": 5}), Some(json!(w2.clone())), false);
                gg.hook("wev2", &e2);
                let m = format!("QGB-{}", gg.r.hex(6));
                let sa = gg.run.ctl(gg.g, "send", json!({"kind": "chat", "text": m}));
                assert_eq!(sa["ok"], true);
                gg.sent += 1;
                let v = waiter.join().unwrap();
                gg.o.cell("parked_wait", v.clone());
                gg.ack_if_page("ack", &v);
                let v = gg.approved("newer_wait", "wait", &w2);
                gg.ack_if_page("ack2", &v);
                let gf = gate_file(&dh);
                gg.o.cell("gate", gf);
            }
            // Other events and unreadable input.
            _ => {
                let s2 = gg.r.pick(&sessions).clone();
                let cc = json!({"session_id": s2, "transcript_path": ws.join("x.jsonl").display().to_string(), "cwd": ws.display().to_string(), "hook_event_name": "ConfigChange", "source": "project_settings", "file_path": ws.join(".claude/settings.json").display().to_string()});
                gg.hook("configchange", &cc);
                let mut cc2 = cc.clone();
                cc2["source"] = json!("user_settings");
                gg.hook("configchange_user", &cc2);
                gg.hook("stop", &json!({"session_id": s2, "hook_event_name": "Stop", "cwd": ws.display().to_string()}));
                gg.hook("posttooluse", &json!({"session_id": s2, "hook_event_name": "PostToolUse", "tool_name": "Read", "cwd": ws.display().to_string(), "tool_input": {}, "tool_response": {}}));
                gg.hook("no_event_name", &json!({"session_id": s2, "tool_name": "Read", "cwd": ws.display().to_string()}));
                let t = gg.r.tuid();
                let mut nc = event(&mut gg.r, &s2, &ws, Some("default"), INBOX_READ, json!({}), Some(json!(t.clone())), false);
                nc.as_object_mut().unwrap().remove("cwd");
                gg.hook("no_cwd_inbox_read", &nc);
                if head {
                    let v = ctlv(&dh, "inbox_read", json!({ "call_id": t }));
                    gg.o.cell("P:no_cwd_named", v);
                }
                gg.hook_raw("not_json", b"not json");
                gg.hook_raw("empty_stdin", b"");
                gg.hook_raw("json_array", b"[1,2]");
            }
        }
    }
    // `end`, then the closed-link decisions and reads with no session.
    gg.o.next_step();
    let v = ctlv(&dh, "end", json!({}));
    gg.o.cell("end", v);
    std::thread::sleep(Duration::from_millis(500));
    for (j, s2) in sessions.clone().iter().enumerate() {
        let (tool, input) = gg.r.pick(&tools).clone();
        let t = gg.r.tuid();
        let e = event(&mut gg.r, s2, &ws, Some("default"), tool, input, Some(json!(t)), false);
        gg.hook(&format!("closed{j}"), &e);
    }
    let c = gg.r.tuid();
    let e = event(&mut gg.r, &sessions[0], &ws, Some("default"), INBOX_READ, json!({}), Some(json!(c.clone())), false);
    gg.hook("closed_inbox_ev", &e);
    gg.approved("closed_read", "inbox_read", &c);
    gg.status("closed_status");
    // Activity, paged to the end; gate.json.
    gg.o.next_step();
    let mut after = 0u64;
    loop {
        let a = ctlv(&dh, "activity", json!({ "after": after }));
        let lines = a["result"]["lines"].as_array().cloned().unwrap_or_default();
        for l in &lines {
            gg.o.cell(&format!("activity:{}", l["seq"]), l.clone());
        }
        let more = a["result"]["more"] == true;
        after = a["result"]["next"].as_u64().unwrap_or(after);
        if !more || lines.is_empty() {
            gg.o.cell("activity_tail", json!({"last": a["result"]["last"], "dropped": a["result"]["dropped"], "more": a["result"]["more"]}));
            break;
        }
    }
    let gf = gate_file(&dh);
    gg.o.cell("gate_final", gf);
    drop(mcp);
    let n = gg.o.n;
    let mstderr = fs::read_to_string(gg.run.root.join("mcp.stderr")).unwrap_or_default();
    let dstderr = gg.run.all_stderr();
    let ldir = std::env::var("QGB_LOGS").unwrap();
    fs::write(format!("{ldir}/daemons.stderr"), dstderr).unwrap();
    fs::write(format!("{ldir}/mcp.stderr"), mstderr).unwrap();
    run.finish(&[]);
    n
}

/// Addendum 1's pair in a block of its own: a `PreToolUse` without `tool_use_id`, then a read with no call.
fn block_z(seed: u64, head: bool, out: fs::File) -> usize {
    let mut run = Run::new("qgb_z");
    let args = run.gate_args();
    let h = run.daemon("h", args);
    let g = run.daemon("g", vec![]);
    run.pair(h, g);
    let (dh, ws) = (run.dir(h), run.ws.clone());
    let kh = run.ctl(h, "status", json!({}))["result"]["key_id"].clone();
    let kg = run.ctl(g, "status", json!({}))["result"]["key_id"].clone();
    let mut r = Rng(seed ^ 0x2a2a);
    let mut o = Out { f: out, n: 0, step: 9000, head };
    o.cell("meta", json!({"key_h": kh, "key_g": kg, "root": run.root.display().to_string()}));
    let m = format!("QGB-{}", r.hex(6));
    assert_eq!(run.ctl(g, "send", json!({"kind": "request", "text": m}))["ok"], true);
    let dh2 = dh.clone();
    wait_until("z delivered", Duration::from_secs(30), || {
        ctl(&dh2, "status", json!({})).map(|v| v["result"]["session"]["unread"] == 1).unwrap_or(false)
    });
    let sz = r.session();
    for mode in [Some("default"), None] {
        let ez = event(&mut r, &sz, &ws, mode, INBOX_READ, json!({}), None, false);
        o.cell(&format!("Z:event_without_id:{}", mode.unwrap_or("absent")), hook_cell(&hook(&dh, &ez)));
    }
    o.cell("Z:session", json!(sz));
    let v = ctlv(&dh, "inbox_read", json!({}));
    o.cell("Z:read_without_call", v);
    o.cell("Z:gate", gate_file(&dh));
    let s = ctlv(&dh, "status", json!({}));
    o.cell("Z:status", json!({"session": s["result"]["session"]}));
    let n = o.n;
    let ldir = std::env::var("QGB_LOGS").unwrap();
    fs::write(format!("{ldir}/z_daemons.stderr"), run.all_stderr()).unwrap();
    run.finish(&[]);
    n
}

/// A3: M1, no `--gate`.
fn block_m1(seed: u64, head: bool, out: fs::File) -> usize {
    let mut run = Run::new("qgb_m1");
    let a = run.daemon("a", vec![]);
    let b = run.daemon("b", vec![]);
    run.pair(a, b);
    let da = run.dir(a);
    let ka = run.ctl(a, "status", json!({}))["result"]["key_id"].clone();
    let kb = run.ctl(b, "status", json!({}))["result"]["key_id"].clone();
    let mut r = Rng(seed ^ 0x5151);
    let mut o = Out { f: out, n: 0, step: 5000, head };
    o.cell("meta", json!({"key_h": ka, "key_g": kb, "root": run.root.display().to_string()}));
    let mut mcp = Mcp::start(&run, &da);
    let x = r.tuid();
    // (shape name, cmd, args, a W-2 shape?)
    let mut shapes: Vec<(&str, &str, Option<Value>, bool)> = vec![
        ("read_no_args", "inbox_read", None, false),
        ("read_empty", "inbox_read", Some(json!({})), false),
        ("read_null_args", "inbox_read", Some(Value::Null), false),
        ("read_call_id", "inbox_read", Some(json!({"call_id": x})), true),
        ("read_call_id_null", "inbox_read", Some(json!({"call_id": null})), true),
        ("read_call_id_empty", "inbox_read", Some(json!({"call_id": ""})), true),
        ("read_call_id_10000", "inbox_read", Some(json!({"call_id": "z".repeat(10_000)})), true),
        ("read_call_id_number", "inbox_read", Some(json!({"call_id": 5})), false),
        ("read_call_id_object", "inbox_read", Some(json!({"call_id": {}})), false),
        ("read_call_id_array", "inbox_read", Some(json!({"call_id": []})), false),
        ("read_extra_key", "inbox_read", Some(json!({"call_id": x, "y": 1})), false),
        ("read_args_array", "inbox_read", Some(json!([])), false),
        ("read_args_string", "inbox_read", Some(json!("x")), false),
        ("read_other_key", "inbox_read", Some(json!({"a": 1})), false),
        ("read_args_array_id", "inbox_read", Some(json!([x])), false),
        ("wait_args_array", "wait", Some(json!([1])), false),
        ("read_args_array_x", "inbox_read", Some(json!(["x"])), false),
        ("read_args_number", "inbox_read", Some(json!(5)), false),
        ("read_args_true", "inbox_read", Some(json!(true)), false),
        ("wait_args_array_x", "wait", Some(json!([1, "x"])), false),
        ("wait_args_array_null", "wait", Some(json!([1, null])), false),
        ("wait_args_string", "wait", Some(json!("x")), false),
        ("wait_args_number", "wait", Some(json!(1)), false),
        ("wait_plain", "wait", Some(json!({"timeout_s": 1})), false),
        ("wait_call_id", "wait", Some(json!({"timeout_s": 1, "call_id": x})), true),
        ("wait_call_id_null", "wait", Some(json!({"timeout_s": 1, "call_id": null})), true),
        ("wait_call_id_empty", "wait", Some(json!({"timeout_s": 1, "call_id": ""})), true),
        ("wait_call_id_number", "wait", Some(json!({"timeout_s": 1, "call_id": 5})), false),
        ("wait_call_id_array", "wait", Some(json!({"timeout_s": 1, "call_id": [1]})), false),
    ];
    r.shuffle(&mut shapes);
    for (name, cmd, args, w2) in shapes {
        o.next_step();
        // A message for the read to see (chat or request).
        let m = format!("QGB-{}", r.hex(6));
        assert_eq!(run.ctl(b, "send", json!({"kind": "chat", "text": m}))["ok"], true);
        let da2 = da.clone();
        wait_until("m1 delivered", Duration::from_secs(30), || {
            ctl(&da2, "status", json!({})).map(|v| v["result"]["session"]["unread"].as_u64().unwrap_or(0) >= 1).unwrap_or(false)
        });
        let line = match &args {
            None => json!({"v": 1, "id": 7, "cmd": cmd}).to_string(),
            Some(a) => json!({"v": 1, "id": 7, "cmd": cmd, "args": a}).to_string(),
        };
        let v = ctl_raw(&da, &line);
        if w2 {
            if head {
                o.cell(&format!("W2H:{name}"), v.clone());
            } else {
                o.cell(&format!("B:{name}:shape"), v.clone());
                let plain = if cmd == "wait" { json!({"timeout_s": 1}) } else { json!({}) };
                let v2 = ctlv(&da, cmd, plain);
                o.cell(&format!("W2B:{name}"), v2.clone());
                if let Some(ak) = v2["result"]["ack"].as_u64().filter(|a| *a > 0) {
                    let va = ctlv(&da, "inbox_ack", json!({ "upto": ak }));
                    o.cell(&format!("{name}:ack"), va);
                }
                continue;
            }
        } else {
            o.cell(name, v.clone());
        }
        if let Some(ak) = v["result"]["ack"].as_u64().filter(|a| *a > 0) {
            let va = ctlv(&da, "inbox_ack", json!({ "upto": ak }));
            o.cell(&format!("{name}:ack"), va);
        }
    }
    // M1 through coagent-mcp with _meta shapes (head forwards call_id; M1 ignores it).
    let k = "claudecode/toolUseId";
    for (j, meta) in [None, Some(json!({k: x})), Some(json!({k: ""})), Some(json!({k: 5})), Some(json!("s"))].into_iter().enumerate() {
        o.next_step();
        let m = format!("QGB-{}", r.hex(6));
        assert_eq!(run.ctl(b, "send", json!({"kind": "chat", "text": m}))["ok"], true);
        let da2 = da.clone();
        wait_until("m1 delivered", Duration::from_secs(30), || {
            ctl(&da2, "status", json!({})).map(|v| v["result"]["session"]["unread"].as_u64().unwrap_or(0) >= 1).unwrap_or(false)
        });
        for tool in ["inbox_read", "wait"] {
            let mut p = json!({"name": tool, "arguments": if tool == "wait" { json!({"timeout_s": 1}) } else { json!({}) }});
            if let Some(mm) = &meta {
                p["_meta"] = mm.clone();
            }
            let v = mcp.call_params(p);
            o.cell(&format!("mcp{j}:{tool}"), v);
            std::thread::sleep(Duration::from_millis(300));
        }
    }
    let s = ctlv(&da, "status", json!({}));
    o.cell("m1_status", json!({"gate": s["result"]["gate"], "session": s["result"]["session"]}));
    drop(mcp);
    let n = o.n;
    let ldir = std::env::var("QGB_LOGS").unwrap();
    fs::write(format!("{ldir}/m1_daemons.stderr"), run.all_stderr()).unwrap();
    fs::write(format!("{ldir}/m1_mcp.stderr"), fs::read_to_string(run.root.join("mcp.stderr")).unwrap_or_default()).unwrap();
    run.finish(&[]);
    n
}

/// The TTL, with an in-process host (`GateConfig::witness_ttl` is a `DaemonConfig` field only).
fn block_ttl(seed: u64, head: bool, out: fs::File) -> usize {
    use coagent_daemon::gate::GateConfig;
    let mut run = Run::new("qgb_ttl");
    let g = run.daemon("g", vec![]);
    let dh = run.root.join("h");
    let (stop_tx, stop_rx) = tokio::sync::watch::channel(false);
    let mut cfg = coagent_daemon::DaemonConfig::new(dh.clone(), bin("coagentd"), bin("coagent"));
    cfg.stop = Some(stop_rx);
    cfg.idle_exit = Duration::from_secs(300);
    let mut gc = GateConfig::new(vec![run.ws.clone()], run.home.clone());
    gc.exclusions = vec!["<ws>/secret/**".into()];
    gc.witness_ttl = Duration::from_secs(3);
    cfg.gate = Some(gc);
    let th = std::thread::spawn(move || {
        tokio::runtime::Builder::new_multi_thread()
            .worker_threads(2)
            .enable_all()
            .build()
            .unwrap()
            .block_on(coagent_daemon::run(cfg))
    });
    wait_until("in-process host", Duration::from_secs(15), || {
        ctl(&dh, "status", json!({})).map(|v| v["ok"] == true).unwrap_or(false)
    });
    let inv = ctl(&dh, "invite", json!({})).unwrap();
    let line = inv["result"]["line"].as_str().unwrap().to_string();
    assert_eq!(run.ctl(g, "join", json!({ "blob": line }))["ok"], true);
    let dg = run.dir(g);
    wait_until("both connected", Duration::from_secs(60), || {
        [&dh, &dg].iter().all(|d| ctl(d, "status", json!({})).map(|v| v["result"]["session"]["connected"] == true).unwrap_or(false))
    });
    let kh = ctl(&dh, "status", json!({})).unwrap()["result"]["key_id"].clone();
    let kg = run.ctl(g, "status", json!({}))["result"]["key_id"].clone();
    let mut r = Rng(seed ^ 0x7777);
    let mut o = Out { f: out, n: 0, step: 8000, head };
    o.cell("meta", json!({"key_h": kh, "key_g": kg, "root": run.root.display().to_string()}));
    let ws = run.ws.clone();
    let send = |run: &mut Run, r: &mut Rng| {
        let m = format!("QGB-{}", r.hex(6));
        assert_eq!(run.ctl(g, "send", json!({"kind": "chat", "text": m}))["ok"], true);
        let dh2 = dh.clone();
        wait_until("ttl delivered", Duration::from_secs(30), || {
            ctl(&dh2, "status", json!({})).map(|v| v["result"]["session"]["unread"].as_u64().unwrap_or(0) >= 1).unwrap_or(false)
        });
    };
    send(&mut run, &mut r);
    let s = r.session();
    // (1) read 2 s after the event (inside the 3 s TTL): released.
    for (j, wait_ms, tool) in [(1, 2000u64, "inbox_read"), (2, 4000, "inbox_read"), (3, 2000, "wait"), (4, 4000, "wait")] {
        o.next_step();
        let c = r.tuid();
        let cc = if tool == "wait" { WAIT } else { INBOX_READ };
        let e = event(&mut r, &s, &ws, Some("default"), cc, json!({}), Some(json!(c.clone())), false);
        let ho = hook(&dh, &e);
        o.cell(&format!("ttl{j}:ev"), hook_cell(&ho));
        std::thread::sleep(Duration::from_millis(wait_ms));
        let a = match (tool, head) {
            ("wait", true) => json!({"timeout_s": 1, "call_id": c}),
            ("wait", false) => json!({"timeout_s": 1}),
            (_, true) => json!({ "call_id": c }),
            (_, false) => json!({}),
        };
        let v = ctlv(&dh, tool, a.clone());
        o.cell(&format!("ttl{j}:read_after_{wait_ms}ms"), v.clone());
        if let Some(ak) = v["result"]["ack"].as_u64().filter(|a| *a > 0) {
            o.cell(&format!("ttl{j}:ack"), ctlv(&dh, "inbox_ack", json!({ "upto": ak })));
            send(&mut run, &mut r);
        }
        // The expired slot is cleared: the same named read again.
        let v = ctlv(&dh, tool, a);
        o.cell(&format!("ttl{j}:read_again"), v);
    }
    o.cell("ttl_gate", gate_file(&dh));
    stop_tx.send(true).unwrap();
    th.join().unwrap().unwrap();
    let n = o.n;
    let ldir = std::env::var("QGB_LOGS").unwrap();
    fs::write(format!("{ldir}/ttl_guest.stderr"), run.all_stderr()).unwrap();
    run.finish(&[]);
    n
}

#[test]
fn qgb_differential() {
    let seed: u64 = std::env::var("QGB_SEED").unwrap().parse().unwrap();
    let side = std::env::var("QGB_SIDE").unwrap();
    assert!(side == "base" || side == "head");
    let head = side == "head";
    let outp = std::env::var("QGB_OUT").unwrap();
    let only = std::env::var("QGB_BLOCKS").unwrap_or_else(|_| "gated,m1,z,ttl".into());
    let mut total = 0;
    if only.contains("gated") {
        total += block_gated(seed, head, fs::File::create(format!("{outp}.gated")).unwrap());
    }
    if only.contains("m1") {
        total += block_m1(seed, head, fs::File::create(format!("{outp}.m1")).unwrap());
    }
    if only.contains("z") {
        total += block_z(seed, head, fs::File::create(format!("{outp}.z")).unwrap());
    }
    if only.contains("ttl") {
        total += block_ttl(seed, head, fs::File::create(format!("{outp}.ttl")).unwrap());
    }
    eprintln!("qgb: seed {seed} side {side}: {total} cells");
}
