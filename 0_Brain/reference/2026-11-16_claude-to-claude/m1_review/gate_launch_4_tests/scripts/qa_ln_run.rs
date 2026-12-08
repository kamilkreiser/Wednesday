//! QA-LAUNCH-2 harness (the independent check's own file; never part of the product). Each row
//! reads `/private/tmp/ql4-d3f9f3f/rows/<name>/spec.json` (every path and value hex-encoded),
//! builds the row's `Service` (main's `Service::new(Config { .. })`) and a `launch::Ctx` from the
//! row's own environment, takes the Program part through that `Service`'s `page_ask` as the two
//! LAUNCH commands do, and calls the lane's `gather` / `start_with`. Listings by
//! `scripts/listing.py`. Results go to `<row>/result.json`. Nothing reads the process's own
//! environment except `QA_K` (the kill rows' spec path).
#![cfg(unix)]

use std::ffi::OsString;
use std::os::unix::ffi::{OsStrExt, OsStringExt};
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::time::{Duration, Instant};

use coagent_app::client::{Client, Request};
use coagent_app::launch::{self, Ctx, Env, PlanKind, ProgramState};
use coagent_app::plugin::Os;
use coagent_app::service::daemon::Layout;
use coagent_app::service::relay::AddrError;
use coagent_app::service::{Between, Config, Listen, Service};
use coagent_app::settings::Settings;
use serde_json::{json, Value};

const Q: &str = "/private/tmp/ql4-d3f9f3f";

fn hx(b: &[u8]) -> String {
    b.iter().map(|x| format!("{x:02x}")).collect()
}
fn unhex(s: &str) -> Vec<u8> {
    (0..s.len())
        .step_by(2)
        .map(|i| u8::from_str_radix(&s[i..i + 2], 16).unwrap())
        .collect()
}
fn pv(v: &Value) -> PathBuf {
    PathBuf::from(OsString::from_vec(unhex(v.as_str().unwrap())))
}
fn ph(p: &Path) -> String {
    hx(p.as_os_str().as_bytes())
}

struct Row {
    dir: PathBuf,
    spec: Value,
    env: Env,
    home: PathBuf,
}

impl Row {
    fn load(name: &str) -> Row {
        let dir = PathBuf::from(format!("{Q}/rows/{name}"));
        Row::from_file(&dir, &dir.join("spec.json"))
    }
    fn from_file(dir: &Path, f: &Path) -> Row {
        let spec: Value = serde_json::from_slice(&std::fs::read(f).unwrap()).unwrap();
        let env = Env(spec["env"]
            .as_array()
            .unwrap()
            .iter()
            .map(|kv| {
                (
                    OsString::from_vec(unhex(kv[0].as_str().unwrap())),
                    OsString::from_vec(unhex(kv[1].as_str().unwrap())),
                )
            })
            .collect());
        let home = pv(&spec["home"]);
        Row {
            dir: dir.to_path_buf(),
            spec,
            env,
            home,
        }
    }
    fn getter(&self) -> impl Fn(&str) -> Option<OsString> + Send + Sync + 'static {
        let e = self.env.clone();
        move |k: &str| e.get(k)
    }
    fn bin(&self) -> PathBuf {
        pv(&self.spec["bin"])
    }
    fn ctx(&self) -> Ctx {
        let sys = self.spec["sys"].as_array().unwrap();
        Ctx {
            env: self.env.clone(),
            bin_dir: Ok(self.bin()),
            opener: pv(&self.spec["opener"]),
            mac_system_places: [pv(&sys[0]), pv(&sys[1])],
            version_bound: Duration::from_millis(self.spec["bound_ms"].as_u64().unwrap()),
        }
    }
    fn coagent(&self) -> PathBuf {
        let p = coagent_app::plugin::paths_with(&self.getter()).unwrap();
        p.data_dir.parent().unwrap().to_path_buf()
    }
}

fn free_port() -> u16 {
    std::net::TcpListener::bind("127.0.0.1:0")
        .unwrap()
        .local_addr()
        .unwrap()
        .port()
}

