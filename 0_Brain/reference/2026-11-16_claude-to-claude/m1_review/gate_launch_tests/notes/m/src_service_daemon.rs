//! CoAgent's program (`coagentd`) as the app starts it: the folders (RULING 2), the argument
//! vectors (Item 3 (b), RULED UPDATE (2)), the environment (T2), the start, the probe (T1) and
//! the signals (`/bin/kill`, no `libc`, no `unsafe`: W-12).

use std::ffi::OsString;
use std::fs;
use std::path::{Path, PathBuf};
use std::process::{Child, Command, Stdio};

use serde::Deserialize;
use serde_json::Value;

use super::Ask;
use crate::client::{ClientError, Request};
use crate::settings::{Settings, GLOB_CHARACTERS};

/// The folders the app's services use.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Layout {
    /// `<CoAgent>`: the data folder's parent.
    pub coagent: PathBuf,
    /// `<CoAgent>/data`, the daemon's `--data-dir` (never written by the app).
    pub data: PathBuf,
    /// `<CoAgent>/plugin`, the add-on renderer's folder (never written here).
    pub plugin: PathBuf,
    /// The bundled programs' folder (`coagentd`, `coagent`, `coagent-hook`, `coagent-mcp`).
    pub bin: PathBuf,
}

impl Layout {
    /// The layout for a CoAgent folder and a programs folder (pure).
    pub fn new(coagent: PathBuf, bin: PathBuf) -> Layout {
        Layout {
            data: coagent.join("data"),
            plugin: coagent.join("plugin"),
            coagent,
            bin,
        }
    }

    /// The layout from the app's one data-folder rule (`plugin::paths_with`) over `env`.
    pub fn from_env(
        env: &dyn Fn(&str) -> Option<OsString>,
        bin: PathBuf,
    ) -> Result<Layout, StartError> {
        let p = crate::plugin::paths_with(env).map_err(|_| StartError::NoDataDir)?;
        let coagent = p
            .data_dir
            .parent()
            .map(Path::to_path_buf)
            .ok_or(StartError::NoDataDir)?;
        Ok(Layout {
            coagent,
            data: p.data_dir,
            plugin: p.plugin_dir,
            bin,
        })
    }

    /// `<CoAgent>/service` (records and logs).
    pub fn service_dir(&self) -> PathBuf {
        self.coagent.join("service")
    }

    /// `<CoAgent>/relay` (the relay's identity, Mac).
    pub fn relay_dir(&self) -> PathBuf {
        self.coagent.join("relay")
    }

    /// The daemon program.
    pub fn coagentd(&self) -> PathBuf {
        self.bin.join(if cfg!(windows) {
            "coagentd.exe"
        } else {
            "coagentd"
        })
    }

    /// The command-line program (the relay).
    pub fn coagent(&self) -> PathBuf {
        self.bin.join(if cfg!(windows) {
            "coagent.exe"
        } else {
            "coagent"
        })
    }
}

/// The daemon's stderr log in `<service>`.
pub const LOG: &str = "coagentd.log";
/// The previous start's log.
pub const LOG_OLD: &str = "coagentd.log.1";

/// Why the daemon was not started (each maps to one state line).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum StartError {
    /// No home folder in the environment (the gate needs `HOME`, W-1).
    NoHome,
    /// No data folder for this system.
    NoDataDir,
    /// A folder of the app's (`<CoAgent>`, `service`, `relay`) is a link, not a folder, someone
    /// else's, writable by others, or could not be made.
    Folder,
    /// No settings yet, or settings that cannot be used (T11 11a, 11b).
    NeedSettings,
    /// The work folder is missing or not a folder (T11 11c).
    WorkFolderMissing,
    /// A gate folder holds a character the gate cannot match exactly (W-15).
    GlobCharacter,
    /// The program is missing or cannot be run (T2 2f).
    ProgramMissing,
    /// It exited before answering (T2 2c-2e); the code if it had one.
    Exited(Option<i32>),
    /// It is alive but did not answer within the bound (T2 2g).
    NotReady,
    /// It answered without its check or its log (T2 2b).
    Unchecked,
    /// Another daemon answers on the data folder (T1 1c).
    Foreign,
    /// Something holds the data folder's connection but does not answer (T1 1d).
    NoAnswer,
    /// A file of the app's in `<CoAgent>/service` is a link or not a plain file (ADDENDUM-3 N7).
    LogFile,
}

