//! Source scans for the `as_*` tests (lane APP-SHELL). The tree is read from disk at test time,
//! every file under `src/`, `ui/` and `capabilities/` plus `tauri.conf.json`, so a file added
//! later is scanned too. Each check is a function over a [`Tree`], so a test can run it on the
//! real tree (must pass) and on a mutated copy (its red control: must fail).
#![allow(dead_code)]

use std::collections::BTreeMap;
use std::fs;
use std::path::{Path, PathBuf};

/// Path (relative to `apps/desktop/`, `/`-separated) → text.
pub type Tree = BTreeMap<String, String>;

/// `apps/desktop/src-tauri/`.
pub fn crate_dir() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR"))
}

fn walk(base: &Path, dir: &Path, out: &mut Tree) {
    let mut entries: Vec<_> = fs::read_dir(dir)
        .unwrap_or_else(|e| panic!("read {}: {e}", dir.display()))
        .map(|e| e.unwrap().path())
        .collect();
    entries.sort();
    for p in entries {
        if p.is_dir() {
            walk(base, &p, out);
        } else {
            let rel = p
                .strip_prefix(base)
                .unwrap()
                .to_string_lossy()
                .replace('\\', "/");
            let text =
                fs::read_to_string(&p).unwrap_or_else(|e| panic!("read {}: {e}", p.display()));
            out.insert(rel, text);
        }
    }
}

/// The app's sources: `src-tauri/src/**`, `src-tauri/capabilities/**`, `src-tauri/tauri.conf.json`,
/// `ui/**`.
pub fn tree() -> Tree {
    let app = crate_dir().parent().unwrap().to_path_buf();
    let mut t = Tree::new();
    for d in ["src-tauri/src", "src-tauri/capabilities", "ui"] {
        walk(&app, &app.join(d), &mut t);
    }
    let conf = "src-tauri/tauri.conf.json";
    t.insert(conf.into(), fs::read_to_string(app.join(conf)).unwrap());
    assert!(
        t.contains_key("src-tauri/src/client.rs") && t.contains_key("ui/app.js"),
        "tree incomplete: {:?}",
        t.keys()
    );
    t
}

/// The files of `t` whose path starts with one of `prefixes`.
pub fn under<'a>(
    t: &'a Tree,
    prefixes: &'a [&'a str],
) -> impl Iterator<Item = (&'a String, &'a String)> {
    t.iter()
        .filter(move |(k, _)| prefixes.iter().any(|p| k.starts_with(p)))
}

/// A copy of `t` with `path`'s text changed by `f`; panics if `f` changed nothing (so a red
/// control can never silently test the unmutated tree).
pub fn mutate(t: &Tree, path: &str, f: impl Fn(&str) -> String) -> Tree {
    let mut c = t.clone();
    let old = c.get(path).unwrap_or_else(|| panic!("no {path}")).clone();
    let new = f(&old);
    assert_ne!(old, new, "mutation of {path} changed nothing");
    c.insert(path.into(), new);
    c
}

/// Occurrences of `word` written as a quoted string in any quote style (`"w"`, `'w'`, `` `w` ``),
/// ignoring case.
pub fn quoted_count(text: &str, word: &str) -> usize {
    let lower = text.to_lowercase();
    let w = word.to_lowercase();
    ['"', '\'', '`']
        .iter()
        .map(|q| lower.matches(&format!("{q}{w}{q}")).count())
        .sum()
}

/// The text with Rust line comments (`//` to the end of the line) removed: the code alone.
pub fn code_only(text: &str) -> String {
    text.lines()
        .map(|l| match l.find("//") {
            Some(i) => &l[..i],
            None => l,
        })
        .collect::<Vec<_>>()
        .join("\n")
}

/// Occurrences of `word` written as a quoted string in any quote style, case kept as written.
pub fn quoted_exact(text: &str, word: &str) -> usize {
    ['"', '\'', '`']
        .iter()
        .map(|q| text.matches(&format!("{q}{word}{q}")).count())
        .sum()
}

/// The text between the first `start` and the first `end` after it.
pub fn between<'a>(text: &'a str, start: &str, end: &str) -> Option<&'a str> {
    let i = text.find(start)? + start.len();
    let j = text[i..].find(end)? + i;
    Some(&text[i..j])
}

/// Every occurrence of `needle` with the text that follows it up to the first character that is
/// not part of a Rust path (letters, digits, `_`, `:`).
pub fn paths_after<'a>(text: &'a str, needle: &str) -> Vec<&'a str> {
    let mut out = vec![];
    let mut from = 0;
    while let Some(i) = text[from..].find(needle) {
        let s = from + i;
        let rest = &text[s..];
        let n = rest
            .char_indices()
            .find(|(_, c)| !(c.is_ascii_alphanumeric() || *c == '_' || *c == ':'))
            .map(|(k, _)| k)
            .unwrap_or(rest.len());
        out.push(&rest[..n]);
        from = s + needle.len();
    }
    out
}
