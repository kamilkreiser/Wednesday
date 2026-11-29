# QA-AUDIT-EMAIL-5 plants (QA). Each: ONE exact replacement in <tree>/crates/coagent-audit/src/redact.rs that must match exactly
# once; every .rs of the tree touched. M-1..M-6, M-15 and PL-7 written new from the check brief's descriptions against the
# HEAD's text; M-7, M-8, M-9, M-10, M-11, M-12, M-13, M-14 PL-9 (p7), p7b, p7m copied from V2's plant6.py (cases p7b, p7m, v4_ends, v6_gi_any,
# s26_trtrim, m23, m24, r_no05, r_no03_07, r_no0f_1e, p7), whose texts occur once at the head (asserted here).
# usage: python3 -B -I qae5_plant.py <tree> <name>
import sys, os, pathlib
T, N = sys.argv[1:3]
GU = b"                        || git_user\n"
OK = b"let old_keep = tilde || slash < tok_end || git;"
IE = b"""            INFO_END.contains(&c)
                || (dot && c == b'.')
                || (rfc && (c < 0x20 || c == 0x7F || c == b'\\\\' || c == b'^'))"""
G0 = b"} else {\n                        user == b\"git\""
E = {
 'M-1':  (GU, b"                        || matches!(b.get(q), Some(b'/'))\n" + GU),
 'M-2':  (GU, b"                        || matches!(b.get(q), Some(b'~'))\n" + GU),
 'M-3':  (b"|| (cfg!(coagent_audit_red = \"email_colon_git_token_kept\") && git);", b"|| git;"),
 'M-4':  (OK, b"let old_keep = slash < tok_end || git;"),
 'M-5':  (OK, b"let old_keep = tilde || git;"),
 'M-6':  (OK, b"let old_keep = tilde || slash < tok_end;"),
 'M-7':  (G0, b"} else {\n                        user.ends_with(b\"git\")"),
 'M-8':  (G0, b"} else {\n                        user.len() == 3 && user.starts_with(b\"gi\")"),
 'M-9':  (G0, b"} else {\n                        { let mut u2 = user; while let [rest @ .., b'.'] = u2 { u2 = rest; } u2 == b\"git\" }"),
 'M-10': (G0, b"} else {\n                        user.eq_ignore_ascii_case(b\"git\")"),
 'M-11': (b"} else {\n                        &b[s..at]\n", b"} else {\n                        &b[run..at]\n"),
 'M-12': (IE, IE.replace(b"c < 0x20 || ", b"(c < 0x20 && c != 0x05) || ")),
 'M-13': (IE, IE.replace(b"c < 0x20 || ", b"(c < 0x20 && !(0x03..=0x07).contains(&c)) || ")),
 'M-14': (IE, IE.replace(b"c < 0x20 || ", b"(c < 0x20 && !(0x0F..=0x1E).contains(&c)) || ")),
 'M-15': (b'const INFO_END: &[u8] = b"/?#,;)]}|&([{\\x0B";', b'const INFO_END: &[u8] = b"/?#,;)]}|&([{";'),
 'PL-7': (b"if old_keep && led {", b"if led {"),
 'PL-9': (b"} else {\n                r.push((s, e));", b"} else {\n                r.push((s, (e + 1).min(b.len())));"),
 'p7b': (b"} else {\n                r.push((s, e));", b"} else {\n                r.push((s, (e + 2).min(b.len())));"),
 'p7m': (b"} else {\n                r.push((s, e));", b"} else {\n                r.push((s, e.saturating_sub(1).max(s + 1)));"),
}
E['PL-3'] = E['M-1']; E['PL-4'] = E['M-2']; E['PL-6'] = E['M-7']
p = pathlib.Path(T) / 'crates/coagent-audit/src/redact.rs'; s = p.read_bytes()
old, new = E[N]
assert s.count(old) == 1, (N, s.count(old)); assert old != new
p.write_bytes(s.replace(old, new))
for f in pathlib.Path(T).rglob('*.rs'): os.utime(f)
print('planted', N)