fn py(script: &str, args: &[&str]) -> Value {
    let t0 = Instant::now();
    let o = Command::new("/usr/bin/python3")
        .arg("-I")
        .arg("-B")
        .arg(script)
        .args(args)
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("TMPDIR", format!("{Q}/tools/tmp"))
        .stdin(Stdio::null())
        .output()
        .unwrap();
    json!({"script": script, "exit": o.status.code(), "secs": t0.elapsed().as_secs_f64(),
           "stdout": String::from_utf8_lossy(&o.stdout), "stderr": String::from_utf8_lossy(&o.stderr)})
}

fn listing(row: &Row) -> Value {
    let roots: Vec<String> = row.spec["list"]
        .as_array()
        .unwrap()
        .iter()
        .map(|v| {
            String::from_utf8(unhex(v.as_str().unwrap())).unwrap_or_else(|e| {
                // listing.py takes text arguments; a non-UTF-8 root is not used by any row
                panic!("non-UTF-8 root {e}")
            })
        })
        .collect();
    let r: Vec<&str> = roots.iter().map(String::as_str).collect();
    let o = Command::new("/usr/bin/python3")
        .arg("-I")
        .arg("-B")
        .arg(format!("{Q}/scripts/listing.py"))
        .args(&r)
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("TMPDIR", format!("{Q}/tools/tmp"))
        .output()
        .unwrap();
    assert!(o.status.success(), "listing failed");
    serde_json::from_slice(&o.stdout).unwrap()
}

fn service_for(row: &Row) -> Service {
    let layout = Layout::from_env(&row.getter(), row.bin()).unwrap();
    let svc_env = vec![
        ("HOME".to_string(), row.home.clone().into_os_string()),
        ("PATH".to_string(), OsString::from("/usr/bin:/bin")),
        ("TMPDIR".to_string(), OsString::from(format!("{Q}/tools/tmp"))),
    ];
    let envf = move |k: &str| {
        svc_env
            .iter()
            .find(|(n, _)| n == k)
            .map(|(_, v)| v.clone())
    };
    Service::new(Config {
        layout,
        env: Box::new(envf),
        mac: true,
        between: Between::Running,
        listen: Listen::Fixed(format!("127.0.0.1:{}", free_port())),
        address: Box::new(|| Err(AddrError::Command)),
        restarts: (2, Duration::from_secs(600)),
        adopted_probe: Duration::from_millis(row.spec["adopted_ms"].as_u64().unwrap_or(1000)),
        silent_probe: Duration::from_millis(row.spec["silent_ms"].as_u64().unwrap_or(500)),
    })
}

fn obs(row: &Row, s: &Service) -> Value {
    let log = std::fs::read(row.coagent().join("service/app.log")).unwrap_or_default();
    json!({"line": format!("{:?}", s.line()), "line_text": s.line().text(),
           "daemon_pid": s.daemon_pid(), "foreign": s.foreign(),
           "app_log": String::from_utf8_lossy(&log)})
}

fn asked(s: &Service) -> ProgramState {
    // As `cmd_claude_check` / `cmd_start_claude` do: one `page_ask(&Request::Status)`, its `Ok`
    // value mapped to `()`, off any async task (this test thread is plain).
    let s2 = s.clone();
    let r = std::thread::spawn(move || s2.page_ask(&Request::Status).map(|r| r.map(|_| ())))
        .join()
        .map_err(|_| "CoAgent's service step did not finish".to_string())
        .and_then(|r| r);
    launch::program_state_from(r)
}

