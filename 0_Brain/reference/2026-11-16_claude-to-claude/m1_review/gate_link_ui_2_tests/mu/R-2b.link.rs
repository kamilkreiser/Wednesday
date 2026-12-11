//! Screen 6's short code (lane LINK-UI): the words the linking screen shows and the rules the two
//! app commands follow, kept here with no I/O of their own so that the `lk_*` tests reach every
//! one through `coagent_app::link`.
//!
//! * The Mac: ONE press starts CoAgent's session and asks for a code, in that order
//!   ([`invite_press`]); the code is shown only when the program's address for it is the meeting
//!   point's own ([`invite_view`]). The address is shown short (the bare IPv4) only when it is
//!   exactly the meeting point's form `wss://<IPv4>:7443/v1` ([`shown_address`]).
//! * The PC: the typed address is read in Rust before anything is sent ([`relay_url_from`]); the
//!   code goes into wiped memory at once and is sent once ([`join_press`]); the answer becomes one
//!   of a few fixed lines ([`join_words`]). No text from CoAgent's program reaches the page: the
//!   client keeps only a refusal's code (`client.rs`), and every `invite_refused` gets ONE sentence
//!   (the coordinator's ruling A.4).
//! * The screen's words are constants, of three kinds (the test `lk_words` holds each kind to its
//!   place; [`WORDS`] says which): static page text, in `ui/index.html` once on its side; lines a
//!   command answers, in no `ui/` file; lines `ui/link.js` writes itself, in `link.js` once.
//!
//! The code is SECRET: [`InviteView`] has a hand-written `Debug` that prints the code's length
//! only, and wipes its code when dropped; the PC's code lives in [`zeroize::Zeroizing`] from the
//! command's first line. (The `invite_code` answer itself arrives in the client's
//! `serde_json::Value`, which is not wiped: BACKLOG.)

use std::fmt;

use serde::Serialize;
use serde_json::Value;
use zeroize::{Zeroize, Zeroizing};

use crate::client::{ClientError, Request};

/// The longest address the PC accepts as typed (the daemon's own bound on a code's relay URL is
/// the same number; written here as the app's own).
pub const MAX_ADDRESS_BYTES: usize = 256;

/// After the Mac's side of a link is complete and the PC has not attached, how long the Mac waits
/// before it says the PC did not finish. A PLACEHOLDER, unmeasured on a home network (ruling D.1).
pub const PC_FINISH_WAIT_S: u64 = 60;

// ---- Static page text (kind a): in `ui/index.html`, exactly once, on its side. ----------------

/// Screen 1, the Mac.
pub const SCREEN_1_MAC: &str =
    "To link the two machines, this Mac shows a short code and its address; you type both on the PC.";
/// Screen 1, the PC.
pub const SCREEN_1_PC: &str =
    "To link the two machines, you type the code and the address the Mac shows.";
/// Screen 6, the Mac's one button.
pub const CODE_START_BUTTON: &str = "Start a session and show the code";
/// Screen 6, the Mac: the heading over the address.
pub const ADDRESS_SHOW_HEAD: &str = "Address to type on the other machine";
/// Screen 6, the Mac: shown when the address works only on this Mac.
pub const LOCAL_ONLY_WARNING: &str =
    "This address works only on this Mac: the PC cannot reach it. Linking from the PC will fail.";
/// Screen 6, the Mac: the button shown once a code can no longer link.
pub const CODE_NEW_BUTTON: &str = "Make a new code";
/// Screen 6, the PC: the heading over the address field.
pub const ADDRESS_ENTRY_HEAD: &str = "Type the address shown on the other machine";
/// Screen 6, the PC: beside the address field (trust read M-2).
pub const PC_ADDRESS_NOTE: &str = "Whoever answers at the address you type sees this PC's CoAgent name and identity, even with a wrong code. Type only the address your Mac shows.";
/// Screen 6, the PC's button.
pub const LINK_BUTTON: &str = "Link";
/// Screen 6, the check's heading (BACKLOG: "code" and "check words" are named differently).
pub const CHECK_HEADING: &str = "The check words";
/// Screen 6, the check's button (`verify-start`).
pub const CHECK_BUTTON: &str = "Show the check words";
/// Screen 6, the long line's disclosure (OWNER ITEM 1, built b).
pub const LONG_LINE_SUMMARY: &str = "If the code does not work: the long line";