impl StartError {
    /// The state line.
    pub fn line(self) -> super::state::Line {
        use super::state::Line;
        match self {
            StartError::NeedSettings => Line::NeedSettings,
            StartError::WorkFolderMissing => Line::WorkFolderMissing,
            StartError::ProgramMissing => Line::ProgramMissing,
            StartError::Foreign => Line::RunningOutsideUnchecked,
            StartError::NoAnswer | StartError::NotReady => Line::NoAnswer,
            StartError::LogFile => Line::FileRefused,
            _ => Line::CouldNotStart,
        }
    }
}

/// The Mac daemon's arguments, in the plan's order: `--data-dir <data> --gate --workspace <ws>
/// [--exclude '<ws>/<sub>/**'] --gate-dir <CoAgent> --gate-dir <bin> --audit --idle-exit-secs never
/// [--relay-url <u> --relay-pin <p>]`. The exclusion keeps the literal `<ws>` (W-14).
pub fn mac_args(l: &Layout, s: &Settings, relay: Option<(&str, &str)>) -> Vec<OsString> {
    let mut a: Vec<OsString> = vec![
        "--data-dir".into(),
        l.data.clone().into(),
        "--gate".into(),
        "--workspace".into(),
        s.workspace.clone().into(),
    ];
    if let Some(sub) = &s.exclude {
        a.push("--exclude".into());
        a.push(format!("<ws>/{sub}/**").into());
    }
    a.extend([
        "--gate-dir".into(),
        l.coagent.clone().into(),
        "--gate-dir".into(),
        l.bin.clone().into(),
        "--audit".into(),
        "--idle-exit-secs".into(),
        "never".into(),
    ]);
    if let Some((u, p)) = relay {
        a.extend([
            "--relay-url".into(),
            u.into(),
            "--relay-pin".into(),
            p.into(),
        ]);
    }
    a
}

/// The PC daemon's arguments: no gate, no log, no relay (W-1: refused on Windows).
pub fn pc_args(l: &Layout) -> Vec<OsString> {
    vec![
        "--data-dir".into(),
        l.data.clone().into(),
        "--idle-exit-secs".into(),
        "never".into(),
    ]
}

/// The Mac daemon's whole environment: `HOME` (refused if absent or empty), `PATH`, and `TMPDIR`
/// when set.
pub fn mac_env(
    env: &dyn Fn(&str) -> Option<OsString>,
) -> Result<Vec<(OsString, OsString)>, StartError> {
    let home = env("HOME")
        .filter(|h| !h.is_empty())
        .ok_or(StartError::NoHome)?;
    let mut v = vec![
        (OsString::from("HOME"), home),
        (OsString::from("PATH"), OsString::from("/usr/bin:/bin")),
    ];
    if let Some(t) = env("TMPDIR").filter(|t| !t.is_empty()) {
        v.push((OsString::from("TMPDIR"), t));
    }
    Ok(v)
}

/// The gate folders' character rule (W-15): `Err` if either holds `\ [ ] { } * ?`.
pub fn gate_folders_plain(l: &Layout) -> Result<(), StartError> {
    for p in [&l.coagent, &l.bin] {
        let t = p.to_str().ok_or(StartError::GlobCharacter)?;
        if t.contains(GLOB_CHARACTERS) {
            return Err(StartError::GlobCharacter);
        }
    }
    Ok(())
}

/// The user's own id (`/usr/bin/id -u`, read once per run; no `libc`).
#[cfg(unix)]
pub fn own_uid() -> Option<u32> {
    static UID: std::sync::OnceLock<Option<u32>> = std::sync::OnceLock::new();
    *UID.get_or_init(read_uid)
}

#[cfg(unix)]
fn read_uid() -> Option<u32> {
    let o = Command::new("/usr/bin/id")
        .arg("-u")
        .env_clear()
        .stdin(Stdio::null())
        .stderr(Stdio::null())
        .output()
        .ok()?;
    String::from_utf8(o.stdout).ok()?.trim().parse().ok()
}

