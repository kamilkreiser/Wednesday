//! The web view loads only the bundled page and puts text in it safely (RULING 5): the CSP as
//! ruled, no `devUrl`, the bundled folder as `frontendDist`, no bundle and no external binaries,
//! no remote address anywhere in the page, the config or the capabilities (the CSP's IPC source
//! excepted), no capability with `remote` and none granting a permission, and none of the HTML
//! sinks in the page. Red controls inside: a config with `devUrl`, a page with `innerHTML`, and a
//! page with a remote script, must each fail.
mod as_scan;
use as_scan::*;
use serde_json::Value;

const CONF: &str = "src-tauri/tauri.conf.json";
const CSP: &str = "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; font-src 'self'; object-src 'none'; frame-src 'none'; base-uri 'none'; form-action 'none'; connect-src ipc: http://ipc.localhost";
const SINKS: [&str; 12] = [
    "innerhtml",
    "outerhtml",
    "insertadjacenthtml",
    "document.write",
    "eval(",
    "function(",
    "settimeout(\"",
    "settimeout('",
    "setinterval(\"",
    "javascript:",
    "srcdoc",
    "createcontextualfragment",
];

fn has_key(v: &Value, key: &str) -> bool {
    match v {
        Value::Object(m) => m.iter().any(|(k, x)| k == key || has_key(x, key)),
        Value::Array(a) => a.iter().any(|x| has_key(x, key)),
        _ => false,
    }
}

fn check(t: &Tree) -> Result<(), String> {
    let conf: Value =
        serde_json::from_str(t.get(CONF).ok_or("no conf")?).map_err(|e| format!("conf: {e}"))?;
    if conf["app"]["security"]["csp"].as_str() != Some(CSP) {
        return Err(format!("csp is {}", conf["app"]["security"]["csp"]));
    }
    if conf["app"]["security"].get("devCsp").is_some()
        || conf["app"]["security"]
            .get("dangerousDisableAssetCspModification")
            .is_some()
    {
        return Err("devCsp or a CSP switch-off is set".into());
    }
    for k in [
        "devUrl",
        "beforeDevCommand",
        "beforeBuildCommand",
        "externalBin",
        "remote",
        "dangerousRemoteDomainIpcAccess",
    ] {
        if has_key(&conf, k) {
            return Err(format!("conf has {k}"));
        }
    }
    if conf["build"]["frontendDist"].as_str() != Some("../ui") {
        return Err(format!("frontendDist is {}", conf["build"]["frontendDist"]));
    }
    if conf["bundle"]["active"] != Value::Bool(false) {
        return Err("bundle.active is not false".into());
    }
    if conf["app"]["withGlobalTauri"] != Value::Bool(true) {
        return Err("withGlobalTauri is not true".into());
    }
    for w in conf["app"]["windows"].as_array().ok_or("no windows")? {
        if w.get("url")
            .is_some_and(|u| u.as_str().is_none_or(|u| u.contains(':')))
        {
            return Err(format!(
                "a window url that is not a bundled file: {}",
                w["url"]
            ));
        }
    }
    // Capabilities: no remote, no permission granted.
    for (p, s) in under(t, &["src-tauri/capabilities/"]) {
        let v: Value = serde_json::from_str(s).map_err(|e| format!("{p}: {e}"))?;
        if has_key(&v, "remote") {
            return Err(format!("{p}: remote"));
        }
        if v["permissions"].as_array().is_none_or(|a| !a.is_empty()) {
            return Err(format!("{p}: permissions {}", v["permissions"]));
        }
    }
    // No remote address in the page, the config (outside the CSP's IPC source) or a capability.
    for (p, s) in under(t, &["ui/", "src-tauri/capabilities/", CONF]) {
        let s = s.to_lowercase().replace(&CSP.to_lowercase(), "");
        for scheme in [
            "http:", "https:", "ws:", "wss:", "//", "file:", "data:", "blob:",
        ] {
            // `//` only as a scheme-relative address (`"//`, `'//`, `(//`); JS comments start a line.
            let hit = if scheme == "//" {
                ["\"//", "'//", "(//", "=//"].iter().any(|x| s.contains(x))
            } else {
                s.contains(scheme)
            };
            if hit {
                return Err(format!("{p}: {scheme}"));
            }
        }
    }
    // The page: no HTML sink, no inline script or style or handler, scripts only from the bundle.
    for (p, s) in under(t, &["ui/"]) {
        let l = s.to_lowercase();
        for sink in SINKS {
            if l.contains(sink) {
                return Err(format!("{p}: sink {sink:?}"));
            }
        }
        if p.ends_with(".html") {
            if l.matches("<script").count() != l.matches("<script src=\"app.js\"").count() {
                return Err(format!("{p}: a script other than app.js"));
            }
            if l.contains("<style")
                || l.contains(" style=")
                || l.contains("<iframe")
                || l.contains("<object")
                || l.contains("<embed")
                || l.contains("<base")
            {
                return Err(format!("{p}: inline style or a frame/object/base element"));
            }
            for (i, _) in l.match_indices(" on") {
                let rest = &l[i + 3..];
                let name: String = rest
                    .chars()
                    .take_while(|c| c.is_ascii_alphabetic())
                    .collect();
                if !name.is_empty() && rest[name.len()..].starts_with('=') {
                    return Err(format!("{p}: inline handler on{name}"));
                }
            }
        }
    }
    Ok(())
}