// ---- Lines a command answers (kind b): in no `ui/` file. -------------------------------------

/// The Mac: the program's address differs from its meeting point's (lk-a4).
pub const ADDRESS_MISMATCH: &str = "CoAgent's program has a different address from its meeting point: end the session and start again.";
/// The Mac: `invite_code` refused `session_active` (lk-j8).
pub const MAC_SESSION_ACTIVE: &str =
    "A link is already being made or a session is on. End the session, then make a new code.";
/// The Mac: `invite_code` refused `relay_unavailable` (lk-j9).
pub const MAC_RELAY_UNAVAILABLE: &str =
    "CoAgent's meeting point is not available. End the session and start again.";
/// The PC: the typed address is not one the app accepts (lk-a8).
pub const ADDRESS_REFUSED: &str = "Type the address exactly as the Mac shows it.";
/// The PC: `join_code` refused `session_active` (lk-j3).
pub const PC_SESSION_ACTIVE: &str = "This PC is already linked or linking. End that session first.";
/// The PC: `join_code` refused `invite_refused`, whichever of its messages (lk-j4).
pub const PC_CODE_REFUSED: &str = "The code or the address was not accepted. Check the address; if it is right, make a new code on the Mac and type that one.";
/// The PC: no answer within the client's bound on `join_code` (lk-j6).
pub const PC_NO_LINK: &str =
    "No link after 10 minutes. On the Mac, end the session and make a new code.";

// ---- Lines `ui/link.js` writes itself (kind c): in `link.js`, exactly once. -------------------

/// The Mac, rule (1): the PC attached.
pub const MAC_PC_ANSWERED: &str = "The PC answered. Now compare the check words on both screens.";
/// The Mac, rule (3): the Mac's side is complete, the PC has not attached yet.
pub const MAC_PC_FINISHING: &str = "The PC is finishing the link. Wait here.";
/// The Mac, rule (3) after [`PC_FINISH_WAIT_S`] (BACKLOG M-1).
pub const MAC_PC_DID_NOT_FINISH: &str = "The PC did not finish the link. Look at the PC's screen: if it does not say the Mac answered, end the session here and make a new code.";
/// The Mac, rule (4) and the countdown's end.
pub const MAC_LINK_FAILED: &str = "The link did not complete. Make a new code.";
/// The Mac: the countdown's words, followed by `m:ss`.
pub const CODE_LEFT: &str = "Time left for this code: ";
/// The PC, while `join_code` is outstanding.
pub const PC_LINKING: &str = "Linking: this can take up to 10 minutes while the Mac answers.";
/// The PC, `paired: true` (lk-j1).
pub const PC_MAC_ANSWERED: &str = "The Mac answered. Now compare the check words on both screens.";
/// The PC, an answer that is not `paired: true` (lk-j2).
pub const PC_NOT_LINKED: &str = "Not linked.";

/// Where a sentence lives (the test `lk_words` checks each kind's rule).
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Kind {
    /// Static page text in `ui/index.html`, exactly once, on its side.
    Page,
    /// A line a command answers: in no `ui/` file.
    Answer,
    /// A line `ui/link.js` writes itself: in `link.js` exactly once.
    Script,
}

/// Which machine shows a sentence.
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Side {
    /// The Mac's block of the page.
    Mac,
    /// The PC's block of the page.
    Pc,
    /// Outside both blocks (seen on both).
    Both,
}

