//! QA-SCANNER-WIRE scan helper: each stdin line is a JSON string literal (std only, so a tiny
//! decoder); prints one line per input: `Clean` or `Flagged <Kind>,<Kind>...`.
//! With `--time <reps>`: each line is scanned <reps> times and the wall times (ms) printed.
use std::io::{BufRead, Write};

fn decode(s: &str) -> String {
    // minimal JSON string decoder (input is produced by Python json.dumps(ensure_ascii=True))
    let b: Vec<char> = s.trim().chars().collect();
    assert!(b[0] == '"' && b[b.len() - 1] == '"', "not a JSON string");
    let mut out = String::new();
    let mut i = 1;
    let mut pend: Option<u32> = None;
    while i < b.len() - 1 {
        let c = b[i];
        if c == '\\' {
            let e = b[i + 1];
            i += 2;
            let ch = match e {
                'n' => '\n', 't' => '\t', 'r' => '\r', 'b' => '\u{8}', 'f' => '\u{c}',
                '/' => '/', '\\' => '\\', '"' => '"',
                'u' => {
                    let h: String = b[i..i + 4].iter().collect();
                    i += 4;
                    let u = u32::from_str_radix(&h, 16).unwrap();
                    if (0xD800..0xDC00).contains(&u) { pend = Some(u); continue; }
                    if (0xDC00..0xE000).contains(&u) {
                        let hi = pend.take().expect("lone low surrogate");
                        char::from_u32(0x10000 + ((hi - 0xD800) << 10) + (u - 0xDC00)).unwrap()
                    } else { char::from_u32(u).unwrap() }
                }
                _ => panic!("bad escape"),
            };
            out.push(ch);
        } else { out.push(c); i += 1; }
    }
    out
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let reps: Option<usize> = if args.get(1).map(|s| s.as_str()) == Some("--time") { Some(args[2].parse().unwrap()) } else { None };
    let stdin = std::io::stdin();
    let mut out = std::io::stdout().lock();
    for line in stdin.lock().lines() {
        let line = line.unwrap();
        if line.trim().is_empty() { continue; }
        let t = decode(&line);
        if let Some(r) = reps {
            let mut ms = vec![];
            for _ in 0..r {
                let t0 = std::time::Instant::now();
                let v = coagent_scanner::scan(&t);
                ms.push(t0.elapsed().as_secs_f64() * 1000.0);
                std::hint::black_box(v);
            }
            writeln!(out, "{} {:?}", t.len(), ms).unwrap();
            continue;
        }
        match coagent_scanner::scan(&t) {
            coagent_scanner::Verdict::Clean => writeln!(out, "Clean").unwrap(),
            v => {
                let k: Vec<String> = v.findings().iter().map(|f| format!("{:?}", f.kind())).collect();
                writeln!(out, "Flagged {}", k.join(",")).unwrap();
            }
        }
    }
}
