//! How a window CoAgent opens starts Claude Code (RULING 7), as DATA only: this module starts
//! nothing, finds nothing on disk and opens no window. Lane PACKAGING owns the start.
//!
//! * The argument list is exactly `--plugin-dir <add-on folder>` on both systems: the add-on is
//!   loaded only into windows CoAgent opens (the owner's ruling of 2026-12-06 12:02:50). No model
//!   flag (Claude Code starts with the owner's default model), no print mode, no settings or MCP
//!   file flags; the work folder is the process's working directory, not an argument.
//! * `--dangerously-skip-permissions` is added ONLY on the PC and ONLY when
//!   [`LaunchOptions::pc_skip_permissions`] is set; the default is off ("Ask as normal", the
//!   owner's ruling of 2026-12-06 12:03:04). The development case of CLARIFICATIONS C-1 stays
//!   reachable only as that explicit option.
//! * [`classify_version`] reads `claude --version` (`2.1.333 (Claude Code)`). The floor is
//!   2.1.295: `preview/plugin-template/README.md:38-40` says `"onFailure": "block"` "needs Claude
//!   Code v2.1.295 or later" and "On an older Claude Code a crashed or missing hook FAILS OPEN".
//!   The measured range is 2.1.332 (`docs/DAEMON.md:887-889`, the plugin's own MCP server loaded
//!   with `--plugin-dir`) to 2.1.333 (the rehearsal). Five results (ADDENDUM-1 B2): for a gated
//!   Mac window, below the floor REFUSE; from the floor to below the range WARN; inside the range
//!   OK; above it WARN; text that is not a version UNREADABLE, a result of its own. On the PC,
//!   where no CoAgent check runs, never REFUSE on this ground: OK inside the range, WARN
//!   otherwise, UNREADABLE for unreadable text. What a screen does with UNREADABLE is PACKAGING's
//!   and the owner's.

use std::ffi::OsString;
use std::path::Path;

use super::Os;

/// The lowest Claude Code version whose hooks honour `"onFailure": "block"`.
pub const MIN_VERSION: (u32, u32, u32) = (2, 1, 295);
/// The lowest version CoAgent was measured on (`docs/DAEMON.md:887-889`, the `--plugin-dir` run).
pub const MEASURED_LOW: (u32, u32, u32) = (2, 1, 332);
/// The highest version CoAgent was measured on (the rehearsal of 2026-12-01, its sheet's L14).
pub const MEASURED_HIGH: (u32, u32, u32) = (2, 1, 333);

/// Choices for the start.
#[derive(Debug, Clone, Copy, Default, PartialEq, Eq)]
pub struct LaunchOptions {
    /// PC only: start Claude Code without its permission questions (development only; off by
    /// default).
    pub pc_skip_permissions: bool,
}

/// The argument list for `claude` in a window CoAgent opens.
pub fn launch_args(os: Os, plugin_dir: &Path, opts: &LaunchOptions) -> Vec<OsString> {
    let mut v = vec![
        OsString::from("--plugin-dir"),
        plugin_dir.as_os_str().to_owned(),
    ];
    if os == Os::Windows && opts.pc_skip_permissions {
        v.push(OsString::from("--dangerously-skip-permissions"));
    }
    v
}

/// What `claude --version` says about this Claude Code (five values).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum VersionClass {
    /// Below 2.1.295: a crashed or missing hook fails open.
    TooOld,
    /// From 2.1.295 to below the measured range.
    NotMeasuredOlder,
    /// Inside the measured range (2.1.332 to 2.1.333).
    Measured,
    /// Above the measured range.
    NotMeasuredNewer,
    /// The text is not `<n>.<n>.<n>`, optionally followed by `(Claude Code)`.
    Unreadable,
}

/// The result PACKAGING shows before it starts a window.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum VersionVerdict {
    /// Start.
    Ok,
    /// Start, and show this line.
    Warn(&'static str),
    /// Do not start; show this line.
    Refuse(&'static str),
    /// The version could not be read: PACKAGING and the owner decide (the coordinator's default
    /// for a gated Mac window is to treat it as a refusal).
    Unreadable,
}

/// The refusal for a gated Mac window on a Claude Code below the floor.
pub const TOO_OLD_TEXT: &str = "This Claude Code is older than 2.1.295. On it, CoAgent's check can fail open: if the check crashes, Claude's action runs unchecked. Update Claude Code, then start again.";
/// The warning for a version older than the measured range.
pub const OLDER_TEXT: &str = "This Claude Code version is older than the versions CoAgent was tested with. A message from the other side may not be handed over on it (nothing is handed out then).";
/// The warning for a version newer than the measured range.
pub const NEWER_TEXT: &str = "This Claude Code version is newer than the versions CoAgent was tested with. A message from the other side may not be handed over on it (nothing is handed out then).";

fn number(s: &str) -> Option<u32> {
    if s.is_empty() || !s.bytes().all(|b| b.is_ascii_digit()) {
        return None;
    }
    s.parse().ok()
}

fn parse(text: &str) -> Option<(u32, u32, u32)> {
    let t = text.trim();
    let (ver, rest) = match t.split_once(char::is_whitespace) {
        Some((v, r)) => (v, r.trim()),
        None => (t, ""),
    };
    if !(rest.is_empty() || rest == "(Claude Code)") {
        return None;
    }
    let parts: Vec<&str> = ver.split('.').collect();
    if parts.len() != 3 {
        return None;
    }
    Some((number(parts[0])?, number(parts[1])?, number(parts[2])?))
}

/// Classify the output of `claude --version`.
pub fn classify_version(text: &str) -> VersionClass {
    match parse(text) {
        None => VersionClass::Unreadable,
        Some(v) if v < MIN_VERSION => VersionClass::TooOld,
        Some(v) if v < MEASURED_LOW => VersionClass::NotMeasuredOlder,
        Some(v) if v <= MEASURED_HIGH => VersionClass::Measured,
        Some(_) => VersionClass::NotMeasuredNewer,
    }
}

/// The result for a window on this system: the Mac's window carries the hook (gated); the PC's
/// add-on has none, so the floor never refuses there.
pub fn version_verdict(os: Os, class: VersionClass) -> VersionVerdict {
    match (os, class) {
        (_, VersionClass::Measured) => VersionVerdict::Ok,
        (_, VersionClass::Unreadable) => VersionVerdict::Unreadable,
        (Os::Mac, VersionClass::TooOld) => VersionVerdict::Refuse(TOO_OLD_TEXT),
        (Os::Windows, VersionClass::TooOld) | (_, VersionClass::NotMeasuredOlder) => {
            VersionVerdict::Warn(OLDER_TEXT)
        }
        (_, VersionClass::NotMeasuredNewer) => VersionVerdict::Warn(NEWER_TEXT),
    }
}
