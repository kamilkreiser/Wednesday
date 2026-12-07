//! CoAgent's programs as the app starts and stops them (lane SERVICES). One [`Service`] value,
//! managed by Tauri, holds the daemon the app started (or adopted), the relay, and a
//! `tokio::sync::Mutex` that serialises every start, stop and session step (so two stop requests
//! can never race, W-5). Every function that touches the disk or the environment takes them as
//! arguments ([`Config`]), so a test passes a throwaway home and never reads the process's own.
//!
//! * App start ([`Service::start`]): a relay left by a killed app is stopped (RULING 7), then one
//!   status probe decides (T1): nothing there → start (Mac: only with valid settings and
//!   [`Between::Running`]; PC: always); adoptable (its pid is `service/daemon.json`'s, its gate
//!   and audit log are on, and it runs exactly the arguments the app would give it now) →
//!   adopted; anything else → left alone, never stopped or sent anything, and shown as not the
//!   app's from the probe that meets it: every action's own, or the held daemon's periodic one
//!   (ADDENDUM-5, ADDENDUM-8); no usable answer → no daemon started over it here (`classify`),
//!   at the held daemon's death or an adopted one's third missed probe (`died`), or after a
//!   refused stop (`stop_ours`). Recorded in BACKLOG, not closed: Start session (8g) starts one
//!   when the app holds none even if the probe after the relay's start got no usable answer;
//!   and no start probes first, so a holder that takes the name after the last probe (as
//!   between a stop and the start in 8g, End's restart and reload) gets one started over it.
//! * The Mac daemon gets the gate, the audit log, the work folder of `settings.json`, one
//!   `--gate-dir <CoAgent>` and one `--gate-dir <bundled programs>`; the PC daemon none of them.
//! * Session start (T8, Mac): the relay on the home address (port 7443), then the daemon with the
//!   relay's url and fingerprint (restarted only when they differ). Session end (T9): seal, `end`,
//!   relay. Quit (T5, RULED point 2): refused while a session is live or an invitation waits.
//!   Logout (T6, ADDENDUM-1): the relay stopped and one stop request to our daemon; nothing filed.

pub mod daemon;
pub mod login;
pub mod record;
pub mod relay;
pub mod session;
pub mod settings_file;
pub mod state;
pub mod uninstall;

use std::collections::VecDeque;
use std::ffi::OsString;
use std::path::Path;
use std::process::ExitStatus;
use std::sync::atomic::{AtomicBool, AtomicU32, Ordering};
use std::sync::{Arc, Condvar, Mutex, Weak};
use std::time::{Duration, Instant};

use serde_json::Value;

use crate::client::{Client, ClientError, Request};
use daemon::{Layout, Probe, StartError, Status};
use record::DaemonRecord;
use relay::{AddrError, RelayChild};
use state::Line;

/// A daemon request answered synchronously (the service runs on its own threads, never on an
/// async task).
pub trait Ask: Send + Sync {
    /// One request, one answer.
    fn ask(&self, r: &Request) -> Result<Value, ClientError>;
}

impl Ask for Client {
    fn ask(&self, r: &Request) -> Result<Value, ClientError> {
        match tokio::runtime::Builder::new_current_thread()
            .enable_all()
            .build()
        {
            Ok(rt) => rt.block_on(self.call(r)),
            Err(_) => Err(ClientError::NoAnswer),
        }
    }
}

/// When the Mac daemon runs (RULING 4; the owner's card on it is open).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Between {
    /// (a) Whenever the app runs and the settings are valid; the relay only during a session.
    Running,
    /// (b) Only during a session: started after the relay at Start session, stopped at its end.
    Stopped,
}

/// The arm in use: (a), as RULED ("Build both behind the one constant as proposed, set to (a)").
pub const BETWEEN: Between = Between::Running;

/// Where the relay listens.
///
/// THE TEST SEAM (ADDENDUM-2 A5). RULING 8 refuses a loopback home address, so the integration
/// tests reach the relay on loopback through [`Listen::Fixed`] alone. It is reachable only by
/// Rust code that builds a [`Config`] itself: the app builds its one `Config` in
/// [`Config::for_app`] with [`Listen::HomeNetwork`]; no Tauri command takes a `Config` or a
/// `Listen`, `settings.json` has no such field, and no environment variable is read for it. A
/// `Fixed` address other than `127.0.0.1:<port>` is refused. `tests/sv_seam_is_test_only.rs`
/// checks all of this in the source.
pub enum Listen {
    /// The app: the address of `en0` (RULING 8), port 7443.
    HomeNetwork,
    /// Tests only: `127.0.0.1:<port>` (anything else is refused).
    #[doc(hidden)]
    Fixed(String),
}

/// The bound on restarts after the daemon stopped by itself (T3: at most 2 in 10 minutes).
pub const RESTARTS: (usize, Duration) = (2, Duration::from_secs(600));
/// T2: the daemon must answer within this.
pub const READY_WAIT: Duration = Duration::from_secs(15);
/// T4: the wait for the exit after the stop request.
pub const EXIT_WAIT: Duration = Duration::from_secs(10);
/// T9 9d: the window in which a second End ends without filing.
pub const SEAL_RETRY: Duration = Duration::from_secs(600);

/// T5's bound on the whole Quit.
pub const QUIT_BOUND: Duration = Duration::from_secs(30);

/// The plain words Quit answers while a session is live (RULED point 2).
pub const QUIT_LIVE: &str =
    "A session is live. End the session first (End session), then quit CoAgent.";
/// The plain words Quit answers while a pairing waits (ADDENDUM-2 B2: refused too; no Quit path
/// sends `end`).
pub const QUIT_WAITING: &str =
    "A link to the other computer is being made: cancel it or let it finish first, then quit CoAgent.";

/// An environment reader (the app: the process's own; tests: a throwaway home's).
pub type EnvFn = Box<dyn Fn(&str) -> Option<OsString> + Send + Sync>;
/// The state-line callback (the tray).
pub type LineFn = Box<dyn Fn(Line) + Send + Sync>;

/// Everything the service needs, passed in.
pub struct Config {
    /// The folders.
    pub layout: Layout,
    /// The environment (the app: the process's own; tests: a throwaway home).
    pub env: EnvFn,
    /// The Mac rules (gate, audit, relay) or the PC's.
    pub mac: bool,
    /// [`BETWEEN`] in the app; tests run both arms.
    pub between: Between,
    /// [`Listen::HomeNetwork`] in the app.
    pub listen: Listen,
    /// The `ipconfig getifaddr en0` runner ([`relay::ipconfig_en0`] in the app).
    pub address: Box<dyn Fn() -> Result<String, AddrError> + Send + Sync>,
    /// [`RESTARTS`] in the app.
    pub restarts: (usize, Duration),
    /// How often the held daemon is probed, started or adopted (10 s in the app; the name is from
    /// when only an adopted one was).
    pub adopted_probe: Duration,
    /// How often a silent one is probed again, three times at most (5 s in the app).
    pub silent_probe: Duration,
}

impl Config {
    /// The app's configuration: the process's environment, `plugin::default_bin_dir()`.
    pub fn for_app() -> Result<Config, StartError> {
        let bin = crate::plugin::default_bin_dir().map_err(|_| StartError::ProgramMissing)?;
        let env = |k: &str| std::env::var_os(k);
        let layout = Layout::from_env(&env, bin)?;
        Ok(Config {
            layout,
            env: Box::new(env),
            mac: cfg!(target_os = "macos"),
            between: BETWEEN,
            listen: Listen::HomeNetwork,
            address: Box::new(relay::ipconfig_en0),
            restarts: RESTARTS,
            adopted_probe: Duration::from_secs(10),
            silent_probe: Duration::from_secs(5),
        })
    }
}

/// The exit of a daemon the app started in this run, seen by its watcher thread.
struct Watch {
    exit: Mutex<Option<ExitStatus>>,
    cv: Condvar,
    /// The app asked it to stop (or gave up on it): its exit is not a death to restart after.
    asked: AtomicBool,
}

impl Watch {
    fn wait_exit(&self, t: Duration) -> bool {
        let g = self.exit.lock().unwrap_or_else(|e| e.into_inner());
        let (g, _) = self
            .cv
            .wait_timeout_while(g, t, |e| e.is_none())
            .unwrap_or_else(|e| e.into_inner());
        g.is_some()
    }
    fn exited(&self) -> Option<ExitStatus> {
        *self.exit.lock().unwrap_or_else(|e| e.into_inner())
    }
}

