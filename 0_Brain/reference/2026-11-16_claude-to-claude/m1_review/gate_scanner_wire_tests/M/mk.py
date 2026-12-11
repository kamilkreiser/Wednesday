"""Make one mutant: copy of Q/h's gate.rs with ONE edit. usage: python3 -B mk.py <Xn> <dest gate.rs>
Anchors are asserted (count == 1) against Q/h's gate.rs as it stands."""
import sys
SRC = "/private/tmp/qsw-d6ffb56/h/crates/coagent-daemon/src/gate.rs"
s = open(SRC).read()
X = sys.argv[1]
SCAN_BLOCK = """        if action.kind == Kind::Share && !cfg!(coagent_red = "sw_not_wired") {
            action.share_flagged = share_verdict(&input.tool_input, coagent_scanner::scan);
        }
"""
EDITS = {
    "X-1": [("            action.share_flagged = share_verdict(&input.tool_input, coagent_scanner::scan);\n", "")],
    "X-2": [("                !matches!(v, ScanVerdict::Clean)\n", "                matches!(v, ScanVerdict::Clean)\n")],
    "X-3": [("        Err(_) => None,\n", "        Err(_) => Some(false),\n")],
    "X-4": [("            Value::String(s) => texts.push(s),\n", "            Value::String(s) => {\n                if texts.is_empty() {\n                    texts.push(s)\n                }\n            }\n")],
    "X-5": [("                    scan(t)\n", "                    scan(&Value::String(t.to_string()).to_string())\n")],
    "X-6": [(SCAN_BLOCK, ""), ("        let d = decide(&action, state, Surface::TerminalPrompt, Timestamp(now_unix));\n",
             "        let d = decide(&action, state, Surface::TerminalPrompt, Timestamp(now_unix));\n" + SCAN_BLOCK)],
    "X-7": [("""    let scanned = std::panic::catch_unwind(|| {
        texts
            .iter()
            .map(|t| {""", """    let flags: Vec<bool> = texts
        .iter()
        .filter_map(|t| std::panic::catch_unwind(|| {""")],
    "X-8": [("                    scan(t)\n", "                    scan(if t.len() > coagent_scanner::MAX_SCAN_BYTES {\n                        t\n                    } else {\n                        let mut e = t.len().min(1000);\n                        while !t.is_char_boundary(e) {\n                            e -= 1;\n                        }\n                        &t[..e]\n                    })\n")],
    "X-9": [("""    if texts.is_empty() {
        return None;
    }""", """    if texts.is_empty() {
        return Some(false);
    }""")],
}
if X == "X-7":
    # the per-text catch: a panicking text is DROPPED; None only when every text panicked
    old_tail = """                !matches!(v, ScanVerdict::Clean)
            })
            .collect::<Vec<bool>>()
    });
"""
    new_tail = """                !matches!(v, ScanVerdict::Clean)
            }).ok())
        .collect();
    let scanned: Result<Vec<bool>, ()> = if flags.is_empty() { Err(()) } else { Ok(flags) };
"""
    EDITS["X-7"].append((old_tail, new_tail))
    # inside the closure, `t` is &&str and the old body used `t` the same way; nothing else changes
for a, b in EDITS[X]:
    n = s.count(a)
    assert n == 1, (X, n, a[:60])
    s = s.replace(a, b)
print(X, "anchors each found exactly once in Q/h gate.rs; edits applied:", len(EDITS[X]))
open(sys.argv[2], "w").write(s)
