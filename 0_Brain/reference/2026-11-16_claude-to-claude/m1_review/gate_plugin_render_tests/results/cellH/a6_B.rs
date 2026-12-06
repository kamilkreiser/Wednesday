//! The client's command list is closed (RULING 4; the coordinator's point 8 added the verify
//! pair, so the brief's "six" are eight): exactly these wire names, each once, all in the one
//! mapping; none of the refused names anywhere in the app's sources or page, in any quote style
//! or letter case; the page invokes only the eight app commands; no free command string; the app
//! starts no program and makes no folder.
//! Red controls inside: a seventh-kind arm `"send"` in the mapping, and a page that slips
//! `cmd:"send"` into an invoke, must each fail.
mod as_scan;
use as_scan::*;

const WIRE: [&str; 8] = [
    "status",
    "invite",
    "join",
    "end",
    "activity",
    "audit_seal",
    "verify_start",
    "verify_confirm",
];
const REFUSED: [&str; 6] = [
    "send",
    "inbox_read",
    "inbox_ack",
    "wait",
    "gate",
    "shutdown",
];
const APP_COMMANDS: [&str; 8] = [
    "cmd_status",
    "cmd_invite",
    "cmd_join",
    "cmd_end",
    "cmd_activity",
    "cmd_audit_seal",
    "cmd_verify_start",
    "cmd_verify_confirm",
];
const CLIENT: &str = "src-tauri/src/client.rs";

fn check(t: &Tree) -> Result<(), String> {
    let client = t.get(CLIENT).ok_or("no client.rs")?;
    let mapping = between(client, "fn wire(&self)", "fn timeout(&self)").ok_or("no mapping")?;
    // 1. Each wire name exactly once in the code of src/** (comments aside; the refused names in
    //    step 4 are checked in comments too, in any case), and that once is in the mapping.
    for w in WIRE {
        let all: usize = under(t, &["src-tauri/src/"])
            .map(|(_, s)| quoted_exact(&code_only(s), w))
            .sum();
        let here = quoted_exact(&code_only(mapping), w);
        if all != 1 || here != 1 {
            return Err(format!(
                "wire name {w:?}: {all} in src, {here} in the mapping (want 1 and 1)"
            ));
        }
    }
    // 2. The mapping has exactly eight arms, each naming a quoted wire command.
    let arms = mapping.matches("=> (\"").count() + mapping.matches("=> (\n").count();
    if arms != WIRE.len() {
        return Err(format!("the mapping has {arms} arms, want {}", WIRE.len()));
    }
    // 3. The request enum has exactly eight variants.
    let en = between(client, "pub enum Request {", "\n}\n").ok_or("no Request enum")?;
    let variants = en
        .lines()
        .filter(|l| {
            let s = l.strip_prefix("    ").unwrap_or("");
            s.starts_with(|c: char| c.is_ascii_uppercase())
        })
        .count();
    if variants != WIRE.len() {
        return Err(format!(
            "Request has {variants} variants, want {}",
            WIRE.len()
        ));
    }
    // 4. None of the refused names, anywhere in the sources or the page.
    for (p, s) in under(t, &["src-tauri/src/", "ui/"]) {
        for r in REFUSED {
            let n = quoted_count(s, r);
            if n > 0 {
                return Err(format!("{p}: refused name {r:?} quoted {n} time(s)"));
            }
        }
    }
    // 5. No free command string: the command is a `&'static str` from the mapping; no request is
    //    built from JSON in the app; no function takes a `cmd` argument.
    for (p, s) in under(t, &["src-tauri/src/"]) {
        let s = code_only(s);
        for bad in [
            "\"cmd\"",
            "json!({\"v\"",
            "cmd: String",
            "cmd: &str",
            "cmd: &'a str",
            "send_json_line",
        ] {
            if s.contains(bad) {
                return Err(format!("{p}: {bad:?}"));
            }
        }
    }
    if !client.contains("cmd: &'static str") {
        return Err("the line's cmd is not a &'static str".into());
    }
    // 6. The page invokes only the eight app commands, through the one `invoke` helper.
    for (p, s) in under(t, &["ui/"]) {
        if s.matches("__TAURI__").count() > usize::from(p == "ui/app.js") {
            return Err(format!("{p}: __TAURI__ used outside the one helper"));
        }
        for name in s
            .split("invoke(\"")
            .skip(1)
            .map(|x| x.split('"').next().unwrap_or(""))
        {
            if !APP_COMMANDS.contains(&name) {
                return Err(format!("{p}: invokes {name:?}"));
            }
        }
        for q in ["invoke('", "invoke(`", "invoke(name"] {
            if s.matches(q).count() > usize::from(q == "invoke(name") {
                return Err(format!(
                    "{p}: an invoke whose name is not a fixed double-quoted command ({q:?})"
                ));
            }
        }
    }
    // 7. The app starts no program (N7) and makes no folder (RULING 8).
    for (p, s) in under(t, &["src-tauri/src/"]) {
        for bad in [
            "std::process",
            "Command::new",
            "sidecar",
            "tauri_plugin_shell",
            "create_dir",
            "remove_",
        ] {
            if s.contains(bad) {
                return Err(format!("{p}: {bad:?}"));
            }
        }
    }
    Ok(())
}

#[test]
fn as_client_has_six_commands() {
    let t = tree();
    check(&t).unwrap();

    // Red control 1: a ninth arm `"send"` in the mapping (and its variant).
    let m = mutate(&t, CLIENT, |s| {
        s.replace(
            "            Request::Status => (\"status\", None),",
            "            Request::Status => (\"status\", None),\n            Request::Send => (\"send\", None),",
        )
        .replace("pub enum Request {\n", "pub enum Request {\n    Send,\n")
    });
    let e = check(&m).expect_err("RED CONTROL 1 (send arm) did not fire");
    println!("red control 1 fired: {e}");

    // Red control 2: the page slips a refused command into an invoke's arguments.
    let m = mutate(&t, "ui/app.js", |s| {
        s.replace(
            "const ended = await invoke(\"cmd_end\");",
            "const ended = await invoke(\"cmd_end\", {cmd:\"send\", text: \"x\"});",
        )
    });
    let e = check(&m).expect_err("RED CONTROL 2 (page cmd:send) did not fire");
    println!("red control 2 fired: {e}");

    // Red control 3: the page invokes a command that is not one of the eight.
    let m = mutate(&t, "ui/app.js", |s| {
        s.replace("invoke(\"cmd_end\")", "invoke(\"cmd_raw\")")
    });
    let e = check(&m).expect_err("RED CONTROL 3 (unknown app command) did not fire");
    println!("red control 3 fired: {e}");
}
