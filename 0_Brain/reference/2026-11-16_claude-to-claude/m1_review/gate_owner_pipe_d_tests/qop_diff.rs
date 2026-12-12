//! QA differential (scratch only): a daemon WITHOUT the owner flag, the same generated drive at two commits.
//! Uses `p1p_support` alone, so one file builds at the base and at the head. Writes one JSON record a line.
#![cfg(unix)]
mod p1p_support;
use p1p_support::*;
use serde_json::{json, Value};
use std::fs;
use std::io::{Read, Write};
use std::os::unix::net::UnixStream;
use std::path::Path;
use std::process::{Command, Stdio};
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Arc;
use std::time::Duration;

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() >> 33) as usize % n
    }
    fn hex(&mut self, bytes: usize) -> String {
        (0..bytes).map(|_| format!("{:02x}", self.next() >> 56)).collect()
    }
    fn uuid(&mut self) -> String {
        let h = self.hex(16);
        format!("{}-{}-{}-{}-{}", &h[..8], &h[8..12], &h[12..16], &h[16..20], &h[20..])
    }
}

/// One raw request line; the raw answer line (or what went wrong).
fn ask(dir: &Path, line: &str) -> String {
    let Ok(mut s) = UnixStream::connect(dir.join("ipc/daemon.sock")) else {
        return "<no connection>".into();
    };
    s.set_read_timeout(Some(Duration::from_secs(20))).unwrap();
    let _ = s.write_all(line.as_bytes());
    let _ = s.write_all(b"\n");
    let (mut out, mut b) = (vec![], [0u8; 1]);
    loop {
        match s.read(&mut b) {
            Ok(1) if b[0] != b'\n' => out.push(b[0]),
            Ok(1) => break,
            Ok(_) => {
                out.extend_from_slice(b"<end>");
                break;
            }
            Err(e) => {
                out.extend_from_slice(format!("<{:?}>", e.kind()).as_bytes());
                break;
            }
        }
    }
    String::from_utf8_lossy(&out).into_owned()
}

fn event(r: &mut Rng, ws: &Path, session: &str) -> Value {
    let paths = [
        ws.join("a.txt"), ws.join("sub/b.rs"), ws.join("secret/x.txt"), ws.join("../w/a.txt"), ws.join(".claude/settings.json"),
        ws.join("../home/y"), "/etc/hosts".into(), "relative.txt".into(),
    ];
    let p = paths[r.below(paths.len())].display().to_string();
    let (tool, input) = match r.below(12) {
        0 | 1 => ("Write", json!({"file_path": p, "content": "x"})),
        2 => ("Edit", json!({"file_path": p, "old_string": "a", "new_string": "b"})),
        3 => ("Read", json!({"file_path": p})),
        4 => ("Bash", json!({"command": format!("cat {p}"), "description": "d"})),
        5 => ("Bash", json!({"command": ["ls", "rm -rf x", "echo $(id)", "git push"][r.below(4)]})),
        6 => ("Glob", json!({"pattern": "**/*.rs", "path": p})),
        7 => ("WebFetch", json!({"url": "https://example.org/", "prompt": "q"})),
        8 => (INBOX_READ, json!({})),
        9 => (WAIT, json!({"timeout_s": 1})),
        10 => ("mcp__other__tool", json!({"a": 1})),
        _ => ("NoSuchTool", json!({"b": [1, 2]})),
    };
    let mut e = json!({
        "session_id": session, "transcript_path": ws.join(format!("{session}.jsonl")).display().to_string(),
        "cwd": ws.display().to_string(), "prompt_id": r.uuid(), "effort": {"level": "medium"},
        "hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": input,
    });
    match r.below(7) {
        0 => {}
        k => e["permission_mode"] = json!(["default", "default", "dontAsk", "bypassPermissions", "acceptEdits", "plan"][k - 1]),
    }
    match r.below(5) {
        0 => {}
        1 => e["tool_use_id"] = json!("t".repeat(300)),
        _ => e["tool_use_id"] = json!(format!("{}{}", "toolu_", r.hex(12))),
    }
    match r.below(16) {
        0 => e["hook_event_name"] = json!("PostToolUse"),
        1 => e["hook_event_name"] = json!("SessionStart"),
        2 => {
            e.as_object_mut().unwrap().remove("tool_name");
        }
        3 => {
            e = json!({"session_id": session, "cwd": ws.display().to_string(), "hook_event_name": "ConfigChange",
                "source": "project_settings", "file_path": ws.join(".claude/settings.json").display().to_string()})
        }
        _ => {}
    }
    e
}

