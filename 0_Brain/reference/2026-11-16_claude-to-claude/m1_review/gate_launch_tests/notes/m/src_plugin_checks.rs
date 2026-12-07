//! What the renderer refuses (RULING 5: refuse, never repair). Every check here only reads; a
//! refusal leaves the disk as it was.
//!
//! 1. A path that is not absolute or not already normal (an empty name, `.`, `..`, a trailing or
//!    doubled separator): Python's `normpath` is then the identity, which the byte proof relies on.
//! 2. A path holding `'`, a character below U+0020 or DEL (the Mac hook is a single-quoted shell
//!    word), a placeholder's own text, or that is not valid UTF-8.
//! 3. On the Mac: a `\ [ ] { } * ?` in the add-on or data folder (the daemon turns each into a
//!    hard-deny pattern of its glob dialect, which refuses the first five and widens on the last
//!    two); a socket path `<data>/ipc/daemon.sock` over 103 bytes; a programs folder without a
//!    regular, executable `coagent-hook` and `coagent-mcp`.
//! 4. On the PC: a path that is not `X:\…`, holds `/`, starts `\\`, or has a name the daemon's
//!    Windows rule refuses; a programs folder without a regular `coagent-mcp.exe`.
//! 5. An add-on folder that is, or is under, a Claude Code settings or sign-in folder:
//!    `<HOME>/.claude`, `$CLAUDE_CONFIG_DIR`, `<USERPROFILE>\.claude`, `<HOME>/.claude.json`, or
//!    any folder named `.claude` (a widening: the project's own sign-in folder is one), compared
//!    case-folded in the given spelling and in the resolved spelling of every existing ancestor.
//! 6. A link (Mac), a reparse point (PC) or a non-folder anywhere from the home folder down to the
//!    add-on folder; an add-on folder outside the home folder. The walk never follows a link.
//! 7. (In `write`) an existing add-on folder that is not exactly what this render would write.

use std::ffi::OsString;
use std::path::{Path, PathBuf};

use super::{Os, Refusal};

/// The macOS socket-path bound (`sun_path`); a test ties it to the daemon's own constant.
pub const MAX_SOCKET_PATH: usize = 103;
/// What the daemon appends to its data folder for its socket.
pub const SOCKET_SUFFIX: &str = "/ipc/daemon.sock";
/// The file attribute that marks a reparse point on Windows (`FILE_ATTRIBUTE_REPARSE_POINT`).
pub const REPARSE_POINT: u32 = 0x400;

const MAC_GLOB: [char; 7] = ['\\', '[', ']', '{', '}', '*', '?'];
const WIN_FORBIDDEN: [char; 7] = [':', '*', '?', '"', '<', '>', '|'];
/// The daemon's 33 reserved device names (`docs/DAEMON.md`, the Windows data-folder rule, step 3);
/// a test compares this rule with the daemon's own on every name.
const WIN_RESERVED: [&str; 33] = [
    "CON",
    "PRN",
    "AUX",
    "NUL",
    "COM1",
    "COM2",
    "COM3",
    "COM4",
    "COM5",
    "COM6",
    "COM7",
    "COM8",
    "COM9",
    "LPT1",
    "LPT2",
    "LPT3",
    "LPT4",
    "LPT5",
    "LPT6",
    "LPT7",
    "LPT8",
    "LPT9",
    "COM0",
    "LPT0",
    "COM\u{b9}",
    "COM\u{b2}",
    "COM\u{b3}",
    "LPT\u{b9}",
    "LPT\u{b2}",
    "LPT\u{b3}",
    "CONIN$",
    "CONOUT$",
    "CLOCK$",
];

/// The three paths of a render, as text (RULING 5.2 has already refused non-UTF-8).
#[derive(Debug, Clone, Copy)]
pub struct Inputs<'a> {
    /// The bundled programs' folder.
    pub bin_dir: &'a str,
    /// The daemon's data folder, baked into the add-on.
    pub data_dir: &'a str,
    /// The add-on folder.
    pub plugin_dir: &'a str,
}

/// RULING 5.2's text part: the path as UTF-8, or the refusal.
pub fn utf8<'a>(what: &'static str, p: &'a Path) -> Result<&'a str, Refusal> {
    p.to_str().ok_or(Refusal::NotUtf8 { what })
}

/// RULINGS 5.1 to 5.4 on the texts alone (no disk read): normal absolute form, characters, the
/// Mac glob characters and socket bound, the PC path rule.
pub fn lexical(os: Os, i: Inputs<'_>) -> Result<(), Refusal> {
    for (what, p) in [
        ("programs folder", i.bin_dir),
        ("data folder", i.data_dir),
        ("add-on folder", i.plugin_dir),
    ] {
        characters(what, p)?;
        match os {
            Os::Mac => mac_normal(what, p)?,
            Os::Windows => win_path(what, p)?,
        }
    }
    if os == Os::Mac {
        for (what, p) in [("data folder", i.data_dir), ("add-on folder", i.plugin_dir)] {
            if p.contains(MAC_GLOB) {
                return Err(Refusal::GlobCharacter { what });
            }
        }
        let bytes = i.data_dir.len() + SOCKET_SUFFIX.len();
        if bytes > MAX_SOCKET_PATH {
            return Err(Refusal::SocketTooLong { bytes });
        }
    }
    Ok(())
}