fn plan_json(plan: &Option<launch::LaunchPlan>) -> Value {
    match plan {
        None => Value::Null,
        Some(p) => {
            let kind = match &p.kind {
                PlanKind::Mac {
                    launch_dir,
                    launch_file,
                    file_bytes,
                    opener,
                    opener_args,
                    opener_env,
                } => json!({"mac": {"launch_dir": ph(launch_dir), "launch_file": ph(launch_file),
                    "file_bytes": hx(file_bytes), "opener": ph(opener),
                    "opener_args": opener_args.iter().map(|a| hx(a.as_bytes())).collect::<Vec<_>>(),
                    "opener_env": opener_env.iter().map(|(k, v)| vec![hx(k.as_bytes()), hx(v.as_bytes())]).collect::<Vec<_>>()}}),
                PlanKind::Pc {
                    creation_flags,
                    env,
                } => json!({"pc": {"flags": creation_flags,
                    "env": env.iter().map(|(k, v)| vec![hx(k.as_bytes()), hx(v.as_bytes())]).collect::<Vec<_>>()}}),
            };
            json!({"program": ph(&p.program),
                   "args": p.args.iter().map(|a| hx(a.as_bytes())).collect::<Vec<_>>(),
                   "work_dir": ph(&p.work_dir), "kind": kind})
        }
    }
}

enum Daemon {
    None,
    Mine(std::process::Child),
}

fn start_mine(row: &Row, data: &Path) -> std::process::Child {
    let h = PathBuf::from(format!("{Q}/hm/_dmn"));
    std::fs::create_dir_all(&h).unwrap();
    let err = std::fs::File::create(row.dir.join("mine.stderr")).unwrap();
    let c = Command::new(row.bin().join("coagentd"))
        .arg("--data-dir")
        .arg(data)
        .args(["--idle-exit-secs", "never"])
        .env_clear()
        .env("PATH", "/usr/bin:/bin")
        .env("HOME", &h)
        .env("TMPDIR", format!("{Q}/tools/tmp"))
        .stdin(Stdio::null())
        .stdout(Stdio::null())
        .stderr(err)
        .spawn()
        .unwrap();
    let client = Client::new(Some(data.to_path_buf()));
    let t0 = Instant::now();
    loop {
        let ok = tokio::runtime::Builder::new_current_thread()
            .enable_all()
            .build()
            .unwrap()
            .block_on(client.call(&Request::Status))
            .is_ok();
        if ok {
            break;
        }
        assert!(t0.elapsed() < Duration::from_secs(15), "my coagentd did not answer");
        std::thread::sleep(Duration::from_millis(100));
    }
    c
}

fn run_row(name: &str) {
    let row = Row::load(name);
    run_loaded(&row);
}

