//! The page can reach the app only through the ten app commands (one per client request but the
//! stop request, plus lane SERVICES's `cmd_session_start` and `cmd_login_item`): the
//! one `tauri::generate_handler![…]` list holds exactly them, `commands.rs` defines exactly them,
//! and nothing else registers a handler. Red controls inside: a ninth entry `cmd_raw` in the list,
//! and a ninth `#[tauri::command]` in `commands.rs`, must each fail.
mod as_scan;
use as_scan::*;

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
const LIB: &str = "src-tauri/src/lib.rs";
const COMMANDS: &str = "src-tauri/src/commands.rs";

fn check(t: &Tree) -> Result<(), String> {
    // One handler registration in the whole app.
    for needle in ["generate_handler!", "invoke_handler("] {
        let n: usize = under(t, &["src-tauri/src/"])
            .map(|(_, s)| s.matches(needle).count())
            .sum();
        if n != 1 {
            return Err(format!("{needle} appears {n} times, want 1"));
        }
    }
    let lib = t.get(LIB).ok_or("no lib.rs")?;
    let list = between(lib, "generate_handler![", "]").ok_or("no handler list")?;
    let mut got: Vec<&str> = list
        .split(',')
        .map(|x| x.trim())
        .filter(|x| !x.is_empty())
        .map(|x| x.strip_prefix("commands::").unwrap_or(x))
        .collect();
    got.sort_unstable();
    let mut want = APP_COMMANDS.to_vec();
    want.sort_unstable();
    if got != want {
        return Err(format!("handler list {got:?}, want {want:?}"));
    }
    // commands.rs defines exactly these, each a #[tauri::command].
    let c = t.get(COMMANDS).ok_or("no commands.rs")?;
    let n_attr: usize = under(t, &["src-tauri/src/"])
        .map(|(_, s)| s.matches("#[tauri::command]").count())
        .sum();
    if n_attr != APP_COMMANDS.len() || c.matches("#[tauri::command]").count() != APP_COMMANDS.len()
    {
        return Err(format!(
            "{n_attr} #[tauri::command] in src, want {} (all in commands.rs)",
            APP_COMMANDS.len()
        ));
    }
    for name in APP_COMMANDS {
        if !c.contains(&format!("pub async fn {name}(")) {
            return Err(format!("commands.rs does not define {name}"));
        }
    }
    // No app command takes a string that names a command or carries a raw request.
    for bad in [
        "cmd: String",
        "request: String",
        "line: String",
        "raw: String",
        "serde_json::Value)",
    ] {
        if c.contains(bad) {
            return Err(format!("commands.rs: {bad:?}"));
        }
    }
    Ok(())
}

#[test]
fn as_handler_list_is_closed() {
    let t = tree();
    check(&t).unwrap();

    let m = mutate(&t, LIB, |s| {
        s.replace(
            "commands::cmd_verify_confirm,",
            "commands::cmd_verify_confirm,\n            commands::cmd_raw,",
        )
    });
    let e = check(&m).expect_err("RED CONTROL 1 (ninth handler) did not fire");
    println!("red control 1 fired: {e}");

    let m = mutate(&t, COMMANDS, |s| {
        format!("{s}\n#[tauri::command]\npub async fn cmd_raw(client: State<'_, Client>, cmd: String) -> Result<(), String> {{ Ok(()) }}\n")
    });
    let e = check(&m).expect_err("RED CONTROL 2 (ninth command) did not fire");
    println!("red control 2 fired: {e}");
}
