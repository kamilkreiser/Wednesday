STARTABLE: YES - lane OXR5 (seat X301): owed 377 is open at 5ba45756 and fully prototyped (mutant survives at BASE, 2 of 2 MATCH at head, CHECKS 10 of 10, stamp_check rc 0); no slot, one file.
READ LIST: 122342 bytes (kit 53527 + CLAUDE.md 12166 + CLARIFICATIONS tail 18826 + BACKLOG 377 1726 + verdict B2690 12-30 5390 + three source ranges 17268 + four tools 13439; each by `wc -c`), under the 220 KB limit; no file read whole above 40 KB but the kit.

# B2706A drafter report (commission B2706, lane A, OXR5; read-only drafter, Opus)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2706A_SEAT-X301_oxpd2-k25-job-key-quote-row-and-docstring.md`, 53527 bytes, 0 bytes outside printable ASCII, 9 unfilled slots (S1 to S8 and READ-WHOLE), last line `READ-WHOLE-BY-TUESDAY: ____`. Sidecar `.measured` beside it: 96 claims, 96 measured. `stamp_check.py <kit>` rc 0; `--selftest` printed `selftest: OK`.
- **Seat id:** X301. `ls briefs | grep -i -c X301` 0, control X294 4. `B2706A` 0. `.tools` names `x301|b2706` 0, control `x2` 92. Branch list (212 names) `x301|b2706a` 0, control `x294` 1; `matching-refs/heads/b2706a` 0, control `b2687c` 1.
- **Form:** kit B2687C (X294) read whole (both pages, and its `.pre-stamp` Stamp section), its drafter report, its sidecar head, and X294's STATUS in `<OXPd_2>/1_Project_Definition/Briefs/` whole (16650 bytes, last line `READY B2687C-X294: 4a2cfcac...`).
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s447/d2706a/`.

## Differences from the sweep and the commission, first
1. **Main has not moved:** `5ba45756...` by `gh api -X GET commits/main` at 10:07:02, 7 of 7 check-runs success, 0 open pull requests. The commission's BASE holds.
2. **The sweep's row says "Add a K25 row ... and reword the docstring ... or mark the tab row as failing closed".** The kit does the first and the docstring arm (Q-A2). It also names the tab row in the docstring as failing closed, so both of the item's wording needs are met. No landed label changes.
3. **The sweep's line refs hold at BASE:** `:22`-`:23`, `:579`, `:583`, `:584` and `:593` (`grep -n`). The sweep's `:22`-`:23` docstring range was printed again by `awk NR`.
4. **Partition:** the sweep's `disjoint2705.py` was copied (`cmp` equal) and re-run over the drafter's own tree list, which is `diff`-equal to the sweep's. Its output is `diff`-equal to the sweep's `disjoint.txt`. The lane wrapper printed `A PAIRS 16 overlapping 0 []`, with 4 controls True.
5. **The X294 form's check program needed a widening.** CHECK 8's id pattern took `X2nn` only, so this lane's `X301` would have passed unseen. It is now `X[23]nn`, plus a lane word with a letter (`b2706a`). The control `_B2706_ _X301_ _s447_ _b2706a_` fires 4. A sample message holding `b2706a-x301` gives CHECK 8 FAIL 2. See item 13 below.
6. **The first version of the apply program did not refuse when applied twice:** `row` applied twice duplicated the row. The row edit's OLD text now holds the row after it too. A second `row` or `doc` application now raises `AssertionError (...2, 0)` and `(...1, 0)`. The PREDICTED sha256 is unchanged (`e069c286...`).

## BLUF
- **D1:** one K25 row, `a later job's key followed by a quote`, with the key `windows':` and count 1. It goes after the single-quoted row. It is the review's q3b/q3c row, character for character.
- **D2:** the two docstring lines `:22`-`:23` become five lines. They say "a spelling R6's spelling check accepts", name the tab row as failing closed through `WORKFLOW_TEXT`, and name the new row's purpose.
- **Size:** `6 2` by numstat.
- **No new cell:** the census stays 162 = FLOOR. `ci.yml`, `test_oxpd1_edition.py`, `pinned_by_r6` and every landed row are byte-equal.
- **Mutants:**
  - `mK25QuotedJobKey` (the review's `gK25qkey`, OLD and NEW equal by `ast.literal_eval`) survives at BASE: `red -`, `MUTANTS: 0 of 1 MATCH`.
  - At head it turns K25 red at the new row alone, with `AssertionError: 0 != 1`.
  - The control `mK25KeyRowQuoted` is killed by the landed two-sided pin, with `True != False`.
  - Result: `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`, reproduced in two chains (r2 and r3).
- **Reach (probe_x301.py, the review's reach.py narrowed to K25):**
  - BASE: `rows 22 TEXT 1 R6 2 OTHER 4 PLAIN 15`.
  - Head: `rows 23 TEXT 1 R6 2 OTHER 5 PLAIN 15`. The new row is `OTHER`, which is the job reader's own key rule, not R6 or TEXT.
- **Model and gate:** Opus C2 (`model-routing.md:92`), ONE G2 gate (`:109`), round 1 of 2. No slot and no .NET.

## Facts re-measured (instrument; control)
- **main:** as above. The tree `ed9b47e2...` from a scratch-git `write-tree` of the tarball equals `git/commits/5ba45756 .tree.sha`.
- **Tarball:** 1389 entries. The key-path filter matched 0. 1132 files were unpacked, and the list is `diff`-equal to the sweep's `tree.txt`.
- **No landing since pull request 208 touched `build/` or `.github/`:**
  - `diff -rq` of X294's BASE copy against this BASE, over `build` and `.github`, differs in `test_release_followups.py` only.
  - BASE's copy of that file is `cmp`-equal to X294's prototype (sha256 `cf5f2db9...`).
- **BACKLOG:** sha256 `5b95ace5`, equal to the sweep's copy. Item 377 is at line 2942, `[ ]`.
- **Census:** 162 indented `def test_` across the 7 files, column-1 0 in each. FLOOR is at `ci.yml:253`.
- **Push run 47570784514 at BASE:**
  - linux and windows: `total: 5196` x2 each; skipped 4 / 21; guards 48 / 49; edition guards 46 / 47.
  - rules: `Ran 162`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.
  - These are the S2 numbers for `hosted3.py`. X294's 5155 / 1129 are stale.
- **R6 reads:**
  - `check_spellings(['jobs:', "  windows':"])` gives `[]`; the control `'windows':` gives `[2]`.
  - `check_plain(b'jobs:\n\tcontinue-on-error: true\n')` gives `[2]`, so the tab is refused by the byte half.
- **`repo_rules.py`** in the scratch git: `RULES: clean (1132 files)` at BASE and at the prototype.
- **`checks_x301.py`:** `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED` (`<d>/runs/r1/checks.out`).
- **`words.py`:**
  - `WORDS: clean (2 files)` over the 6 added lines (639 bytes, 0 non-ASCII, longest 116) and a sample message.
  - `--control` gives `CONTROL FIRED: 13 of 13`.
- **Load:** load1 was 19.87 at 10:09, 7.60 at 10:13 and 8.18 at 10:21, with other seats running. No OXPd lock was taken or needed, and every run was in scratch copies.

## Stamp checklist item 13 (rules against each other), every pair checked
These are the REQUIRED shape bans and the frozen tool rules, each against D1, D2, the two mutant rows, and the landed FORM file (`test_release_followups.py` at 5ba45756, which is X294's landed head).
1. **"No landed row's label, text or count changed"** (HOLDS / REFUSE):
   - vs D1: the OLD text holds two landed rows, but NEW keeps both byte-equal. CHECK 6 asserts the removed lines are exactly the two docstring lines. PASS.
   - vs Q-A2's alternative (relabel the tab row): that alternative breaks this rule. **Exemption NOT written**; the default avoids it.
2. **"No cell added" / FLOOR exact** (`test_unit_test_floor_equals_the_number_of_planted_controls`) vs D1: a row, not a cell; CHECK 10 cells 29. PASS.
3. **"No retry, sleep, platform condition or environment switch in a cell"**, and CHECK 7 (sleep/subprocess/socket/urllib/requests), vs D1 and D2: 0. PASS.
4. **"No repository text that names who decided; no customer-facing word"** (words.py classes) vs D2's five lines and the message: 0 hits. PASS.
   - **Widening written:** words.py's own seat-id class is `X1`-`X99` and its B-number class is `B1nnn`, so it cannot see `X301` or `B2706`. CHECK 8 covers them (widened pattern; see Differences 5).
5. **CHECK 9 (no 40/64-hex)**, ASCII-only and the 120-character line limit of the FORM's FACT 6, vs the added lines: 0, 0, 116 max. PASS.
6. **"No line of `test_oxpd1_edition.py`"** vs mutant 1 (it edits that file): **exemption written**. It is a mutant only, restored in `finally` and never committed. CHECK 4 asserts the file equal to BASE, and Step 5 prints its sha256.
7. **The landed two-sided K25 pin** (frozen by pull request 208) vs D1: R6 accepts the row and it is not in `pinned_by_r6`, so the pin holds green. Control mutant 2 shows the pin reds the row if quoted. PASS.
8. **The landed docstring claims** vs D2:
   - "every row ... a spelling R6's spelling check accepts, but the two quoted-key rows" holds for all 23 K25 rows at head (probe: R6 2, both named).
   - "the tab row fails closed ... WORKFLOW_TEXT before the tail rule" matches the probe's `TEXT` for that row alone.
   - "JOB_KEY takes no quote" matches `:44`. PASS.
9. **MATCH semantics of `run_mut_b2581c.py`** (exact set of red METHOD names) vs mutant 1: `JOB_KEY` is also read outside `jobs:` (K27's trigger rule), but the measured red set is K25 only. MATCH. PASS.
10. **`mutants_c3.py --list` rules** (name class, OLD ≠ NEW, expected ⊆ suite cells) vs the json: `LIST: 2 mutants, 1 suites, 1 cells`. PASS.
11. **The apply program's "each OLD once"** vs a second application: it was not refusing at first. **Fixed** (Differences 6); it now refuses.
12. **The FORM's CHECK 6 REMOVED list and CHECK 10 tuple** (frozen to X294's six lines and old spellings) vs this lane: they would FAIL on this diff. **Rewritten** for this lane's two lines and nine counts, each with a BASE-side control.
13. **The FORM's CHECK 8 id pattern** vs this lane's ids: it was blind to X301. **Widened** (Differences 5).
14. **`hosted3.py` defaults** (`--total 192`, `--rules 46`) vs S2: the kit names explicit S2 values (5196 / 1132) and the arithmetic. PASS.

That is 14 pairs. 4 needed action: 6 (exemption), 11 and 13 (fixed), 12 (rewritten). 1 is an avoided alternative.

## Who decided
No product-owner ruling is used: every D and Q is Tuesday's. The kit's only authorities are BACKLOG 377, review B2690 F2/F3, review B2662's `g_mut.py` and C-317. No card was read: no `decision_queue.sh` call.

## Q-questions for Tuesday (each with a default; none is STOP-class)
- Q-A1: scope 377 only. The F1/F2 records corrections are R428's.
- **Q-A2 (the one to read):** docstring arm, tab-row label unchanged. The alternative is to relabel the row `(fails closed)`.
- Q-A3: one row, `windows':`. The alternative adds `windows":` too.
- Q-A4: mutants are `gK25qkey` plus the row control. The tail-takes-tab mutant is equivalent.
- Q-A5: no local .NET.
- Q-A6: C2, one G2.
- Q-A7: names; READY at Step 0 + 60.