fn run_loaded(row: &Row) {
    let t_all = Instant::now();
    let mut out = json!({"name": row.spec["name"], "steps": []});
    let steps = |out: &mut Value, v: Value| out["steps"].as_array_mut().unwrap().push(v);
    let coagent = row.coagent();
    // 1. the add-on, rendered by PLUGIN-RENDER's own function
    if row.spec["render"].as_bool().unwrap_or(true) {
        let e = row.getter();
        let paths = coagent_app::plugin::paths_with(&e).unwrap();
        let r = coagent_app::plugin::render_into_with(&row.bin(), &paths, &e);
        steps(&mut out, json!({"render": format!("{r:?}")}));
    }
    // 2. the settings, by main's writer
    if row.spec["settings"] == "writer" {
        if !coagent.exists() {
            std::fs::create_dir_all(&coagent).unwrap();
            use std::os::unix::fs::PermissionsExt;
            std::fs::set_permissions(&coagent, std::fs::Permissions::from_mode(0o700)).unwrap();
        }
        let w = coagent_app::service::settings_file::write(
            &coagent,
            &Settings {
                workspace: pv(&row.spec["ws"]),
                exclude: None,
            },
        );
        steps(&mut out, json!({"settings_write": format!("{w:?}")}));
    }
    // 3. the service and the daemon
    let s = service_for(row);
    let mut mine = Daemon::None;
    let mut silent: Option<std::process::Child> = None;
    let dmode = row.spec["daemon"].as_str().unwrap_or("none").to_string();
    let data = coagent.join("data");
    match dmode.as_str() {
        "service" => {
            let l = s.start();
            steps(&mut out, json!({"service_start": format!("{l:?}"), "pid": s.daemon_pid()}));
        }
        "service_then_mine" => {
            let l = s.start();
            let pid = s.daemon_pid();
            let q = s.quit();
            mine = Daemon::Mine(start_mine(row, &data));
            steps(&mut out, json!({"service_start": format!("{l:?}"), "pid": pid, "quit": format!("{q:?}")}));
        }
        "mine" => {
            mine = Daemon::Mine(start_mine(row, &data));
        }
        "silent" => {
            let sock = data.join("ipc/daemon.sock");
            let c = Command::new("/usr/bin/python3")
                .arg("-I")
                .arg(format!("{Q}/scripts/silent.py"))
                .arg(&sock)
                .env_clear()
                .env("PATH", "/usr/bin:/bin")
                .stdin(Stdio::null())
                .spawn()
                .unwrap();
            let t0 = Instant::now();
            while !sock.exists() {
                assert!(t0.elapsed() < Duration::from_secs(10), "silent socket");
                std::thread::sleep(Duration::from_millis(50));
            }
            silent = Some(c);
        }
        _ => {}
    }
    if let Daemon::Mine(c) = &mine {
        steps(&mut out, json!({"mine_pid": c.id()}));
    }
    if let Some(c) = &silent {
        steps(&mut out, json!({"silent_pid": c.id()}));
    }
    for p in row.spec["post"].as_array().cloned().unwrap_or_default() {
        let r = py(p.as_str().unwrap(), &[]);
        assert_eq!(r["exit"], json!(0), "QA SETUP: a post script failed: {r}");
        steps(&mut out, json!({"post": r}));
    }
    steps(&mut out, json!({"obs_setup": obs(row, &s)}));
    let before = listing(row);
    let ctx = row.ctx();
    for a in row.spec["actions"].as_array().unwrap() {
        let a = a.as_str().unwrap();
        let t0 = Instant::now();
        if a == "check" || a == "start" {
            let ps = asked(&s);
            let t_asked = t0.elapsed().as_secs_f64();
            if a == "check" {
                let (c, plan) = launch::gather(&ctx, &ps);
                steps(&mut out, json!({"check": serde_json::to_value(&c).unwrap(), "program_state": format!("{ps:?}"),
                    "plan": plan_json(&plan), "secs": t0.elapsed().as_secs_f64(), "ask_secs": t_asked, "obs": obs(row, &s)}));
            } else {
                let r = launch::start_with(&ctx, &ps);
                steps(&mut out, json!({"start": format!("{r:?}"), "ok": r.is_ok(), "program_state": format!("{ps:?}"),
                    "secs": t0.elapsed().as_secs_f64(), "ask_secs": t_asked, "obs": obs(row, &s)}));
            }
        } else if a == "vboth" {
            // the Claude part for both systems from one Mac run (the PC column by the lane's mapping)
            let f = launch::find_mac::find_mac_in(&row.home, &ctx.mac_system_places);
            let run = f.chosen.as_ref().map(|p| {
                launch::version::run_version(
                    &p.run,
                    &launch::plan::mac_version_env(&ctx.env, &p.found_at),
                    ctx.version_bound,
                )
            });
            let mac = launch::claude_part_of(Os::Mac, &f, run.as_ref());
            let pc = launch::claude_part_of(Os::Windows, &f, run.as_ref());
            steps(&mut out, json!({"vboth": {"run": format!("{run:?}"), "mac": mac, "pc": pc},
                "secs": t0.elapsed().as_secs_f64()}));
        } else if let Some(p) = a.strip_prefix("py:") {
            let r = py(p, &[]);
            assert_eq!(r["exit"], json!(0), "QA SETUP: an action script failed: {r}");
            steps(&mut out, json!({"py": r}));
        } else if let Some(ms) = a.strip_prefix("sleep:") {
            std::thread::sleep(Duration::from_millis(ms.parse().unwrap()));
            steps(&mut out, json!({"slept_ms": ms, "obs": obs(row, &s)}));
        } else if a == "obs" {
            steps(&mut out, json!({"obs": obs(row, &s)}));
        } else if a == "quit" {
            let q = s.quit();
            steps(&mut out, json!({"quit": format!("{q:?}"), "secs": t0.elapsed().as_secs_f64(), "obs": obs(row, &s)}));
        } else if a == "check_during_quit" || a == "check_during_start" {
            let s2 = s.clone();
            let quit = a == "check_during_quit";
            let h = std::thread::spawn(move || {
                let t = Instant::now();
                let r = if quit {
                    format!("{:?}", s2.quit())
                } else {
                    format!("{:?}", s2.start())
                };
                (r, t.elapsed().as_secs_f64())
            });
            std::thread::sleep(Duration::from_millis(100));
            let t1 = Instant::now();
            let ps = asked(&s);
            let ask_secs = t1.elapsed().as_secs_f64();
            let (c, _) = launch::gather(&ctx, &ps);
            let check_secs = t1.elapsed().as_secs_f64();
            let (r, other_secs) = h.join().unwrap();
            steps(&mut out, json!({"concurrent": a, "other": r, "other_secs": other_secs, "ask_secs": ask_secs,
                "check_secs": check_secs, "program": c.program, "ready": c.ready, "obs": obs(row, &s)}));
        } else if a == "kmeasure" {
            let launch_dir = coagent.join("launch");
            let plan = launch::gather(&ctx, &asked(&s)).1.expect("kmeasure needs a ready plan");
            let PlanKind::Mac { file_bytes, .. } = &plan.kind else { panic!() };
            let older = row.spec["older"].as_str().map(unhex).unwrap();
            let mut times = vec![];
            for _ in 0..20 {
                std::fs::write(launch_dir.join("start-claude.command"), &older).unwrap();
                let t = Instant::now();
                launch::write_launch_file(&launch_dir, file_bytes, &row.getter()).unwrap();
                times.push(t.elapsed().as_secs_f64());
            }
            steps(&mut out, json!({"kmeasure": times, "new_bytes": hx(file_bytes)}));
        } else {
            panic!("unknown action {a}");
        }
    }
    let after = listing(row);
    // stop what this row started
    let mut stop = json!({});
    if dmode == "service" || s.daemon_pid().is_some() {
        let t = Instant::now();
        let q = s.quit();
        stop["quit"] = json!(format!("{q:?}"));
        stop["quit_secs"] = json!(t.elapsed().as_secs_f64());
    }
    if let Daemon::Mine(mut c) = mine {
        let _ = Command::new("/bin/kill").arg("-TERM").arg(c.id().to_string()).status();
        let st = c.wait();
        stop["mine"] = json!(format!("{st:?}"));
    }
    if let Some(mut c) = silent {
        let _ = c.kill();
        let _ = c.wait();
        stop["silent"] = json!("killed");
    }
    stop["obs_end"] = obs(row, &s);
    out["stop"] = stop;
    out["before"] = before;
    out["after"] = after;
    out["secs"] = json!(t_all.elapsed().as_secs_f64());
    std::fs::write(row.dir.join("result.json"), serde_json::to_vec(&out).unwrap()).unwrap();
    println!("QA ROW {} done in {:.2} s", row.spec["name"], t_all.elapsed().as_secs_f64());
}

