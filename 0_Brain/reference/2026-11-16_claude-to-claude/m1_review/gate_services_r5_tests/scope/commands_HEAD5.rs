//! The app commands the page may invoke: one per client request, nothing else (lane APP-SHELL).
//! Each takes typed arguments (never a command name or a raw request) and answers a small typed
//! view (`crate::views`) or one fixed plain line; no daemon answer is passed through as it came.

use tauri::State;
use zeroize::Zeroizing;

use crate::client::{Client, ClientError, Request};
use crate::service::{login, Service, SessionStart};
use crate::views::{self, ActivityView, Cursor, StatusView};

fn line(e: ClientError) -> String {
    e.to_string()
}

/// The session as the frame needs it.
#[tauri::command]
pub async fn cmd_status(service: State<'_, Service>) -> Result<StatusView, String> {
    let s = service.inner().clone();
    off_thread(move || s.page_ask(&Request::Status))
        .await??
        .map(|r| views::status_view(&r))
        .map_err(line)
}

/// Make an invitation; the answer is the line the other machine pastes.
#[tauri::command]
pub async fn cmd_invite(service: State<'_, Service>) -> Result<String, String> {
    let s = service.inner().clone();
    let r = off_thread(move || s.page_ask(&Request::Invite))
        .await??
        .map_err(line)?;
    views::invite_line(&r).ok_or_else(|| line(ClientError::Unreadable))
}

/// Use an invitation. The blob goes into wiped memory at once and is never logged.
#[tauri::command]
pub async fn cmd_join(service: State<'_, Service>, blob: String) -> Result<bool, String> {
    let req = Request::Join {
        blob: Zeroizing::new(blob),
    };
    let s = service.inner().clone();
    let r = off_thread(move || s.page_ask(&req)).await??.map_err(line)?;
    Ok(r["paired"] == serde_json::Value::Bool(true)
        || r["relay_updated"] == serde_json::Value::Bool(true))
}

/// End the session (the page asks for a confirm first), in the order of lane SERVICES (T9): on
/// the Mac the log is filed first, then the session ended, then the meeting point stopped.
#[tauri::command]
pub async fn cmd_end(
    client: State<'_, Client>,
    service: State<'_, Service>,
) -> Result<bool, String> {
    let _ = client;
    let s = service.inner().clone();
    off_thread(move || s.session_end()).await?
}

/// Run a service step on its own thread (it blocks; never on an async task).
async fn off_thread<T: Send + 'static>(
    f: impl FnOnce() -> T + Send + 'static,
) -> Result<T, String> {
    let (tx, rx) = tokio::sync::oneshot::channel();
    std::thread::spawn(move || {
        let _ = tx.send(f());
    });
    rx.await
        .map_err(|_| "CoAgent's service step did not finish".to_string())
}

/// The Activity window's next rows: after the page's check, one request from the cursor's
/// `after` (nothing else of the cursor reaches a request), read by `coagentd watch`'s rule
/// (`views::activity_view`); the gate-off text where there is no list.
#[tauri::command]
pub async fn cmd_activity(
    service: State<'_, Service>,
    cursor: Cursor,
) -> Result<ActivityView, String> {
    let req = Request::Activity {
        after: cursor.after,
    };
    let s = service.inner().clone();
    match off_thread(move || s.page_ask(&req)).await?? {
        Ok(r) => Ok(views::activity_view(&cursor, &r)),
        Err(ClientError::Refused(c)) if c == "gate_off" => Ok(views::activity_gate_off(&cursor)),
        Err(e) => Err(line(e)),
    }
}

/// File the log away, only while a session is live (W-9: after `end` the daemon answers
/// `no_session`, so the seal must come first).
#[tauri::command]
pub async fn cmd_audit_seal(client: State<'_, Client>) -> Result<bool, String> {
    crate::tray::seal_if_live(&client).await
}

/// The local Verify press.
#[tauri::command]
pub async fn cmd_verify_start(service: State<'_, Service>) -> Result<bool, String> {
    let s = service.inner().clone();
    let r = off_thread(move || s.page_ask(&Request::VerifyStart))
        .await??
        .map_err(line)?;
    Ok(r["state"].as_str() == Some("started"))
}

/// The owner's answer to the three words: `(verified, hard stop)`.
#[tauri::command]
pub async fn cmd_verify_confirm(
    service: State<'_, Service>,
    words: [String; 3],
    matched: bool,
) -> Result<(bool, bool), String> {
    let s = service.inner().clone();
    let r = off_thread(move || s.page_ask(&Request::VerifyConfirm { words, matched }))
        .await??
        .map_err(line)?;
    Ok(views::confirm_view(&r))
}

/// Start session (lane SERVICES, T8): the Mac's meeting point and CoAgent's program with it; the
/// answer carries the meeting point's address for the short code (lane LINK-UI). PC: makes sure
/// CoAgent's program runs; the address is empty.
#[tauri::command]
pub async fn cmd_session_start(service: State<'_, Service>) -> Result<SessionStart, String> {
    let s = service.inner().clone();
    let relay_url = off_thread(move || s.session_start()).await??;
    Ok(SessionStart { relay_url })
}

/// Start at login (lane SERVICES, RULING 9): `None` reads it, `Some(on)` sets it; answers the
/// state after. Until the app's identifier is chosen (`login::ENABLED` is `false`) EVERY call,
/// reading, on or off, is refused before anything is read or written (ADDENDUM-3 Minor), so the
/// process's own home folder is never touched; no screen calls this yet.
#[tauri::command]
pub async fn cmd_login_item(app: tauri::AppHandle, set: Option<bool>) -> Result<bool, String> {
    if !login::ENABLED {
        let _ = set;
        return Err(login::LoginError::NotYet.to_string());
    }
    let label = app.config().identifier.clone();
    off_thread(move || login_item(&label, set)).await?
}

#[cfg(not(windows))]
fn login_item(label: &str, set: Option<bool>) -> Result<bool, String> {
    let home = std::env::var_os("HOME")
        .filter(|h| !h.is_empty())
        .ok_or_else(|| login::LoginError::Folder.to_string())?;
    let home = std::path::PathBuf::from(home);
    match set {
        None => login::state(&home, label),
        Some(on) => {
            let exe =
                std::env::current_exe().map_err(|_| login::LoginError::ProgramPlace.to_string())?;
            login::set(&home, label, &exe, on)
        }
    }
    .map_err(|e| e.to_string())
}

#[cfg(windows)]
fn login_item(_label: &str, set: Option<bool>) -> Result<bool, String> {
    let root = std::env::var_os("SystemRoot")
        .map(std::path::PathBuf::from)
        .ok_or_else(|| login::LoginError::Reg(None).to_string())?;
    let action = match set {
        None => login::PcAction::Query,
        Some(false) => login::PcAction::Off,
        Some(true) => {
            let exe =
                std::env::current_exe().map_err(|_| login::LoginError::ProgramPlace.to_string())?;
            login::PcAction::On(exe.to_string_lossy().into_owned())
        }
    };
    login::pc_reg(&root, &action).map_err(|e| e.to_string())
}