// Lane PACKAGING (RULING 1): the bundle settings live ONLY in two bundle-only files, passed by the
// packaging scripts with `--config`; neither name is one Tauri merges into every build by itself
// (`tauri.<os>.conf.json`), so a plain `cargo build` needs no staged program. Each file holds a
// closed set of keys and values; `tauri.conf.json` keeps `bundle.active: false` and no
// `externalBin` (the checks above). Read from disk here, not through `as_scan::tree()`.
const MAC_BUNDLE: &str = "src-tauri/bundle/macos.json";
const WIN_BUNDLE: &str = "src-tauri/bundle/windows.json";
const BUNDLE_BANNED_KEYS: [&str; 20] = [
    "identifier",
    "productName",
    "version",
    "mainBinaryName",
    "build",
    "app",
    "plugins",
    "beforeDevCommand",
    "beforeBuildCommand",
    "beforeBundleCommand",
    "devUrl",
    "frontendDist",
    "resources",
    "fileAssociations",
    "updater",
    "createUpdaterArtifacts",
    "frameworks",
    "signCommand",
    "certificateThumbprint",
    "template",
];

/// `t` plus the two bundle files read from disk.
fn with_bundle_files(t: &Tree) -> Result<Tree, String> {
    let app = crate_dir().parent().unwrap().to_path_buf();
    let mut b = t.clone();
    for p in [MAC_BUNDLE, WIN_BUNDLE] {
        let s = std::fs::read_to_string(app.join(p)).map_err(|e| format!("no {p}: {e}"))?;
        b.insert(p.into(), s);
    }
    Ok(b)
}

fn keys_exactly(v: &Value, want: &[&str], what: &str) -> Result<(), String> {
    let mut got: Vec<&str> = v
        .as_object()
        .ok_or(format!("{what} is not an object"))?
        .keys()
        .map(String::as_str)
        .collect();
    got.sort_unstable();
    let mut w = want.to_vec();
    w.sort_unstable();
    if got != w {
        return Err(format!("{what} keys are {got:?}, not {w:?}"));
    }
    Ok(())
}

fn strings(v: &Value, what: &str) -> Result<Vec<String>, String> {
    v.as_array()
        .ok_or(format!("{what} is not a list"))?
        .iter()
        .map(|x| {
            x.as_str()
                .map(str::to_string)
                .ok_or(format!("{what} holds a non-string"))
        })
        .collect()
}

