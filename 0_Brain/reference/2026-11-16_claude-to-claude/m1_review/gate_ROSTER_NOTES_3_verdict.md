VERDICT: GO WITH NOTES — head 8424e22b12a3de50cd2cb4b4cd54090385a6c95d
Two seats of one name made this check; the second took over at the by-hand row :162 after the first seat's session ended.

## BLUF
1. **The gap that failed the lane twice is closed.** QM-1, QM-3 and Y-2 each now die at the test the round added for it (`rn_i`, `rn_j`, `rn_k`), at that test's last assertion, at all three deciders. Other wrong forms still pass every test: six of six new ones I tried, all on older code (Notes 2 to 7).
2. **One Major, in the product itself, older than this round:** a removed device's signing key offered in the place of the Noise key is accepted at the starter's intake, the deputy's intake and `propose`. Each key in its own place is refused, 186 of 186.
3. **Suites and red script at `N3`:** roster, proto and crypto 359/0/0; `fmt` and `clippy` clean. Red script whole: 122 rows red, 4 green, both refusals, 268 green; the lane's four shared-log rows red by hand. The round changed no product line, so the second check's runs of the crates built on the roster stand.
4. **Scope and record:** two files changed, both owned. Every run the READY rests on ran on its commit; one (`clippy`) is loosely recorded and mine confirms it. Its times are ones this machine gives.
5. **Merge:** with `main` (`7034b233…`) and with `audit-notes` (`77bac8fe…`), read 17:43:40, the only conflict is at the end of `BACKLOG.md`. Resolved in scratch, both joined trees pass every test run on them, the daemon's included.

## The check itself
Two seats of this name made it. The first began at 15:10:09 and ended with its terminal session between 16:43:39 and 16:44:36; the second took over at 17:30 under ADDENDUM-1, at the by-hand row :162. The first seat's results below were graded again by the second from its logs, not from its STATUS. Every scratch tree was proved against a fresh archive of N3 before it was used again.

