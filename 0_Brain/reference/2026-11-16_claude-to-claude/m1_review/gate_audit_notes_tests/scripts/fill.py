import sys
F='/private/tmp/qan-190b740/verdict_draft.md'
t=open(F,encoding='utf-8').read()
S='survives: whole crate suite exit 0, 55 results, 366 passed / 0 failed / 19 ignored (364 + my harness 2), {s} s'
R={
'@@X1@@': S.format(s=1115), '@@X1G@@':'N2 in kind (R1 map-back branch unguarded, outcome moved; no byte shown); beyond the cap of 2, not counted',
'@@X2@@': S.format(s=1172), '@@X2G@@':'**N2 (counted)**: shows bytes the base masked',
'@@X4@@': S.format(s=1113), '@@X4G@@':'N2 in kind (shows a byte the base masked); beyond the cap',
'@@X5@@': S.format(s=1102), '@@X5G@@':'N2 in kind (preview shows user-info the base masked); beyond the cap',
'@@X8@@': S.format(s=1119).replace('55 results','56 results'), '@@X8G@@':'N2 in kind (F3 branch unguarded, outcome moved: stores more); beyond the cap',
'@@MUT_BLUF@@':'five of the lane\'s new branches have no test that catches their removal: mutants X-1 (R1 map-back), X-2 (R2 part rule), X-4 (R5 `=/` stop), X-5 (R7 guard) and X-8 (F3 break) pass the named files AND the whole crate suite, and each changes an outcome on an input of mine. X-3, X-6, X-7, X-9, X-10 and plant PLS-1 are caught.',
'@@G_BLUF@@':'The trial merge with PAIR-HARDEN conflicts only in BACKLOG.md (both sides append; a Note). The merged tree passes the audit suite (364/0/19) and the audit-host suite (72/0), the same counts as the lane alone.',
'@@G@@':'''Main at section 0 = `B`, so main-plus-lane = `H`'s tree exactly (T1 at H stands for it). `merge-base --is-ancestor P B`: false → main-plus-P-plus-lane owed. In Q/mg (`git init`, 0 remotes): B (0cde8f1, tree cd704273… = B's real tree), branch p (59b9afd, tree 73cbfea1… = P's real tree), branch h (6a2a81b, tree e9ae3a05… = H's real tree): tree proof holds. `git merge p` on hp: files changed by both sides: `BACKLOG.md` only — P one hunk `@@ -2279,0 +2280,9 @@` at the end, H 24 hunks (31 lines) one also at the end → one end-of-file conflict, resolved by program P's 9-line block first (merged lines 2306–2314) then H's; merged file = B, = P and = H each with inserts only (2,319 = 2,279 + 9 + 31). Merge b68b78d, tree aa3c07f41543a3cfc9b294e4814926ff74bb9533 (Q/mgp).
| run (Q/mgp, target Q/tmgp empty) | time | result |
|---|---|---|
| `cargo build --bins` | 08:55:12–08:55:23 | exit 0 |
| `cargo test -p coagent-audit -p coagent-audit-host --no-fail-fast` | 08:55:23–09:24:59 (1,776 s) | exit 0; coagent-audit 54 results 364 passed / 0 failed / 19 ignored; coagent-audit-host 11 results 72 / 0 / 0; 0 panics; one warning (`unused workspace dependency rand_core`, as at B and H) |
No red in either tree → nothing graded. The BACKLOG conflict: a Note for the merge-in addendum. Daemon tests on the merged tree: CUT (RULED 1, last in the cut order).''',
'@@MUT_REASONS@@':'''3. **N2 (mutant), X-2: R2's part rule unguarded** (redact.rs:607–609 `s <= at && at + p.len() <= e` removed): passes the named files and the whole crate suite; shows bytes the base masked: `{"upwards-pw": "8080:80"}` → B and H `{"upwards-pw": "[REDACTED]"}`, X-2 `{"upwards-pw": "8080:80"}`; seed-101 corpus vs B: 4,727 KEEP-MORE not allowed. Fix: a row in `aun_r2_ordinary_words` (or the redaction table) with an ordinary word joined to a secret part (`upwards-pw`, `compass.passage-pw`) that must be masked.
Further mutant survivors of the same kind (section 5 caps N2 at two reasons; written, not counted — each is still a test gap to close):
- X-1, R1 map-back join (redact.rs:172): `x\\u{2066}Bearer t\\u{2066}AKIAIOSFODNN7EXAMPLE` → H `xBearer [REDACTED]`, X-1 `xBearer [REDACTED][REDACTED]` (no byte shown). Fix: a row pinning one mask across a narrow-only split.
- X-4, R5 `=/` stop (redact.rs:735): `API_KEY=/a:password: hunter2pw` → B `…password: [REDACTED]`, H `API_KEY=[REDACTED] [REDACTED]`, X-4 `API_KEY=[REDACTED] hunter2pw`. Fix: a row with a `name:` inside an `=/` value.
- X-5, R7 guard (redact.rs:258): a window end inside `https://bob;x:hunter2pw@example.com/p` → preview B `https://[REDACTED]@…`, H `https://`, X-5 `https://bob;`. Fix: a preview row whose window ends inside URL user-info.
- X-8, F3 break (session.rs:2076): a store whose k-th put fails once → H keeps the k−1 evidences written before the failure, X-8 keeps 3 whatever put fails (stores more than F3 says). Fix: an `aun_evidence` case with a one-shot failing store at the 2nd evidence write, asserting the stored count.''',
'@@MERGE@@':'''Mechanically ready: the trial merge with PAIR-HARDEN conflicts only in BACKLOG.md (append on both sides; P's block first), and the merged tree passes the audit and audit-host suites with the lane's own counts. Not ready on content: NO GO for the three reasons in section 5. The merge-in addendum must re-run, on main as it then is: T1 (fmt, clippy -D warnings, workspace check, bins, the audit, audit-host and daemon aw_*/an_* suites), the red script WHOLE, and the BACKLOG resolution check (inserts only on each side).''',
'@@OWNER3@@':'five of the new safety branches can be quietly broken without any test noticing — one of them (X-2) would show secrets the old version hid.',
'@@NOTG@@':'(cut, RULED 1)',
'@@MUT_FIX@@':'''3. Tests that kill X-1, X-2, X-4, X-5 and X-8, each red on its own AUN label with a red-control row: (X-2) an ordinary word joined to a secret part, masked; (X-1) one mask across a narrow-only split; (X-4) `name:` inside an `=/` value; (X-5) a preview whose window ends inside URL user-info; (X-8) a one-shot failing store at the 2nd evidence write, stored count asserted. Re-run: (M) X-1 … X-10 against the named files and the whole suite.''',
'@@END@@':'09:4x',
}
for k,v in R.items():
    assert t.count(k)==1,k; t=t.replace(k,v)
open(F,'w',encoding='utf-8').write(t)
print('left', sorted(set(__import__('re').findall(r'@@[A-Z0-9_]*@@',t))))
