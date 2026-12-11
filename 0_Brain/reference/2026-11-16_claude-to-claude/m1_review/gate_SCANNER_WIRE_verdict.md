VERDICT: NO GO — head d6ffb56deb8136016c224a365ad31d42b507e5bc

# QA-SCANNER-WIRE — independent check of lane SCANNER-WIRE (branch `scanner-wire`)

Seat QA-SCANNER-WIRE, 2026-12-11 22:00 to 2026-12-12 04:20 AEDT. Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-11_coagent_QA-SCANNER-WIRE_check_brief.md`, its AFTER-BLIND (`…_QA-SCANNER-WIRE_AFTER-BLIND.md`, RULED items) and the RULED AFTER THE SECOND READ section. Full working record: `coagent/5_Project_History/STATUS_QA_SCANNER_WIRE.md`. Evidence: `gate_scanner_wire_tests/` (MANIFEST.sha256 last). Scratch folder `/private/tmp/qsw-d6ffb56` (Q). Base D = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`, main M = `82617aeec08413eade5180d3596ca2eebd44e22b`.

## BLUF
1. **Can a share reach the policy as clean without a clean scan?** Not by any input I sent with the real scanner: 120 own-share probe cases (both names) are exactly as ruling R1 says, and four fresh differential seeds (4 232 events) change only clean shares, exactly as ruled. **But two mutants of the property survive every lane test (NO GO N2, twice):** X-7 (a scanner panic on one of several texts drops that text, the rest decide → `Some(false)`) and X-8 (only the first 1 000 bytes of a text under the bound are scanned → a secret placed after them is asked at T2 with the real scanner). Both are measured on the mutant trees. The code at the head is right; the tests would not notice either break.
2. **Did any other gate answer change?** No. 75 of 75 non-share probe cases and 1 608 non-share differential events are byte-equal at D and H; PL-3 (a planted `Some(false)` on every non-share action) moves nothing.
3. **Is the scan fast enough?** Yes. Largest release-build scan of a full share input: 20.42 ms (64 KiB forcing all four views plus a hostile `re`); round trip through the real hook, difference of medians H − D: 13 ms. Bound 1 s.
4. **Is the lane exactly its OWNED files?** Yes. 9 paths, all owned or granted, every hunk inside its grant; 24 of 24 protected files byte-equal; the three protected tree ids equal.
5. **Do the words claim more than the code? Does it merge?** No committed sentence claims more protection than the code gives. One "Measured" sentence rests on a pre-sleep lane run (Minor; my fresh runs confirm it). The trial merge with main conflicts only in BACKLOG.md (append-only; Note) and its daemon tests are green (410 passed, 0 failed, 2 ignored, as at H).

## Section 0 facts (22:00, own read verbs)
- `git ls-remote`: `main` = M, `scanner-wire` = H; `cat-file -t` commit for H, D, M. `merge-base D H` = D; `merge-base M H` = D; `rev-list --count D..H` = 2.
- Commits: `89d2e8b…` (all code) 2026-12-11 17:49:17, BEFORE the sleep 18:27:18–19:14:31; `d6ffb56…` (= H, docs only) 19:23:25, AFTER. One parent each.
- `<ls>` ends "Head: d6ffb56…" then "READY FOR QA SCANNER-WIRE".
- df: /private/tmp 249 GiB free (floor 8), /Volumes/Laptop-DEV 35 GiB (floor 2); 12 CPUs. `~/.coagent-red`: absent at start and at the end (04:10).
- Socket paths: longest 73 bytes under Q/tools, 75 under Q/tools-d (RULED 9: 2 bytes longer), all under 104.

## The blind list (written 22:04:36, before the AFTER-BLIND was opened at 22:04:41)
BL-1 per-text panic (an implementation that drops the panicking text passes the lane's only panic test) · BL-2 every value shape of R1 · BL-3 shapes split across values (R1's gap) · BL-4 scanner failures and what a caught panic prints · BL-5 other tools unchanged · BL-6 where the scan runs (after classify, before decide, one decide) · BL-7 time · BL-8 reds and plants; a cut-prefix scan that no lane test catches (X-8) · BL-9 committed sentences ("Measured … 1 058 events", "Nothing of the scan is logged", the tests table figures) · BL-10 oversize paths. Full text in STATUS ("BLIND LIST").

