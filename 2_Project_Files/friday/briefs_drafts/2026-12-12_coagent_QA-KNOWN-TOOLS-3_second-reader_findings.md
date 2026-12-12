STATE: PARTIAL Sat 12 Dec 2026 16:58:40 AEDT. (a)-(k) done. (l) was done on every edited line and on the cross-references between the two files, NOT by a second read of both files from start to end. FINALs: brief 204 lines 90 550 B; AFTER-BLIND 214 lines 56 241 B.

# QA-KNOWN-TOOLS-3 pair: second reader's findings (the second second-reader; the first was cut before any work)

Started 16:47:27 AEDT (`date`). Scratch /private/tmp/kt3r: `ls /private/tmp | grep -c '^kt3r'` printed 1 before I made it; the one name was `kt3r-sr` (the first second reader's scratch: mut.py, t30_N.rs, 16:11), left alone. `/private/tmp/kt3r` itself did not exist; I made it and wrote only there and in the three files named in my order. No git write verb on R; no cargo; no clone.

## Head facts (16:47:51 to 16:47:53, `date` before and after)
- `git -C R rev-parse 1fb59430` = `1fb59430a3971eb89b3d11d5f7149a6f7dd6201f`.
- `ls-remote origin refs/heads/known-tools refs/heads/main`: `1fb59430a3971eb89b3d11d5f7149a6f7dd6201f refs/heads/known-tools`, `7034b233cfd781eec5802c97550e67fd95d0bacb refs/heads/main`. Both equal the pair's `N` and `MO`. No STOP.
- `git merge-base 1fb59430… 7034b233…` printed `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` = the pair's `MN` (the lane's base). The pair's base figures agree: `MN MO` rc 0, `MO N` rc 1, `N MO` rc 1, `merge-base H MN` = `M` (`fc59c31c…`), `rev-list --count M..MN` 19, `H..N` 23, `MN..MO` 7 commits, 9 paths.
- R holds every object the pair names (`cat-file -t` = commit for N, N4, H, M, MN, MO, X4, W; control 0000…01 rc 128 no type): the check seat can read MO without a fetch. Written into the brief's Fixed line.

