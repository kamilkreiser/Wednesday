//! The tray's state line (RULING 10): one of a CLOSED set of fixed lines. No daemon or relay
//! text, no path and no text from the other side ever reaches it; the full reason goes to
//! `<CoAgent>/service/app.log` ([`log`]). The words are placeholders a words lane may replace;
//! the set is fixed here.

use std::io::Write;
use std::path::Path;
use std::time::{SystemTime, UNIX_EPOCH};

/// One state line.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Line {
    /// Nothing known yet (before the first start).
    Starting,
    /// Ours, answering, with the check and the log on (Mac) or plain (PC).
    Running,
    /// A daemon answers that is not adoptable (ADDENDUM-4 points 1-2: its pid is not the
    /// recorded one, its check or its log is off, or it does not run exactly the arguments the
    /// app would give it now): left alone, never stopped, sent nothing; this line, not a running
    /// one, from the probe that meets it; Start session refused until it is gone.
    RunningOutsideUnchecked,
    /// A file of the app's in its service folder, or the service folder or the CoAgent folder
    /// itself, is a link or not a plain file or folder (ADDENDUM-5 R-N2; ADDENDUM-3 N7):
    /// nothing written to it, nothing started.
    FileRefused,
    /// No settings yet (the wizard has not run) or the settings cannot be used.
    NeedSettings,
    /// The settings' work folder is missing, not a folder, or a link.
    WorkFolderMissing,
    /// The program refused to start, exited before answering, or ran without its check or log.
    CouldNotStart,
    /// The program file is missing or cannot be run.
    ProgramMissing,
    /// It stopped by itself and was started again.
    Restarted,
    /// As [`Line::Restarted`] while a session was live.
    RestartedRelink,
    /// It stopped by itself a third time within the bound; not started again.
    StoppedTwice,
    /// Something holds its connection but does not answer.
    NoAnswer,
    /// `Between::Stopped`: it starts with the next session.
    WaitsForSession,
    /// Stopped by the app.
    Stopped,
    /// A session is on (Mac: the meeting point listens on the home network).
    SessionOn,
    /// A session is on (PC).
    SessionOnPc,
    /// No session.
    SessionOff,
    /// A session from before this app started is still open and not filed (ADDENDUM-1 point 2).
    SessionLeftOpen,
    /// A meeting point left from an earlier run was stopped (RULING 7).
    LeftoverRelayStopped,
    /// The meeting point stopped by itself twice within a minute; not started again (T7 7b).
    RelayStoppedItself,
    /// Start session failed (the window's answer says why; the log too).
    SessionNotStarted,
    /// Quit refused: a session is live (RULED point 2).
    QuitRefusedLive,
    /// Quit refused: a pairing waits (ADDENDUM-2 B2).
    QuitRefusedWaiting,
    /// The app could not find its folders or programs at start.
    NoFolders,
}

