STARTABLE: YES — lane OXR4 (seat X294): owed 354 is open at cdd36548 and fully prototyped (red first 5 of 5 rows, green 162 OK, mutants 6 of 6 MATCH where BASE leaves 4 of 5 alive, CHECKS 10 of 10, stamp_check rc 0). No slot, one file.

# B2687C drafter report (commission B2687, lane OXR4; read-only drafter, Opus)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687C_SEAT-X294_oxpd2-release-cells-reach-their-own-rule.md`. It is 53758 bytes, sha256 `48c12a84...9468` at 06:28:54. Its sidecar `.measured` sits beside it: 88 claims, 88 measured. `stamp_check.py <kit>` rc 0; `--selftest` printed `selftest: OK`.
- **Seat read list:** about 138 KB, itemised in the kit's READ WHOLE table. That is the kit (about 54 KB) plus 84 KB of ranges and tools, each figure by `wc -c`. It is under the 250 KB limit, and no file is read whole above 40 KB.
- **Seat id:** X294. `ls briefs | grep -c -i X294` 0, control X290 3. `b2687c` 0. `.tools` names 0, control 84.
- **Form:** kit X280 (B2659D, PR 196), read whole, with its drafter report.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s440/d2687c/`.

## Differences from the sweep and the commission, first
1. **No `ci.yml` change and no FLOOR move.** The kit adds no cell; the census stays 162. The sweep's row named `.github/**` as owned. The kit's property forbids any `.github` line, so only 1 file changes.
2. **Item 354 is wider than "respell" in one way.** The item asks to "record the two quoted-key rows as pinned by R6". The kit records them IN THE FILE as one two-sided assertion in K25, through a list named `pinned_by_r6`: an unnamed refused row is red, and a named accepted row is red. It also adds a one-sided pin in K08, K14 and K24 (Q-C3). Without those pins the drift that caused 354 would pass unseen again.
3. **X290 is LIVE now** (`%1608 Datasec/OXPd2-X290` at 06:23). At the sweep it had no pane.
   - Its paths are disjoint from this lane.
   - No file under `build/` or `.github/` names Mailflow (`grep -r -l -i` printed 0 files).
4. **The main push run at BASE is 47555086084:**
   - total 5155 on each leg;
   - rules `Ran 162`, `RULES: clean (1129 files)`.
   - Kit X280 had 5099 / 161 / 1128.

## BLUF
- **D1:** five re-plants. They are the review's measured candidates, with labels and counts unchanged.
- **D2:** four pins, one per cell, and the two-sided pin in K25.
- **D3:** one docstring sentence of two lines.
- **Size:** 12 added lines and 6 removed, 11 edits made by program.
- **Red first:** the pins alone over BASE's rows fail exactly the 5 re-plant rows. Green then prints `Ran 162` and `OK`.
- **Mutants:**
  - The review's five paired mutants survive at BASE: 4 of 5 show `red -`. `mK25MatrixInHead` is killed at BASE only by the row `a default working folder`.
  - At head all 5 match, each with its own row label, and so does the pin control `mK24LandedSpelling`: `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`.
- **Reach probe:** at BASE, 7 R6-refused rows in the four cells (the seven of 354). At head, 2, both of them the named quoted-key rows.
- **Model and gate:** builder Opus C2 (`:92`), ONE G2 gate (`:109`, tests-only), round 1 of 2. No slot and no .NET.

## Facts re-measured (instrument; control)
- **main:** `cdd36548...` by `gh api -X GET commits/main` at 06:15:49.
  - 7 check-runs success; open PRs 0.
  - `matching-refs/heads/b2687c` 0, control `b2659d` 1.
  - The branch list has 208 names: `x294|b2687c` 0, control `x280` 1.
- **Tarball:** 1129 files, `diff`-equal to the sweep's `tree.txt`, with key paths excluded. The scratch-git tree id `cd6e5288` equals the commit's tree.
- **BACKLOG:** sha256 `56e2747f`, equal to the sweep's copy. Item 354 was read whole.
- **No landing since PR 196 touched `build/` or `.github/`:** in `cmpfiles.txt`, `grep -l` puts the 3 such paths in `pr/196.files` only.
- **Census:** 162 indented `def test_` (column-1 0) = FLOOR (`ci.yml:253`).
- **`repo_rules.py`** in a scratch git: `RULES: clean (1129 files)` at BASE and at the prototype.
- **`checks_x294.py`:** `CHECKS: 10 of 10 PASS, 10 of 10 controls FIRED`.
- **`words.py`:** `WORDS: clean (2 files)`; control `13 of 13`.
- **Partition:**
  - `disjoint2685.py` was copied (`cmp` equal) and re-run. Its output is `diff`-equal to the sweep's (`pairs 78 overlapping 0`).
  - The wrapper printed `C PAIRS 12 overlapping 0`, with 4 controls True.
- **Load:** load1 6.85 at 06:23. Other seats were running, and no OXPd lock is needed.

## Who decided
No product-owner ruling is used: every D and Q is Tuesday's. The kit's only authorities are BACKLOG 354, review B2662 M1 and C-305.

## Q-questions for Tuesday (each with a default; none is STOP-class)
- Q-C1: scope 354 only.
- Q-C2: the five re-plants in place.
- **Q-C3 (the one to read):** add the pins. The alternative is a docstring sentence only.
- Q-C4: the quoted-key rows keep their text.
- Q-C5: mutants are the review's 5 plus the pin control; `gK25qkey` is not a row because it is equivalent.
- Q-C6: no local .NET.
- Q-C7: C2 builder, one G2 gate.
- Q-C8: names; READY at Step 0 + 60.

That is **8 Qs, 0 STOP-class**.

## Chain inputs
These are as in the kit's table: each step's inputs are made earlier or exist at BASE.

## UNMEASURED
- How GitHub's YAML parser reads `x:c'i` or the block-sequence matrix. This does not matter, because planted texts are never run.
- Whether any row of K05 to K28 outside the four cells also reaches its finding through R6. The probe read only the four cells; this is put to the G2 gate.
- The hosted run of the head.

## Outside the fences, disclosed
- **Writes:** the kit, its sidecar, this report.
- **Writes in scratch only:**
  - the tarball, `base`, `run1`, `run2`, `run3all` and `basemut`;
  - `git1`, a `git init`/`add`/`write-tree` in scratch with no commit and no identity;
  - the tools, logs and `hosted/` job logs.
  - The first `git init` attempt was refused by the no-cd hook because the path was passed as a variable. It was rerun with a literal path inside TUESDAY.
- **GitHub:** `gh api -X GET` only.
- **Read only:** the project's `BACKLOG.md`, `CLAUDE.md`, `CLARIFICATIONS.md` (C-305 and the last-six byte count), the `.tools` names, `heavy-slots` and the `Briefs/` names.
- **Not done:** no `decision_queue.sh`; no cd, /tmp, az, Jira, mail or board.
- **Background job:** one background mutant run, which completed. Nothing was deleted.

LAST READ: Sun  6 Dec 2026 06:28:54 AEDT
