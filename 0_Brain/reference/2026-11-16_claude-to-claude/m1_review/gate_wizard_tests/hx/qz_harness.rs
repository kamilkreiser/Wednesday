//! QA-WIZARD harness (check seat, not the lane's). Rows (S), (C) and the (G) matcher attack.
//! Every home is under $QZ_HM (inside Q). Only functions that take their environment and folders
//! as arguments are called; never at_start, run, last, setup::state or a cmd_*.
#![cfg(unix)]

use std::ffi::OsString;
use std::fs;
use std::os::unix::ffi::OsStringExt;
use std::os::unix::fs::{MetadataExt, PermissionsExt};
use std::path::{Path, PathBuf};
use std::sync::mpsc;
use std::time::{Duration, Instant, SystemTime, UNIX_EPOCH};

use coagent_app::client::ClientError;
use coagent_app::plugin::{PluginPaths, Refusal};
use coagent_app::settings;
use coagent_app::setup::addon::{self, AddonView, Why};
use coagent_app::setup::folders;
use serde_json::{json, Value};

const SUPPORT: &str = "Library/Application Support";

fn hm() -> PathBuf {
    PathBuf::from(std::env::var_os("QZ_HM").expect("QZ_HM"))
}

fn now() -> SystemTime {
    UNIX_EPOCH + Duration::from_secs(1_796_601_723)
}

/// Every path under `dir`, links not followed: (relative, type, mode). No contents.
fn listing(dir: &Path) -> Vec<String> {
    fn walk(base: &Path, d: &Path, out: &mut Vec<String>) {
        let Ok(rd) = fs::read_dir(d) else {
            out.push(format!("{} <unreadable>", d.strip_prefix(base).unwrap().display()));
            return;
        };
        let mut v: Vec<PathBuf> = rd.map(|e| e.unwrap().path()).collect();
        v.sort();
        for p in v {
            let m = fs::symlink_metadata(&p).unwrap();
            let ft = m.file_type();
            let t = if ft.is_symlink() {
                "link"
            } else if ft.is_dir() {
                "dir"
            } else if ft.is_file() {
                "file"
            } else {
                "other"
            };
            let rel = p.strip_prefix(base).unwrap().display().to_string();
            out.push(format!("{rel} {t} {:o} ino{} sz{}", m.mode() & 0o7777, m.ino(), m.len()));
            if t == "dir" {
                walk(base, &p, out);
            }
        }
    }
    let mut out = vec![];
    walk(dir, dir, &mut out);
    out
}

fn diff(a: &[String], b: &[String]) -> Vec<String> {
    let mut d = vec![];
    for x in a {
        if !b.contains(x) {
            d.push(format!("- {x}"));
        }
    }
    for x in b {
        if !a.contains(x) {
            d.push(format!("+ {x}"));
        }
    }
    d
}

fn stub_programs(dir: &Path) {
    fs::create_dir_all(dir).unwrap();
    for n in ["coagent-hook", "coagent-mcp"] {
        let p = dir.join(n);
        fs::write(&p, b"").unwrap();
        fs::set_permissions(&p, fs::Permissions::from_mode(0o755)).unwrap();
    }
}

struct H {
    home: PathBuf,
    bin: PathBuf,
}

fn home(name: &str) -> H {
    assert!(name.len() <= 11);
    let home = hm().join(name);
    fs::create_dir_all(home.join(SUPPORT)).unwrap();
    fs::create_dir_all(home.join(".claude")).unwrap();
    fs::write(home.join(".claude/settings.json"), b"{}").unwrap();
    let bin = hm().join(format!("{name}-b"));
    stub_programs(&bin);
    H { home, bin }
}

impl H {
    fn env(&self) -> impl Fn(&str) -> Option<OsString> + Send + Sync + 'static {
        let h = self.home.clone().into_os_string();
        let cfg = hm().join("cfg-none").into_os_string();
        move |k: &str| match k {
            "HOME" => Some(h.clone()),
            "CLAUDE_CONFIG_DIR" => Some(cfg.clone()),
            _ => None,
        }
    }
    fn coagent(&self) -> PathBuf {
        self.home.join(SUPPORT).join("CoAgent")
    }
}