/// Make `p` one level (mode `mode`) if absent and its parent is a folder; if present it must be
/// a real folder (not a link) owned by the user, not writable by group or others, and, when
/// `exact` is set, exactly `mode`. Never repaired, never chmod-ed.
pub fn ensure_dir(p: &Path, mode: u32, exact: bool) -> Result<(), StartError> {
    match fs::symlink_metadata(p) {
        Err(e) if e.kind() == std::io::ErrorKind::NotFound => {
            let parent_ok = p
                .parent()
                .and_then(|q| fs::metadata(q).ok())
                .map(|m| m.is_dir())
                .unwrap_or(false);
            if !parent_ok {
                return Err(StartError::Folder);
            }
            let mut b = fs::DirBuilder::new();
            #[cfg(unix)]
            {
                use std::os::unix::fs::DirBuilderExt;
                b.mode(mode);
            }
            b.create(p).map_err(|_| StartError::Folder)?;
            // ADDENDUM-5 R-N2: no chmod by name after the create (a link swapped in between would
            // be followed); the process's umask can only narrow `mode`, and the check below then
            // holds the made folder to the same rules as one found.
            ensure_dir(p, mode, exact)
        }
        Err(_) => Err(StartError::Folder),
        Ok(m) => {
            if !m.file_type().is_dir() {
                return Err(StartError::Folder);
            }
            #[cfg(unix)]
            {
                use std::os::unix::fs::MetadataExt;
                if Some(m.uid()) != own_uid() {
                    return Err(StartError::Folder);
                }
                let bits = m.mode() & 0o777;
                if bits & 0o022 != 0 || (exact && bits != mode) {
                    return Err(StartError::Folder);
                }
            }
            #[cfg(not(unix))]
            let _ = (mode, exact);
            Ok(())
        }
    }
}

/// `<CoAgent>` (W-2: the daemon makes its data folder one level only) and `<CoAgent>/service`.
pub fn ensure_folders(l: &Layout) -> Result<(), StartError> {
    ensure_dir(&l.coagent, 0o700, false)?;
    ensure_dir(&l.service_dir(), 0o700, false)
}

/// Start the daemon with `args` (T2): stdin and stdout to nothing, stderr to
/// `<service>/coagentd.log` (the previous log renamed to `coagentd.log.1` first). Mac: the
/// environment is exactly `envs`; working folder `/`. PC: inherited, no console window (W-13).
pub fn spawn(
    l: &Layout,
    args: &[OsString],
    envs: Option<&[(OsString, OsString)]>,
) -> Result<Child, StartError> {
    let prog = l.coagentd();
    if !fs::metadata(&prog).map(|m| m.is_file()).unwrap_or(false) {
        return Err(StartError::ProgramMissing);
    }
    let sd = l.service_dir();
    // ADDENDUM-5 R-N2: `<CoAgent>` and `service/` checked before the rename and the open.
    super::record::folders_ok(&sd, 1).map_err(|_| StartError::LogFile)?;
    let log = sd.join(LOG);
    let old = sd.join(LOG_OLD);
    // Renamed only between two plain files (a link at either name is never replaced or
    // followed; the open below then refuses a link at the log's own name).
    if fs::symlink_metadata(&log)
        .map(|m| m.file_type().is_file())
        .unwrap_or(false)
        && super::record::absent_or_plain(&old)
    {
        let _ = fs::rename(&log, &old);
    }
    // ADDENDUM-3 N7: never written through a link (a link here is refused, nothing started).
    let err = super::record::open_log(&log).map_err(|_| StartError::LogFile)?;
    let mut c = Command::new(&prog);
    c.args(args)
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(err);
    if let Some(e) = envs {
        c.env_clear()
            .envs(e.iter().map(|(k, v)| (k, v)))
            .current_dir("/");
    }
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        // CREATE_NO_WINDOW (W-13; NOT compiled or run on Windows by this lane).
        c.creation_flags(0x0800_0000);
    }
    c.spawn().map_err(|_| StartError::ProgramMissing)
}

/// What one status answer tells the app.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub struct Status {
    /// The daemon's own process id.
    pub pid: u32,
    /// Its check is on.
    pub checked: bool,
    /// Its audit log is on (the field is present only with `--audit`).
    pub audit: bool,
    /// A session is live (not ended).
    pub live: bool,
    /// An invitation waits for the other machine.
    pub waiting: bool,
    /// Which session the daemon holds (a fixed hash of its id; 0: none). Two answers with the
    /// same non-zero value name the same session (the 10-minute mark of a failed filing is kept
    /// for that session only: ADDENDUM-3 point 4).
    pub session: u64,
}

#[derive(Deserialize)]
struct SessionBits {
    #[serde(default)]
    session_id: Option<String>,
}