/// The daemon the app owns.
struct Ours {
    /// Its own pid (the status answer's).
    pid: u32,
    /// Set when the app started it in this run.
    watch: Option<Arc<Watch>>,
    /// Its relay flags.
    relay: Option<(String, String)>,
}

/// What [`Service::held_now`] found.
enum Held {
    /// The daemon this app holds answers (its status).
    Yes(Status),
    /// Another daemon answers; it went through the "not ours" path.
    Stranger,
    /// Nothing usable answers (not running, no answer, no data folder).
    Nothing,
}

enum Owner {
    /// Nothing known running.
    None,
    /// Ours (started or adopted).
    Ours(Ours),
    /// Started outside the app.
    Foreign,
    /// Something holds the connection without answering.
    Silent,
}

struct St {
    owner: Owner,
    /// Increased at every change of daemon, so a stale watcher does nothing.
    gen: u64,
    relay: Option<RelayChild>,
    relay_gen: u64,
    relay_restarts: VecDeque<Instant>,
    restarts: VecDeque<Instant>,
    restart_at_end: bool,
    /// T9 9d: when a filing failed, and for which session ([`Status::session`]; ADDENDUM-3
    /// point 4: the mark belongs to that session only and is cleared at Start session).
    seal_failed: Option<(Instant, u64)>,
    /// Quit or the logout stop ran: nothing is started again.
    done: bool,
}

struct Inner {
    /// Set when the app could not find its folders or programs ([`Service::for_app`]): every
    /// step answers it and nothing is started.
    broken: Option<StartError>,
    /// Quit is running or ran: the logout stop does nothing (ADDENDUM-1 point 4).
    quitting: AtomicBool,
    /// The pid of the last daemon sent the stop request: at most ONE per daemon, whichever path
    /// (stop, Quit, logout, its busy branch) sends it (W-5; ADDENDUM-3 N13 and the Minors).
    shutdown_sent: AtomicU32,
    cfg: Config,
    client: Client,
    st: tokio::sync::Mutex<St>,
    line: Mutex<Line>,
    notify: Mutex<Option<LineFn>>,
}

/// The app's services (cheap to clone; one per app).
#[derive(Clone)]
pub struct Service {
    inner: Arc<Inner>,
}

/// What Quit may do (T5).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum QuitOutcome {
    /// Everything of the app's is stopped or left as recorded: the app may exit.
    Exit,
    /// Refused, with the plain words to show.
    Refused(&'static str),
}

impl Service {
    /// A service over `cfg`; nothing is started until [`Service::start`].
    pub fn new(cfg: Config) -> Service {
        Service::make(cfg, None)
    }

    /// The app's service (`Config::for_app`); if the folders or programs cannot be found, a
    /// service that starts nothing and says so.
    pub fn for_app() -> Service {
        let s = Service::for_app_inner();
        // The app's ONE service, for the tray's and the page's "File away the log" (ADDENDUM-6 C1).
        let _ = APP_SERVICE.set(Arc::downgrade(&s.inner));
        s
    }

    /// The app's one service, once [`Service::for_app`] made it.
    pub fn app() -> Option<Service> {
        APP_SERVICE
            .get()
            .and_then(Weak::upgrade)
            .map(|inner| Service { inner })
    }

    /// ADDENDUM-6 C1 (the check's Note N5): "File away the log" (the tray item and the page's
    /// command) sends the filing request ONLY to the daemon this app holds (or one adoptable
    /// under the three conditions) and only while its session is live. Any other daemon: the one
    /// plain "not ours" sentence, nothing sent.
    pub fn file_log(&self) -> Result<bool, String> {
        if self.inner.broken.is_some() {
            return Err(Line::NoFolders.text().into());
        }
        let mut st = self.inner.st.blocking_lock();
        let st = &mut *st;
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        match daemon::probe(&self.inner.client) {
            Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => {
                self.log("File away the log refused: the daemon answering was not started by this app; nothing was sent to it");
                self.found(st, s);
                Err(END_NOT_OURS.into())
            }
            Probe::Up(s) if s.live => self
                .inner
                .client
                .ask(&Request::AuditSeal)
                .map(|_| true)
                .map_err(|e| e.to_string()),
            _ => Err(NO_SESSION_TO_FILE.into()),
        }
    }

    /// ADDENDUM-12: the ONE check before every request of the page (its status, invitation,
    /// join, Activity and Verify commands, and the tray's session check). The outer `Err` is a
    /// refusal in the line's own words; the inner result is the client's answer, as the page's
    /// command had it before. Under the lock, one status request: no usable answer → that answer,
    /// nothing more sent. The daemon this app holds (or one it adopts now) → the page's request
    /// is sent once, after the lock is released (a status request is answered with the reply
    /// already read). Any other daemon: the first time, [`Service::found`]: the "not ours" line,
    /// nothing more sent; a repeat over a program already not ours: the same refusal without
    /// `found`, nothing logged (the page polls), the line set again only if another line stands.
    pub fn page_ask(&self, req: &Request) -> Result<Result<Value, ClientError>, String> {
        if self.inner.broken.is_some() {
            return Err(Line::NoFolders.text().into());
        }
        let reply = {
            let mut st = self.inner.st.blocking_lock();
            let st = &mut *st;
            let reply = match self.inner.client.ask(&Request::Status) {
                Ok(r) => r,
                Err(e) => return Ok(Err(e)),
            };
            let Some(s) = daemon::status_of(&reply) else {
                return Ok(Err(ClientError::Unreadable));
            };
            if !Service::held(st, &s) {
                if matches!(st.owner, Owner::Foreign) {
                    // A repeat: adopted only if it has become adoptable; else refused with no
                    // log line, the line set again only if another line stands.
                    let rec: Option<DaemonRecord> =
                        record::read(&self.sd(), record::DAEMON).ok().flatten();
                    if rec.is_none() || self.adoptable(&s, rec.as_ref()).is_err() {
                        if self.line() != Line::RunningOutsideUnchecked {
                            self.set_line(Line::RunningOutsideUnchecked);
                        }
                        return Err(Line::RunningOutsideUnchecked.text().into());
                    }
                }
                if !self.found(st, s) {
                    self.log("a request of the page was refused: the daemon answering was not started by this app; nothing more was sent to it");
                    return Err(Line::RunningOutsideUnchecked.text().into());
                }
                if !Service::held(st, &s) {
                    return Ok(Err(ClientError::NotRunning));
                }
            }
            reply
        };
        if matches!(req, Request::Status) {
            return Ok(Ok(reply));
        }
        Ok(self.inner.client.ask(req))
    }

    fn for_app_inner() -> Service {
        match Config::for_app() {
            Ok(c) => Service::new(c),
            Err(e) => {
                let env = |_: &str| None;
                Service::make(
                    Config {
                        layout: Layout::new(Default::default(), Default::default()),
                        env: Box::new(env),
                        mac: cfg!(target_os = "macos"),
                        between: BETWEEN,
                        listen: Listen::HomeNetwork,
                        address: Box::new(|| Err(AddrError::Command)),
                        restarts: RESTARTS,
                        adopted_probe: Duration::from_secs(10),
                        silent_probe: Duration::from_secs(5),
                    },
                    Some(e),
                )
            }
        }
    }

    fn make(cfg: Config, broken: Option<StartError>) -> Service {
        let client = Client::new(Some(cfg.layout.data.clone()));
        Service {
            inner: Arc::new(Inner {
                broken,
                quitting: AtomicBool::new(false),
                shutdown_sent: AtomicU32::new(0),
                cfg,
                client,
                st: tokio::sync::Mutex::new(St {
                    owner: Owner::None,
                    gen: 0,
                    relay: None,
                    relay_gen: 0,
                    relay_restarts: VecDeque::new(),
                    restarts: VecDeque::new(),
                    restart_at_end: false,
                    seal_failed: None,
                    done: false,
                }),
                line: Mutex::new(Line::Starting),
                notify: Mutex::new(None),
            }),
        }
    }

    /// The layout in use.
    pub fn layout(&self) -> &Layout {
        &self.inner.cfg.layout
    }

    /// The current state line.
    pub fn line(&self) -> Line {
        *self.inner.line.lock().unwrap_or_else(|e| e.into_inner())
    }

    /// Call `f` with every new state line (the tray).
    pub fn on_line(&self, f: LineFn) {
        let l = self.line();
        f(l);
        *self.inner.notify.lock().unwrap_or_else(|e| e.into_inner()) = Some(f);
    }

    fn set_line(&self, l: Line) {
        *self.inner.line.lock().unwrap_or_else(|e| e.into_inner()) = l;
        if let Some(f) = self
            .inner
            .notify
            .lock()
            .unwrap_or_else(|e| e.into_inner())
            .as_ref()
        {
            f(l);
        }
    }