impl Line {
    /// The fixed text.
    pub fn text(self) -> &'static str {
        match self {
            Line::Starting => "CoAgent's program: checking",
            Line::Running => "CoAgent's program: running",
            Line::RunningOutsideUnchecked => "A CoAgent program is running that this app did not start or cannot vouch for; it is left alone, and Start session is refused until it is gone",
            Line::FileRefused => "CoAgent's program: not started: a file or folder of CoAgent's service is a link, or not a plain file or folder",
            Line::NeedSettings => "CoAgent's program: not started: choose your work folder in CoAgent's window first",
            Line::WorkFolderMissing => "CoAgent's program: not started: your work folder is missing, or is a link rather than a folder",
            Line::CouldNotStart => "CoAgent's program: could not start: see its log",
            Line::ProgramMissing => "CoAgent's program: could not start: the program is missing",
            Line::Restarted => "CoAgent's program: stopped by itself; started again",
            Line::RestartedRelink => "CoAgent's program: stopped by itself; started again (the session may need to be linked again)",
            Line::StoppedTwice => "CoAgent's program: stopped by itself twice; not started again",
            Line::NoAnswer => "CoAgent's program: does not answer",
            Line::WaitsForSession => "CoAgent's program: starts with the next session",
            Line::Stopped => "CoAgent's program: stopped",
            Line::SessionOn => "Session: on (this Mac listens on your home network, port 7443)",
            Line::SessionOnPc => "Session: on",
            Line::SessionOff => "Session: off",
            Line::SessionLeftOpen => "Session: still open from an earlier run and not filed away: start it again or end it",
            Line::LeftoverRelayStopped => "A meeting point left from an earlier run was stopped",
            Line::RelayStoppedItself => "Session: the meeting point stopped by itself and was not started again",
            Line::SessionNotStarted => "Session: could not start; see CoAgent's window or its log",
            Line::QuitRefusedLive => "CoAgent was not quit: a session is live. End the session first, then quit.",
            Line::QuitRefusedWaiting => "CoAgent was not quit: a link to the other computer is being made. Cancel it or let it finish first, then quit.",
            Line::NoFolders => "CoAgent cannot find its folders or its programs on this computer",
        }
    }

    /// A line that says CoAgent's program (or its session) is running: it may stand only while
    /// a fresh probe finds the daemon this app holds (ADDENDUM-8 item 2).
    pub fn is_running_kind(self) -> bool {
        matches!(
            self,
            Line::Running
                | Line::SessionOn
                | Line::SessionOnPc
                | Line::SessionLeftOpen
                | Line::Restarted
                | Line::RestartedRelink
        )
    }

    /// Every line (for tests and the words lane).
    pub const ALL: [Line; 24] = [
        Line::Starting,
        Line::Running,
        Line::RunningOutsideUnchecked,
        Line::FileRefused,
        Line::NeedSettings,
        Line::WorkFolderMissing,
        Line::CouldNotStart,
        Line::ProgramMissing,
        Line::Restarted,
        Line::RestartedRelink,
        Line::StoppedTwice,
        Line::NoAnswer,
        Line::WaitsForSession,
        Line::Stopped,
        Line::SessionOn,
        Line::SessionOnPc,
        Line::SessionOff,
        Line::SessionLeftOpen,
        Line::LeftoverRelayStopped,
        Line::RelayStoppedItself,
        Line::SessionNotStarted,
        Line::QuitRefusedLive,
        Line::QuitRefusedWaiting,
        Line::NoFolders,
    ];
}

/// `YYYY-MM-DD HH:MM:SS` (UTC) for a time since the epoch.
pub fn stamp(t: SystemTime) -> String {
    let s = t
        .duration_since(UNIX_EPOCH)
        .map(|d| d.as_secs())
        .unwrap_or(0);
    let (days, rem) = (s / 86_400, s % 86_400);
    // Civil date from days since 1970-01-01 (Howard Hinnant's algorithm).
    let z = days as i64 + 719_468;
    let era = z.div_euclid(146_097);
    let doe = z - era * 146_097;
    let yoe = (doe - doe / 1460 + doe / 36_524 - doe / 146_096) / 365;
    let doy = doe - (365 * yoe + yoe / 4 - yoe / 100);
    let mp = (5 * doy + 2) / 153;
    let d = doy - (153 * mp + 2) / 5 + 1;
    let m = if mp < 10 { mp + 3 } else { mp - 9 };
    let y = yoe + era * 400 + i64::from(m <= 2);
    format!(
        "{y:04}-{m:02}-{d:02} {:02}:{:02}:{:02}",
        rem / 3600,
        rem % 3600 / 60,
        rem % 60
    )
}

/// The app's own log's name in `<service>`.
pub const APP_LOG: &str = "app.log";

/// Append one dated line to `<service_dir>/app.log` (made 0600 if absent; a link or anything but
/// a plain file there is refused and nothing is written: `record::open_log`). The caller passes
/// only its own fixed words and numbers: no secret, no text from the other side, no code.
pub fn log(service_dir: &Path, line: &str) {
    if let Ok(mut f) = super::record::open_log(&service_dir.join(APP_LOG)) {
        let _ = writeln!(f, "{} {line}", stamp(SystemTime::now()));
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::time::Duration;

    #[test]
    fn stamps() {
        assert_eq!(stamp(UNIX_EPOCH), "1970-01-01 00:00:00");
        assert_eq!(
            stamp(UNIX_EPOCH + Duration::from_secs(1_765_046_096)),
            "2025-12-06 18:34:56"
        );
        assert_eq!(
            stamp(UNIX_EPOCH + Duration::from_secs(951_782_400)),
            "2000-02-29 00:00:00"
        );
    }

    #[test]
    fn lines_are_plain() {
        for l in Line::ALL {
            let t = l.text();
            assert!(
                !t.contains('/') && !t.contains('`') && !t.contains('"'),
                "{t}"
            );
        }
    }
}
