//! The client's command list is closed (RULING 4; the coordinator's point 8 added the verify
//! pair, and lane SERVICES the stop request, so the brief's "six" are nine): exactly these wire
//! names, each once, all in the one mapping; none of the refused names anywhere in the app's
//! sources or page, in any quote style or letter case, and the page never names the stop request;
//! the stop request is written only in `client.rs` and under `src-tauri/src/service/`; the page
//! invokes only the app commands; no free command string; the app starts no program and makes no
//! folder (lane PLUGIN-RENDER: but for the add-on renderer under `src-tauri/src/plugin/`, which makes and removes its own folders; red controls 4 to 8 below. Lane SERVICES: and for `src-tauri/src/service/`, which starts and stops CoAgent's programs, makes its own folders and removes only its own files; red controls 9 to 15).
//! Red controls inside: a seventh-kind arm `"send"` in the mapping, and a page that slips
//! `cmd:"send"` into an invoke, must each fail.
mod as_scan;
use as_scan::*;

const WIRE: [&str; 9] = [
    "status",
    "invite",
    "join",
    "end",
    "activity",
    "audit_seal",
    "verify_start",
    "verify_confirm",
    "shutdown",
];
const REFUSED: [&str; 5] = ["send", "inbox_read", "inbox_ack", "wait", "gate"];
const APP_COMMANDS: [&str; 10] = [
    "cmd_status",
    "cmd_invite",
    "cmd_join",
    "cmd_end",
    "cmd_activity",
    "cmd_audit_seal",
    "cmd_verify_start",
    "cmd_verify_confirm",
    "cmd_session_start",
    "cmd_login_item",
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
    // 2. The mapping has exactly nine arms, each naming a quoted wire command.
    let arms = mapping.matches("=> (\"").count() + mapping.matches("=> (\n").count();
    if arms != WIRE.len() {
        return Err(format!("the mapping has {arms} arms, want {}", WIRE.len()));
    }
    // 3. The request enum has exactly nine variants.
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
    // 4. None of the refused names, anywhere in the sources or the page; and the page never
    //    names the stop request (lane SERVICES), in any quote style or letter case.
    for (p, s) in under(t, &["src-tauri/src/", "ui/"]) {
        for r in REFUSED {
            let n = quoted_count(s, r);
            if n > 0 {
                return Err(format!("{p}: refused name {r:?} quoted {n} time(s)"));
            }
        }
    }
    for (p, s) in under(t, &["ui/"]) {
        let n = quoted_count(s, "shutdown");
        if n > 0 {
            return Err(format!("{p}: the page names the stop request {n} time(s)"));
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
    // 6. The page invokes only the app commands, through the one `invoke` helper.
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
    // 7. The app starts no program (N7) and makes no folder (RULING 8). Lane PLUGIN-RENDER
    //    (its RULING 8): files under `src-tauri/src/plugin/` may make and remove their own
    //    folders and files (`create_dir`, `remove_`); a whole-tree removal and every program
    //    start stay banned in every file. Lane SERVICES (its RULING 11): files under
    //    `src-tauri/src/service/` (the folder WITH its trailing slash) may start programs
    //    (`std::process`, `Command::new`) and make folders (`create_dir`), and remove only files
    //    (`remove_file`); any other removal, a whole-tree removal, `sidecar` and
    //    `tauri_plugin_shell` stay banned there.
    for (p, s) in under(t, &["src-tauri/src/"]) {
        let renderer = p.starts_with("src-tauri/src/plugin/");
        let service = p.starts_with("src-tauri/src/service/");
        if service && s.matches("remove_").count() != s.matches("remove_file").count() {
            return Err(format!("{p}: a removal other than remove_file"));
        }
        for bad in [
            "std::process",
            "Command::new",
            "sidecar",
            "tauri_plugin_shell",
            "remove_dir_all",
            "create_dir",
            "remove_",
        ] {
            if renderer && (bad == "create_dir" || bad == "remove_") {
                continue;
            }
            if service
                && matches!(
                    bad,
                    "std::process" | "Command::new" | "create_dir" | "remove_"
                )
            {
                continue;
            }
            if s.contains(bad) {
                return Err(format!("{p}: {bad:?}"));
            }
        }
    }
    // 8. The stop request is written only in client.rs (its variant and arm) and under
    //    `src-tauri/src/service/` (lane SERVICES, RULING 3): no app command sends it directly.
    for (p, s) in under(t, &["src-tauri/src/"]) {
        if s.contains("Request::Shutdown")
            && p != CLIENT
            && !p.starts_with("src-tauri/src/service/")
        {
            return Err(format!("{p}: names Request::Shutdown"));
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

    // Red control 4 (lane PLUGIN-RENDER): a folder made outside the renderer still fails.
    let m = mutate(&t, CLIENT, |s| {
        format!("{s}\nfn planted() {{ let _ = std::fs::create_dir(\"x\"); }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 4 (create_dir in client.rs) did not fire");
    println!("red control 4 fired: {e}");

    // Red control 5: a whole-tree removal inside the renderer fails.
    let m = mutate(&t, "src-tauri/src/plugin/mod.rs", |s| {
        format!("{s}\nfn planted() {{ let _ = std::fs::remove_dir_all(\"x\"); }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 5 (remove_dir_all in plugin/mod.rs) did not fire");
    println!("red control 5 fired: {e}");

    // Red control 6: a program start inside the renderer fails.
    let m = mutate(&t, "src-tauri/src/plugin/mod.rs", |s| {
        format!("{s}\nfn planted() {{ let _ = Command::new(\"x\"); }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 6 (Command::new in plugin/mod.rs) did not fire");
    println!("red control 6 fired: {e}");

    // Red controls 7 and 8 (ADDENDUM-1 A6): the exemption is the folder WITH its trailing slash,
    // so neither a sibling folder `src/plugins/` nor a file `src/plugin_x.rs` is exempt.
    for (n, path) in [
        (7, "src-tauri/src/plugins/x.rs"),
        (8, "src-tauri/src/plugin_x.rs"),
    ] {
        let mut m = t.clone();
        assert!(m
            .insert(
                path.into(),
                "fn planted() { let _ = std::fs::create_dir(\"x\"); }\n".into()
            )
            .is_none());
        let e = check(&m).expect_err("RED CONTROL 7/8 (a look-alike path) did not fire");
        println!("red control {n} fired: {e}");
    }

    // Red control 9 (lane SERVICES): an app command names the stop request.
    let m = mutate(&t, "src-tauri/src/commands.rs", |s| {
        format!("{s}\nfn planted() {{ let _ = Request::Shutdown; }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 9 (Request::Shutdown in commands.rs) did not fire");
    println!("red control 9 fired: {e}");

    // Red control 10: the page names the stop request.
    let m = mutate(&t, "ui/app.js", |s| {
        format!("{s}\nconst planted = \"shutdown\";\n")
    });
    let e = check(&m).expect_err("RED CONTROL 10 (shutdown in ui/app.js) did not fire");
    println!("red control 10 fired: {e}");

    // Red control 11: a second quoted wire name under service/.
    let m = mutate(&t, "src-tauri/src/service/mod.rs", |s| {
        format!("{s}\nfn planted() -> &'static str {{ \"shutdown\" }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 11 (a second shutdown under service/) did not fire");
    println!("red control 11 fired: {e}");

    // Red control 12: a folder removal under service/.
    let m = mutate(&t, "src-tauri/src/service/mod.rs", |s| {
        format!("{s}\nfn planted() {{ let _ = std::fs::remove_dir(\"x\"); }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 12 (remove_dir in service/mod.rs) did not fire");
    println!("red control 12 fired: {e}");

    // Red controls 13 and 14: look-alike paths of the service folder are not exempt.
    for (n, path) in [
        (13, "src-tauri/src/services/x.rs"),
        (14, "src-tauri/src/service_x.rs"),
    ] {
        let mut m = t.clone();
        assert!(m
            .insert(
                path.into(),
                "fn planted() { let _ = Command::new(\"x\"); }\n".into()
            )
            .is_none());
        let e = check(&m).expect_err("RED CONTROL 13/14 (a look-alike path) did not fire");
        println!("red control {n} fired: {e}");
    }

    // Red control 15: a folder made in tray.rs.
    let m = mutate(&t, "src-tauri/src/tray.rs", |s| {
        format!("{s}\nfn planted() {{ let _ = std::fs::create_dir(\"x\"); }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 15 (create_dir in tray.rs) did not fire");
    println!("red control 15 fired: {e}");

    // Red control 16 (ADDENDUM-2 A4): the status reply's field read by its QUOTED name, in a
    // comment under service/, is still caught (the code reads it through a typed field).
    let m = mutate(&t, "src-tauri/src/service/daemon.rs", |s| {
        format!("{s}\n// planted: r[\"gate\"] == \"on\"\n")
    });
    let e = check(&m).expect_err("RED CONTROL 16 (quoted refused name in service/) did not fire");
    println!("red control 16 fired: {e}");
}
