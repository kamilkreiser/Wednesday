# QA-POLICY-C: makes W/h/zz_qpc.rs from the second check's zz_qpb.rs (copied to W/h/src_qpb2/) with changes QC-1..QC-5.
import sys, hashlib
W = sys.argv[1]
src = open(f"{W}/h/src_qpb2/zz_qpb.rs").read()
def rep(old, new, count=1):
    global src
    n = src.count(old)
    assert n == count, (n, old[:80])
    src = src.replace(old, new)

rep("//! QA-POLICY-B-R2 harness:", "//! QA-POLICY-C harness (QC-1..QC-5, the check's OWN, marked `QC-`): the second check's zz_qpb.rs below, plus\n"
    "//! QC-1 adapter `scan_b(windows, extra, a)` (the second reading passed apart); QC-2 B pieces, A pieces and split counts\n"
    "//! `kpre`/`kcan` always written; QC-3 `cn` the canonical reading's 12 codes; QC-4 `tw` the oracle-words twin; QC-5\n"
    "//! generator C4 (non-string web fetch prompts, env QPB_N4) and `canon_eq`.\n//! QA-POLICY-B-R2 harness:")

# QC-1/2/3/4 in run_diff
old_diff = """        // R2-1: commit 2's extra window (head 8051c84 only), after the canonical one
        if qpb_adapter::UNBRACKET {
            for (k, w, _) in &wins {
                if k == "promptjson" {
                    bwins.push((w.replace(['[', ']'], " "), true));
                }
            }
        }
        let b_ad = qpb_adapter::scan_b(&bwins, &a_all);
"""
new_diff = """        // QC-1 (replaces R2-1): the second reading of a non-string prompt is passed apart; each tree's adapter wires it as
        // that tree's classify does (main: appended; head: `scan_free_text_unbracketed`; c7, base: not read)
        let extra: Option<(String, bool)> = wins.iter().find(|(k, _, _)| k == "promptjson").map(|(_, w, _)| (w.replace(['[', ']'], " "), true));
        let b_ad = qpb_adapter::scan_b(&bwins, extra.as_ref(), &a_all);
        // QC-2: split counts by the tree's own scan over prefixes of the window list (no second reading)
        let has_prompt = wins.iter().any(|(k, _, _)| k == "promptjson" || k == "prompt");
        let kpre = if has_prompt { qpb_adapter::scan_b(&bwins[..bwins.len() - 1], None, &a_all).map(|b| b.0.len()) } else { None };
        let canon_b = qpb_adapter::scan_b(&bwins, None, &a_all);
        let kcan = canon_b.as_ref().map(|b| b.0.len());
        let canon_over = canon_b.as_ref().map(|b| b.2);
        // QC-3: the canonical reading's action (InText cut to A's + the first kcan of B's; too-large kept only if the canonical scan is over)
        let a_canon: Option<Action> = match (&extra, kcan) {
            (Some(_), Some(kc)) => {
                let mut t = a.clone();
                let keep = a_all.len() + kc;
                let mut seen_it = 0usize;
                t.targets.retain(|x| match x {
                    Target::Path { role: PathRole::InText, .. } => { seen_it += 1; seen_it <= keep }
                    _ => true,
                });
                if t.oversize == Some(QC_FREE_TEXT_TOO_LARGE) && canon_over != Some(true) {
                    t.oversize = None;
                }
                Some(t)
            }
            _ => None,
        };
        // QC-4: the oracle twin: every InText target replaced by the oracle's words of the canonical window and of the
        // second reading (inside string values, escapes as blanks), no too-large reason
        let (oracle1, oracle2): (Vec<String>, Vec<String>) = match wins.iter().find(|(k, _, _)| k == "promptjson") {
            Some((_, w, _)) => (
                oracle_of("promptjson", w, true, false).into_iter().map(|x| x.0).collect(),
                oracle_of("promptjson", &w.replace(['[', ']'], " "), true, false).into_iter().map(|x| x.0).collect(),
            ),
            None => (vec![], vec![]),
        };
        let a_twin: Option<Action> = extra.as_ref().map(|_| {
            let mut t = a.clone();
            t.targets.retain(|x| !matches!(x, Target::Path { role: PathRole::InText, .. }));
            for w in oracle1.iter().chain(oracle2.iter()) {
                if !w.starts_with('-') {
                    t.targets.push(as_intext(w, &r.cwd, &fx.env()));
                }
            }
            t.oversize = None;
            t
        });
"""
rep(old_diff, new_diff)
rep("""            let mut so = json!({"st": sn, "cols": cols, "f4": f4.join(" ")});
""", """            let mut so = json!({"st": sn, "cols": cols, "f4": f4.join(" ")});
            if let Some(ac) = &a_canon {
                // QC-3
                so["cn"] = json!(columns(ac, st, &facts, &mask, false).iter().map(|c| c["c"].clone()).collect::<Vec<_>>());
            }
            if let Some(at) = &a_twin {
                // QC-4
                so["tw"] = json!(short(&decide(at, st, Surface::Console, NOW)));
            }
""")
rep("""            "a_pieces": if std::env::var("QPB_BP").ok().as_deref() == Some("1") { json!(a_all.iter().map(|p| mask.apply(p)).collect::<Vec<_>>()) } else { json!(null) },
            "b_pieces": if std::env::var("QPB_BP").ok().as_deref() == Some("1") { json!(b_from_action.iter().map(|p| mask.apply(p)).collect::<Vec<_>>()) } else { json!(null) },
""", """            // QC-2: always written
            "a_pieces": json!(a_all.iter().map(|p| mask.apply(p)).collect::<Vec<_>>()),
            "b_pieces": json!(b_from_action.iter().map(|p| mask.apply(p)).collect::<Vec<_>>()),
            "kpre": kpre, "kcan": kcan, "canon_over": canon_over,
            "oracle1": if extra.is_some() { json!(oracle1.iter().filter(|w| w.chars().count() <= 64).map(|w| mask.apply(w)).collect::<Vec<_>>()) } else { json!(null) },
            "oracle2": if extra.is_some() { json!(oracle2.iter().filter(|w| w.chars().count() <= 64).map(|w| mask.apply(w)).collect::<Vec<_>>()) } else { json!(null) },
            "ow": json!(wins.iter().flat_map(|(k, w, _)| oracle_of(k, w, true, false).into_iter().map(|x| x.0)).filter(|w| w.chars().count() <= 64).map(|w| mask.apply(&w)).collect::<Vec<_>>()),
            "canon_eq": match h.tool_input.get("prompt") { Some(p) if !p.is_string() => { let mut c = String::new(); canonical_json(p, &mut c); json!(serde_json::to_string(p).unwrap() == c) } _ => json!(null) },
""")
rep("""        if r.full || r.grp == "C3" || !r.names.is_empty() {""", """        if r.full || r.grp == "C3" || r.grp == "C4" || extra.is_some() || !r.names.is_empty() {""")
# scanb mode
rep("""        // R2-1: commit 2's extra window (head 8051c84 only), after the canonical one
        if qpb_adapter::UNBRACKET {
            for (k, w, _) in &wins {
                if k == "promptjson" {
                    bwins.push((w.replace(['[', ']'], " "), true));
                }
            }
        }
        let b = qpb_adapter::scan_b(&bwins, &a_all);
""", """        // QC-1
        let extra: Option<(String, bool)> = wins.iter().find(|(k, _, _)| k == "promptjson").map(|(_, w, _)| (w.replace(['[', ']'], " "), true));
        let b = qpb_adapter::scan_b(&bwins, extra.as_ref(), &a_all);
""")
# QC-5: C4 generator
rep("""    rows
}

fn envn(""", """    // QC-5: C4, non-string web fetch prompts
    for i in 0..envn("QPB_N4", 3000) {
        let (prompt, names) = gen_c4(&mut g);
        let input = json!({ "url": "https://example.com/", "prompt": prompt });
        if keep(i) {
            rows.push(Row { id: format!("c4:{i}"), grp: "C4".into(), tool: "WebFetch".into(), cwd: fx.ws.clone(), input, names, full: false });
        }
    }
    rows
}

/// QC: the too-large text of a free-text scan (`action.rs`, private there; equal at main and head).
const QC_FREE_TEXT_TOO_LARGE: &str = "a text holding more name-like words than the gate can check";

/// QC-5: one generated non-string web fetch prompt (the check's own shapes), about 1 to 2 000 canonical characters, a
/// listed name (from `NAMES`) at a generated position in 80 % of rows.
fn gen_c4(g: &mut G) -> (Value, Vec<String>) {
    const WORDS: &[&str] = &["abc", "word", "the", "42", "Z9", "x/y", "src/main.rs", "漢", "é", "😀", "一.", "u@h", "k=v", "-o", "a,b", "~/q", "review", "0,0", "℀", "㌀"];
    const FOLD: &[char] = &['℀', '℁', '℅', '℆', '㌀', '㌁', '㌂', '㌃', '㍱', '㍲', 'ﷺ', 'ﷻ', '㎅', '㎆'];
    let target = 1 + g.below(2000);
    let name = NAMES[g.below(NAMES.len())];
    let put = g.below(10) < 8;
    let kind = g.below(12);
    let w = |g: &mut G| -> String { let i = g.below(WORDS.len()); format!("{}{}", WORDS[i], if g.below(3) == 0 { g.below(500).to_string() } else { String::new() }) };
    let clen = |v: &Value| { let mut c = String::new(); canonical_json(v, &mut c); c.chars().count() };
    let fam = |g: &mut G, n: usize| -> String {
        match g.below(6) {
            0 => format!("-{}", "/a".repeat(n / 2 + 1)),
            1 => format!("-{}", "/".repeat(n + 1)),
            2 => format!("-{}", "~".repeat(n + 1)),
            3 => format!("-{}", "/~@a".repeat(n / 4 + 1)),
            4 => "@a/".repeat(n / 3 + 1),
            _ => (0..(n / 2 + 1)).map(|i| ((b'a' + (i % 26) as u8) as char).to_string()).collect::<Vec<_>>().join("@"),
        }
    };
    let mut v: Value = match kind {
        0 => { let mut a = vec![]; while clen(&Value::Array(a.clone())) < target { a.push(json!(w(g))); } Value::Array(a) }
        1 => { let mut s = String::new(); while s.chars().count() + 4 < target { s.push_str(&w(g)); s.push(' '); } json!([s]) }
        2 => { let mut s = String::new(); while s.chars().count() + 12 < target { s.push_str(&w(g)); s.push(' '); } json!({ "text": s, "n": g.below(100) }) }
        3 => { let mut a = vec![]; let mut i = 0; while clen(&Value::Array(a.clone())) < target { a.push(json!([i, g.below(1000)])); i += 1; } Value::Array(a) }
        4 => { let mut a = vec![]; while clen(&Value::Array(a.clone())) < target { let x = w(g); a.push(if g.below(2) == 0 { json!([[x]]) } else { json!([x, [g.below(9)]]) }); } Value::Array(a) }
        5 => { let mut s = String::new(); while s.chars().count() + 4 < target { s.push('['); s.push_str(&w(g)); s.push_str("] "); } json!([s]) }
        6 => { let mut s = String::new(); while s.chars().count() + 4 < target { let x = w(g); s.push_str(&match g.below(4) { 0 => format!("{x}[{}]", w(g)), 1 => format!("{x}]"), 2 => format!("[{x}"), _ => format!("[[{x}]]") }); s.push(' '); } json!({ "q": s }) }
        7 => { let mut a = vec![]; while clen(&Value::Array(a.clone())) < target { a.push(match g.below(5) { 0 => Value::Null, 1 => json!(true), 2 => json!(false), 3 => json!(g.below(100000) as f64 / 7.0), _ => json!(w(g)) }); } if target < 6 { [Value::Null, json!(true), json!(false), json!(g.below(1000))][g.below(4)].clone() } else { Value::Array(a) } }
        8 => { let f = fam(g, target.saturating_sub(10)); if g.below(2) == 0 { json!([format!("x[{f}")]) } else { json!({ "text": format!("x[{f}") }) } }
        9 => { let n = target / 2 + 1; let s: String = (0..n).map(|i| FOLD[i % FOLD.len()].to_string()).collect::<Vec<_>>().join("@"); if g.below(2) == 0 { json!([format!("[{s}]")]) } else { json!({ "t": s }) } }
        10 => { let mut m = serde_json::Map::new(); while clen(&Value::Object(m.clone())) < target { let k = w(g); m.insert(k, if g.below(2) == 0 { json!([w(g)]) } else { json!({ "k": w(g) }) }); } Value::Object(m) }
        _ => { let s: String = (0..(target / 6 + 1)).map(|i| format!("[{i},{}]", i + 1)).collect::<Vec<_>>().join(" "); json!({ "text": s }) }
    };
    let mut names = vec![];
    if put {
        let form = match g.below(5) { 0 => format!(" {name} "), 1 => format!("[{name}]"), 2 => format!("{name}"), 3 => format!(" [{name}] "), _ => format!("x {name}]") };
        let pos_frac = g.below(100);
        match &mut v {
            Value::Array(a) => { let p = a.len() * pos_frac / 100; a.insert(p, json!(form)); }
            Value::Object(m) => { if g.below(3) == 0 { m.insert(name.to_string(), json!(1)); } else { let k = m.keys().next().cloned().unwrap_or_else(|| "t".into()); let cur = m.get(&k).cloned().unwrap_or(Value::Null); let s = cur.as_str().map(|s| { let cs: Vec<char> = s.chars().collect(); let p = cs.len() * pos_frac / 100; format!("{}{}{}", cs[..p].iter().collect::<String>(), form, cs[p..].iter().collect::<String>()) }).unwrap_or(form.clone()); m.insert(k, json!(s)); } }
            other => { *other = json!([other.clone(), form]); }
        }
        names.push(name.to_string());
    }
    (v, names)
}

fn envn(""")
open(f"{W}/h/zz_qpc.rs", "w").write(src)
print("zz_qpc.rs", hashlib.sha256(src.encode()).hexdigest(), len(src.splitlines()))