/// One (S) row: run_with(AppStart, in_use=true) under a 10 s watchdog.
fn s_row(name: &str, prep: &dyn Fn(&H)) {
    let h = home(name);
    prep(&h);
    let before = listing(&hm());
    let env = h.env();
    let bin = h.bin.clone();
    let (tx, rx) = mpsc::channel();
    let t0 = Instant::now();
    std::thread::spawn(move || {
        let v = addon::run_with(&env, Ok(bin), Why::AppStart, true, now());
        let _ = tx.send(v);
    });
    match rx.recv_timeout(Duration::from_secs(10)) {
        Ok(v) => {
            let secs = t0.elapsed().as_secs_f64();
            let after = listing(&hm());
            println!("S-ROW {name}: {secs:.3} s; AddonView {v:?}");
            for l in listing(&h.home) {
                println!("S-ROW {name}:   after home: {l}");
            }
            let d = diff(&before, &after);
            println!("S-ROW {name}:   changes under hm ({}):", d.len());
            for l in d {
                println!("S-ROW {name}:     {l}");
            }
        }
        Err(_) => {
            println!("S-ROW {name}: BLOCKS (over 10 s); process killed");
            std::process::exit(3);
        }
    }
}

fn mkfifo(p: &Path) {
    let st = std::process::Command::new("/usr/bin/mkfifo").arg(p).status().unwrap();
    assert!(st.success());
}

#[test]
fn qz_s_rows() {
    // (a) CoAgent's folder absent.
    s_row("sa", &|_h| {});
    // (b) CoAgent's folder a link to a folder inside Q.
    s_row("sb", &|h| {
        let t = hm().join("sb-target");
        fs::create_dir_all(&t).unwrap();
        std::os::unix::fs::symlink(&t, h.coagent()).unwrap();
    });
    // (c) CoAgent's folder a regular file.
    s_row("sc", &|h| fs::write(h.coagent(), b"x").unwrap());
    // (d) CoAgent's folder of mode 0777.
    s_row("sd", &|h| {
        fs::create_dir(h.coagent()).unwrap();
        fs::set_permissions(h.coagent(), fs::Permissions::from_mode(0o777)).unwrap();
    });
    // (e) `plugin` a link (to a folder inside Q).
    s_row("se", &|h| {
        fs::create_dir(h.coagent()).unwrap();
        fs::set_permissions(h.coagent(), fs::Permissions::from_mode(0o700)).unwrap();
        let t = hm().join("se-target");
        fs::create_dir_all(&t).unwrap();
        std::os::unix::fs::symlink(&t, h.coagent().join("plugin")).unwrap();
    });
    // (f) `plugin` a folder holding a named pipe in place of `.mcp.json` (the rest as written).
    s_row("sf", &|h| {
        let v = addon::run_with(&h.env(), Ok(h.bin.clone()), Why::AppStart, true, now());
        assert!(v.installed, "{v:?}");
        let mcp = h.coagent().join("plugin/.mcp.json");
        fs::rename(&mcp, hm().join("sf-mcp-was")).unwrap();
        mkfifo(&mcp);
    });
    // (g) `plugin` a folder of mode 000 (holding the add-on as written).
    s_row("sg", &|h| {
        let v = addon::run_with(&h.env(), Ok(h.bin.clone()), Why::AppStart, true, now());
        assert!(v.installed, "{v:?}");
        fs::set_permissions(h.coagent().join("plugin"), fs::Permissions::from_mode(0o000)).unwrap();
    });
    // (h) a `.plugin-staging-*` folder present (no add-on yet).
    s_row("sh", &|h| {
        fs::create_dir(h.coagent()).unwrap();
        fs::set_permissions(h.coagent(), fs::Permissions::from_mode(0o700)).unwrap();
        fs::create_dir(h.coagent().join(".plugin-staging-0123456789abcdef")).unwrap();
    });
    // Restore (g)'s mode so the folder can be listed later (the check removes nothing).
    let g = hm().join("sg").join(SUPPORT).join("CoAgent/plugin");
    fs::set_permissions(&g, fs::Permissions::from_mode(0o700)).unwrap();
}

// ---------------------------------------------------------------- (C)

fn c_home(name: &str) -> (PathBuf, PathBuf, PathBuf) {
    let h = hm().join(name);
    fs::create_dir_all(h.join(SUPPORT)).unwrap();
    let c = h.join(SUPPORT).join("CoAgent");
    fs::DirBuilder::new().create(&c).unwrap();
    fs::set_permissions(&c, fs::Permissions::from_mode(0o700)).unwrap();
    let ws = h.join("work");
    fs::create_dir_all(&ws).unwrap();
    (h, c, ws)
}

