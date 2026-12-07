//! The app's stored settings (lane SERVICES, RULING 6, the coordinator's UPDATE (1) and
//! ADDENDUM-2 B3): THE one form of `<CoAgent>/settings.json` and its ONE reader. This module is a
//! pure reader (ADDENDUM-2 A3): it reads one file and returns a value, and [`encode`] turns a value
//! into the file's bytes without touching the disk. The one writer is
//! `service::settings_file::write` (lane WIZARD calls it). Lanes SERVICES and LAUNCH read the file
//! only through [`read`].
//!
//! ```text
//! {"v":1,"workspace":"<absolute folder>","exclude":"<relative sub-folder, or empty>"}
//! ```
//!
//! | The file at `<CoAgent>/settings.json`      | [`read`]`(<CoAgent>)` returns                              |
//! |--------------------------------------------|------------------------------------------------------------|
//! | no file                                    | `Ok(None)` (the wizard has not run)                         |
//! | an empty file                              | `Err(NotTheFormat)`                                         |
//! | over [`MAX_BYTES`] (4096) bytes            | `Err(TooBig)`                                               |
//! | an unknown field (or one missing, `v`≠1)   | `Err(NotTheFormat)`                                         |
//! | a link, a folder                           | `Err(NotAFile)`                                             |
//! | not 0600 (Mac) / another owner             | `Err(WrongMode)` / `Err(WrongOwner)`                        |
//! | a workspace that does not exist            | `Ok(Some(..))`: checked when the program starts (`WorkFolderMissing`) |
//! | a workspace that is a link                 | `Ok(Some(..))`: refused when the program starts (`WorkFolderMissing`) |
//! | `exclude` outside the workspace (`..`, `/x`)| `Err(BadExclude)`                                          |
//! | `exclude` with `\ [ ] { } * ?`             | `Err(BadExclude)`                                           |
//!
//! * At most [`MAX_BYTES`] bytes; a regular file (never followed through a link) owned by the
//!   owner of `<CoAgent>`; mode 0600 on the Mac. Unknown fields are refused.
//! * The rules ([`check`]) hold for both [`read`] and [`encode`]: the work folder is a full path,
//!   at most [`MAX_WORKSPACE_BYTES`] bytes, with no empty, `.` or `..` name and no trailing
//!   separator, and on the Mac none of `\ [ ] { } * ?` (the characters the gate cannot match
//!   exactly); the excluded sub-folder is empty or 1 to [`MAX_EXCLUDE_PARTS`] names, each
//!   non-empty, not `.` or `..`, none of those characters, and none equal to a name on the work
//!   folder's own path (the daemon reads `<ws>/<sub>/**` with the literal `<ws>`, and a name on
//!   the work folder's own path would exclude the whole folder: `docs/DAEMON.md` `--exclude`).
//! * Whether the work folder exists, and is a plain folder rather than a link, is checked when
//!   CoAgent's program is started, not here.

use std::fmt;
use std::fs;
use std::io::Read;
use std::path::{Component, Path, PathBuf};

use serde::{Deserialize, Serialize};

/// The file's name inside `<CoAgent>`.
pub const FILE: &str = "settings.json";
/// The largest file read.
pub const MAX_BYTES: u64 = 4096;
/// The longest work folder path.
pub const MAX_WORKSPACE_BYTES: usize = 1024;
/// The most names in the excluded sub-folder.
pub const MAX_EXCLUDE_PARTS: usize = 8;
/// The characters refused in either path on the Mac.
pub const GLOB_CHARACTERS: [char; 7] = ['\\', '[', ']', '{', '}', '*', '?'];

/// The settings CoAgent's program is started with.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Settings {
    /// The work folder (a full path).
    pub workspace: PathBuf,
    /// One sub-folder of it that the gate keeps the agent out of (`None`: nothing excluded).
    pub exclude: Option<String>,
}

/// Why the settings cannot be used. Each has one fixed line ([`fmt::Display`]); none carries
/// text from the file.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum SettingsError {
    /// The file (or its folder) could not be read or written.
    Io,
    /// The file is a link, or not a regular file.
    NotAFile,
    /// The file is not owned by the owner of the CoAgent folder.
    WrongOwner,
    /// The file's mode is not 0600 (Mac).
    WrongMode,
    /// The file is larger than [`MAX_BYTES`].
    TooBig,
    /// The file is not the settings format (not JSON, a field missing or unknown, `v` not 1).
    NotTheFormat,
    /// The work folder breaks a rule.
    BadWorkspace,
    /// The excluded sub-folder breaks a rule.
    BadExclude,
}

impl fmt::Display for SettingsError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(match self {
            SettingsError::Io => "the settings file could not be read or written",
            SettingsError::NotAFile => "the settings file is a link or not a plain file",
            SettingsError::WrongOwner => "the settings file belongs to another user",
            SettingsError::WrongMode => "the settings file can be read by other users",
            SettingsError::TooBig => "the settings file is too large",
            SettingsError::NotTheFormat => "the settings file is not in CoAgent's format",
            SettingsError::BadWorkspace => "the work folder in the settings cannot be used",
            SettingsError::BadExclude => "the excluded folder in the settings cannot be used",
        })
    }
}

impl std::error::Error for SettingsError {}

#[derive(Deserialize, Serialize)]
#[serde(deny_unknown_fields)]
struct OnDisk {
    v: u32,
    workspace: String,
    exclude: String,
}

/// The rules of the module doc, for `mac` or not (pure; `read` and `write` both call it).
pub fn check(workspace: &str, exclude: &str, mac: bool) -> Result<Settings, SettingsError> {
    let ws_names = check_workspace(workspace, mac)?;
    let exclude = if exclude.is_empty() {
        None
    } else {
        check_exclude(exclude, &ws_names, mac)?;
        Some(exclude.to_string())
    };
    Ok(Settings {
        workspace: PathBuf::from(workspace),
        exclude,
    })
}