    fn log(&self, what: &str) {
        state::log(&self.inner.cfg.layout.service_dir(), what);
    }

    fn sd(&self) -> std::path::PathBuf {
        self.inner.cfg.layout.service_dir()
    }

    /// The pid of the daemon the app owns, if any (tests).
    pub fn daemon_pid(&self) -> Option<u32> {
        match &self.inner.st.blocking_lock().owner {
            Owner::Ours(o) => Some(o.pid),
            _ => None,
        }
    }

    /// The pid of the relay, if running (tests).
    pub fn relay_pid(&self) -> Option<u32> {
        self.inner
            .st
            .blocking_lock()
            .relay
            .as_ref()
            .map(|r| r.child.id())
    }

    /// Whether the app regards the daemon answering as foreign (tests).
    pub fn foreign(&self) -> bool {
        matches!(self.inner.st.blocking_lock().owner, Owner::Foreign)
    }

    // ---- App start (RULING 7, T1) -------------------------------------------------------------

    /// App start: reap a left-over relay, make the folders, then T1. Answers the state line.
    pub fn start(&self) -> Line {
        if self.inner.broken.is_some() {
            self.set_line(Line::NoFolders);
            return self.line();
        }
        let mut st = self.inner.st.blocking_lock();
        let l = &self.inner.cfg.layout;
        if let Err(e) = daemon::ensure_folders(l) {
            // No records can be read or written: nothing more is done.
            self.set_line(e.line());
            return self.line();
        }
        // ADDENDUM-3 N7, ADDENDUM-5 R-N2: nothing is written and nothing is started.
        if self.guard().is_err() {
            self.set_line(Line::FileRefused);
            return self.line();
        }
        #[cfg(unix)]
        let reaped = self.inner.cfg.mac && relay::reap(l) == relay::Reaped::Stopped;
        #[cfg(not(unix))]
        let reaped = false;
        self.classify(&mut st, true);
        if reaped {
            // Said last, so the owner sees it; the daemon's state is in the log.
            self.log("a relay left by an earlier run of the app was stopped (RULING 7)");
            if self.line() != Line::RunningOutsideUnchecked {
                self.set_line(Line::LeftoverRelayStopped);
            }
        }
        self.line()
    }

    /// T1 on the current probe. `at_start`: the app has just started (a live session found is
    /// one left open from before).
    fn classify(&self, st: &mut St, at_start: bool) {
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        match daemon::probe(&self.inner.client) {
            Probe::Up(s) => match self.adoptable(&s, rec.as_ref()) {
                Ok(()) => {
                    let r = rec.unwrap_or_else(|| unreachable!());
                    self.adopt(st, s, r, at_start);
                }
                Err(why) => self.not_ours(st, &s, why),
            },
            Probe::NotRunning => {
                // The recorded daemon is gone; its relay flags are kept for the next start (T10 Y).
                let flags = rec
                    .as_ref()
                    .and_then(|r| Some((r.relay_url.clone()?, r.relay_pin.clone()?)));
                if rec.is_some() {
                    record::remove(&self.sd(), record::DAEMON);
                }
                st.gen += 1;
                st.owner = Owner::None;
                if !self.inner.cfg.mac || self.inner.cfg.between == Between::Running {
                    match self.start_daemon(st, flags) {
                        Err(e) => self.set_line(e.line()),
                        Ok(()) => {
                            // ADDENDUM-1 point 2: a session kept on disk from before (the machine
                            // went down, or the app was killed) is said so at start.
                            if at_start {
                                if let Held::Yes(s) = self.held_now(st) {
                                    if s.live {
                                        self.log("the daemon holds a session from before this start; it was not filed away");
                                        self.set_line(Line::SessionLeftOpen);
                                    }
                                }
                            }
                        }
                    }
                } else {
                    self.set_line(Line::WaitsForSession);
                }
            }
            Probe::NoAnswer => {
                st.gen += 1;
                st.owner = Owner::Silent;
                self.log("something holds the data folder's connection without answering; nothing started");
                self.set_line(Line::NoAnswer);
                self.probe_silent(st.gen);
            }
            Probe::NoDataDir => {
                self.set_line(Line::CouldNotStart);
            }
        }
    }