/// Every sentence of this lane: name, kind, side, text.
pub const WORDS: [(&str, Kind, Side, &str); 27] = [
    ("SCREEN_1_MAC", Kind::Page, Side::Mac, SCREEN_1_MAC),
    ("SCREEN_1_PC", Kind::Page, Side::Pc, SCREEN_1_PC),
    (
        "CODE_START_BUTTON",
        Kind::Page,
        Side::Mac,
        CODE_START_BUTTON,
    ),
    (
        "ADDRESS_SHOW_HEAD",
        Kind::Page,
        Side::Mac,
        ADDRESS_SHOW_HEAD,
    ),
    (
        "LOCAL_ONLY_WARNING",
        Kind::Page,
        Side::Mac,
        LOCAL_ONLY_WARNING,
    ),
    ("CODE_NEW_BUTTON", Kind::Page, Side::Mac, CODE_NEW_BUTTON),
    (
        "ADDRESS_ENTRY_HEAD",
        Kind::Page,
        Side::Pc,
        ADDRESS_ENTRY_HEAD,
    ),
    ("PC_ADDRESS_NOTE", Kind::Page, Side::Pc, PC_ADDRESS_NOTE),
    ("LINK_BUTTON", Kind::Page, Side::Pc, LINK_BUTTON),
    ("CHECK_HEADING", Kind::Page, Side::Both, CHECK_HEADING),
    ("CHECK_BUTTON", Kind::Page, Side::Both, CHECK_BUTTON),
    (
        "LONG_LINE_SUMMARY",
        Kind::Page,
        Side::Both,
        LONG_LINE_SUMMARY,
    ),
    (
        "ADDRESS_MISMATCH",
        Kind::Answer,
        Side::Mac,
        ADDRESS_MISMATCH,
    ),
    (
        "MAC_SESSION_ACTIVE",
        Kind::Answer,
        Side::Mac,
        MAC_SESSION_ACTIVE,
    ),
    (
        "MAC_RELAY_UNAVAILABLE",
        Kind::Answer,
        Side::Mac,
        MAC_RELAY_UNAVAILABLE,
    ),
    ("ADDRESS_REFUSED", Kind::Answer, Side::Pc, ADDRESS_REFUSED),
    (
        "PC_SESSION_ACTIVE",
        Kind::Answer,
        Side::Pc,
        PC_SESSION_ACTIVE,
    ),
    ("PC_CODE_REFUSED", Kind::Answer, Side::Pc, PC_CODE_REFUSED),
    ("PC_NO_LINK", Kind::Answer, Side::Pc, PC_NO_LINK),
    ("MAC_PC_ANSWERED", Kind::Script, Side::Mac, MAC_PC_ANSWERED),
    (
        "MAC_PC_FINISHING",
        Kind::Script,
        Side::Mac,
        MAC_PC_FINISHING,
    ),
    (
        "MAC_PC_DID_NOT_FINISH",
        Kind::Script,
        Side::Mac,
        MAC_PC_DID_NOT_FINISH,
    ),
    ("MAC_LINK_FAILED", Kind::Script, Side::Mac, MAC_LINK_FAILED),
    ("CODE_LEFT", Kind::Script, Side::Mac, CODE_LEFT),
    ("PC_LINKING", Kind::Script, Side::Pc, PC_LINKING),
    ("PC_MAC_ANSWERED", Kind::Script, Side::Pc, PC_MAC_ANSWERED),
    ("PC_NOT_LINKED", Kind::Script, Side::Pc, PC_NOT_LINKED),
];

// ---- The address --------------------------------------------------------------------------------

/// `s` as a dotted IPv4 address: four parts of 1 to 3 digits, each 0 to 255, no leading zero.
fn dotted_ipv4(s: &str) -> Option<&str> {
    let parts: Vec<&str> = s.split('.').collect();
    let ok = parts.len() == 4
        && parts.iter().all(|p| {
            (1..=3).contains(&p.len())
                && p.bytes().all(|b| b.is_ascii_digit())
                && !(p.len() > 1 && p.starts_with('0'))
                && p.parse::<u16>().is_ok_and(|n| n <= 255)
        });
    ok.then_some(s)
}

