//! QA-PLUGIN-RENDER harness (the independent check's own file; never committed). Calls the lane's
//! public API with the PROCESS environment set by the check's wrapper (HOME, CLAUDE_CONFIG_DIR,
//! COAGENT_APP_DATA_DIR), the way the install step will: `plugin::paths()` then
//! `plugin::render_into()`. Prints one line per result, prefixed `QA `, as JSON.
#![cfg(unix)]
use std::ffi::OsString;
use std::path::{Path, PathBuf};

use coagent_app::plugin::{self, launch, LaunchOptions, Os};
use serde_json::json;

fn var(k: &str) -> Option<String> {
    std::env::var(k).ok()
}

fn emit(v: serde_json::Value) {
    println!("QA {v}");
}

/// (F)/(C): one render through the process-environment entry points.
#[test]
fn qa_render() {
    let Some(bin) = var("QA_BIN") else {
        println!("qa_render: QA_BIN unset, nothing done");
        return;
    };
    let case = var("QA_CASE").unwrap_or_default();
    let p = match plugin::paths() {
        Ok(p) => p,
        Err(e) => {
            emit(json!({"case": case, "step": "paths", "refusal": format!("{e:?}"), "text": e.to_string()}));
            return;
        }
    };
    let r = plugin::render_into(Path::new(&bin), &p);
    let (res, refusal, text) = match &r {
        Ok(x) => (format!("{x:?}"), String::new(), String::new()),
        Err(e) => (String::from("Refused"), format!("{e:?}"), e.to_string()),
    };
    emit(json!({"case": case, "step": "render", "data_dir": p.data_dir.to_string_lossy(),
        "plugin_dir": p.plugin_dir.to_string_lossy(), "result": res, "refusal": refusal, "text": text}));
}

/// (F) fixtures in memory, (P) PC render, (L) launch lists and version table.
#[test]
fn qa_pure() {
    let Some(out) = var("QA_OUT") else {
        println!("qa_pure: QA_OUT unset, nothing done");
        return;
    };
    let out = PathBuf::from(out);
    // Fixtures re-rendered in memory with their own paths.
    let fx = PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("tests/fixtures/pr");
    for n in 1..=6 {
        let d = fx.join(format!("mac-{n}"));
        let args = std::fs::read_to_string(d.join("ARGS.txt")).unwrap();
        let l: Vec<&str> = args.lines().collect();
        let files = plugin::render_mac_bytes(l[0], l[1]);
        let mut rows = vec![];
        for (rel, bytes) in &files {
            let want = std::fs::read(d.join(rel)).unwrap();
            rows.push(json!({"file": rel, "equal": &want == bytes, "len": bytes.len()}));
        }
        // the fixture's own file set (beside ARGS.txt)
        let mut set = vec![];
        fn walk(b: &Path, x: &Path, set: &mut Vec<String>) {
            for e in std::fs::read_dir(x).unwrap() {
                let p = e.unwrap().path();
                if p.is_dir() { walk(b, &p, set) } else { set.push(p.strip_prefix(b).unwrap().to_string_lossy().into_owned()) }
            }
        }
        walk(&d, &d, &mut set);
        set.sort();
        emit(json!({"fixture": n, "files": rows, "fixture_set": set}));
    }
    // PC files in memory, written to QA_OUT/pc for the check to read (the check's own folder).
    let pc = plugin::render_pc_bytes("C:\\Qa\\bin", "C:\\Qa\\prof\\CoAgent\\data");
    for (rel, bytes) in &pc {
        let p = out.join("pc").join(rel);
        std::fs::create_dir_all(p.parent().unwrap()).unwrap();
        std::fs::write(&p, bytes).unwrap();
    }
    emit(json!({"pc_set": pc.iter().map(|(r, _)| *r).collect::<Vec<_>>()}));
    let mac = plugin::render_mac_bytes("/Qa/bin", "/Qa/data");
    for (rel, bytes) in &mac {
        let p = out.join("mac").join(rel);
        std::fs::create_dir_all(p.parent().unwrap()).unwrap();
        std::fs::write(&p, bytes).unwrap();
    }
    // Launch lists.
    let pd = Path::new("/Qa/plugin");
    let show = |v: Vec<OsString>| v.into_iter().map(|s| s.to_string_lossy().into_owned()).collect::<Vec<_>>();
    let on = LaunchOptions { pc_skip_permissions: true };
    let def = LaunchOptions::default();
    emit(json!({"launch": {
        "mac_default": show(plugin::launch_args(Os::Mac, pd, &def)),
        "pc_default": show(plugin::launch_args(Os::Windows, Path::new("C:\\Qa\\plugin"), &def)),
        "pc_on": show(plugin::launch_args(Os::Windows, Path::new("C:\\Qa\\plugin"), &on)),
        "mac_on": show(plugin::launch_args(Os::Mac, pd, &on)),
        "default_flag": def.pc_skip_permissions,
    }}));
    // Version table (22 strings, closed).
    let table = [
        "2.1.294 (Claude Code)", "2.1.295 (Claude Code)", "2.1.296 (Claude Code)", "2.1.300 (Claude Code)",
        "2.1.325 (Claude Code)", "2.1.330 (Claude Code)", "2.1.332 (Claude Code)", "2.1.333 (Claude Code)",
        "2.1.334 (Claude Code)", "2.1.337 (Claude Code)", "2.2.0 (Claude Code)", "3.0.0 (Claude Code)",
        "1.9.999 (Claude Code)", "2.1.333 (Claude Code)\n", " 2.1.333 (Claude Code)", "v2.1.333", "2.1",
        "2.1.333.1", "2.1.0333", "2.1.99999999999999999999", "\u{ff12}.1.333", "",
    ];
    for (i, t) in table.iter().enumerate() {
        let c = plugin::classify_version(t);
        emit(json!({"v": i + 1, "text": t, "class": format!("{c:?}"),
            "mac": format!("{:?}", launch::version_verdict(Os::Mac, c)),
            "pc": format!("{:?}", launch::version_verdict(Os::Windows, c))}));
    }
}