#[derive(Deserialize)]
struct StatusBits {
    pid: u32,
    #[serde(default)]
    gate: Option<String>,
    #[serde(default)]
    audit: Option<Value>,
    #[serde(default)]
    session: Option<SessionBits>,
}

/// FNV-1a of a session id (0 is kept for "none").
fn session_key(id: &str) -> u64 {
    let mut h: u64 = 0xcbf2_9ce4_8422_2325;
    for b in id.bytes() {
        h ^= u64::from(b);
        h = h.wrapping_mul(0x0100_0000_01b3);
    }
    h.max(1)
}

/// The answer of one status request.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Probe {
    /// It answered.
    Up(Status),
    /// Nothing accepts the connection.
    NotRunning,
    /// Something accepts it but gives no usable answer (or refuses the status request).
    NoAnswer,
    /// No data folder or no connection name.
    NoDataDir,
}

/// Read a status answer (pure).
pub fn status_of(r: &Value) -> Option<Status> {
    let b: StatusBits = serde_json::from_value(r.clone()).ok()?;
    let v = crate::views::status_view(r);
    Some(Status {
        pid: b.pid,
        checked: b.gate.as_deref() == Some("on"),
        audit: b.audit.map(|a| !a.is_null()).unwrap_or(false),
        live: v.session_live,
        waiting: v.invitation_waiting,
        session: b
            .session
            .and_then(|x| x.session_id)
            .map(|id| session_key(&id))
            .unwrap_or(0),
    })
}

/// One status request (T1's probe).
pub fn probe(ask: &dyn Ask) -> Probe {
    match ask.ask(&Request::Status) {
        Ok(r) => match status_of(&r) {
            Some(s) => Probe::Up(s),
            None => Probe::NoAnswer,
        },
        Err(ClientError::NotRunning) => Probe::NotRunning,
        Err(ClientError::NoDataDir) | Err(ClientError::NoName) => Probe::NoDataDir,
        Err(_) => Probe::NoAnswer,
    }
}

/// Whether process `pid` runs: it exists (`/bin/ps -p`) and is not a zombie (an exited process
/// its parent has not yet waited for; state `Z`).
#[cfg(unix)]
pub fn alive(pid: u32) -> bool {
    Command::new("/bin/ps")
        .args(["-p", &pid.to_string(), "-o", "stat="])
        .env_clear()
        .stdin(Stdio::null())
        .stderr(Stdio::null())
        .output()
        .map(|o| {
            let s = String::from_utf8_lossy(&o.stdout);
            let s = s.trim();
            o.status.success() && !s.is_empty() && !s.starts_with('Z')
        })
        .unwrap_or(false)
}

/// Send `sig` (`TERM` or `KILL`) to `pid` with `/bin/kill`.
#[cfg(unix)]
pub fn signal(pid: u32, sig: &str) -> bool {
    Command::new("/bin/kill")
        .args([format!("-{sig}"), pid.to_string()])
        .env_clear()
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(Stdio::null())
        .status()
        .map(|s| s.success())
        .unwrap_or(false)
}

/// The argument text of `pid` (`/bin/ps -p <pid> -o args=`), if it exists.
#[cfg(unix)]
pub fn args_of(pid: u32) -> Option<String> {
    let o = Command::new("/bin/ps")
        .args(["-p", &pid.to_string(), "-o", "args="])
        .env_clear()
        .stdin(Stdio::null())
        .stderr(Stdio::null())
        .output()
        .ok()?;
    if !o.status.success() {
        return None;
    }
    String::from_utf8(o.stdout)
        .ok()
        .map(|s| s.trim_end().to_string())
}

/// Whether process `pid` runs exactly `program args…` (ADDENDUM-3 N1): `/bin/ps -p <pid> -o
/// args=` (never truncated when not printing to a terminal) compared byte for byte with the
/// program's path and the arguments joined by single spaces.
#[cfg(unix)]
pub fn runs_exactly(pid: u32, program: &Path, args: &[String]) -> bool {
    let mut want = program.display().to_string();
    for a in args {
        want.push(' ');
        want.push_str(a);
    }
    args_of(pid).map(|got| got == want).unwrap_or(false)
}

/// Text of an argument vector for the record (paths are UTF-8 by the checks before).
pub fn texts(args: &[OsString]) -> Vec<String> {
    args.iter()
        .map(|a| a.to_string_lossy().into_owned())
        .collect()
}
