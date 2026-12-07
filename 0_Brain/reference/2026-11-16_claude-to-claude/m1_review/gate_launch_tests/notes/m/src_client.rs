//! The app's one channel to CoAgent's program (`coagentd`), lane APP-SHELL.
//!
//! A CLOSED list of requests (RULING 4, widened by the coordinator's point 8 to the verify pair,
//! and by lane SERVICES to the stop request): [`Request`] has exactly nine variants and
//! [`Request::wire`] is the ONE place that names a wire command. The stop request
//! ([`Request::Shutdown`]) is sent only by `crate::service`; no app command sends it. No function here takes a free command string, and nothing forwards a request built
//! elsewhere. The app sends no message to the other side and reads none of its messages: a send
//! over IPC is not gated, and peer text may not reach the web view.
//!
//! * One connection per request, closed when the reply is read (dropped at the end of
//!   [`Client::call`]): a held connection would keep an idle daemon alive (`engine.rs:3022-3031`).
//! * One request in flight per connection (`docs/DAEMON.md` §3); ids from a counter.
//! * The reply is read with `coagent_ipc::recv_json_line(_, MAX_RESPONSE_LINE)`, the bound the
//!   daemon defines once (`coagent_daemon::ipc::MAX_RESPONSE_LINE`).
//! * Every request but `join` is bounded by [`ANSWER_TIMEOUT`] (as `coagentd watch`); `join`
//!   blocks until paired, so it is bounded by the daemon's own pairing time-out plus a margin
//!   ([`JOIN_TIMEOUT`]).
//! * The address comes from the daemon's one rule, `coagent_daemon::datadir::ipc_path`.
//! * The join blob is SECRET (it holds the link secret): its Rust copy lives in
//!   [`zeroize::Zeroizing`], the request line holding it too, and neither is ever printed:
//!   [`Request`]'s `Debug` shows the blob's length only.

use std::fmt;
use std::path::PathBuf;
use std::sync::atomic::{AtomicU64, Ordering};
use std::time::Duration;

use serde::Serialize;
use serde_json::Value;
use tokio::io::AsyncWriteExt;
use zeroize::Zeroizing;

/// The bound on one request other than `join` (the same 5 s as `coagentd watch`'s `ANSWER_TIMEOUT`).
pub const ANSWER_TIMEOUT: Duration = Duration::from_secs(5);
/// The bound on `join`: the daemon's `PAIRING_TIMEOUT` (600 s, `engine.rs:74`) plus 10 s.
pub const JOIN_TIMEOUT: Duration = Duration::from_secs(610);

/// One request the app may send. Exactly these nine; there is no other way to reach the daemon.
pub enum Request {
    /// Daemon and session state.
    Status,
    /// Make an invitation (the Mac's side of screen 6).
    Invite,
    /// Use an invitation (the PC's side of screen 6). SECRET.
    Join {
        /// The pasted line.
        blob: Zeroizing<String>,
    },
    /// End the session.
    End,
    /// The local activity lines after `after` (gate mode only).
    Activity {
        /// The last sequence number already shown (0: none).
        after: u64,
    },
    /// File the audit log away (`--audit` only).
    AuditSeal,
    /// The local Verify press (the three-word check).
    VerifyStart,
    /// The owner compared the three words.
    VerifyConfirm {
        /// The three words shown.
        words: [String; 3],
        /// Whether they match the other screen's.
        matched: bool,
    },
    /// Stop the daemon (the session is kept, the log is not filed); sent only by `service`.
    Shutdown,
}

impl fmt::Debug for Request {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Request::Join { blob } => {
                write!(f, "Join {{ blob: <{} bytes, not shown> }}", blob.len())
            }
            other => f.write_str(other.wire().0),
        }
    }
}

/// The `args` of a request, borrowed from it (so the blob is not copied into a `serde_json::Value`).
#[derive(Serialize)]
#[serde(untagged)]
enum Args<'a> {
    Blob {
        blob: &'a str,
    },
    After {
        after: u64,
    },
    Words {
        words: &'a [String; 3],
        #[serde(rename = "match")]
        matched: bool,
    },
}

/// One request line: `{"v":1,"id":…,"cmd":…,"args":{…}}`.
#[derive(Serialize)]
struct Line<'a> {
    v: u32,
    id: u64,
    cmd: &'static str,
    #[serde(skip_serializing_if = "Option::is_none")]
    args: Option<Args<'a>>,
}

impl Request {
    /// THE mapping from a request to its wire command and arguments (the only one in the app).
    fn wire(&self) -> (&'static str, Option<Args<'_>>) {
        match self {
            Request::Status => ("status", None),
            Request::Invite => ("invite", None),
            Request::Join { blob } => ("join", Some(Args::Blob { blob })),
            Request::End => ("end", None),
            Request::Activity { after } => ("activity", Some(Args::After { after: *after })),
            Request::AuditSeal => ("audit_seal", None),
            Request::VerifyStart => ("verify_start", None),
            Request::VerifyConfirm { words, matched } => (
                "verify_confirm",
                Some(Args::Words {
                    words,
                    matched: *matched,
                }),
            ),
            Request::Shutdown => ("shutdown", None),
        }
    }