That is **7 Qs, 0 STOP-class**.

## Chain inputs
These are as in the kit's table: each step's inputs are made earlier or exist at BASE.

## UNMEASURED
- Whether a `JOB_KEY` mutant that takes only a trailing double quote survives. It is put to the gate (Q-A3).
- How GitHub's YAML parser reads `  windows':`. It does not matter: the planted texts are never run.
- The hosted run of the head.
- Whether X298 or X299 lands before the seat pushes. That would be a rebase case, because K03 reads Server `.cs` files.

## Outside the fences, disclosed
- **Writes:** the kit, its sidecar and this report. The first sidecar skeleton was moved, not deleted, to `<d>/tmp/sidecar0/` before the kit's four small fixes; its ids were identical.
- **Writes in scratch only:**
  - the tarball, `base`, `run1` to `run3`, `run3all`, `basemut1` to `basemut3`;
  - `git1`, a `git init`/`add`/`write-tree` in scratch with no commit and no identity;
  - the tools, logs, `hosted/` job logs and `part/`.
  - Earlier `run4`/`run3all` copies were moved to `<d>/tmp/`.
- **GitHub:** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- **Read only:** `BACKLOG.md` (item 377), `CLAUDE.md` (`:7`, `:82`), `CLARIFICATIONS.md` (C-317 to C-319 and the byte count of the last six), the `.tools` names and `heavy-slots`, the `Briefs/` names, and X294's STATUS.
- **Not done:** no `decision_queue.sh`; no cd, /tmp, az, Jira, mail or board; no test in any project folder.

LAST READ: Sun  6 Dec 2026 10:23:22 AEDT
