# QA-ROSTER-NOTES-3: second reader's findings (DONE, 15:10 AEDT)

Second reader for Friday, 2026-12-12, resuming after the first second reader was cut (it had made the FINALs by `cp` at 14:44:35 and edited them up to 14:54:57; its findings file was a 437-byte head). This reader: `diff` of each DRAFT against its FINAL; both FINALs read whole; the drafter's notes whole; the daily note lines 138 and 145 (by `awk 'NR==…'`); `issue_pair.py` whole; read-only git on `<repo>` (show, diff, log, rev-parse, rev-list, merge-base, cat-file, ls-tree, grep, one `ls-remote`); the lane worktree only by `rev-parse HEAD`. Built nothing, ran no cargo, sent nothing. Wrote only the two FINALs, this file, and `rn3r_*` scripts and outputs in `/private/tmp/claude-501/s/418556398291/scratchpad/`.

Files now: brief FINAL **305 lines, 76 500 bytes**; AFTER-BLIND FINAL **149 lines, 33 701 bytes** (counted by Python on `\n`).

## Counts
Blockers 0. Majors 6 (all repaired in the FINALs). Minors 7 (all repaired). Questions 4 (Q-A to Q-D), each with the recommended answer already in the FINAL.

## 1. What the cut reader changed (DRAFT -> FINAL), judged
Brief:
| # | FINAL line | change | judgement |
|---|---|---|---|
| 1 | 5 | `M` redefined as the lane's base (not today's `main`); `MI` (filled at issue); `AN` read by the check; `AN3` SHA removed | right (answer 5; main moved) |
| 2 | 7 | `AN3` dropped from `cat-file`; re-made 14:47:52; main moved at 14:48:48 is not a STOP | right; re-made again by me (section 4) |
| 3 | 10 | NO GO reasons written `(N1)`…; `N3` alone is the commit | right |
| 4 | 21 | "NOT a ground" now yields to RULED 2's first rows for a probe showing `N3` wrong | right (line 138 ruling 2) |
| 5 | 25 | evidence-path counts re-made 14:47:59 (0, control 6) | right; re-made 15:05:43: 0, control 6 |
| 6 | 27 | the facts table read once over all facts, STOP rows above | right |
| 7 | 44 | the `M2`/`AN4`/cat-file rows folded into the last row | right (one sentence a cell) |
| 8 | 47 | MAY read adds the `main` SHA | right |
| 9 | 51 | blind item (1) input list re-worded ("what stands between them", "the record's contents at each removal") | right; generic input dimensions, no answer |
| 10 | 64 | `Q/tl` given its reason (socket paths) and the counts re-made | right (5 files then; 6 now with this file, all this pair's) |
| 11 | 65, 70 | tree and target names for (G) tree A | right |
| 12 | 110-111 | (D): `M N3` list row added to N1; a "any other figure" Minor row | right |
| 13 | 115 | named mutants run outside the check's own cap | right (answer 3) |
| 14 | 136, 142 | (S) read per command; fmt/clippy green alone is a Note | right (a reachable result had no sentence) |
| 15 | 148 | the RED rule pointed at script lines 190-193 | right (re-read: 190 runs, 192-193 the four conditions) |
| 16 | 178-185 | (G) 2 rewritten as a trial join with `main`; (i)-(iii); tree B on its own branch `b` | right but HALF-MADE: `Q/sr` was made only in step 3 (cut second); tree-proof STOP and (iii) had no grade; finished by me (Minors 2-4, 6) |
| 17 | 188-197 | (G) grade table | right but HALF-MADE: no row for the tree-proof `STOP Q1` or for (iii); finished (Major 3, Minor 4) |
| 18 | 221-228 | grade rule as a first-match table | right but HALF-MADE: "Note against the expectation" (RULED 2) collided with its first row; finished (Minor 1) |
| 19 | 245 | cut order adds tree A (ii) | right |
| 20 | 249 (now 251) | RULED 2 row 1: refusal under any error; chain after removal is the stated limit | right but HALF-MADE: the stated-limit case then fell to row 2 (a Major); finished (Major 4) |
| 21 | 253-261 | QM list mismatch a Note; EQUIVALENT row added | right |
| 22 | 262-300 | RULED 3, 4, 5, 6 as tables; CONTRADICTED program step: own run stands | right |
| 23 | 302 | RULED 7: tree A a trial join for a moved `main` | right |

AFTER-BLIND:
| # | FINAL line | change | judgement |
|---|---|---|---|
| 1 | 3 | `[R2]` mark; `AN3`, `MG0` defined | HALF-MADE: said "outputs in its findings file", which held none; repaired (Major 6) |
| 2 | 12 | "Tree A inputs" | right; every figure re-made by me and held; I added the rc pair, the lock and the socket arithmetic |
| 3 | 33 | `<a3>` item 4: tree A is a trial join | right |
| 4 | 63 | 3b: UNRUN REASONING, outside the cap | right |
| 5 | 113 | expected-figures row for tree A | right |
| 6 | 132-136 | section 8 items 3, 5, 6, 7 carry Friday's answers | right |

## 2. Friday's answers, by number
Line 145 (to this pair's drafter):
| # | answer | status | FINAL line |
|---|---|---|---|
| 1 | CONTRADICTED run is a Major, the check's run replaces it | applied | brief 209 (N8 not used), 296; AB 132 |
| 2 | X-9/Y-L killed by `rn_h` not `rn_k` is NO GO (N2) | applied | brief 256-257 (RULED 2 X-9/Y-L rows); AB 30, 135 |
| 3 | A-I, A-J, A-K stay, outside the cap | applied | brief 115, 245 (never cut); AB 63, 135 |
| 4 | tools folder as written | applied | brief 9, 64 (`/private/tmp/r3qa/tl`, 20 characters) |
| 5 | `audit-notes` SHA cut or read by the check; issue asserts lane ref and main only | applied | brief 5, 28, 177 (no `audit-notes` SHA in the brief: `77bac8fe` count 0); `issue_pair.py`:13 reads two refs |
| 6 | (E) LOOSE as written | applied | brief 173 |
| 7 | keep "one more fix round" | applied | brief 230; AB 134 |
Line 138 (Friday's rulings on QA-AUDIT-NOTES-2's six points; carried here as standing grades, see Q-D):
| # | ruling | status here | FINAL line |
|---|---|---|---|
| 1 | survivor on a round-written line, not shown equivalent, is NO GO | applied | brief 261-262 |
| 2 | older-code product defect: Major + BACKLOG + owner line unless the orders name the input | applied | brief 21, 249-253; AB 131 |
| 3 | T-a NO GO | not applicable (AUDIT-NOTES test) | - |
| 4-6 | accepted / pattern list / item 11 | not applicable (AUDIT-NOTES items) | - |

## 3. Findings
### Majors (all repaired)
1. **Line 1 of both files** did not say "laptop coordinator" or name the reply address. Brief 1 and AB 1, old `From Friday, 2026-12-12, sent \`<HH:MM>\` AEDT.` -> new `From Friday (laptop coordinator; replies and wraps to \`friday-laptop-agent@agentmail.to\`), 2026-12-12, sent \`<HH:MM>\` AEDT.` (AB likewise inside its parenthesis). The token stays on line 1, count 1.
2. **The third NO GO** said the owner part IS the card but not that the check stops and sends nothing. Brief 3, added: "You write the verdict and stop there: you send nothing to the owner (no mail, no message, no card of your own); the coordinator takes the card from your verdict file."
3. **Verdict table against (G)** (reachable contradiction): a (G) tree not built (`ls-remote` failing twice, `cat-file` not commit, the tree-proof `STOP Q1` for (G) alone) is "a cell RULED 1 never cuts ... not run" -> no verdict, while (G)'s own table says "no finding". Brief 217, old `| a cell that RULED 1 never cuts is VOID or not run |` -> new `| a cell or step that RULED 1 never cuts is VOID or not run (a (G) tree not built for a cause (G)'s table names in its first row, a \`STOP Q1\` for (G) alone among them, is NOT such a step: it goes to What was NOT checked) |`; brief 190, (G) row 1 now names step 1's failed read and the tree-proof STOP and says the STOP line stays above the verdict line. (Q-B.)
4. **RULED 2, the stated limit**: acceptance on a chain started after the removal was excluded from row 1 but then matched row 2 ("a case `<lb>` does not name": a Major), though `<lb>`:73 states it as the LIMIT (A6 (e), read). Brief 252, new row: `N3 itself accepts a removed device's key only on a chain started after the removal | no finding: <lb>:73's stated limit, written with the probe.`
5. **RULED 2, a key in the other key's place** (blind item (1) names this input; `<a3>` and `<v2>` list it as not this round): `removed_key_seen` compares each candidate key only with the recorded key of its own kind (`lib.rs`:517-521, read: `.any(|(n, s)| s == sign_pub || n == noise_static)`), while `<lb>`:64 reads "a candidate whose `sign_pub` or `noise_static` equals a recorded key". Row 1 (first match) would make a cross-kind acceptance NO GO (N2) by the literal words. Brief 250, new FIRST row (so row 1 cannot take it first): cross-kind only -> "a Major ... (the coordinator reads `<lb>`:63-66 as naming each key in its own kind's place; not a NO GO)"; row 1 (now 251) gains "in its own kind's place". AB 131 carries the same. (Q-C, both ways below.)
6. **AB 3's `[R2]` mark** said every [RAN] figure of sections 0, 3, 5 was re-made "outputs in its findings file": that file held no output. Re-made by me (section 4 here) and the mark rewritten: both second readers named, outputs in this file, and the figures NOT re-made named: the disk/load at 14:26:43, every [ST]/[S:n] figure of section 4, the messages' word-for-word equality with `<a3>` (subjects only re-made, each count 1 in `<a3>`).

### Minors (all repaired)
1. "A Note against the expectation" (RULED 2, (S), (R)) vs the grade table: brief 226, row 1 now reads `against the coordinator (a "Note against the expectation" of any table, and a figure unlike the AFTER-BLIND's, among them), or a line of What was NOT checked | no grade`.
2. (G) step 3's commit form (`symbolic-ref HEAD refs/heads/<branch>` then commit) makes a second ROOT commit for a branch that does not exist, and the join then refuses unrelated histories [DR, from git's behaviour; UNRUN]. Brief 183: `branch <branch> <the root commit>` first, said why.
3. `Q/sr` was made only in step 3, which is cut second, yet tree A (never cut) uses it; and `Q/gb` is shared by two bases that could differ. Brief 183: `Q/sr`, root and `n` made even without tree B; a different tree-B base goes in `Q/gb2` with `n2`; brief 65 lists `Q/gb2`.
4. (G) table had no row for (iii)'s red script on `Q/gac`. Brief 191: `tree A step (iii): an id unlike N3's, and (R) WHOLE on Q/gac with a row (R)'s table would write N4 for | a Major for the merge-in (never a NO GO), with both logs.`
5. (N1) still said "the lane as it will land" after line 5 was re-cast. Brief 202: -> "the lane's own change (`git diff --name-only M N3`)".
6. A red at `MG` alone for a daemon test needs the binaries built (`tests/common/mod.rs`:46-53 at `MG` asserts them). Brief 182: "and for a test of (ii) the `--workspace --bins` build first".
7. Line 1's address vs line 12's "no mailbox". Brief 12: "You have no mailbox and send no mail (the address on line 1 is the coordinator's own; you write it nothing)". (Q-A.)

