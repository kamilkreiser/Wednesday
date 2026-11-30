VERDICT: GO WITH NOTES — head 7489ce30193bb785701da11c163275a13420a07c

# QA-POLICY-C-R2: the second check of `policy-c`, its fix round only (`827cc93..7489ce3`)

Seat QA-POLICY-C-R2, 2026-11-30. Brief `briefs_drafts/2026-11-30_coagent_QA-POLICY-C-R2_check_brief.md`. STATUS `coagent/5_Project_History/STATUS_QA_POLICY_C_R2.md`. Evidence `m1_review/gate_policy_c_r2_tests/` (logs, my scripts, the two diffs, `sha256.txt`). My folders: `coagent/tools/target/qpcr2-616b8d/` (my fetch-only repository, trees, copies, targets) and `coagent/tools/tmp/qpcr2/616b8d/` (sources, logs).

## BLUF
- **GO WITH NOTES. No NO GO reason: 0 of the maximum 7.**
- Both new test rows bite: with M-1 planted only `url_words_after_scan_a_stay_counted` fails, with M-6 planted only `url_words_in_scan_a_stay_counted` fails (17 passed, 1 failed each); on the head all 18 pass.
- The round is 62 added test lines and one `BACKLOG.md` line; no byte under `src/` changed; head green (t29 18, lib 19, t28 8, fmt, clippy).
- The record line's figures equal the first verdict's table. Three small wording Notes; the first is a wrong attribution in three new test comments.

## 0. What was judged
By my own fetch and `ls-remote` (at the start and again before this verdict): `policy-c` = `7489ce30193bb785701da11c163275a13420a07c`, one parent `827cc937af4abb172ddcb8ad3a1db5abc0c5e6c3`; one commit in the range; `main` = `945087df630682d89bba4751ab79371842472471`; merge base `4aa910411365fbc5c808ea36a5806ba8ed3ad6b2`; numstat `BACKLOG.md` 1/0, `crates/coagent-policy/tests/t29_free_text.rs` 62/0. As the brief: no STOP Q1. Main was not merged or judged. The first verdict's sha256 `2ade35e4…b01b2d` equals the one ADDENDUM-3 names.

## The proofs
Static proofs: `logs/static_proofs.log` (`src/static_proofs.py`, rc 0). Its first run stopped in R6 on my own script's table-header line index (`:95` for `:96`); corrected, the whole script run again; the first log is kept (`logs/static_proofs_run1_my_header_index_bug.log`). It was a fault of my reading code, not of a proof or the lane.

| proof | result | control, and what it reported |
|---|---|---|
| **R1** scope | PASS. Exactly the two paths; `diff --stat -- crates/coagent-policy/src` empty; `src` tree object `5010a5d3…` at both; file modes unchanged; the exported trees differ in those two files only (`logs/tree_compare.log`) | `4aa9104..827cc93` reports `src/action.rs`, `src/shell/mod.rs` |
| **R2** test file adds rows only | PASS. 0 lines removed, 62 added; head minus the 62 equals `827cc93` byte for byte (62 932 B); stronger: the old file is a byte prefix of the new, so nothing is inserted inside an older item | a flipped byte in the old part (first, middle, last) reported unequal, 3/3 |
| **R3** BACKLOG | PASS. Old file a byte prefix (360 265 → 360 904 B); exactly one line appended | a flipped byte (first, middle, last) reported, 3/3 |
| **R4** head green | PASS (table below) | `--list`: 16 `t29` tests at `827cc93`, 18 at the head; added exactly the two named; none gone |
| **R5** the rows bite | PASS (table below) | the unmutated head passes both |
| **R6** the record line | PASS (below) | (a) one byte of the quote changed: found 0 times, 3/3; (b) each digit of the 10 figures and row names changed in turn: 41/41 reported |

### R4 (debug; head target empty at its first command; clippy in its own empty target; logs `02`-`07`)
| command at `7489ce3` | result |
|---|---|
| `cargo test --locked -p coagent-policy --test t29_free_text` | 18 passed, 0 failed, 0 ignored (156.49 s) |
| `… --lib` | 19 passed, 0 failed |
| `… --test t28_at_names` | 8 passed, 0 failed (145.74 s) |
| `cargo fmt --all --check` | rc 0 |
| `cargo clippy -p coagent-policy --all-targets --locked -- -D warnings` | rc 0; `Checking coagent-policy` from my head tree; the one warning is the workspace's `unused workspace dependency rand_core`, already open in `BACKLOG.md:191` |

Red script rows: `grep -c '"red_'` on `crates/coagent-policy/red-controls.sh` = **83 at `827cc93` and 83 at `7489ce3`**; the file is the same blob (`d291da62…`) at both.

### R5 (each copy = `git archive 7489ce3` + one diff copied from the first check, its own empty target, the whole `t29` target)
Diffs: `M1.diff` sha256 `4d21933b…d8dfe1a`, `M6.diff` `45a9345c…77556cc9`, equal at source and copy; each applied rc 0 and changes `src/shell/mod.rs` only.

| copy | log shows | `url_words_after_scan_a_stay_counted` | `url_words_in_scan_a_stay_counted` | whole target |
|---|---|---|---|---|
| head | `Compiling coagent-policy … /qpcr2-616b8d/head/crates/coagent-policy` | ok | ok | 18 / 0 |
| M-1 | `… /qpcr2-616b8d/M1/crates/coagent-policy` | **FAILED** | ok | 17 / 1 |
| M-6 | `… /qpcr2-616b8d/M6/crates/coagent-policy` | ok | **FAILED** | 17 / 1 |