    /// ADDENDUM-4 points 1-2 (correcting ADDENDUM-3 N1): a daemon answering is adoptable as the
    /// app's own only when (i) its pid (from `status`) is the one in `service/daemon.json`, (ii)
    /// on the Mac `status` shows its check (the gate) and its audit log on, and (iii) the running
    /// process's own argument text, read from the system (`/bin/ps -p <pid> -o args=`), equals
    /// exactly the text this app would start now: the program's path and the arguments the
    /// current settings give (with the relay flags of the record), joined by single spaces. The
    /// record alone proves nothing (any program of the same user can write it). PC: (i) and the
    /// PC vector; the process's text is read the same way where `/bin/ps` exists (not on
    /// Windows: there the record's arguments are compared instead; NOT TYPE-CHECKED, UNRUN).
    /// `Err`: why not (for the log).
    fn adoptable(&self, s: &Status, rec: Option<&DaemonRecord>) -> Result<(), &'static str> {
        let r = rec
            .filter(|r| r.pid == s.pid)
            .ok_or("its pid is not the one this app recorded")?;
        let want = if self.inner.cfg.mac {
            if !s.checked {
                return Err("its check is off");
            }
            if !s.audit {
                return Err("its audit log is off");
            }
            let relay = r.relay_url.clone().zip(r.relay_pin.clone());
            self.mac_args_now(relay.as_ref())
                .map_err(|_| "the settings cannot be used now")?
        } else {
            daemon::pc_args(&self.inner.cfg.layout)
        };
        #[cfg(unix)]
        {
            if !daemon::runs_exactly(
                s.pid,
                &self.inner.cfg.layout.coagentd(),
                &daemon::texts(&want),
            ) {
                return Err("it does not run exactly the arguments this app would give it now");
            }
        }
        #[cfg(not(unix))]
        {
            if r.args != daemon::texts(&want) {
                return Err("its recorded arguments are not the ones this app would give it now");
            }
        }
        Ok(())
    }

    /// Whether the daemon answering is the one this app holds now (started or adopted in this
    /// run, same pid).
    fn held(st: &St, s: &Status) -> bool {
        matches!(&st.owner, Owner::Ours(o) if o.pid == s.pid)
    }

    /// The app may send this daemon its own requests (End's filing and `end`, the stop request):
    /// it holds it, or it is adoptable.
    fn ours(&self, st: &St, s: &Status, rec: Option<&DaemonRecord>) -> bool {
        Service::held(st, s) || self.adoptable(s, rec).is_ok()
    }

    /// T1 1b for an adoptable daemon (the caller checked [`Service::adoptable`]).
    fn adopt(&self, st: &mut St, s: Status, r: DaemonRecord, at_start: bool) {
        st.gen += 1;
        st.owner = Owner::Ours(Ours {
            pid: s.pid,
            watch: None,
            relay: r.relay_url.clone().zip(r.relay_pin.clone()),
        });
        self.log("adopted the daemon this app started before (its pid is the recorded one; its check and log are on; it runs exactly the arguments this app would give it now)");
        self.watch_held(st.gen, s.pid, true);
        if s.live && at_start {
            self.set_line(Line::SessionLeftOpen);
            return;
        }
        if s.live || s.waiting {
            self.set_line(Line::Running);
            return;
        }
        if self.inner.cfg.mac && self.inner.cfg.between == Between::Stopped {
            let _ = self.stop_ours(st);
            self.set_line(Line::WaitsForSession);
            return;
        }
        self.set_line(Line::Running);
    }

    /// A daemon that is not adoptable: never the app's, never stopped or sent anything by it,
    /// never shown as running (ADDENDUM-4 point 2).
    fn not_ours(&self, st: &mut St, s: &Status, why: &str) {
        st.gen += 1;
        st.owner = Owner::Foreign;
        self.log(&format!(
            "a daemon answers that this app did not start or cannot vouch for ({why}); it is left alone and never stopped"
        ));
        self.set_line(Line::RunningOutsideUnchecked);
        let _ = s;
    }

    /// ADDENDUM-5 R-N1: the ONE path for a daemon that answers and is not the one this app holds,
    /// on every action (start, a start that lost the lock, the watchers, a restart after a death,
    /// reload, Start session, End, File away the log, the page's first request over it (a repeat
    /// is refused in `page_ask` without it), a stop). Adoptable (the three conditions): adopted.
    /// Anything else: [`Service::not_ours`], never shown as running, never sent anything. `true`:
    /// adopted.
    fn found(&self, st: &mut St, s: Status) -> bool {
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        match (self.adoptable(&s, rec.as_ref()), rec) {
            (Ok(()), Some(r)) => {
                self.adopt(st, s, r, false);
                true
            }
            (Err(why), _) => {
                self.not_ours(st, &s, why);
                false
            }
            (Ok(()), None) => {
                self.not_ours(st, &s, "no record");
                false
            }
        }
    }

    /// ADDENDUM-8 item 2: the ONE check that decides whether a running-kind line may stand. A
    /// fresh probe: the daemon this app holds answers → [`Held::Yes`]. Another daemon answers →
    /// [`Service::found`] (adopted only under the three conditions, and then it IS the held one:
    /// `Yes`; otherwise the "not ours" line: [`Held::Stranger`]). Nothing usable answers →
    /// [`Held::Nothing`], and a running-kind line standing is replaced by what is true.
    fn held_now(&self, st: &mut St) -> Held {
        match daemon::probe(&self.inner.client) {
            Probe::Up(s) if Service::held(st, &s) => Held::Yes(s),
            Probe::Up(s) => {
                if self.found(st, s) {
                    Held::Yes(s)
                } else {
                    Held::Stranger
                }
            }
            p => {
                if self.line().is_running_kind() {
                    self.set_line(if p == Probe::NoAnswer {
                        Line::NoAnswer
                    } else {
                        Line::Stopped
                    });
                }
                Held::Nothing
            }
        }
    }

    /// The Mac arguments the current settings give (T11).
    fn mac_args_now(&self, relay: Option<&(String, String)>) -> Result<Vec<OsString>, StartError> {
        let l = &self.inner.cfg.layout;
        let s = match crate::settings::read(&l.coagent) {
            Ok(Some(s)) => s,
            Ok(None) => return Err(StartError::NeedSettings),
            Err(e) => {
                self.log(&format!("settings refused: {e}"));
                return Err(StartError::NeedSettings);
            }
        };
        // Missing, not a folder, or a link (the gate matches the literal path): refused.
        if !std::fs::symlink_metadata(&s.workspace)
            .map(|m| m.file_type().is_dir())
            .unwrap_or(false)
        {
            self.log("the work folder is missing, not a folder, or a link");
            return Err(StartError::WorkFolderMissing);
        }
        daemon::gate_folders_plain(l)?;
        Ok(daemon::mac_args(
            l,
            &s,
            relay.map(|(u, p)| (u.as_str(), p.as_str())),
        ))
    }

    /// ADDENDUM-5 R-N2 and the check's Minor M1, run at every action that starts a program (app
    /// start, Start session, every daemon start, every relay start): `<CoAgent>` and `service/`
    /// are real folders of the owner ([`record::folders_ok`]) and no name the app writes there
    /// ([`SERVICE_FILES`]) is a link or anything but a plain file. Each write also checks the
    /// folders itself; this refuses the action as a whole, so nothing runs unrecorded or unlogged.
    fn guard(&self) -> Result<(), StartError> {
        let sd = self.sd();
        record::folders_ok(&sd, 1).map_err(|_| StartError::LogFile)?;
        // ADDENDUM-6 A2: the daemon's data folder, if there, is held to the same rule (absent:
        // the daemon makes it inside the `<CoAgent>` just checked).
        let data = &self.inner.cfg.layout.data;
        if std::fs::symlink_metadata(data).is_ok() {
            record::folders_ok(data, 1).map_err(|_| StartError::LogFile)?;
        }
        if SERVICE_FILES
            .iter()
            .any(|n| !record::absent_or_plain(&sd.join(n)))
        {
            return Err(StartError::LogFile);
        }
        Ok(())
    }

    /// T2: start the daemon with `relay` flags (Mac) and wait for its first answer.
    fn start_daemon(&self, st: &mut St, relay: Option<(String, String)>) -> Result<(), StartError> {
        if st.done {
            return Err(StartError::NotReady);
        }
        if self.guard().is_err() {
            self.log("the daemon was not started: a file or folder of the app's service is a link or not a plain file or folder");
            return Err(StartError::LogFile);
        }
        let cfg = &self.inner.cfg;
        let l = &cfg.layout;
        let (args, envs) = if cfg.mac {
            let a = self.mac_args_now(relay.as_ref())?;
            let e = daemon::mac_env(cfg.env.as_ref())?;
            (a, Some(e))
        } else {
            (daemon::pc_args(l), None)
        };
        let mut child = match daemon::spawn(l, &args, envs.as_deref()) {
            Ok(c) => c,
            Err(e) => {
                self.log(if e == StartError::LogFile {
                    "the daemon was not started: coagentd.log is a link or not a plain file"
                } else {
                    "the daemon could not be started: its program is missing or cannot run"
                });
                return Err(e);
            }
        };
        let child_pid = child.id();
        st.gen += 1;
        let gen = st.gen;
        let w = Arc::new(Watch {
            exit: Mutex::new(None),
            cv: Condvar::new(),
            asked: AtomicBool::new(false),
        });
        {
            let w = w.clone();
            let weak: Weak<Inner> = Arc::downgrade(&self.inner);
            std::thread::spawn(move || {
                let s = child.wait().ok();
                *w.exit.lock().unwrap_or_else(|e| e.into_inner()) = s;
                w.cv.notify_all();
                if !w.asked.load(Ordering::SeqCst) {
                    if let Some(i) = weak.upgrade() {
                        Service { inner: i }.died(gen);
                    }
                }
            });
        }
        let t0 = Instant::now();
        let up = loop {
            if let Probe::Up(s) = daemon::probe(&self.inner.client) {
                break Some(s);
            }
            if let Some(code) = w.exited() {
                w.asked.store(true, Ordering::SeqCst);
                let tail = self.log_tail();
                self.log(&format!(
                    "the daemon exited before answering ({}); last lines of its log follow",
                    exit_text(code)
                ));
                for t in tail {
                    self.log(&format!("  coagentd: {t}"));
                }
                st.owner = Owner::None;
                // 2d: another daemon may have won the lock: adopted only if adoptable (R-N1).
                if let Probe::Up(s) = daemon::probe(&self.inner.client) {
                    return if self.found(st, s) {
                        Ok(())
                    } else {
                        Err(StartError::Foreign)
                    };
                }
                return Err(StartError::Exited(code.code()));
            }
            if t0.elapsed() > READY_WAIT {
                break None;
            }
            std::thread::sleep(Duration::from_millis(100));
        };
        let Some(s) = up else {
            // 2g: kept and watched.
            self.log("the daemon did not answer within 15 s; it is kept and watched");
            st.owner = Owner::Ours(Ours {
                pid: child_pid,
                watch: Some(w),
                relay,
            });
            return Err(StartError::NotReady);
        };
        if s.pid != child_pid {
            // Another program answers in place of the one just started (R-N1).
            w.asked.store(true, Ordering::SeqCst);
            return if self.found(st, s) {
                Ok(())
            } else {
                Err(StartError::Foreign)
            };
        }
        st.owner = Owner::Ours(Ours {
            pid: s.pid,
            watch: Some(w),
            relay: relay.clone(),
        });
        if cfg.mac && !(s.checked && s.audit) {
            // 2b: never left running without its check or its log.
            self.log("the daemon answered without its check or its log; stopped");
            let _ = self.stop_ours(st);
            return Err(StartError::Unchecked);
        }
        let rec = DaemonRecord {
            v: 1,
            pid: s.pid,
            args: daemon::texts(&args),
            relay_url: relay.as_ref().map(|r| r.0.clone()),
            relay_pin: relay.as_ref().map(|r| r.1.clone()),
            started_ms: record::now_ms(),
        };
        if record::write(&self.sd(), record::DAEMON, &rec).is_err() {
            self.log("the daemon record could not be written");
        }
        self.log("the daemon started and answered");
        // ADDENDUM-8 item 2 (c): probed at the same period as an adopted one.
        self.watch_held(gen, s.pid, false);
        self.set_line(Line::Running);
        Ok(())
    }

    fn log_tail(&self) -> Vec<String> {
        let t = std::fs::read_to_string(self.sd().join(daemon::LOG)).unwrap_or_default();
        let v: Vec<&str> = t.lines().collect();
        v[v.len().saturating_sub(5)..]
            .iter()
            .map(|s| s.chars().take(300).collect())
            .collect()
    }

    /// T3: our daemon stopped without being asked.
    fn died(&self, gen: u64) {
        let mut st = self.inner.st.blocking_lock();
        if st.gen != gen
            || st.done
            || self.inner.quitting.load(Ordering::SeqCst)
            || !matches!(st.owner, Owner::Ours(_))
        {
            return;
        }
        let (relay, was_session) = match &st.owner {
            Owner::Ours(o) => (o.relay.clone(), st.relay.is_some()),
            _ => (None, false),
        };
        st.owner = Owner::None;
        match daemon::probe(&self.inner.client) {
            // R-N1: another daemon answers in its place: never a restart over it, never "running".
            Probe::Up(s) => {
                self.log("the daemon this app held is gone and another one answers");
                self.found(&mut st, s);
                return;
            }
            // Something holds the name without answering: never a start over it (T1 1d).
            Probe::NoAnswer => {
                st.gen += 1;
                st.owner = Owner::Silent;
                self.log("the daemon this app held is gone or does not answer, and something holds its connection without answering; nothing started");
                self.set_line(Line::NoAnswer);
                self.probe_silent(st.gen);
                return;
            }
            _ => {}
        }
        let (max, window) = self.inner.cfg.restarts;
        let now = Instant::now();
        while st
            .restarts
            .front()
            .map(|t| now.duration_since(*t) > window)
            .unwrap_or(false)
        {
            st.restarts.pop_front();
        }
        if st.restarts.len() >= max {
            self.log("the daemon stopped by itself again within the bound; not started again");
            self.set_line(Line::StoppedTwice);
            return;
        }
        st.restarts.push_back(now);
        self.log("the daemon stopped by itself; starting it again");
        match self.start_daemon(&mut st, relay) {
            Ok(()) => self.set_line(if was_session {
                Line::RestartedRelink
            } else {
                Line::Restarted
            }),
            Err(e) => self.set_line(e.line()),
        }
    }

    /// The held daemon's periodic probe, every `adopted_probe` (10 s in the app), whatever its
    /// origin (ADDENDUM-8 item 2 (c), the coordinator's ruling): ANOTHER daemon answering in its place goes
    /// through [`Service::found`] within one period, so no running-kind line stands over it longer.
    /// `adopted`: no child to wait on, so three probes without it answering count as its death
    /// (3d). A started daemon's death is its child's exit ([`Service::died`]); a probe it misses
    /// (its socket name briefly absent or silent) is not counted.
    fn watch_held(&self, gen: u64, pid: u32, adopted: bool) {
        let weak = Arc::downgrade(&self.inner);
        let every = self.inner.cfg.adopted_probe;
        std::thread::spawn(move || {
            let mut fails = 0;
            loop {
                std::thread::sleep(every);
                let Some(i) = weak.upgrade() else { return };
                let svc = Service { inner: i };
                {
                    let st = svc.inner.st.blocking_lock();
                    if st.gen != gen || st.done {
                        return;
                    }
                }
                match daemon::probe(&svc.inner.client) {
                    Probe::Up(s) if s.pid == pid => fails = 0,
                    // R-N1: ANOTHER daemon answers in place of the held one.
                    Probe::Up(s) => {
                        let mut st = svc.inner.st.blocking_lock();
                        if st.gen == gen && !st.done {
                            svc.log(if adopted {
                                "the adopted daemon is gone and another one answers"
                            } else {
                                "the daemon this app started no longer answers at its name; another one does"
                            });
                            svc.found(&mut st, s);
                        }
                        return;
                    }
                    _ if adopted => fails += 1,
                    _ => {}
                }
                if fails >= 3 {
                    // 3d: the record is kept; started again under 3b's bound, never over a holder that does not answer (`died`).
                    svc.died(gen);
                    return;
                }
            }
        });
    }

    fn probe_silent(&self, gen: u64) {
        let weak = Arc::downgrade(&self.inner);
        let every = self.inner.cfg.silent_probe;
        std::thread::spawn(move || {
            for _ in 0..3 {
                std::thread::sleep(every);
                let Some(i) = weak.upgrade() else { return };
                let svc = Service { inner: i };
                let mut st = svc.inner.st.blocking_lock();
                if st.gen != gen || st.done {
                    return;
                }
                if daemon::probe(&svc.inner.client) != Probe::NoAnswer {
                    svc.classify(&mut st, false);
                    return;
                }
            }
        });
    }

    // ---- Stop (T4) ----------------------------------------------------------------------------

    /// T4 on our daemon: one stop request, then the exit is awaited; never a SIGKILL. `Err` when
    /// it was left running (4b), or when its name gives no usable answer (nothing sent then).
    fn stop_ours(&self, st: &mut St) -> Result<(), ()> {
        let (pid, watch) = match &st.owner {
            Owner::Ours(o) => (o.pid, o.watch.clone()),
            // 4f: never sent to a daemon the app did not start.
            _ => return Ok(()),
        };
        // R-N1: the stop request goes to whoever answers the socket: only if that is this pid.
        match daemon::probe(&self.inner.client) {
            Probe::Up(s) if s.pid != pid => {
                if let Some(w) = &watch {
                    w.asked.store(true, Ordering::SeqCst);
                }
                self.log("the stop was not sent: another daemon answers in place of this app's");
                self.found(st, s);
                return Err(());
            }
            // A holder of the name with no usable answer is not this app's: nothing is sent,
            // no signal either; left running, as 4b's tail, still held and probed.
            Probe::NoAnswer => {
                if let Some(w) = &watch {
                    w.asked.store(true, Ordering::SeqCst);
                }
                self.log("the stop was not sent: the daemon's name gives no usable answer");
                st.gen += 1;
                self.set_line(Line::NoAnswer);
                self.watch_held(st.gen, pid, watch.is_none());
                return Err(());
            }
            _ => {}
        }
        if let Some(w) = &watch {
            w.asked.store(true, Ordering::SeqCst);
        }
        let exited = |t: Duration| -> bool {
            match &watch {
                Some(w) => w.wait_exit(t),
                None => {
                    let t0 = Instant::now();
                    loop {
                        let gone = daemon::probe(&self.inner.client) == Probe::NotRunning
                            && !pid_alive(pid);
                        if gone {
                            return true;
                        }
                        if t0.elapsed() > t {
                            return false;
                        }
                        std::thread::sleep(Duration::from_millis(100));
                    }
                }
            }
        };
        let stopped = match self.send_shutdown(pid) {
            // Already sent to this daemon (by the logout stop): its exit is awaited, no second.
            None => exited(EXIT_WAIT),
            // 4a.
            Some(Ok(r)) if r["stopping"] == Value::Bool(true) => exited(EXIT_WAIT),
            // 4c.
            Some(Err(ClientError::NotRunning)) => true,
            // 4d / 4e.
            Some(Ok(_)) | Some(Err(_)) => {
                self.log(NO_USABLE_ANSWER);
                false
            }
        };
        let stopped = stopped || {
            // 4b: the same clean stop by signal (Mac), once; never SIGKILL.
            #[cfg(unix)]
            {
                daemon::signal(pid, "TERM");
                exited(EXIT_WAIT)
            }
            #[cfg(not(unix))]
            {
                false
            }
        };
        st.gen += 1;
        if stopped {
            record::remove(&self.sd(), record::DAEMON);
            st.owner = Owner::None;
            self.log("the daemon stopped");
            Ok(())
        } else {
            self.log("the daemon did not stop; it is left running and its record kept");
            self.set_line(Line::NoAnswer);
            // ADDENDUM-8 item 2 (c): still held, so still probed (the bump above ended its watcher).
            self.watch_held(st.gen, pid, watch.is_none());
            Err(())
        }
    }

    /// The ONE way the stop request is sent: at most once per daemon (its pid). `None`: it was
    /// already sent to this daemon, nothing sent now.
    fn send_shutdown(&self, pid: u32) -> Option<Result<Value, ClientError>> {
        if self.inner.shutdown_sent.swap(pid, Ordering::SeqCst) == pid {
            return None;
        }
        Some(self.inner.client.ask(&Request::Shutdown))
    }

    // ---- Session start (T8) -------------------------------------------------------------------

    /// Start session: answers the relay's url (PC: empty, after making sure the daemon runs).
    pub fn session_start(&self) -> Result<String, String> {
        if self.inner.broken.is_some() {
            return Err(Line::NoFolders.text().into());
        }
        let mut st = self.inner.st.blocking_lock();
        let st = &mut *st;
        let cfg = &self.inner.cfg;
        if st.done {
            return Err(Line::Stopped.text().into());
        }
        // ADDENDUM-3 point 4: a failed filing's mark belongs to the session it failed in.
        st.seal_failed = None;
        // ADDENDUM-5 R-N2 / Minor M1: refused while a file or folder of the app's is not as it
        // must be (nothing would be logged or recorded).
        if self.guard().is_err() {
            self.set_line(Line::FileRefused);
            return Err(Line::FileRefused.text().into());
        }
        if !cfg.mac {
            if !matches!(st.owner, Owner::Ours(_) | Owner::Foreign) {
                self.classify(st, false);
            }
            return match self.held_now(st) {
                // ADDENDUM-5 R-N1, ADDENDUM-8 item 2: "on" only over the daemon this app holds
                // (or one adoptable under the three conditions); any other: the one "not ours" path.
                Held::Yes(_) => {
                    self.set_line(Line::SessionOnPc);
                    Ok(String::new())
                }
                _ => Err(self.line().text().into()),
            };
        }
        // 8a.
        if let Err(e) = self.mac_args_now(None) {
            self.set_line(e.line());
            return Err(e.line().text().into());
        }
        // 8b.
        let probe = daemon::probe(&self.inner.client);
        let current = match probe {
            Probe::Up(s) => {
                // ADDENDUM-4 point 2: refused until it is gone; nothing sent to it.
                if !Service::held(st, &s) && !self.found(st, s) {
                    return Err(Line::RunningOutsideUnchecked.text().into());
                }
                match daemon::probe(&self.inner.client) {
                    Probe::Up(s) if Service::held(st, &s) => Some(s),
                    Probe::Up(s) => {
                        self.found(st, s);
                        return Err(Line::RunningOutsideUnchecked.text().into());
                    }
                    Probe::NotRunning => None,
                    _ => return Err(Line::NoAnswer.text().into()),
                }
            }
            Probe::NoAnswer => return Err(Line::NoAnswer.text().into()),
            Probe::NoDataDir => return Err(Line::CouldNotStart.text().into()),
            Probe::NotRunning => None,
        };
        // 8c.
        if current.map(|s| s.live).unwrap_or(false) {
            if st.relay.is_none() {
                let started = self.start_relay(st);
                // ADDENDUM-8 item 2 (a): the relay's start waits up to 10 s; on BOTH arms the
                // daemon is probed again before any line stands.
                if !matches!(self.held_now(st), Held::Yes(_)) {
                    self.stop_relay(st);
                    return Err(self.line().text().into());
                }
                started?;
            }
            self.set_line(Line::SessionOn);
            return Ok(st
                .relay
                .as_ref()
                .map(|r| r.banner.url.clone())
                .unwrap_or_default());
        }
        // 8d-8f.
        if st.relay.is_none() {
            let started = self.start_relay(st);
            // ADDENDUM-8 item 2 (a), both arms: a stranger met here is refused at once. Nothing
            // answering is left to 8g/8h (no daemon yet, or the held one gone: 8h's last arm).
            if let Held::Stranger = self.held_now(st) {
                self.stop_relay(st);
                return Err(self.line().text().into());
            }
            started?;
        }
        let want = st
            .relay
            .as_ref()
            .map(|r| (r.banner.url.clone(), r.banner.fingerprint.clone()));
        // 8g.
        let keep = matches!(&st.owner, Owner::Ours(o) if o.relay == want) && current.is_some();
        if !keep {
            if matches!(st.owner, Owner::Ours(_)) && self.stop_ours(st).is_err() {
                self.stop_relay(st);
                return Err(self.line().text().into());
            }
            if let Err(e) = self.start_daemon(st, want) {
                self.stop_relay(st);
                self.set_line(e.line());
                return Err(e.line().text().into());
            }
        }
        // 8h.
        match self.held_now(st) {
            Held::Yes(s) if s.checked && s.audit => {}
            Held::Stranger => {
                self.stop_relay(st);
                return Err(self.line().text().into());
            }
            _ => {
                self.stop_relay(st);
                let _ = self.stop_ours(st);
                self.set_line(Line::CouldNotStart);
                return Err(Line::CouldNotStart.text().into());
            }
        }
        // 8i.
        self.set_line(Line::SessionOn);
        Ok(st
            .relay
            .as_ref()
            .map(|r| r.banner.url.clone())
            .unwrap_or_default())
    }

    fn listen_addr(&self) -> Result<String, String> {
        match &self.inner.cfg.listen {
            Listen::Fixed(a) => match a.strip_prefix("127.0.0.1:").map(str::parse::<u16>) {
                Some(Ok(p)) if p != 0 => Ok(a.clone()),
                _ => Err(ADDR_NOT_ACCEPTED.into()),
            },
            Listen::HomeNetwork => {
                let out = (self.inner.cfg.address)().map_err(AddrError::sentence)?;
                match relay::address_from(&out) {
                    Ok(a) => Ok(format!("{a}:{}", relay::PORT)),
                    Err(e) => {
                        self.log(&format!(
                            "the home-network address was refused: {}",
                            e.why()
                        ));
                        Err(e.sentence())
                    }
                }
            }
        }
    }

    /// Start session's relay start: the address (RULING 8), then [`Service::start_relay_at`].
    fn start_relay(&self, st: &mut St) -> Result<(), String> {
        let listen = self.listen_addr()?;
        self.start_relay_at(st, &listen)
    }

    /// ADDENDUM-8 item 1: the ONE function that starts the relay, on every path (Start session
    /// and the watcher's restart, which keeps the address it had). Before the start, always:
    /// [`Service::guard`] (`<CoAgent>`, `service/` and its files: the relay's logs and record),
    /// then `relay/` made if absent ([`daemon::ensure_dir`], 0700, never chmod-ed) and checked
    /// ([`record::folders_ok`]). A refusal starts nothing and answers the refusal's words.
    fn start_relay_at(&self, st: &mut St, listen: &str) -> Result<(), String> {
        let l = &self.inner.cfg.layout;
        // ADDENDUM-5 R-N2: `<CoAgent>`, `service/` and its files first (the relay's logs, record).
        if self.guard().is_err() {
            self.log("the relay was not started: a folder of the app's is a link or not a folder");
            return Err(RELAY_FILE.to_string());
        }
        // 8e: the identity's folder, 0700, made if absent; never chmod-ed; then checked as one.
        if daemon::ensure_dir(&l.relay_dir(), 0o700, true).is_err()
            || record::folders_ok(&l.relay_dir(), 1).is_err()
        {
            self.log("the relay was not started: its folder is a link, not a folder, or not the owner's alone");
            return Err(RELAY_FOLDER.to_string());
        }
        let r = relay::start(l, listen).map_err(|e| match e {
            relay::RelayError::LogFile => {
                self.log("the relay was not started: relay.log or relay.out is a link or not a plain file");
                RELAY_FILE.to_string()
            }
            _ => {
                self.log("the relay did not start (no banner within 10 s, or it exited)");
                RELAY_FAILED.to_string()
            }
        })?;
        st.relay_gen += 1;
        self.watch_relay(st.relay_gen, r.child.id());
        st.relay = Some(r);
        self.log("the relay started");
        Ok(())
    }

    fn stop_relay(&self, st: &mut St) {
        if let Some(r) = st.relay.take() {
            st.relay_gen += 1;
            relay::stop(&self.inner.cfg.layout, r);
            self.log("the relay stopped");
        }
    }

    /// T7 7b: the relay exits by itself during a session: started again once (same arguments,
    /// so the same url and fingerprint); a second exit within 60 s: not again.
    fn watch_relay(&self, gen: u64, _pid: u32) {
        let weak = Arc::downgrade(&self.inner);
        std::thread::spawn(move || loop {
            std::thread::sleep(Duration::from_millis(500));
            let Some(i) = weak.upgrade() else { return };
            let svc = Service { inner: i };
            let mut st = svc.inner.st.blocking_lock();
            if st.relay_gen != gen || st.done || svc.inner.quitting.load(Ordering::SeqCst) {
                return;
            }
            let exited = st
                .relay
                .as_mut()
                .map(|r| matches!(r.child.try_wait(), Ok(Some(_))))
                .unwrap_or(false);
            if !exited {
                continue;
            }
            let old = st.relay.take();
            let listen = old.map(|r| r.listen).unwrap_or_default();
            record::remove(&svc.sd(), record::RELAY);
            let now = Instant::now();
            st.relay_restarts
                .retain(|t| now.duration_since(*t) < Duration::from_secs(60));
            if !st.relay_restarts.is_empty() {
                svc.log("the relay stopped by itself twice within 60 s; not started again");
                svc.set_line(Line::RelayStoppedItself);
                st.relay_gen += 1;
                return;
            }
            st.relay_restarts.push_back(now);
            svc.log("the relay stopped by itself; starting it again");
            // ADDENDUM-8 item 1: through the one relay start (its folder checks), same address.
            match svc.start_relay_at(&mut st, &listen) {
                Ok(()) => {
                    // ADDENDUM-8 item 2 (b): the session line stands only over the held daemon.
                    if let Held::Stranger = svc.held_now(&mut st) {
                        svc.stop_relay(&mut st);
                    }
                }
                Err(_) => {
                    // Refused or failed (the reason is in the log): nothing started.
                    svc.set_line(Line::RelayStoppedItself);
                    st.relay_gen += 1;
                }
            }
            return;
        });
    }

    // ---- Session end (T9) ---------------------------------------------------------------------

    /// End session (`cmd_end`): seal, `end`, relay (Mac); `end` (PC). Answers `ended`.
    pub fn session_end(&self) -> Result<bool, String> {
        if self.inner.broken.is_some() {
            return Err(Line::NoFolders.text().into());
        }
        let mut st = self.inner.st.blocking_lock();
        let st = &mut *st;
        let mac = self.inner.cfg.mac;
        // ADDENDUM-3 Minor: the filing request and `end` go only to the app's own daemon.
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        let session = match daemon::probe(&self.inner.client) {
            Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => {
                self.log("End refused: the daemon answering was not started by this app; nothing was sent to it");
                self.found(st, s);
                return Err(END_NOT_OURS.into());
            }
            Probe::Up(s) => s.session,
            Probe::NoAnswer => {
                self.set_line(Line::NoAnswer);
                return Err(Line::NoAnswer.text().into());
            }
            _ => 0,
        };
        // RULED point 11 / ADDENDUM-3 point 4: only a second End on the SAME session, within 10
        // minutes of its failed filing, ends without filing.
        let skip = mac
            && st
                .seal_failed
                .map(|(t, k)| t.elapsed() < SEAL_RETRY && k != 0 && k == session)
                .unwrap_or(false);
        if skip {
            self.log(session::ENDED_UNFILED);
        }
        match session::end_sequence(&self.inner.client, mac, skip) {
            Err(session::EndFailed::Seal(why)) => {
                self.log(&format!(
                    "the seal failed ({why}); the session was not ended"
                ));
                if session == 0 {
                    st.seal_failed = None;
                    return Err(session::seal_failed_words_no_session(&why));
                }
                st.seal_failed = Some((Instant::now(), session));
                Err(session::seal_failed_words(&why))
            }
            Err(session::EndFailed::End(why)) => {
                self.log(&format!("end failed ({why}); the relay is left on"));
                Err(why)
            }
            Ok(done) => {
                st.seal_failed = None;
                match (done.sealed, done.seal_skipped, done.audit_off) {
                    (Some(true), _, _) => self.log("the log was filed away; then the session was ended"),
                    (Some(false), _, _) => self.log("nothing new to file since the last filed point; then the session was ended"),
                    (_, true, _) => {}
                    (_, _, true) => self.log("the seal answered audit_off; then the session was ended"),
                    _ => self.log("nothing to file; the session was ended"),
                }
                // 9g.
                self.stop_relay(st);
                if mac && self.inner.cfg.between == Between::Stopped {
                    let _ = self.stop_ours(st);
                } else if st.restart_at_end {
                    st.restart_at_end = false;
                    let relay = match &st.owner {
                        Owner::Ours(o) => o.relay.clone(),
                        _ => None,
                    };
                    if self.stop_ours(st).is_ok() {
                        if let Err(e) = self.start_daemon(st, relay) {
                            self.set_line(e.line());
                            return Ok(done.ended);
                        }
                    }
                }
                self.set_line(if mac && self.inner.cfg.between == Between::Stopped {
                    Line::WaitsForSession
                } else {
                    Line::SessionOff
                });
                Ok(done.ended)
            }
        }
    }

    // ---- Settings changed (RULING 6) ----------------------------------------------------------

    /// After `settings_file::write` (lane WIZARD): restart the Mac daemon now if no session or
    /// invitation is live, else at the session's end.
    pub fn reload(&self) {
        if self.inner.broken.is_some() {
            return;
        }
        let mut st = self.inner.st.blocking_lock();
        let st = &mut *st;
        if !self.inner.cfg.mac || st.done {
            return;
        }
        // ADDENDUM-3 Minor: the stop request only to the daemon this app holds (started or
        // adopted in this run): the pid answering must be that one.
        match daemon::probe(&self.inner.client) {
            Probe::Up(s) if !Service::held(st, &s) => {
                self.log(
                    "reload: the daemon answering is not the one this app holds; nothing sent",
                );
                // R-N1: shown through the one path (adopted only if adoptable), never "running".
                self.found(st, s);
            }
            Probe::Up(s) if s.live || s.waiting => {
                st.restart_at_end = true;
            }
            Probe::Up(_) => {
                if let Owner::Ours(o) = &st.owner {
                    let relay = o.relay.clone();
                    if self.stop_ours(st).is_ok() {
                        if let Err(e) = self.start_daemon(st, relay) {
                            self.set_line(e.line());
                        }
                    }
                }
            }
            Probe::NotRunning if self.inner.cfg.between == Between::Running => {
                if let Err(e) = self.start_daemon(st, None) {
                    self.set_line(e.line());
                }
            }
            _ => {}
        }
    }

    // ---- Quit (T5) and logout (T6) ------------------------------------------------------------

    /// Quit CoAgent, asked by the owner (T5, RULED point 2). Refused while our daemon has a live
    /// session or a waiting invitation; never ends, seals or files anything.
    pub fn quit(&self) -> QuitOutcome {
        if self.inner.broken.is_some() {
            self.inner.quitting.store(true, Ordering::SeqCst);
            return QuitOutcome::Exit;
        }
        let mut st = self.inner.st.blocking_lock();
        let st = &mut *st;
        // Set only once Quit holds the lock: a logout while Quit still waits for it is handled by
        // the logout's own busy branch (from the records), not skipped.
        self.inner.quitting.store(true, Ordering::SeqCst);
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        let probe = daemon::probe(&self.inner.client);
        let ours = matches!(probe, Probe::Up(s) if self.ours(st, &s, rec.as_ref()));
        if let Probe::Up(s) = probe {
            if ours && (s.live || s.waiting) {
                self.inner.quitting.store(false, Ordering::SeqCst);
                self.log("Quit refused: a session or an invitation is live");
                self.set_line(if s.live {
                    Line::QuitRefusedLive
                } else {
                    Line::QuitRefusedWaiting
                });
                return QuitOutcome::Refused(if s.live { QUIT_LIVE } else { QUIT_WAITING });
            }
        }
        st.done = true;
        self.stop_relay(st);
        if ours {
            if !matches!(st.owner, Owner::Ours(_)) {
                if let (Probe::Up(s), Some(_)) = (probe, rec) {
                    st.owner = Owner::Ours(Ours {
                        pid: s.pid,
                        watch: None,
                        relay: None,
                    });
                }
            }
            // 5g: left running if it does not stop; the record stays for the next start.
            let _ = self.stop_ours(st);
        }
        if let Owner::Ours(o) = &st.owner {
            if let Some(w) = &o.watch {
                w.asked.store(true, Ordering::SeqCst);
            }
        }
        QuitOutcome::Exit
    }

    /// Start session failed from the tray: the state line says so (the reason is in the log).
    pub fn note_session_not_started(&self) {
        self.set_line(Line::SessionNotStarted);
    }

    /// The machine is logging out, restarting or shutting down (T6, ADDENDUM-1): never refused,
    /// at most ~10 s. The relay is stopped (SIGTERM, SIGKILL after 5 s) and ONE stop request is
    /// sent to our daemon (its answer awaited, its exit not); nothing is sealed or ended, so a
    /// live session stays on disk. A foreign daemon is never sent anything. Does nothing after
    /// [`Service::quit`] answered [`QuitOutcome::Exit`].
    pub fn logout_stop(&self) {
        if self.inner.quitting.load(Ordering::SeqCst) || self.inner.broken.is_some() {
            return;
        }
        // One try: a step holding the lock must not stretch the 10 s bound.
        match self.inner.st.try_lock().ok() {
            Some(mut st) => {
                if st.done {
                    return;
                }
                st.done = true;
                if let Some(r) = st.relay.take() {
                    st.relay_gen += 1;
                    relay::stop(&self.inner.cfg.layout, r);
                }
                let held = match &st.owner {
                    Owner::Ours(o) => {
                        if let Some(w) = &o.watch {
                            w.asked.store(true, Ordering::SeqCst);
                        }
                        Some(o.pid)
                    }
                    _ => None,
                };
                self.logout_daemon(held);
                self.log(
                    "logout: the relay was stopped and the daemon asked to stop; nothing filed",
                );
            }
            None => {
                // Another step holds the lock: act from the records alone.
                #[cfg(unix)]
                if let Some(r) = record::read::<record::RelayRecord>(&self.sd(), record::RELAY)
                    .ok()
                    .flatten()
                {
                    if daemon::args_of(r.pid)
                        .map(|a| relay::is_ours(&a, &self.inner.cfg.layout))
                        .unwrap_or(false)
                    {
                        daemon::signal(r.pid, "TERM");
                    }
                }
                self.logout_daemon(None);
                self.log("logout (busy): the relay signalled and the daemon asked to stop; nothing filed");
            }
        }
    }

    /// The logout's one stop request, to our daemon only (the one held, else an adoptable one);
    /// never a second to the same daemon, whichever branch (or a stop in flight) sent the first.
    fn logout_daemon(&self, held: Option<u32>) {
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        if let Probe::Up(s) = daemon::probe(&self.inner.client) {
            if held == Some(s.pid) || self.adoptable(&s, rec.as_ref()).is_ok() {
                let _ = self.send_shutdown(s.pid);
            }
        }
    }

    /// The tray's 30-second bound on Quit has passed while Quit still waits (ADDENDUM-3 Minor,
    /// ADDENDUM-4 point 8). Quit holds or waits for the service's lock, so this reads nothing of
    /// the service's own state: it acts from the records on disk and one `status`, and never
    /// sends the daemon anything. `true`: the app may exit now (the relay this app started was
    /// stopped first). `false`, with the reason in the state line and the log, when:
    /// * `status` shows a live session or a waiting invitation on a daemon whose pid is the one
    ///   in `service/daemon.json`, or `daemon.json` cannot be read (a link, too big, not the
    ///   format) while a daemon with a live session or a waiting invitation answers (the Quit
    ///   refusal: whether it is ours cannot be ruled out);
    /// * the daemon does not answer (a live session cannot be ruled out);
    /// * `service/relay.json` cannot be read (a link, too big, not the format): a relay of the
    ///   app's may still listen and cannot be found.
    ///
    /// `relay.json` absent: no relay of this app's is recorded; nothing to stop. Present and its
    /// pid runs exactly our relay's arguments: SIGTERM, SIGKILL after 5 s, the record removed.
    pub fn quit_timed_out(&self) -> bool {
        if self.inner.broken.is_some() {
            return true;
        }
        let sd = self.sd();
        let rec = record::read::<DaemonRecord>(&sd, record::DAEMON);
        let probe = daemon::probe(&self.inner.client);
        if let Probe::Up(s) = probe {
            let maybe_ours = match &rec {
                Ok(Some(r)) => r.pid == s.pid,
                Ok(None) => false,
                Err(_) => true,
            };
            if maybe_ours && (s.live || s.waiting) {
                self.log("Quit's 30 s bound passed with a session or an invitation live: the app does not exit");
                self.set_line(if s.live {
                    Line::QuitRefusedLive
                } else {
                    Line::QuitRefusedWaiting
                });
                return false;
            }
        } else if probe == Probe::NoAnswer {
            self.log(
                "Quit's 30 s bound passed and the daemon does not answer: the app does not exit",
            );
            self.set_line(Line::NoAnswer);
            return false;
        }
        self.inner.quitting.store(true, Ordering::SeqCst);
        match record::read::<record::RelayRecord>(&sd, record::RELAY) {
            Ok(None) => {}
            Err(_) => {
                self.log(
                    "Quit's 30 s bound passed and relay.json cannot be read: the app does not exit",
                );
                self.inner.quitting.store(false, Ordering::SeqCst);
                self.set_line(Line::FileRefused);
                return false;
            }
            Ok(Some(r)) => {
                #[cfg(unix)]
                if daemon::args_of(r.pid)
                    .map(|a| relay::is_ours(&a, &self.inner.cfg.layout))
                    .unwrap_or(false)
                {
                    daemon::signal(r.pid, "TERM");
                    let t0 = Instant::now();
                    while daemon::alive(r.pid) && t0.elapsed() < relay::STOP_WAIT {
                        std::thread::sleep(Duration::from_millis(50));
                    }
                    if daemon::alive(r.pid) {
                        daemon::signal(r.pid, "KILL");
                    }
                }
                #[cfg(not(unix))]
                let _ = r;
                record::remove(&sd, record::RELAY);
            }
        }
        self.log("Quit's 30 s bound passed: the relay was stopped; the app exits");
        true
    }

    /// T13 steps (1) and (2) for `uninstall`: refused while a session or an invitation is live
    /// or the daemon is foreign; ours is stopped (left running → refused); the relay stopped.
    pub fn stop_for_uninstall(&self) -> Result<(), uninstall::UninstallError> {
        use uninstall::UninstallError as E;
        if self.inner.broken.is_some() {
            return Err(E::NoBundle);
        }
        let mut st = self.inner.st.blocking_lock();
        let st = &mut *st;
        let rec: Option<DaemonRecord> = record::read(&self.sd(), record::DAEMON).ok().flatten();
        match daemon::probe(&self.inner.client) {
            Probe::Up(s) if s.live || s.waiting => return Err(E::SessionLive),
            Probe::Up(s) if !self.ours(st, &s, rec.as_ref()) => return Err(E::Foreign),
            Probe::Up(s) => {
                if !matches!(st.owner, Owner::Ours(_)) {
                    st.owner = Owner::Ours(Ours {
                        pid: s.pid,
                        watch: None,
                        relay: None,
                    });
                }
                self.stop_relay(st);
                st.done = true;
                self.stop_ours(st).map_err(|_| E::LeftRunning)?;
            }
            Probe::NoAnswer => return Err(E::LeftRunning),
            _ => {
                self.stop_relay(st);
                st.done = true;
            }
        }
        Ok(())
    }
}