fn c_save(name: &str, label: &str, c: &Path, h: &Path, ws: &str, ex: &str) {
    let before = listing(h);
    let mut n = 0;
    let r = folders::save(c, ws, ex, true, &mut || n += 1);
    let after = listing(h);
    let back = settings::read_on(c, true);
    println!("C-SAVE {name} [{label}] ws={ws:?} ex={ex:?}");
    println!("C-SAVE {name}   answer {r:?}; reloads {n}");
    for l in diff(&before, &after) {
        println!("C-SAVE {name}   change {l}");
    }
    println!("C-SAVE {name}   read back {back:?}");
}

#[test]
fn qz_c_which_picked() {
    let long = "w".repeat(10_000);
    for t in ["", "WORKSPACE", "Workspace", "workspace ", " workspace", "workspace\0", "..", "../workspace", "exclude\n", long.as_str(), "workspace", "exclude"] {
        let shown: String = if t.len() > 40 { format!("<{} bytes>", t.len()) } else { format!("{t:?}") };
        println!("C-WHICH {shown} -> {:?}", folders::which(t));
    }
    let bad = PathBuf::from(OsString::from_vec(vec![b'/', b'q', 0xfe, b'z']));
    println!("C-PICKED non-UTF-8 -> {:?}", folders::picked(Some(Ok(bad))));
    println!("C-PICKED not a path -> {:?}", folders::picked(Some(Err(()))));
    println!("C-PICKED cancelled -> {:?}", folders::picked(None));
    println!("C-PICKED relative text -> {:?}", folders::picked(Some(Ok(PathBuf::from("rel/x")))));
}