AB additions with the re-made facts: AB 12 now holds the 15:00:29 re-read, `merge-base --is-ancestor` rc 1 both ways for `MG0`/`N3`, the joined `Cargo.lock` = `MG0`'s (`ea46eba92490…` vs `bc4b0a864edb…`), and the daemon test folder rule (`tests/common/mod.rs`:131-149 at `MG0`: `$COAGENT_TOOLS/tmp/m1-daemon/<8 hex>/`, socket `<root>/<name>/ipc/daemon.sock`, about 70 bytes under `Q/tl` [COMPUTED]).

### Checked and sound (no change)
- (b) main: brief names no `main` SHA but `M` (the base) and `MI` (filled at issue); every join literal reads `MG` from the check's own read; tree A step 2's expected branch matches: `MG0` is not an ancestor of `N3` (rc 1), base `M`.
- (e) verdict table: first match; NO GO / GO WITH NOTES / GO mutually exclusive (rows 2-4 split on "a reason" / "no reason and a finding" / "no reason and no finding").
- (f) each new test: must kill QM-1/QM-3/Y-2 (AB 55-57); variant not used: A-I non-adjacent removing versions, A-J observer removed with a non-empty record, A-K four or more in one version (AB 66-68). Fixtures read at `N3`: `rn_i` versions 3 and 4 adjacent, one removal each (`rn_removed_keys.rs`:670-671); `rn_j` observer alone, record empty (:721-723); `rn_k` three in one version, v5, v3, v4 (:769-773). A-I/A-J/A-K edits: old 1, new 0 before, new 1 after (A-I old 1 after); the fields they use exist (`pub version: u64`, `pub removed: Vec<Removed>`, `pub role: Role`, `removed_keys` :462).
- (g) hex evidence (brief 25); pgrep `'/private/tmp/r3q[a]/'` and kill by recorded pid (72); prefix unused (`ls /private/tmp | grep -c '^r3qa'` 0, control `^qrn2` 1); `r3qa` named in B only by this pair's files; `Q` 17, `Q/tl` 20 characters; no case-sensitive folder needed; slot rule (75).
- (h) leak scan over the brief (Python `str.count`): `take(` 0, `clear()` 0, `Role::Guest` 0, `for k in removed` 0, `A-I`/`A-J`/`A-K` 0, `MG0` 0, `AN3` 0, `77bac8fe` 0, `7034b233` 0, `2 546` 0, `2 565` 0, `:708`/`:754`/`:805`/`:569` 0, label texts 0; positive controls in the AB: 7, 2, 2, 10, 10/9/9, 8, 4, 1, 1, 2, 2, 4/3/6/4. `RN-I`/`RN-K` once each in the brief: test-output tags readable at `N3` in the blind part, not answers.
- (i) `issue_pair.py`: asserts `<HH:MM>` counts (1,1,1,0) over (brief, brief LS, AB, AB LS), `<HH:MM>` on line 1 of both, no `@@` left after the fill, `ls-remote` of the lane ref and `main` only. FINALs now: brief `<HH:MM>` 1, `@@LSREMOTE-LINE@@` 1, `@@` 2 (the token's own); AB 1, 0, 0; line 1 holds `<HH:MM>` once in each. The fill will write `main` = the SHA Friday passes: it must be `7034b233cfd781eec5802c97550e67fd95d0bacb` unless main moves again.

## 4. What I ran (outputs in `/private/tmp/claude-501/s/418556398291/scratchpad/rn3r_check.out`, `rn3r_mut.out`)
- 15:00:29-15:00:32 `ls-remote origin main roster-notes audit-notes`: `audit-notes` 77bac8fe342578f5c97a4aa2c2ad16d639d9a031, `main` 7034b233cfd781eec5802c97550e67fd95d0bacb, `roster-notes` 8424e22b12a3de50cd2cb4b4cd54090385a6c95d. Lane worktree `rev-parse HEAD` = 8424e22b… (N3).
- `cat-file -t` commit for N3, T3, N, M, D, H, AN, MG. Ancestry: N N3 0, T3 N3 0, M N3 0, N3 N 1, N3 M 1, M MG 0, MG N3 1, N3 MG 1, AN MG 1. merge-base N3 MG = M; N3 AN = M.
- log N..N3: N3 (parent T3) 13:58:31 +1100; T3 (parent N) 13:42:03. Subjects: each found once in `<a3>` (`grep -c -F`). Trailer `Co-Authored-By:` in both.
- names: N N3 {BACKLOG.md, tests/rn_removed_keys.rs}; N T3 test file; T3 N3 BACKLOG.md. M N3 17 = D H 17, equal; control False.
- M..MG: 7 commits, 9 paths (as AB 12); shared with M..N3: BACKLOG.md only. M..AN: 21 paths, shared BACKLOG.md only.
- numstat N N3: 6/0, 236/0. Prefixes: test 21 622/573 -> 30 688/809 True (control False); BACKLOG 475 090/2 513 -> 477 464/2 519 True (control False).
- Append 2 374 bytes, 6 lines, blob 3956ceaaadc149d3730088bb303d3cf9f4705c21; N3 blob 3c0a5fc57946198b72caf46068b7313788c3ee96; N blob aa6d032934448d96517d611cb0f7add2fad57d50.
- BACKLOG lines: M 2446, MG 2473, AN 2492, N3 2519. M prefix of MG True, of AN False. Hunks vs M: MG 1 `@@ -2446,0 +2447,27 @@`; N3 1 `@@ -2446,0 +2447,73 @@`; AN 24, last `@@ -2446,0 +2473,20 @@`. Resolved: tree A 2 546, tree B 2 565 [COMPUTED].
- S2: D H 191 lines in 7 files; N N3 0, 0.
- ids N = N3: roster src 8e6329f5c472, build.rs bd02eb2fa9d8, roster Cargo.toml 8cb7a0bc6298, Cargo.toml 874bdf746971, Cargo.lock bc4b0a864edb, red script e6665a590ae9, common e6167d20d87d, deputy_common a0e72b7b88d3, prop_common d2a7e4cd2045, proto 17f95b5f8baf, crypto c7d539fd35e4: equal; control test file 8c83a801c935 -> c49a4417243e. At MG: Cargo.lock ea46eba92490 (roster src, build.rs, proto, red script differ from N3 by the lane's own change; M..MG touches none of them).
- 30 protected sha256 (`<lb>`:112-141) equal at N3; control lib.rs vs the first: not equal. api_stability head 218: c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05. Links mode 120000: 3.
- Test file: `#[test]` 11 (control 12); fn rn_h 484, rn_i 679, rn_j 731, rn_k 781; `missed.is_empty()` 570; `back.is_empty()` 709, 754, 806.
- lib.rs 1 217 lines, 52 883 bytes; lines 93-98, 232-237, 462, 517-521, 998-1013, 1031-1058, 1115-1119 read. Anchors `for k in removed {` 1 (control 2), `.find(|m| &m.key_id == k)` 1 (control 2). proposal.rs:357 as AB 49.
- Six edit files applied by text at N3: y4 (999a1000,1002) 1/0/1/1; y5, y2, x9, yl, yp 1/0/1/0 (old before / new before / new after / old after).
- red script: 9-13, 18-20 (LOGDIR `${COAGENT_TOOLS}/tmp/m3-roster/red`), 161-164, 188-194 read. env.sh 5, 19-21 as brief 62. `\bgit\b` by line: red 0, env.sh line 5 (control True). Sockets: three crates 0 files, crates 26.
- `wc -l -c`: `<ls>` 418/97 307; `<v2>` 254; `<lb>` 253; `<qb2>` 179; `<a3>` 434 (`wc -l`); list_n.txt 338, `: test$` 272, `rn_h_one` 1. `<ls>` last two lines: N3 in full, `READY FOR QA ROSTER-NOTES`; line 296 the ADDENDUM-3 heading. `<v2>`:1 `VERDICT: NO GO — head 7c16ef94…`.
- 15:05:43: verdict, evidence folder and STATUS_QA_ROSTER_NOTES_3 absent; `notes_3` 0, `notes_2` 6; df Data 83, Laptop-DEV 31; load 5.03; `<lsw3>` present.
- Spot-read `<ls>` 299, 343, 346, 371, 374, 376, 382, 392: as the AB cites them.
- Not run: every cargo command ([DR, unrun: heavy]); the trial joins; the `ln -s` and `mkdir` literals (they write).

## 5. UNREAD
`<a3>` beyond the two subject greps; `<a1>`, `<a2>`; the first verdict; `<v2>` beyond lines 1, 13 and a grep for its (G) lines; `<ls>` beyond the spot lines; `<lsw3>` contents (only `ls -d`); the deciders' bodies (`intake.rs`, `deputy_intake.rs`, `proposal.rs` past :357), so the claim that each decider calls `removed_key_seen` rests on the AB's reading, not mine; test bodies `rn_a`-`rn_h`; `MG`'s daemon tests beyond `common/mod.rs`:1-80, 128-150; the drafter's scratch outputs.

## 6. Questions for Friday (recommended answer is the one in the FINAL)
- **Q-A. Line 1 address vs a seat with no mailbox.** Recommend: line 1 carries the address (your term), brief 12 says the seat sends no mail. Alternative: drop "replies and wraps to …" from a check brief's line 1.
- **Q-B. A `STOP Q1` for (G) alone (tree proof) or a failed (G) read: is a verdict still written?** Recommended (in FINAL 217): yes, the tree goes to What was NOT checked. Other way: "`| a cell or step that RULED 1 never cuts is VOID or not run | no verdict: … |`" (the DRAFT's), which leaves the check without a verdict over a merge-readiness read that can never be a NO GO.
- **Q-C. A removed key accepted only in the OTHER kind's place.** Recommended (FINAL 250): `| any probe of this cell | N3 itself accepts a removed device's signing key offered in a candidate's Noise key place, or its Noise key offered in the signing key's place, and no key in its own kind's place, on a chain that applied the removing version | a Major against the lane, with a BACKLOG entry … (the coordinator reads <lb>:63-66 as naming each key in its own kind's place; not a NO GO). |` Reason: `<lb>` A1 records "that entry's two public keys" as a pair, `<a3>` and both verdicts list the cross-kind input as not this round, and a device cannot use its Ed25519 key as an X25519 Noise key without a matching secret [DR]. Other way: delete that row, so row 1 (`<lb>`:64 "equals a recorded key") makes it NO GO (N2).
- **Q-D. Line 138's rulings 1 and 2 were made for QA-AUDIT-NOTES-2.** The pair carries them as "the coordinator's standing grades of 2026-12-12" (brief 21, 240, 249-262; AB 129-131). Recommend: confirm them as standing (your line-145 answers accepted a DRAFT that already applied them). Otherwise RULED 2's rows 2 and 4 need your grade for an older-code defect in this lane.
