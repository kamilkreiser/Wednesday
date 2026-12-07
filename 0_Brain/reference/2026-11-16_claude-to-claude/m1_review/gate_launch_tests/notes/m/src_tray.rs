//! The menu-bar / tray icon and its menu (lane APP-SHELL, RULING 9; lane SERVICES): first a
//! disabled state line (one of `service::state::Line`'s fixed texts), "Open CoAgent", "Start
//! session" (Mac only: the meeting point and CoAgent's program, through `service`), "Activity",
//! "End session" (the main window asks for a confirm), "File away the log" (Mac only; enabled only
//! while a session is live), "Quit CoAgent" (refused while a session is live, and then the
//! end-session confirm is shown, or while a link is being made; it never ends anything; otherwise it stops the meeting point and the
//! program the app started, then quits).

use tauri::menu::{Menu, MenuItem};
use tauri::tray::{TrayIconBuilder, TrayIconEvent};
use tauri::{AppHandle, Manager, WebviewUrl, WebviewWindowBuilder};

use crate::client::{Client, ClientError, Request};
use crate::service::{QuitOutcome, Service};
use crate::views;

/// The wizard window's label (declared in `tauri.conf.json`, hidden at start).
pub const MAIN: &str = "main";
/// The Activity window's label (made on first use).
pub const ACTIVITY_WINDOW: &str = "activity-window";

/// The seal item, kept so its enabled state can follow the session (Mac only).
pub struct SealItem(pub Option<MenuItem<tauri::Wry>>);

/// Show the wizard window and, if `fragment` is given, move its page to that fragment (`end-session`:
/// the end-session confirm; `filed` / `not-filed`: the seal's outcome). Only these fixed words
/// reach the page this way.
pub fn show_main(app: &AppHandle, fragment: Option<&str>) {
    if let Some(w) = app.get_webview_window(MAIN) {
        if let (Some(f), Ok(mut url)) = (fragment, w.url()) {
            url.set_fragment(Some(f));
            let _ = w.navigate(url);
        }
        let _ = w.show();
        let _ = w.set_focus();
    }
}

fn show_activity(app: &AppHandle) {
    if let Some(w) = app.get_webview_window(ACTIVITY_WINDOW) {
        let _ = w.show();
        let _ = w.set_focus();
        return;
    }
    let _ = WebviewWindowBuilder::new(
        app,
        ACTIVITY_WINDOW,
        WebviewUrl::App("index.html#activity".into()),
    )
    .title("CoAgent activity")
    .inner_size(760.0, 480.0)
    .build();
}

/// Whether a session is live, by one `status` request through the page's check
/// (`service::Service::page_ask`).
async fn live(app: &AppHandle) -> Result<bool, String> {
    let svc = app.state::<Service>().inner().clone();
    tauri::async_runtime::spawn_blocking(move || svc.page_ask(&Request::Status))
        .await
        .map_err(|e| e.to_string())??
        .map(|r| views::status_view(&r).session_live)
        .map_err(|e: ClientError| e.to_string())
}

/// Send the seal only to the daemon this app holds, and only if its session is live
/// (`service::Service::file_log`, ADDENDUM-6 C1); `Ok(true)` when filed. The page's command
/// comes here too.
pub async fn seal_if_live(client: &Client) -> Result<bool, String> {
    let _ = client;
    let Some(svc) = crate::service::Service::app() else {
        return Err(crate::service::END_NOT_OURS.to_string());
    };
    tauri::async_runtime::spawn_blocking(move || svc.file_log())
        .await
        .map_err(|_| crate::service::NO_SESSION_TO_FILE.to_string())?
}

/// Set the seal item's enabled state from one `status` request (off when the daemon is not there,
/// or is not this app's).
fn refresh_seal(app: &AppHandle) {
    let app = app.clone();
    tauri::async_runtime::spawn(async move {
        let on = live(&app).await.unwrap_or(false);
        if let Some(item) = &app.state::<SealItem>().0 {
            let _ = item.set_enabled(on);
        }
    });
}

