SECOND READER FINDINGS, QA-AUDIT-NOTES-2 check pair (lane AUDIT-NOTES, head N = 77bac8fe342578f5c97a4aa2c2ad16d639d9a031). FINAL. Reader's clock: 13:59:45 to about 14:15 AEDT, 2026-12-12. The DRAFT files were not edited. Nothing built, run as a test, launched or sent; git read verbs, `ls`, `stat`, `df`, `sysctl` and Python over `git show` blobs only, scratch in /private/tmp/qan2-reader/.

## Written
- `2026-12-12_coagent_QA-AUDIT-NOTES-2_check_brief_FINAL.md` (from the DRAFT, repaired)
- `2026-12-12_coagent_QA-AUDIT-NOTES-2_AFTER-BLIND_FINAL.md` (from the DRAFT, repaired)
- this file

## Read whole
The brief DRAFT (304 lines), the AFTER-BLIND DRAFT (154), the drafter notes (47); `<lb>` (266); `<a1>` to `<a4>`; `<a5>` (204); `<a6>` toolchain-variable (29) and `<a6n>` outage-notice (13); `<v1>` (179); the first check's AFTER-BLIND; `<ls>` from line 683 (the ADDENDUM-5 heading) to its end (886); `git diff X N` for `src/`, `docs/`, and `git diff -U0 X T` for the two test files that hold five of the six new tests; `aun_redact_time.rs` lines 60-94 at N.
Read in part: `<qb>` (its headings and section 3 whole); the ROSTER-NOTES-2 model brief (by search only); the QA-DAEMON-LEFTOVERS-2 brief (by search only); `crates/coagent-daemon/tests/common/mod.rs` lines 20-40 and 95-180 at N; `redact.rs` lines 300-330, 560-664, 736-748 and 1060-1070 at N.

