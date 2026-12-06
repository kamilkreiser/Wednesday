//! QA-APP-FIX window driver (check seat's own test file, NOT part of the product). Does exactly
//! what one page tick does (RULING 4 of the lane): `Client::call(Activity{after: cursor.after})`,
//! then `views::activity_view(&cursor, &r)` (or `activity_gate_off(&cursor)` on gate_off), appends
//! `v.rows`, keeps `v.cursor`, sleeps `v.wait_ms`; on any other error keeps the cursor and sleeps
//! 500 ms. Records every appended row with its translation to the watcher's printed rows.
//! Env: QA_AF_DIR (data folder the client connects through), QA_AF_REC (record file, JSONL),
//! QA_AF_STOP (stop file). Without QA_AF_DIR it does nothing.
use std::io::Write;
use std::time::{Duration, Instant};

use coagent_app::client::{Client, ClientError, Request};
use coagent_app::views::{self, Cursor};
use serde_json::{json, Value};

#[test]
fn qa_af_window() {
    let Some(dir) = std::env::var_os("QA_AF_DIR") else {
        println!("qa_af_window: QA_AF_DIR not set; nothing run");
        return;
    };
    let rec = std::env::var_os("QA_AF_REC").expect("QA_AF_REC");
    let stop = std::path::PathBuf::from(std::env::var_os("QA_AF_STOP").expect("QA_AF_STOP"));
    let mut out = std::fs::OpenOptions::new()
        .create_new(true)
        .write(true)
        .open(&rec)
        .expect("record file is new");
    let rt = tokio::runtime::Builder::new_current_thread()
        .enable_all()
        .build()
        .unwrap();
    let client = Client::new(Some(std::path::PathBuf::from(dir)));
    let t0 = Instant::now();
    let mut cursor = Cursor::default();
    let mut tick = 0u64;
    let fixed = [
        coagent_daemon::watch::RESTARTED_TEXT.to_string(),
        coagent_daemon::watch::NOTICE.to_string(),
    ];
    while !stop.exists() {
        tick += 1;
        let sent_after = cursor.after;
        let ms = t0.elapsed().as_millis() as u64;
        match rt.block_on(client.call(&Request::Activity { after: cursor.after })) {
            Ok(r) => {
                let v = views::activity_view(&cursor, &r);
                let lines: Vec<Value> = r["lines"].as_array().cloned().unwrap_or_default();
                let dropped = r["dropped"].as_u64().unwrap_or(0);
                for row in &v.rows {
                    let (kind, tr, void) = if fixed.contains(row)
                        || (dropped > 0 && *row == coagent_daemon::watch::dropped_text(dropped))
                    {
                        ("fixed", vec![row.clone()], None)
                    } else {
                        let m: Vec<&Value> = lines
                            .iter()
                            .filter(|l| coagent_daemon::watch::render(l) == *row)
                            .collect();
                        if m.len() == 1 {
                            ("entry", coagent_daemon::watch::entry_rows(m[0]), None)
                        } else {
                            ("entry", vec![], Some(format!("{} source lines match", m.len())))
                        }
                    };
                    writeln!(
                        out,
                        "{}",
                        json!({"type": "row", "tick": tick, "row": row, "kind": kind,
                               "tr": tr, "void": void})
                    )
                    .unwrap();
                }
                writeln!(
                    out,
                    "{}",
                    json!({"type": "tick", "tick": tick, "ms": ms, "sent_after": sent_after,
                           "top": v.top, "nrows": v.rows.len(), "wait_ms": v.wait_ms,
                           "cursor": v.cursor, "gate_off": v.gate_off,
                           "ans_last": r["last"], "ans_next": r["next"], "ans_more": r["more"],
                           "ans_n": lines.len()})
                )
                .unwrap();
                out.flush().unwrap();
                cursor = v.cursor;
                std::thread::sleep(Duration::from_millis(v.wait_ms));
            }
            Err(ClientError::Refused(c)) if c == "gate_off" => {
                let v = views::activity_gate_off(&cursor);
                writeln!(out, "{}", json!({"type": "gate_off", "tick": tick, "ms": ms})).unwrap();
                cursor = v.cursor;
                std::thread::sleep(Duration::from_millis(v.wait_ms));
            }
            Err(e) => {
                writeln!(
                    out,
                    "{}",
                    json!({"type": "error", "tick": tick, "ms": ms, "error": format!("{e:?}")})
                )
                .unwrap();
                out.flush().unwrap();
                std::thread::sleep(Duration::from_millis(500));
            }
        }
    }
    println!("qa_af_window: stopped after {tick} ticks");
}
