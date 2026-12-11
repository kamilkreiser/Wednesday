import sys
f, which = sys.argv[1], sys.argv[2]
src=open(f).read()
E={
"x7":[("    let scanned = std::panic::catch_unwind(|| {\n        texts\n            .iter()\n            .map(|t| {\n",
        "    let flags: Vec<bool> = texts\n        .iter()\n        .filter_map(|t| std::panic::catch_unwind(|| {\n"),
       ("            })\n            .collect::<Vec<bool>>()\n    });\n",
        "            }).ok())\n        .collect();\n    let scanned: Result<Vec<bool>, ()> = if flags.is_empty() { Err(()) } else { Ok(flags) };\n")],
"x8":[("                    scan(t)\n",
        "                    scan(if t.len() > coagent_scanner::MAX_SCAN_BYTES {\n                        t\n                    } else {\n                        let mut e = t.len().min(1000);\n                        while !t.is_char_boundary(e) {\n                            e -= 1;\n                        }\n                        &t[..e]\n                    })\n")],
"y1":[("                    scan(t)\n",
        "                    scan(if t.len() > coagent_scanner::MAX_SCAN_BYTES { t } else { let mut b = t.len().saturating_sub(1000); while !t.is_char_boundary(b) { b += 1; } &t[b..] })\n")],
"y2":[("            .collect::<Vec<bool>>()\n",
        "            .scan(false, |seen, f| if *seen { None } else { *seen = f; Some(f) })\n            .collect::<Vec<bool>>()\n")],
}
for old,new in E[which]:
    c=src.count(old); print(which, "anchor count", c, repr(old[:50]))
    assert c==1
    src=src.replace(old,new,1)
open(f,"w").write(src)
