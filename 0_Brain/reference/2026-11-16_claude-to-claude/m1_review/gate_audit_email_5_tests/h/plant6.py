# QA-AUDIT-EMAIL-4-R2 plants: plant5.py of the first check (copied) + my own (marked): one or more exact replacements in <tree>/crates/coagent-audit/src/redact.rs,
# each must match exactly once; touches every .rs. Written from each mutant's DESCRIPTION against the head's text.
# Usage: python3 -B plant5.py <tree> <name>
import sys, os, pathlib
T, N = sys.argv[1:3]
IE = b"""            INFO_END.contains(&c)
                || (dot && c == b'.')
                || (rfc && (c < 0x20 || c == 0x7F || c == b'\\\\' || c == b'^'))"""
def ie(new): return [(IE, new)]
POS = b""".position(|&c| info_end(c))
                            .map_or(end, |k| start + k)"""
E = {
 # item A mutants of the last check, made on the head's else-arms
 'm16': [(b"} else {\n                    p > 0 && scheme_byte(b[p - 1])", b"} else {\n                    p == 0 || scheme_byte(b[p - 1])")],
 'm17': [(b"&& matches!(c, b'+' | b'.' | b'-'))", b"&& false)")],
 'm23': [(b"} else {\n                        user == b\"git\"", b"} else {\n                        user.eq_ignore_ascii_case(b\"git\")")],
 'm24': [(b"} else {\n                        &b[s..at]\n", b"} else {\n                        &b[run..at]\n")],
 'm25': [(b"i = if !(old_info || scheme)\n                    && cfg!(coagent_audit_red = \"email_unopened_token_reopens\")", b"i = if !(old_info || scheme)")],
 # item C partial copies (drop one RFC byte class)
 'c_bslash': ie(IE.replace(b" || c == b'\\\\'", b"")),
 'c_ctl':    ie(IE.replace(b"c < 0x20 || ", b"")),
 'c_del':    ie(IE.replace(b"c == 0x7F || ", b"")),
 'c_caret':  ie(IE.replace(b" || c == b'^'", b"")),
 # over- and under-masks of the email span
 'p7':  [(b"} else {\n                r.push((s, e));", b"} else {\n                r.push((s, (e + 1).min(b.len())));")],
 'p7b': [(b"} else {\n                r.push((s, e));", b"} else {\n                r.push((s, (e + 2).min(b.len())));")],
 'p7m': [(b"} else {\n                r.push((s, e));", b"} else {\n                r.push((s, e.saturating_sub(1).max(s + 1)));")],
 # one byte late / early on the NEW branch's user-info end
 'ui_late':  [(POS, b""".position(|&c| info_end(c))
                            .map_or(end, |k| (start + k + 1).min(end))""")],
 'ui_early': [(POS, b""".position(|&c| info_end(c))
                            .map_or(end, |k| if k > 0 { start + k - 1 } else { start + k })""")],
 # (f) source mutants, item C byte classes
 's01_dot':   ie(IE.replace(b"|| (dot && c == b'.')", b"|| (false && c == b'.')")),
 's02_bsl':   ie(IE.replace(b" || c == b'\\\\'", b"")),
 's03_caret': ie(IE.replace(b" || c == b'^'", b"")),
 's04_del':   ie(IE.replace(b"c == 0x7F || ", b"")),
 's05_nul':   ie(IE.replace(b"c < 0x20 || ", b"(c < 0x20 && c != 0x00) || ")),
 's06_01_08': ie(IE.replace(b"c < 0x20 || ", b"(c < 0x20 && !(0x01..=0x08).contains(&c)) || ")),
 's07_0e_1f': ie(IE.replace(b"c < 0x20 || ", b"c < 0x0E || ")),
 's08_lt02':  ie(IE.replace(b"c < 0x20 || ", b"c < 0x02 || ")),
 's20_base':  ie(IE.replace(b"(dot && c == b'.')", b"(false && c == b'.')").replace(b"(rfc && (", b"(false && (")),
 # (f) source mutants, item A else-arms
 's21_noplus': [(b"&& matches!(c, b'+' | b'.' | b'-'))", b"&& matches!(c, b'.' | b'-'))")],
 's22_nodot':  [(b"&& matches!(c, b'+' | b'.' | b'-'))", b"&& matches!(c, b'+' | b'-'))")],
 's23_nodash': [(b"&& matches!(c, b'+' | b'.' | b'-'))", b"&& matches!(c, b'+' | b'.'))")],
 's24_end':    [(b"} else {\n                    end.max(start)\n                };", b"} else {\n                    end\n                };")],
 's25_onedot': [(b"} else {\n                        &b[s..at]\n", b"} else {\n                        if run < at && b[run] == b'.' { &b[run + 1..at] } else { &b[run..at] }\n")],
 's26_trtrim': [(b"} else {\n                        user == b\"git\"", b"} else {\n                        { let mut u2 = user; while let [rest @ .., b'.'] = u2 { u2 = rest; } u2 == b\"git\" }")],
 # item A alone: item C's one line reverted (the end test back to the third lane's list)
 'item_a_alone': [(b".position(|&c| info_end(c))", b".position(|c| INFO_END.contains(c))")],
 # (b0) loosenings against the BASE
 'drop_comma': [(b'const INFO_END: &[u8] = b"/?#,;)]}|&([{\\x0B";', b'const INFO_END: &[u8] = b"/?#;)]}|&([{\\x0B";')],
 # quadratic control alternative (not used unless needed)
}
for i, ch in enumerate(b'=~!$*+-_%:'):
    E['s%02d_add_%s' % (9 + i, {ord('='): 'eq', ord('~'): 'tilde', ord('!'): 'bang', ord('$'): 'dollar', ord('*'): 'star', ord('+'): 'plus', ord('-'): 'dash', ord('_'): 'us', ord('%'): 'pct', ord(':'): 'colon'}[ch])] = \
        ie(IE.replace(b"|| (dot && c == b'.')", b"|| (dot && c == b'.')\n                || c == b'" + bytes([ch]) + b"'"))