## Facts (section 0)
- `N3` 8424e22b12a3de50cd2cb4b4cd54090385a6c95d (parent `T3`, 13:58:31); `T3` 2405b13356e907f9e2631c40072a33b1416d1634 (parent `N`, 13:42:03); `N` 7c16ef9490c1ae8de99002eb24e9f5525c98c9ef; `M` 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac; `D` 82617aeec08413eade5180d3596ca2eebd44e22b; `H` 846fcbcc2470057c66cd98bc9afbd802502c7971: each a commit.
- `ls-remote` 15:10:09-15:10:12 and again 17:30:42-17:30:45: `roster-notes` = `N3`, `main` = 7034b233cfd781eec5802c97550e67fd95d0bacb (the coordinator's `MI`, not `M`), `audit-notes` = 77bac8fe342578f5c97a4aa2c2ad16d639d9a031.
- `N` and `T3` are ancestors of `N3` (rc 0, 0); control `N3` of `N` rc 1. The lane's STATUS ends with `N3` and `READY FOR QA ROSTER-NOTES`.
- rustc 1.100.0 (0ef1bc386 2026-11-09), offline, `HOME` and `TMPDIR` in `Q`; `COAGENT_RED*` variables 0.

## Blind list and comparison
Complete 15:12:54; AFTER-BLIND first opened 15:12:56. BL-1 to BL-8 stand whole in `STATUS_QA_ROSTER_NOTES_3.md`, lines 49-103. In short: BL-1 what the three tests hold, and twelve inputs (a)-(l) they do not; BL-2 wrong forms of the loop and its readers; BL-3 the five re-applied mutants; BL-4 O-1, O-2, O-3; BL-5 the words; BL-6 one helper shared by the three tests; BL-7 the shared-log pairs; BL-8 the record.
- **In the AFTER-BLIND, not in mine:** A-I's and A-J's exact shapes (mine named the inputs); the oddities of the lane's record; tree A as a join with `main`'s lock file; the line counts of both joins.
- **In mine, not there:** a later version removing two or more over a record that already holds somebody (O-1); a record that stops at three (O-3); a removed grant holder and the other slots; a chain starting between two removals; a device removed, invited again and removed again; the shared helper.
- **Held by both:** A-K. None of the AFTER-BLIND's mutants is the same edit as mine.

## (D) Scope: TESTED, passes, no N1 (15:13:22-15:13:23)
| check | result | control |
|---|---|---|
| `N N3` / `N T3` / `T3 N3` | `BACKLOG.md` and the test file / the test file / `BACKLOG.md` | a dropped name is caught |
| `M N3` against `D H` | 17 = 17, equal | a dropped name is caught |
| `N`'s two files byte prefixes of `N3`'s | 21 622 of 30 688 B; 475 090 of 477 464 B | a flipped byte is caught |
| lines under `src/` or in a `build.rs`, `N..N3` | **0** | `D..H`: 191 in 7 files |
| 11 tree and blob ids | equal | the test file differs |
| 30 protected sha256; `api_stability.rs` head | 30 equal; equal | `lib.rs` differs |
| `pub` / `unsafe` lines | 0 | 4 planted, 4 found |
So the second check's runs of the crates built on the roster still stand, and they were not run again at `N3`.

## (M) Mutants and probes: TESTED. No N2
Each in its own archive of `N3`, one edit, its own empty target, the whole crate; each log holds 67 `Compiling` lines, the crate's naming its own tree.
| mutant | the wrong form | start-end (s) | passed / failed | red at | grade |
|---|---|---|---|---|---|
| QM-1 | the record cleared on a version that removes somebody | 15:22:36-15:24:33 (117) | 267 / 1 | `rn_i` :708:5, the six "removed by version 3" | **KILLED** |
| QM-3 | only guests recorded | 15:24:53-15:26:47 (114) | 267 / 1 | `rn_j` :754:5, the six "the removed observer" | **KILLED** |
| Y-2 | the first two of a version | 15:27:07-15:29:01 (114) | 267 / 1 | `rn_k` :805:5, the six "third of three" | **KILLED** |
| X-9 | the first only | 15:29:21-15:31:15 (114) | 266 / 2 | `rn_h` :569:5 (six), `rn_k` :805:5 (twelve) | KILLED by both |
| Y-L | the last only | 15:36:56-15:38:52 (116) | 266 / 2 | `rn_h` :569:5 (six), `rn_k` :805:5 (twelve) | KILLED by both |
| A-I | cleared unless the version just before also removed somebody | 15:39:12-15:41:04 (112) | 268 / 0 | none | survives: Note |
| A-J | an observer recorded only when the record is empty | 15:41:24-15:43:18 (114) | 268 / 0 | none | survives: Note |
| A-K | the first three of a version | 15:43:39-15:45:40 (121) | 268 / 0 | none | survives: Note |
| O-1 (mine) | cleared on a version that removes two or more | 15:46:00-15:48:03 (123) | 268 / 0 | none | survives: Note |
| O-2 (mine) | nothing recorded when the same version adds somebody | 15:48:23-15:50:23 (120) | 268 / 0 | none | survives: Note |
| O-3 (mine) | the record stops at three | 15:56:03-15:57:57 (114) | 268 / 0 | none | survives: Note |
| Y-P | `propose` reads the first recorded entry only | 18:44:55-18:46:53 (118) | 265 / 3 | `rn_h` :569:5 (two, "removed second"), `rn_i` :708:5 (two, "removed by version 4"), `rn_k` :805:5 (four, first and third), all at `propose` | KILLED |
Labels and lines are exactly those written before the runs. No red was by crash, none needed a second run.

**Probe** (`M/qa_rn3_probe.rs`, 13 tests; 15:58:21-16:06:42). Each removed device's two keys, each under a stranger's other key, at the three deciders: 186 offers in 11 fixtures; a fresh candidate accepted each time as the control.
| copy | came back, of 186 | where |
|---|---|---|
| **`N3`** | **0** | - |
| A-I | 36 | a version between two removals (6 of 12); five then five (30 of 60) |
| A-J | 6 | a guest, then an observer (6 of 12) |
| A-K | 30 | four in one version (6 of 24); five then five (24 of 60) |
| O-1 | 36 | one, then two in one version (6 of 18); five then five (30 of 60) |
| O-2 | 6 | a removal beside an addition (6 of 6) |
| O-3 | 54 | four in one (6 of 24); four versions (6 of 24); five then five (42 of 60) |
So each survivor is a real difference on an input ordinary use can reach, and `N3` itself is right on all of them, also beside a role change, beside a limit change, for a removed grant holder, and for a device removed twice. A chain started after a removal accepts that device (2 of 2): the stated limit, no finding.
**The other key's place (p13), `P_p1.log` lines 231-236, at `N3` itself:** a removed device's SIGNING key offered as a NOISE key: starter's intake `Ok(ProposalId(0101…))`, deputy's intake `Ok(ProposalId(0202…))`, `propose` `Ok("SIGNED")`. Its Noise key offered as a signing key: `Err(BadCandidate)` at the three. A Major (RULED 2, row 1), not a NO GO.

## (S) Suites at `N3`: TESTED. No N3, no N6
| run | start-end (s) | result |
|---|---|---|
| build, from empty | 15:16:52-15:17:14 (22) | exit 0; 78 `Compiling`, the three crates naming `Q/n`; 21.53 s |
| `fmt --check` | 15:17:19-15:17:21 (2) | exit 0 |
| `clippy -D warnings` | 15:19:16-15:19:36 (20) | exit 0 |
| roster, proto, crypto whole | 15:19:56-15:22:03 (127) | exit 0; 40 result lines; **359 / 0 / 0** (roster 268, proto 7, crypto 84) |
| `--list` | 15:22:04-15:22:16 (12) | 275 names |
`rn_i`, `rn_j`, `rn_k` ok; their 12, 6 and 18 printed answers (and `rn_h`'s 12) all `CandidateRemoved`. No panic line. One warning, known (`rand_core`, unused workspace dependency), once a log. Names, as multisets: `N` minus `N3` empty; `N3` minus `N` the three new tests; a planted name is caught. Figures counted from the `test result:` lines.

## (R) Red script: TESTED. No N4
**By hand, each in its own empty target; 67 `Compiling` lines, one naming `Q/n`; the banner naming its control; exit 101:**
| row | control, test | start-end (s) | first panic |
|---|---|---|---|
| :161 | `removed_keys_not_carried`, `rn_a_…` | 16:17:42-16:17:51 (9) | `rn_removed_keys.rs:78:5`, "a removed device's signing key came back through a proposal" |
| :162 | the same, `rn_f_…` | 17:36:54-17:37:06 (12) | `:266:13`, "the record was lost after an invite" |
| :163 | `intake_removed_by_id_only`, `rn_a_…` | 17:37:26-17:37:31 (5) | `:78:5`, as :161 |
| :164 | the same, `rn_b_…` | 17:37:51-17:37:57 (6) | `:105:5`, "a removed device's Noise key came back through a proposal" |
All four conditions of the script's rule hold in each, by my program; each panic is the test's own check of the row's property.
**Whole, once** (`Q/c`, 17:38:17-17:43:40, 323 s): exit 0. 122 rows in the script's order, 122 `RED`, each with its row's text in its panic line; 4 `EQUIV` `GREEN`, with `property: 396 cases, 84 approvals, 0 refused approvals, 18 reused-roster-id cases (12 refused as IdCarriedByRoster)` and `property: 396 cases, 84 approvals, 12 refused approvals, 18 reused-roster-id cases (0 refused as IdCarriedByRoster)`; release build and unknown name refused; `GREEN: 268 tests ok`, (S)'s roster count. 123 row logs, all under `Q/tl/tmp/m3-roster/red`; every binary path in them, the green run's 31 included, is under `Q/tc`. `Cargo.lock` unchanged.
Six pairs of rows share a log. In five, the lane's two among them, the second row's log holds no compile line; in `crowded_kept_for_non_guests` it holds one. A Note against the script's rule (BACKLOG holds it), not against the lane. `rn_h`, `rn_i`, `rn_j` and `rn_k` have no red row, as the coordinator ruled.

## (W) Words: READ, with my runs. No N5
By program: the `BACKLOG.md` append (2 374 bytes, 6 lines, `3956ceaa…`) is byte for byte the order's block; the test part equals the order's without white space; both subjects are the order's. So the round wrote no sentence of its own.
| sentence (short) | evidence | verdict |
|---|---|---|
| BACKLOG: four tests have no red row | 0 rows name `rn_h` to `rn_k` (control `rn_a` 2) | true |
| BACKLOG: each held by, and shown RED under, a hand-applied mutant, green without it | X-9, QM-1, QM-3, Y-2; (S) | true |
| BACKLOG: "No red variant names those mutants" | `build.rs` 86-185 | true |
| BACKLOG: a row reusing `removed_keys_not_carried` needs no line under `src`, shows the record absent as `rn_a` and `rn_f` do, and shares a log | `lib.rs:996-997`; script :161-162; (R) | true |
| BACKLOG: why deferred; discovered | the order; the second verdict | true |
| correction note: five of six pairs without a compile line, the sixth, not adjacent, with one | (R); rows 55 and 60 | true |
| test comments: what each chain starts at and applies; what each world removes; the last version removes nobody | `chain_of`, `session_at`, the three worlds | true |
| comment (i): an earlier removal stays recorded after a later one | (S), QM-1, the probe | true of the code; the test holds one shape of it |
| comment (j): an observer's keys enter the record as a guest's do | (S), QM-3, the probe | true of the code; one shape held |
| comment (k): the record takes the three, out of key-id order | (S), Y-2 | true |
| message of `T3`: "the removed devices' keys refused at the starter's intake, the deputy's intake and propose" | (S); p13 | **wider**: true of each key in its own place. The order's words |
| message of `N3` | the diff | true |
No "never", "every", "only", "always" or "nothing" in an added line; seven "no" + noun, each in a row above.

## (E) The lane's record: READ and `stat`
The run table, as written in STATUS before the first heavy run after the blind part; I checked 11 of its logs again.
Commits: `T3` 13:42:03, `N3` 13:58:31, push 14:09:17-24. Windows follow one another: no overlap. Every cargo log holds an `exit=` line.
| run (`<ls>` line) | claimed | log birth-change = first-last `date` | HEAD; porcelain | compile | binaries | output against the commit | mark |
|---|---|---|---|---|---|---|---|
| heading (:297) | 13:39:44 | no log (the order's exception) | - | - | - | - | a `date` output |
| re-read (:301) | "13:40 onward" | none | - | - | - | - | record slip (no `date`) |
| A0, A1, P0 (:304-313) | 13:40:15-36 | equal | `N`; clean | - | - | - | SHOWN |
| append (:317) | 13:41:00 | equal | `N`; clean | - | - | blob 5b4adead | SHOWN |
| fmt, check, clippy before `T3` (:319) | 13:41:28-45 | equal | `N`; exactly ` M …/rn_removed_keys.rs` (allowed by the order for these) | 26 Compiling + 41 Checking, `<wt>`; empty target; 9.80 s | - | exit 0 | SHOWN |
| commit, `L` lines (:321-322) | 13:42:03, 13:42:09 | equal | `N` then `T3` | - | - | 708, 754, 805, 569 = mine | SHOWN |
| **(p1)** (:325-331) | 13:42:31-37 | equal, after `T3` | `T3`; clean | 56, `<wt>`; 4.94 s | 1 under `<lsw3>/target`, now born 14:06:27 = rebuilt by (d): no proof either way | 11/0/0, 11 tests = `T3`'s | **SHOWN** |
| **(p2)** clean, qm1, qm3, y2, x9, yl (:333-349) | 13:54:38-13:57:47 | equal, after `T3` | `T3`; clean; archive of `T3` as text | 67 each, own `mut/<m>`, own empty target; 5.65-13.88 s | 1 each, born inside its run | 11/0, 10/1, 10/1, 10/1, 9/2, 9/2 | **SHOWN** x6 |
| append, commit `B3` (:351-353) | 13:58:25-31 | equal | `T3`; clean, then ` M BACKLOG.md` in the commit's log (before its commit) | - | - | figures = mine | SHOWN |
| (p0-after), Scope, (a) (:355-367) | 13:58:38-13:59:07 | equal | `N3`; clean | - | - | = my (D) | SHOWN |
| **(b) fmt** (:370) | 13:59:19-27 | equal, after `N3` | `N3`; clean | - | - | exit 0 | **SHOWN** |
| **(b) clippy** (:370) | 13:59:27-28 | equal | `N3`; clean | 0 Compiling, 0 Checking, 0.62 s: rests on the 13:41:35 run, same target, older than `N3` and `T3` | - | exit 0 | **LOOSE**: `item1_fmt_scope.log` prints the test file's blob at 13:41:51, 6 s after that run: `c49a4417…`, `T3`'s and `N3`'s; no other source file changed |
| **(b) list**, listdiff (:371) | 13:59:28-41 | equal | `N3`; clean | 2 (proto, roster), `<wt>`; 3.25 s | 32 under the target claimed | 275 names | **SHOWN** |
| **(c)** (:374-376) | "14:00:25 to 14:02:39" | 14:00:30-14:02:39 | `N3`; clean | 14, `<wt>`; 5.67 s | 37, born 13:59:30-14:00:36 | 40 lines, 359/0/0 | **SHOWN**; its start time is the slot log's last `date`: record slip |
| **(d)** (:378-383) | 14:03:06-14:08:14 | equal | `N3`; clean | none of its own by design; 118 of 123 row logs hold the `<wt>` compile line; folder born 14:03:06 | under `<lsw3>/target` | 122 rows, 268 | **SHOWN** |
| (e), push (:386-412) | 14:08:52-14:09:24 | equal | `N3`; clean | - | - | - | SHOWN |
No run NOT RUN or CONTRADICTED.
**For each run the READY rests on:** (p1), (p2) six times, (b) `fmt` and the list, (c) and (d): SHOWN. (b) `clippy`: LOOSE; it compiled nothing, resting on a run made before `T3`, whose source the record shows byte-equal to `N3`'s; my own `clippy` at `N3` exits 0: a Note.
**The times, beside mine:**
| step | lane | mine |
|---|---|---|
| build of one test target, 67 crates, from empty | 5.65 to 13.88 s | 4.94 to 5.85 s (probe copies), 4.99 to 11.46 s (hand rows); whole crate 6.47 to 12.81 s |
| roster, proto, crypto suites | 129 s | 127 s |
| red script whole | 308 s | 323 s |
Each lane figure is one this machine gives.

## (G) Merge readiness: TESTED (never a NO GO)
Refs read 17:43:40-17:43:43: `main` 7034b233cfd781eec5802c97550e67fd95d0bacb, `audit-notes` 77bac8fe342578f5c97a4aa2c2ad16d639d9a031. Neither is an ancestor of `N3`, nor `N3` of either. Both joins made in a scratch repository with no remote; every source tree's id equals the project's; the merge base of both is `M`.
| | tree A: with `main` | tree B: with `audit-notes` |
|---|---|---|
| shared path | `BACKLOG.md` only, of 9 | `BACKLOG.md` only, of 21 |
| conflict | one hunk, at the end, base part empty, 73 lines against 27 | one hunk, at the end, base part empty, 73 against 20 |
| resolved, the other side first | 2 546 lines; every proof holds, the three controls fail one | 2 565 lines; the same |
| joined tree | `29a624be62cadc25231d3c3350e845ca76d26faa` | `9bc192d08e38e9c11cd0a23a975220ffa4ced882` |
| roster, proto, crypto trees and the red script | equal to `N3`'s, so (R) stands | equal to `N3`'s |
| tests | roster, proto, crypto 17:44:40-17:46:45 (125 s) **359/0/0**, binary by binary as (S), on `main`'s lock file; workspace binaries built; **daemon** 17:47:34-18:18:34 (1860 s), 87 result lines, **412/0/2** | roster and audit 18:24:22-18:44:35 (1213 s), 86 result lines, **637/0/20** (roster 268 as (S), audit 369) |
No panic line in any. The daemon's two ignored tests carry their written rulings. No finding.

## (N) Names: TESTED. No N7
242 added lines (`git diff -U0 N N3`, lines beginning `+`, the two file headers aside) and both messages, 221 needle forms. No person, account, machine, home path or seat name. Hits: four ordinary words that are also folder names, or part of one, and the project's own name in crate paths. Id and credential shapes 0. Both planted controls fire. The tool trailer stands once in each message, as the order allowed.

## The second check's findings
| # | finding | the order asked | my runs show | state |
|---|---|---|---|---|
| 1 | removals in two versions not held (QM-1) | `rn_i` | killed at :708:5 | **CLOSED** |
| 2 | a removed observer not held (QM-3) | `rn_j` | killed at :754:5 | **CLOSED** |
| 3 | two removals pinned, not more (Y-2) | `rn_k` | killed at :805:5; a fourth is not held (A-K) | **CLOSED** as asked |
| 4 | a time written as a pattern | times from `date` | two slips left (Note 9) | CLOSED, with a Note |
| 5 | clean tree at the commit not shown | `rev-parse` and porcelain in each log | there in each | CLOSED |
| 6 | program steps without a log | one log each | there | CLOSED |
| 7 | a STOP not raised on `diff` output | withdrawn | - | OUT OF THE ROUND |

## Points to weigh
- **(a) The closed list.** The three are killed by their own tests; X-9 and Y-L by `rn_h` and `rn_k`; Y-P by `rn_h`, `rn_i` and `rn_k`. A-I, A-J, A-K and my three survive; the probe table says what each lets back.
- **(b) Suites.** 359/0/0, the lane's own figure. (D) stands in for the dependants; the daemon also passed on tree A.
- **(c) The reds.** The lane's pairs are red by hand and in the whole run. The four tests with no row are red only under hand-applied mutants.
- **(d) Scope.** Clean by program; no product line.
- **(e) Words and record.** One sentence wider than my runs, the order's own. No lane run is NOT RUN or CONTRADICTED.
- **(f) Merge.** Both joins conflict only at the end of `BACKLOG.md` and pass.
- **(g) The owner.** Below.

## Findings against the lane
| # | grade | where | finding | reproduction | fix, in words |
|---|---|---|---|---|---|
| 1 | **Major** | `crates/coagent-roster/src/lib.rs:517-521` (`removed_key_seen`), read by `intake.rs:488`, `deputy_intake.rs:305`, `proposal.rs:357` | each offered key is compared with removed keys of its own kind only, so a removed device's signing key offered as a Noise key is accepted at the three deciders. Older code; the second check listed the input as not checked | `M/qa_rn3_probe.rs` into a copy's `crates/coagent-roster/tests/`, then `cargo test -p coagent-roster --test qa_rn3_probe p13 -- --nocapture` | compare each offered key with both recorded keys of every removed entry; a test of both swaps at the three deciders |
| 2 | Note | `lib.rs:998-1013`; `rn_removed_keys.rs:679` | A-I: no test has a version between two removals | the same probe with `M/edit_a1.diff` applied, test `p01` | a quiet version between the two |
| 3 | Note | `lib.rs:1001-1008`; `rn_removed_keys.rs:731` | A-J: no test removes an observer once somebody is recorded | `edit_a2`, `p02` | a guest, then an observer |
| 4 | Note | `lib.rs:1000`; `rn_removed_keys.rs:781` | A-K: no test removes four in one version | `edit_a3`, `p03` | the most one version allows |
| 5 | Note | `lib.rs:998-1013` | O-1: no test has a later version removing two | `edit_o1`, `p04` | one, then two |
| 6 | Note | `lib.rs:999-1000` | O-2: no test of the record removes and adds in one version | `edit_o2`, `p05` | a removal beside an addition |
| 7 | Note | `lib.rs:1009` | O-3: no test holds a record of more than three | `edit_o3`, `p06` | four versions removing one each |
| 8 | Note | lane STATUS `:370` | Closing (b)'s `clippy` compiled nothing at `N3` (LOOSE); mine gives its result | read its log | a fresh target for the closing `clippy` |
| 9 | Note | lane STATUS `:301`, `:374` | "13:40 onward" is no `date` output; (c)'s start 14:00:25 is the slot log's, the run began 14:00:30 | read | copy the run's own first `date` line |
Notes 2 to 7 could be one test: the probe's eleven fixtures in a single table.

**BACKLOG entry for finding 1** (written here as ruled; not added to the project by me):
~~~
- [ ] coagent-roster: a removed device's signing key offered as a Noise key is accepted at the three deciders
  - Where: crates/coagent-roster/src/lib.rs:517-521 (ValidRoster::removed_key_seen), called by the starter's intake, the deputy's intake and propose
  - Symptom: the record is asked with each key compared to its own kind. On a chain that applied the removal, a candidate whose Noise key is the removed device's signing key, bound by another signing key, was accepted by the starter's intake and the deputy's intake and signed by propose (3 of 3). The reverse, the removed Noise key as a signing key, was refused BadCandidate (3 of 3). docs/ROSTER.md describes the refusal as covering the removed device's signing key or Noise key under a new key id
  - Why deferred: older code than the round that was checked; the coordinator's ruling: not a NO GO
  - Discovered: 2026-12-12, the third independent check of lane ROSTER-NOTES
~~~
What it is worth to an attacker is not established. By reading only: a signing key is not a usable Noise key pair, so whoever offered it would probably be unable to connect with it.

## Findings against the coordinator
1. The fix order's message for `T3` says the removed devices' keys are refused; measured only for each key in its own place.
2. The fix order sketched one shape for each property, so six near forms survive.
3. The round's tests have no red row, by ruling, so no whole run of the script shows their red.
4. The fix order asked for a `date` "at the moment you open this file", which a seat can only write after reading it.
5. The check brief: its whole-script command writes no `date` line, against its own log form; I added them. Its `pgrep -fl` prints many lines for a shell holding a multi-line command; I listed by pid instead.
6. ADDENDUM-1: step A3 does not say what a listed loop's own `sleep` child is, which holds no `Q` path. I timed the stop so that none was left.
Every expected figure of the AFTER-BLIND that I measured was met.

## Merge readiness
**Ready for the merge-in, with finding 1 recorded.** This rests on `main` 7034b233… and `audit-notes` 77bac8fe…. The merge-in must run again: the roster, proto and crypto suites; the daemon's, and any other crate built on the roster that `main` changes; the red script whole; and the `BACKLOG.md` resolution with its proofs. The scratch joins are not offered as the join.

## For the owner, in plain words
- **What the round changed for you:** nothing in how the product behaves. It added three checks, so that removing one device today and another tomorrow, removing somebody who was only watching, and removing three at once are now each guarded. The two gaps that stopped this work last time are closed.
- **What is still not protected:** a removed device is correctly kept out when its keys are offered the normal way, in everything I tried. If somebody offers one of its two keys in the slot meant for the other, the product does not notice that it belongs to a removed device. It looks hard to make use of, but I have not proved that. It should be fixed, and it is not caused by this round.
- **What no check would catch:** several less common orders of removal have no guard: a quiet change between two removals, a watcher removed after somebody else, four at once, two at once after an earlier one, a removal together with an invitation, and more than three removed in all. The product handles all of them correctly today; a later mistake there would not raise an alarm.
- **What nobody has seen:** this working in a real session between real machines, on Windows, or in the desktop app.

## What was NOT checked
A real session; the daemon in use by a person; Windows; the desktop app; `scripts/check.sh`; the dependants at `N3` itself, the differential and the release property, not re-run because (D) passed; on tree A, the audit crates' tests (`main` does not change them); on tree B, the daemon's; anything landing on `main` or `audit-notes` after 17:43:43; whether a key accepted in the other place can be used to connect; a current member's key in the other place. No cell or step was cut.

## Own deviations
- No STOP was raised and no run was void.
- First seat: one read-only command used `cd /`; its STATUS lines lacked their prefix until 15:18; its queue reached (S) and QM-1 before its re-read after a compaction was finished; its scan program held path parts as literals (taken out of the evidence copy).
- Second seat: one `cd` into the folder the shell already stood in. My first run of the tree proof counted an empty line as a hunk line; corrected once, both logs kept. Row logs whose names hold a word the brief forbids were copied into the evidence folder, then moved out to `Q` and stored as one file. One needle of mine was the project's own name.
- Both seats used text tools outside the brief's list (`awk`, `tr`, `cut`, `zsh` and the like), for text only.
- Y-P ran last, after (G), as ADDENDUM-1 orders.
- Slot waits: first seat 15:11, 15:17, 15:31, 15:50, 15:59, 16:07, 16:12, 16:18 to 16:39; second seat 18:19:02 to 18:24:22.

## Evidence
Folder `gate_roster_notes_3_tests/`: `B/` (the takeover proofs), `D/`, `E/`, `G/`, `M/`, `N/`, `P/` (probe logs), `R/`, `S/`, `W/`, `prog/`, and `MANIFEST.sha256`.
**Stored as `.hex`:** the two conflicted copies of `BACKLOG.md` in `G/`, because they hold git conflict markers; the sha256 of the raw bytes is in `G/conflicted_raw.sha256`. The planted controls of (N) and my arrival listing (it holds this machine's user name) stay in `Q`.
**`Q` = `/private/tmp/r3qa`** holds 6.5G: trees, targets, logs. A restart empties `/private/tmp`; the logs are in the evidence folder, so no graded result would need a re-run; only the built trees would be gone.