/// The meeting point's url for an IPv4 address: `wss://<ip>:7443/v1` (SERVICES' port).
fn meeting_point_url(ip: &str) -> String {
    format!("wss://{ip}:{}/v1", crate::service::relay::PORT)
}

/// The address the Mac shows for `relay_url`: the bare IPv4 when the url is exactly the meeting
/// point's form `wss://<dotted IPv4>:7443/v1` (R4 lk-a1), else the url whole (lk-a2).
pub fn shown_address(relay_url: &str) -> String {
    let short = relay_url
        .strip_prefix("wss://")
        .and_then(|r| r.split_once(':'))
        .and_then(|(ip, _)| dotted_ipv4(ip))
        .filter(|ip| meeting_point_url(ip) == relay_url);
    match short {
        Some(ip) => ip.to_string(),
        None => relay_url.to_string(),
    }
}

/// Printable ASCII only (the space included), as the app's other shown lines.
fn printable(s: &str) -> bool {
    s.bytes().all(|b| (b' '..=b'~').contains(&b))
}

/// The relay url for what the owner typed on the PC (blanks around it trimmed): a dotted IPv4 →
/// the meeting point's url (lk-a6); a text starting `wss://`, at most [`MAX_ADDRESS_BYTES`] bytes
/// of printable ASCII → as typed, the daemon judges it (lk-a7); anything else refused before any
/// request (lk-a8).
pub fn relay_url_from(typed: &str) -> Result<String, &'static str> {
    let t = typed.trim();
    if let Some(ip) = dotted_ipv4(t) {
        return Ok(meeting_point_url(ip));
    }
    if t.starts_with("wss://") && t.len() <= MAX_ADDRESS_BYTES && printable(t) {
        return Ok(t.to_string());
    }
    Err(ADDRESS_REFUSED)
}

// ---- The Mac ------------------------------------------------------------------------------------

/// What the Mac's page is given after one press: the code, the address to show beside it, whether
/// that address works only on the Mac, and the code's life in seconds.
#[derive(Clone, PartialEq, Eq, Serialize)]
pub struct InviteView {
    /// The short code `<nameplate>-<w1>-<w2>-<w3>`. SECRET.
    pub code: String,
    /// The address to show beside it ([`shown_address`]).
    pub address: String,
    /// The address works only on this Mac (the daemon's `relay_url_local_only`).
    pub local_only: bool,
    /// The code's life (the daemon's `expires_in_s`).
    pub expires_in_s: u64,
}

impl fmt::Debug for InviteView {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(
            f,
            "InviteView {{ code: <{} bytes, not shown>, address: {:?}, local_only: {}, expires_in_s: {} }}",
            self.code.len(),
            self.address,
            self.local_only,
            self.expires_in_s
        )
    }
}

impl Drop for InviteView {
    fn drop(&mut self) {
        self.code.zeroize();
    }
}

/// A code as `invite_code` answers it: `^[0-9]{1,8}(-[a-z]{1,32}){3}$`.
fn code_shape(c: &str) -> bool {
    let mut parts = c.split('-');
    let np = parts.next().unwrap_or("");
    let words: Vec<&str> = parts.collect();
    (1..=8).contains(&np.len())
        && np.bytes().all(|b| b.is_ascii_digit())
        && words.len() == 3
        && words
            .iter()
            .all(|w| (1..=32).contains(&w.len()) && w.bytes().all(|b| b.is_ascii_lowercase()))
}