/// The PC rows (pure): the finder over a Path text and a probe map, and the plan.
#[test]
fn pc_rows() {
    use launch::find_pc::{find_pc_in, Probe};
    let spec: Value =
        serde_json::from_slice(&std::fs::read(format!("{Q}/rows/pc/spec.json")).unwrap()).unwrap();
    let mut res = vec![];
    for r in spec["rows"].as_array().unwrap() {
        let probes = r["probes"].as_object().unwrap().clone();
        let probe = move |p: &str| -> Probe {
            match probes.get(p) {
                None => Probe::Missing,
                Some(v) => match v["kind"].as_str().unwrap() {
                    "folder" => Probe::Folder,
                    "file" => Probe::File {
                        reparse: v["reparse"].as_bool().unwrap_or(false),
                        text: v["text_hex"].as_str().map(unhex),
                    },
                    other => Probe::Other(other.to_string()),
                },
            }
        };
        let f = find_pc_in(r["path"].as_str(), r["userprofile"].as_str(), &probe);
        let env = Env(r["env"]
            .as_array()
            .map(|a| {
                a.iter()
                    .map(|kv| {
                        (
                            OsString::from(kv[0].as_str().unwrap()),
                            OsString::from(kv[1].as_str().unwrap()),
                        )
                    })
                    .collect()
            })
            .unwrap_or_default());
        let plan = f.chosen.as_ref().map(|p| {
            launch::plan::pc_plan(
                &p.run,
                Path::new(r["plugin"].as_str().unwrap_or("C:\\Users\\Ab\\AppData\\Local\\CoAgent\\plugin")),
                Path::new(r["work"].as_str().unwrap_or("C:\\Users\\Ab\\w")),
                &env,
            )
        });
        let plan_v = match &plan {
            Some(Ok(p)) => plan_json(&Some(p.clone())),
            Some(Err(e)) => json!({"err": e}),
            None => Value::Null,
        };
        let vrun = launch::version::VersionRun::Text("2.1.330 (Claude Code)".into());
        let part = launch::claude_part_of(Os::Windows, &f, f.chosen.as_ref().map(|_| &vrun));
        res.push(json!({"name": r["name"], "chosen": f.chosen.as_ref().map(|p| (p.run.display().to_string(), p.found_at.display().to_string())),
            "also": f.also, "refused": f.refused, "searched": f.searched, "plan": plan_v, "part": part}));
    }
    std::fs::write(format!("{Q}/rows/pc/result.json"), serde_json::to_vec(&res).unwrap()).unwrap();
    println!("QA ROW pc done: {} rows", res.len());
}

