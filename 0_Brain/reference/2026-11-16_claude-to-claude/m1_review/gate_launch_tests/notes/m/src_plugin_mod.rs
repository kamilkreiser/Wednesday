//! The CoAgent add-on (plugin) for Claude Code, written by the app into its own folder (lane
//! PLUGIN-RENDER). Nothing calls this module yet: lane PACKAGING wires the install step and the
//! "Start Claude with CoAgent" button. It adds no app command and starts no program.
//!
//! * **Where.** `<parent of the data folder>/plugin`: on the Mac
//!   `~/Library/Application Support/CoAgent/plugin`, on the PC
//!   `<USERPROFILE>\AppData\Local\CoAgent\plugin` (the data folder's own spelling, from
//!   `USERPROFILE`'s text; [`paths`]). Nothing is ever written into a Claude Code settings or
//!   sign-in folder (the owner's ruling of 2026-12-06 12:02:50): the add-on is loaded only with
//!   `--plugin-dir` in windows CoAgent opens ([`launch`]).
//! * **What, Mac.** Four files, the set and the bytes `preview/make-plugin.sh` writes:
//!   `.claude-plugin/plugin.json` and `README.md` (copies), `hooks/hooks.json` and `.mcp.json`
//!   (Python's layout, paths escaped as Python escapes them; [`escape`]). Folders 0700, files 0600.
//! * **What, PC.** Two files: `.claude-plugin/plugin.json` (a manifest that claims no check) and
//!   `.mcp.json` in the hand-written layout the PC ran. Never a hooks folder: there is no CoAgent
//!   check on Windows, and a hook there would block every tool call. The folder's access list is
//!   not set (it inherits the profile's, as the daemon's own Windows data folder does).
//! * **How.** [`render_into`] checks everything first ([`checks`]: refuse, never repair), then
//!   writes through a staging folder and one rename ([`write`]; its notes say what a same-user
//!   program can still do in the moment between the last check and the rename).
//! * **The other half.** The daemon must be started with this module's `data_dir` as
//!   `--data-dir` and its `plugin_dir` as `--gate-dir`: that flag is the only thing that keeps a
//!   checked agent from rewriting `hooks/hooks.json`.

pub mod checks;
pub mod escape;
pub mod launch;
mod write;

use std::ffi::OsString;
use std::fmt;
use std::path::{Path, PathBuf};

pub use escape::json_escape;
pub use launch::{classify_version, launch_args, LaunchOptions, VersionClass, VersionVerdict};

/// The manifest's `name`: with the server key it makes the tool names the daemon matches.
pub const PLUGIN_NAME: &str = "coagent";
/// The MCP server's key in `.mcp.json`.
pub const SERVER_KEY: &str = "link";

const MAC_MANIFEST: &str = include_str!("../../../templates/mac/.claude-plugin/plugin.json");
const MAC_README: &str = include_str!("../../../templates/mac/README.md");
const MAC_HOOKS: &str = include_str!("../../../templates/mac/hooks/hooks.json.tmpl");
const MAC_MCP: &str = include_str!("../../../templates/mac/.mcp.json.tmpl");
const PC_MANIFEST: &str = include_str!("../../../templates/windows/.claude-plugin/plugin.json");
const PC_MCP: &str = include_str!("../../../templates/windows/.mcp.json.tmpl");

/// The two systems the app is built for.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Os {
    /// macOS: the add-on carries the hook.
    Mac,
    /// Windows: the add-on carries the message tools only.
    Windows,
}

impl Os {
    /// The system this build runs on.
    pub const HOST: Os = if cfg!(windows) { Os::Windows } else { Os::Mac };
}

/// The data folder (baked into the add-on, the daemon's `--data-dir`) and the add-on folder (the
/// daemon's `--gate-dir`).
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct PluginPaths {
    /// `client::data_dir()`, unchanged.
    pub data_dir: PathBuf,
    /// Its sibling `plugin`.
    pub plugin_dir: PathBuf,
}

/// What a render did.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Rendered {
    /// The add-on folder was written.
    Written,
    /// The add-on folder already held exactly these files; nothing was written.
    AlreadyCurrent,
}