#[test]
fn qop_diff() {
    let seed: u64 = std::env::var("QOP_SEED").unwrap().parse().unwrap();
    let mut out = fs::File::create(std::env::var("QOP_OUT").unwrap()).unwrap();
    let mut r = Rng(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) | 1);
    let run = Run::new("qop_diff");
    let mut put = |v: Value| writeln!(out, "{v}").unwrap();
    put(json!({"k": "run", "seed": seed, "root": run.root.display().to_string()}));
    for who in ["u", "g"] {
        let dir = run.root.join(who);
        let errf = run.root.join(format!("{who}.stderr"));
        let mut c = Command::new(bin("coagentd"));
        c.arg("--data-dir").arg(&dir).arg("--coagent").arg(bin("coagent")).args(["--idle-exit-secs", "300"]);
        if who == "g" {
            c.args(run.gate_args());
        }
        let mut child = c
            .stdin(Stdio::piped())
            .stdout(Stdio::piped())
            .stderr(fs::File::create(&errf).unwrap())
            .env_clear()
            .env("PATH", "/usr/bin:/bin")
            .env("HOME", &run.home)
            .env("TMPDIR", &run.tmp)
            .spawn()
            .unwrap();
        put(json!({"k": "start", "who": who, "pid": child.id()}));
        // Standard input: a valid-looking hello_ack, then random bytes until the pipe takes no more.
        let mut sin = child.stdin.take().unwrap();
        let body = json!({"v": 1, "seq": 1, "type": "hello_ack", "proto": 1, "boot_nonce": r.hex(16)}).to_string();
        let mut data = (body.len() as u32).to_be_bytes().to_vec();
        data.extend_from_slice(body.as_bytes());
        data.extend((0..300_000).map(|_| (r.next() >> 56) as u8));
        let n = Arc::new(AtomicUsize::new(0));
        let m = n.clone();
        std::thread::spawn(move || {
            for b in data.chunks(64) {
                if sin.write_all(b).is_err() {
                    return;
                }
                m.fetch_add(b.len(), Ordering::SeqCst);
            }
        });
        let mut so = child.stdout.take().unwrap();
        let reader = std::thread::spawn(move || {
            let mut b = vec![];
            let _ = so.read_to_end(&mut b);
            b
        });
        wait_until("ready", Duration::from_secs(15), || ask(&dir, r#"{"v":1,"id":1,"cmd":"status","args":{}}"#).contains("\"ok\":true"));
        let sessions: Vec<String> = (0..3).map(|_| r.uuid()).collect();
        let mut ipc = |line: String| {
            let a = ask(&dir, &line);
            put(json!({"k": "ipc", "who": who, "req": line, "res": a}));
        };
        for l in [
            r#"{"v":1,"id":2,"cmd":"status","args":{}}"#, r#"{"v":1,"id":3,"cmd":"status","args":{"x":1}}"#,
            r#"{"v":1,"id":4,"cmd":"inbox_read","args":{}}"#, r#"{"v":1,"id":5,"cmd":"wait","args":{"timeout_s":1}}"#,
            r#"{"v":1,"id":6,"cmd":"inbox_ack","args":{"upto":0}}"#, r#"{"v":1,"id":7,"cmd":"no_such","args":{}}"#,
            r#"{"v":2,"id":8,"cmd":"status","args":{}}"#, "not json", r#"{"v":1,"id":9,"cmd":"activity","args":{"after":0}}"#,
            r#"{"v":1,"id":10,"cmd":"send","args":{"kind":"chat","text":"t"}}"#, r#"{"v":1,"id":11,"cmd":"gate","args":{}}"#,
            r#"{"v":1,"id":12,"cmd":"verify_start","args":{}}"#, r#"{"v":1,"id":13,"cmd":"join","args":{"blob":"x"}}"#,
        ] {
            ipc(l.to_string());
        }
        for k in 0..(if who == "g" { 170 } else { 40 }) {
            let s = &sessions[r.below(3)];
            let e = event(&mut r, &run.ws, s);
            if r.below(4) == 0 {
                let a = ask(&dir, &json!({"v": 1, "id": 100 + k, "cmd": "gate", "args": {"event": e}}).to_string());
                put(json!({"k": "ipc", "who": who, "req": e, "res": a}));
            } else {
                let o = hook(&dir, &e);
                put(json!({"k": "hook", "who": who, "req": e, "out": o.stdout, "err": o.stderr, "code": o.code}));
            }
            if r.below(10) == 0 {
                let id = e["tool_use_id"].clone();
                let c = ["inbox_read", "wait"][r.below(2)];
                let mut args = if c == "wait" { json!({"timeout_s": 0}) } else { json!({}) };
                if id.is_string() {
                    args["call_id"] = id;
                }
                let l = json!({"v": 1, "id": 500 + k, "cmd": c, "args": args}).to_string();
                let a = ask(&dir, &l);
                put(json!({"k": "ipc", "who": who, "req": l, "res": a}));
            }
        }
        for raw in [&b"not json"[..], b"", b"{}", b"[]", &[0xff, 0xfe, 0x00], &vec![b' '; 1024 * 1024 + 10][..]] {
            let o = hook_raw(&dir, raw);
            put(json!({"k": "hook_raw", "who": who, "len": raw.len(), "out": o.stdout, "err": o.stderr, "code": o.code}));
        }
        std::thread::sleep(Duration::from_secs(3));
        for l in [r#"{"v":1,"id":20,"cmd":"activity","args":{"after":0}}"#, r#"{"v":1,"id":21,"cmd":"end","args":{}}"#, r#"{"v":1,"id":22,"cmd":"status","args":{}}"#, r#"{"v":1,"id":23,"cmd":"shutdown","args":{"x":1}}"#] {
            let a = ask(&dir, l);
            put(json!({"k": "ipc", "who": who, "req": l, "res": a}));
        }
        put(json!({"k": "stdin_taken", "who": who, "bytes": n.load(Ordering::SeqCst)}));
        let a = ask(&dir, r#"{"v":1,"id":24,"cmd":"shutdown","args":{}}"#);
        put(json!({"k": "ipc", "who": who, "req": "shutdown", "res": a}));
        let code = child.wait().unwrap().code();
        let bytes = reader.join().unwrap();
        put(json!({"k": "exit", "who": who, "code": code, "stdout": bytes}));
        for l in String::from_utf8_lossy(&fs::read(&errf).unwrap()).lines() {
            put(json!({"k": "stderr", "who": who, "line": l}));
        }
        let left: Vec<String> = fs::read_dir(dir.join("ipc")).unwrap().map(|e| e.unwrap().file_name().to_string_lossy().into_owned()).collect();
        put(json!({"k": "ipc folder after", "who": who, "names": left}));
    }
}