fn sep(mac: bool) -> char {
    if mac || !cfg!(windows) {
        '/'
    } else {
        '\\'
    }
}

/// The work folder's names (the root excluded), or the refusal.
fn check_workspace(ws: &str, mac: bool) -> Result<Vec<String>, SettingsError> {
    let bad = Err(SettingsError::BadWorkspace);
    if ws.is_empty() || ws.len() > MAX_WORKSPACE_BYTES || !Path::new(ws).is_absolute() {
        return bad;
    }
    if mac && ws.contains(GLOB_CHARACTERS) {
        return bad;
    }
    let s = sep(mac);
    if ws.len() > 1 && ws.ends_with(s) {
        return bad;
    }
    // No empty, `.` or `..` name (a doubled separator is an empty name).
    let body = ws.split_once(s).map(|(_, b)| b).unwrap_or("");
    if ws.len() > 1 && body.split(s).any(|n| n.is_empty() || n == "." || n == "..") {
        return bad;
    }
    let mut names = vec![];
    for c in Path::new(ws).components() {
        match c {
            Component::Normal(n) => names.push(n.to_string_lossy().into_owned()),
            Component::RootDir | Component::Prefix(_) => {}
            Component::CurDir | Component::ParentDir => return bad,
        }
    }
    if names.is_empty() {
        // The root itself is not a work folder.
        return bad;
    }
    Ok(names)
}

fn check_exclude(ex: &str, ws_names: &[String], mac: bool) -> Result<(), SettingsError> {
    let bad = Err(SettingsError::BadExclude);
    if ex.contains(GLOB_CHARACTERS) && (mac || !cfg!(windows)) {
        return bad;
    }
    let s = sep(mac);
    if ex.starts_with(s) || ex.ends_with(s) || ex.starts_with('/') || ex.ends_with('/') {
        return bad;
    }
    let parts: Vec<&str> = ex.split(s).collect();
    if parts.is_empty() || parts.len() > MAX_EXCLUDE_PARTS {
        return bad;
    }
    for p in &parts {
        if p.is_empty() || *p == "." || *p == ".." || ws_names.iter().any(|n| n == p) {
            return bad;
        }
    }
    Ok(())
}

/// The owner of the CoAgent folder (the settings file must have the same owner).
#[cfg(unix)]
fn owner_of(p: &Path) -> Result<u32, SettingsError> {
    use std::os::unix::fs::MetadataExt;
    fs::symlink_metadata(p)
        .map(|m| m.uid())
        .map_err(|_| SettingsError::Io)
}

/// Read `<coagent_dir>/settings.json`. `Ok(None)`: there is no file (the wizard has not run).
pub fn read(coagent_dir: &Path) -> Result<Option<Settings>, SettingsError> {
    read_on(coagent_dir, cfg!(target_os = "macos"))
}

/// [`read`] with the system's rules given (so a test can run the Mac rules anywhere).
pub fn read_on(coagent_dir: &Path, mac: bool) -> Result<Option<Settings>, SettingsError> {
    let path = coagent_dir.join(FILE);
    let meta = match fs::symlink_metadata(&path) {
        Ok(m) => m,
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => return Ok(None),
        Err(_) => return Err(SettingsError::Io),
    };
    if !meta.file_type().is_file() {
        return Err(SettingsError::NotAFile);
    }
    if meta.len() > MAX_BYTES {
        return Err(SettingsError::TooBig);
    }
    let mut f = fs::File::open(&path).map_err(|_| SettingsError::Io)?;
    let opened = f.metadata().map_err(|_| SettingsError::Io)?;
    #[cfg(unix)]
    {
        use std::os::unix::fs::MetadataExt;
        // The file opened is the one looked at (a link swapped in between is refused).
        if opened.dev() != meta.dev() || opened.ino() != meta.ino() {
            return Err(SettingsError::NotAFile);
        }
        if opened.uid() != owner_of(coagent_dir)? {
            return Err(SettingsError::WrongOwner);
        }
        if mac && opened.mode() & 0o777 != 0o600 {
            return Err(SettingsError::WrongMode);
        }
    }
    #[cfg(not(unix))]
    let _ = &opened;
    let mut buf = Vec::new();
    Read::by_ref(&mut f)
        .take(MAX_BYTES + 1)
        .read_to_end(&mut buf)
        .map_err(|_| SettingsError::Io)?;
    if buf.len() as u64 > MAX_BYTES {
        return Err(SettingsError::TooBig);
    }
    let d: OnDisk = serde_json::from_slice(&buf).map_err(|_| SettingsError::NotTheFormat)?;
    if d.v != 1 {
        return Err(SettingsError::NotTheFormat);
    }
    check(&d.workspace, &d.exclude, mac).map(Some)
}

/// The file's bytes for `s` (pure: the rules of [`check`], then the one form). An exclude of
/// `Some("")` is refused (`None` means nothing excluded).
pub fn encode(s: &Settings, mac: bool) -> Result<Vec<u8>, SettingsError> {
    let ws = s.workspace.to_str().ok_or(SettingsError::BadWorkspace)?;
    if s.exclude.as_deref() == Some("") {
        return Err(SettingsError::BadExclude);
    }
    let ex = s.exclude.as_deref().unwrap_or("");
    check(ws, ex, mac)?;
    serde_json::to_vec(&OnDisk {
        v: 1,
        workspace: ws.to_string(),
        exclude: ex.to_string(),
    })
    .map_err(|_| SettingsError::Io)
}
