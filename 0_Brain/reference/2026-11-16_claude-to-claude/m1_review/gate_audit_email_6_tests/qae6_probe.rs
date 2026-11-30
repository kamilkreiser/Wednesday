//! QA-AUDIT-EMAIL-6 probe. Reads `id<TAB>hex(utf-8 input)` lines from the file named on the command
//! line; prints `id<TAB>spans<TAB>hex(preview)<TAB>hex(redact)`. Calls only the public API.
use coagent_audit::redact::{patterns, preview, strip_format_chars, PatternRedactor, Redactor};
use std::io::Write;

fn unhex(s: &str) -> Vec<u8> {
    (0..s.len() / 2)
        .map(|i| u8::from_str_radix(&s[2 * i..2 * i + 2], 16).expect("hex"))
        .collect()
}

fn hex(b: &[u8]) -> String {
    b.iter().map(|c| format!("{c:02x}")).collect()
}

fn main() {
    let path = std::env::args().nth(1).expect("input file");
    let text = std::fs::read_to_string(path).expect("read");
    let out = std::io::stdout();
    let mut out = out.lock();
    for line in text.lines() {
        let (id, h) = line.split_once('\t').expect("tab");
        let input = String::from_utf8(unhex(h)).expect("utf-8");
        // patterns::emails matches on the text after strip_format_chars; spans are of that text
        assert_eq!(strip_format_chars(&input), input, "{id}: input holds a format character");
        let mut r = Vec::new();
        patterns::emails(input.as_bytes(), &mut r);
        let spans = r
            .iter()
            .map(|(s, e)| format!("{s}-{e}"))
            .collect::<Vec<_>>()
            .join(",");
        let p = preview(&PatternRedactor, &input);
        let red = PatternRedactor.redact(&input);
        writeln!(out, "{id}\t{spans}\t{}\t{}", hex(p.as_bytes()), hex(red.as_bytes())).expect("write");
    }
}
