//! QA-SCANNER-WIRE-2 scratch helper: one hex-encoded UTF-8 string per stdin line -> a verdict per line.
//! Run under a name ending in `_cf` it prints `C` / `F` (the lane comparer's protocol); otherwise `clean` / `flagged`.
use std::io::{BufRead, Write};
fn unhex(s: &str) -> Vec<u8> {
    (0..s.len()).step_by(2).map(|i| u8::from_str_radix(&s[i..i + 2], 16).unwrap()).collect()
}
fn main() {
    let cf = std::env::args().next().map(|a| a.ends_with("_cf")).unwrap_or(false);
    let out = std::io::stdout();
    let mut o = out.lock();
    for line in std::io::stdin().lock().lines() {
        let t = String::from_utf8(unhex(line.unwrap().trim())).unwrap();
        let clean = coagent_scanner::scan(&t) == coagent_scanner::Verdict::Clean;
        let w = match (cf, clean) { (true, true) => "C", (true, false) => "F", (false, true) => "clean", (false, false) => "flagged" };
        writeln!(o, "{w}").unwrap();
    }
}