/// One killable write (cell K): the spec at `$QA_K`; writes `F(home)` once and says when done.
#[test]
fn k_child() {
    let Some(f) = std::env::var_os("QA_K") else {
        println!("k_child: no QA_K, nothing done");
        return;
    };
    let f = PathBuf::from(f);
    let row = Row::from_file(f.parent().unwrap(), &f);
    let bytes = unhex(row.spec["new"].as_str().unwrap());
    let launch_dir = row.coagent().join("launch");
    std::fs::write(row.dir.join("k.started"), b"").unwrap();
    let r = launch::write_launch_file(&launch_dir, &bytes, &row.getter());
    std::fs::write(row.dir.join("k.done"), format!("{r:?}")).unwrap();
}

/// The one real launch (cell R): set up, check, ONE start with the production opener right after
/// the check (only when ready), then at most 90 s (or until `Q/L/stop`) and Quit the service.
#[test]
fn r_launch() {
    let dir = PathBuf::from(format!("{Q}/L"));
    let f = dir.join("spec.json");
    if !f.exists() {
        println!("r_launch: no spec, nothing done");
        return;
    }
    let row = Row::from_file(&dir, &f);
    let e = row.getter();
    let paths = coagent_app::plugin::paths_with(&e).unwrap();
    let mut out = json!({});
    out["render"] = json!(format!("{:?}", coagent_app::plugin::render_into_with(&row.bin(), &paths, &e)));
    let coagent = row.coagent();
    out["settings"] = json!(format!("{:?}", coagent_app::service::settings_file::write(
        &coagent, &Settings { workspace: pv(&row.spec["ws"]), exclude: None })));
    let s = service_for(&row);
    out["service_start"] = json!(format!("{:?}", s.start()));
    out["daemon_pid"] = json!(s.daemon_pid());
    let ctx = row.ctx();
    assert_eq!(ctx.opener, PathBuf::from(launch::MAC_OPENER), "R uses the production opener");
    let (c, plan) = launch::gather(&ctx, &asked(&s));
    out["check"] = serde_json::to_value(&c).unwrap();
    out["plan"] = plan_json(&plan);
    std::fs::write(dir.join("check.json"), serde_json::to_vec(&out).unwrap()).unwrap();
    std::fs::write(dir.join("ready"), if c.ready { "ready" } else { "NOT READY" }).unwrap();
    // QA-LAUNCH-3: no wait for a go file. Not ready: no start, Quit, end. Ready: start at once.
    if !c.ready {
        out["start"] = json!("not ready; nothing started");
        out["quit"] = json!(format!("{:?}", s.quit()));
        std::fs::write(dir.join("result.json"), serde_json::to_vec(&out).unwrap()).unwrap();
        return;
    }
    let t = Instant::now();
    let r = launch::start_with(&ctx, &asked(&s));
    out["start"] = json!(format!("{r:?}"));
    out["start_secs"] = json!(t.elapsed().as_secs_f64());
    std::fs::write(dir.join("result.json"), serde_json::to_vec(&out).unwrap()).unwrap();
    let t1 = Instant::now();
    // QA-LAUNCH-3: Quit at most 90 s after the start (earlier if `Q/L/stop` appears).
    while !dir.join("stop").exists() && t1.elapsed() < Duration::from_secs(90) {
        std::thread::sleep(Duration::from_millis(200));
    }
    out["quit"] = json!(format!("{:?}", s.quit()));
    std::fs::write(dir.join("result.json"), serde_json::to_vec(&out).unwrap()).unwrap();
}