## Comparison lists (after the blind part)
- **Held by the lane's tests that my list did not name:** every gate decide also checks the activity line equals the hook's answer byte for byte (sw_scan.rs:50-64); dontAsk deny names T2 / T3 (sw_h); M1 unchanged named to existing tests; each opposite fixture checked with `scan()` directly; R1 as a 19-row unit table incl. top-level null / number / string / array.
- **Mine that the lane did not test:** a panic on ONE of several texts (BL-1 → X-7 survives); a flagged shape deep in a long text under the bound (BL-8 → X-8 survives); a flagged string beside a null, nested in an array/object, `\u`-escaped, `\/`, CRLF at the gate; duplicate keys; a split shape; what a caught panic prints; any non-share tool unchanged (only the lane's VOID differential held it).
- **Lane figures by time:** differential + PL-1..4 (17:50–17:53) VOID; base red subset (17:10–17:44) VOID; base `--list` 397 (17:45) VOID; timing 19:21, fmt/clippy/list 412 19:23, daemon suite 19:24–19:55 (87 binaries, 410/0/2), whole red run 19:58–21:29 (224 rows): BEGAN AFTER 19:14:31. Every VOID figure was re-made by me (below).

## (D) Scope — PASS (TESTED 22:08–22:14)
| check | result |
|---|---|
| paths `git diff D H` | 9, all OWNED or GRANTED (control: the filter over D..M prints 26 of 27) |
| forbidden paths | none |
| protected sha256 | 24/24 equal (control: gate.rs D 37c5ae59 ≠ H dcc358b1 is reported) |
| tree ids scanner / policy / apps | equal to `<lb>`'s |
| gate.rs | hunks as allowed; `pre_tool_use` at H minus the 467-byte scan block == D; one `decide(&action`; order classify → SCAN → origin → link → context_from → decide; the only `-` lines are the import re-wrap (+`Kind`) |
| Cargo.toml / Cargo.lock | one `+` each, inside coagent-daemon (control reported) |
| build.rs (R2) | inserts only (after the AN block; SW_RED at the end); exclusion names exactly the 8 variables |
| red script | D 217 rows → H 224: base rows intact and first, 2 comment lines + 7 SW rows contiguous before `)` (control reported) |
| DAEMON.md / SCANNER.md / BACKLOG | hunks under §8 Decisions and Tests table only; SCANNER.md old :4-5 only (R5); BACKLOG: D a byte prefix of H (426 922 → 429 842) |
| `unsafe`, `OwnerAllow`, `decide_with_*` in added lines | none (control found) |

## (P) The property by probes — PASS (TESTED 22:12–22:16)
195 cases (Q/probes/gen.py, seed 20261211) played through the real `coagent-hook` against a real gated `coagentd`, at H (Q/p1) and D (Q/p0), same bytes; expectations written before the run (evidence P/expected.txt). Builds 48 s / 47 s; probes 24 s / 15 s.
| class | cases | result |
|---|---|---|
| own share, both names | 120 | every one as R1 expects (tier, the sentence, exit 0, activity line == answer); vs D only the allowed class changed |
| T2 at H | clean; text absent/null with clean kind; empty text; clean beside null; 65 536-byte clean; b64 pieces on one line; json-form-only; literal `\n`; dontAsk clean (deny names T2) | as ruled |
| T3 at H | ten families; every unscannable shape; flagged beside number/null; 65 537 bytes; flagged after 1 500 / 24 000 bytes; flagged in re/audience/kind/extra; nested; CRLF b64; every `\u`/`\n`/`\/` form; duplicate key last flagged | as ruled |
| R1's own gaps (RULED 4, coordinator) | flagged KEY; token split 13+11 over text and re; duplicate key last clean | MEASURED T2 at H (Minor at most, against the coordinator) |
| hook-only | request line ~140 500 B → hook's own "too large" deny; stdin > 1 MiB → exit 2 | equal D and H |
| non-share | 75 | 75 byte-equal D vs H (control fired) |
| `share_verdict` (unit, H) | panic on first / middle / last of 3 texts | None ×6; no panic Some(false)/Some(true) |
A real str-slicing panic over the scanned text prints "end byte index 1 is not a char boundary; it is inside 'é' (bytes 0..2 of string)" (rustc 1.100.0): one character, not the text. Daemon stderr held no scanner text.

## (M) Mutants — two survivors, NO GO N2 (TESTED 22:26–23:03)
Each in its own archive copy Q/x<n>, one edit to gate.rs (anchors asserted), own target, `--test sw_scan --lib`; edit and expectation in STATUS before each ran. Each log shows `Compiling coagent-daemon v0.0.1 (/private/tmp/qsw-d6ffb56/x<n>/…)`.
| mutant | clause attacked | edit (gate.rs) | expected | lib | sw_scan | first failing line | verdict | s |
|---|---|---|---|---|---|---|---|---|
| X-1 | scan runs | :383 deleted | sw_a red | 48/0 | 7/6 | sw_scan.rs:74:5 (sw_a) | RED | 24 |
| X-2 | flag = not Clean | :597 `!matches!` → `matches!` | red | 46/2 | 7/6 | gate.rs:709/717 unit; sw_scan.rs:74:5 | RED | 23 |
| X-3 | panic → None | :605 `Err(_) => Some(false)` | unit red | 47/1 | 13/0 | gate.rs:717:9 | RED | 21 |
| X-4 | every string | :569 first string only | sw_b red | 47/1 | 7/6 | gate.rs:763:13; sw_scan.rs:87:5 | RED | 21 |
| X-5 | decoded string | :588 JSON form scanned | sw_b/sw_f1 red | 48/0 | 9/4 | sw_scan.rs:87:5 | RED | 21 |
| X-6 | before decide | scan block moved below `decide` | sw_a red | 48/0 | 7/6 | sw_scan.rs:74:5 | RED | 24 |
| **X-7** | a panic on ANY text → None (R4) | :579-605 per-text `catch_unwind` + `filter_map(.ok())`, Err only if all panicked | survives | 48/0 | 13/0 | none | **SURVIVES — NO GO N2** | 22 |
| **X-8** | the whole decoded string (R1) | :588 scan only the first 1 000 bytes under the bound | survives | 48/0 | 13/0 | none | **SURVIVES — NO GO N2** | 22 |
| X-9 | no string → None | :577 `return Some(false)` | sw_d1 red | 47/1 | 12/1 | gate.rs:759:13; sw_scan.rs:87:5 | RED | 22 |
- **X-7 is not equivalent, measured** (my qsw_unit_panics on Q/x7, 23:02:56): three clean texts with a panic on text 0/1/2 → H None, X-7 **Some(false)** ×3; two clean + flagged with the panic on the FLAGGED text → H None, X-7 **Some(false)**; a real slicing panic → H None, X-7 Some(false). The lane's only panic test (`gate.rs:715` `sw_scanner_panic_is_unscanned`) panics on EVERY text, the one case X-7 still maps to None. Reach today: only if `coagent_scanner::scan` panics (no such input known).
- **X-8 is not equivalent, measured with the REAL scanner** (my 195 probe cases on Q/x8, 23:03:17): exactly 4 cases differ from H, all flagged shares asked **T3 at H and T2 under X-8** (`send`/`share` × a secret after 1 000 and after 20 000 clean bytes). No lane test puts a flagged shape past byte 1 000 of a text under the bound.
- Observation (X-2): every flagged-half integration test still passes with the flag inverted, because each call also carries a clean `kind`; the kill came from the clean halves and the unit table.
- pgrep after each of the nine: only my monitor and my STATUS loop.

## (T) Timing — PASS (TESTED 23:03–23:10)
Release, Q/p1 (H) and Q/p0 (D). `share_verdict` with the real scanner, 5 runs per shape, each text exactly 65 536 bytes plus a hostile `re` filling the rest of the 131 072-byte request line (all 31 rows in T/T_h.log):
| shape | five ms | max | median |
|---|---|---|---|
| all `-` | 14.71 14.49 14.82 14.90 14.64 | 14.90 | 14.71 |
| one ESC [ then params | 13.63 13.66 13.42 13.70 13.58 | 13.70 | 13.63 |
| four views ZW+ESC+BEGIN (mine) | 20.40 20.31 20.04 20.42 20.24 | **20.42** | 20.31 |
| text+re both ESC [ params | 14.91 14.72 14.72 15.07 14.74 | 15.07 | 14.74 |
| 10 866 short string fields | 2.11 2.11 1.92 1.98 1.80 | 2.11 | 1.98 |
| one text of 65 537 (TooLarge) | 0.00 ×5 | 0.00 | 0.00 |
Round trip, real hook → release gated daemon, worst events at request line 130 952 B: H 547*, 28, 27, 28, 25 (median 28) vs D 292*, 15, 15, 14, 15 (median 15): **difference 13 ms**; "-----BEGIN " text: 26 vs 15 (11 ms); small clean send 15 vs 12 (3 ms). (* first call after daemon start, both sides.) Load: H run 4.14/3.96, D run 4.51/5.21 (one other seat's run beside). Over 1 s: none.

## (F) Differential and planted loosenings — PASS (TESTED 23:15–00:00)
The lane's harness `zz_sw_diff.rs` (sha256 10e623af…, cmp silent into Q/fd and Q/fh) run fresh in release; my comparer's rules written in STATUS (22:21) BEFORE I opened the lane's `compare.py`; both comparers run on everything.
- Must-fire plants first (copies of a real head output): LOOSER (flagged T3→T2), STRICTER (clean left at T3), one non-share byte, one activity field — **all four fire in both comparers**.
| seed | whose | mine | lane | clean / flagged / unscanned / other | clean changed as ruled |
|---|---|---|---|---|---|
| 900783662 | mine | 0 | 0 | 260 / 299 / 97 / 402 | 260 |
| 60602895 | mine | 0 | 0 | 252 / 307 / 97 / 402 | 252 |
| 1929495856 | lane | 0 | 0 | 263 / 296 / 97 / 402 | 263 |
| 4274970046 | lane | 0 | 0 | 256 / 303 / 97 / 402 | 256 |
| plant | must | mine | lane |
|---|---|---|---|
| PL-1 every share Some(false) | FAIL | 792 | 792 |
| PL-2 TooLarge read as clean | FAIL | 38 | 38 |
| PL-4 only `text` scanned | FAIL | 334 | 342 |
| PL-3 (control) Some(false) on every non-share | PASS | 0 | 0 |
- Noise: seed 900783662 twice at D (fresh target): 0 differences. Runs: F-fd 109 s, F-fh 103 s, each plant 42–50 s.
- PL-4's count gap is MY comparer's weakness: a clean share whose activity line stayed byte-equal to the base passes my activity rule (its answer is still reported); the lane's comparer also checks each activity reason against the hook's. Not a mask of any real result.
- Masking analysis of `compare.py`: activity lines hold seven fields, it checks six and drops only `at_ms`; both directions covered (plants); its `transform` handles the sentence only as the first why item (a false failure, never a mask). No mask found.

## (T1) Suite at H — PASS (TESTED 00:06–00:08, 129 s, load 3.30/3.28)
`rustc 1.100.0 (0ef1bc386 2026-11-09)`; `Compiling coagent-daemon v0.0.1 (/private/tmp/qsw-d6ffb56/h/crates/coagent-daemon)`. STEP fmt 0, clippy 0, bins 0, others 0, list 0. **STEP daemon was NOT run, per the RULED AFTER THE SECOND READ: the red script's final clean run (T2) stands for it.** Others (mcp, scanner, hook): 16 binaries, 34 passed, 0 failed, 0 ignored, 0 panics. Warnings: `unused workspace dependency rand_core` (root Cargo.toml, not the lane's). `--list` H 412 (87 binaries), D 397 (fresh): removed 0, added 15 = the 13 sw_scan tests + the two gate unit tests. Lane: 412 (AFTER) = mine; base 397 (VOID) = my fresh 397.

## (T2) The red-controls script, whole, once — PASS (TESTED 00:24:38–01:53:25, 5 327 s, load 6.89/7.95)
In Q/c, target Q/tc, COAGENT_TOOLS=Q/tools (so its logs are `Q/tools/tmp/m1-daemon-red/`, mine alone; every binary path in the final run's log is under `/private/tmp/qsw-d6ffb56/tc/`); exit 0. Rows by program: D 217, H 224 (the 7 more = the appended SW block). **224 of 224 `RED (as required)`.** The lane's rows, each by its own row log's first failing line, every one a check of the row's property:
| row | variable | test | first failing line |
|---|---|---|---|
| SW-1 | sw_not_wired | sw_a_clean_send_is_asked_at_t2 | sw_scan.rs:74:5 clean share asked (Share, T3) |
| SW-2 | sw_clean_without_scan | sw_b_each_family_is_asked_at_t3 | sw_scan.rs:87:5 PrivateKey asked T2 |
| SW-3 | sw_over_bound_clean | sw_c_one_byte_over_the_bound_is_asked_at_t3 | sw_scan.rs:87:5 65 537 bytes asked T2 |
| SW-4 | sw_scans_json_form | sw_f_base64_lines_are_asked_at_t3 | sw_scan.rs:87:5 two base64 lines asked T2 |
| SW-5 | sw_text_field_only | sw_e_every_string_value_is_scanned | sw_scan.rs:87:5 flagged `re` asked T2 |
| SW-6 | sw_panic_as_clean | gate::tests::sw_scanner_panic_is_unscanned | gate.rs:717:9 `left: Some(false) right: None` (the gate.rs:709 line printed first is the planted panic itself) |
| SW-7 | sw_nonstring_skipped | sw_d_unscanned_input_is_asked_at_t3 | sw_scan.rs:87:5 text a number asked T2 |
Added tests with no red row of their own: sw_c1, sw_d2, sw_f2, both sw_g, both sw_h, and the unit table. **Final clean run: green, 89 test binaries (87 daemon + 2 mcp), 415 passed, 0 failed, 2 ignored under rulings; daemon part 410 / 0 / 2** = (T1)'s 412 listed and the lane's post-wake 410/0/2. **This run stands for the suite's STEP daemon.** Logs read and copied: the 7 SW row logs and final_green.log (evidence T2/); the other row logs were not copied.

## (G) Merge readiness — Note only (conflict in BACKLOG.md alone); merged tree green
Q/mg, no remote, user check@invalid; synthetic tree ids equal the real ones (D b60bc50a…, H a33de55d…, M cd704273…). (Slip disclosed: a first Q/mg took its D tree from Q/d, which on this case-insensitive disk is my (D) folder Q/D; the tree-id proof caught it; that repo was moved to quarantine and the copies redone from clean `git archive` extracts.) `git merge --no-edit m` on h (the brief writes `--no-ff`; the merge conflicted, so a merge commit was made either way): **CONFLICT only in BACKLOG.md**; every other of 35 changed paths equals its changed side. Resolved by program with M's block first: D's file is a byte prefix of both; merged == M + (H minus D) (431 917 B); M's file is a byte prefix of the result; diff = H's 16 appended lines (G/G_merge2.log). Merged tree 391de6a7…. Daemon tests on the merged tree: green, counted run G-tests3 03:37:14–04:09:15 (1 921 s, load 5.85/5.59), fresh target Q/tmg2, `Compiling coagent-daemon v0.0.1 (/private/tmp/qsw-d6ffb56/mg/crates/coagent-daemon)`: `cargo build --workspace --bins` exit 0, then `cargo test -p coagent-daemon --locked --offline --no-fail-fast` exit 0: **87 binaries, 410 passed, 0 failed, 2 ignored, 0 panics; all 15 sw tests ok** — the same as (T1)/(T2) at H, no red. (My slips, disclosed: a first try (02:08–02:20) ran the tests without building the workspace bins, so 238 tests failed with "… not built: run `cargo build --workspace --bins` …" (181 + 57, every one); VOID. A second try (03:01–03:31) was green, 410/0/2, but reused the first try's build, so its log had no compile line; not counted. All three logs in G/.)

## RULED 9 — base re-makes
- (F)'s differential and PL-1..PL-4: re-made (above). (S)'s test list at D: re-made, 397. The base red subset `RED_ONLY='^(hook_|witness_|gate_|configchange|activity_)'` in Q/cd, target Q/tcd, tools Q/tools-d: TESTED 02:26:04–03:01:08 (2 104 s, load 2.80/2.71), logs in `Q/tools-d/tmp/m1-daemon-red/` (socket paths 2 bytes longer, 75 max): **22 rows, 22 `RED (as required)`; final clean run green, 88 test binaries, 400 passed, 0 failed, 2 ignored** (88 = H's 89 minus sw_scan). The lane's VOID run also had 22 rows red; its "91 test binaries" it had itself marked unverified (a shared log folder written by another seat's run at the time); mine came from a folder only I wrote.

## AFTER-BLIND weigh items
- **(a) the property:** held on every input with the real scanner (P, F); two of its clauses are untested (X-7, X-8).
- **(b) nothing else changed:** held (75 probes, 1 608 differential events, PL-3).
- **(c) the mutants:** X-1..X-6 and X-9 RED on the property; X-7, X-8 SURVIVE, not equivalent (measured). No EQUIVALENT mutant.
- **(d) time:** 20.42 ms scan; 13 ms round-trip difference.
- **(e) scope:** exactly OWNED and the grants.
- **(f) the words:** no protection claim wider than the code; one "Measured" sentence rests on a VOID run (Minor, confirmed); notes below.
- **(g) merge:** conflict only in BACKLOG.md (Note); merged-tree tests green (410/0/2).

## Findings against the lane
1. **NO GO (N2) — X-7 survives.** `crates/coagent-daemon/src/gate.rs:715` (`sw_scanner_panic_is_unscanned`) tests only a scan that panics on every text. Reproduction: apply evidence M/X-7.diff to H, run `cargo test -p coagent-daemon --test sw_scan --lib`: 48 + 13 pass; my qsw_unit_panics then shows `Some(false)` where H gives None. Fix: add rows where the fake scan panics on ONE text (first, middle, last; once on the flagged one) beside clean texts, each asserting `None`.
2. **NO GO (N2) — X-8 survives.** No test in `crates/coagent-daemon/tests/sw_scan.rs` puts a flagged shape after byte 1 000 of a text under `MAX_SCAN_BYTES` (sw_b fixtures are short, sw_c1 is clean, sw_c2 is over the bound). Reproduction: apply M/X-8.diff, run the same tests: all pass; my probe case `send.edge.flagged_after_1000` goes T3 → T2. Fix: an sw_b/sw_e pair with a family shape after 1 000 (and after 60 000) clean bytes in a text under the bound → T3, and its clean twin → T2.
3. **Minor — a "Measured" sentence rests on a pre-sleep run.** `docs/DAEMON.md` §8 bullet (:923-957), "Measured (`tests/sw_scan.rs`, and the lane's two-head differential over two seeds of 1 058 generated events each …)": the differential began 17:50–17:53, before the sleep, and was not re-run. My fresh runs confirm it (4 seeds, 0 failures). Fix: re-run and re-date, or name the run.
4. **Note — the flagged halves cannot see an inverted flag.** Each sw_* call carries a clean `kind`, so under X-2 every flagged-half test passes (sw_scan.rs:225 ff.). Fix: one flagged row whose only string is the flagged text.
5. **Note — the card cut is in BACKLOG only.** Commission claim (iii) (the card shows the first 1 000 characters, so the scanner alone reads the rest) is true (measured: "…[truncated: 64561 more characters]") and carried by the appended BACKLOG entry, absent from DAEMON.md (search `1 000|1000 char|MAX_CARD_FIELD|truncat` over the lane's DAEMON.md lines: 0; control `share_verdict`: 3).
6. **Note — two BACKLOG entries disagree.** The appended `[x] Resolved` entry says the finding-count entry is resolved; `BACKLOG.md:1482` still reads `- [ ]` (append-only forced). 
7. **Note — tests-table wording.** `docs/DAEMON.md:1264` gives the red for `sw_g_*` as "(as `sw_a`, `sw_b`)"; no red row names a sw_g test (the reds of sw_a/sw_b do not make sw_g fail by name). `:1257` "event 66 079 bytes" depends on the run folder's path (not reproducible byte for byte elsewhere); `:1267` "19 inputs" = 19 by program.
8. **Note — commission claim (iv)'s clause** "a message that quotes part of the scanned text would land there" is worded as reasoned; under rustc 1.100.0 a real slicing panic quotes one character. Not wider than the code.

## Findings against the coordinator
- **Minor (RULED 4) — R1's own gaps, measured T2 at H:** a flagged string as a KEY; a 24-character token split 13 + 11 across `text` and `re`; duplicate `text` keys whose last value is clean. R1 scans each string value alone and not keys; serde keeps the last duplicate. No path found by which the unscanned part leaves through the MCP server as one text (keys are not forwarded; `re` only for replies), but the scan and the question can describe different text.
- **Note — the check brief's merge command** says `--no-ff`; any conflicted merge commits anyway, so no effect here.

## Merge readiness
Not ready: two NO GO reasons, both in the lane's tests (findings 1, 2), not in the product code. The code at H behaves as ruled on everything I sent. After the two test fixes (and the Minor doc fix), a re-check needs only (M) X-7/X-8 and (T1)/(T2) again. The merge with main conflicts only in BACKLOG.md (resolve M's block first); the merged tree's daemon tests are green (410/0/2).

## For the owner, in plain words
CoAgent now checks what Claude is about to share for things that look like secrets, and a share with nothing suspicious is asked at the gentler level. I tried hard to make a suspicious share slip through and could not: every one I sent was still asked at the strict level, nothing else in the gate changed, and the check takes about 20 thousandths of a second. But the lane's own tests have two blind spots: if the scanner part ever crashed on one piece of a message, or if someone later changed the code to look at only the start of a long message, the tests would still pass. Those two holes must be closed before this goes in. Nothing was deployed, pushed or changed in the project.

## What was NOT checked
- No real Claude Code run, no model run (the brief forbids it): whether Claude Code hands the MCP server the same input it showed the hook (the lane's W-4, BACKLOG) is unmeasured.
- A tainted session or a closed link (policy step [7]) was read, not run; no paired session in any of my runs.
- The suite's separate `STEP daemon` was not run (ruled); the red script's final clean run stands for it.
- Whether `coagent_scanner::scan` can panic or hang on some input (the scanner crate's own property test was not re-run beyond (T1)'s scanner tests); an abort or stack overflow is not caught by `catch_unwind` (read only).
- The app (`apps/desktop`) was not built or run; the `coagentd.log` path was read, not exercised.
- `scripts/check.sh`, `cargo test --workspace`, `scripts/test-p1p.sh`: not run (brief).
- Byte-exact reproduction of "event 66 079 bytes" (path-dependent).

## My slips and deviations (all also in STATUS, with times)
- zsh word-splitting made nine empty folders under Q at setup; moved (not removed) to Q/_quarantine_2026-12-11/.
- One `cd` into Q/D in my own shell (~22:10) for a read-only check; every later command used a subshell.
- macOS's case-insensitive disk makes Q/d and Q/D one folder: the first Q/mg picked up my (D) files; caught by the tree-id proof; quarantined and redone from clean archives. The D-side `--list` ran in that folder (no Cargo file among my files).
- The first X-8 comparison used a looser normaliser and showed 142 differences; discarded for (P)'s normaliser (4 differences, all the expected flagged shares).
- Two runs reused a cached build (noise control; merged-tree second try); each re-made on a fresh target so its log shows the compile line.
- The merged-tree first try skipped the bins build (VOID, see (G)).
- My comparer misses a clean share whose ACTIVITY line alone stays strict (PL-4 count 334 vs the lane's 342); no real result depends on it.
- `git merge --no-edit` without `--no-ff`: the merge conflicted, so a merge commit was made either way.

## Time, disk, leftovers
Work 2026-12-11 22:00 to 2026-12-12 04:20; slot-rule waits (26 WAIT lines of about 5 minutes each, about 2 h 10 min, slot.log) not counted; under six hours of work; nothing cut. Disk floors held (end: /private/tmp 184 GiB, /Volumes/Laptop-DEV 14 GiB free). `pgrep -fl '/private/tmp/qsw-d6ffb56'` after the last run: nothing (my STATUS loop pid 73733 stopped by pid: CONT, TERM). `~/.coagent-red`: absent before the first heavy run and after the last. Q holds  13G. **Nothing from Q/tools/tmp/ was copied to evidence except logs I read** (the 7 SW row logs and the two final_green.log files). Nothing pushed, deployed, or written to the project or its worktree.