/// What `cmd_session_start` answers (lane LINK-UI calls `invite_code` next).
#[derive(Debug, Clone, PartialEq, Eq, serde::Serialize)]
pub struct SessionStart {
    /// The relay's `url:` (PC: empty).
    pub relay_url: String,
}

/// Item 3 (d): start the app's services off the main thread after the tray is built.
pub fn start(app: &tauri::AppHandle) {
    use tauri::Manager;
    let s = app.state::<Service>().inner().clone();
    std::thread::spawn(move || {
        s.start();
    });
}

/// End refused: the daemon answering is not the app's own (ADDENDUM-3 Minor).
pub const END_NOT_OURS: &str = "CoAgent's program was not started by this app, so this app does not end its session or file its log.";

/// Every name the app writes in `<CoAgent>/service` (ADDENDUM-3 N7): each must be absent or a
/// plain file at app start, or nothing is started.
pub const SERVICE_FILES: [&str; 7] = [
    state::APP_LOG,
    daemon::LOG,
    daemon::LOG_OLD,
    relay::LOG,
    relay::OUT,
    record::DAEMON,
    record::RELAY,
];

/// The test seam's refusal (a `Fixed` address that is not `127.0.0.1:<port>`).
pub const ADDR_NOT_ACCEPTED: &str =
    "This Mac's home-network address could not be used: the test address is not 127.0.0.1 with a port.";