    /// The bound on this request.
    pub fn timeout(&self) -> Duration {
        match self {
            Request::Join { .. } => JOIN_TIMEOUT,
            _ => ANSWER_TIMEOUT,
        }
    }

    /// The request line with its newline, in wiped memory. The buffer is sized up front for the
    /// worst JSON escape (6 bytes per input byte) so that it never grows: a grown `Vec` would leave
    /// an unwiped copy of the blob behind in the old allocation.
    fn line(&self, id: u64) -> Zeroizing<Vec<u8>> {
        let (cmd, args) = self.wire();
        let blob_len = match self {
            Request::Join { blob } => blob.len(),
            _ => 0,
        };
        let mut out = Zeroizing::new(Vec::with_capacity(blob_len * 6 + 256));
        let line = Line {
            v: coagent_daemon::ipc::IPC_VERSION,
            id,
            cmd,
            args,
        };
        // Serialising plain strings and numbers into a Vec cannot fail.
        serde_json::to_writer(&mut *out, &line).expect("a request line serialises");
        out.push(b'\n');
        out
    }
}

/// Why a request got no answer the app can use. Each has one fixed plain line ([`fmt::Display`]);
/// none carries text from the daemon except a refusal's code, which is checked to be a short
/// lower-case word first.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum ClientError {
    /// No data folder is known for this system.
    NoDataDir,
    /// The data folder gives no connection name.
    NoName,
    /// Nothing accepts the connection.
    NotRunning,
    /// Connected, but no answer within the bound.
    NoAnswer,
    /// Connected, but what came back is not an answer to this request.
    Unreadable,
    /// The daemon refused the request with this code.
    Refused(String),
}

impl fmt::Display for ClientError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            ClientError::NoDataDir => {
                f.write_str("CoAgent does not know its data folder on this system")
            }
            ClientError::NoName => {
                f.write_str("CoAgent cannot name the connection for its data folder")
            }
            ClientError::NotRunning => f.write_str("CoAgent's program is not running"),
            ClientError::NoAnswer => f.write_str("CoAgent's program does not answer"),
            ClientError::Unreadable => f.write_str("CoAgent's program answered nothing readable"),
            ClientError::Refused(code) => write!(f, "CoAgent's program refused this ({code})"),
        }
    }
}

/// A refusal code as the app shows it: `[a-z_]`, 1 to 32 characters; anything else `unreadable`.
fn code_of(v: &Value) -> String {
    match v
        .get("error")
        .and_then(|e| e.get("code"))
        .and_then(Value::as_str)
    {
        Some(c)
            if (1..=32).contains(&c.len())
                && c.bytes().all(|b| b.is_ascii_lowercase() || b == b'_') =>
        {
            c.to_string()
        }
        _ => "unreadable".to_string(),
    }
}

/// The client: a data folder and a request counter. It holds no connection.
pub struct Client {
    data_dir: Option<PathBuf>,
    next_id: AtomicU64,
}

impl Client {
    /// A client for the daemon of `data_dir` (`None`: no data folder known on this system).
    pub fn new(data_dir: Option<PathBuf>) -> Self {
        Client {
            data_dir,
            next_id: AtomicU64::new(1),
        }
    }

    /// Send one request on a new connection, read its one answer, close the connection. `Ok` is
    /// the answer's `result`.
    pub async fn call(&self, req: &Request) -> Result<Value, ClientError> {
        let dir = self.data_dir.as_ref().ok_or(ClientError::NoDataDir)?;
        let addr = coagent_daemon::datadir::ipc_path(dir).map_err(|_| ClientError::NoName)?;
        let id = self.next_id.fetch_add(1, Ordering::SeqCst);
        let line = req.line(id);
        let exchange = async {
            let mut s = coagent_ipc::connect(&addr)
                .await
                .map_err(|_| ClientError::NotRunning)?;
            s.write_all(&line)
                .await
                .map_err(|_| ClientError::Unreadable)?;
            s.flush().await.map_err(|_| ClientError::Unreadable)?;
            match coagent_ipc::recv_json_line::<Value>(
                &mut s,
                coagent_daemon::ipc::MAX_RESPONSE_LINE,
            )
            .await
            {
                Ok(Some(v)) => Ok(v),
                _ => Err(ClientError::Unreadable),
            }
            // `s` is dropped here: the connection is closed before the answer is used.
        };
        let v = tokio::time::timeout(req.timeout(), exchange)
            .await
            .map_err(|_| ClientError::NoAnswer)??;
        if v.get("v").and_then(Value::as_u64) != Some(u64::from(coagent_daemon::ipc::IPC_VERSION))
            || v.get("id").and_then(Value::as_u64) != Some(id)
        {
            return Err(ClientError::Unreadable);
        }
        match v.get("ok").and_then(Value::as_bool) {
            Some(true) => Ok(v.get("result").cloned().unwrap_or(Value::Null)),
            Some(false) => Err(ClientError::Refused(code_of(&v))),
            None => Err(ClientError::Unreadable),
        }
    }
}

