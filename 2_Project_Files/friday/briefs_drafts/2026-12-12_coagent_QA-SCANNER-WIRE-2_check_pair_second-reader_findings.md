SEND WITH THESE CHANGES (20)

Second reader's findings: the QA-SCANNER-WIRE-2 re-check pair (2026-12-12, from 06:40 AEDT, my first `ls-remote`). Git read verbs only on `<repo>` (`ls-remote`, `rev-parse`, `cat-file`, `merge-base`, `diff`, `show`, `log`, `ls-tree`, `rev-list`, `grep`); one bare scratch repository of my own (`sw2/sr/bare.git`, objects through an alternates file) for the merged blob and tree; reads of `<lsw2>` logs and the `TEST` file only. No build, no test, no project script, no `cd`, no removal.

Files, ready to issue: `QA-SCANNER-WIRE-2_check_brief_FINAL.md` (issue as `<bd>/2026-12-12_coagent_QA-SCANNER-WIRE-2_check_brief.md`) and `QA-SCANNER-WIRE-2_AFTER-BLIND_FINAL.md` (issue as `<bd>/2026-12-12_coagent_QA-SCANNER-WIRE-2_AFTER-BLIND.md`). Neither name holds a barred word or a person's name. `SENT-TIME` stands once in each (brief line 3, AFTER-BLIND line 1); the RULED headers point at it instead of repeating it. No `[DRAFTER-MARK`, no `<hh:mm>`, no "PROPOSALS" left (counted by program).