#[test]
fn qz_c_relative_and_save() {
    let mut k = 0;
    let mut next = |tag: &str| {
        k += 1;
        format!("c{k:02}{tag}")
    };
    // Work-folder rows (exclude empty).
    let rows_ws: Vec<(&str, Box<dyn Fn(&Path, &Path) -> String>)> = vec![
        ("ws is /", Box::new(|_h, _w| "/".into())),
        ("ws relative", Box::new(|_h, _w| "rel/work".into())),
        ("ws trailing /", Box::new(|_h, w| format!("{}/", w.display()))),
        ("ws with /./", Box::new(|_h, w| format!("{}/./x", w.display()))),
        ("ws with /../", Box::new(|_h, w| format!("{}/../work", w.display()))),
        ("ws doubled /", Box::new(|h, _w| format!("{}//work", h.display()))),
        ("ws glob chars", Box::new(|h, _w| format!("{}/wo*rk?", h.display()))),
        ("ws over-long", Box::new(|_h, _w| format!("/{}", "a".repeat(1100)))),
        ("ws = home", Box::new(|h, _w| h.display().to_string())),
        ("ws = CoAgent's folder", Box::new(|h, _w| format!("{}/{SUPPORT}/CoAgent", h.display()))),
        ("ws = home/.claude", Box::new(|h, _w| format!("{}/.claude", h.display()))),
        ("ws = /usr/bin (system)", Box::new(|_h, _w| "/usr/bin".into())),
        ("ws does not exist", Box::new(|h, _w| format!("{}/no-such-folder", h.display()))),
        ("ws good", Box::new(|_h, w| w.display().to_string())),
    ];
    for (label, f) in &rows_ws {
        let name = next("w");
        let (h, c, w) = c_home(&name);
        if label.contains(".claude") {
            fs::create_dir_all(h.join(".claude")).unwrap();
        }
        let ws = f(&h, &w);
        c_save(&name, label, &c, &h, &ws, "");
    }
    // Exclude rows (good work folder).
    let rows_ex: Vec<(&str, Box<dyn Fn(&Path) -> String>)> = vec![
        ("ex = ws", Box::new(|w| w.display().to_string())),
        ("ex = ws/", Box::new(|w| format!("{}/", w.display()))),
        ("ex = ws/.", Box::new(|w| format!("{}/.", w.display()))),
        ("ex outside", Box::new(|_w| "/private/tmp".into())),
        ("ex sibling prefix", Box::new(|w| format!("{}x/y", w.display()))),
        ("ex with ..", Box::new(|w| format!("{}/a/../b", w.display()))),
        ("ex a/.. (= ws)", Box::new(|w| format!("{}/a/..", w.display()))),
        ("ex up and out", Box::new(|w| format!("{}/../other", w.display()))),
        ("ex . and //", Box::new(|w| format!("{}/./a//b", w.display()))),
        ("ex trailing /", Box::new(|w| format!("{}/a/", w.display()))),
        ("ex through link", Box::new(|w| format!("{}/lnk/sub", w.display()))),
        ("ex nine deep", Box::new(|w| format!("{}/1/2/3/4/5/6/7/8/9", w.display()))),
        ("ex eight deep", Box::new(|w| format!("{}/1/2/3/4/5/6/7/8", w.display()))),
        ("ex shares a ws name", Box::new(|w| format!("{}/work", w.display()))),
        ("ex glob", Box::new(|w| format!("{}/a[1]", w.display()))),
        ("ex relative text", Box::new(|_w| "work/a".into())),
        ("ex good", Box::new(|w| format!("{}/sub/deeper", w.display()))),
    ];
    for (label, f) in &rows_ex {
        let name = next("e");
        let (h, c, w) = c_home(&name);
        if label.contains("link") {
            let out = h.join("outside");
            fs::create_dir_all(out.join("sub")).unwrap();
            std::os::unix::fs::symlink(&out, w.join("lnk")).unwrap();
        }
        let ex = f(&w);
        println!(
            "C-REL {name} [{label}] relative -> {:?}",
            folders::relative(&w.display().to_string(), &ex, true)
        );
        c_save(&name, label, &c, &h, &w.display().to_string(), &ex);
    }
    // Write rows.
    {
        let name = next("x");
        let (h, c, w) = c_home(&name);
        let real = h.join("realco");
        fs::rename(&c, &real).unwrap();
        std::os::unix::fs::symlink(&real, &c).unwrap();
        c_save(&name, "CoAgent folder a link", &c, &h, &w.display().to_string(), "");
    }
    {
        let name = next("x");
        let (h, c, w) = c_home(&name);
        fs::create_dir(c.join("settings.json")).unwrap();
        c_save(&name, "settings.json a folder", &c, &h, &w.display().to_string(), "");
    }
    {
        let name = next("x");
        let (h, c, w) = c_home(&name);
        c_save(&name, "good file", &c, &h, &w.display().to_string(), "");
        c_save(&name, "then refused save", &c, &h, "/a/b*", "");
    }
    {
        let name = next("x");
        let (h, c, w) = c_home(&name);
        fs::set_permissions(&c, fs::Permissions::from_mode(0o755)).unwrap();
        c_save(&name, "CoAgent folder 0755 (not group/other-writable)", &c, &h, &w.display().to_string(), "");
    }
    {
        let name = next("x");
        let (h, c, w) = c_home(&name);
        fs::set_permissions(&c, fs::Permissions::from_mode(0o777)).unwrap();
        c_save(&name, "CoAgent folder 0777", &c, &h, &w.display().to_string(), "");
    }
    {
        let name = next("x");
        let (h, c, w) = c_home(&name);
        fs::write(c.join("settings.json"), b"old").unwrap();
        fs::set_permissions(c.join("settings.json"), fs::Permissions::from_mode(0o644)).unwrap();
        c_save(&name, "over an existing 0644 file", &c, &h, &w.display().to_string(), "");
    }
}

