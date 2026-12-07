//! Shared helpers for the `sv_*` tests (lane SERVICES). Every folder is a new one under
//! `COAGENT_TEST_SCRATCH/sv/` (default `/private/tmp/sv/`); every test passes its own throwaway
//! home as the environment and never reads the process's own `HOME`, `USERPROFILE` or
//! `CLAUDE_CONFIG_DIR`. Nothing is removed: every run's folder stays for reading.
#![allow(dead_code)]

use std::ffi::OsString;
use std::fs;
use std::os::unix::fs::PermissionsExt;
use std::path::{Path, PathBuf};
use std::sync::atomic::{AtomicU64, Ordering};

static COUNTER: AtomicU64 = AtomicU64::new(0);

/// A new folder `<scratch>/sv/<tag><n>` (short names: the daemon's socket path is bounded).
pub fn scratch(tag: &str) -> PathBuf {
    let base = std::env::var_os("COAGENT_TEST_SCRATCH")
        .map(PathBuf::from)
        .unwrap_or_else(|| PathBuf::from("/private/tmp"))
        .join("sv");
    fs::create_dir_all(&base).unwrap();
    let k = COUNTER.fetch_add(1, Ordering::Relaxed);
    for n in 0..10_000u64 {
        let p = base.join(format!("{tag}{}", (n + k) % 10_000));
        if fs::create_dir(&p).is_ok() {
            return p;
        }
    }
    panic!("no free scratch folder under {}", base.display());
}

/// `<run>/home` with the real Mac layout's parents made (`Library/Application Support`), mode 0700.
pub fn home_in(run: &Path) -> PathBuf {
    let h = run.join("home");
    for d in [
        h.clone(),
        h.join("Library"),
        h.join("Library/Application Support"),
    ] {
        fs::create_dir_all(&d).unwrap();
        fs::set_permissions(&d, fs::Permissions::from_mode(0o700)).unwrap();
    }
    h
}