## 1. What I verified myself
- Refs at 06:40:04: `scanner-wire` = `H` `a02ebe77…`, `main` = `MN` `00afbf1e…`. `cat-file -t` commit for `H`, `H0`, `D`, `M`, `MN`, `X`. `H0` ancestor of `H`; `M` ancestor of `MN`; `merge-base H MN` = `M`. First-parent `H0..H`: `X` `380a4eb8…` (parents `H0`, `M`, 04:37:48) and `H` (parent `X`, 04:39:14); author = committer dates.
- `diff --numstat X H`: the five paths, 2/0, 85/0, 35/0, 6/3, 2/0. `M..H` names = `D..H0` names (9, `cmp` silent); `M..X` = `D..H0`; `H0..X` = `D..M` (37). Per-path blobs: as the AFTER-BLIND says. `X^{tree}` `cb12bd54…`. `D..M` 13 commits.
- `BACKLOG.md` sizes 426 922 / 429 842 / 431 842 / 434 762 / 448 548; blob `f28438ab…` at `X` and `H`. Merged `MN`-first file 451 468 B, 2 404 lines, blob `03d7ebe1…`; merged tree `6c791f67…` by two routes in a scratch index (controls `MN` `9ffc6f4c…`, `H` `28c47e88…`). `M..MN` 12 commits, 22 paths (9 A / 13 M, +4 092/−102), only `apps/desktop/**` and `BACKLOG.md`; shared with `M..H`: `BACKLOG.md` only.
- Tree ids: scanner `05e1ed3b…` and policy `46e6464b…` equal at `D`, `M`, `H`, `MN`; `apps` `621de82c…` at `M` and `H`, `d23bcdee…` at `D`, `c7c8b601…` at `MN`. Root `Cargo.toml:20` `exclude = ["spikes", "apps/desktop"]` at `H` and `MN`; no root crate, daemon test or the two scripts names `apps/`.
- `Cargo.lock` and daemon `Cargo.toml` against `M`: one `+` line each, no `-`.
- `gate.rs` at `H`: `:579-593` red branch, `:594` `let scanned`, `:602-611` prefix branch, `:613` `scan(t)`, `:750` fake panic, `:760` the new test, `:798` its second `assert_eq!`. X-7's two `<` blocks and X-8's `<` line count 1 each at `H` and `H0` (`str.count`, control 2). `build.rs:449`, `SW_RED` `:493-503`, nine names. Red rows 224 (7 SW) / 226 (9 SW).
- `sw_scan.rs`: deep test `:249-278` puts every shape at the end (`format!("{prefix}\n{shape}")`); `family_texts` `:128-174`, each shape short. Y-T has the same if/else shape as `X-8.diff`'s `>` block, which compiled at `H0`.
- `common/mod.rs`: `wait_until` `:56-65`, `alive` `:67-74`, `status()` `:261-272`, `finish()` `:431-452`, the wait at `:447-450`. Its two-line anchor counts 1; `Duration::from_secs(10)` alone counts 2. `rr_support/mod.rs:84-88` `wait_gone` 15 s. `rr_refused.rs`, `common/mod.rs`, `rr_support/mod.rs` and `relay_child.rs` are blob-equal at `H0`, `M` and `H`. `H0..X` changes exactly 8 paths under `crates/` (crypto and proto); `D..82617ae` none.
- `<lsw2>`: `red_whole.txt` 226 `RED (as required)`, 0 STILL GREEN / BUILD OR HARNESS ERROR, `exit=1`, 04:43:20 to 06:12:59; `final_green.log` 88 `Running`, 89 `test result:`, sums 416 / 1 / 2, `:1510` 11/1 167.00 s; `rr_rerun.log:29` 164.70 s; `rr_wait.txt` holds only 06:14:37 and 06:19:38. Kept folder `90011002`, `TEST` = `rrf1`, `a.stderr` 2 063 lines with the six ending lines quoted. The first check's `<e1>/T2/final_green.log` has the same shape: 88 `Running`, 89 `test result:`. `<e1>` lines `:843`, `:963`, `:841` as cited. `STATUS_DAEMON_LEFTOVERS.md:47` is the `relay_orphan` row.
- `<lsw>/harness/zz_sw_diff.rs` sha256 `10e623afc96ab005…d20e8` (first 8 hex = the verdict's).
- `BACKLOG.md:815-822` at `H` is the `rr_refused_bytes_shard_2` entry (815 header through 822 the DAEMON-NEXT R-3 note).
- `ls -d` on every keyed path: all exist; `Q`, the verdict, its evidence folder and the new STATUS are absent; `ls /private/tmp | grep -c '^qsw2'` = 0 (control `^qsw` = 1, the first check's folder). `df -g` 06:44: `/private/tmp` 161, `/Volumes/Laptop-DEV` 12 GiB. Load 8.37 8.96 9.29; 12 CPUs. `heavy_runs.sh:23` matches only a relative `bash scripts/red-controls-….sh`.
- `env.sh` at `H` keeps a `CARGO_TARGET_DIR` already set, and needs `$COAGENT_TOOLS/cargo/bin/cargo`. The red script moves to its own checkout (`cd "$(dirname "$0")/.."`).

## 2. Changes (numbered; HIGH / MEDIUM / LOW)
1. **HIGH. (R)'s judgement had overlaps and a gap.** (a) and (d) both fit a repeating red at `H` with a process left alive. (b) and (c) both fit reds at `H` and `M`. A red once at `H` that did not repeat, with no slow stop measured, fit nothing: not (a), (b) or (c), and not (e) because it was reproduced. And (e) said "ten samples", which goes wrong once RULED 1 cuts the series. Now RULED 6 is "the first that applies" in the order (d), (a), (b), (c), (e). "Repeats" means at least two red samples at one tree. (e) covers "not reproduced, or reproduced without the pattern of (a) to (d)", with the sample count per tree. Ruling 6's five grades are kept.
2. **HIGH. (S) had no grade for reachable results:** an older row not red, a test that goes red and then green alone, a STEP failing in a file of `main`, an unplaced warning or panic, a leftover process. There was a "finding against the test" with no grade. Added "(S)'s grades", seven rows, the first that applies. They use the LINK-UI-2 (T) grades and its RULED 7 (leftover: Minor), plus `<a2>` Closing (b)'s Note for an unchanged file of `main`. Row 3 (an older row's code lying only in `main`'s files becomes a Major for the merge-in) carries over RULED 6 (b)'s logic and is mine; please confirm.
3. **HIGH. RULED 2 lacked ruling 7's NO GO clause.** It now reads: survives, and a run shows an input on which the head's product acts wrongly, or shows a first-verdict finding still open in the product: N2. Survives while the product is right: Major plus a finding against the fix order, not NO GO. Y-T is not named in the brief. N2 in section 5 now points at RULED 2.
4. **HIGH. Ruling 6's BACKLOG addition** is added to RULED 6. The line numbers (`815-822`) and the words "`finish()` wait" are kept OUT of the brief, which says "the open entry at `H` on the same wait as this red (the AFTER-BLIND names it)". The AFTER-BLIND RULED 6 names the entry and notes its title says shard 2 only.
5. **HIGH. Leak: (R) step 4 named `finish()`'s wait and its 10 s bound in the brief.** That tells a blind seat which wait failed. The brief now says "the wait whose timeout the failing line names"; the anchor moved to the AFTER-BLIND, and I counted it: the two lines together count 1, `Duration::from_secs(10)` alone counts 2. The candidate gave no anchor, so a seat anchoring on the single line would have hit a count of 2.
6. **MEDIUM. AFTER-BLIND factual error.** "Every one of its 81 guard-stop pairs reads 0–1 ms" is wrong: 77 at 1 ms, 1 at 2, 2 at 3, 1 at 4 (by `grep -o` count). Corrected. Added: the host started 81 relays in the one test, and `relay_pids` keeps every pid `status()` saw, so a reused pid has many candidates (REASONED; the pid count at failure NOT READ).
7. **MEDIUM. STOP labels.** `STOP Q<n>` was left unnumbered for `~/.coagent-red`, a dialog and the general question; Q3 was unused. Now: Q1 facts, Q2 literal or void twice, Q3 comparer second fault (`<qb>`'s rule, restored in (F1)), Q4 HOME/TMPDIR, Q5 instrument, Q6 `~/.coagent-red`, Q7 dialog, Q8 anything else, Q-DISK. Each label is for its own cause only. Q6 to Q9 are the LANE's labels in another file; the AFTER-BLIND says so.
8. **MEDIUM. (D)'s red-branch reading pointed at "RULED 1's cut order then adds `<qb>`'s (T) row"**, but RULED 1 has no such row. Now a product line outside a red `cfg!` test is N1 (a hunk outside what (D) allows), and the scan's time goes to What was NOT checked. A forbidden token in an added line is now listed under N1 (it had no grade). There is also a catch-all "(D) unlike named: N1".
9. **MEDIUM. (G) gaps:** `MG` containing `H` (the lane landed); a merge with no conflict (now the same two `cmp` proofs, with a grade in RULED 3); a merged-tree red also red at `H` (graded once in (S)). Step 2 is now first-that-applies. Ruling 4's rule applied exactly. The `exclude` line is quoted as the reason, not as an extra condition: when only `apps/` and `BACKLOG.md` differ, the root `Cargo.toml` is `H`'s, which holds it.
10. **MEDIUM. (F1):** says why `M` is the base (ruling 3). A harness that fails to build has an outcome now: (F1) goes to What was NOT checked, plus a finding against the coordinator, not graded against the lane. `<qb>`'s comparer rule (correct once; second fault Q3) is restored. Where the harness goes is stated (`crates/coagent-daemon/tests/`, as `<qb>` (F)).
11. **MEDIUM. (R) step 4:** "if a red recurs" is now "if `rr_refused` is red in at least one run of yours (series or (T2))", with the tree to copy named (at more than one tree: `H`). A failed step-4 edit is UNRUN and (R) is graded on steps 1 to 3 (section 4 result 3). Before, that case fell under the AFTER-BLIND edits rule, `STOP Q2`.
12. **MEDIUM. Ruling 5's "no load on purpose"** is now said in (R). Ruling 11's bounds on `<lsw2>` are spelled out: log and `TEST` files only, never inside a daemon's own folder (`a/`, `g/`, …).
13. **MEDIUM. AFTER-BLIND additions that the seat needs for (R) and (e):** the test files are blob-equal at `H0`, `M` and `H`; `H0..X` changes exactly the eight crypto/proto paths; the first check's "89 binaries" is 88 `Running` plus the doc-tests, the same as the lane's 88 (not a lost binary); the harness's full sha256; and that grade (e) is the likely result of a no-added-load series.
14. **MEDIUM. Section 3:** a new line says no lane target, binary, run folder or log is ever a result of the seat's (attack e).
15. **LOW. RULED 1:** "own mutants to 1" now keeps the AFTER-BLIND's mandatory one (never cut; it re-attacks finding 2's property). (G) steps 1-5 are listed as never cut (the cut order already excluded them by "no other"). A cut cell is named in What was NOT checked (section 6 too).
16. **LOW. Literals:** `ln -s` written out with the `!` path single-quoted (UNRUN); `'base^{tree}'` quoted for zsh; `Q/…` in (G) declared shorthand for the full path; the marker grep given as a literal; `diff -r` with full paths; "the folder made first" before `tar -x -C`.
17. **LOW. Facts refreshed** to the second reader's read: 06:40 refs, 06:44 disk 12 / 161 GiB, load 8.37 (at the bar: the seat will likely wait at its first slot read).
18. **LOW. (W) and (N) cite the lane-brief lines:** words rule `<lb>:156`; fixtures rule `<lb>:151`, `:153`.
19. **LOW. AFTER-BLIND line-range fixes:** deep test `:249-278`; `family_texts` `:128-174`. The X-7 expected line `:798` is now given.
20. **LOW. Headers:** both RULED sections are headed "Ruled by Friday on the drafter's fifteen marks"; every changed paragraph is marked `[SR]`: 45 in the brief, 26 in the AFTER-BLIND (table rows marked in their first cell).

## 3. Outcome-table walk (every cell, every reachable result, the one rule that applies)
"S4.n" is the brief's section 4 result n, applied first everywhere.
| cell | result | applies |
|---|---|---|
| any | env.sh no toolchain / "not built" / tool missing / no `Compiling coagent-daemon` / copy not equal | S4.1 VOID; once more; again `STOP Q2` |
| any build | fails only for HOME/TMPDIR | S4.2 `STOP Q4` |
| M, R4 | edit not applying / not compiling / anchor ≠ 1 | S4.3: AFTER-BLIND edit → `STOP Q2`; RULED 5's → step 4 UNRUN; seat's → UNRUN, replace |
| D, X, F1, N, G | own instrument misses its control | S4.4 VOID, `STOP Q5` |
| any | floor / load ≥ 8 | `STOP Q-DISK` / wait |
| any red (not R) | timing or port possible | S4.6 again alone; the second graded |
| 0 | `scanner-wire` ≠ `H`; a SHA missing; not ancestor; first-parent shape; `<ls>` lines; prefix used; `Q` exists; socket > 103 | `STOP Q1` |
| 0 | `main` ≠ `MN` | `MN2`, to (G) |
| 0 | ls-remote fails twice | `STOP Q1` |
| 0, 3 | `~/.coagent-red` present | `STOP Q6` |
| D | any point unlike named (path, hunk, forbidden token, protected id, lane paths, product line outside `cfg!`) | N1 |
| X | unlike named: byte of the lane / path neither side holds | N1; else Note vs merge-in |
| M | X-7/X-8: red on named test / red on another check of the property / otherwise | closed / closed + Note / N2 |
| M | own (Y-T incl.): killed / equivalent / product wrong at `H` or finding open / survives with product right | none / Note / N2 / Major + vs fix order |
| S | rr_refused red | to (R) only |
| S | SW-8/SW-9 not RED or red off-property | N4 |
| S | older row not RED: still not red alone / red alone | N6 (Major vs merge-in if `main`'s code only) / Note |
| S | STEP fails: lane file / `main`'s unchanged file | N6 / Note |
| S | other test red: again alone red / green | N6 / Note |
| S | unplaced figure/panic/warning: repeats / not / placed | N6 / Note / none |
| S | leftover process of a lane test | Minor |
| R | (d) / (a) / (b) / (c) / (e), in that order | Major / N6 / Major vs merge-in / Note / Note, plus the BACKLOG entry under (c), (e) |
| F1 | outside allowed class / my plant missed / lane's plant missed / harness won't build / comparer rule fault once / twice | N3 / `STOP Q5` / Major vs lane evidence / NOT checked + vs coordinator / correct once / `STOP Q3` |
| W | false / false claiming protection / wider / wording / true | Major / N5 / Minor / Note / none |
| G | ls-remote fails twice | NOT checked |
| G | `MG` = `M` / `MG` not held or not containing `M` / `MG` contains `H` / else tree A | no tree / NOT checked + Note vs coordinator / landed, nothing more / tree A |
| G | tree proof differs | `STOP Q1` |
| G | BACKLOG-only conflict resolved / no conflict with proofs / proofs fail / other conflict | none / none / Minor vs merge-in / Minor vs merge-in |
| G | diff only `apps/` + BACKLOG / other paths: green / red not at `H` / red also at `H` | build nothing / none / Major vs merge-in / graded in (S) |
| N | needle or id or credential hit / allowed fixture / plant missed | N7 / none / `STOP Q5` |
| 7 | dialog | `STOP Q7` |
| 7 | anything else unsettled | `STOP Q8` |
No result I could construct falls under two rows, or under none.

## 4. First-verdict finding → cell (attack f)
| first-verdict item | ruled into the round? | re-attacked by |
|---|---|---|
| 1 NO GO N2, X-7 (panic on one text) | yes (Item 2) | (M) X-7 re-applied (never cut); (S) (T2) SW-8 row log; (M) own mutants on blind item (1) |
| 2 NO GO N2, X-8 (prefix scan) | yes (Item 3) | (M) X-8 re-applied (never cut); (S) (T2) SW-9; (M) Y-T (mandatory, never cut) |
| 3 Minor, "Measured" sentence | yes (Item 4, O-1) | (W) (never cut) |
| 7 Note, `sw_g` red cell | that cell only (Item 5, O-2) | (W) (never cut) |
| readiness line [V:151]: (T1)/(T2) again | yes | (S) (T1), (T2) whole (never cut) |
| C2 Note vs coordinator, `--no-ff` | form only | (G) uses `--no-ff` (never cut) |
| Notes 4, 5, 6, 8, rest of 7; C (R1 gaps) | no (O-2) | none by ruling; brief "NOT a ground" list |
| O-6 (one differential seed) | order to the re-check | (F1); cuttable under RULED 1: if cut, What was NOT checked must say O-6 is unmet |

## 5. Where I disagree with a ruling, or applied it in a sound form
- **Ruling 4, "scratch clone":** I kept the form of the drafter and of LINK-UI-2: a scratch repository made by `git init` and filled from `git archive` copies, proven by tree ids. Not `git clone`: the brief forbids a clone of `<repo>`. The substance (made only under `/private/tmp`, never in the project repository) is what the ruling asks. Ruling 4 names `00afbf1e`; the brief merges with `main` as read at (G) (= `MN` if it has not moved), which I take to be the intent.
- **Ruling 4's build rule:** applied exactly. The drafter's extra condition (the `exclude` line) is kept as the quoted reason, not as a gate, because it holds automatically when only `apps/` and `BACKLOG.md` differ.
- **Ruling 6:** sound. I placed its line numbers in the AFTER-BLIND only (see change 4), and added an order of precedence; the five grades are unchanged.
- **Ruling 5, not unsound but worth knowing:** nine no-added-load samples are unlikely to reproduce a red seen about once in five whole-suite runs under load 12 to 32. (e) is the likely verdict. The check then adds a "cause not shown" beside a BACKLOG entry that already says the same for shard 2. If the coordinator wants a cause, the measurement that would show one is the instrumented copy run inside a whole-suite load, which the ruling leaves out on purpose.
- **Ruling 1:** the cut order drops no first-verdict re-attack. It does let (F1) be cut, which leaves O-6 unmet; the brief now requires that to be named.
- **Ruling 7:** sound; applied as worded.

## 6. What I could NOT establish
- The 24 protected sha256 lines at `H`; test counts at `H` (lib 49, sw_scan 14, list 414); every expected red; that X-7.diff, X-8.diff, Y-T and the step-4 edit compile at `H` (Y-T and X-8 share a shape that compiled at `H0`: REASONED only).
- That Y-T survives every lane test: I read `sw_scan.rs` `:60-340` and the unit table's head, not every R1 fixture.
- How many pids `relay_pids` held at the failure, and how the 2026-11-20 entry ruled out pid reuse.
- That the lane's harness builds at `M` (it uses `p1p_support`, present there; not compiled).
- That a build with `HOME` and `TMPDIR` moved works for every step (the first check did it, its verdict says).
- That the three hours hold: heavy runs alone are about 89 min (T2) + 9 × about 3 min (R) + mutant and tree builds + (F1). With the load at 8.37 at my read, waits are likely.
- The ruling record for O-1 to O-6 (known only through `<a2>`).

## 7. My own slips
- One command was refused by a hook before it ran (an unquoted `====` separator); re-run with `----`.
- My helper files sit in `sw2/sr/`: extracted blobs, path lists, the bare scratch repository `bare.git` and four scratch index files. I removed nothing.
