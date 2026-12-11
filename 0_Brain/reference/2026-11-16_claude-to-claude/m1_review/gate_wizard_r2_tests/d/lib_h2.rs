//! The CoAgent app's skeleton (lane APP-SHELL): a menu-bar / tray icon, the wizard's seven
//! screens as placeholders, and the one channel to CoAgent's program (`client`). It sends no
//! message to the other side and reads none, and it loads only its own bundled pages. It starts
//! and stops CoAgent's programs through `service` (lane SERVICES): the daemon at app start, the
//! Mac's relay for a session, both at Quit and at logout. Later lanes add their own module line
//! here (each named in its brief).
#![forbid(unsafe_code)]

pub mod client;
mod commands;
pub mod launch;
pub mod plugin;
pub mod service;
pub mod settings;
pub mod setup;
mod tray;
pub mod views;

/// Start the app.
pub fn run() {
    tauri::Builder::default()
        // Registered first, as the plugin asks: a second start shows the first one's window.
        .plugin(tauri_plugin_single_instance::init(|app, _argv, _cwd| {
            tray::show_main(app, None);
        }))
        // The work folder's picker (lane WIZARD), shown by the app's own command only: the page
        // is granted no permission (`capabilities/default.json`).
        .plugin(tauri_plugin_dialog::init())
        .manage(client::Client::new(client::data_dir()))
        .manage(service::Service::for_app())
        .invoke_handler(tauri::generate_handler![
            commands::cmd_status,
            commands::cmd_invite,
            commands::cmd_join,
            commands::cmd_end,
            commands::cmd_activity,
            commands::cmd_audit_seal,
            commands::cmd_verify_start,
            commands::cmd_verify_confirm,
            commands::cmd_session_start,
            commands::cmd_login_item,
            commands::cmd_claude_check,
            commands::cmd_start_claude,
            commands::cmd_setup_state,
            commands::cmd_pick_folder,
            commands::cmd_setup_save,
            commands::cmd_addon,
        ])
        .setup(|app| {
            tray::build(app.handle())?;
            // The add-on at every start (lane WIZARD), BEFORE CoAgent's program: both make
            // CoAgent's folder. Its answer is kept for screen 4; neither the answer nor a panic
            // that unwinds out of the step stops the app (`at_start`'s doc; test `wz_start`).
            setup::addon::at_start();
            service::start(app.handle());
            Ok(())
        })
        // Closing a window hides it; the icon stays.
        .on_window_event(|w, e| {
            if let tauri::WindowEvent::CloseRequested { api, .. } = e {
                api.prevent_close();
                let _ = w.hide();
            }
        })
        .build(tauri::generate_context!())
        .expect("the CoAgent app could not start")
        .run(|app, e| match e {
            // Only "Quit CoAgent" (an exit with a code) ends the app.
            tauri::RunEvent::ExitRequested {
                api, code: None, ..
            } => api.prevent_exit(),
            // A logout, restart or shutdown of the machine arrives here once, and the process
            // ends after it (T6, ADDENDUM-1): the relay stopped, one stop request to the daemon
            // the app started, nothing filed. After Quit it does nothing.
            tauri::RunEvent::Exit => {
                if let Some(s) = tauri::Manager::try_state::<service::Service>(app) {
                    s.logout_stop();
                }
            }
            _ => {}
        });
}