/// (N): gate::validate on the add-on and data folders of each home in QA_HOMES (one per line),
/// and the renderer's own lexical/forbidden checks on the same paths (no disk write: `check`).
#[test]
fn qa_validate() {
    let (Some(homes), Some(ws)) = (var("QA_HOMES"), var("QA_WS")) else {
        println!("qa_validate: QA_HOMES/QA_WS unset, nothing done");
        return;
    };
    let bin = var("QA_BIN").unwrap_or_default();
    for home in homes.lines().filter(|l| !l.is_empty()) {
        let h: OsString = home.into();
        let env = move |k: &str| if k == "HOME" { Some(h.clone()) } else { None };
        let p = plugin::paths_with(&env).unwrap();
        let mut cfg = coagent_daemon::gate::GateConfig::new(vec![PathBuf::from(&ws)], PathBuf::from(home));
        cfg.gate_dirs = vec![p.plugin_dir.clone(), p.data_dir.clone()];
        let v = coagent_daemon::gate::validate(&cfg);
        let r = plugin::check(Path::new(&bin), &p, &env);
        emit(json!({"home": home, "validate": format!("{v:?}"), "renderer_check": match &r { Ok(_) => "Ok".to_string(), Err(e) => format!("{e:?}") }}));
    }
}

/// (K): parent runs this binary 40 times as a child that renders c1-shaped homes, SIGKILLs it
/// after n*0.5 ms, then inspects. Child mode: QA_KILL_CHILD=1.
#[test]
fn qa_kill() {
    use std::os::unix::fs::PermissionsExt;
    if var("QA_KILL_CHILD").is_some() {
        let p = plugin::paths().unwrap();
        let _ = plugin::render_into(Path::new(&var("QA_BIN").unwrap()), &p);
        std::process::exit(0);
    }
    let (Some(root), Some(bin)) = (var("QA_KILL_ROOT"), var("QA_BIN")) else {
        println!("qa_kill: QA_KILL_ROOT/QA_BIN unset, nothing done");
        return;
    };
    let exe = std::env::current_exe().unwrap();
    for n in 0..40u32 {
        let home = PathBuf::from(&root).join(n.to_string());
        std::fs::create_dir_all(home.join("Library/Application Support")).unwrap();
        let mut child = std::process::Command::new(&exe)
            .args(["--exact", "qa_kill", "--test-threads=1", "--nocapture"])
            .env_clear()
            .env("PATH", "/usr/bin:/bin")
            .env("HOME", &home)
            .env("QA_KILL_CHILD", "1")
            .env("QA_BIN", &bin)
            .stdout(std::process::Stdio::null())
            .stderr(std::process::Stdio::null())
            .spawn()
            .unwrap();
        std::thread::sleep(std::time::Duration::from_micros(500 * n as u64));
        let _ = child.kill();
        let st = child.wait().unwrap();
        let app = home.join("Library/Application Support/CoAgent");
        let pd = app.join("plugin");
        let data = app.join("data");
        let want = plugin::render_mac_bytes(&bin, data.to_str().unwrap());
        let state = |pd: &Path| -> String {
            if std::fs::symlink_metadata(pd).is_err() {
                return "absent".into();
            }
            let mut ok = std::fs::metadata(pd).map(|m| m.permissions().mode() & 0o777 == 0o700).unwrap_or(false);
            let mut count = 0;
            for (rel, bytes) in &want {
                match std::fs::read(pd.join(rel)) {
                    Ok(b) if &b == bytes => {
                        count += 1;
                        ok &= std::fs::metadata(pd.join(rel)).unwrap().permissions().mode() & 0o777 == 0o600;
                    }
                    _ => ok = false,
                }
            }
            let entries = walkdir_count(pd);
            if ok && count == want.len() && entries == 6 { "complete".into() } else { format!("PARTIAL({count} files ok, {entries} entries)") }
        };
        let after_kill = state(&pd);
        let staging: Vec<String> = std::fs::read_dir(&app)
            .map(|rd| rd.filter_map(|e| e.ok()).map(|e| e.file_name().to_string_lossy().into_owned()).filter(|s| s.starts_with(".plugin-staging-")).collect())
            .unwrap_or_default();
        let h: OsString = home.clone().into();
        let env = move |k: &str| if k == "HOME" { Some(h.clone()) } else { None };
        let p = plugin::paths_with(&env).unwrap();
        let again = plugin::render_into_with(Path::new(&bin), &p, &env);
        let after_again = state(&pd);
        emit(json!({"kill": n, "delay_us": 500 * n, "child_status": format!("{st:?}"), "after_kill": after_kill,
            "staging_left": staging, "rerender": format!("{again:?}"), "after_rerender": after_again}));
    }
}

fn walkdir_count(d: &Path) -> usize {
    let mut n = 0;
    if let Ok(rd) = std::fs::read_dir(d) {
        for e in rd.flatten() {
            n += 1;
            let p = e.path();
            if std::fs::symlink_metadata(&p).map(|m| m.is_dir()).unwrap_or(false) {
                n += walkdir_count(&p);
            }
        }
    }
    n
}