fn same_set(v: &Value, want: &[&str], what: &str) -> Result<(), String> {
    let mut got = strings(v, what)?;
    got.sort();
    let mut w: Vec<String> = want.iter().map(|s| s.to_string()).collect();
    w.sort();
    if got != w {
        return Err(format!("{what} is {got:?}, not {w:?}"));
    }
    Ok(())
}

fn check_bundles(t: &Tree) -> Result<(), String> {
    let mut parsed = vec![];
    for p in [MAC_BUNDLE, WIN_BUNDLE] {
        let s = t.get(p).ok_or(format!("no {p}"))?;
        let v: Value = serde_json::from_str(s).map_err(|e| format!("{p}: {e}"))?;
        for k in BUNDLE_BANNED_KEYS {
            if has_key(&v, k) {
                return Err(format!("{p} has {k}"));
            }
        }
        let l = s.to_lowercase();
        for word in ["permachine", "\"both\""] {
            if l.contains(word) {
                return Err(format!("{p}: install mode {word}"));
            }
        }
        for scheme in [
            "http:", "https:", "ws:", "wss:", "file:", "data:", "blob:", "\"//", "'//",
        ] {
            if l.contains(scheme) {
                return Err(format!("{p}: remote address {scheme}"));
            }
        }
        keys_exactly(&v, &["bundle"], p)?;
        parsed.push(v);
    }
    let (mac, win) = (&parsed[0]["bundle"], &parsed[1]["bundle"]);

    let w = MAC_BUNDLE;
    keys_exactly(
        mac,
        &["active", "targets", "externalBin", "icon", "macOS"],
        w,
    )?;
    if mac["active"] != Value::Bool(true) {
        return Err(format!("{w}: active is {}", mac["active"]));
    }
    same_set(&mac["targets"], &["app", "dmg"], &format!("{w}: targets"))?;
    same_set(
        &mac["externalBin"],
        &[
            "binaries/coagentd",
            "binaries/coagent",
            "binaries/coagent-mcp",
            "binaries/coagent-hook",
        ],
        &format!("{w}: externalBin"),
    )?;
    same_set(&mac["icon"], &["icons/icon.png"], &format!("{w}: icon"))?;
    keys_exactly(&mac["macOS"], &["signingIdentity"], &format!("{w}: macOS"))?;
    if !mac["macOS"]["signingIdentity"].is_null() {
        return Err(format!("{w}: signingIdentity is not null"));
    }

    let w = WIN_BUNDLE;
    keys_exactly(
        win,
        &[
            "active",
            "targets",
            "externalBin",
            "icon",
            "publisher",
            "windows",
        ],
        w,
    )?;
    if win["active"] != Value::Bool(true) {
        return Err(format!("{w}: active is {}", win["active"]));
    }
    same_set(&win["targets"], &["nsis"], &format!("{w}: targets"))?;
    same_set(
        &win["externalBin"],
        &["binaries/coagentd", "binaries/coagent-mcp"],
        &format!("{w}: externalBin"),
    )?;
    same_set(&win["icon"], &["icons/icon.ico"], &format!("{w}: icon"))?;
    if win["publisher"].as_str() != Some("CoAgent") {
        return Err(format!("{w}: publisher is {}", win["publisher"]));
    }
    let ww = &win["windows"];
    keys_exactly(
        ww,
        &["nsis", "webviewInstallMode"],
        &format!("{w}: windows"),
    )?;
    keys_exactly(
        &ww["nsis"],
        &["installMode", "installerHooks"],
        &format!("{w}: nsis"),
    )?;
    if ww["nsis"]["installMode"].as_str() != Some("currentUser") {
        return Err(format!("{w}: installMode is {}", ww["nsis"]["installMode"]));
    }
    if ww["nsis"]["installerHooks"].as_str() != Some("windows/hooks.nsh") {
        return Err(format!(
            "{w}: installerHooks is {}",
            ww["nsis"]["installerHooks"]
        ));
    }
    if ww["webviewInstallMode"]
        != serde_json::json!({"type": "downloadBootstrapper", "silent": true})
    {
        return Err(format!(
            "{w}: webviewInstallMode is {}",
            ww["webviewInstallMode"]
        ));
    }
    Ok(())
}

