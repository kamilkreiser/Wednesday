//! QA-AUDIT-NOTES-2 scratch timing probe (never committed). QN2_TIME_IN: one line per row, four hex
//! fields by TAB: label, prefix, unit, suffix. Text = prefix + unit repeated to the size + suffix.
use coagent_audit::redact::{preview, PatternRedactor, Redactor};

fn unhex(s: &str) -> String {
    let b: Vec<u8> = (0..s.len() / 2)
        .map(|i| u8::from_str_radix(&s[2 * i..2 * i + 2], 16).unwrap())
        .collect();
    String::from_utf8(b).unwrap()
}

#[test]
fn qn2_time_run() {
    let Ok(inp) = std::env::var("QN2_TIME_IN") else {
        eprintln!("qn2_time: QN2_TIME_IN unset, nothing run");
        return;
    };
    for line in std::fs::read_to_string(&inp).unwrap().lines() {
        let f: Vec<String> = line.split('\t').map(unhex).collect();
        let (mut red, mut pre) = (Vec::new(), Vec::new());
        for kib in [64usize, 128, 256, 512] {
            let mut s = f[1].clone();
            while s.len() < kib * 1024 {
                s.push_str(&f[2]);
            }
            s.push_str(&f[3]);
            let (mut r, mut p) = (u128::MAX, u128::MAX);
            for _ in 0..3 {
                let t = std::time::Instant::now();
                let out = PatternRedactor.redact(&s);
                r = r.min(t.elapsed().as_micros());
                std::hint::black_box(out);
                let t = std::time::Instant::now();
                let out = preview(&PatternRedactor, &s);
                p = p.min(t.elapsed().as_micros());
                std::hint::black_box(out);
            }
            red.push(r);
            pre.push(p);
        }
        let q = |v: &[u128], a: usize, b: usize| v[b] as f64 / v[a].max(1) as f64;
        println!(
            "QN2-TIME|{}|{:?}|{:?}|{:?}|redact {:?}|{:.2}|{:.2}|preview {:?}|{:.2}|{:.2}",
            f[0], f[1], f[2], f[3], red, q(&red, 1, 3), q(&red, 0, 2), pre, q(&pre, 1, 3), q(&pre, 0, 2)
        );
    }
}
