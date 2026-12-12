VERDICT: NO GO — head 7c16ef9490c1ae8de99002eb24e9f5525c98c9ef

## BLUF
1. **The first check's NO GO reason is closed, and the same record is still open to two other wrong forms.** X-9 (one version removes two devices, only the first is recorded) is now killed by the new test `rn_h_…`, alone, at all three deciders. But two mutants of mine pass every test of the crate and let a removed device back at all three deciders: one forgets the devices removed EARLIER when a later version removes somebody else (QM-1), one does not record a removed OBSERVER (QM-3). Two NO GO reasons, both N2. The product line at `N` is right on every input I sent (48 of 48 refused); what is missing is tests.
2. **Suites and dependants at `N`, beside main's crypto and proto:** all green. Roster, proto and crypto 356/0/0; audit and audit-host 417/0/18; the daemon, never run before with the lane's roster, 395/0/2. `fmt` and `clippy` clean.
3. **Red script whole:** 122 rows RED, 4 GREEN, both refusals, green 265. The lane's two shared-log pairs (four rows) are RED by hand, each with its own compile line.
4. **Scope, merge commit and record:** two files changed, both in scope; no line under `src/` or in a `build.rs`; `X` is main plus the lane, byte for byte. Every run the READY rests on ran on the commit it names with a real compile of the tree it names; its times are ones this machine gives. One claimed time is wrong ("09:5x" for 09:44-09:45).
5. **Merge:** not ready, because of point 1 only. `main` read again at 11:33:40 is still `M`, already inside `N`. With `audit-notes` (`190b740a…`) the only conflict is at the end of `BACKLOG.md`; resolved in scratch, the merged tree passes 629/0/19.

## Facts (section 0)
- `N` 7c16ef9490c1ae8de99002eb24e9f5525c98c9ef; `H` 846fcbcc2470057c66cd98bc9afbd802502c7971; `D` 82617aeec08413eade5180d3596ca2eebd44e22b; `M` 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac; `AN` 190b740a40f5fed5a84cadeaf1ee7ae92a881c1e; `X` 5a81469bfaeec71a0f0bd689c92a70116d2258fa (parents `H`, `M`, 09:39:33); `T` 542657792e8c706ca9710812709cc5b4c3255a89 (09:41:43); `N` committed 09:44:05.
- `ls-remote` 10:30:02-10:30:04: roster-notes = `N`, main = `M`, audit-notes = `AN`. `H` and `M` are ancestors of `N` (rc 0, 0); `N` of `M` is not (rc 1, control).
- rustc 1.100.0 (0ef1bc386 2026-11-09), cargo from the project's toolchain through `Q/tools`, offline, `HOME` and `TMPDIR` in `Q`. `COAGENT_RED*` variables set: 0. `red-controls-roster.sh` and `env.sh` call no git.
- The longest socket path a daemon test of mine could make: at most 94 bytes (limit 103).