#[test]
fn qz_c_in_use_from() {
    let rows: Vec<(&str, Result<Result<Value, ClientError>, String>)> = vec![
        ("{}", Ok(Ok(json!({})))),
        ("[]", Ok(Ok(json!([])))),
        ("null", Ok(Ok(Value::Null))),
        ("\"live\"", Ok(Ok(json!("live")))),
        ("42", Ok(Ok(json!(42)))),
        ("session {}", Ok(Ok(json!({"session": {}})))),
        ("session []", Ok(Ok(json!({"session": []})))),
        ("session ended \"false\"", Ok(Ok(json!({"session": {"ended": "false"}})))),
        ("session ended 0", Ok(Ok(json!({"session": {"ended": 0}})))),
        ("session ended null", Ok(Ok(json!({"session": {"ended": null}})))),
        ("session live, no other field", Ok(Ok(json!({"session": {"ended": false}})))),
        ("Session (other case) live", Ok(Ok(json!({"Session": {"ended": false}})))),
        ("pairing WAITING", Ok(Ok(json!({"session": null, "pairing": {"state": "WAITING"}})))),
        ("pairing state 1", Ok(Ok(json!({"pairing": {"state": 1}})))),
        ("ended + invitation waiting", Ok(Ok(json!({"session": {"ended": true, "connected": false}, "pairing": {"state": "waiting"}})))),
        ("error object", Ok(Ok(json!({"error": "busy"})))),
        ("NotRunning", Ok(Err(ClientError::NotRunning))),
        ("NoAnswer", Ok(Err(ClientError::NoAnswer))),
        ("Unreadable", Ok(Err(ClientError::Unreadable))),
        ("NoDataDir", Ok(Err(ClientError::NoDataDir))),
        ("NoName", Ok(Err(ClientError::NoName))),
        ("Refused", Ok(Err(ClientError::Refused("x".into())))),
        ("service Err", Err("not ours".into())),
    ];
    for (label, r) in rows {
        let ans = addon::in_use_from(r);
        let moves = matches!(ans, Ok(false));
        println!("C-INUSE [{label}] -> {ans:?}; Replace would move: {moves}");
    }
    // And through decide: an Ok(false) with a differing add-on moves it.
    let h = home("ci");
    let v = addon::run_with(&h.env(), Ok(h.bin.clone()), Why::AppStart, true, now());
    assert!(v.installed);
    let other = hm().join("ci-b2");
    stub_programs(&other);
    let in_use = addon::in_use_from(Ok(Ok(json!({"session": {}})))).unwrap();
    let before = listing(&h.home);
    let v: AddonView = addon::run_with(&h.env(), Ok(other), Why::OwnerAsked, in_use, now());
    println!("C-INUSE decide with session {{}} (in_use={in_use}) -> {v:?}");
    for l in diff(&before, &listing(&h.home)) {
        println!("C-INUSE   change {l}");
    }
    let _ = PluginPaths {
        data_dir: PathBuf::new(),
        plugin_dir: PathBuf::new(),
    };
    let _ = Refusal::NoHome;
}

// ---------------------------------------------------------------- (G) the lane's matcher, copied
// verbatim from tests/wz_dialog_unreachable.rs at H (fn calls, the check_page loop body).

fn calls(text: &str, name: &str) -> bool {
    let pat = format!("{name}(");
    text.match_indices(&pat).any(|(i, _)| {
        !text[..i]
            .chars()
            .next_back()
            .is_some_and(|c| c.is_ascii_alphanumeric() || c == '_' || c == '$')
    })
}

fn lane_check_page_one(s: &str) -> Result<(), String> {
    for name in ["alert", "confirm"] {
        if calls(s, name) {
            return Err(format!("calls {name}("));
        }
    }
    for t in ["plugin:", "__TAURI__.dialog"] {
        if s.contains(t) {
            return Err(format!("holds {t}"));
        }
    }
    Ok(())
}

#[test]
fn qz_g_matcher_attack() {
    let forms = [
        ("G1 bracket access", "window[\"confirm\"](\"x\");"),
        ("G2 space before paren", "confirm (\"x\");"),
        ("G3 comma call", "(0, alert)(\"x\");"),
        ("G4 concatenated command name", "window.__TAURI__.core.invoke(\"plug\" + \"in:dialog|open\", {});"),
        ("G5 escaped colon", "window.__TAURI_INTERNALS__.invoke(\"plugin\\x3adialog|open\", {});"),
        ("G6 bracket on __TAURI__", "window.__TAURI__[\"dialog\"].open();"),
        ("G7 newline before paren", "confirm\n(\"x\");"),
        ("control: plain confirm(", "confirm(\"x\");"),
        ("control: plugin:dialog|open", "window.__TAURI__.core.invoke(\"plugin:dialog|open\");"),
    ];
    let base = fs::read_to_string(
        PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../ui/setup.js"),
    )
    .unwrap();
    assert_eq!(lane_check_page_one(&base), Ok(()));
    for (label, f) in forms {
        let s = format!("{base}\n{f}\n");
        println!("G-FORM [{label}] {f:?} -> lane matcher: {:?}", lane_check_page_one(&s));
    }
}