## Rulings laid against the two FINALs
| ruling | brief FINAL | AFTER-BLIND FINAL |
|---|---|---|
| Q A (BACKLOG :2481 + line D one record) | applied (RULED 3); its DRAFT tag replaced by "ruled by Friday" | applied (weak point 9); tag replaced |
| Q B (own limit mutant surviving = Note, never NO GO) | DIFFERED in form: the limit sentence stood after the "moves one of the four rows' globs: NO GO" sentence inside a FIRST-applies list; REPAIRED: RULED 2 (c) now grades the limit mutant first, "NEVER a NO GO"; (M)'s survivor probe for it runs its limit and window rows | applied; RULED 2 now says "never a NO GO" |
| Q C (join never resolved) | applied ((G), RULED 7); tag added in (G) | applied (section 8) |
| Q D (§11 lacks "no string command field": RULED 3 (b) Minor) | applied (RULED 3 (b)) | applied (weak point 1 (a)) |
| third NO GO = card from owner part, no fourth check | applied ("What a THIRD NO GO means", section 6 table) | n/a |
| re-run from archive at head, own scratch and target; lane logs are claims | applied (section 3, "When the lane ran", RULED 6) | applied (section 3 marks; "none is evidence") |
| hex evidence for markers / secret-shaped strings | applied (section 0 item 1; (X), (G), (N)) | n/a |
| join in scratch repo, conflicts reported, landing not the check's | applied ((G) 4-5, "nothing ... offered as it") | applied |
| AB mutant shown equivalent = Note against coordinator | MISSING; REPAIRED: new RULED 2 (a0) (equivalence needs code lines AND the probe run) | MISSING; REPAIRED: RULED 1 |
| own survivors Notes, NO GO only if a requirement of `<lb>`/`<a5>` unheld | DIFFERED (RULED 2 (c) made a NO GO of an own survivor moving one of the four rows' globs, a test property of `<a4>`); REPAIRED: (c) and section 5 (N2) now carry Friday's rule | DIFFERED (section 4 "unless its probe moves one of the four new rows' globs"); REPAIRED |
| issue_pair tokens | see token counts below | see below |

## Token counts (after my edits, 16:56:47)
- Brief FINAL: `<HH:MM>` 1 (line 1); `@@LSREMOTE-LINE@@` 1; `/usr/bin/grep -c '@@'` = 1 line, `grep -o '@@'` = 2 occurrences = the two halves of the one token; no other `@@`.
- AFTER-BLIND FINAL: `<HH:MM>` 1 (line 1); `@@LSREMOTE-LINE@@` 0; `grep -c '@@'` = 0 (control: the brief's token line counts 1 by the same command). The re-anchor's claim (hunk headers rewritten) holds.

## (a) Blind rule
Read the brief whole. Moved out or neutralised (Minor, repaired):
1. (D) told the seat the protected-test result before its run ("each equal to `<lb>`'s table but `t21_bypass_refusals.rs`"): now "say, for a row that differs from the table, whether it differs at H as well"; the expectation stays in AFTER-BLIND section 0.
2. (P) instrument gave a reading of the code as fact: how `canonical_json` orders keys and writes strings, that it is `pub(crate)`, that `input_hash` is `pub`, and "the hook's `cwd` is not part of the input". Now the seat is told to read `src/hash.rs` and the cut line and say `file:line` itself, and is asked (not told) whether `cwd` enters the cut text; all three readings stand in AFTER-BLIND section 3 clause 3 already. Added: the probe prints the `cwd` string it passed (the control's framing needs it).
3. (D)'s parenthetical saying which file decides which clause ("§8's pieces, the matcher, the canonical JSON, the 1 000"): cut; the file list stays.
Kept, judged method not answers (Note): blind item (1)'s and (2)'s required input classes (they name where to look, not what happens; the second pair used the same form); the four new rows' globs in RULED 2 (they are in the diff the seat reads first); the slice's text (a test edit, no expected figure).
AFTER-BLIND line 1 says when it may be opened and that the open time is written by `date`; the brief section 1 last line says both times go in STATUS. Holds.

## (b) Literals
Ran at the head archive /private/tmp/kt3r/n (from `git archive 1fb59430…`) or in R by read verbs:
- section 0: `ls-remote`, `cat-file -t` ×8, `merge-base --is-ancestor` (H N, MN N, N4 N, X4 N rc 0; N MN, MO N, N MO rc 1), `log --first-parent … H..N` (4 lines: X4 two parents oldest, W, N4, N), prefix count `^qk3n` 0 (control `^qkt2` 1) at 16:50, `df -g` (55 and 31 at 16:50), `uptime` (2.32 at 16:50).
- the `<ls>` row: replaced (see (i)); the new literal `/usr/bin/grep -n -i -x 'READY FOR QA KNOWN-TOOLS'` RAN: 174, 393, 619, 703; line 702 = `Head SHA: 1fb59430…`.
- (D)/(X) git literals: every ref and path exists at N (`show N:…/tests/FILE` for the 18 `<lb>` rows, `<lb>:117-134` = 18 sha rows, `<lb>:150` the words rule); `diff --name-only` lists non-empty for every pair named (X4..N 4, N4..N 3, X4..N4 4, H..X4 30, M..MN 30, MN..X4 13, M..H 13, MN..N 13); no pathspec matches nothing.
- files the seat is pointed to: `<e2>/bin/mk_mut.py` (sha256 a65e8ff1…, listed in its MANIFEST line 106), `<e2>/S/list_h.txt`, `<e2>/G/daemon_ga.log`, `<lsw2>/closing/c_M_test.log`, `<lsw4>/logs/*`, `<lsw5>/logs/*`, `<qb2>`, the ROSTER-NOTES-2 brief, `<a5>`: all present. At N: `tests/t12_docs.rs`, `t15_addendum3.rs`, `t21…:399 fn the_word_list_and_the_steps_are_documented`, `t25…:706 fn docs_name_the_owner_origin`, `t29`, `t30`, `tests/common`, `owner_common`, `bypass_common`; daemon `tests/common/mod.rs`, `tests/p1p_support/mod.rs`, `tests/gate/common` (a link to `../common`).
- red rows naming t30: four rows at red-controls.sh:98-100, :102 as named; `red_decide_slow` :101.
- `git` in red-controls.sh / env.sh: `grep -c -i -w git` 2 and 1; lines :68 (row text), :111 (comment), env.sh:5 (comment): no call, as the re-anchor says.
- (G) step 4/5 form RAN in my own scratch repo (BACKLOG.md alone, the three blobs): the env-and-`-c` form, `symbolic-ref`, `add -A -f`, `checkout -q -f n`, `rev-parse --abbrev-ref HEAD` = `n`, `merge --no-ff --no-edit m` rc 1, `diff --name-only --diff-filter=U` = `BACKLOG.md`.
- Grep controls the seat is told to count: the brief requires a positive control from the same file for every zero; the token and marker counts carry controls. Holds.
- Cargo lines: NOT RUN. Form checked against the lane's logs that passed (`<lsw5>/logs/b_suite.log`, `c_clippy.log`): they print `command -v cargo` then a `rustc 1.100.0 (0ef1bc386 2026-11-09)` line then `Compiling coagent-policy v0.0.1 (<tree>/crates/coagent-policy)`; env.sh at N (lines 19-22) sets `CARGO_HOME=$COAGENT_TOOLS/cargo` and puts its `bin` first on PATH, so `command -v cargo` = `/private/tmp/qk3n/t/cargo/bin/cargo` through the link, and its no-toolchain message is `scripts/env.sh: no toolchain at …` (line 24), which the void rule names. `rustc -Vv`'s first line is the version line. `--manifest-path` first after the subcommand, `RUSTUP_TOOLCHAIN=1.100.0` on every line: as the lane's form (STATUS :71, :403).

## (c) Figures re-made by program (my output beside each; all at N unless named)
All by /private/tmp/kt3r/w/facts.py, mut.py, cites.py, spot.py, and the Python one-liners named.
- N tree 3a851385…, N4 tree 1b362f56…, X4 tree 099c7ff8…, MO tree fb83ab90…: equal.
- numstat X4 N 12/0, 7/1, 16/3, 21/11; N4 N 1/0, 6/4, 18/14; X4 N4 11/0, 5/1, 16/3, 13/7: equal. `diff --stat H N -- src`: known.rs 7+ 1−: equal.
- blob-equal H/N for the 14 files: all True, short ids as written; known.rs H 4bfaa5ad…, N4 a4beaac2…, N cd7c63c7…: equal.
- BACKLOG sizes/lines/blobs M, H, MN, X4, W, N4, N: equal (431842/2288 … 480906/2492, X4 8b7b25a3…, N4 a3051b3e…, N e5dd0ce1…). X4 = MN + H-after-M True; prefixes X4<W<N4<N True, flipped-byte control False; blocks B 2158/6 16cd5ff2…, C 1076/5 11223a00…, D 775/1 bfb55d4f…: equal; markers 0/0, control 1. MO's BACKLOG = MN's + 6 029 bytes (27 lines): equal.
- POLICY.md N4 b99b018f 983/88416, N 7527e1e7 987/89369; known.rs 169/12802, 171/13045; t30 61cbdba5…, 916 lines, 9 `#[test]`, blob-equal N4/N: equal.
- red rows 88, `CONTROLS=(` 1: equal. Case pairs N 1608 paths 0, MO 1608 paths 0, control 1: equal.
- Places' line numbers (POLICY :165, :267-275 / :268-275, :664, :820, :828, :875-886 / :878-885; known.rs :104-114 / :109-114; BACKLOG :2480, :2481, :2492): each line printed at N and holds the text named.
- Every code citation in the AFTER-BLIND printed at N by cites.py (about 90): each line holds what the sentence says. Two citation forms are loose (Note, repaired): `command_field (action.rs:497-512)` is the call site, the function is `:243-251` (added); readers of the uncut input omitted `engine.rs:571-572` (added).
- Mutant anchors: y2 0ac76bebba0b→e39647dbce02, y1 826e76ce2035→4f755f661a8a, yg 1027cdd46bda→empty, y3 6a681ada835c→9e3230c6a24f, each count 1 at N, after the edit old 0 / new 1: equal. MY-2, slice, Z-a … Z-e: each anchor 1, after the edit 0/1. t30 counts `".env/."`, `".env\\"`, `".env{"`, `".env["`, `"x\\y/.env"`, `"a/{b,c}/.env"`, `default_exclusions` all 0 (control `CREDENTIAL_GLOBS` 3): equal.
- REACH 1 008 = 2 × (17×3×5 + 15×3×5 + 8×3) from t30:25 (3 surfaces), :41-58 (5 views), :830-894; slice 948: equal. Line numbers 856, 864, 881, 786-818, 827: equal.
- (E) tables: every `stat` time of both rounds re-made at 16:52: equal; per-log counts of the rustc line, Compiling/Checking coagent-policy and the `exit=` value re-made: equal once the `exit=` column is read as the VALUE (header now says so). `<lsw5>/scan/scan.out` 15:03:55/15:03:55 filled in (was "not stat'ed").
- daemon key comparison (c_M_test.log :394-395): 48/48 keys, one difference `last_proven_frame_s` 1 vs 0, control fired: equal.
- Trial join: one hunk, n 46, base 0, m 27: equal (BACKLOG-only repo).
- The copied figures (the re-anchor's "about 9"), each now marked `[CP] copied, not re-made` in the file, with what I re-read from its source log: (1) rustc line (brief section 3; once in `<v2>`, once in each of 22 lane logs); (2) 88 RED OK (88 in `<lsw4>/logs/red.log`); (3) policy suite 39/316/0/0 (b_suite.log and red-normal.log alike); (4) docs tests' three result lines (a_t12/a_t25/a_t21); (5) `--list` at N (the lane's, at N4); (6) t30 run 9 passed / REACH (lane C1); (7) daemon 86/395/0/2 (daemon_ga.log and d.log alike, sha 133cf62c… as written); (8) `red_decide_slow` 56.07 / 59.876834 (found at `<v2>:139`, red.log:89); (9) socket 63 bytes (arithmetic on `<v2>:21` "75 bytes (limit 103)"). None of these is a run of this pair; the brief's (S) makes them.

## (d) Sentences about what the code does (modes and input classes)
Read at N: action.rs:212-330, :410-475, :480-704 whole, :705-735; engine.rs:362-426, :560-610, :760-1120; owner_mode.rs:50-94; hash.rs whole; shell/mod.rs:160-184, :458-470, :540-590; t30 :20-75, :137-150, :780-916; POLICY.md :160-175, :262-277, :664, :818-830, :872-888; known.rs:100-116.
- Both policy modes: owner (engine.rs:921-923 facts Some; :952-976 allow) and both-agree (:922 None; :937-950): covered by (S1) with lines. Held.
- Relative vs absolute cwd: owner refusal owner_mode.rs:92 → engine.rs:1074, :1109; both-agree `unresolved` excludes `InText` (engine.rs:1080-1086): held. GAP: no (S1) row for a relative/empty cwd WITH an excluded name; the `InText` target is the cwd JOINED to the piece (action.rs:616, :705-719) and whether `**/.env*`, the default list or an exact absolute name matches `rel/.env` in `Mode::Shell` was read by nobody. REPAIRED: row added, marked UNVERIFIED, settled by (P)'s peer rows with `rel` and `""` (already required).
- JSON true / false / other / absent: classify reads `.as_bool()` top level (action.rs:671-674): true only; owner facts any value but `false` incl. present-non-bool and null (owner_mode.rs:88-91); absent → both false. Held (clauses 2, 4).
- Tool classes and windows (§8 table (S3)): Raw made at :320 used by mcp arms (:511, :537), share/send (:471), ExitPlanMode (:442), other_or_command (:289, :292); Query :435; Url :418, :431; fetch prompt :571-583: held; Raw/Query/Url constructed nowhere else (grep -i, control 27 `Target::` uses in engine.rs).
- The `words` term (engine.rs:1108) the re-anchor did not trace: reads only `Target::Command` (:1046-1052); the peer read without a command field has none (:537): traced (unrun), written into (S1).
- Strings "ALLOWED past the limit", "@", escape and multibyte rows stay [DR] as marked; I did not run any row.

## (e) Verdict rule: every reachable result → exactly one verdict
Repaired gaps/overlaps:
1. (S) grade 2 and 5, and grade 4: "a Note/Major for the coordinator" did not say whether it moves the verdict, and section 6 says findings against the coordinator never do: a red policy test on older code, or a red daemon test, could give plain GO. Now: Note against the lane (older code) / for the merge-in: GO WITH NOTES.
2. RULED 2 (b)/(c)/(d): whether a surviving mutant's Note is against the lane: now "against the lane's tests" (GO WITH NOTES); the slice's against the coordinator (verdict-neutral); MY-2 killed now "no finding" (was "whatever they do, a Note").
3. RULED 7 had no row for a clean join that builds green: added "no finding".
4. Equivalent mutant: added (a0).
Table after repair (FIRST row of each cell applies; S = STOP no verdict):
| result | verdict effect |
|---|---|
| Y-W/Y-D/Y-G/MY-3 killed at the named line / other line same property / not killed / shown equivalent / edit fails twice | none / Note→GWN / NO GO / coordinator Note (neutral) / S (STOP Q2, never-cut) |
| MY-2 killed / survives; slice anything | none / GWN; neutral |
| own mutant (limit) killed / survives | none / GWN |
| own other killed / survives / survives showing `<lb>`/`<a5>` requirement unheld / not buildable | none / GWN / NO GO / UNRUN (choose another) |
| probe shows product answer ruled out by its own doc | NO GO |
| T1 fmt/clippy/list, T2, T3 green | none |
| policy test red twice in X4..N file / older file / green alone | NO GO / GWN / GWN |
| red row not RED OK: red alone / not red alone | GWN (Note) / GWN (Major) |
| --list differs | GWN |
| gb_c red, elapsed fields only / other field | GWN / GWN |
| other daemon red: N red X4 green / both red / all five green | NO GO / GWN / GWN |
| build not buildable (void twice) | S |
| (D)/(X) out of scope byte / proof unlike / clean | NO GO / Note (GWN) / none |
| (W) clause (a) / (b) / (c) / (d) / (e) | NO GO / GWN / GWN / GWN / none |
| (N) hit / none | NO GO / none |
| (E) NOT RUN or CONTRADICTED / LOOSE confirmed / LOOSE not / slip | GWN each |
| (G) ff / BACKLOG-only append conflict / other conflict / clean not building / clean green / merged red | none / none / GWN / GWN / none / GWN |
| ADDENDUM-5's added checks (re-anchor's list 1-10 plus line D) | each falls in a row above: (D) N4..N scope → N1; words/limit/window rows → (W) RULED 3; instrument control missed → VOID → never-cut (P) → S; own limit mutant → Note; (E) a5 runs → RULED 6; (G) → RULED 7; line D with :2481 → RULED 3 one record; names/shared Mac → process |
Residual note: the (E) "slip" grade means the lane's +19/−13 numstat slip alone moves the verdict to GO WITH NOTES. That is RULED 6 as drafted; I left it.

## (f) Mutants apply, once only, and their killer exists
mut.py at 16:5x: each of the eleven (Y-W, Y-D, Y-G, MY-3, MY-2, slice, Z-a … Z-e) anchor count 1 at N; applied once to an in-memory copy; old text then 0, so a second application cannot apply (refused). Killer test for the four and MY-2/slice: `a_grep_glob_naming_a_credential_file_asks_on_the_red_card` at t30:827 (also named by red row :102). For Z-d/Z-e the AFTER-BLIND names candidate killers (t29 :421, :913; red row `red_free_text_100` → `t15_addendum3.rs`, present) and says killing is NOT ESTABLISHED: acceptable for candidates. Note: Y-W's anchor (the guard's first line) is the first line of Y-G's anchor and the same text as MY-2's anchor, Z-b's and Z-c's anchor is inside it: each is applied to its own copy, so no clash.

## (g) Scope and machine
- Writes: STATUS, `gate_KNOWN_TOOLS_3_verdict.md`, `gate_known_tools_3_tests/`, `Q`; both absent (I did not re-run `ls -d` of the three; the re-anchor's 15:54 read stands). Held.
- Prefix `qk3n`: 0 at 16:50, control `qkt2` 1. No other name begins `qk3n` (list of q*/kt* names read).
- Build target on the system disk with `df` floors before each heavy run: held (section 3).
- pgrep `'/private/tmp/qk3[n]/'`: names only Q with its closing slash; the APP-NOTES-2 brief uses `qa2[n]/`, other names in /private/tmp (qdl2-, qsw2-, qan-, kt4-, kt5-, kt-4b5453) do not match. Held.
- Slot rule: the APP-NOTES-2 brief reads "BELOW 8 on two reads at least 20 seconds apart, each read its own command with `date`" and "/bin/kill -KILL … in a later command at least 15 s after (by `date`)"; this brief said "20 seconds apart" and "after 15 s". Harmonised (Minor, repaired).
- Names written: STATUS_QA_KNOWN_TOOLS_3.md, gate_KNOWN_TOOLS_3_verdict.md, gate_known_tools_3_tests, qk3n and its children (home, tmpd, tt, t, logs, n, c, x4, p, yw, yd, yg, y3, y2, sl, z1-z3, y2p…, mg, gb, gn, gm, ga, tn, tnd, tc, tx4, tp, ty*, tsl, tz*, tga), blind_build_n.log, list_n.txt, red-normal.log, qk3_probe.rs, MANIFEST.sha256, *.hex: none holds merge, push, start, deploy, continue, resume, archive, begin or proceed (checked by eye against the list; the words appear in the brief's prose and commands, not in names).

## (h) STOP questions
Labels Q1, Q2, Q4, Q5, Q7, Q8, Q-DISK: each its own cause; Q3, Q6 unused; distinct from the lane's Q1-Q16 by the brief's own sentence. Each says what the seat does meanwhile ("continue any part that does not depend on it, and say which"; Q-DISK: nothing more) and what wakes it: a file `<bd>/2026-12-12_coagent_QA-KNOWN-TOOLS-3_ADDENDUM-*.md` named in its pane. `ls B | grep -c -i 'QA-KNOWN-TOOLS-3_ADDENDUM'` = 0 at 16:5x (control: `QA-KNOWN-TOOLS-3_` 9). Held.

## (i) Owner decisions, home path, shared files
- No owner decision taken: the brief grades and routes; the card is the verdict owner's. Held.
- `/Users/` count 0 in both FINALs (control `/Volumes/` 2 in the AFTER-BLIND); `~/.claude` etc. appear only as places never to touch.
- Pass/fail over a file other processes write: the outcome-table row "`<ls>`: its last two non-empty lines" made a STOP Q1 of anything the lane seat (or anyone) appends to its STATUS after READY. REPAIRED (Minor): the row now reads the LAST `READY FOR QA KNOWN-TOOLS` line found by grep and the line above it; lines after it are counted, not a STOP; the blind section's "`<ls>`'s last two lines" now points to those two lines. (`df`, `uptime` and the prefix count read shared machine state by design: kept.)

## (j) The delta 1fb59430
`git show --stat 1fb59430`: BACKLOG.md +1, known.rs 10 (+6 −4), POLICY.md 32; "3 files changed, 25 insertions(+), 18 deletions(-)". `--numstat`: 1/0, 6/4, 18/14. The re-anchor (+18 −14) is right; the lane's STATUS line 648 (+19 −13) is wrong and its own totals on the same line (25, 18) contradict it. The pair tests the delta ((D) N4..N scope, (W) the five places and §8 row, (P) limit/window rows, (E) the a5 runs) AND the whole suite ((S) T1-T3, (M) whole-suite runs). Written into AFTER-BLIND section 0.

## (k) Earlier NO GO reasons, each with a named re-test
- First verdict: one NO GO, F-1 (N5, the C1 Grep-glob words). The pair treated it only as "NOT re-opened" (closed by the second check; src blob-equal H/N in (D)). The verdict section did not ask for it. REPAIRED (Minor): section 6 now asks for F-1's row: whether (D)'s src blob-equality and (P)'s fallback rows still show it closed at N.
- Second verdict: one NO GO, N5 (the five places' refusal list): re-tested by (W) with (P) (peer, limit, window rows), BLUF point 1, AFTER-BLIND section 10 (a). Held. The second check's Major (four survivors): (M) and RULED 2 (a). Held.

## (l) Final read for contradictions
I re-read every line I edited and checked the cross-references between the two files: the AFTER-BLIND's RULED 1-2 point to the brief's RULED 2 (a0), (c), (d), which exist; section 4's grading sentence now matches the brief's (c); the `exit=` heading matches its cells; the `<ls>` row and the blind paragraph now name the same two lines; (N2) matches RULED 2. No contradiction left that I found. Left as found: the first drafter's QUESTION 1 and 3 DRAFT tags (N-4). I did NOT read the unchanged 90 % of both files again from start to end after my edits (hence PARTIAL).

## Findings (B = Blocker, M = Major, m = Minor, N = Note); all repaired in the FINALs unless marked
- M-1 RULED 2 (c) graded an own survivor NO GO on the four rows' globs, against Friday's ruling (own survivors Notes unless `<lb>`/`<a5>` requirement unheld); AFTER-BLIND section 4 repeated it. Repaired, (N2) aligned.
- M-2 Friday's "AB mutant shown equivalent = Note against the coordinator" was absent from both files. Repaired (brief RULED 2 (a0); AFTER-BLIND RULED 1).
- M-3 Verdict gaps: (S) grades 2, 4, 5 and RULED 2 (b)-(d) left Notes "for the coordinator" that the section 6 rule makes verdict-neutral, so a red policy or daemon test at N could end in plain GO; RULED 7 lacked the clean-green row. Repaired.
- m-1 Own limit mutant sentence after a NO GO sentence in a FIRST-applies list (Friday's B). Repaired.
- m-2 Blind leaks: protected-table expectation in (D); code readings in the (P) instrument; the (D) parenthetical. Repaired.
- m-3 `<ls>` last-two-lines STOP over a file another seat may write. Repaired.
- m-4 (S1) lacked the relative/empty cwd × excluded-name row; added, UNVERIFIED.
- m-5 First verdict's F-1 had no named place in the verdict. Repaired.
- m-6 Slot-rule wording differed from the running APP-NOTES-2 brief. Repaired.
- N-1 Nine copied figures lacked the `[CP]` mark. Marked, with what I re-read.
- N-2 Two loose citations (command_field call site vs definition; a missing reader of the uncut input). Added.
- N-3 AFTER-BLIND section 6 `exit=` column held values under a heading that read as counts; `scan.out` not stat'ed. Repaired.
- N-4 (NOT repaired, for Friday) the first drafter's QUESTION 1 (brief RULED 3, AFTER-BLIND RULED 3) and QUESTION 3 (brief RULED 6) still carry DRAFT tags: they were not among the rulings you gave me.
- N-5 (process, not in the files) the re-anchor's notes say it cloned origin into /private/tmp/kt3d with R's deploy key passed on the clone command. My order forbids a clone from origin; if the same rule bound the re-anchor, that is a slip to record. Nothing in the FINALs depends on the clone that I did not re-make in R.

## NOT RUN / NOT READ by me
No cargo, no build, no test, no probe row, no mutant run (in-memory application only). Not read: glob.rs, rules.rs beyond :289-341 hits, patterns.rs, the daemon support modules' socket forms, `<a1>`-`<a5>` (but `<a5>` for its existence), `<v1>` beyond its NO GO lines, `<v2>` beyond the lines cited, the lane's logs beyond counts and the lines named, `<lsw5>` scan/scope/words. The whole trial join (only BACKLOG.md in my scratch repo).