#[test]
fn as_web_view_rules() {
    let t = tree();
    check(&t).unwrap();

    let m = mutate(&t, CONF, |s| {
        s.replace(
            "\"frontendDist\": \"../ui\"",
            "\"frontendDist\": \"../ui\",\n    \"devUrl\": \"http://localhost:1420\"",
        )
    });
    let e = check(&m).expect_err("RED CONTROL 1 (devUrl) did not fire");
    println!("red control 1 fired: {e}");

    let m = mutate(&t, "ui/app.js", |s| {
        s.replace("el.textContent = text;", "el.innerHTML = text;")
    });
    let e = check(&m).expect_err("RED CONTROL 2 (innerHTML) did not fire");
    println!("red control 2 fired: {e}");

    let m = mutate(&t, "ui/index.html", |s| {
        s.replace("<script src=\"app.js\" defer></script>", "<script src=\"app.js\" defer></script>\n<script src=\"https://cdn.example.org/x.js\"></script>")
    });
    let e = check(&m).expect_err("RED CONTROL 3 (remote script) did not fire");
    println!("red control 3 fired: {e}");

    // Lane PACKAGING (RULING 1): the bundle-only files, and red controls 4-10.
    let b = with_bundle_files(&t).unwrap();
    check_bundles(&b).unwrap();

    let m = mutate(&b, MAC_BUNDLE, |s| {
        s.replace(
            "\"binaries/coagent-hook\"",
            "\"binaries/coagent-hook\", \"binaries/extra\"",
        )
    });
    let e = check_bundles(&m).expect_err("RED CONTROL 4 (a fifth Mac program) did not fire");
    println!("red control 4 fired: {e}");

    let m = mutate(&b, WIN_BUNDLE, |s| {
        s.replace(
            "\"binaries/coagent-mcp\"",
            "\"binaries/coagent-mcp\", \"binaries/coagent-hook\"",
        )
    });
    let e = check_bundles(&m).expect_err("RED CONTROL 5 (coagent-hook on the PC) did not fire");
    println!("red control 5 fired: {e}");

    let m = mutate(&b, MAC_BUNDLE, |s| {
        s.replace(
            "\"bundle\": {",
            "\"identifier\": \"x.y.z\",\n  \"bundle\": {",
        )
    });
    let e =
        check_bundles(&m).expect_err("RED CONTROL 6 (identifier in a bundle file) did not fire");
    println!("red control 6 fired: {e}");

    let m = mutate(&b, WIN_BUNDLE, |s| {
        s.replace(
            "\"active\": true,",
            "\"active\": true,\n    \"beforeBuildCommand\": \"make\",",
        )
    });
    let e = check_bundles(&m).expect_err("RED CONTROL 7 (beforeBuildCommand) did not fire");
    println!("red control 7 fired: {e}");

    let m = mutate(&b, WIN_BUNDLE, |s| s.replace("\"currentUser\"", "\"both\""));
    let e = check_bundles(&m).expect_err("RED CONTROL 8 (installMode both) did not fire");
    println!("red control 8 fired: {e}");

    let m = mutate(&b, MAC_BUNDLE, |s| {
        s.replace("\"icons/icon.png\"", "\"icons/icon.png\", \"https://x\"")
    });
    let e = check_bundles(&m).expect_err("RED CONTROL 9 (a remote address) did not fire");
    println!("red control 9 fired: {e}");

    let m = mutate(&t, CONF, |s| {
        s.replace(
            "\"active\": false",
            "\"active\": false,\n    \"externalBin\": [\"binaries/coagentd\"]",
        )
    });
    let e = check(&m).expect_err("RED CONTROL 10 (externalBin in tauri.conf.json) did not fire");
    println!("red control 10 fired: {e}");
}