fn characters(what: &'static str, p: &str) -> Result<(), Refusal> {
    if p.chars()
        .any(|c| c == '\'' || (c as u32) < 0x20 || c == '\u{7f}')
    {
        return Err(Refusal::BadCharacter { what });
    }
    if p.contains("@BIN@") || p.contains("@DATA@") {
        return Err(Refusal::BadCharacter { what });
    }
    Ok(())
}

fn mac_normal(what: &'static str, p: &str) -> Result<(), Refusal> {
    let Some(rest) = p.strip_prefix('/') else {
        return Err(Refusal::NotAbsolute { what });
    };
    if rest.is_empty()
        || rest
            .split('/')
            .any(|n| n.is_empty() || n == "." || n == "..")
    {
        return Err(Refusal::NotNormal { what });
    }
    Ok(())
}

/// RULING 5.4 (and 5.1 for the PC): `X:\` then names separated by `\` only, each allowed by the
/// daemon's Windows name rule.
pub fn win_path(what: &'static str, p: &str) -> Result<(), Refusal> {
    let refuse = |why: &'static str| Err(Refusal::WindowsPath { what, why });
    if p.starts_with("\\\\") {
        return refuse("a network or device path (it starts with two backslashes)");
    }
    if p.contains('/') {
        return refuse("it holds a forward slash");
    }
    let b = p.as_bytes();
    if !(b.len() >= 3 && b[0].is_ascii_alphabetic() && b[1] == b':' && b[2] == b'\\') {
        return Err(Refusal::NotAbsolute { what });
    }
    let rest = &p[3..];
    if rest.is_empty()
        || rest
            .split('\\')
            .any(|n| n.is_empty() || n == "." || n == "..")
    {
        return Err(Refusal::NotNormal { what });
    }
    for name in rest.split('\\') {
        if name.ends_with(['.', ' ']) {
            return refuse("a name ends in a dot or a space");
        }
        if name.contains(WIN_FORBIDDEN) {
            return refuse("a name holds one of : * ? \" < > |");
        }
        let stem = name.split('.').next().unwrap_or(name).trim_end_matches(' ');
        if WIN_RESERVED.iter().any(|r| r.eq_ignore_ascii_case(stem)) {
            return refuse("a name is a reserved device name");
        }
    }
    Ok(())
}

/// RULING 5.3 / 5.4, the programs: each must be a regular file; on the Mac also executable (an
/// execute bit; Windows has none to check).
pub fn programs(os: Os, bin_dir: &Path) -> Result<(), Refusal> {
    let names: &[&'static str] = match os {
        Os::Mac => &["coagent-hook", "coagent-mcp"],
        Os::Windows => &["coagent-mcp.exe"],
    };
    for name in names {
        let ok = std::fs::metadata(bin_dir.join(name))
            .map(|m| m.is_file() && (os == Os::Windows || executable(&m)))
            .unwrap_or(false);
        if !ok {
            return Err(Refusal::ProgramMissing { name });
        }
    }
    Ok(())
}

#[cfg(unix)]
fn executable(m: &std::fs::Metadata) -> bool {
    use std::os::unix::fs::PermissionsExt;
    m.permissions().mode() & 0o111 != 0
}

#[cfg(not(unix))]
fn executable(_m: &std::fs::Metadata) -> bool {
    true
}

/// A spelling folded for comparison: separators as `/`, no `\\?\` prefix, no trailing `/`,
/// lower case (APFS and NTFS are case-insensitive by default).
fn fold(p: &str) -> String {
    let p = p.strip_prefix("\\\\?\\").unwrap_or(p);
    let mut s = p.replace('\\', "/").to_lowercase();
    while s.len() > 1 && s.ends_with('/') {
        s.pop();
    }
    s
}

fn is_under(path: &str, base: &str) -> bool {
    path == base || path.starts_with(&format!("{base}/"))
}

/// Every spelling of `p` to compare: as given, and for each existing ancestor (itself included)
/// its resolved spelling with the rest of `p` appended.
fn spellings(p: &Path) -> Vec<String> {
    let mut out = vec![fold(&p.to_string_lossy())];
    let mut rest: Vec<&std::ffi::OsStr> = vec![];
    let mut cur = Some(p);
    while let Some(a) = cur {
        if let Ok(r) = std::fs::canonicalize(a) {
            let mut full = r;
            for n in rest.iter().rev() {
                full.push(n);
            }
            let f = fold(&full.to_string_lossy());
            if !out.contains(&f) {
                out.push(f);
            }
        }
        if let Some(n) = a.file_name() {
            rest.push(n);
        }
        cur = a.parent();
    }
    out
}

