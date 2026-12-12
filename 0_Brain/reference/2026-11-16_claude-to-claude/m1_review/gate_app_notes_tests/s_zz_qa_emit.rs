//! The check's own probe: calls three public functions of the product for the rows the runner names
//! and writes what they answer. It judges nothing.
#![cfg(unix)]
use std::ffi::OsString;
use std::path::{Path, PathBuf};

use coagent_app::launch::plan::mac_script;
use coagent_app::launch::work_folder_part_of;
use coagent_app::plugin::Os;
use coagent_app::service::workfolder::refused;
use coagent_app::settings::Settings;

fn var(k: &str) -> String {
    std::env::var(k).unwrap_or_else(|_| panic!("{k} is not set"))
}

#[test]
fn zz_qa_emit() {
    // QA_ROWS: one row per line, `<name>\t<what>\t<path>`; what: emit, class, classcfg, panel.
    let (rows, out) = (var("QA_ROWS"), PathBuf::from(var("QA_OUT")));
    let claude = PathBuf::from(var("QA_CLAUDE"));
    let plugin = PathBuf::from(var("QA_PLUGIN"));
    let (home, cfg, coagent) = (var("QA_HOME"), var("QA_CFG"), PathBuf::from(var("QA_COAGENT")));
    let mut answers = String::new();
    for row in rows.lines() {
        let mut f = row.splitn(3, '\t');
        let (name, what, p) = (f.next().unwrap(), f.next().unwrap(), Path::new(f.next().unwrap()));
        let env = |k: &str| -> Option<OsString> {
            match k {
                "HOME" => Some(home.clone().into()),
                "CLAUDE_CONFIG_DIR" if what == "classcfg" => Some(cfg.clone().into()),
                _ => None,
            }
        };
        let said = match what {
            "emit" => match mac_script(&claude, &plugin, p) {
                Ok(b) => {
                    std::fs::write(out.join(format!("{name}.command")), b).unwrap();
                    "written".to_string()
                }
                Err(e) => format!("refused: {e}"),
            },
            "class" | "classcfg" => format!("{:?}", refused(Os::Mac, p, &env, &coagent)),
            "panel" => {
                let (part, _) = work_folder_part_of(Ok(Some(Settings {
                    workspace: p.to_path_buf(),
                    exclude: None,
                })));
                format!("{} {:?}", part.ok, part.lines)
            }
            _ => panic!("{what}"),
        };
        answers.push_str(&format!("{name}\t{what}\t{said}\n"));
    }
    std::fs::write(out.join("answers.tsv"), answers).unwrap();
}
