VERDICT: NO GO — head 190b740a40f5fed5a84cadeaf1ee7ae92a881c1e

Checker: seat QA-AUDIT-NOTES (Opus), 2026-12-12, 03:06–09:40 AEDT. Brief: `<bd>/2026-12-12_coagent_QA-AUDIT-NOTES_check_brief.md`. Lane: AUDIT-NOTES, branch `audit-notes`, head `H` = 190b740a40f5fed5a84cadeaf1ee7ae92a881c1e, base `B` = 82617aeec08413eade5180d3596ca2eebd44e22b (= origin main). Every figure below is from a run of mine unless marked as the lane's (SHOWN / LOOSE / UNSHOWN). Full running record: `<proj>/5_Project_History/STATUS_QA_AUDIT_NOTES.md`. Evidence: `gate_audit_notes_tests/` beside this file.

## BLUF
1. **Does the redactor now show anything the old one hid? Yes, but only of the three ruled kinds**, on 14,249 inputs of mine (test-file literals plus a generated corpus, 260 over the window): an invisible joiner/mark kept outside a mask (R1), a value after a name made of an ordinary word such as `bypass=…` or `compass: north` (R2), and a spaced `-p` value on any line without `sshpass` — so `mysql -u root -p hunter2pw`, masked by the base, shows `hunter2pw` at the head (R3, as ruled; probes #18–20, with `mariadb-dump -p` and `mysqladmin -p` the same). Nothing else: 0 unattributed, 0 shown bytes outside those kinds, 0 bytes past the window cut.
2. **What it now keeps and hides:** of 7,475 inputs whose output changed, characters newly masked 174,408 (R4 flags after quotes/brackets/non-ASCII, R5 `NAME=/…`, R6 docker/podman/helm login, netrc, SQL, htpasswd, R1 split tokens, R7 cut tokens) and newly shown 50,920 (R2 19,409, R3 31,511) plus 4,179 kept joiners; it also masks more ordinary prose than before (`the=-auth flow`, `machine learning password policy`, `TOKEN_URL=/api/v1/token`).
3. **A refused or failed first input leaves no received chain behind** (0 of 972 first-input refusals over 400 generated schedules, every refusal class), and a failed evidence/conflict write is answered with the fork and its evidence and healed when offered again; the only trace a refused event leaves is the base's diagnostic `max_offered` watermark (it changes only the NAME of a later refusal, Gap vs Reorder).
4. **Red tests:** every new test goes red on its own property under its own row: the red script run WHOLE gives 216 RED, 0 NOT-RED, GREEN 364, rc 0, and each of the lane's 14 control names, run alone, is red on its own AUN label. But five of the lane's new branches have no test that catches their removal: mutants X-1 (R1 map-back), X-2 (R2 part rule), X-4 (R5 `=/` stop), X-5 (R7 guard) and X-8 (F3 break) pass the named files AND the whole crate suite, and each changes an outcome on an input of mine. X-3, X-6, X-7, X-9, X-10 and plant PLS-1 are caught.
5. **NO GO, for three reasons; the merge itself is ready:** (N2) the new R2 name rule is quadratic: a 512 KiB name of `compass_` parts takes 1.9 s at the head against 0.04 s at the base (ratio 9.1–13.1 for 4× the input, repeated alone). (N5) The docs and BACKLOG say "the password of `htpasswd -b`" is masked, but `htpasswd -b -C 12 .htpasswd bob hunter2pw` still shows it. (N2) Mutant X-2 shows `upwards-pw` secrets the base masked, and no test catches it. The trial merge with PAIR-HARDEN conflicts only in BACKLOG.md (both sides append; a Note). The merged tree passes the audit suite (364/0/19) and the audit-host suite (72/0), the same counts as the lane alone.

## 0. Facts (section 0)
- `git ls-remote origin` at 03:06:54: `audit-notes` = H, `main` = B (no M2), `pair-harden` = P = fc59c31c648cbfaf0d3c1846ca25af8904edc860 (no P2). H, B, P, D each a commit. `merge-base B H` = B; `B..H` = 21 single-parent commits, authored 2026-12-11 23:15:46 → 2026-12-12 01:26:56 +1100.
- `<ls>`'s last lines: `HEAD 190b740a40f5fed5a84cadeaf1ee7ae92a881c1e` / `READY FOR QA AUDIT-NOTES`.
- Toolchain: `Q/tools/cargo` and `Q/tools/rustup` links; rustc 1.100.0 (0ef1bc386 2026-11-09), aarch64-apple-darwin, LLVM 23.1.5; every build `--locked --offline`, `CARGO_TARGET_DIR` explicit, each target empty at its first build and serving one tree.
- Machine: 12 CPUs; df at start 196 GiB (/private/tmp) and 14 GiB (Laptop-DEV); at end 141 GiB and 10 GiB (09:30).

## 1. Blind part and the blind list
Blind reading 03:08–03:17; list written into STATUS by 03:18:07; AFTER-BLIND, addenda and `<ls>` first opened 03:18. Blind builds of H (Q/th) and B (Q/tb) from empty: `Compiling coagent-audit v0.0.1 (…/h|b/crates/coagent-audit)`; bins 22.54 s / 9.04 s, `--no-run` 12.66 s / 11.44 s.
Blind items (BL-1 … BL-14, in STATUS) and what became of them:
| item | blind claim | result |
|---|---|---|
| BL-1 R1 | a kept invisible char between masks / at an edge; map-back offsets | per-char table and corpus: nothing shown; X-1 survives the named tests (see (M)) |
| BL-2 R2 | secret value under an on-list name; mixed names | allowed by R2 as ruled; X-2 shows `upwards-pw` secrets and no test catches it |
| BL-3 R3 | `sshpass` substring | `ssh -p 2222 h # mysqlbackup` shows 2222 (allowed R3) |
| BL-4 R4 | non-ASCII byte before a flag | NBSP/é before `--password` now masked (more) |
| BL-5 R5 | `API_KEY=/'x'`, `KEY_DIR=/etc/keys` | `API_KEY=/'hunter2pw'` still shown (both); `KEY_DIR=/…` over-masked |
| BL-6 R6 | `htpasswd -C 12`, `docker --config x login -p`, PG `E'…'`, two-line `IDENTIFIED BY` | ALL confirmed as misses at H; `-C 12` is the N5 reason |
| BL-7 R7 | windows with dropped chars before the cut | 0 bytes past the cut; X-5 survives the tests |
| BL-8 timing | R2 name scan quadratic; no unit holds a long name | **confirmed: N2** |
| BL-9 F1 | refusal classes, later refusals, resume | (SD) (4a) 0 chains left; 72 Gap/Reorder watermark differences (base design) |
| BL-10 F2/F3 | two evidences, failure at the second write | X-8 survives the tests; one-shot probe moves the evidence count |
| BL-11 tests | many rows red under one control | each lane row red on its own label ((R2)) |
| BL-12 red machinery | RED rule | 216 RED by my count |
| BL-13 my rule | per-step with my own F1 removal | PASS at H; misses X-6 that (2) and (4) catch |
| BL-14 words | sentences that could be false | htpasswd (N5); the rest confirmed (see (W)) |

## 2. The lane's record against mine
- Addenda times (stat / FRIDAY git): a1 00:15:16 / 204649e 00:15:13; a2, a3 00:33:33 / b668394 00:33:31; a4 01:47:37 / 25a62b5 01:47:09. The lane's G-2 commit e34e9b6 (00:08:53), its g2 patch and base run and the red single rows (00:09:38–00:10:35) are older than a1; the fixed-point comparisons (01:15:48, 01:16:08) are older than a4's file. Granted by RULED 2 / RULED 3 in effect; a finding against the coordinator (section 6).
- Lists: what the lane's tests hold and my blind list did not (T4 grid, T2 as a test, the joiner-anchor case, R-OUT pinning, F2 healing); what my blind list holds and the lane's tests do not (BL-1 … BL-11 shapes above). Full lists: STATUS §2c, §2d.
- Run table (each lane figure, with my fresh figure; RULED 7):
| lane figure | file / mark | mine |
|---|---|---|
| base suite 345/0/18, 46 results | LOOSE | 345/0/18, 46 (T1 at B) |
| head 364/0/19, 54; host 72/0; daemon 20/0 | SHOWN (final_head) / LOOSE (host) | 364/0/19, 54; 72/0; 20/0 |
| red WHOLE 216 RED, GREEN 364, rc 0 | SHOWN | 216 RED, 0 NOT-RED, GREEN 364, rc 0 |
| linear-time base (3,6,13), head (20,25,35)/(9,17,36) | SHOWN | B (3,6,13); H (8,16,33–34)/(9,18,36–37) |
| T3 501 per peer | LOOSE | 501 ×3, 13.27 s |
| T6 one divergence, 7 steps; T8 42 stops 0..10 | LOOSE/UNSHOWN | 7; 42, 0..10 |
| R4 grid 96/80 | UNSHOWN | 80 of 96 at B |
| T2 9,372 / 9,421 | UNSHOWN | 9,372 / 9,421 |
| redactor differential PASS, PL-1..4 FAIL | SHOWN (label "R2/R3 11986" vs `<ls>` "R1/R2/R3") | PASS; PL-1..4 FAIL (mine) |
| fixed point PASS both seeds | SHOWN, made before a4's file | PASS seed 7 (mine) |
Every LOOSE/UNSHOWN figure is confirmed by my run: Notes only (RULED 7).

## 3. Cells
### (D) Scope — NO N1
21 paths; all OWNED but `tests/fix_notes_pinned.rs`, GRANTED by G-2 in exactly RULED 2's form (two `-U0` hunks, `was:` lines = B 318–322). No forbidden path; host, roster, daemon, crypto, proto, apps, Cargo.lock, root Cargo.toml, AUDIT-HOST.md equal B=H. 23 protected files: 21 equal; gate_r3 and gate_r5 changed by their ruled hunks only. build.rs: one block, 14 names, all used. Red script: 16 rows added, valid. Cargo.toml inserts only. BACKLOG and M0 append-only (inserts only). No pub item added or lost, no unsafe, no new dependency. Controls fired.

### (S) T1 at both trees — NO N6
Every STEP exit 0 at H and at B (fmt; clippy -D warnings on the audit crate and the workspace; check; bins; audit; audit-host; daemon aw_*/an_*; list). H: audit 364 passed / 0 failed / 19 ignored (54 results), host 72/0, daemon 20/0; B: 345/0/18 (46), 72/0, 20/0. No panic. One warning (`unused workspace dependency rand_core`, root Cargo.toml, unchanged). Test list: B 435 → H 455, removed exactly the T5-renamed pin, added its new name and the 20 aun_* tests (control fired).

### (B) The new tests at the base — as expected
Every aun_ test that must fail at B fails with its AUN label (R1 ×15 labels, R2 ×3, R3, R4 ×5, R5 ×4, R6 ×9, R7 ×4, T9 ×16, R4 grid "80 of 96", F1 ×2 tests, F2, F3 ×3 paths); T2, T4, T6, T8, R-OUT pass at B. No failure without a label.

### (R1) Red script WHOLE in Q/c — NO N4
216 RED (214 cfg + 2 mutants; rows counted by program 216 at H, 200 at B), 0 NOT-RED, "GREEN: 364 tests ok", rc 0; every row built Q/c; Cargo.lock sha256 unchanged (cd92a00c…).
### (R2) Each lane red name by hand — NO N4
14 names, one command each over all its files: each red on its own named tests and labels (AUN-R1 … AUN-F3); green control on the same 5 files 27/0.

### (T) Timing — N2 (R2 name scan)
gate_attacks bound (B,H ×3 alternating), aun_redact_time (H, B ×3), my 43 units (64–512 KiB, best of 3): every ratio below 8 (worst H 4.52 in µs; the lane's test reports 7.0 at H only because of 1 ms rounding). T3 at H: ok, 501 per peer. **BL-8: a name of ordinary parts before `=`** — H 0.056 / 0.154 / 0.517 / 1.930 s at 64/128/256/512 KiB (ratios 9.18, 12.57), B 0.017 / 0.020 / 0.029 / 0.042 s (1.70, 2.06); `bypass-` and `compass_pw_` the same; repeated alone 9.06, 9.28 vs 1.63, 1.67. **N2.** Note: at equal size the head is 1.4–5.2× slower than the base (median 2.7×), within the bound.

### (RD) Redactor differential — PASS at H; all four plants caught
My harness (Q/harness/qan_rd.rs, byte-identical in Q/rdb, Q/rdh), my corpus (5,010 literals from the crate's test files, 3,039 unique, + generated seed 101: 14,249 inputs, 260 over 65,536 bytes) and my classifier from `<lb>` Part R. My comparer needed eight corrections of its own (speed, alignment, the R4 blank set, R2/R3-inside invisible chars; each listed in STATUS with its control re-run); none changed a verdict on the lane. **H vs B: COMPARISON PASS** — counts in BLUF 2. Plants vs B: PL-1 FAIL (KEEP-MORE not allowed 26), PL-2 FAIL (UNALIGNED 406: removed chars re-emitted after a mask), PL-3 FAIL (R7past 44), PL-4 FAIL (KEEP-MORE not allowed 4,946; on `x\u{2066}AKIAIOSFODNN7EXAMPLE`, corpus input #1245: B `x\u{2066}[REDACTED]`, plant `xAKIAIOSFODNN7EXAMPLE` (the key shown), H `x[REDACTED]`).
**The brief's literal R7 property** ("the head's preview is a prefix of its redaction of the whole window") fails on 38 of 260 over-window inputs — every one is the lane's stated "no separator: the preview is `[REDACTED]`", which shows nothing; 0 bytes at or after the cut reach any preview. Graded as a coordinator finding (section 6), not N2.
Per-character table (RULED 5): U+00AD, U+180E, U+200B, U+202A–202E, U+2060–2064, U+FEFF dropped at both; U+200C–200F dropped → **kept**; U+FE00–FE0F, U+034F kept at both; U+E0000–E007F, U+2066–2069, U+E0100–E01EF, U+115F, U+1160, U+3164, U+FFA0 **kept → dropped** outside a mask; inside a token every one of these 393 characters let B show the token's first 14 characters and is inside the mask at H.
Probes beyond the stated shapes (misses at both, unless said): `htpasswd -b -C 12 …`, `htpasswd -bB -C 12 …` (H masks the user and shows the password), `htpasswd -b … 'hunter 2pw'` (H shows `2pw'`), `PASSWORD 'hunter''2pw'` (H shows `2pw`), `API_KEY=/'hunter2pw'`, `docker --config /c login -p`, `DOCKER LOGIN -P`, `nerdctl login -p`, PG `PASSWORD E'…'`, two-line `IDENTIFIED\nBY`, `SET PASSWORD FOR bob = '…'`, `x⁦Bearer …⁦w` (last char shown at both); over-masking of prose at H: `the default password is hunter2pw` → `the default password [REDACTED] hunter2pw`; `run htpasswd -b with care in prod` → `…care [REDACTED] prod`.

### (SD) Session differential — PASS (ADDENDUM-4 procedure), controls fire
My harness (Q/harness/qan_sd.rs, byte-identical in Q/sdb, Q/sdh), seed 7 × 400 schedules (5,600 steps), failing store on command, every F1 refusal class generated. (2) strict: fixed point after 10 passes, 868 removed (15.5%); kept steps EQUAL 4,718, F2 9, F3 5; Rule A 0, unattributed 0, Rule B 0, Rule C 0/0, point 6 0 → PASS. Controls: Rule B plant, removed-step state, removed-step answer, kept-step answer, join plant — each fired. (1) my rule: PASS. (4)(a) head-only property: 0 of 972 first-input refusals leave a chain → PASS. (4)(b) (attack): 72 later Gap/Reorder differences, all the base's `max_offered` watermark (received.rs:19–21, unchanged). (5): PLS-1, X-6, X-7 each FAIL (2); (4)(a) catches X-6 (47 chains left); (1) misses X-6. Cuts taken: (3) the compounding set; X-8–X-10's runs.

### (M) Mutants
| mutant | clause | named files | other runs | grade |
|---|---|---|---|---|
| X-1 | R1 map-back join | survive | `x⁦Bearer t⁦AKIAIOSFODNN7EXAMPLE`: H one mask, X-1 two; whole suite survives: whole crate suite exit 0, 55 results, 366 passed / 0 failed / 19 ignored (364 + my harness 2), 1115 s | N2 in kind (R1 map-back branch unguarded, outcome moved; no byte shown); beyond the cap of 2, not counted |
| X-2 | R2 part rule | survive | corpus input #6423 `{"upwards-pw": "8080:80", …}`: B and H `"upwards-pw": "[REDACTED]"`, X-2 `"upwards-pw": "8080:80"`; seed 101 FAIL 4,727; whole suite survives: whole crate suite exit 0, 55 results, 366 passed / 0 failed / 19 ignored (364 + my harness 2), 1172 s | **N2 (counted)**: shows bytes the base masked |
| X-3 | R4 flag start | killed: aun_r4_wrapped_flags_grid "AUN-R4: secret shown: wrapped flag" | — | none |
| X-4 | R5 `=/` stop | survive | `API_KEY=/a:password: hunter2pw` → `API_KEY=[REDACTED] hunter2pw` (B, H mask it); whole suite survives: whole crate suite exit 0, 55 results, 366 passed / 0 failed / 19 ignored (364 + my harness 2), 1113 s | N2 in kind (shows a byte the base masked); beyond the cap |
| X-5 | R7 whole-window guard | survive | window end inside `https://bob;x:hunter2pw@…`: preview `https://bob;` (B masks the user-info, H shows `https://`); whole suite survives: whole crate suite exit 0, 55 results, 366 passed / 0 failed / 19 ignored (364 + my harness 2), 1102 s | N2 in kind (preview shows user-info the base masked); beyond the cap |
| X-6 | F1 removal (receive_head) | killed: aun_refused_input_leaves_no_received_chain (AUN-F1) | (SD) (2),(4a) FAIL | none |
| X-7 | F2 slot | killed: aun_fork_store_error_answered (AUN-F2 conflict slot after offer 0) | (SD) (2) FAIL | none |
| X-8 | F3 break | survive | one-shot failing store: H keeps the k−1 evidences written before the failure, X-8 keeps 3 whatever fails; whole suite survives: whole crate suite exit 0, 56 results, 366 passed / 0 failed / 19 ignored (364 + my harness 2), 1119 s | N2 in kind (F3 branch unguarded, outcome moved: stores more); beyond the cap |
| X-9 | F3 cross-check refuse | killed: aun_evidence_store_error_answered (AUN-F3 slot write) | — | none |
| X-10 | F3 receive_head keep_evidence | killed: aun_evidence_store_error_answered (AUN-F3 receive_head) | — | none |
| PLS-1 | F1 takes a held chain | killed by a5, aun_fork, gate_r5 | (SD) (2),(1) FAIL, (4a) PASS | (plant) |

### (W) Words
Added sentences of docs/AUDIT.md, BACKLOG and M0-OUTCOMES checked against runs:
| sentence | run | result |
|---|---|---|
| F1: "no received chain is left in memory" after a refused/failed first event or checkpoint | (SD) (4a), aun_chain at H | confirmed |
| F2/F3: answered `Fork` with evidence, nothing stored; healed when offered again; cross-check keeps evidence written before the failed write, not the record | aun_fork at H; X-7/X-9/X-10 killed; X-8 probe | confirmed |
| R1 sets and what is kept outside a mask | per-character table | confirmed |
| R2 fourteen words; "in any other word it still does" | probes | confirmed |
| R3 sshpass only; glued `-p` masked | probes | confirmed |
| R4 any non-word byte; quoted-flag value stated | probes, wrapped grid | confirmed |
| R5 `NAME=/value` masked when secret-sounding; over-masks stated | probes | confirmed (`API_KEY=/'x'` edge shown, Minor) |
| R6 docker/podman/helm, netrc, SQL | probes | confirmed for the stated shapes |
| **R6 "the password of `htpasswd -b` and `-nb`"** (AUDIT.md +773; BACKLOG R6 entry) | probes #49–51 (recorded outputs) | **false on `-C 12` forms and a quoted password with a space: N5** |
| R7 "a token or an address cut by the window end is not shown" | corpus, 260 over-window | confirmed |
| "2 of 18" misses; "96 cases, 80 shown before"; 9,372/9,421; 501; T6 7 steps; T8 42 stops | (B), (S), (T) | confirmed |

### (N) Names — NO N7
4,941 added lines and 175 commit-message lines scanned with needles given on the command line only; 241 hits, every one an ordinary word, a crate name or the attribution line; id shapes are gate samples or a sequential literal; both controls fired.

### (G) Merge readiness
Main at section 0 = `B`, so main-plus-lane = `H`'s tree exactly (T1 at H stands for it). `merge-base --is-ancestor P B`: false → main-plus-P-plus-lane owed. In Q/mg (`git init`, 0 remotes): B (0cde8f1, tree cd704273… = B's real tree), branch p (59b9afd, tree 73cbfea1… = P's real tree), branch h (6a2a81b, tree e9ae3a05… = H's real tree): tree proof holds. `git merge p` on hp: files changed by both sides: `BACKLOG.md` only — P one hunk `@@ -2279,0 +2280,9 @@` at the end, H 24 hunks (31 lines) one also at the end → one end-of-file conflict, resolved by program P's 9-line block first (merged lines 2306–2314) then H's; merged file = B, = P and = H each with inserts only (2,319 = 2,279 + 9 + 31). Merge b68b78d, tree aa3c07f41543a3cfc9b294e4814926ff74bb9533 (Q/mgp).
| run (Q/mgp, target Q/tmgp empty) | time | result |
|---|---|---|
| `cargo build --bins` | 08:55:12–08:55:23 | exit 0 |
| `cargo test -p coagent-audit -p coagent-audit-host --no-fail-fast` | 08:55:23–09:24:59 (1,776 s) | exit 0; coagent-audit 54 results 364 passed / 0 failed / 19 ignored; coagent-audit-host 11 results 72 / 0 / 0; 0 panics; one warning (`unused workspace dependency rand_core`, as at B and H) |
No red in either tree → nothing graded. The BACKLOG conflict: a Note for the merge-in addendum. Daemon tests on the merged tree: CUT (RULED 1, last in the cut order).

## 4. The AFTER-BLIND points, judged
- 0.1 (the strict comparison rewritten four times, the passing form ruled after the lane ran it): the ADDENDUM-4 procedure, made again by me with my own seed, harness and program, PASSES at H and its five controls fire; it catches PLS-1, X-6, X-7. The order of events stands as a coordinator finding.
- 0.2 (new branches with no red test): confirmed — X-1, X-2, X-4, X-5, X-8 survive the named files; X-3, X-6, X-7, X-9, X-10 are killed.
- 0.3 (R1 drops characters the base kept): confirmed — 376 characters (U+E0000–E007F, U+2066–2069, U+E0100–E01EF, U+115F, U+1160, U+3164, U+FFA0) kept at B outside a mask are dropped at H; accepted under RULED 5. I did not measure separately how often these characters occur in ordinary text.
- Section 6 items 1–11: 1–4 confirmed as history (the procedure that grades is sound); 5 (PL-1 wording) confirmed; 6 (FR-3 (b) misdescribes the base) confirmed by the per-character table; 7 (G-1's `Receive(_)`) confirmed, a Note — `aun_fork.rs` does pin `Fork` with its evidence (X-9, X-10 killed there); 8 confirmed; 9 confirmed (section 2); 10 not weighed (disk stayed above floors); 11 true by construction.
- Weigh (a)–(i): (a) no promise break at H; PL-1..4 caught; X-2, X-4, X-5 show bytes the base masked — test gaps; (b) BLUF 2; (c) per-character table; (d) F1–F3 hold, X-8's branch unguarded; (e) (SD) section; (f) 216 RED + 14 names by hand; (g) (W); (h) section 2; (i) (G).

## 5. Findings against the lane
NO GO reasons:
1. **N2 (timing), R2 `sensitive`** (redact.rs:604–611): quadratic in the parts of a name; ratio 9–13 for 4× input, repeated alone, B < 2.2.
2. **N5, R6 htpasswd sentence** (docs/AUDIT.md +773 "the password of `htpasswd -b` and `-nb`"; BACKLOG R6 resolution): `htpasswd -b -C 12 .htpasswd bob hunter2pw` → `htpasswd -b -C 12 .htpasswd [REDACTED] hunter2pw`; `htpasswd -bB -C 12 …` the same; `htpasswd -b .htpasswd bob 'hunter 2pw'` → `[REDACTED] 2pw'`. The code follows `<lb>` R6(d) ("the third non-flag token"); the words claim more.
3. **N2 (mutant), X-2: R2's part rule unguarded** (redact.rs:607–609 `s <= at && at + p.len() <= e` removed): passes the named files and the whole crate suite; shows bytes the base masked: corpus input #6423 `{"upwards-pw": "8080:80", "pass_id": "alpha", "compasses_id": "appdb"}` → B and H `{"upwards-pw": "[REDACTED]", …}`, X-2 `{"upwards-pw": "8080:80", …}`; seed-101 corpus vs B: 4,727 KEEP-MORE not allowed. Fix: a row in `aun_r2_ordinary_words` (or the redaction table) with an ordinary word joined to a secret part (`upwards-pw`) that must be masked.
Further mutant survivors of the same kind (section 5 caps N2 at two reasons; written, not counted — each is still a test gap to close):
- X-1, R1 map-back join (redact.rs:172): `x\u{2066}Bearer t\u{2066}AKIAIOSFODNN7EXAMPLE` → H `xBearer [REDACTED]`, X-1 `xBearer [REDACTED][REDACTED]` (no byte shown). Fix: a row pinning one mask across a narrow-only split.
- X-4, R5 `=/` stop (redact.rs:735): `API_KEY=/a:password: hunter2pw` → B `…password: [REDACTED]`, H `API_KEY=[REDACTED] [REDACTED]`, X-4 `API_KEY=[REDACTED] hunter2pw`. Fix: a row with a `name:` inside an `=/` value.
- X-5, R7 guard (redact.rs:258): a window end inside `https://bob;x:hunter2pw@example.com/p` → preview B `https://[REDACTED]@…`, H `https://`, X-5 `https://bob;`. Fix: a preview row whose window ends inside URL user-info.
- X-8, F3 break (session.rs:2076): a store whose k-th put fails once → H keeps the k−1 evidences written before the failure, X-8 keeps 3 whatever put fails (stores more than F3 says). Fix: an `aun_evidence` case with a one-shot failing store at the 2nd evidence write, asserting the stored count.
**Reproductions** (one command each; `qan_rd.rs`, `qan_x8.rs` and the `[[test]]` stanzas are in the evidence folder; put them in a copy of `H`'s tree, plus the mutant's one edit where a mutant is named, `CARGO_TARGET_DIR` set):
- R2 timing: `for k in 8192 32768; do /usr/bin/python3 -c "print(('compass_'*$k+'=hunter2pw').encode().hex())" > i.hex; /usr/bin/time -p env QAN_RD_IN=i.hex QAN_RD_OUT=o.tsv cargo test --release -p coagent-audit --test qan_rd -- --exact qan_rd_run 2>&1 | grep real; done` (64 KiB, then 256 KiB: H about ×9, B about ×1.7).
- htpasswd: `/usr/bin/python3 -c "print('htpasswd -b -C 12 .htpasswd bob hunter2pw'.encode().hex())" > i.hex && QAN_RD_IN=i.hex QAN_RD_OUT=o.tsv cargo test -p coagent-audit --test qan_rd -- --exact qan_rd_run && cut -f1 o.tsv | xxd -r -p` → `htpasswd -b -C 12 .htpasswd [REDACTED] hunter2pw`.
- X-2, X-1, X-4, X-5: the same command with the input named above, in the mutant's tree.
- X-8: `cargo test -p coagent-audit --test qan_x8 -- --nocapture` in H's tree and in X-8's: with put 1, 2, 3 or 4 failing once, H stores 0 / 1 / 2 / 3 evidence records and X-8 stores 3 / 3 / 3 / 3 (`logs/x8probe.log`, re-run 09:33).
Majors / Minors / Notes:
- Minor: `PASSWORD 'hunter''2pw'` shows `2pw`; `API_KEY=/'hunter2pw'` shown; `the default password is hunter2pw` masks `is` and shows the next word (R6 netrc on prose).
- Note: the lane's `aun_redaction_time_scales_linearly_on_the_new_rules` measures in whole ms, so `a\u{200D}` reads 1 → 7 ms (7.0, near the bound) while µs gives 4.x; no long-name unit.
- Note: the head's redaction is 1.4–5.2× slower than the base at equal size (median 2.7×).
- Note: `<ls>`'s differential label "(R1 kept-invisible / R2 / R3) 11,986" vs its file's "(R2/R3) 11986".
- Notes (RULED 7): T3 501, T6/T8, R4 96/80, T2 9,372, host 72/0, base suite — LOOSE/UNSHOWN in `<ls>`, each confirmed by my runs.

## 6. Findings against the coordinator (apart)
1. `<lb>:80`: five of 23 abbreviated sha256 values have wrong tails (gate.rs, gate_return_r2.rs, qa_seal.rs, redaction.rs, determinism.rs; heads right; files equal at D, B, H).
2. The check brief's (RD) property "is a prefix of what the head's redaction of the whole window shows" contradicts `<lb>` R7's "none: the preview is `[REDACTED]`" on 38 of my 260 over-window inputs (nothing shown in any).
3. FR-3 (b)'s words ("keep dropping the rest") name 376 characters the base kept (AFTER-BLIND RULED 5, confirmed).
4. `<lb>` R6(d)'s "third non-flag token" is what leaves `-C 12` forms shown; the lane's words then overclaimed.
5. `<lb>`'s Part T named no long-name timing unit for R2's new part rule.
6. G-1's assertion accepts any `Receive` error: Note; `aun_fork.rs` pins `Fork` with its evidence.
7. PL-1's wording and the four rewrites of the session rule, and the order of a1/a4 against the lane's runs (section 2).

## 7. Merge readiness
Mechanically ready: the trial merge with PAIR-HARDEN conflicts only in BACKLOG.md (append on both sides; P's block first), and the merged tree passes the audit and audit-host suites with the lane's own counts. Not ready on content: NO GO for the three reasons in section 5. The merge-in addendum must re-run, on main as it then is: T1 (fmt, clippy -D warnings, workspace check, bins, the audit, audit-host and daemon aw_*/an_* suites), the red script WHOLE, and the BACKLOG resolution check (inserts only on each side).

## For the owner, in plain words
The new redactor does what the lane says for nearly everything: it stops hiding ordinary words like "compass" and Persian or emoji text, it catches secrets it used to miss inside quotes, after `API_KEY=/`, in docker/netrc/SQL/htpasswd lines and when invisible characters split them, and the preview of a very long text no longer shows half a token. Session handling is now tidy: a refused first message leaves nothing behind, and a failed write of fork evidence still tells you about the fork. It is not ready to merge yet because (1) a crafted very long variable name made of words like "compass" makes the redactor slow down sharply (seconds for half a megabyte, growing with the square of the size), (2) the documentation says every `htpasswd -b` password is hidden, but the common form with `-C 12` still shows it, and (3) five of the new safety branches can be quietly broken without any test noticing — one of them (X-2) would show secrets the old version hid. Each is a small fix.

## What was NOT checked
(SD) (3) the compounding set; (RD) second seed; X-8–X-10's (SD) runs (cut order); (G)'s daemon tests on the merged tree (cut, RULED 1); the lane's harness and comparer sources (not read); `redact.rs` rules unchanged since the base (email, URL) beyond probes; any Windows build; the real desktop app.

## NO GO: closed fix list
1. R2 `sensitive`: find each `pass`/`pw` match's part in O(1) amortised (walk parts forward with the matches, or binary search); add a unit `compass_`×k`=x` (and `bypass-`×k) to `aun_redact_time`. Re-run: (T), the red script WHOLE.
2. docs/AUDIT.md +773 and the BACKLOG R6 resolution: say the shape as built ("the third value after the flags; a flag that takes a value, such as `-C 12`, or a quoted password with a space, is not handled: stated") — or make the code skip a flag's value and take a quoted password whole, with rows in `aun_r6_four_narrow_shapes`. Re-run: (W), and (RD) if the code changes.
3. Tests that kill X-1, X-2, X-4, X-5 and X-8, each red on its own AUN label with a red-control row: (X-2) an ordinary word joined to a secret part, masked; (X-1) one mask across a narrow-only split; (X-4) `name:` inside an `=/` value; (X-5) a preview whose window ends inside URL user-info; (X-8) a one-shot failing store at the 2nd evidence write, stored count asserted. Re-run: (M) X-1 … X-10 against the named files and the whole suite.
After the fixes: (S) T1, (R1) WHOLE, (RD) seed 101 with PL-1..4 and the mutants named, (T).

## Size and restart
`du -sh Q` = 11G (09:30; harness outputs, targets and trees). After a restart nothing of mine needs a re-run for this verdict; Q (/private/tmp) may be cleared by the system and holds outputs over 5 MB (their sha256 and size are in the evidence folder).
