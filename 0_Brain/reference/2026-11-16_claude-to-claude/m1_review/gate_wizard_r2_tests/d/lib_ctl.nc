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

pub fn run() {
    tauri::Builder::default()
        .plugin(tauri_plugin_single_instance::init(|app, _argv, _cwd| {
            tray::show_main(app, None);
        }))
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
            setup::addon::at_start();
            service::start(app.handle())?
            Ok(())
        })
        .on_window_event(|w, e| {
            if let tauri::WindowEvent::CloseRequested { api, .. } = e {
                api.prevent_close();
                let _ = w.hide();
            }
        })
        .build(tauri::generate_context!())
        .expect("the CoAgent app could not start")
        .run(|app, e| match e {
            tauri::RunEvent::ExitRequested {
                api, code: None, ..
            } => api.prevent_exit(),
            tauri::RunEvent::Exit => {
                if let Some(s) = tauri::Manager::try_state::<service::Service>(app) {
                    s.logout_stop();
                }
            }
            _ => {}
        });
}