/// Why nothing was written. Each refusal leaves the disk as it was.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Refusal {
    /// No data folder (no `HOME` / `USERPROFILE`).
    NoDataDir,
    /// The programs' folder could not be found.
    NoProgramsFolder,
    /// No home folder to walk from.
    NoHome,
    /// The add-on folder is not inside the home folder.
    OutsideHome,
    /// The add-on folder is not the data folder's sibling `plugin`.
    NotSibling,
    /// A path is not a full path.
    NotAbsolute { what: &'static str },
    /// A path is not in its plain form (an empty name, `.`, `..`, a trailing or doubled separator).
    NotNormal { what: &'static str },
    /// A path is not valid Unicode.
    NotUtf8 { what: &'static str },
    /// A path holds `'`, a control character, DEL or a placeholder's text.
    BadCharacter { what: &'static str },
    /// A Mac folder holds one of `\ [ ] { } * ?`.
    GlobCharacter { what: &'static str },
    /// The daemon's socket path would be too long.
    SocketTooLong { bytes: usize },
    /// A program is missing from the programs' folder.
    ProgramMissing { name: &'static str },
    /// A PC path breaks the Windows path rule.
    WindowsPath {
        what: &'static str,
        why: &'static str,
    },
    /// The add-on folder would be in a Claude Code settings or sign-in folder.
    ClaudeFolder { folder: String },
    /// A link or reparse point on the way to the add-on folder.
    Link { at: PathBuf },
    /// Something that is not a folder on the way to the add-on folder.
    NotAFolder { at: PathBuf },
    /// A folder above the CoAgent folder is missing.
    Missing { at: PathBuf },
    /// The add-on folder exists and differs from this render (never replaced or merged).
    Exists { at: PathBuf },
    /// The disk refused a step.
    Io { step: &'static str, error: String },
}

impl fmt::Display for Refusal {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Refusal::NoDataDir => write!(f, "CoAgent cannot tell where its data folder is (no home folder is set)"),
            Refusal::NoProgramsFolder => write!(f, "CoAgent cannot find the folder its own programs are in"),
            Refusal::NoHome => write!(f, "no home folder is set, so the add-on folder cannot be checked"),
            Refusal::OutsideHome => write!(f, "the add-on folder is not inside your home folder"),
            Refusal::NotSibling => write!(f, "the add-on folder is not the data folder's sibling folder named plugin"),
            Refusal::NotAbsolute { what } => write!(f, "the {what} is not a full path"),
            Refusal::NotNormal { what } => write!(f, "the {what} has an empty name, a '.' or '..', or a doubled or trailing separator"),
            Refusal::NotUtf8 { what } => write!(f, "the {what} is not valid Unicode"),
            Refusal::BadCharacter { what } => write!(f, "the {what} holds a single quote, a control character or a placeholder's text"),
            Refusal::GlobCharacter { what } => write!(f, "the {what} holds one of \\ [ ] {{ }} * ?, which CoAgent's check cannot protect exactly"),
            Refusal::SocketTooLong { bytes } => write!(f, "the data folder's connection path would be {bytes} bytes; macOS allows at most 103 (the home folder's path is too long)"),
            Refusal::ProgramMissing { name } => write!(f, "{name} is missing (or not a program) in CoAgent's programs folder"),
            Refusal::WindowsPath { what, why } => write!(f, "the {what} cannot be used: {why}"),
            Refusal::ClaudeFolder { folder } => write!(f, "{folder} is inside a Claude Code settings or sign-in folder; CoAgent never writes there"),
            Refusal::Link { at } => write!(f, "{} is a link; CoAgent does not follow links to its add-on folder", at.display()),
            Refusal::NotAFolder { at } => write!(f, "{} is not a folder", at.display()),
            Refusal::Missing { at } => write!(f, "{} does not exist", at.display()),
            Refusal::Exists { at } => write!(f, "{} already exists and differs from this add-on; it was left as it is", at.display()),
            Refusal::Io { step, error } => write!(f, "could not {step}: {error}"),
        }
    }
}

impl std::error::Error for Refusal {}

/// The add-on folder for a data folder on a system (pure): the data folder's sibling `plugin`.
pub fn plugin_dir_for(os: Os, data_dir: &str) -> Option<String> {
    let sep = match os {
        Os::Mac => '/',
        Os::Windows => '\\',
    };
    let i = data_dir.rfind(sep)?;
    let parent = &data_dir[..i];
    if parent.is_empty() || parent.ends_with(':') {
        return None;
    }
    Some(format!("{parent}{sep}plugin"))
}

/// The two folders from the app's one data-folder rule, with the process's own environment.
pub fn paths() -> Result<PluginPaths, Refusal> {
    paths_with(&|k| std::env::var_os(k))
}

/// The ONE form (ADDENDUM-1 A1): the two folders from [`crate::client::data_dir_from`] over a
/// given environment, so a test sets a throwaway home without touching the test process's own
/// environment. [`paths`] is this with the process's environment. The add-on folder is made from
/// the data folder's TEXT ([`plugin_dir_for`]), so the PC rule is the same on every system.
pub fn paths_with(env: &dyn Fn(&str) -> Option<OsString>) -> Result<PluginPaths, Refusal> {
    let os = Os::HOST;
    let data_dir = crate::client::data_dir_from(env, os == Os::Mac, os == Os::Windows)
        .ok_or(Refusal::NoDataDir)?;
    let text = checks::utf8("data folder", &data_dir)?;
    let plugin = plugin_dir_for(os, text).ok_or(Refusal::NotNormal {
        what: "data folder",
    })?;
    Ok(PluginPaths {
        data_dir: data_dir.clone(),
        plugin_dir: PathBuf::from(plugin),
    })
}

/// The bundled programs' folder: the folder of the running app's own program (REASONED for an
/// installed bundle, where the build places the extra programs beside the main one; PACKAGING
/// confirms).
pub fn default_bin_dir() -> Result<PathBuf, Refusal> {
    let exe = std::env::current_exe().map_err(|_| Refusal::NoProgramsFolder)?;
    exe.parent()
        .map(Path::to_path_buf)
        .ok_or(Refusal::NoProgramsFolder)
}

fn fill(template: &str, bin: &str, data: &str) -> Vec<u8> {
    template
        .replace("@BIN@", &json_escape(bin))
        .replace("@DATA@", &json_escape(data))
        .into_bytes()
}

/// The Mac add-on's files (relative path, bytes) for these two paths (pure).
pub fn render_mac_bytes(bin_dir: &str, data_dir: &str) -> Vec<(&'static str, Vec<u8>)> {
    vec![
        (
            ".claude-plugin/plugin.json",
            MAC_MANIFEST.as_bytes().to_vec(),
        ),
        ("hooks/hooks.json", fill(MAC_HOOKS, bin_dir, data_dir)),
        (".mcp.json", fill(MAC_MCP, bin_dir, data_dir)),
        ("README.md", MAC_README.as_bytes().to_vec()),
    ]
}

/// The PC add-on's files (relative path, bytes) for these two paths (pure). No hooks file.
pub fn render_pc_bytes(bin_dir: &str, data_dir: &str) -> Vec<(&'static str, Vec<u8>)> {
    vec![
        (
            ".claude-plugin/plugin.json",
            PC_MANIFEST.as_bytes().to_vec(),
        ),
        (".mcp.json", fill(PC_MCP, bin_dir, data_dir)),
    ]
}

/// The files for `os` (pure).
pub fn render_bytes(os: Os, bin_dir: &str, data_dir: &str) -> Vec<(&'static str, Vec<u8>)> {
    match os {
        Os::Mac => render_mac_bytes(bin_dir, data_dir),
        Os::Windows => render_pc_bytes(bin_dir, data_dir),
    }
}

/// RULING 5 in order, on this system's disk; nothing is written. `Ok` carries what the walk found.
pub fn check(
    bin_dir: &Path,
    p: &PluginPaths,
    env: &dyn Fn(&str) -> Option<OsString>,
) -> Result<checks::Found, Refusal> {
    check_on(Os::HOST, bin_dir, p, env)
}

fn check_on(
    os: Os,
    bin_dir: &Path,
    p: &PluginPaths,
    env: &dyn Fn(&str) -> Option<OsString>,
) -> Result<checks::Found, Refusal> {
    let inputs = checks::Inputs {
        bin_dir: checks::utf8("programs folder", bin_dir)?,
        data_dir: checks::utf8("data folder", &p.data_dir)?,
        plugin_dir: checks::utf8("add-on folder", &p.plugin_dir)?,
    };
    checks::lexical(os, inputs)?;
    checks::forbidden(&p.plugin_dir, env)?;
    // ADDENDUM-1 A3: the add-on folder is always the data folder's sibling (one rule, so the
    // daemon's `--gate-dir` and `--data-dir` are the pair this render names). A data folder
    // outside the home folder therefore gives an add-on folder outside it, which the walk
    // refuses. The data folder itself is judged as text only (RULING 5.1 to 5.4) and never read,
    // made or walked here: the daemon checks its own data folder when it starts.
    if plugin_dir_for(os, inputs.data_dir).as_deref() != Some(inputs.plugin_dir) {
        return Err(Refusal::NotSibling);
    }
    let found = checks::walk(os, &p.plugin_dir, env)?;
    checks::programs(os, bin_dir)?;
    Ok(found)
}

/// Write this system's add-on into `p.plugin_dir`, baking in `bin_dir` and `p.data_dir`, with the
/// process's own environment.
pub fn render_into(bin_dir: &Path, p: &PluginPaths) -> Result<Rendered, Refusal> {
    render_into_with(bin_dir, p, &|k| std::env::var_os(k))
}

/// [`render_into`] with a given environment (`HOME`, `USERPROFILE`, `CLAUDE_CONFIG_DIR`).
pub fn render_into_with(
    bin_dir: &Path,
    p: &PluginPaths,
    env: &dyn Fn(&str) -> Option<OsString>,
) -> Result<Rendered, Refusal> {
    render_seam(bin_dir, p, env, None)
}

/// The test seam: `fail_after` makes the write fail after that many files.
pub(crate) fn render_seam(
    bin_dir: &Path,
    p: &PluginPaths,
    env: &dyn Fn(&str) -> Option<OsString>,
    fail_after: Option<usize>,
) -> Result<Rendered, Refusal> {
    let os = Os::HOST;
    let found = check_on(os, bin_dir, p, env)?;
    let files = render_bytes(
        os,
        checks::utf8("programs folder", bin_dir)?,
        checks::utf8("data folder", &p.data_dir)?,
    );
    write::write(os, &files, &p.plugin_dir, found, fail_after)
}