macro_rules! rows {
    ($($n:ident),* $(,)?) => { $( #[test] fn $n() { run_row(stringify!($n)); } )* };
}

rows!(
    f1, f2, f3, f4, f5, f6, f7, f8, f9, f10, f11, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10, v1b,
    v1c, b1, b2, b3, b4, b5, b6, b7, b8, b9, b10, b11, b12, b13, b14, b15, s1, s2, s3, s4, s5, s6,
    s7, s8, s8b, s9, s10, s11a, s11b, s11c, s11d, s12, s13, s14a, s14b, s14c, sx, sy, g1, g2, g3,
    g4, g5, g7, g8, g8b, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, q13, q14, q15, q16, q17,
    q18, q19, q20, hq1, hq2, hq3, hq4, hq5, hq6, hq7, e1, e1b, e1c, e1d, e1e, e1f, l1, l2, l3, l4,
    l5, l6, l7, l8, p1, kmeasure, b1sb, q2sb, q2m, e1m, s13m, v1w, v2w, v3w, v4w, v5w, v6w, v7w, v8w, v9w, v10w, v9t, v9tw, x1, x2, x3, x4, x5, x6, x7, x8,
    lc1, lc2, pl1, pl2, x2m1, x2m2, pl2m, b2m, ge1o, ge1n, gx2o, gx2n,
);

/// (Q) PC byte echo: for every PC row with a plan, my own `std::process::Command` starts
/// `Q/sa/claude-a` with the plan's args (bytes) and, after `env_clear`, the plan's environment;
/// the stand-in's record is compared by `pcecho.py`. The plan's work folder is Windows text and
/// cannot be a Mac working folder: the child runs in `Q/out/pcecho` and the text is compared as data.
#[test]
fn pc_echo() {
    let res: Value =
        serde_json::from_slice(&std::fs::read(format!("{Q}/rows/pc/result.json")).unwrap()).unwrap();
    let cwd = format!("{Q}/out/pcecho");
    std::fs::create_dir_all(&cwd).unwrap();
    let mut out = vec![];
    for r in res.as_array().unwrap() {
        let Some(p) = r.get("plan").filter(|p| p.get("args").is_some()) else { continue };
        let args: Vec<OsString> = p["args"].as_array().unwrap().iter()
            .map(|a| OsString::from_vec(unhex(a.as_str().unwrap()))).collect();
        let env: Vec<(OsString, OsString)> = p["kind"]["pc"]["env"].as_array().unwrap().iter()
            .map(|kv| (OsString::from_vec(unhex(kv[0].as_str().unwrap())), OsString::from_vec(unhex(kv[1].as_str().unwrap()))))
            .collect();
        let t0 = Instant::now();
        let st = Command::new(format!("{Q}/sa/claude-a"))
            .args(&args).env_clear().envs(env.iter().map(|(k, v)| (k, v)))
            .current_dir(&cwd).stdin(Stdio::null()).status().unwrap();
        out.push(json!({"name": r["name"], "exit": st.code(), "ms": t0.elapsed().as_millis() as u64}));
    }
    std::fs::write(format!("{Q}/rows/pc/echo.json"), serde_json::to_vec(&out).unwrap()).unwrap();
    println!("pc_echo: {} rows", out.len());
}
