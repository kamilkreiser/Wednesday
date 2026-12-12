//! QA probe 2 (scratch only): a racer that swaps the file at the daemon's socket name in ONE rename each time
//! (a hard link of the stand-in or of the daemon's own file moved over the name), so the name is never empty.
//! Counts whose identity the `hello` carries. Nothing here asserts on the product.
#![cfg(unix)]
mod op_support;
mod p1p_support;
use op_support::*;
use p1p_support::*;
use std::fs;
use std::os::unix::net::UnixListener;
use std::sync::atomic::{AtomicBool, Ordering};
use std::sync::Arc;
use std::time::{Duration, Instant};

fn complete(p: &std::path::Path) -> bool {
    use std::os::unix::fs::{FileTypeExt, PermissionsExt};
    fs::symlink_metadata(p).is_ok_and(|m| m.file_type().is_socket() && m.permissions().mode() & 0o777 == 0o600)
}

#[test]
fn p_race2() {
    let mut run = Run::new("qop_race2");
    let args = gated_flag(&run);
    let n: usize = std::env::var("QOP_N").ok().and_then(|v| v.parse().ok()).unwrap_or(200);
    let (mut own, mut theirs, mut none, mut turns_all, mut before) = (0, 0, 0, 0u64, 0);
    for k in 0..n {
        let name = format!("r{k}");
        let mut d = piped(&mut run, &name, &args);
        let p = sock(&run, d.i);
        let (keep, stand, tmp) = (p.with_file_name("a.sock"), p.with_file_name("b.sock"), p.with_file_name("c.sock"));
        let t0 = Instant::now();
        while t0.elapsed() < Duration::from_secs(5) && !complete(&p) {}
        let mine = file_id(&p);
        let _l = UnixListener::bind(&stand).unwrap();
        let other = file_id(&stand);
        fs::hard_link(&p, &keep).expect("a hard link of a socket file");
        assert_eq!(file_id(&keep), mine, "the link is the same file");
        let stop = Arc::new(AtomicBool::new(false));
        let (s, pp) = (stop.clone(), p.clone());
        let t = std::thread::spawn(move || {
            let mut turns = 0u64;
            while !s.load(Ordering::SeqCst) {
                for from in [&stand, &keep] {
                    let _ = fs::hard_link(from, &tmp);
                    let _ = fs::rename(&tmp, &pp);
                }
                turns += 1;
            }
            turns
        });
        if channel_lines(&run, d.i).iter().any(|l| l.ends_with("hello sent")) {
            before += 1;
        }
        match d.out.frame(Duration::from_secs(4)) {
            Some(h) if id_in(&h) == mine => own += 1,
            Some(h) if id_in(&h) == other => theirs += 1,
            Some(h) => println!("INFO|race2|neither: {h}"),
            None => none += 1,
        }
        stop.store(true, Ordering::SeqCst);
        turns_all += t.join().unwrap();
        run.crash(d.i);
    }
    println!("INFO|race2|{n} starts: hello names the daemon's file {own}, the stand-in {theirs}, no hello in 4 s {none}; hello already sent when the racer began {before}; racer turns {turns_all}");
}