First panic, M-1:
```
panicked at crates/coagent-policy/tests/t29_free_text.rs:1704:5:
assertion `left == right` failed: T29-URL-B: B work
  left: (7509, false)
 right: (8003, true)
```
First panic, M-6:
```
panicked at crates/coagent-policy/tests/t29_free_text.rs:1723:5:
assertion `left == right` failed: T29-URL-A: B work
  left: (6979, false)
 right: (8019, true)
```
**The wider question:** on neither mutant copy is the other new row, or any of the 16 older `t29` tests, red. The two rows do not both fail on either mutant, so I saw no sign that they test something broader. Each red is the mutant's own effect: scan B's work falls under the bound (`over` false), and 7 509 and 6 979 equal the first verdict's counted figures for those mutants (`:150`, `:151`). The B-work literal goes through the test's model `fetch_b`, which calls the real `shell::scan_free_text_unbracketed`, so these two mutants reach it. It is the first assert in each row, so the `L L L L` assert after it **did not run** on the mutant copies.

### R6 (`BACKLOG.md`, the appended line)
- (a) The quoted first words equal the brief's and open exactly one entry outside the line (`BACKLOG.md:1931`); they stand nowhere else.
- (b) `c4:1136` / 13 711, `c4:831` / 15 049, 1 392.8 and 1 579.4 ms (longer list), 499.5 and 565.4 ms (default), 0.4 and 0.4 ms at `4aa9104`: all equal verdict `:104`-`:105`, in the right row and column. The other digit runs in the line are its date and the old "811 to 822 ms" it quotes from the named entry (`4aa9104` sits inside the parsed sentence). I read the brief's "every figure" as the measured figures the line reports; its NO GO (e) ("a figure unequal to the verdict") settles that. I re-timed nothing.
- (c) It says "POLICY-C's check measured at the POLICY-C head".

## Findings against the lane (all Notes; none is a NO GO reason)
- **N-1 (Note; misleads a later reader, no effect on behaviour).** `t29_free_text.rs:1671-1672`, `:1692`, `:1712` say "the second check of POLICY-C" for findings 1 and 2. Those are the findings of the first, independent check (`gate_POLICY_C_verdict.md:150-151`); the commit message calls it "the independent check". Reproduction: `git grep -n -i -A1 'the second check of' 7489ce3 -- crates/coagent-policy/tests/t29_free_text.rs` (3 places, all added by this commit). Fix in words, for a later lane: say "the independent check of POLICY-C (QA-POLICY-C)" in the three comments. Checked against: that grep and the verdict's lines. NOT checked: whether the lane numbers its checks another way (for instance counting on from POLICY-B's).
- **N-2 (Note; the record keeps one understated figure).** `BACKLOG.md:1916` (Part A `[x]`) still says "811 to 821 ms" as the slowest built row found; the new line corrects the fold entry only. Listed by the brief and by the seat as an ordered sibling. Reproduction: `grep -n -o '811 to 821 ms' BACKLOG.md` at the head. Fix in words: one dated correction line naming that entry, appended. Checked against: verdict m-1 (`:155`), which names both entries. NOT checked: any timing.
- **N-3 (Note; small).** The new line says `4aa9104` "refused [them] as too large". Verdict `:104`-`:105` give that commit's time (0.4 ms) but not its answer; `:14` says main "refused them" without "as too large". I infer it from the first check's allowed class (a differing cell was `L` at main); I did not run it. No change needed unless a later line touches the entry: then cite `:14` or measure. NOT checked: the answer at `4aa9104`.

## Findings against the coordinator's rulings (apart)
- **FC-R2-1 (Note).** ADDENDUM-3 item 3 orders the correction for the fold entry alone, while the verdict's m-1 names the Part A cost line too. N-2 follows from the order, not from the seat's work.
- **FC-R2-2 (Note).** Brief R6 (b), "every figure in it equals the first verdict's table", cannot hold literally for any correction line that quotes the figure it corrects (811 to 822) or carries a date. NO GO (e) is worded so that nothing hangs on it.

## For the owner, in plain words
The two loopholes the first check found are now each watched by a test: when I planted either one, only its own new test failed, and without them all 18 tests in that file passed, as did the 19 unit tests and the 8 name tests. This round changed no product code, only added those two tests and one line in the to-do record, whose timing figures match the first check's table (I did not time them again).

## What was NOT checked
- The red script (only its row count and that the file is unchanged).
- The differential.
- The whole workspace suite, and the crate's other test targets beyond `t29_free_text`, `--lib`, `t28_at_names`; `scripts/check.sh`.
- Windows; a real session; a release build or any timing.
- The `L L L L` assert of either new row under its mutant (the earlier assert stops the test); that the mutants ADMIT these exact inputs is therefore not shown by my runs.
- That the two test inputs equal the first check's rows `K-M1:20:92` and `K-M6:40:88` (the seat's claim).
- Any mutant beyond M-1 and M-6 (the list is closed); a merge with `main` `945087d`; a byte scan for names in the new lines or the commit message.

## End state
No push, merge, fix, deploy, model run or file removal by me; the tests' own fixtures are removed by the tests. No process of mine is left. `du -sh`: `coagent/tools/target/qpcr2-616b8d` **565M**, `coagent/tools/tmp/qpcr2/616b8d` **216K** (the evidence folder 208K).
