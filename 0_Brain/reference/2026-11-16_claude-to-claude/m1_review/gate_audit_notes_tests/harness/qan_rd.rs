//! QA-AUDIT-NOTES scratch harness (never committed): redactor differential and timing.
//! QAN_RD_IN: one input per line, hex of its UTF-8 bytes. QAN_RD_OUT: one line per input:
//! hex(redact(x)) TAB hex(preview(x)) TAB hex(redact(x[..window end])) (third field only over the window).
use coagent_audit::redact::{preview, PatternRedactor, Redactor, REDACT_WINDOW_BYTES};
use std::io::Write;

fn unhex(s: &str) -> Vec<u8> {
    let b = s.as_bytes();
    let v = |c: u8| -> u8 { if c <= b'9' { c - b'0' } else { c - b'a' + 10 } };
    (0..b.len() / 2).map(|i| v(b[2 * i]) << 4 | v(b[2 * i + 1])).collect()
}
fn hex(s: &str) -> String {
    let mut o = String::with_capacity(s.len() * 2);
    for c in s.as_bytes() {
        o.push_str(&format!("{c:02x}"));
    }
    o
}
fn window_end(raw: &str) -> usize {
    let mut end = raw.len().min(REDACT_WINDOW_BYTES);
    while !raw.is_char_boundary(end) {
        end -= 1;
    }
    end
}

#[test]
fn qan_rd_run() {
    let (Ok(inp), Ok(out)) = (std::env::var("QAN_RD_IN"), std::env::var("QAN_RD_OUT")) else {
        eprintln!("qan_rd: QAN_RD_IN/QAN_RD_OUT unset, nothing run");
        return;
    };
    let text = std::fs::read_to_string(&inp).unwrap();
    let mut w = std::io::BufWriter::new(std::fs::File::create(&out).unwrap());
    let mut n = 0usize;
    for line in text.lines() {
        let raw = String::from_utf8(unhex(line)).expect("input not UTF-8");
        let r = PatternRedactor.redact(&raw);
        let p = preview(&PatternRedactor, &raw);
        let third = if raw.len() > REDACT_WINDOW_BYTES {
            hex(&PatternRedactor.redact(&raw[..window_end(&raw)]))
        } else {
            String::new()
        };
        writeln!(w, "{}\t{}\t{}", hex(&r), hex(&p), third).unwrap();
        n += 1;
    }
    w.flush().unwrap();
    eprintln!("qan_rd: {n} inputs written to {out}");
}

/// QAN_RD_TIME: one unit per line (hex). Each unit repeated to 64, 128, 256 and 512 KiB;
/// redact and preview timed (best of 3), microseconds and the ratios printed.
#[test]
fn qan_rd_time() {
    let Ok(inp) = std::env::var("QAN_RD_TIME") else {
        eprintln!("qan_rd_time: QAN_RD_TIME unset, nothing run");
        return;
    };
    let text = std::fs::read_to_string(&inp).unwrap();
    for line in text.lines() {
        let unit = String::from_utf8(unhex(line)).unwrap();
        let mut row = Vec::new();
        for kib in [64usize, 128, 256, 512] {
            let mut s = String::new();
            while s.len() < kib * 1024 {
                s.push_str(&unit);
            }
            let mut best_r = u128::MAX;
            let mut best_p = u128::MAX;
            for _ in 0..3 {
                let t = std::time::Instant::now();
                let r = PatternRedactor.redact(&s);
                best_r = best_r.min(t.elapsed().as_micros());
                std::hint::black_box(r);
                let t = std::time::Instant::now();
                let p = preview(&PatternRedactor, &s);
                best_p = best_p.min(t.elapsed().as_micros());
                std::hint::black_box(p);
            }
            row.push((kib, best_r, best_p));
        }
        let ratio = |a: u128, b: u128| b as f64 / (a.max(1)) as f64;
        println!(
            "QAN-TIME unit={:?} redact_us={:?} preview_us={:?} redact_ratio_256/64={:.2} redact_ratio_512/128={:.2} preview_ratio_512/64={:.2}",
            unit.chars().take(40).collect::<String>(),
            row.iter().map(|r| (r.0, r.1)).collect::<Vec<_>>(),
            row.iter().map(|r| (r.0, r.2)).collect::<Vec<_>>(),
            ratio(row[0].1, row[2].1),
            ratio(row[1].1, row[3].1),
            ratio(row[0].2, row[3].2)
        );
    }
}
