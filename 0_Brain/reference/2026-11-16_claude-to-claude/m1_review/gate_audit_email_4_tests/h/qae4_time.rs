//! QA-AUDIT-EMAIL-4 (g): own timing of `patterns::emails` and `PatternRedactor::redact` (scratch copy only, release).
//! Best of 3 per size; prints the least-squares exponent of log time on log size. QAE4_SIZES (KiB), QAE4_ONLY (prefix).
use coagent_audit::redact::{patterns, PatternRedactor, Redactor};
use std::time::Instant;

fn rep(unit: &str, n: usize) -> String {
    unit.repeat(n / unit.len().max(1))
}
fn best(f: &dyn Fn()) -> f64 {
    (0..3)
        .map(|_| {
            let t = Instant::now();
            f();
            t.elapsed().as_secs_f64() * 1e6
        })
        .fold(f64::MAX, f64::min)
}
fn slope(xs: &[(f64, f64)]) -> f64 {
    let n = xs.len() as f64;
    let mx = xs.iter().map(|p| p.0.ln()).sum::<f64>() / n;
    let my = xs.iter().map(|p| p.1.max(1.0).ln()).sum::<f64>() / n;
    let num: f64 = xs.iter().map(|p| (p.0.ln() - mx) * (p.1.max(1.0).ln() - my)).sum();
    let den: f64 = xs.iter().map(|p| (p.0.ln() - mx).powi(2)).sum();
    num / den
}

#[test]
#[ignore]
fn qae4_time() {
    let sizes: Vec<usize> = std::env::var("QAE4_SIZES")
        .map(|s| s.split(',').map(|x| x.parse().unwrap()).collect())
        .unwrap_or(vec![64, 128, 256, 1024]);
    let only = std::env::var("QAE4_ONLY").ok();
    type F = (&'static str, Box<dyn Fn(usize) -> String>);
    let fams: Vec<F> = vec![
        ("T1 http://localhost + (\\n a@b.example) x n [builder's]", Box::new(|n| format!("http://localhost{}", rep("\\na@b.example", n)))),
        ("T2 http://localhost + (NUL a@b.example) x n [builder's]", Box::new(|n| format!("http://localhost{}", rep("\u{0}a@b.example", n)))),
        ("T3 https://x.example.com + (= a@b.example) x n [builder's]", Box::new(|n| format!("https://x.example.com{}", rep("=a@b.example", n)))),
        ("T4 http:// + a. x n + @b.example [builder's]", Box::new(|n| format!("http://{}@b.example", rep("a.", n)))),
        ("N1 one token, a@ x n, then . at its last byte", Box::new(|n| format!("http://{}.", rep("a@", n)))),
        ("N2 one token, a@ x n, then \\ at its last byte", Box::new(|n| format!("http://{}\\", rep("a@", n)))),
        ("N3 one token, a@ x n, then ^ at its last byte", Box::new(|n| format!("http://{}^", rep("a@", n)))),
        ("N4 one token, a@ x n, then NUL at its last byte", Box::new(|n| format!("http://{}\u{0}", rep("a@", n)))),
        ("N5 http://localhost + (LF a@b.example) x n", Box::new(|n| format!("http://localhost{}", rep("\na@b.example", n)))),
        ("N6 (=://) x n then https://a@b.example", Box::new(|n| format!("{}https://a@b.example", rep("=://", n)))),
        ("N7 (=://) x n, no whitespace", Box::new(|n| rep("=://", n))),
    ];
    for (name, mk) in &fams {
        if let Some(o) = &only {
            if !name.starts_with(o.as_str()) {
                continue;
            }
        }
        let mut e = vec![];
        let mut r = vec![];
        for &kib in &sizes {
            let s = mk(kib * 1024);
            e.push((kib as f64, best(&|| {
                let mut v = Vec::new();
                patterns::emails(std::hint::black_box(s.as_bytes()), &mut v);
                std::hint::black_box(v);
            })));
            r.push((kib as f64, best(&|| {
                std::hint::black_box(PatternRedactor.redact(std::hint::black_box(&s)));
            })));
        }
        let fe: Vec<String> = e.iter().map(|p| format!("{:.0}", p.1)).collect();
        let fr: Vec<String> = r.iter().map(|p| format!("{:.0}", p.1)).collect();
        eprintln!(
            "QAE4-T {name}: sizes {sizes:?} KiB; emails us {} exp {:.2}; redact us {} exp {:.2}",
            fe.join("/"),
            slope(&e),
            fr.join("/"),
            slope(&r)
        );
    }
}
