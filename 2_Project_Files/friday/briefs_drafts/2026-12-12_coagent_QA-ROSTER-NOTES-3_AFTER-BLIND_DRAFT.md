AFTER-BLIND FILE for the QA-ROSTER-NOTES-3 check (from Friday, 2026-12-12, sent `<HH:MM>` AEDT). Its brief: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_QA-ROSTER-NOTES-3_check_brief.md` (the name it is issued under; absent at drafting). Do NOT read before your BLIND LIST is in your STATUS. Write in STATUS, by `date`, the clock time you first opened this file.

Everything below is a reading, a claim or a question; none is a finding until your check shows it. Marks: [RAN] = run by this file's drafter on 2026-12-12 between 14:25 and 14:35 AEDT with git read verbs at the SHA named, or `/usr/bin/python3 -B` over `git show` output, each count with a positive control (the anchor doubled counts 2; a new text appended counts 1); [ST] = `stat` birth | change (`%H:%M:%S`) of a file in `<lsw3>` and Python over the lane's logs, the drafter's own read (no file under `target/`, `mut/` or `tools/` opened); [COMPUTED] = arithmetic on figures marked here; [DR] = the drafter's reasoning, unrun; [S:n] = line n of the lane's STATUS `<ls>` as read at 14:25 (418 lines; a CLAIM); [V:n] = line n of `<v2>` (a CLAIM of that check); [A3:n] = line n of `<a3>` (435 lines by the Read tool, 434 by `wc -l`). No writer of this file built, ran a test, or ran a project script. Names as the brief keys them.

## 0. Head facts [RAN unless marked]
- `N..N3` is two commits: `T3` `2405b133…` (parent `N`, 2026-12-12 13:42:03 +1100) and `N3` `8424e22b…` (parent `T3`, 13:58:31). Messages: `T3` "roster tests: removals in two versions, a removed observer, three removals in one version; the removed devices' keys refused at the starter's intake, the deputy's intake and propose"; `N3` "BACKLOG: four record tests without a red row, held by hand-applied mutants; a correction of the shared-log entry"; each then a blank line and a `Co-Authored-By:` trailer naming the tool and a `noreply@` address (the order allowed it [A3:346]). Both messages are `<a3>`'s text word for word.
- `git diff --numstat N N3`: `BACKLOG.md` 6/0, `crates/coagent-roster/tests/rn_removed_keys.rs` 236/0. `N T3` the test file; `T3 N3` `BACKLOG.md`. `M..N3` 17 paths = `D..H` 17 paths. S2: `D H` 191 lines in 7 files (control), `N N3` 0. Every id of (D) equal; 30 protected sha256 equal; `api_stability.rs` head equal.
- Test file at `N3`: 809 lines, 30 688 bytes, blob `c49a4417243e962cadc6bdafb95799918d3734ae`, 11 `#[test]` (control 12). Test names at lines 484 (`rn_h_`), 679 (`rn_i_`), 731 (`rn_j_`), 781 (`rn_k_`). Named assertions: `rn_h` `assert!(` at **569** (`missed.is_empty(),` at 570); `rn_i` at **708** (`back.is_empty(),` at 709); `rn_j` at **754** (one line: `assert!(back.is_empty(), "a removed observer came back: {back:?}");`); `rn_k` at **805** (`back.is_empty(),` at 806). A failing `assert!` reports the line of `assert!(`, column 5: `rn_removed_keys.rs:569:5`, `:708:5`, `:754:5`, `:805:5` (the lane's (p2) printed exactly these [S:343-347]).
- `crates/coagent-roster/src/lib.rs` at `N3` = at `N` (blob `0d61a6cfb55b…`, 1 217 lines, 52 883 bytes). The record loop `:994-1013`: line 998 sets the record to the held version's; 999 `if let Applied::Advanced { removed, .. } = &change {`; **1000 `                for k in removed {`** (16 spaces); 1001-1008 find the entry in the HELD version's members, **1007 `                        .find(|m| &m.key_id == k)`** (24 spaces), no role test; 1009 inserts `(m.noise_static, m.sign_pub)`. `check_transition` returns `removed` as `next.removed[cur.removed.len()..]` in list order with no bound (`:1047-1058`, `:1115-1119`). `Removed { key_id, at_version }` (`:232-237`, both `pub`). `Role` has two variants only: `Guest`, `Observer` (`:93-98`). The reader `removed_key_seen` (`:517-521`) reads every entry, by key id order (a `BTreeMap`, `:462`). `proposal.rs:357` is `propose`'s call.
- The lane's orders name the case (for brief RULED 2's first row): `<lb>`:63 (A1: "for every key id the transition removes, that entry's two public keys as the HELD version lists them") and `<lb>`:64-66 (A2-A4: refused at the starter's intake, the deputy's intake and `propose`). The stated LIMIT is `<lb>`:73 (A6 (e)): a chain started after the removal holds no record, so a twin accepted there is not a defect.
- Tree B inputs: `M`'s `BACKLOG.md` 2 446 lines; `N3`'s 2 519 (73 added at the end, after `M`'s line 2446); `AN3`'s 2 492 (46 added: 23 one- or two-line inserts inside the file and 20 lines at the end) [RAN `diff -U0` hunk heads]. `M`'s file is not a byte prefix of `AN3`'s. Expected: one conflict, at the end, base part empty, 73 lines (`N3`) against 20 (`AN3`); the inner inserts merge cleanly; resolved file 2 446 + 73 + 46 = **2 565** lines [COMPUTED; DR on the conflict's shape].
- Disk 14:26:43: `/System/Volumes/Data` 88 GiB available, `/Volumes/Laptop-DEV` 32; load 4.40 6.55 6.93. `/private/tmp`: no name begins `r3qa` (control `qrn2` 1). The lane's `<lsw3>` = `/private/tmp/rn3-bfbcfe` (its `target` born 13:41:36; `mut` 13:40:15).

## 1. The second check's findings, what `<a3>` asked, what the lane says it did
| # | finding [V] | grade | `<a3>` asked | the lane says [S] | re-attack in this check |
|---|---|---|---|---|---|
| 1 | no test holds removals in two different versions; QM-1 (`y4.diff`) passes 265/0 and lets the earlier device back [V:150] | Blocker N2 | Item 1 (i) `rn_i`; (p2) under `qm1` red at `:<L_i>:5` with the six "the device removed by version 3" labels [A3:58, :302] | `rn_i` red at `:708:5`, exactly the six labels, 10/1 [S:343] | brief (M) QM-1 from `y4.diff` on the WHOLE crate; section 3 A-I |
| 2 | no test removes an observer; QM-3 (`y5.diff`) passes 265/0 [V:151] | Blocker N2 | Item 1 (j) `rn_j`; (p2) `qm3` red at `:<L_j>:5`, six "the removed observer" labels [A3:59, :303] | red at `:754:5`, the six labels [S:344] | QM-3; A-J |
| 3 | `rn_h` pins two, not every; Y-2 (`take(2)`) passes 265/0 [V:152] | Major (landing item) | Item 1 (k) `rn_k`, three removals out of key-id order; (p2) `y2` red at `:<L_k>:5` with the six "third of three" labels [A3:60, :304] | red at `:805:5`, the six labels [S:345] | Y-2; A-K |
| 4 | (b)'s time written "09:5x" [V:153] | Note | the record rules: every time from a `date` a log holds [A3:33] | heading time taken after the first read, said [S:297-299]; "READ 13:40 onward" [S:301] | brief (E) |
| 5 | (p1), (b), (c), (d) not shown clean at the commit [V:154] | Note | `rev-parse` and porcelain in every log [A3:35-36] | every log `rev-parse` and clean [S:319-383] | brief (E) point 3 |
| 6 | program steps without a log [V:155] | Note | one log per program step [A3:37] | logs named for each [S:304-389] | brief (E) |
| 7 | the order's `STOP Q6` on `diff` output not raised [V:156] | Note | withdrawn (departure 9) [A3:15] | `diff` quoted only [S:341, :403] | none |
| c1-c6 | findings against the coordinator [V:159-164] | — | finding 5: no red row (departure 4 and the BACKLOG entry); finding 6: (D) stands in for the dependants [A3:328-329]; finding 4: a BACKLOG correction note [A3:319] | as ordered | brief (R), (D), (W) |

Not this round, by `<a3>` [A3:415-419]: no product line, red variant, red row, script, `docs/ROSTER.md`, `build.rs`, helper module or other test file; no fetch or merge; no dependants, `scripts/check.sh`, differential, release property; the first check's findings 4, 7, 8, 9 stay OUT OF THE ROUND; **"The check's other untested inputs (a removal beside an addition, which `N` refuses 12 of 12 [V:55]; a key offered in the other key's place; more than three removals; a removal beside a role change): not this round."** Not checked by the second verdict [V:180]: "a removed signing key offered as a Noise key; a removal beside a role change or a limit change; more than three removals in one version; anything landing on `main` or `audit-notes` after (G)'s read; the workspace's other suites".

## 2. `<a3>`'s last section, "For the next check" [A3:426-434] (binds the pair; how the brief carries each)
1. QM-1, QM-3, Y-2 by the evidence's own edits, `y4`'s lines placed before line 1000's text, each in its own archive and empty target, the whole crate with `--no-fail-fast`: each killed by `rn_i`, `rn_j`, `rn_k` at the named assertion with the labels the seat recorded; X-9 and Y-L killed by `rn_h` and now `rn_k` too → brief (M) first bullet; RULED 2 rows 3-6 (NO GO when not so killed).
2. The roster suite (and proto, crypto) at `N3`, and the red script WHOLE with its two lane pairs by hand; the shared-log entry stands → brief (S), (R), RULED 3.
3. Scope and S2 at `N3`; if only the two files changed, (D) stands in for the dependants → brief (D), RULED 1 (b).
4. `main` and `audit-notes`: the merge-in is a later addendum; a trial merge with `audit-notes` as it then stands → brief (G), RULED 7.
5. The seat's record against the record rules, and BACKLOG's two appends (one 6-line append holding two entries) → brief (E), (W), RULED 5, 6.
6. Optional: Y-P now killed by `rn_i` and `rn_k` too, not only `rn_h`; QM-2 and the check's other unrun inputs → brief (M) Y-P (first cut); section 3 below.
"A third NO GO on this lane goes to the owner as a card, not to a fourth fix order" → brief line 3 and section 6.

## 3. The mutants: texts, anchors, expectations
Every anchor below counts **1** at `N3` (control 2) and every new text **0** (control 1) [RAN 14:28:37 and 14:31:26]. "Whole crate" at `N3` = `coagent-roster`'s 268 tests (the lane's 359 = 268 + proto 7 + crypto 84 [S:376]; red green run 268 [S:382]; expected, unmeasured as a whole-crate run). Each label is `<decider>: <who>, its <key> key`, deciders in the order starter's intake, deputy's intake, `propose`, and within each decider the devices in the test's `gone` order, signing key before Noise key.

### 3a. The five re-applied (the edit files [RAN, printed whole at 14:27])
| mutant | file and hunk | old text (by text) | new text | counts after: new / old |
|---|---|---|---|---|
| QM-1 | `y4.diff`, `999a1000,1002` (three `> ` lines, no `< `) | `lib.rs` line 1000, `                for k in removed {` | `                if !removed.is_empty() {` / `                    valid.removed_keys.clear();` / `                }` then the old text | 1 / **1** (the old text is the new text's last line) |
| QM-3 | `y5.diff`, `1007c1007` | `                        .find(\|m\| &m.key_id == k)` | `                        .find(\|m\| &m.key_id == k && m.role == Role::Guest)` | 1 / 0 |
| Y-2 | `y2.diff`, `1000c1000` | `                for k in removed {` | `                for k in removed.iter().take(2) {` | 1 / 0 |
| X-9 | `x9.diff`, `1000c1000` | the same | `                for k in removed.iter().take(1) {` | 1 / 0 |
| Y-L | `yl.diff`, `1000c1000` | the same | `                for k in removed.iter().rev().take(1) {` | 1 / 0 |
| Y-P | `yp.diff`, `357c357`, in `src/proposal.rs` | `    if roster.removed_key_seen(&candidate.sign_pub, &candidate.noise_static)` (line 357) | `    if roster.removed_keys.values().take(1).any(\|(n, s)\| s == &candidate.sign_pub \|\| n == &candidate.noise_static)` | 1 / 0 |
(`\|` in the table is a `|` in the text.)

**Expected on the whole crate** [the lane's (p2) on the ONE target `rn_removed_keys` at `T3` archives, S:342-348, a CLAIM; the whole-crate totals expected, unmeasured; the second check saw each of the five pass every older test but X-9 and Y-L on `rn_h` (V:42-47)]:
| mutant | totals | failing tests, each at its named line | the labels, in order (the lane's, quoted) |
|---|---|---|---|
| QM-1 | 267 / 1 | `rn_i` at `:708:5` | the six of "the device removed by version 3" |
| QM-3 | 267 / 1 | `rn_j` at `:754:5` | the six of "the removed observer" |
| Y-2 | 267 / 1 | `rn_k` at `:805:5` | the six of "the third of three removed" |
| X-9 | 266 / 2 | `rn_h` at `:569:5` (the older test); `rn_k` at `:805:5` (the round's) | `rn_h`: the six "the device removed second"; `rn_k`: twelve, at each decider "the second of three removed" then "the third of three removed" |
| Y-L | 266 / 2 | `rn_h` at `:569:5`; `rn_k` at `:805:5` | `rn_h`: the six "the device removed first"; `rn_k`: twelve, "the first of three removed" then "the second of three removed" |
| Y-P | 265 / 3 [DR] | `rn_h` `:569:5`; `rn_i` `:708:5`; `rn_k` `:805:5` | [DR, nobody measured `rn_i`/`rn_k` under Y-P] `rn_h`: `propose: the device removed second` ×2; `rn_i`: `propose: the device removed by version 4` ×2 (A, the lower key id, is the record's first entry); `rn_k`: `propose: the first of three removed` ×2, `propose: the third of three removed` ×2 (v3, "the second of three", holds the lowest key id) |
The [DR*] `rn_k` labels under X-9 and Y-L that `<a3>` left unmeasured are written TRUE by the lane, measured [S:346-348, :392]: the round wrote no correction of them in STATUS, and none was needed by its own record.

### 3b. For each of the round's three tests: the mutant it must kill, and a variant it does not use (the AFTER-BLIND's named mutants, `Q/a1` to `Q/a3`; never cut; [DR] every expectation; graded by brief RULED 2: older code, so a survivor is a Note)
| test | must kill | what the test's fixture fixes | named mutant (variant the test does not use) | expected |
|---|---|---|---|---|
| `rn_i` | QM-1 | the two removing versions are ADJACENT (3 and 4) and the second removes one device | **A-I** (position): clear the record on a removing version UNLESS the held version itself removed somebody | survives the whole crate, 268/0: `rn_i`'s version 4 follows the removing version 3, so A-I never clears there; no other test has two removing versions [V:58, :60] |
| `rn_j` | QM-3 | the observer is removed from an EMPTY record, alone in its version | **A-J** (mode): record an observer only when the held record is empty | survives, 268/0: `rn_j`'s record is empty when v3 goes; every other test removes guests [V:59] |
| `rn_k` | Y-2 | exactly THREE removals in one version | **A-K** (suffix): the loop takes three, `take(3)` | survives, 268/0; its input (four or more in one version) is on `<a3>`'s not-this-round list ("more than three removals") |

The edits (each by text in `crates/coagent-roster/src/lib.rs`; old count 1, new 0 before; new 1 after [RAN 14:31:26]; none of the old texts exists at `D`, so all three edit the lane's own earlier code, not this round's):
- **A-I**: old `                for k in removed {⏎`; new (inserted before it, the old text kept as the last line):
  `                if !removed.is_empty()⏎                    && self.current.signed.body.removed.last().map(|r| r.at_version)⏎                        != Some(self.current.signed.body.version)⏎                {⏎                    valid.removed_keys.clear();⏎                }⏎                for k in removed {⏎`. After: new 1, old 1.
- **A-J**: old `                        .find(|m| &m.key_id == k)⏎`; new `                        .find(|m| &m.key_id == k && (m.role == Role::Guest || self.current.removed_keys.is_empty()))⏎`. After: new 1, old 0.
- **A-K**: old `                for k in removed {⏎`; new `                for k in removed.iter().take(3) {⏎`. After: new 1, old 0.
(`⏎` is one newline.) Compiles [DR: `removed` is `&Vec<KeyId>`; `at_version` and `version` are `u64`; the closure borrows `self.current` immutably beside the members' iterator, as line 998 reads it; `Role` is in scope, as QM-3 shows]. Not compiled by anyone: brief section 4 result 3 (one correction, then `STOP Q2`).
**Their probes** (each a survivor's; brief (M)): A-I: version 3 removes A, version 4 removes nobody (an addition, as the second check's probe's fourth row did), version 5 removes B, the last version grants; expected at `N3` 12 of 12 refused, under A-I A's six twins back. A-J: version 3 removes guest A, version 4 removes observer O, the last grants; `N3` 12 refused, A-J O's six back. A-K: one version removes four guests out of key-id order (`ids(16)` or more); `N3` 24 refused, A-K the fourth listed device's six back. Each probe at `N3` refusing every twin is what keeps brief RULED 2's first row from firing.
Other ideas not taken (yours to take or leave): the record built from the NEW version's members (dies on every test); a reader that skips the LAST entry by key id (a sibling of Y-P at one decider); one key of a removed entry stored and the other dropped (the twin pairs of every test see it).

## 4. The lane's round against the clock (`<ls>` [S] beside the drafter's [ST] reads of `<lsw3>/logs/`)
Commits: `T3` 13:42:03; `N3` 13:58:31; push log 14:09:17-14:09:24 [S:410-412]. One target `<lsw3>/target` (born 13:41:36) for Item 1's clippy, (p1), (b), (c), (d); each (p2) copy its own `mut/t<m>`.
| step [S] | claimed | log [ST birth \| change], first/last `date` | `rev-parse`; porcelain | compile; `Finished`; `Running` target | what to look for |
|---|---|---|---|---|---|
| heading [S:296-299] | 13:39:44 | none (the `date` output itself) | — | — | the lane says the `date` was taken after the first read [S:299]; the order asked "at the moment you open this file" |
| re-read [S:301] | "READ 13:40 onward" | none | — | — | not a `date` output (record slip) |
| A0, A1, P0 [S:304-313] | 13:40:15-13:40:36 | a0 13:40:15; a1 13:40:18-21; p0 13:40:35-36 | a1: HEAD N, no porcelain line | — | as claimed |
| Item 1 append [S:317] | 13:41:00 | 13:41:00 | `N`, clean before | — | — |
| fmt, fmt check, clippy before `T3` [S:319] | 13:41:28-13:41:45 | fmt 13:41:28-29; check 13:41:29-35; clippy 13:41:35-45 | `N`; porcelain exactly ` M crates/coagent-roster/tests/rn_removed_keys.rs` (the order's exception) | clippy: 26 Compiling + 41 Checking, the three `coagent-*` lines naming `<wt>`; `Finished … 9.80s` | not a READY run (brief RULED 6) |
| `T3` [S:321] | 13:42:03 | commit log 13:42:03 | — | — | — |
| `L` lines [S:322] | 13:42:09 | 13:42:09 | — | — | 708, 754, 805, 569 (= the drafter's reads) |
| **(p1)** at `T3` [S:325-331] | 13:42:31-37 | 13:42:31 \| 13:42:37; dates 13:42:31, 13:42:37 | `T3`; nothing between | **56** Compiling, `coagent-*` in `<wt>`; `Finished … 4.94s`; 1 `Running`, under `<lsw3>/target` | born 28 s after `T3`; 11 passed |
| slot waits [S:336-340] | 13:43:21-13:54:34 | slot logs 13:43, 13:49, 13:54 | — | — | loads 9.66/8.49, 9.32/8.47, then 6.63/6.23: two 5-minute waits, logged |
| **(p2)** six copies [S:341-348] | clean 13:54:38-46; qm1 13:55:18-33; qm3 13:56:02-11; y2 13:56:34-43; x9 13:57:08-16; yl 13:57:41-47 | each log born at its first `date` | `T3`; nothing between; archived `T3` written | **67** Compiling each, all `coagent-*` naming `<lsw3>/mut/<m>`; `Finished` 6.89, 13.88, 8.15, 7.39, 6.19, 5.65 s; 1 `Running` each under `mut/t<m>` | exit 0 for clean, 101 for the five; result lines 11/0, 10/1, 10/1, 10/1, 9/2, 9/2. Ran in archives of `T3`, not `N3`: `T3..N3` is `BACKLOG.md` only (section 0) |
| Item 3, `B3` [S:351-353] | 13:58:25-31 | append 13:58:25-26; commit 13:58:30-31 | `T3`, clean before | — | `B3` = `N3` |
| (p0-after), Scope, Closing (a) [S:355-367] | 13:58:38; 13:58:52-53; 13:59:06-07 | each born at its time | — | — | program steps, each with a log |
| **Closing (b)** [S:369-371] | 13:59:19-41 | fmt check 13:59:19-27; clippy 13:59:27-28; list 13:59:28-41; listdiff 13:59:41 | `N3`; nothing between | **clippy: 0 Compiling, 0 Checking, `Finished … 0.62s`**: it reused the artefacts of the clippy run at 13:41:35-45, made BEFORE `T3` from the worktree at `N` plus the uncommitted test file; list: 2 Compiling (`coagent-proto`, `coagent-roster` in `<wt>`), `Finished … 3.25s`, 32 `Running` under `<lsw3>/target` | the clippy's mark turns on whether the record shows the test file at 13:41:35 byte-equal to `T3`'s (its pre-fmt id `5b4adead…` is before fmt; cargo's freshness says the files were not touched after 13:41, which is a reading, not a record [DR]): LOOSE if shown, NOT RUN by the literal if not; a Major at most either way (brief RULED 6), and your own clippy at `N3` replaces it. The second check met the same shape at `N` and marked it LOOSE [V:111] |
| **Closing (c)** [S:374-376] | "14:00:25 to 14:02:39" | `c_suite_N3.log` 14:00:30 \| 14:02:39; dates **14:00:30**, 14:02:39 | `N3`; nothing between | 14 Compiling (`coagent-crypto`, `coagent-roster` in `<wt>`); `Finished … 5.67s`; 37 `Running` under `<lsw3>/target`; 40 result lines, 359/0/0 | **14:00:25 is the slot log's last `date`, not the run's first** (record slip: a Note) |
| **Closing (d)** [S:378-383] | 14:03:06-14:08:14 | `d_red_whole_N3.log` 14:03:06 \| 14:08:14 | `N3`; nothing between | no compile line in its own log by design; row logs under `<lsw3>/tools/tmp/m3-roster/red/` (folder born 14:03:06, 123 files) | rows 122, `GREEN: 268 tests ok`, `ROSTER RED CONTROLS OK` [ST: the summary lines read] |
| Closing (e) [S:386-389] | 14:08:52-58 | scan 14:08:52-53; words 14:08:58 | — | — | the scan's 207 `BACKLOG.md` hits on lines byte-identical to `N`'s; trailer hits only in the messages |
| push [S:410-412] | 14:09:17-24 | 14:09:17 \| 14:09:24 | — | — | `roster-notes` = `N3` on read-back; `main` = `M` |
Reading [DR]: every READY log is born after the commit it names and before the push; every compile line names the tree claimed; every `Running` path is under the target claimed. Expected marks: (p1) SHOWN; (p2) ×6 SHOWN; (b) fmt SHOWN, clippy LOOSE or NOT RUN (see its row), list SHOWN; (c) SHOWN, with a time slip; (d) SHOWN. No row expected CONTRADICTED. Times: the lane's one-target mutant builds took 5.65-13.88 s from empty; the second check's whole-crate builds of the same 67 crates took 4.99-9.62 s plus about 100 s of tests [V:42-47, :115]: both are times this machine gives.

## 5. Expected figures, each with its source (lay yours beside them; none is evidence)
| figure | value | source | measured by this file's drafter? |
|---|---|---|---|
| paths `N N3` / `N T3` / `T3 N3`; `M N3` = `D H` | 2 / 1 / 1; 17 = 17 | section 0 | yes [RAN] |
| S2 `N N3`; control `D H` | 0; 191 in 7 files | section 0 | yes [RAN] |
| BACKLOG append | 2 374 B, 6 lines, `3956ceaa…`; file 2 519 lines, 477 464 B, `3c0a5fc5…` | [A3:321]; [S:352] | yes [RAN] |
| suite at `N3` | 40 `test result` lines, 359 / 0 / 0 (roster 268, proto 7, crypto 84) | [S:376]; [V:66] + 3 | no: expected, unmeasured |
| `--list` at `N3` | 275 names; `N3` minus `N` = `rn_i_…`, `rn_j_…`, `rn_k_…`; `N` minus `N3` empty | [S:371] | no |
| `rn_i`, `rn_j`, `rn_k` at `N3` | each ok; `RN-I ` 12, `RN-J ` 6, `RN-K ` 18 occurrences, each `Err(CandidateRemoved)` or `Some(CandidateRemoved)`; `RN-H ` 12 | [S:329] (one-thread run) | no |
| red script WHOLE | rows 122 all RED; 4 `EQUIV` GREEN with `property: 396 cases, 84 approvals, 0 refused approvals, 18 reused-roster-id cases (12 refused as IdCarriedByRoster)` and `property: 396 cases, 84 approvals, 12 refused approvals, 18 reused-roster-id cases (0 refused as IdCarriedByRoster)`; release and unknown name refused; `GREEN: 268 tests ok` | [S:382]; the script blob `e6665a59…` equal at `N` and `N3` [RAN] | the blob only |
| by-hand rows `:161-164` | `:161` `rn_a_a_…` first panic `rn_removed_keys.rs:78`; `:162` `rn_f_…` `:266`; `:163` `:78`; `:164` `rn_b_a_…` `:105` | [V:78-81] at `N`; the test file's first 573 lines are byte-equal at `N3` (prefix, section 0), so the lines stand | no |
| tree A | `N3` itself while `main` = `M` | section 0 | yes [RAN] |
| tree B | one `BACKLOG.md` conflict at the end, empty base, 73 vs 20 lines; resolved 2 565 lines | section 0 | the hunks only; the join NOT run |

## 6. This drafter's suspected weak points (confirm or reject each)
1. **Each new test holds one shape of its property.** `rn_i`: two ADJACENT removing versions, one removal each, from an empty record. `rn_j`: one observer, removed alone, from an empty record. `rn_k`: exactly three, in one version. A-I, A-J, A-K (section 3b) are the three nearest wrong forms each test lets through; all three are on code older than the round.
2. **Removal beside another change** (an addition, a role change, a limit change in the same version) is held by no test; the second check's probe saw `N` refuse a removal beside an addition 12 of 12 [V:55]; `<a3>` left it out of the round.
3. **A removed key offered in the other key's place** (a signing key as a Noise key): no test, both earlier checks listed it as not checked; the reader `removed_key_seen` compares each key with its own kind only (`:520`) [RAN read]. Whether a decider refuses such a twin by another rule is not established [DR]: a candidate for a probe of yours, graded by RULED 2's first two rows.
4. **No red row for `rn_h`…`rn_k`** (departure 4; the BACKLOG entry says so): a whole red-script run never shows them red; your (M) runs are the third time anyone has seen QM-1, QM-3, Y-2 red, the first on the whole crate.
5. **The lane's record** (section 4): the heading `date` after the read; "READ 13:40 onward"; (c)'s 14:00:25; (b)'s clippy compiled nothing after `T3`; (p2) ran in `T3` archives, not `N3`. Graded by brief RULED 6; none is expected to reach a Major but (b)'s clippy, at most.
6. **Every word the round added is `<a3>`'s** (both messages, the test block, the BACKLOG block, by the lane's own comparison [S:320, :352]): a wider or false sentence there is a finding against the coordinator (brief RULED 4). Candidates: the BACKLOG entry's "Each was shown RED under a mutant applied by hand in a scratch tree, and green without it" (true only by the lane's (p2); your (M) is the check); "No red variant names those mutants" (read `build.rs`'s `RED_ROSTER`); the correction note's "in the sixth … it held one" [V:83].

## 7. Findings against the coordinator, seeded (confirm, reject or add)
- `<a3>` sketched one fixture per property; each new test holds one shape (weak point 1); the second verdict's closed list asked for exactly those three [V:167-170].
- `<a3>` left the round's three tests without a red row (departure 4), so the red script's whole run shows none of them red.
- The brief's whole-crate totals for each mutant (section 3a) are this file's arithmetic, unmeasured; the lane ran one target.

## 8. RULED BY THE COORDINATOR (the coordinator's standing grades of 2026-12-12, carried into the brief's RULED 2 and 6)
1. A survivor on a line the round wrote or moved, not shown equivalent, is NO GO; a survivor on older code is a Note.
2. A new product defect in older code the round's diff did not touch is a Major with a BACKLOG entry and an owner line, not a NO GO, unless the lane's orders name that case (for this lane, a removed device's key accepted at a decider on a chain that saw the removal: `<lb>`:63-66 name it, so it is NO GO).
3. A lane run not shown to have run on its commit is a Major, and the check's own run replaces it.
4. `<a3>`'s last section binds this pair: QM-1, QM-3, Y-2 each killed by `rn_i`, `rn_j`, `rn_k`; X-9 and Y-L each killed by `rn_h` and `rn_k`.
5. A third NO GO is a card to the owner: the verdict's owner part is written so that he can decide from it alone.

## 9. Weigh and report (each its own paragraph in the verdict)
- **(a) The closed list.** QM-1, QM-3, Y-2 by text: each killed by its test at its line, with which labels; X-9 and Y-L by `rn_h` and `rn_k`; Y-P if run; A-I, A-J, A-K and yours, each with what a survivor lets through and its probe.
- **(b) The suites at `N3`** beside [S:376], and whether (D) stands in for the dependants.
- **(c) The reds.** The lane pairs by hand; the whole run; the four tests with no row.
- **(d) Scope.** (D) by program; S2 and its control.
- **(e) The words and the record.** The append and messages against `<a3>`; (E)'s run table and your judgement of the times beside yours; for each run the READY rests on, its mark and what shows it; (b)'s clippy.
- **(f) Merge readiness.** Trees A and B with the refs you read; what a merge-in after it must run again.
- **(g) For the owner.** On a NO GO, the card; on a GO or GO WITH NOTES, which wrong forms of the record are still not held by any test, in his words.

## NOT READ / NOT ESTABLISHED (this file's drafter)
NOT READ: the lane's helpers in `<lsw3>/helpers/`; the bodies of the lane's logs beyond the lines counted in section 4 (dates, `rev-parse`, porcelain, `Compiling`/`Checking`/`Finished`/`Running`/`test result`, the red log's summary lines); the row logs under `<lsw3>/tools/`; `<ev2>` beyond the six edit files and `S/list_n.txt`'s counts; the deciders' bodies (`intake.rs`, `deputy_intake.rs`, `proposal.rs`) past `proposal.rs:357`; the test bodies of `rn_a` to `rn_g`.
NOT ESTABLISHED (all [DR], unrun): every whole-crate total of section 3a; Y-P's `rn_i` and `rn_k` labels; that A-I, A-J, A-K compile and survive; their probes' figures; tree B's join; whether a decider refuses a key offered in the other key's place.