E['s19_add_at'] = ie(IE.replace(b"|| (dot && c == b'.')", b"|| (dot && c == b'.')\n                || c == b'@'"))

# ---- QA-AUDIT-EMAIL-4-R2: MY OWN mutants (written new for this check)
G0 = b"} else {\n                        user == b\"git\""
def g(expr): return [(G0, b"} else {\n                        " + expr)]
E['v1_trim1']    = g(b"user.strip_suffix(b\".\").unwrap_or(user) == b\"git\"")
E['v2_lead_trail'] = g(b"{ let mut u2 = &b[run..at]; while let [b'.', rest @ ..] = u2 { u2 = rest; } while let [rest @ .., b'.'] = u2 { u2 = rest; } u2 == b\"git\" }")
E['v3_starts']   = g(b"user.starts_with(b\"git\")")
E['v4_ends']     = g(b"user.ends_with(b\"git\")")
E['v5_nodots']   = g(b"user.iter().filter(|&&c| c != b'.').eq(b\"git\".iter())")
E['v6_gi_any']   = g(b"user.len() == 3 && user.starts_with(b\"gi\")")
# control-byte range gaps
E['r_lt1f']    = ie(IE.replace(b"c < 0x20 || ", b"c < 0x1F || "))
E['r_no05']    = ie(IE.replace(b"c < 0x20 || ", b"(c < 0x20 && c != 0x05) || "))
E['r_no03_07'] = ie(IE.replace(b"c < 0x20 || ", b"(c < 0x20 && !(0x03..=0x07).contains(&c)) || "))
E['r_no0f_1e'] = ie(IE.replace(b"c < 0x20 || ", b"(c < 0x20 && !(0x0F..=0x1E).contains(&c)) || "))
E['r_no09_0d'] = ie(IE.replace(b"c < 0x20 || ", b"(c < 0x20 && !(0x09..=0x0D).contains(&c)) || "))
p = pathlib.Path(T) / 'crates/coagent-audit/src/redact.rs'; s = p.read_bytes()
for old, new in E[N]:
    assert s.count(old) == 1, (N, s.count(old), old[:80]); assert old != new, N; s = s.replace(old, new)
p.write_bytes(s)
for f in pathlib.Path(T).rglob('*.rs'): os.utime(f)
print('planted', N)
if __name__ == '__main__' and len(sys.argv) > 3: print(sorted(E))
