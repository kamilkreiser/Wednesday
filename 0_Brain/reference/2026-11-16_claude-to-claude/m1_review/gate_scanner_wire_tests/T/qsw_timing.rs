//! QA-SCANNER-WIRE timing (scratch, H only, release): `share_verdict(&tool_input, coagent_scanner::scan)`
//! on the largest inputs the lane brief's Final (b) names, each 5 times; prints every time.
use coagent_daemon::gate::share_verdict;
use coagent_scanner::MAX_SCAN_BYTES;
use serde_json::{json, Map, Value};
use std::time::Instant;

const REQ: usize = 128 * 1024;
const OVERHEAD: usize = 900; // event fields + request wrapper, generous

fn fill(unit: &str, n: usize) -> String {
    let mut s = String::with_capacity(n + unit.len());
    while s.len() < n {
        s.push_str(unit);
    }
    while s.len() > n {
        s.pop();
    }
    while s.len() < n {
        s.push('a');
    }
    s
}
fn prefixed(head: &str, unit: &str, n: usize) -> String {
    let mut s = head.to_string();
    s.push_str(&fill(unit, n - head.len()));
    s
}
fn jlen(s: &str) -> usize {
    serde_json::to_string(s).unwrap().len()
}

fn time5(name: &str, input: &Value) {
    let mut ms = vec![];
    let mut v = None;
    for _ in 0..5 {
        let t0 = Instant::now();
        v = Some(share_verdict(input, coagent_scanner::scan));
        ms.push(t0.elapsed().as_secs_f64() * 1000.0);
    }
    let mut s = ms.clone();
    s.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let req = json!({"v":1,"id":1,"cmd":"gate","args":{"event":{"tool_input": input}}}).to_string().len();
    println!(
        "QSWTIME {name:<44} req~{req:>6} verdict {:?} ms {:?} max {:.2} median {:.2}",
        v.unwrap(),
        ms.iter().map(|x| (x * 100.0).round() / 100.0).collect::<Vec<_>>(),
        s[4],
        s[2]
    );
}

#[test]
fn qsw_timing() {
    let n = MAX_SCAN_BYTES;
    let token: String = (0..n).map(|i| if i % 7 == 0 { '7' } else { (b'a' + (i % 26) as u8) as char }).collect();
    let shapes: Vec<(&str, String)> = vec![
        ("all =", fill("=", n)),
        ("all -", fill("-", n)),
        ("all :", fill(":", n)),
        ("://", fill("://", n)),
        ("-----BEGIN ", fill("-----BEGIN ", n)),
        ("-----BEGIN PRIVATE ", fill("-----BEGIN PRIVATE ", n)),
        ("Cookie:", fill("Cookie:", n)),
        ("token ", fill("token ", n)),
        ("A=", fill("A=", n)),
        ("key=\"", fill("key=\"", n)),
        ("mysql -p", prefixed("mysql ", "-p", n)),
        ("htpasswd -b", prefixed("htpasswd ", "-b ", n)),
        ("password '", fill("password '", n)),
        ("machine password x", prefixed("machine", " password x", n)),
        ("-ghp_", fill("-ghp_", n)),
        ("eyJ.", fill("eyJ.", n)),
        ("one token at the bound", token.clone()),
        ("base64 lines", fill("QUJDRGVmZ2hp\n", n)),
        ("alternating base64 lines", fill("QUJDRGVmZ2hp\nnot a base64 line\n", n)),
        ("zero-width every other byte", fill("a\u{200B}", n)),
        ("colour code repeated", fill("\u{1b}[31m", n)),
        ("colour code glued to a word", fill("\u{1b}[31mword", n)),
        ("ESC [ no final", fill("\u{1b}[", n)),
        ("one ESC [ then params", prefixed("\u{1b}[", "0;", n)),
        ("lone CR", fill("\r", n)),
        ("QSW four views: ZW+ESC+BEGIN", fill("\u{200B}\u{1b}[31m-----BEGIN ", n)),
        ("QSW four views: ZW+PRIVATE+ESC", fill("\u{200B}-----BEGIN PRIVATE \u{1b}[1m", n)),
    ];
    for (name, text) in &shapes {
        assert_eq!(text.len(), n, "{name}");
        // hostile `re` filling the rest of the request line, at most MAX_SCAN_BYTES (else TooLarge, O(1))
        let rest = REQ.saturating_sub(OVERHEAD + jlen(text)).min(n);
        let re = fill("-----BEGIN ", rest);
        time5(name, &json!({"kind": "reply", "text": text, "re": re}));
    }
    // two strings of the slowest shapes, together just under the request line
    let half = (REQ - OVERHEAD) / 2 - 8;
    time5("QSW text+re both -----BEGIN  (2 x half)", &json!({"kind": "reply", "text": fill("-----BEGIN ", half), "re": fill("-----BEGIN ", half)}));
    time5("QSW text+re both ESC [ params (2 x half)", &json!({"kind": "reply", "text": prefixed("\u{1b}[", "0;", half), "re": prefixed("\u{1b}[", "0;", half)}));
    // many short strings filling the request line
    let mut m = Map::new();
    let mut k = 0usize;
    let mut size = 2usize;
    while size < REQ - OVERHEAD - 32 {
        let key = format!("k{k}");
        size += key.len() + 7; // "key":"x",
        m.insert(key, json!("x"));
        k += 1;
    }
    time5(&format!("QSW {k} short string fields"), &Value::Object(m));
    // over the bound: TooLarge without scanning
    time5("QSW one text of MAX_SCAN_BYTES + 1", &json!({"kind": "chat", "text": fill("a ", n + 1)}));
}
