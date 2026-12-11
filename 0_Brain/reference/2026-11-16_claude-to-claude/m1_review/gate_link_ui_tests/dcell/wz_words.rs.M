//! The wizard's sentences (lane WIZARD, R6) held against the code they describe. No sentence
//! shown on the PC claims a check, a record or a protection; the PC line of limits L1 and L2 is
//! exact and is what the PC add-on's own manifest says. Red control inside: the claim scan fires
//! on the Mac manifest's description. Part 2: every fixed sentence the page shows is on the page
//! once, on its own side; the screen-1 sentence is the one `service::BETWEEN` picks; the End
//! confirm follows `Service::session_end`'s order; lane LAUNCH's pointers name these screens.

use std::path::Path;

use coagent_app::plugin::{self, checks, LaunchOptions, Os};
use coagent_app::setup::addon::{self, Button};
use coagent_app::setup::words::{self, Side};

/// Words that claim a check, a record or a protection (the PLUGIN-RENDER PC scan's list, with the
/// brief's "checked" and "protected").
const CLAIMS: [&str; 12] = [
    "checked",
    "protected",
    "protect",
    "gate",
    "goes through",
    "log",
    "audit",
    "monitor",
    "blocks",
    "only check",
    "checked by",
    "approve",
];

/// The claim word in `text`, if any. "log in" / "login" (start at login) are not a log.
fn claim_in(text: &str) -> Option<&'static str> {
    let lower = text
        .to_lowercase()
        .replace("log in", "")
        .replace("login", "");
    CLAIMS.iter().copied().find(|w| lower.contains(w))
}