/// T8 8e.
/// The app log's line when a stop request got no usable answer (ADDENDUM-6 A4: the tests read
/// this same constant, so a rewording cannot make their check pass emptily).
pub const NO_USABLE_ANSWER: &str = "the stop request got no usable answer";

/// "File away the log" with no live session (the tray's words, unchanged).
pub const NO_SESSION_TO_FILE: &str = "There is no live session: nothing to file away";

static APP_SERVICE: std::sync::OnceLock<Weak<Inner>> = std::sync::OnceLock::new();

pub const RELAY_FOLDER: &str = "The meeting point's folder cannot be used";
/// T8 8f.
pub const RELAY_FAILED: &str = "The meeting point did not start: see its log";
/// T8 8f, ADDENDUM-3 N7: its log file is a link (nothing written, not started).
pub const RELAY_FILE: &str =
    "The meeting point did not start: a file or folder of CoAgent's service is a link, or not a plain file or folder";

fn exit_text(s: ExitStatus) -> String {
    match s.code() {
        Some(c) => format!("exit code {c}"),
        None => "ended by a signal".into(),
    }
}

#[cfg(unix)]
fn pid_alive(pid: u32) -> bool {
    daemon::alive(pid)
}

#[cfg(not(unix))]
fn pid_alive(_pid: u32) -> bool {
    false
}

/// The CoAgent folder of a layout (for the uninstall answer).
pub fn coagent_dir(l: &Layout) -> &Path {
    &l.coagent
}