/// RULING 5.5: the add-on folder must not be, or be under, a Claude Code settings or sign-in
/// folder, in any spelling.
pub fn forbidden(plugin_dir: &Path, env: &dyn Fn(&str) -> Option<OsString>) -> Result<(), Refusal> {
    let set = |k: &str| env(k).filter(|v| !v.is_empty()).map(PathBuf::from);
    let mut bases: Vec<PathBuf> = vec![];
    for k in ["HOME", "USERPROFILE"] {
        if let Some(h) = set(k) {
            bases.push(h.join(".claude"));
            bases.push(h.join(".claude.json"));
        }
    }
    if let Some(c) = set("CLAUDE_CONFIG_DIR") {
        bases.push(std::path::absolute(&c).unwrap_or(c));
    }
    let mut folded_bases = vec![];
    for b in &bases {
        for f in spellings(b) {
            if !folded_bases.contains(&f) {
                folded_bases.push(f);
            }
        }
    }
    let forms = spellings(plugin_dir);
    for f in &forms {
        if f.split('/').any(|n| n == ".claude") {
            return Err(Refusal::ClaudeFolder {
                folder: plugin_dir.display().to_string(),
            });
        }
        if folded_bases.iter().any(|b| is_under(f, b)) {
            return Err(Refusal::ClaudeFolder {
                folder: plugin_dir.display().to_string(),
            });
        }
    }
    Ok(())
}

/// RULING 5.6 for one existing entry of the walk, from what its metadata says (pure, so the
/// reparse-point row runs on every system).
pub fn entry_refusal(
    at: &Path,
    is_symlink: bool,
    is_dir: bool,
    attributes: u32,
) -> Option<Refusal> {
    if is_symlink || attributes & REPARSE_POINT != 0 {
        return Some(Refusal::Link {
            at: at.to_path_buf(),
        });
    }
    if !is_dir {
        return Some(Refusal::NotAFolder {
            at: at.to_path_buf(),
        });
    }
    None
}

#[cfg(windows)]
fn attributes(m: &std::fs::Metadata) -> u32 {
    use std::os::windows::fs::MetadataExt;
    m.file_attributes()
}

#[cfg(not(windows))]
fn attributes(_m: &std::fs::Metadata) -> u32 {
    0
}

/// What the walk found below the home folder.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Found {
    /// The add-on folder's parent (the `CoAgent` folder) exists.
    pub parent_exists: bool,
    /// The add-on folder exists.
    pub plugin_exists: bool,
}

/// RULING 5.6: from the home folder (`HOME` on the Mac, `USERPROFILE` on the PC, trusted as
/// given) down to the add-on folder, each existing entry read with `symlink_metadata` (never
/// followed) must be a folder that is neither a link nor a reparse point. Only the add-on folder
/// and its parent may be missing (the renderer makes the parent, one level, and nothing above).
pub fn walk(
    os: Os,
    plugin_dir: &Path,
    env: &dyn Fn(&str) -> Option<OsString>,
) -> Result<Found, Refusal> {
    let key = match os {
        Os::Mac => "HOME",
        Os::Windows => "USERPROFILE",
    };
    let home = env(key)
        .filter(|v| !v.is_empty())
        .map(PathBuf::from)
        .ok_or(Refusal::NoHome)?;
    let below = plugin_dir
        .strip_prefix(&home)
        .ok()
        .filter(|r| r.components().count() >= 1)
        .ok_or(Refusal::OutsideHome)?;
    let names: Vec<_> = below.components().collect();
    let mut cur = home.clone();
    let mut found = Found {
        parent_exists: true,
        plugin_exists: true,
    };
    for (k, n) in names.iter().enumerate() {
        cur.push(n);
        let is_plugin = k + 1 == names.len();
        let is_parent = k + 2 == names.len();
        match std::fs::symlink_metadata(&cur) {
            Ok(m) => {
                if let Some(r) =
                    entry_refusal(&cur, m.file_type().is_symlink(), m.is_dir(), attributes(&m))
                {
                    return Err(r);
                }
            }
            Err(e) if e.kind() == std::io::ErrorKind::NotFound => {
                if is_plugin {
                    found.plugin_exists = false;
                } else if is_parent {
                    found.parent_exists = false;
                    found.plugin_exists = false;
                    break;
                } else {
                    return Err(Refusal::Missing { at: cur });
                }
            }
            Err(e) => {
                return Err(Refusal::Io {
                    step: "read a folder on the way to the add-on folder",
                    error: e.to_string(),
                })
            }
        }
    }
    Ok(found)
}