/// The `description` of a rendered manifest.
fn description(files: &[(&'static str, Vec<u8>)]) -> String {
    let (_, bytes) = files
        .iter()
        .find(|(r, _)| *r == ".claude-plugin/plugin.json")
        .expect("a manifest");
    let v: serde_json::Value = serde_json::from_slice(bytes).unwrap();
    v["description"].as_str().unwrap().to_string()
}

/// L1 and L2 on the PC: the exact line, and the PC add-on's own manifest says the same.
#[test]
fn wz_words_pc_line_exact_and_matches_the_pc_addon() {
    assert_eq!(
        words::PC_NO_CHECK,
        "On this PC CoAgent does not check or record what Claude does."
    );
    let d = description(&plugin::render_pc_bytes("C:\\b", "C:\\d"));
    assert!(
        d.ends_with("CoAgent does not check or record what Claude does."),
        "the PC manifest says {d:?}"
    );
}

/// No sentence shown on the PC (side `Pc` or `Both`), nor any line screen 4 can show there,
/// claims a check, a record or a protection. Red control: the Mac manifest's description fires.
#[test]
fn wz_words_pc_side_claims_nothing() {
    let mut pc: Vec<(String, String)> = words::ALL
        .iter()
        .filter(|(_, side, _)| *side != Side::Mac)
        .map(|(n, _, t)| ((*n).to_string(), (*t).to_string()))
        .collect();
    pc.push((
        "addon_replaced".into(),
        words::addon_replaced("plugin.aside-x"),
    ));
    pc.push((
        "addon_aside_kept".into(),
        words::addon_aside_kept("plugin.aside-x"),
    ));
    pc.push(("addon_move_failed".into(), words::addon_move_failed("e")));
    pc.push((
        "addon_names_taken".into(),
        words::addon_names_taken("a", "b"),
    ));
    pc.push(("addon_staging_left 1".into(), words::addon_staging_left(1)));
    pc.push(("addon_staging_left 2".into(), words::addon_staging_left(2)));
    pc.push((
        "addon_not_asked".into(),
        words::addon_not_asked("CoAgent's program does not answer"),
    ));
    pc.push((
        "settings_unreadable".into(),
        words::settings_unreadable("The settings file is not in CoAgent's format."),
    ));
    // Every refusal the PC can meet (the two Mac-only ones aside), as screen 4 shows it.
    for r in [
        plugin::Refusal::NoDataDir,
        plugin::Refusal::NoProgramsFolder,
        plugin::Refusal::NoHome,
        plugin::Refusal::OutsideHome,
        plugin::Refusal::NotSibling,
        plugin::Refusal::NotAbsolute {
            what: "data folder",
        },
        plugin::Refusal::NotNormal {
            what: "data folder",
        },
        plugin::Refusal::NotUtf8 {
            what: "data folder",
        },
        plugin::Refusal::BadCharacter {
            what: "data folder",
        },
        plugin::Refusal::ProgramMissing {
            name: "coagent-mcp.exe",
        },
        plugin::Refusal::WindowsPath {
            what: "data folder",
            why: "it holds a forward slash",
        },
        plugin::Refusal::ClaudeFolder {
            folder: "C:\\x".into(),
        },
        plugin::Refusal::Link { at: "C:\\x".into() },
        plugin::Refusal::NotAFolder { at: "C:\\x".into() },
        plugin::Refusal::Missing { at: "C:\\x".into() },
        plugin::Refusal::Exists { at: "C:\\x".into() },
        plugin::Refusal::Io {
            step: "make the staging folder",
            error: "e".into(),
        },
    ] {
        pc.push((format!("{r:?}"), addon::refused(r, None).line));
    }
    assert!(pc.len() >= 20);
    for (name, text) in &pc {
        assert_eq!(claim_in(text), None, "{name}: {text:?}");
    }
    // The login exception is narrow: "log" alone still fires.
    assert_eq!(claim_in("Start at login? Log in."), None);
    assert_eq!(claim_in("the session's log"), Some("log"));
    // Why NoHome has its own sentence: the renderer's own text would fire the scan.
    assert_eq!(
        claim_in(&plugin::Refusal::NoHome.to_string()),
        Some("checked")
    );
    // Red control.
    let mac = description(&plugin::render_mac_bytes("/b", "/d"));
    assert_eq!(
        claim_in(&mac),
        Some("gate"),
        "RED CONTROL: the scan did not fire on {mac:?}"
    );
}

/// "Loaded only in Claude windows CoAgent opens" (and the staging line's "Claude does not load
/// them"): the one argument list names the add-on folder alone, on both systems; the PC's
/// permission questions stay on by default.
#[test]
fn wz_words_addon_where_matches_the_launch_args() {
    assert!(words::ADDON_WHERE.contains("loaded only in Claude windows CoAgent opens"));
    let dir = Path::new("/x/CoAgent/plugin");
    for os in [Os::Mac, Os::Windows] {
        let a = plugin::launch_args(os, dir, &LaunchOptions::default());
        assert_eq!(
            a,
            vec!["--plugin-dir".into(), dir.as_os_str().to_owned()],
            "{os:?}"
        );
    }
    assert!(words::addon_staging_left(2).contains("Claude does not load them"));
}

/// "The add-on holds CoAgent's message tools only" on the PC: two files, no hooks.
#[test]
fn wz_words_pc_addon_is_tools_only() {
    assert!(words::PC_ADDON_TOOLS_ONLY.contains("message tools only"));
    let names: Vec<&str> = plugin::render_pc_bytes("C:\\b", "C:\\d")
        .iter()
        .map(|(r, _)| *r)
        .collect();
    assert_eq!(names, vec![".claude-plugin/plugin.json", ".mcp.json"]);
}

/// The socket line's "over 103" is the renderer's bound.
#[test]
fn wz_words_socket_bound() {
    assert_eq!(checks::MAX_SOCKET_PATH, 103);
    assert!(words::addon_socket_too_long(104).contains("(104 bytes, over 103)"));
}

/// The table: every name once, the sentences exact, the two screen 1 answers on the Mac side.
#[test]
fn wz_words_table() {
    let mut names: Vec<&str> = words::ALL.iter().map(|(n, _, _)| *n).collect();
    names.sort_unstable();
    names.dedup();
    assert_eq!(names.len(), words::ALL.len());
    let get = |n: &str| words::ALL.iter().find(|(k, _, _)| *k == n).unwrap();
    assert_eq!(
        get("MAC_RUNS_WHILE_OPEN").2,
        "Once your work folder is saved, CoAgent's program runs while CoAgent is open and checks every Claude window CoAgent opens."
    );
    assert_eq!(
        get("LOGIN_LATER").2,
        "Start at login will be offered in a later version."
    );
    assert_eq!(get("PC_END_CONFIRM").1, Side::Pc);
    assert_eq!(
        get("MAC_RUNS_IN_SESSION").2,
        "CoAgent's program runs only during a session."
    );
    assert_eq!(get("MAC_RUNS_WHILE_OPEN").1, Side::Mac);
    assert_eq!(get("MAC_RUNS_IN_SESSION").1, Side::Mac);
    assert_eq!(get("PC_NO_CHECK").1, Side::Pc);
    assert_eq!(get("ADDON_INSTALLED").2, "Installed");
    assert_eq!(
        get("ADDON_DIFFERS").2,
        "An earlier add-on differs from this version"
    );
    assert_eq!(
        addon::refused(plugin::Refusal::Exists { at: "/x".into() }, None).button,
        Button::Replace
    );
}

fn read(rel: &str) -> String {
    let app = std::path::PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    std::fs::read_to_string(app.parent().unwrap().join(rel)).unwrap()
}

/// The side (`mac`, `pc`) of the `<div class="side" …>` holding position `at`, or `None`.
fn side_at(html: &str, at: usize) -> Option<&str> {
    let open = "<div class=\"side\" data-side=\"";
    let i = html[..at].rfind(open)?;
    if html[i..at].contains("</div>") {
        return None;
    }
    let rest = &html[i + open.len()..];
    Some(&rest[..rest.find('"')?])
}

/// The fixed sentences the page shows, each once, on its own side; the two titles lane LAUNCH
/// points to, in their screens; the two button labels.
fn check_page(html: &str) -> Result<(), String> {
    const ON_PAGE: [&str; 11] = [
        "PC_NO_CHECK",
        "MAC_RUNS_WHILE_OPEN",
        "ADDON_WHERE",
        "PC_ADDON_TOOLS_ONLY",
        "ADDON_REPLACE_DOES",
        "WORK_FOLDER_ASK",
        "MAC_EXCLUDE_ASK",
        "LOGIN_LATER",
        "LOGIN_ASK",
        "MAC_END_CONFIRM",
        "PC_END_CONFIRM",
    ];
    for name in ON_PAGE {
        let (_, side, text) = words::ALL
            .iter()
            .find(|(n, _, _)| *n == name)
            .ok_or(format!("{name} not in the table"))?;
        let t = format!(">{text}</p>");
        if html.matches(&t).count() != 1 {
            return Err(format!("{name} is not on the page exactly once"));
        }
        let got = side_at(html, html.find(&t).unwrap());
        let want = match side {
            Side::Mac => Some("mac"),
            Side::Pc => Some("pc"),
            Side::Both => None,
        };
        if got != want {
            return Err(format!("{name} sits on side {got:?}, want {want:?}"));
        }
    }
    for (screen, title) in [("3", words::SCREEN_3_TITLE), ("4", words::SCREEN_4_TITLE)] {
        let i = html
            .find(&format!("data-screen=\"{screen}\""))
            .ok_or(format!("no screen {screen}"))?;
        let sec = &html[i..i + html[i..].find("</section>").unwrap()];
        if !sec.contains(&format!("<h1>{title}</h1>")) {
            return Err(format!("screen {screen} is not titled {title:?}"));
        }
    }
    for b in [words::ADDON_REPLACE_BUTTON, words::ADDON_CHECK_AGAIN_BUTTON] {
        if !html.contains(&format!(">{b}</button>")) {
            return Err(format!("no button {b:?}"));
        }
    }
    // Lane WIZARD-WORDS' placeholders: only screens 6 and 7 keep theirs.
    let ph = "Words to come (lane WIZARD-WORDS)";
    let mut at: Vec<String> = vec![];
    for (i, _) in html.match_indices(ph) {
        let s = html[..i]
            .rfind("data-screen=\"")
            .map(|k| html[k + 13..k + 14].to_string());
        at.push(s.unwrap_or_default());
    }
    if at != ["6", "7"] {
        return Err(format!("placeholders left on screens {at:?}, want 6 and 7"));
    }
    Ok(())
}

#[test]
fn wz_words_on_the_page() {
    let html = read("ui/index.html");
    check_page(&html).unwrap();
    let m = html.replacen(
        "<div class=\"side\" data-side=\"pc\">\n      <p>On this PC CoAgent does not check",
        "<div class=\"side\" data-side=\"mac\">\n      <p>On this PC CoAgent does not check",
        1,
    );
    assert_ne!(m, html);
    let e = check_page(&m).expect_err("RED CONTROL 1 (the PC line on the Mac side) did not fire");
    println!("red control 1 fired: {e}");
    let m = html.replacen(words::LOGIN_LATER, "Start at login, later.", 1);
    let e =
        check_page(&m).expect_err("RED CONTROL 2 (a sentence reworded on the page) did not fire");
    println!("red control 2 fired: {e}");
}

/// Screen 1 shows the sentence of the arm `service::BETWEEN` names, and only that one; the
/// sentence's condition is the service's own (the Mac's program starts only with valid settings).
#[test]
fn wz_words_screen_1_is_the_between_arm() {
    use coagent_app::service::{Between, BETWEEN};
    let html = read("ui/index.html");
    let (shown, other) = match BETWEEN {
        Between::Running => (words::MAC_RUNS_WHILE_OPEN, words::MAC_RUNS_IN_SESSION),
        Between::Stopped => (words::MAC_RUNS_IN_SESSION, words::MAC_RUNS_WHILE_OPEN),
    };
    assert!(html.contains(shown));
    assert!(!html.contains(other));
    let svc = read("src-tauri/src/service/mod.rs");
    assert!(svc.contains("nothing there → start (Mac: only with valid settings and"));
    assert!(words::MAC_RUNS_WHILE_OPEN.starts_with("Once your work folder is saved,"));
}

/// The End confirm: the Mac's in `Service::session_end`'s order (seal, end, relay), the PC's
/// `end` alone; `cmd_end` calls `session_end`.
#[test]
fn wz_words_end_confirm_follows_session_end() {
    let svc = read("src-tauri/src/service/mod.rs");
    assert!(svc.contains("/// End session (`cmd_end`): seal, `end`, relay (Mac); `end` (PC)."));
    let cmds = read("src-tauri/src/commands.rs");
    let i = cmds.find("pub async fn cmd_end(").unwrap();
    assert!(cmds[i..i + cmds[i..].find("\n}\n").unwrap()].contains("s.session_end()"));
    let m = words::MAC_END_CONFIRM;
    let (a, b, c) = (
        m.find("files away its log").unwrap(),
        m.find("ends the session").unwrap(),
        m.find("stops the meeting point").unwrap(),
    );
    assert!(a < b && b < c, "{m}");
    assert!(!words::PC_END_CONFIRM.contains("log"));
}

/// Lane LAUNCH's two pointers name these screens by number and title.
#[test]
fn wz_words_launch_pointers_match() {
    use coagent_app::launch::words as lw;
    assert!(lw::NO_WORK_FOLDER_TEXT.contains("(screen 3)"));
    assert!(words::SCREEN_3_TITLE.starts_with("3. "));
    assert!(lw::ADDON_ABSENT_TEXT.contains("the Install step (screen 4)"));
    assert_eq!(words::SCREEN_4_TITLE, "4. Install");
}