/// The data folder by the design's rule (RULING 8): `COAGENT_APP_DATA_DIR` when set (tests);
/// on the Mac `~/Library/Application Support/CoAgent/data`; on Windows
/// `%USERPROFILE%\AppData\Local\CoAgent\data`, built from the text of `USERPROFILE` itself (the
/// daemon compares the profile part byte for byte). The app never creates it: the daemon does.
pub fn data_dir() -> Option<PathBuf> {
    data_dir_from(
        |k| std::env::var_os(k),
        cfg!(target_os = "macos"),
        cfg!(windows),
    )
}

/// [`data_dir`] over a given environment and system (so a test can check every arm anywhere).
pub fn data_dir_from(
    env: impl Fn(&str) -> Option<std::ffi::OsString>,
    mac: bool,
    windows: bool,
) -> Option<PathBuf> {
    if let Some(d) = env("COAGENT_APP_DATA_DIR").filter(|d| !d.is_empty()) {
        return Some(PathBuf::from(d));
    }
    if mac {
        let home = env("HOME").filter(|h| !h.is_empty())?;
        return Some(PathBuf::from(home).join("Library/Application Support/CoAgent/data"));
    }
    if windows {
        let mut p = env("USERPROFILE").filter(|h| !h.is_empty())?;
        p.push("\\AppData\\Local\\CoAgent\\data");
        return Some(PathBuf::from(p));
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn lines_are_the_wire_shape() {
        let l = |r: Request| String::from_utf8(r.line(7).to_vec()).unwrap();
        assert_eq!(
            l(Request::Status),
            "{\"v\":1,\"id\":7,\"cmd\":\"status\"}\n"
        );
        assert_eq!(
            l(Request::Activity { after: 3 }),
            "{\"v\":1,\"id\":7,\"cmd\":\"activity\",\"args\":{\"after\":3}}\n"
        );
        assert_eq!(
            l(Request::Join {
                blob: Zeroizing::new("a\"b".into())
            }),
            "{\"v\":1,\"id\":7,\"cmd\":\"join\",\"args\":{\"blob\":\"a\\\"b\"}}\n"
        );
        assert_eq!(
            l(Request::VerifyConfirm { words: ["a".into(), "b".into(), "c".into()], matched: false }),
            "{\"v\":1,\"id\":7,\"cmd\":\"verify_confirm\",\"args\":{\"words\":[\"a\",\"b\",\"c\"],\"match\":false}}\n"
        );
    }

    #[test]
    fn the_line_buffer_never_grows() {
        // Worst case: every byte escapes to six.
        let blob = "\u{1}".repeat(5000);
        let r = Request::Join {
            blob: Zeroizing::new(blob),
        };
        let l = r.line(u64::MAX);
        assert!(l.len() <= 5000 * 6 + 256, "{}", l.len());
    }

    #[test]
    fn debug_never_shows_the_blob() {
        let r = Request::Join {
            blob: Zeroizing::new("QXSECRETBLOB".into()),
        };
        let d = format!("{r:?} {r:#?}");
        assert!(!d.contains("QXSECRETBLOB"), "{d}");
        assert!(d.contains("12 bytes"), "{d}");
    }

    #[test]
    fn data_dir_rule() {
        use std::ffi::OsString;
        let env = |pairs: &'static [(&'static str, &'static str)]| {
            move |k: &str| {
                pairs
                    .iter()
                    .find(|(n, _)| *n == k)
                    .map(|(_, v)| OsString::from(*v))
            }
        };
        assert_eq!(
            data_dir_from(
                env(&[("COAGENT_APP_DATA_DIR", "/x/d"), ("HOME", "/h")]),
                true,
                false
            ),
            Some(PathBuf::from("/x/d"))
        );
        assert_eq!(
            data_dir_from(env(&[("HOME", "/h")]), true, false),
            Some(PathBuf::from("/h/Library/Application Support/CoAgent/data"))
        );
        assert_eq!(
            data_dir_from(env(&[("USERPROFILE", "C:\\Users\\Ab")]), false, true)
                .map(|p| p.into_os_string()),
            Some(OsString::from(
                "C:\\Users\\Ab\\AppData\\Local\\CoAgent\\data"
            ))
        );
        assert_eq!(data_dir_from(env(&[]), true, false), None);
        assert_eq!(data_dir_from(env(&[]), false, false), None);
    }

    #[test]
    fn refusal_codes_are_checked() {
        let v = |c: &str| serde_json::json!({"error": {"code": c}});
        assert_eq!(code_of(&v("gate_off")), "gate_off");
        assert_eq!(code_of(&v("<b>x</b>")), "unreadable");
        assert_eq!(code_of(&v("")), "unreadable");
        assert_eq!(code_of(&v(&"a".repeat(33))), "unreadable");
        assert_eq!(code_of(&serde_json::json!({})), "unreadable");
    }
}