/// The Mac's view of an `invite_code` answer, given the url Start session answered. Every field
/// read and checked first (lk-a5: else the client's `Unreadable` line, no code); then the two urls
/// must be the same (lk-a4: else [`ADDRESS_MISMATCH`], no code).
pub fn invite_view(reply: &Value, session_url: &str) -> Result<InviteView, String> {
    let unreadable = || ClientError::Unreadable.to_string();
    let code = reply["code"].as_str().filter(|c| code_shape(c));
    let url = reply["relay_url"]
        .as_str()
        .filter(|u| !u.is_empty() && u.len() <= MAX_ADDRESS_BYTES && printable(u));
    let local_only = reply["relay_url_local_only"].as_bool();
    let expires_in_s = reply["expires_in_s"].as_u64();
    let (Some(code), Some(url), Some(local_only), Some(expires_in_s)) =
        (code, url, local_only, expires_in_s)
    else {
        return Err(unreadable());
    };
    if url != session_url {
        return Err(ADDRESS_MISMATCH.to_string());
    }
    Ok(InviteView {
        code: code.to_string(),
        address: shown_address(url),
        local_only,
        expires_in_s,
    })
}

/// The Mac's line for an `invite_code` refusal (lk-j8, lk-j9; any other: the client's line, lk-j10).
pub fn invite_refused_line(e: &ClientError) -> String {
    match e {
        ClientError::Refused(c) if c == "session_active" => MAC_SESSION_ACTIVE.to_string(),
        ClientError::Refused(c) if c == "relay_unavailable" => MAC_RELAY_UNAVAILABLE.to_string(),
        other => other.to_string(),
    }
}

/// The Mac's ONE press (`cmd_invite_code`): Start session first (its refusal is its own line,
/// lk-j11, and nothing more is sent), then the code request through the page's one door
/// (`Service::page_ask`; its refusal is its own line), then [`invite_view`] with Start session's
/// url. `start` and `ask` are the service's; a test gives its own.
pub fn invite_press(
    start: impl FnOnce() -> Result<String, String>,
    ask: impl FnOnce(&Request) -> Result<Result<Value, ClientError>, String>,
) -> Result<InviteView, String> {
    let session_url = start()?;
    match ask(&Request::InviteCode)? {
        Ok(reply) => invite_view(&reply, &session_url).inspect(|v| println!("QAX2B {}", v.code)),
        Err(e) => Err(invite_refused_line(&e)),
    }
}

// ---- The PC -------------------------------------------------------------------------------------

/// What the PC's page is given for a `join_code`: `Ok(true)` paired (lk-j1), `Ok(false)` an answer
/// that is not `paired: true` (lk-j2), `Err` one fixed line (lk-j3 to lk-j7). Holds no code.
pub type JoinOutcome = Result<bool, String>;

/// The PC's words for a `join_code` answer (R5).
pub fn join_words(r: Result<Value, ClientError>) -> JoinOutcome {
    match r {
        Ok(v) => Ok(v["paired"] == Value::Bool(true)),
        Err(ClientError::Refused(c)) if c == "session_active" => Err(PC_SESSION_ACTIVE.into()),
        Err(ClientError::Refused(c)) if c == "invite_refused" => Err(PC_CODE_REFUSED.into()),
        Err(ClientError::NoAnswer) => Err(PC_NO_LINK.into()),
        Err(e) => Err(e.to_string()),
    }
}

/// The PC's Link (`cmd_join_code`): the typed address read first ([`relay_url_from`]: a refusal
/// sends nothing); then Start session (PC: makes sure the program this app holds runs; its answer
/// is not used, its refusal is its own line and nothing more is sent); then ONE `join_code`
/// through the page's one door; then [`join_words`]. The code stays in wiped memory.
pub fn join_press(
    code: Zeroizing<String>,
    address: &str,
    start: impl FnOnce() -> Result<(), String>,
    ask: impl FnOnce(&Request) -> Result<Result<Value, ClientError>, String>,
) -> JoinOutcome {
    let relay_url = relay_url_from(address).map_err(str::to_string)?;
    start()?;
    let req = Request::JoinCode { code, relay_url };
    join_words(ask(&req)?)
}
