//! QA-AUDIT-EMAIL-6-R2's own probe. It judges nothing: for each input it prints what the head's
//! code returns. Batch mode: argv[1] = a file with one hex-encoded UTF-8 input per line; one output
//! line per input: `hex(preview) TAB start-end,... TAB hex(redact)`; the spans are those of
//! `patterns::emails` on the text after `strip_format_chars`. `--one <text>` prints one input.
use coagent_audit::redact::{patterns, preview, strip_format_chars, PatternRedactor, Redactor};
use std::io::{BufRead, Write};

fn hex(s: &str) -> String {
    s.bytes().map(|b| format!("{b:02x}")).collect()
}

fn unhex(s: &str) -> String {
    let v = (0..s.len() / 2)
        .map(|i| u8::from_str_radix(&s[2 * i..2 * i + 2], 16).expect("hex"))
        .collect();
    String::from_utf8(v).expect("utf-8")
}

fn spans(text: &str) -> Vec<(usize, usize)> {
    let clean = strip_format_chars(text);
    let mut r = Vec::new();
    patterns::emails(clean.as_bytes(), &mut r);
    r
}

fn main() {
    let a: Vec<String> = std::env::args().skip(1).collect();
    if a.first().map(String::as_str) == Some("--one") {
        let t = &a[1];
        println!("input   {t:?}");
        println!("preview {:?}", preview(&PatternRedactor, t));
        println!("email spans {:?}", spans(t));
        return;
    }
    let f = std::fs::File::open(&a[0]).expect("input file");
    let out = std::io::stdout();
    let mut w = std::io::BufWriter::new(out.lock());
    for line in std::io::BufReader::new(f).lines() {
        let t = unhex(&line.expect("line"));
        let s: Vec<String> = spans(&t).iter().map(|(a, b)| format!("{a}-{b}")).collect();
        writeln!(
            w,
            "{}\t{}\t{}",
            hex(&preview(&PatternRedactor, &t)),
            s.join(","),
            hex(&PatternRedactor.redact(&t))
        )
        .expect("write");
    }
}