## Re-made by program (all agree with the pair unless a finding says otherwise)
- `ls-remote origin` 13:59:45-13:59:48: `audit-notes` = N, `main` = M (1d4f136d…). `cat-file -t` N, H, B, M: commit. Ancestry H N rc 0, M N rc 0, N M rc 1 (14:10).
- First-parent H..N: X 7cacbcfd (parents H, M, 10:58:16), T 94035dd5 (11:14:21), F 40d99968 (11:22:00), W = N (11:23:22).
- numstat X N (7 paths, as the pair says); X T = the three test files; T F = `redact.rs`; F N = the three words files. `M N` names = `B H` names; `H X` = `B M`; `M X` = `B H`. B H 21 paths, B M 40.
- X^{tree} d9444f0e…; F^{tree} c38cbf51…; blobs of BACKLOG/M0/AUDIT.md at X and N as named; BACKLOG lines/bytes B 2279/428997, H 2310/438415, M 2446/462494, X 2477/471912, N 2492/475055; `<a5>`'s BACKLOG formula = X's blob; N's BACKLOG = X + `<a5>`'s block (3,143 B); N's M0 = X + `<a5>`'s block; N's AUDIT.md = X's with `<a5>`'s old text (115 B) replaced once by the new (646 B).
- Tree/blob equalities M=N, X=N, H=N as the AFTER-BLIND's section 0 says (crypto, proto, cli, relay, apps differ H to N: main's).
- `fn sensitive` N:595 (H:595); `cfg!` line N:598 = H:598; `ordinary` :601; `.any(... == &lower[s..e])` N:606 (H:611); `let mut i = 0;` :615; `while` :623; `held` :626-627; SENSITIVE_NAME_PARTS :308; ORDINARY_PASS_WORDS :571; `name_parts` N:634; `env_style` N:655 (read whole: all upper/digit/underscore); `htpasswd_batch` doc :1063, fn :1069, end :1118; callers :742, :745, :798.
- plant.py SPEC by `ast` (not run): x1 N:172, x4 N:750 (new text already 1), x5 N:258, x8 session.rs:2075 (new 1), pl1 N:609 (H:600), x2 0 at N; each doubled control 2. Y-C (lines 609-615) 1, Y-A 1, Y-S 1, X-2' old 1 / new 0.
- Six labels count 1 each; named-assertion lines 726/728, 755/757, 773/775, 823/825, aun_fork 417/419, time 89/91 (ratio test :83). Added `+#[test]` 6, `+#[ignore]` 1, control 7. No added `use` line.
- 13 daemon `aw_*`/`an_*` files; daemons named `a` and `b`; socket = tools + `/tmp/m1-daemon/` + 8 hex + `/a` + `/ipc/daemon.sock`: 60 bytes with `Q/tl` (71 with the draft's 30-byte tools folder).
- `<q1>/list_h.txt` 29,860 B, 455 `: test` lines, 65 blocks. Red script row `name_pass_substring` at :278; `git` in the red script only in row strings, a comment and `--exclude .git`; env.sh line 5 comment. build.rs reads `COAGENT_AUDIT_RED` (:208, :214), prints `RED CONTROL BUILD` (:224).
- Toolchains: stable bin lacks cargo-fmt, rustfmt, cargo-clippy, clippy-driver; 1.100.0 has all; default stable. `/private/tmp`: `^qn2` 0, `^qan` 3 (control). df 13:59: /private/tmp 89 GiB, Laptop-DEV 32 GiB; load 8.44.
- `<v1>` line 1 holds U+2014 (`od -c`). Line counts `<lb>` 266, `<a5>` 204, `<v1>` 179, `<ls>` 886 (last change 13:19:00).
- UNRUN by anyone (nobody may run them here): every cargo, fmt, clippy, red-script, mutant, probe and timing literal of the brief; TP. Each cargo start line carries `RUSTUP_TOOLCHAIN=1.100.0` (or is declared the inner command of section 3's start form) and `--manifest-path` directly after the subcommand; `cargo fmt --version` / `cargo clippy --version` in TP take no manifest (version queries).

## Findings
### Blocker (1)
- B1. Brief (D): "its new side compared BYTE FOR BYTE … with the text `<a5>` D2 gives". The `-U0` hunk holds whole lines (old 771-772); its new side is 734 bytes, `<a5>`'s text 646 [RAN-2]. A correct product fails it: a false N1 at the first cell after the blind part. Changed to the whole-file replace proof (X's file with the old text replaced once = N's), with a control; the (D)/(X) table row and N1 changed to match; the AFTER-BLIND notes it.

### Major (8)
- M1. Brief RULED 3: its head stated "Friday's ruling for this re-check" (a survivor with a moving input = NO GO; none = Major), which Friday did not give; (e) also widened "the round's branch" to any property a new test names (older code). Rewritten to Friday's standing rule (answer 1): defect NO GO; re-made kill not shown NO GO; survivor on a branch the round wrote or moved (defined: the edit touches an ADDED line of `git diff -U0 X N` under src/) NO GO whatever the direction; older code Note; old (f) Major cut, old (h) folded into RULED 5. AFTER-BLIND section 8 item 1 matched.
- M2. Brief RULED 5 and the (RD) table: every N-vs-H difference was N3 whatever its direction; no rule for a product defect or for an over-mask by N itself; nowhere said where the orders name masked or readable inputs. Rewritten as RULED 5 (a)-(e) with the places: masked `<lb>`:91-121, :123-135, R2 :125/:263; readable `<lb>`:93-95, :99, :101, :104, :106, :108, :112, :119 and R2's fourteen-word parts; not defects `<a5>`:116-121 (Item D's stated shapes), `<a5>`:134-136, `<lb>`:116, :121, :137, :265, `<v1>`:78, :148. N3 and the (RD) table follow.
- M3. Leak: blind item (2)'s "(its index, its comparison, where it is reset, what it holds)" names the edit points of Y-C, Y-A, Y-Q and Y-S; item (1)'s lists ("which split kinds, which orders …, which ordinary words"; "which failure points"; "which shapes of what the window end cuts") point at Y-A, Y-C, Y-S and the AFTER-BLIND's untaken ideas. Cut to neutral words.
- M4. Brief (T) table: its first row made a pass at T `STOP Q5` (cell void, and since (T) step 1 is never cut, no verdict), resting on an expectation (T slow) measured by nobody in this pair. And one reachable result had no row (probe at N 8 or above, function body equal at B and N, T under 8). Rebuilt as three tables (T-a control at T, T-b the test at N, T-c the probe), every result one row, no STOP on the expectation; step 2 now also probes the round's own three units at N and T.
- M5. Brief (N): the address pattern `[^ ]+@[^ ]+\.[a-z]+` also hits `aun_redact_table.rs:789` (`tail.find('@').unwrap()`, code) [RAN-2: 2 hits in 336 added lines]; the table sent "any other hit" to N7: a false NO GO. Row added (a shape hit that is none of N7's kinds: listed, a Note at most); "`<a5>`'s text" now judged on the matched string; the AFTER-BLIND's expected (N) figure corrected.
- M6. The tools folder `Q/tools` was 30 characters against the rule of at most 20. `Q` is now `/private/tmp/qn2` (16), tools `Q/tl` (19), with a `printf | wc -c` check and its control in section 0; every literal changed by program (pgrep pattern `'/private/tmp/qn[2]/'`).
- M7. Hex rule: the brief said "copy each finished log as you go", yet the round's tests and the suites print `hunter2pw`, `AKIAIOSFODNN7EXAMPLE` and the B-X5 link, and the evidence folder is pushed. Added: every file scanned by the check's own program before it enters the evidence folder (pattern list, a planted control), a hit goes as `.hex` only, and the verdict quotes no such string.
- M8. Brief (S) table: no row for a red in crypto, proto, relay or cli (none builds on `coagent-audit`; their trees equal M and N [RAN-2]), for a step exit not 0 with no named failure, or for an extra name at N. Rows added (Major for the merge-in; `STOP Q8`; Note).

### Minor (10)
- m1. Blind item (5) listed nine shell-syntax kinds that mirror the AFTER-BLIND's htpasswd shapes: generalised to "at least five different kinds".
- m2. Blind item (4) "(its fixture, its count, its window arithmetic)": cut to "(its fixture or its inputs)".
- m3. (S) said "start and end by `date` in the same command line" with no `date` in it: `date` added first and last inside the `bash -c`.
- m4. "23 protected sha256 lines": they are 23 abbreviated values on the one line `<lb>`:80; reworded, with a 23-pair count.
- m5. AFTER-BLIND: the BACKLOG correction is lines 2478-2482, not 2478-2484 (2483 begins entry 2).
- m6. AFTER-BLIND: `env_style`'s unread last condition read and settled (all upper-case names before `=` never reach `sensitive`; mixed-case names do).
- m7. AFTER-BLIND section 2: the no-trial-merge now says it departs from `<a5>`:204 and is the coordinator's ruling, the merge-in being the coordinator's later addendum (answer 3).
- m8. AFTER-BLIND Y-S: anchor trap noted (the 20-space anchor also counts 1 at H, as a substring of H's 36-space line 611) and answer 6 written in.
- m9. The second NO GO: brief section 6 now says once, plainly, that it goes to the owner as a card, not to another fix order; the provenance line no longer repeats "card".
- m10. AFTER-BLIND section 8 gains Friday's answers 4 to 8 (items 7-11); `tools/tmp/` in section 6 corrected to `Q/tl/tmp/`; the times written as `14:0x` in my own additions replaced.

## Open for Friday (I could not settle these)
1. RULED 3 (e) as written grades a survivor on the round's branch NO GO even when the probe finds NO moving input and it is not shown equivalent (your answer 1 read literally). If you meant NO GO only with a moving input, (e) needs splitting (no moving input: Major).
2. RULED 5 (a)/(b) make a NEW product defect that the check finds in older code (a probe in (W), (M) or (T)) NO GO by the standing rule, apart from the listed exclusions. That reopens code the brief otherwise calls "not re-opened". Confirm, or make older-code defects a Major.
3. Table (T-a) row 2: the pre-fix code passing the round's timing test on this machine while the probe shows 8 or above at T is graded NO GO (N2, the claimed kill not shown). Confirm, or a Major.
4. The 20-character rule dropped the SHA from `Q`'s name (`/private/tmp/qn2`), against the fleet's naming habit. With 30 characters the socket would still be 71 bytes.
5. The hex scan's pattern list is mine; replace it with your push-protection list if you keep one.
6. AFTER-BLIND section 7 item 11 tells the check what the drafts got wrong. It is harmless, but cut it if you want the file lean.

## Not read
The ROSTER-NOTES-2 model brief and its AFTER-BLIND whole (searches only); the QA-DAEMON-LEFTOVERS-2 pair (searches only); `<qb>` beyond its headings and section 3; the first check's pair second-reader findings; the ROSTER-NOTES-2 verdict; `<ls>` above line 683; `<lsw>`, `<aun>` and `<e1>` beyond `plant.py`'s SPEC (no `stat` of the lane's logs re-made: the AFTER-BLIND's [ST] times are the drafter's); the lane brief's DRAFT, READ-ONCE and second-reader files; `htpasswd_batch`'s body; `aun_redact_time.rs` above line 60; the red script beyond searches.

## Counts (`wc -l -c`; tokens approximated as bytes / 4)
- check_brief_FINAL: 326 lines, 100,504 bytes, about 25,100 tokens (DRAFT 304 lines, 93,612 bytes)
- AFTER-BLIND_FINAL: 160 lines, 38,464 bytes, about 9,600 tokens (DRAFT 154 lines, 35,043 bytes)
- this file: see the reply
Tokens: the sent-time token (angle-bracketed HH:MM) once, on line 1 of each pair file; the ls-remote token (LSREMOTE-LINE between double at-signs) once, in the brief only; no other at-sign token. This file holds neither token. No pair file name holds merge, push, start, deploy, continue, resume, archive, begin or proceed. The brief names no mutant of the AFTER-BLIND and none of its moving inputs (searched; positive control: the AFTER-BLIND holds them).