/// An environment that holds only these pairs.
pub fn env_of(pairs: Vec<(&'static str, OsString)>) -> impl Fn(&str) -> Option<OsString> {
    move |k: &str| pairs.iter().find(|(n, _)| *n == k).map(|(_, v)| v.clone())
}

/// The CoAgent folder of the real Mac layout under `home`.
pub fn coagent_of(home: &Path) -> PathBuf {
    home.join("Library/Application Support/CoAgent")
}

/// Make `p` a folder with `mode`.
pub fn dir(p: &Path, mode: u32) {
    fs::create_dir_all(p).unwrap();
    fs::set_permissions(p, fs::Permissions::from_mode(mode)).unwrap();
}

/// Write `p` with `mode`.
pub fn file(p: &Path, bytes: &[u8], mode: u32) {
    fs::write(p, bytes).unwrap();
    fs::set_permissions(p, fs::Permissions::from_mode(mode)).unwrap();
}

/// `std::os::unix::ffi::OsStrExt`-free text of a path vector, for messages.
pub fn show(v: &[OsString]) -> String {
    v.iter()
        .map(|s| s.to_string_lossy().into_owned())
        .collect::<Vec<_>>()
        .join(" ")
}

// ---- Services against real programs (needs COAGENT_TEST_BIN_DIR; see `as_daemon`). ----------

use coagent_app::client::{Client, ClientError, Request};
use coagent_app::service::daemon::Layout;
use coagent_app::service::relay::AddrError;
use coagent_app::service::{Between, Config, Listen, Service};
use coagent_app::settings::Settings;
use std::time::{Duration, Instant};

/// One run: a throwaway home with the real Mac layout, a work folder, and the programs folder.
pub struct Run {
    pub run: PathBuf,
    pub home: PathBuf,
    pub coagent: PathBuf,
    pub ws: PathBuf,
    pub bin: PathBuf,
}

impl Run {
    /// A new run under `<scratch>/sv/<tag><n>` (the CoAgent folder is NOT made: the service makes it).
    pub fn new(bin: &Path, tag: &str) -> Run {
        let run = scratch(tag);
        let home = home_in(&run);
        let ws = run.join("ws");
        dir(&ws, 0o700);
        // ADDENDUM-3 N12: every run prints its daemon socket's real path and length (the daemon
        // refuses one over 103 bytes).
        let sock = coagent_daemon::datadir::ipc_path(&coagent_of(&home).join("data"))
            .expect("socket path");
        println!(
            "socket path: {} ({} bytes)",
            sock.display(),
            sock.as_os_str().len()
        );
        Run {
            coagent: coagent_of(&home),
            run,
            home,
            ws,
            bin: bin.to_path_buf(),
        }
    }

    pub fn layout(&self) -> Layout {
        Layout::new(self.coagent.clone(), self.bin.clone())
    }

    /// Write the settings (the CoAgent folder made 0700 first if absent).
    pub fn settings(&self) {
        if !self.coagent.exists() {
            dir(&self.coagent, 0o700);
        }
        coagent_app::service::settings_file::write_on(
            &self.coagent,
            &Settings {
                workspace: self.ws.clone(),
                exclude: None,
            },
            true,
        )
        .unwrap();
    }

    /// The Mac service over this run, the relay on `127.0.0.1:<port>` (the test seam), quick probes.
    pub fn mac(&self, between: Between, port: u16) -> Service {
        self.mac_probe(between, port, Duration::from_millis(500))
    }

    /// The Mac rules with the adopted daemon probed every `adopted_probe`.
    pub fn mac_probe(&self, between: Between, port: u16, adopted_probe: Duration) -> Service {
        let env = env_of(vec![
            ("HOME", self.home.clone().into_os_string()),
            ("PATH", OsString::from("/usr/bin:/bin")),
        ]);
        Service::new(Config {
            layout: self.layout(),
            env: Box::new(env),
            mac: true,
            between,
            listen: Listen::Fixed(format!("127.0.0.1:{port}")),
            address: Box::new(|| Err(AddrError::Command)),
            restarts: (2, Duration::from_secs(600)),
            adopted_probe,
            silent_probe: Duration::from_millis(500),
        })
    }

    /// The PC rules over this run (no gate, no log, no relay).
    pub fn pc(&self) -> Service {
        let env = env_of(vec![("HOME", self.home.clone().into_os_string())]);
        Service::new(Config {
            layout: self.layout(),
            env: Box::new(env),
            mac: false,
            between: Between::Running,
            listen: Listen::Fixed("127.0.0.1:1".into()),
            address: Box::new(|| Err(AddrError::Command)),
            restarts: (2, Duration::from_secs(600)),
            adopted_probe: Duration::from_millis(500),
            silent_probe: Duration::from_millis(500),
        })
    }

    pub fn client(&self) -> Client {
        Client::new(Some(self.coagent.join("data")))
    }

    pub fn call(&self, r: &Request) -> Result<serde_json::Value, ClientError> {
        tokio::runtime::Builder::new_current_thread()
            .enable_all()
            .build()
            .unwrap()
            .block_on(self.client().call(r))
    }

    /// `<CoAgent>/service/app.log` as text.
    pub fn app_log(&self) -> String {
        fs::read_to_string(self.coagent.join("service/app.log")).unwrap_or_default()
    }
}

/// The daemon's own line for one stop request (`engine.rs`: `log!("shutdown requested; stopping")`).
pub const STOP_LINE: &str = "coagentd: shutdown requested; stopping";

/// How many stop requests a daemon's own stderr shows.
pub fn stops_in(path: &Path) -> usize {
    fs::read_to_string(path)
        .unwrap_or_default()
        .matches(STOP_LINE)
        .count()
}

impl Run {
    /// ADDENDUM-3 N13: the daemon whose stderr is `<service>/<log>` (`coagentd.log`: the latest
    /// start; `coagentd.log.1`: the one before) was asked to stop EXACTLY once, by its own output.
    pub fn one_stop(&self, log: &str, what: &str) {
        let p = self.coagent.join("service").join(log);
        let n = stops_in(&p);
        assert_eq!(n, 1, "{what}: {n} stop requests in {}", p.display());
        println!("{what}: exactly one stop request ({log})");
    }

    /// ADDENDUM-4 point 7: the daemon just started has had no stop request (its own log, read
    /// before anything else happens to it). A stop request sent twice lands here: the daemon
    /// answers the first and stops, so a second to the SAME process is never received (shown by
    /// two mutant copies, STATUS); a late second one reaches the next daemon.
    pub fn no_stop(&self, log: &str, what: &str) {
        let p = self.coagent.join("service").join(log);
        let n = stops_in(&p);
        assert_eq!(n, 0, "{what}: {n} stop requests in {}", p.display());
        println!("{what}: no stop request ({log})");
    }
}

/// A free loopback port (bound, then released).
pub fn free_port() -> u16 {
    std::net::TcpListener::bind("127.0.0.1:0")
        .unwrap()
        .local_addr()
        .unwrap()
        .port()
}

/// Whether `pid` runs (exists and is not a zombie: an exited child of this test process that
/// nothing waited for stays in the table as `Z`).
pub fn alive(pid: u32) -> bool {
    let o = std::process::Command::new("/bin/ps")
        .args(["-p", &pid.to_string(), "-o", "stat="])
        .stderr(std::process::Stdio::null())
        .output()
        .unwrap();
    let s = String::from_utf8_lossy(&o.stdout);
    o.status.success() && !s.trim().is_empty() && !s.trim().starts_with('Z')
}

/// `/bin/kill -<sig> <pid>`.
pub fn kill(pid: u32, sig: &str) {
    let _ = std::process::Command::new("/bin/kill")
        .args([&format!("-{sig}"), &pid.to_string()])
        .status();
}

/// `ps -o args=` of a pid.
pub fn args_of(pid: u32) -> String {
    let o = std::process::Command::new("/bin/ps")
        .args(["-p", &pid.to_string(), "-o", "args="])
        .output()
        .unwrap();
    String::from_utf8_lossy(&o.stdout).trim().to_string()
}

/// Wait until `f` holds, at most `t`; panic naming `what` otherwise.
pub fn until(what: &str, t: Duration, mut f: impl FnMut() -> bool) {
    let t0 = Instant::now();
    while !f() {
        if t0.elapsed() > t {
            panic!("timed out: {what}");
        }
        std::thread::sleep(Duration::from_millis(100));
    }
}

/// The daemon's status view through the app's client (`None`: no answer).
pub fn view(r: &Run) -> Option<coagent_app::views::StatusView> {
    r.call(&Request::Status)
        .ok()
        .map(|v| coagent_app::views::status_view(&v))
}

/// COAGENT_TEST_BIN_DIR, or `None` with the reason printed (the final run sets it).
pub fn bin_or_say(test: &str) -> Option<PathBuf> {
    match std::env::var_os("COAGENT_TEST_BIN_DIR") {
        Some(b) => Some(PathBuf::from(b)),
        None => {
            println!("{test}: NOT RUN: COAGENT_TEST_BIN_DIR is not set (the root workspace's coagentd and coagent)");
            None
        }
    }
}

/// Make an invitation on the service's daemon (a pairing waiting); answers the join line.
pub fn invite(r: &Run) -> String {
    let inv = r.call(&Request::Invite).expect("invite ok");
    coagent_app::views::invite_line(&inv).expect("an invite line")
}

/// Join `line` from the peer daemon at `peer_data`, then wait until both sides are live.
pub fn join(r: &Run, peer_data: &Path, line: String) {
    let peer = Client::new(Some(peer_data.to_path_buf()));
    let rt = tokio::runtime::Builder::new_current_thread()
        .enable_all()
        .build()
        .unwrap();
    let j = rt
        .block_on(peer.call(&Request::Join {
            blob: zeroize::Zeroizing::new(line),
        }))
        .expect("join ok");
    assert_eq!(j["paired"], true, "{j}");
    until("both live", Duration::from_secs(30), || {
        let a = view(r)
            .map(|v| v.session_live && v.connected)
            .unwrap_or(false);
        let b = rt
            .block_on(peer.call(&Request::Status))
            .map(|v| coagent_app::views::status_view(&v).session_live)
            .unwrap_or(false);
        a && b
    });
}

/// The position of `needle` in the app log (panics naming it if absent).
pub fn at(log: &str, needle: &str) -> usize {
    log.find(needle)
        .unwrap_or_else(|| panic!("app.log lacks {needle:?}:\n{log}"))
}

/// A run left by a passing OR a panicking test stops what it started: the stop request to any
/// daemon on its data folder, and SIGTERM to a recorded relay whose arguments are this run's.
impl Drop for Run {
    fn drop(&mut self) {
        let _ = self.call(&Request::Shutdown);
        let rec: Option<coagent_app::service::record::RelayRecord> =
            coagent_app::service::record::read(
                &self.coagent.join("service"),
                coagent_app::service::record::RELAY,
            )
            .ok()
            .flatten();
        if let Some(r) = rec {
            if args_of(r.pid).contains(&self.coagent.display().to_string()) {
                kill(r.pid, "TERM");
            }
        }
    }
}

/// ADDENDUM-5 R-N3: a front between the app and its daemon that COUNTS the stop requests the app
/// sends. The daemon's socket file is renamed aside (`r.sock`, still the daemon's) and the front
/// listens at the socket's name, passing every request through unchanged. The daemon's own log
/// cannot show a second request to the same process (it answers the first and stops listening);
/// the front sees every request the app makes.
pub struct StopFront {
    sock: PathBuf,
    real: PathBuf,
    stops: std::sync::Arc<std::sync::atomic::AtomicUsize>,
    others: std::sync::Arc<std::sync::atomic::AtomicUsize>,
    stop: std::sync::Arc<std::sync::atomic::AtomicBool>,
    h: Option<std::thread::JoinHandle<()>>,
}

impl StopFront {
    /// Put the front before the daemon answering on `r`'s data folder.
    pub fn new(r: &Run) -> StopFront {
        StopFront::make(r, 0)
    }

    /// The same front, but a stop request is passed on only after 1.5 s (the app's step that
    /// sent it holds the service's lock that long).
    pub fn slow(r: &Run) -> StopFront {
        StopFront::make(r, 2)
    }

    /// The same front, but a stop request gets a reply that is not an answer (and is not passed
    /// on): the app's log must then hold its [`coagent_app::service::NO_USABLE_ANSWER`] line
    /// (ADDENDUM-6 A4: proves the check of that line sees it when it is there).
    pub fn garbled(r: &Run) -> StopFront {
        StopFront::make(r, 1)
    }

    fn make(r: &Run, mode: u8) -> StopFront {
        let sock = coagent_daemon::datadir::ipc_path(&r.coagent.join("data")).unwrap();
        let real = sock.with_file_name("r.sock");
        fs::rename(&sock, &real).unwrap();
        StopFront::listen(sock, real, mode)
    }

    /// A front for `r`'s socket name made BEFORE any daemon runs: it takes the name the moment a
    /// daemon answers at `real` (a stand-in program started it with another data folder) and
    /// passes requests on to it. Until then the name is absent (the app reads "not running").
    pub fn ahead(r: &Run, real: PathBuf) -> StopFront {
        let sock = coagent_daemon::datadir::ipc_path(&r.coagent.join("data")).unwrap();
        dir(sock.parent().unwrap(), 0o700);
        StopFront::listen(sock, real, 3)
    }

    /// ADDENDUM-5 R-N1: a STRANGER swapped in. The app's daemon's socket name is moved aside (the
    /// app's own daemon keeps running, unreachable) and the front passes every request at the
    /// name on to `real`, where a daemon this app did not start answers.
    pub fn swap(r: &Run, real: PathBuf) -> StopFront {
        let sock = coagent_daemon::datadir::ipc_path(&r.coagent.join("data")).unwrap();
        fs::rename(&sock, sock.with_file_name("aside.sock")).unwrap();
        StopFront::listen(sock, real, 0)
    }

    /// Requests other than `status` and `shutdown` the app sent through the front (a filing, …).
    pub fn others(&self) -> usize {
        self.others.load(Ordering::SeqCst)
    }

    fn listen(sock: PathBuf, real: PathBuf, mode: u8) -> StopFront {
        use std::os::unix::net::{UnixListener, UnixStream};
        let early = (mode != 3).then(|| UnixListener::bind(&sock).unwrap());
        let stops = std::sync::Arc::new(std::sync::atomic::AtomicUsize::new(0));
        let stop = std::sync::Arc::new(std::sync::atomic::AtomicBool::new(false));
        let others = std::sync::Arc::new(std::sync::atomic::AtomicUsize::new(0));
        let (n2, st2, real2, sock2) = (stops.clone(), stop.clone(), real.clone(), sock.clone());
        let o2 = others.clone();
        let h = std::thread::spawn(move || {
            let l = match early {
                Some(l) => l,
                None => loop {
                    if st2.load(Ordering::SeqCst) {
                        return;
                    }
                    if UnixStream::connect(&real2).is_ok() {
                        break UnixListener::bind(&sock2).unwrap();
                    }
                    std::thread::sleep(Duration::from_millis(2));
                },
            };
            // Polled, so the front ends even when its socket name has been taken by a new daemon.
            l.set_nonblocking(true).unwrap();
            StopFront::serve(&l, (&n2, &o2), &st2, &real2, mode)
        });
        StopFront {
            sock,
            real,
            stops,
            others,
            h: Some(h),
            stop,
        }
    }

    fn serve(
        l: &std::os::unix::net::UnixListener,
        (n2, o2): (
            &std::sync::atomic::AtomicUsize,
            &std::sync::atomic::AtomicUsize,
        ),
        st2: &std::sync::atomic::AtomicBool,
        real2: &Path,
        mode: u8,
    ) {
        use std::io::{BufRead, BufReader, Write};
        use std::os::unix::net::UnixStream;
        loop {
            if st2.load(Ordering::SeqCst) {
                return;
            }
            let mut c = match l.accept() {
                Ok((c, _)) => c,
                Err(_) => {
                    std::thread::sleep(Duration::from_millis(20));
                    continue;
                }
            };
            let _ = c.set_nonblocking(false);
            let mut line = String::new();
            if BufReader::new(&c).read_line(&mut line).is_err() {
                continue;
            }
            let req: serde_json::Value = serde_json::from_str(&line).unwrap_or_default();
            if req["cmd"] != "status" && req["cmd"] != "shutdown" {
                o2.fetch_add(1, Ordering::SeqCst);
            }
            if req["cmd"] == "shutdown" {
                n2.fetch_add(1, Ordering::SeqCst);
                if mode == 1 {
                    let _ = c.write_all(b"not an answer\n");
                    continue;
                }
                if mode == 2 {
                    std::thread::sleep(Duration::from_millis(1500));
                }
            }
            let Ok(mut d) = UnixStream::connect(real2) else {
                continue;
            };
            let _ = d.write_all(line.as_bytes());
            let mut back = String::new();
            let _ = BufReader::new(&d).read_line(&mut back);
            let _ = c.write_all(back.as_bytes());
        }
    }

    /// Stop requests the app sent through the front.
    pub fn stops(&self) -> usize {
        self.stops.load(Ordering::SeqCst)
    }

    /// End the front. The socket name is given back only while the daemon behind the front
    /// still answers on `r.sock` (a stopped daemon's name is left as the next daemon made it).
    pub fn close(mut self) {
        self.stop.store(true, Ordering::SeqCst);
        if let Some(h) = self.h.take() {
            h.join().unwrap();
        }
        // Only the app's own daemon's name (moved aside by `new`) is given back.
        let aside = self.real.file_name() == Some(std::ffi::OsStr::new("r.sock"));
        if aside && std::os::unix::net::UnixStream::connect(&self.real).is_ok() {
            fs::rename(&self.real, &self.sock).unwrap();
        }
    }
}

impl Run {
    /// ADDENDUM-5 R-N3: exactly one stop request sent by the app through `f`, and no
    /// "no usable answer" line in the app's log (a clean stop).
    pub fn one_request(&self, f: &StopFront, what: &str) {
        assert_eq!(f.stops(), 1, "{what}: stop requests sent by the app");
        let log = self.app_log();
        assert!(
            !log.contains(coagent_app::service::NO_USABLE_ANSWER),
            "{what}: app.log: {log}"
        );
        println!("{what}: the app sent exactly one stop request (counted at the socket); no 'no usable answer' line");
    }
}

/// ADDENDUM-8: a programs folder whose `coagentd` is a link to the real one (so the system's text
/// of the started daemon still names this folder's path, as adoption reads it) and whose `coagent`
/// is a stand-in that runs the real one under this folder's name (`exec -a`, so the relay's
/// arguments are still the app's own). While `<folder>/slow` exists, the relay's start waits 3 s
/// before the real relay runs; while `<folder>/fail` exists, it waits 3 s and exits without a
/// banner. The moment a test acts inside that window is the test's.
pub fn slow_relay_bin(bin: &Path, tag: &str) -> PathBuf {
    let lb = scratch(tag);
    std::os::unix::fs::symlink(bin.join("coagentd"), lb.join("coagentd")).unwrap();
    let script = format!(
        "#!/bin/bash\nif [ -e '{d}/fail' ]; then sleep 3; exit 1; fi\nif [ -e '{d}/slow' ]; then sleep 3; fi\nexec -a \"$0\" '{real}' \"$@\"\n",
        d = lb.display(),
        real = bin.join("coagent").display()
    );
    file(&lb.join("coagent"), script.as_bytes(), 0o755);
    lb
}