/// Build the icon and its menu.
pub fn build(app: &AppHandle) -> tauri::Result<()> {
    let open = MenuItem::with_id(app, "open_main", "Open CoAgent", true, None::<&str>)?;
    let activity = MenuItem::with_id(app, "open_activity", "Activity", true, None::<&str>)?;
    let end = MenuItem::with_id(app, "end_session", "End session", true, None::<&str>)?;
    let quit = MenuItem::with_id(app, "quit_app", "Quit CoAgent", true, None::<&str>)?;
    let state_line = MenuItem::with_id(
        app,
        "state_line",
        crate::service::state::Line::Starting.text(),
        false,
        None::<&str>,
    )?;
    let start = if cfg!(target_os = "macos") {
        Some(MenuItem::with_id(
            app,
            "start_session",
            "Start session",
            true,
            None::<&str>,
        )?)
    } else {
        None
    };
    let seal = if cfg!(target_os = "macos") {
        Some(MenuItem::with_id(
            app,
            "file_log",
            "File away the log",
            false,
            None::<&str>,
        )?)
    } else {
        None
    };
    let menu = match (&seal, &start) {
        (Some(s), Some(g)) => {
            Menu::with_items(app, &[&state_line, &open, g, &activity, &end, s, &quit])?
        }
        _ => Menu::with_items(app, &[&state_line, &open, &activity, &end, &quit])?,
    };
    app.manage(SealItem(seal));
    // The state line follows the service; the text is set on the main thread, posted (never
    // waited for), so a service step never waits for the menu.
    {
        let handle = app.clone();
        let item = state_line.clone();
        app.state::<Service>().on_line(Box::new(move |l| {
            let item = item.clone();
            let _ = handle.run_on_main_thread(move || {
                let _ = item.set_text(l.text());
            });
        }));
    }

    let mut icon = TrayIconBuilder::with_id("coagent")
        .tooltip("CoAgent")
        .menu(&menu);
    if let Some(i) = app.default_window_icon() {
        icon = icon.icon(i.clone());
    }
    icon.on_menu_event(|app, e| match e.id().as_ref() {
        "open_main" => show_main(app, None),
        "open_activity" => show_activity(app),
        "end_session" => show_main(app, Some("end-session")),
        "file_log" => {
            let app = app.clone();
            tauri::async_runtime::spawn(async move {
                let filed = seal_if_live(&app.state::<Client>()).await.unwrap_or(false);
                show_main(&app, Some(if filed { "filed" } else { "not-filed" }));
                refresh_seal(&app);
            });
        }
        "start_session" => {
            let app = app.clone();
            std::thread::spawn(move || {
                let s = app.state::<Service>().inner().clone();
                match s.session_start() {
                    Ok(_) => show_main(&app, None),
                    // The "not ours" refusal: its own line stands, said by the check that met it.
                    Err(e) if e == crate::service::state::Line::RunningOutsideUnchecked.text() => {}
                    Err(_) => s.note_session_not_started(),
                }
            });
        }
        "quit_app" => {
            let app = app.clone();
            std::thread::spawn(move || {
                let s = app.state::<Service>().inner().clone();
                // T5's bound: past 30 s the app exits and leaves what is left, recorded; but
                // never when Quit was refused, never while our session or invitation is live
                // (or the daemon does not answer), and the relay is stopped first
                // (`Service::quit_timed_out`).
                let refused = std::sync::Arc::new(std::sync::atomic::AtomicBool::new(false));
                let (timer, r, s2) = (app.clone(), refused.clone(), s.clone());
                std::thread::spawn(move || {
                    std::thread::sleep(crate::service::QUIT_BOUND);
                    if !r.load(std::sync::atomic::Ordering::SeqCst) && s2.quit_timed_out() {
                        timer.exit(0);
                    }
                });
                match s.quit() {
                    QuitOutcome::Exit => app.exit(0),
                    QuitOutcome::Refused(words) => {
                        refused.store(true, std::sync::atomic::Ordering::SeqCst);
                        // A live session: the end-session confirm; a pairing waiting: the window
                        // (the state line says why). Quit itself never ends anything.
                        let live = words == crate::service::QUIT_LIVE;
                        show_main(&app, if live { Some("end-session") } else { None });
                    }
                }
            });
        }
        _ => {}
    })
    .on_tray_icon_event(|tray, e| {
        if let TrayIconEvent::Enter { .. } | TrayIconEvent::Click { .. } = e {
            refresh_seal(tray.app_handle());
        }
    })
    .build(app)?;
    Ok(())
}