## Blind list and comparison
The blind list was complete at 10:32:54 and the AFTER-BLIND was first opened at 10:32:54 (one command wrote both, then printed the file). BL-1 to BL-8 are whole in `STATUS_QA_ROSTER_NOTES_2.md`. In short: BL-1 the new test and the inputs it does not hold; BL-2 wrong forms of the loop and its reader; BL-3 my mutants QM-1, QM-2, QM-3; BL-4 the merge commit; BL-5 the dependants; BL-6 the shared-log pairs; BL-7 the words; BL-8 the product itself on inputs the tests do not hold.
- **In the AFTER-BLIND, not in mine:** Y-P (one decider's reader), the (p1) figure and the other oddities of the lane's record, the committed links and the order's `STOP Q6` literal, the cross-effects of the existing variants, the timing-dependent daemon test, the missing red row.
- **In mine, not in the AFTER-BLIND:** removals in two different versions (QM-1), a removed observer (QM-3), a version that removes and adds at once, the reader taking the first entry at all deciders (QM-2, not run: near to Y-P, and the cap), a key offered in the other key's place, and BACKLOG (e)'s reach claim tested by a print.

## (D) Scope: TESTED, no N1
| check | result | control |
|---|---|---|
| `X N` / `X T` / `T N` | 2 / 1 / 1 paths, all in `<a2>` Scope | same filter over `D H`: 15 outside |
| `X`'s copies are byte prefixes of `N`'s | BACKLOG 471 049 of 475 090 B; test file 17 007 of 21 622 B | one flipped byte is caught |
| `+`/`-` lines under `src/` or `build.rs`, `X..N` | **0** | `D..H`: 191 in 7 files |
| roster `src` tree, `H` and `N` | equal, `8e6329f5…` | `tests` tree differs |
| `M..N` against `D..H` | the same 17 paths | one name dropped is caught |
| paths of those the round did not touch | 15 of 15 blob-equal at `H` and `N` | - |
| 30 protected sha256; `api_stability.rs` head | 0 differ; equal | `lib.rs` differs |
| ids equal `H`/`N` (5) and `M`/`N` (7) | all equal | `tests` differs |
| `pub` lines `D..N`; `unsafe` `X..N` | 0; 0 | planted lines hit |
The differential was not needed.

## (X) The merge commit: TESTED by read verbs, no N1
Parents `H`, `M`. `M..X` = `D..H` (17 paths), `H..X` = `D..M` (40). 16 blobs equal `H`'s, 39 equal `M`'s. `BACKLOG.md` = `M`'s 462 494 bytes + the lane's 8 555 = 471 049 (two flipped-byte controls caught), no marker (planted control found). `X^{tree}` = `82e561f03927a58181621188ab6aa5452edee79b` = my own derivation: `M`'s listing with the lane's 16 paths and the computed BACKLOG blob, hashed in Python; the same builder gives `H`'s and `M`'s trees exactly. The message is the ordered line and the tool's trailer.

## (M) Mutants: TESTED. NO GO, N2, twice
Each in its own archive of `N`, one edit, own empty target, the whole crate with `--no-fail-fast`. Each log holds 67 `Compiling` lines naming its own tree.
| mutant | edit | start-end (s) | result | expected | grade |
|---|---|---|---|---|---|
| X-9 | the loop takes the first removal only (by text from `x9.diff`) | 10:38:04-10:40:00 (116) | 264/1: `rn_h` at `:569:5`, the six "removed second" labels | the same | **KILLED**, (a) |
| Y-2 | the loop takes two | 10:40:20-10:42:15 (115) | 265/0 | survives | **SURVIVES**: Major, (b) |
| Y-L | the loop takes the last only | 10:42:35-10:44:34 (119) | 264/1: `rn_h` `:569:5`, the six "removed first" labels | the same | KILLED, (b2) |
| Y-P | `propose` reads the first entry only | 10:44:54-10:46:47 (113) | 264/1: `rn_h` `:569:5`, the two "propose … second" labels | the same | KILLED, (c) |
| **QM-1** (`y4`) | the carried record is cleared on a version that removes somebody | 10:47:07-10:48:59 (112) | 265/0 | survives | **SURVIVES: N2**, (e) |
| **QM-3** (`y5`) | an entry is recorded only if it was a guest | 10:49:19-10:51:10 (111) | 265/0 | survives | **SURVIVES: N2**, (e) |

**Probe** (`M/qa_rn2_probe.rs`; every removed device's signing-key twin and Noise-key twin, asked at the three deciders, with a fresh candidate accepted as the control; own empty target each):
| input | `N` (p1) | Y-2 (p2) | QM-1 (p3) | QM-3 (p4) |
|---|---|---|---|---|
| one version removes three, not in key order | 18 refused | **third device back, 6 of 18** | 18 refused | 18 refused |
| version 3 removes A, version 4 removes B | 12 refused | 12 refused | **A back, 6 of 12** | 12 refused |
| a removed observer | 6 refused | 6 refused | 6 refused | **back, 6 of 6** |
| one version removes two and adds one | 12 refused | 12 refused | 12 refused | 12 refused |

"Back" means: the starter's intake and the deputy's intake answer `Ok(ProposalId(…))`, and `propose` signs. `N` itself refuses all 48, so RULED 2 (h) does not apply.
- **QM-1 is reachable in ordinary use:** remove one device today and another tomorrow. The tests that follow a record across later versions (`rn_f`) go through an invite, a role change and others, never a second removal. It is not a count cap (RULED 2 (b)): it bounds nothing within a version.
- **QM-3 is reachable:** an observer is a member, can be removed, and its keys can be offered again. Every `rn_` test removes a guest.
- **Reach run** (a print in `check_transition`, whole crate): a version removing more than one entry is met by `rn_h` alone (3 lines, its three chains).
- **These two gaps are older than this round.** The first check's mutants did not meet them and the fix order did not ask for them; the lane built what it was told to build.

**Cross-effects** (the existing red variants on `rn_h`, by hand in `Q/n`, own empty target, own compile line and banner; 12:31:55-12:38:41, 6 to 7 s each). Each is red at `:569:5` with exactly the labels the order reasoned: `removed_keys_not_carried` all twelve; `intake_removed_by_id_only` the starter's four; `deputy_intake_removed_by_id_only` the deputy's four; `propose_removed_by_id_only` the four of `propose`. No finding.

## (S) Suites
**T1** (10:35:21-10:37:43, 142 s, `Q/tn`): fmt 0, clippy 0, suite 0, list 0. 40 result lines: 356 passed, 0 failed, 0 ignored (roster 265, proto 7, crypto 84). From-empty build in the blind part: 9.18 s, 78 `Compiling` lines, all three crates naming `Q/n`. `rn_h_…` ok, its 12 `RN-H` lines all `CandidateRemoved`. No panic line. One warning (`rand_core`, unused workspace dependency), three times. Test names: 272 at `N`, 271 in the first check's list; `N` minus `H` = `rn_h_…`; `H` minus `N` empty (planted name caught). No N3, no N6.
**T2, dependants** (`Q/tnd`; every `coagent-*` compile line names `Q/n`):
| run | start-end (s) | result lines | passed / failed / ignored |
|---|---|---|---|
| workspace bins; audit and audit-host | 11:08:17-11:33:16 (1499) | 57 | 417 / 0 / 18 (the first check's figures at `H`) |
| daemon | 11:33:36-12:05:12 (1896) | 86 | 395 / 0 / 2 |
No panic line, no test run again, `M` not needed, no daemon or relay left behind. The timing-dependent `gb_c_…` test passed. No N3.

## (R) Red script: TESTED, no N4
**By hand, each in its own empty target, 67 `Compiling` lines, the banner naming its control:**
| row | control, test | s | first panic |
|---|---|---|---|
| :161 | `removed_keys_not_carried`, `rn_a_…` | 6 | `rn_removed_keys.rs:78`, "a removed device's signing key came back through a proposal" |
| :162 | the same, `rn_f_…` | 9 | `:266`, "the record was lost after an invite" |
| :163 | `intake_removed_by_id_only`, `rn_a_…` | 7 | `:78`, as :161 |
| :164 | the same, `rn_b_…` | 6 | `:105`, "a removed device's Noise key came back through a proposal" |
Each is the test's own check of the row's property; all four conditions of the script's rule hold by my program.
**Whole, once** (`Q/c`, 11:00:50-11:06:07, 317 s): exit 0; 122 rows RED in the script's order; 4 `EQUIV` GREEN with both `property:` lines (84 approvals, 0 and 12 refused); release build and unknown name refused; `GREEN: 265 tests ok` = T1's 265; 31 green binaries, all under `Q/tc`; `Cargo.lock` unchanged. Six pairs share a log; in five the second row's log holds no compile line, in the sixth (`crowded_kept_for_non_guests`, rows not adjacent) it does. A Note against the script's rule (BACKLOG holds it).

## (W) Words: READ, with my runs. No N5
By program, every added line is the order's own text (a planted line is caught), so a fault there is the coordinator's.
| sentence (short) | evidence | verdict |
|---|---|---|
| BACKLOG (a): 10 / 12 / 28 at the three seeds, from the lane's logs, equal to the check's | the lane's logs read by my program (+1 control); first verdict (P) | true |
| (b): the test was shown RED under the check's mutant, green without it | lane log (p2); my X-9 run and T1 | true |
| (b): no red variant and no row names it | `build.rs` and script at `N` | true |
| (c): six pairs; two added by the lane | my count over the script | true |
| (c): "found each second log holding no compile line" | first check's own `red_whole/` logs and mine: five of six | **wider**: coordinator's text |
| (c): the check graded the two pairs by hand, each with a compile line | first verdict (R); mine above | true |
| (d): MK1 to MK4, each shown by a control | first verdict (F) | true as a report of that check; not re-run |
| (e): no generated version removed two entries; nor did the tests reach it until `rn_h` | first verdict (F); my reach run for the tests | true |
| (e): no drawn identity recorded; no conflict without a holder | first verdict, finding 9 | true as a report; not re-run |
| test comments: `ids` sorts, A's key id is the lower; which chain applies what | `common/mod.rs` `ids`; `chain_of`, `session_at` | true |
| test comment (h): "the record takes both" | T1, X-9, Y-L | true |
| message of `T`: both devices' keys refused at the three deciders | T1, Y-L, X-9 | true |
| message of `N`, message of `X` | the diff | true |
Absolute words in added lines: "only" (the file's append rule), "every" (a quotation of the record's doc), and "no"/"nothing" + noun in the entries above; none claims protection.
**STATUS corrections:** `:63` and `:151` now read 10 / 12 / 28 and 10 / 14, 109 / 109 / 108 and 110 / 110 / 109, as the lane's logs do; `:168` corrected. Above the ADDENDUM-2 heading none of the false figures is left (controls fire).

## (E) The lane's record: READ and `stat`. No N8
The run table, row by row with log births, compile lines, binaries and trees, is in STATUS ("RUN TABLE OF (E)"); its data in `E/`. The runs the READY rests on:
| run | claimed | log birth-change | compile of the named tree | my run of the step | mark |
|---|---|---|---|---|---|
| (p1) at `T` | 09:41:50 | 09:41:50-09:41:53 | 56 lines, `<wt>`; 2.92 s | T1: `rn_removed_keys` 8 of 8 | LOOSE: HEAD and a clean tree not recorded |
| (p2) X-9 | 09:42:40-48 | the same | 67 lines, `mut/x9`; 7.86 s, empty target | X-9: the same line, the same six labels; 9.62 s | SHOWN |
| (b) fmt, clippy, list | "09:5x" | 09:44:46-09:45:07 | list: proto and roster, `<wt>`; clippy reused 09:41:18's | T1: 0, 0, 272 names | LOOSE: the time is false; clippy's compile is older than `N` (`T..N` is BACKLOG only) |
| (c) suite | 09:46:03-09:48:06 | the same | 14 lines, `<wt>`; 5.59 s | T1: 356/0/0 | LOOSE: clean tree not recorded |
| (d) red script | 09:48:37-09:53:44 | the same | 118 of 123 row logs, `<wt>` | whole: the same totals | LOOSE: clean tree not recorded |
No run is NOT RUN or CONTRADICTED. (p1)'s binary was rebuilt by (d) at 09:51:57, which proves nothing either way. Each LOOSE run is confirmed by my own: Notes.
**Times.** Lane suite 123 s, mine 142 s; red script 307 s, mine 317 s; X-9 build of one test target 7.86 s, mine of all targets 9.62 s. (p1)'s 56 crates in 2.92 s looked odd; my four single-target builds of 67 crates from empty took 4.99, 9.04, 5.91 and 5.47 s, so it is a time this machine gives.
**The `STOP Q6` not raised:** the lane met four "Directory loop detected" lines from `diff -r`; my plain `diff -r` of two archive copies prints the same four, for two links the repository commits, and the one hunk. That is all of it. A Note on the record; the order's literal could not hold.

## (G) Merge readiness
Refs read 11:33:40-11:33:43: `main` `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (= `M`), `audit-notes` `190b740a40f5fed5a84cadeaf1ee7ae92a881c1e` (= `AN`).
- **Tree A is `N` itself** (`main` is an ancestor, rc 0); its tests are (S)'s.
- **Tree B = `N` with `audit-notes`** (not landed, rc 1; built on `D`, rc 0). Shared path: `BACKLOG.md` only. Scratch repository with no remote; the three commits' trees equal the project's for `D`, `N` and `audit-notes`; merge base = `D`. One conflict, `BACKLOG.md`, one hunk at line 2306, base part empty, 234 lines of the lane's side (main's among them) against 5. Resolved by program, `audit-notes` first: 2 544 lines = 2 310 + 2 513 - 2 279; no marker; `D`'s, the lane's and `audit-notes`' lines each a subsequence; no foreign line; both controls fail a proof. Merged tree `876b6274be5f1007901c2bbcb4cff006378bdaed`.
- Its tests (roster and audit, 12:05:34-12:26:15, 1241 s, own empty target): 86 result lines, **629 / 0 / 19**. Roster 265, as in T1.

## (N) Names: TESTED, no N7
131 non-empty added lines of 133 (`git diff -U0 X N`, lines beginning `+`) and the three messages. Hits: two ordinary words that contain a short folder name, and the tool trailer in each message (allowed by the order). Id and credential shapes: 0 in the added lines. Both planted controls fire.

## The first check's findings
| # | finding | the order asked | my runs show | state |
|---|---|---|---|---|
| 1 | no test holds every entry of one version (X-9) | one two-removal test | X-9 and Y-L killed by it; Y-2 survives; QM-1, QM-3 survive beside it | CLOSED as named; the wider property is NOT held |
| 2 | false reach figures in STATUS | correct from the logs | corrected, equal to the logs | CLOSED |
| 3 | the same in BACKLOG | an appended correction | appended, true | CLOSED |
| 4 | `use` line outside the grant | record it | recorded | OUT OF THE ROUND |
| 5 | "None raised" | correct it | corrected | CLOSED |
| 6 | loose run table | name logs, run on commits | logs named for every cargo run; program steps have none | CLOSED with a Note |
| 7 | the red script's RED rule | BACKLOG | recorded; unchanged | OUT OF THE ROUND |
| 8, 9 | comparer masks; harness gaps | BACKLOG | recorded | OUT OF THE ROUND |

## Points to weigh
- **(a) The NO GO reason.** X-9 is killed by the new test alone, with the six "removed second" labels, at the three deciders. Y-L and Y-P are killed on the labels expected. Y-2 survives (a third device comes back). QM-1 and QM-3 survive and are the new reasons.
- **(b) Suites and dependants.** 356/0/0; 417/0/18; 395/0/2. No red to place.
- **(c) The reds.** All rows RED. `rn_h` still has no row, so no whole run of the script shows its red; mine under X-9 is the second time it was seen red under that mutant.
- **(d) Scope and the merge commit.** Clean, by program.
- **(e) Words and record.** One sentence wider than its evidence, the order's own. The lane's runs ran.
- **(f) Merge.** Tree A is `N`; tree B conflicts only at the end of `BACKLOG.md` and passes.

## Findings against the lane
| # | grade | where | finding | reproduction | fix |
|---|---|---|---|---|---|
| 1 | **Blocker, N2** | `crates/coagent-roster/src/lib.rs:998-1013`; tests `rn_removed_keys.rs` | No test holds removals in two different versions. With the record cleared on a version that removes somebody (QM-1) the crate passes 265/0 and the device removed earlier comes back at the three deciders | apply `M/y4.diff` to a copy of `N`, add `M/qa_rn2_probe.rs` under `crates/coagent-roster/tests/`, `cargo test -p coagent-roster --test qa_rn2_probe -- --nocapture` | a test where version n removes A and version n+1 removes B, asserting `CandidateRemoved` for A's and B's signing-key and Noise-key twins at the starter's intake, the deputy's intake and `propose` |
| 2 | **Blocker, N2** | `lib.rs:1001-1008`; the same tests | No test removes an observer and offers its keys. With only guests recorded (QM-3) the crate passes 265/0 and a removed observer comes back at the three deciders | the same with `M/y5.diff` | the same assertions for a removed observer |
| 3 | Major | `lib.rs:1000`; `rn_removed_keys.rs:465-573` | `rn_h` pins two removals in one version, not every one: with `take(2)` (Y-2) the crate passes 265/0 and the third device comes back | the same with `M/y2.diff` | one version removing three devices, better out of key-id order |
| 4 | Note | lane STATUS `:248` | Closing (b)'s time is written "09:5x"; its files say 09:44:46-09:45:07, before (c) | `stat` | write times from `date` |
| 5 | Note | lane STATUS `:206`, `:248-262` | (p1), (b), (c), (d): the record does not show the worktree clean at the commit (LOOSE; my runs confirm each) | read | print `rev-parse HEAD` and the porcelain status into each log |
| 6 | Note | lane STATUS `:188`, `:215`, `:234-246`, `:264` | the program steps have no log, and some a time pattern only (my (D), (X), (W), (N) stand in their place) | read | one log for each step |
| 7 | Note | lane STATUS `:208`, `:280` | the order's `STOP Q6` on extra `diff` output was not raised; the lane said so and why | plain `diff -r` of two archives | none; see the coordinator's finding 3 |

## Findings against the coordinator
1. The fix order sketched a two-removal test and no more, so Y-2 survives; the first verdict's fix text named two as well.
2. The same order and the first check's closed mutant set left the record across two removing versions (QM-1) and a removed observer (QM-3) unheld. The order said the fix was one test of one shape.
3. `<a2>` (p2): "any other `diff` output: `STOP Q6`" cannot hold on a tree with two committed links that `diff -r` follows.
4. `<a2>` Item 4 (c), copied word for word into BACKLOG: "each second log holding no compile line" is true of five of the six pairs; the first check's own `red_whole/crowded_kept_for_non_guests.gate_return_a5.log` holds one. Its verdict says "in each pair" too.
5. `<a2>` departure 8: the new test has no red row, so no whole run of the script shows its red.
6. `<a2>` departure 6: the READY rested on no run of a crate that builds on the roster.

## Merge readiness
**Not ready: NO GO on N2 (findings 1 and 2).** Closed fix list:
1. A test of two removals in two versions (finding 1).
2. A test of a removed observer (finding 2).
3. With them, one version removing three devices (finding 3, the landing item of the coordinator's ruling).
All three fit one helper and tests appended to `rn_removed_keys.rs`; no product line needs to change. After that, run again: QM-1, QM-3 and Y-2 (each must be killed), X-9 and Y-L, the roster suite, and the red script whole. If only that test file changes, (D)'s proof that no `src/` line moved stands in for the dependants.
If `main` or `audit-notes` has moved by the landing, the merge-in must run again: the roster, proto and crypto suites, the dependants if a crate they build on changed, the red script whole, and the `BACKLOG.md` resolution with its proofs.

## For the owner, in plain words
- **What the round changed for you:** nothing in how the product behaves. It added one test, so that removing two devices at once is now checked for both of them.
- **What is still not protected:** the product does the right thing today in every case I tried. But two ordinary cases have no test: removing one device now and another later, and removing somebody who was only watching. If a later change broke either, a removed device could be proposed again and nothing would warn us.
- **What nobody has seen:** this working in a real session between real machines, on Windows, or in the desktop app.

## What was NOT checked
A real session; the daemon in use by a person; Windows; the desktop app; `scripts/check.sh`; the differential, the release property, (A) and (W2), not re-run because no `src/` line changed; a removed signing key offered as a Noise key; a removal beside a role change or a limit change; more than three removals in one version; anything landing on `main` or `audit-notes` after (G)'s read; the workspace's other suites (cli, relay, policy, ipc, hook, mcp).
No cell or step was cut for time.

## Own deviations
- The first STATUS line about the mutant trees gave a typed time (10:36-10:38); corrected from the folders' births (10:35:43-10:35:55).
- The red-row counter first missed six rows whose test names hold `::`; corrected once, its control fires.
- The four hand rows and the whole red script ran before the probes (the brief's order puts the probes first); one heavy run at a time throughout.
- Mutant folders are named `yl`, `yp`, `reach` beside `x9`, `y2`, `y4`, `y5`.
- The end-of-run leftover check also matched my own waiting shells; those lines stand in STATUS. None was a test, a daemon or a relay.
- Three slot waits: 10:55-11:00, 12:26-12:31, 12:33-12:38.
- The manifest was written by a subshell that did `cd` into the evidence folder; the brief allows `cd` only inside `Q`. It wrote `MANIFEST.sha256` there and nothing else.
- No STOP was raised. No run was void.

## Evidence
Folder `gate_roster_notes_2_tests/`: `D/`, `X/`, `M/`, `S/`, `R/`, `W/`, `E/`, `G/`, `N/`, and `MANIFEST.sha256`.
**Stored as `.hex`:** `G/conflicted_BACKLOG.md.hex`, the conflicted copy of the trial merge, because it holds git conflict markers; the sha256 of its raw bytes is beside it. The planted controls (a marker, a user name, a host name) were not stored.
**`Q` = `/private/tmp/qrn2-7c16ef9`** holds 5.6G: trees, targets and logs. Its `tools/tmp/` holds key files the daemons made; nothing was copied from there but the red script's row logs. A restart empties `/private/tmp`: the logs are in the evidence folder, so no graded result needs a re-run; only the built trees would be gone.

# Appendix A: the blind list, as written in STATUS
### BLIND LIST (2026-12-12 10:32:54)
File list, `git diff X N --name-only` with --numstat (own command):
    21	0	BACKLOG.md
    112	0	crates/coagent-roster/tests/rn_removed_keys.rs
- BACKLOG.md: OWNED (`<lb>` section 4 "`BACKLOG.md` ... append only"; 21 added, 0 removed).
- crates/coagent-roster/tests/rn_removed_keys.rs: OWNED (`<lb>` section 4 "new `crates/coagent-roster/tests/rn_*.rs`"; 112 added, 0 removed).
- OUTSIDE: none.

BL-1 (covers (1)): the one added test, `rn_h_one_version_removing_two_devices_records_both_at_the_three_deciders`, with its fixture `two_removal_world`.
  Property named: both devices one version removes are in the record, at the starter's intake, the deputy's intake and `propose`.
  Fixture: r1 v0; r2 adds v1 (deputy), v2 (P), v3 (A), v4 (B); r3 removes A then B; r4 grants 6, 7 to v1. Starter's chain r1..r3; deputy's chain starts at r2 (first listed), applies r3, r4; P's chain starts at r2, applies r3. Every chain applied the removing version, none started after it.
  Assertions before the last: `gone == [v3, v4]`; `ProposalIntake::new`/`DeputyIntake::new` unwraps; three fresh-candidate `is_ok`. None depends on the record in the refusing direction, so a missed record does not stop the test before the final `missed.is_empty()`; a record that refuses too much stops at a fresh check.
  Ways to pass while wrong: key-id test: no (each twin's key id is the hash of a new pair). Member-key tests: no (v3, v4, v9, v10 are not members); and the deputy error would be CandidateKeyInUse, not CandidateRemoved. Clock: `t0()` feeds only pending expiry; a fresh intake per twin, so no clock reach. Order: removal order equals key-id order (ids sorted), so "first removed" and "lowest key id" cannot be told apart by it.
  Inputs of the property NOT held: three or more removals in one version; two removals in two DIFFERENT versions (nobody in the crate twins both); a removed OBSERVER (every rn_ test removes a guest); a version that removes and adds at once; removal order against key-id order; a removed key offered in the other key's place (signing key as Noise key); a chain that starts at a later version (rn_e holds that as a limit).
  Shown by: (M). 
BL-2 (covers (2)): wrong forms of the loop in `RosterChain::apply_with_report` (lib.rs:996-1013) and the reader `removed_key_seen` (lib.rs:517-521) the new test would NOT see:
  (a) bound of two or more removals per version (`take(2)`): reachable, `check_transition` (lib.rs:1027-) has no bound on `next.removed[cur.len..]`; with cap 8 and the starter not removable, up to 7 in one version. Family of RULED 2 (b).
  (b) the record REPLACED, not extended, on a version that removes (carry only when a version removes nothing): reachable by remove A in version 3, B in version 4, then a twin of A. No test of the crate twins two devices removed by different versions (grep: `CandidateRemoved` in tests only in rn_removed_keys, intake, deputy_intake, qa_r2_m3, gate_return_a3 and an admission class; each with one removal).
  (c) a removed OBSERVER's keys not recorded: reachable; no test twins a removed observer.
  (d) the record skipped when the same version adds a member, changes a role or moves the limit: reachable; not held.
  (e) reader reading only one record entry (first or last in key-id order): the new test DOES see both.
  The three deciders' calls: intake.rs:488, deputy_intake.rs:305, proposal.rs:357, each passing (sign_pub, noise_static) in that order.
BL-3 (covers (3)): my mutants, all in crates/coagent-roster/src/lib.rs, anchors counted 1 by Python at N:
  QM-1 "replace on a removing version": anchor `                for k in removed {\n` -> `                if !removed.is_empty() {\n                    valid.removed_keys.clear();\n                }\n                for k in removed {\n`. Attacks "carried from the held version, PLUS". Expected: SURVIVES (no test removes in two versions and then twins the first).
  QM-2 "reader reads the first entry only": anchor `            .values()\n            .any(|(n, s)| s == sign_pub || n == noise_static)\n` -> `            .values()\n            .take(1)\n            .any(|(n, s)| s == sign_pub || n == noise_static)\n`. Attacks "Whether ... a key of AN entry". Expected red: rn_h at its last assert (rn_removed_keys.rs:569, `missed.is_empty()`), six labels, all "the device removed second" (signing and Noise at each decider); nothing else red. This one the round should catch.
  QM-3 "a removed observer is not recorded": anchor `                        .find(|m| &m.key_id == k)\n` -> `                        .find(|m| &m.key_id == k && m.role == Role::Guest)\n`. Attacks "of EVERY entry this version removes". Expected: SURVIVES.
  None bounds how many of one version's removals the loop takes.
BL-4 (covers (4)): the merge commit X (parents H, M). main brought 39 paths less or more: BACKLOG.md, apps/desktop (client, commands, lib, link, 14 test files, ui), coagent-cli (README, args, identity_file, 2 tests), coagent-crypto (build.rs, channel_map, lib, pairing, pake, 2 tests), coagent-proto/src/handshake.rs, coagent-relay (red-controls/run.py, 2 tests), docs/CRYPTO-GLUE.md, scripts/red-controls-pair.sh (counted by program in (X)). Of the crates roster, audit, audit-host and daemon build on: proto (handshake.rs) and crypto changed, and for the daemon relay (tests only). Shown as `H` + `M` and nothing else: path sets, blob equality per side, BACKLOG prefix/suffix, and X's tree id derived in Python (hash only) from ls-tree of M overlaid with H's lane paths and the computed BACKLOG blob; control: the same builder gives H's and M's tree ids from their own entries.
BL-5 (covers (5)): dependants. audit builds on proto, crypto, roster; audit-host on audit, proto, crypto, roster; daemon on proto, crypto, roster, relay, ipc, policy, audit, audit-host. Tree ids: audit, audit-host, daemon, ipc, policy equal at N, H, M, D. Against H: crypto, relay, proto, roster (tests only) differ. Against M: only roster and proto (envelope.rs `///` lines) differ; crypto, relay, cli equal. Daemon tests start coagentd, coagent, coagent-mcp, coagent-hook and (by the daemon) coagent-relay from the target's debug folder: `--workspace --bins` first. Plan: red at N -> alone at N -> alone at M. Green at M and red at N = the lane (roster src, the only code path that differs); red at both = main or older; green alone at N = time or load.
  Could break: a daemon test that compares ValidRoster Debug text, or a changed error. Seen in T2.
BL-6 (covers (6)): by program over the script at N: 122 ROWS (114 at D), 4 EQUIV; six pairs share name AND target; the lane added two: `removed_keys_not_carried` x rn_removed_keys (rn_a, rn_f) and `intake_removed_by_id_only` x rn_removed_keys (rn_a, rn_b). RED rule: exit not 0, "test <t> ... FAILED", the banner, the row's text. For the second row cargo reuses the build and replays the build-script warning, so the banner stands without a compile line, and the log overwrites the first row's. I grade each of the 4 rows in its own empty target, its own log, compile line plus banner, first panic line laid against: rn_a :78 ("...signing key came back..."), rn_f :266 ("the record was lost after an invite"), rn_a :78, rn_b :105 ("...Noise key came back...").
BL-7 (covers (7)): the words the round added.
  W1 correction note: 10 / 12 / 28 at the three seeds "read from the lane's own run logs at its head and equal to the independent check's runs": false if the lane logs or the first check's reach tables print other counts.
  W2 "shown RED under the independent check's mutant ... applied by hand ... and green without it": needs a lane log of that mutant's run; my X-9 run. "no red variant and no row ... names it": grep of build.rs and the script.
  W3 "a red variant would add a line under src": true by the cfg form; build.rs too.
  W4 "six pairs", "Two of the six pairs were added by lane": my count says yes. "found each second log holding no compile line": first check's record; my whole run.
  W5 comparer MK1-MK4: only the first check's evidence shows it.
  W6 "no generated version removed two entries and neither the differential nor the tests reached that input until the fix round's test": "the tests" is wide; false if any older test applies a version removing two. Shown by a probe line in `check_transition` in a copy.
  W7 test comments: "`ids` sorts by key id, so A's key id is the lower" true (common/mod.rs ids); "(the record's doc: the keys of "every entry this device's chain SAW removed")": quote of lib.rs:455; "the record takes both ... at the starter's intake, the deputy's intake and `propose`"; "P is first listed in r2; r3 applied", "v1 is first listed in r2; r3 and r4 applied": chain_of / session_at.
BL-8: the product at N itself on inputs the tests do not hold: three and seven removals in one version, removals in two versions, a removed observer, a removal beside an addition, reversed removal order. If any twin is accepted at N at a decider, the product is wrong (RULED 2 (h)). Shown by my probe file. Read: the loop has no such limit, so I expect every one refused.
Blind list complete: 2026-12-12 10:32:54
AFTER-BLIND file first opened: 2026-12-12 10:32:54

# Appendix B: the run table of (E), as written in STATUS
### RUN TABLE OF (E) (written before the first heavy run after the blind part; my reads of `<lsw2>/logs` at 10:33-10:36; E/E_stat.txt, E/E_content.txt)
Commit dates: X 09:39:33, T 09:41:43, N 09:44:05; push 09:54:44 [S:287]. Every cargo run was in one target, `<lsw2>/target` (born 09:41:27), but (p2)'s own `mut/tx9` (born 09:42:40).
| run (S line) | claimed time, commit | log, birth / change | compile of the named tree | binaries | tree: shown / not shown | output against the commit | mark |
|---|---|---|---|---|---|---|---|
| fmt+clippy before T (:204) | 09:41:18-39, the tree T then recorded | t_fmt_clippy.log 09:41:18 / 09:41:39: after X, before T | 26 Compiling + 41 Checking, the 3 coagent crates in `<wt>`; empty target; 15.33 s | none | `<wt>`; HEAD and clean state not in the log | exit 0s | SHOWN as a pre-commit run (not a READY run) |
| (p1) (:206) | 09:41:50, T | p1_… 09:41:50 / 09:41:53: after T | 56 Compiling, roster/proto/crypto in `<wt>`; target reused from clippy (check artefacts only); 2.92 s | 1 path, now born 09:51:57 = rebuilt by (d)'s green run: neither proof nor disproof | log prints no HEAD and no clean state | 8 passed, 12 RN-H; names = T's 8 tests (one name line is split by RN-H text) | LOOSE: clean tree / HEAD not recorded |
| (p2) (:207-213) | 09:42:40-48, archive of T + X-9 | p2_… 09:42:40 / 09:42:48: after T | 67 Compiling, all in `mut/x9`; empty target; 7.86 s | 1 path, born 09:42:47, inside the window | `mut/x9`, `mut/clean` born 09:42:02; made by `archive T` (STATUS) | 8 names = T's; 7/1, :569:5, six labels | SHOWN |
| Closing (b) (:248-250) | "09:5x" (a pattern), N | b_fmt_clippy_list_N.log 09:44:46 / 09:44:55; b_list_N.txt 09:44:55 / 09:45:07: the files put it at 09:44-09:45, before (c) | clippy: 0 lines, 1.79 s, artefacts reused from the 09:41:18 run (T to N changes BACKLOG only); --list: 2 Compiling (proto, roster) in `<wt>` after N | 32 paths, 31 rebuilt 09:51:56-58 by (d) | log prints HEAD = N; clean state not recorded | 272 names = list_h + rn_h | LOOSE: time false; clippy's compile predates N |
| Closing (c) (:252-255) | 09:46:03-09:48:06, N | c_suite_N.log same times: after N | 14 Compiling, crypto + roster in `<wt>`; proto from (b)'s list build; 5.59 s | 37 paths: 36 born 09:46:05-08 in its window, proto's 09:44:57 = (b)'s | HEAD = N printed; clean state not recorded | 40 result lines, 356/0/0, rn_h present | LOOSE: clean state not recorded |
| Closing (d) (:257-262) | 09:48:37-09:53:44, N | d_red_whole_N.log same times: after N | its own log has none by design; 118 of 123 row logs hold the `<wt>` roster compile line, born 09:48:38-09:51:55 | green.log's, in `<lsw2>/target` | HEAD = N printed; clean state not recorded | 122 RED, 4 GREEN, 265 | LOOSE: clean state not recorded |
| program steps: A3/A4 (:197-198), (p3) (:202, :241), Scope/S2 (:238-240), Closing (a) (:243-246), listdiff (:250), Item 3 counts (:216-217), (e) scan and words (:264-266) | "09:4x", "09:5x" or no time | no log; helper files and scratch copies exist (p3/ 09:40 and 09:44, prot/ 09:44, scan/ 09:39 and 09:54) | - | - | - | their figures equal my (D), (X) so far | record slips (no log / no time); the file times bear out the order |
No overlap: the windows follow one another. No lane run is marked NOT RUN or CONTRADICTED.
