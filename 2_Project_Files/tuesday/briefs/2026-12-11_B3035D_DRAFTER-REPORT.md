STARTABLE: YES, after the stamp

# B3035D drafter report (OXPd_2 lane F, build and CI python, seat X458)

Progress (each clock printed by `date`):
- Fri 11 Dec 2026 09:16:30 AEDT: started. The kit file was absent.
- Fri 11 Dec 2026 09:23:09 AEDT: the prototype was built and run in scratch. Writing the kit.
- Fri 11 Dec 2026 09:24:51 AEDT: kit and sidecar written; stamp_check rc 0 in both modes.

## BLUF
Kit `2026-12-11_B3035D_SEAT-X458_oxpd-release-guard-zip-budget.md` is 12212 B (`wc -c`). It builds **BACKLOG 498** and the **wording point of 130** in one commit.
- **498:** a budget of 64 MiB of ZIP member bytes per file on disk, counted at every depth (`MAX_ZIP_BYTES = 1 << 26`). A member that would go past the budget is a G3 finding and is not read. Two cells cover it, and a Limits sentence names the cap and its worst time.
- **130:** a Limits sentence fix. "shorter than 256 bytes" becomes "shorter than 65536 bytes", which is what the code does.
- The commit also raises FLOOR from 166 to 168.
- **Owned paths, exactly `M`:** `build/release_guard.py`, `build/tests/test_release_guard.py`, `.github/workflows/ci.yml` (only the FLOOR line). 0 `A`.
- No dotnet run, so the lane takes no heavy slot.
- Of the lane's nine items, the other seven (14, 17, 20, 21, 27, 234, 274) are not built here. The reasons are below.

## Outputs
- **Kit:** 12212 B. Stamp S1-S7 are all `____`. The last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar `.measured`:** 15 claims, 15 measured.
  - `stamp_check.py <kit>` gives rc 0 in launch mode.
  - With `STAMP_CHECK_REPO` set to my scratch copy at bb19c12c it also gives rc 0, with a read-list upper bound of 99552 B.
- **Seat read list** (by `awk` ranges and `wc -c`): ranges 25077 B + CLAUDE.md 12166 B + TPC 9521 B = 46764 B. With the kit it is 58976 B, under 60 KB.

## Facts measured (main bb19c12c819a55b1ef045375f0ac84c43f59e1eb, GET 09:16:51; open PRs 0)
- **Source.** Read by `gh api -X GET .../tarball/bb19c12c` into my scratchpad only. The blob shas of RG, TRG, CI and TPC equal the tree's (`git/trees/bb19c12c?recursive=1`: 1217 blobs, truncated false). The tree holds 0 key-folder or key-file paths (control: `.cs` files gave 936).
- **Prototype.** Built from the kit's OWN frozen texts by a program (`fromkit.py`, run on a fresh BASE copy). It gives exactly the blob shas the kit names: RG `efe0f8b0745f`, TRG `6290260e40b1`, CI `43e943747aed`.
- **Runs** (python 3.14.10, scratch copy, no lock involved):

  | Run | Result |
  |---|---|
  | BASE | `Ran 166`, OK |
  | Red-first (cells + FLOOR only) | 2 ERRORs, the two ZipReadBudget cells (AttributeError) |
  | Rules 1-3 | `Ran 168`, OK |
  | mNoBudget | FAIL on both new cells |
  | mNoReset | FAIL on the first cell only |
  | mNoCount | FAIL on the first cell only |

  No other red appeared in any run. Cell times are 0.02 s and 0.10 s.
- **Rules check.** `repo_rules.py` gives `RULES: clean (1217 files)` at BASE and after the change (in a scratch `git init` index).
- **Census of `build/tests/` at BASE.** `MAX_MEMBER_BYTES|file_size|judge_zip` is on 0 lines in all 7 files (`/usr/bin/grep -i -c`). Control: `release_guard` is on 10 lines of TRG.
- **Fingerprints.** TPC hashes the workflow with `FLOOR=N`, so FLOOR 168 moves no fingerprint. The run confirms it: all 3 pipeline cells pass.
- **zipfile check.** zipfile truncates a member at its declared `file_size` (CPython 3.14 `_read1`: `data = data[:self._left]`). So the declared size the budget checks bounds the bytes that are actually read.
- **Frozen texts.**
  - The message is 435 B, sha256 `25aceccffb7fcc4d…`.
  - `words.py` gives `WORDS: clean (2 files)` on the message and the 37 added lines; `--control` gives 13 of 13.
  - The seat-id regex gives 0 on both (control `a_X458_b` gives 1). Non-ASCII: 0.
  - Changed lines are at most 115 characters.
- **Prior work.** `matching-refs/heads/b3035d` gives 0 (control b2836 gives 4). `<lane>` is absent. `x458` appears in 0 Briefs names (control x453 gives 2). The last commit on RG is 3eba0c4c (PR 294).
- **Tools.** The `<src>` sha256 values equal B3030A's S6 values (clone, heavy, hosted3, words).

## Chain inputs (each made by an earlier step or present at BASE)

| Step | Inputs | Where they come from |
|---|---|---|
| 1 | kit; `<src>` tools | the kit, BASE |
| 2 | clone; C; Rule 3 | Step 1, the kit |
| 3 | Step 2's tree; L/T lines | Step 2, the kit |
| 4 | Step 3's tree | Step 3 |
| 5 | message file; diff | Steps 1 and 4 |
| 6 | commit; S2 values | Step 5, the stamp |

## D-decisions
- **D1: a byte budget, not a time budget.** Bytes are deterministic and testable. Time varies by machine.
- **D2: 64 MiB per file on disk, all depths together.** By the measured rate (4.18 s per 256 KiB), the worst case is about 18 minutes. This is arithmetic, UNMEASURED.
- **D3: `MAX_MEMBER_BYTES` is kept.** That leaves no other diff, and it is now subsumed by the budget.
- **D4: the root README is not touched.** Its G3 line names no member limit today, and it is not a lane F path.

## Not built here (each item read whole)
- **14:** the open half needs NOT DECIDED 1 (OXPD2-24). The deny-list is empty, so release mode would exit 2.
- **27:** the `.pdb`/`web.config` half is NOT DECIDED 2.
- **17:** a standing limit (records).
- **20:** the runbook line is lane R's, plus a decision.
- **21:** a secret-scan job hardening whose counts can only be measured with a gitleaks run.
- **234:** owned by a later CI round.
- **274:** one start of the edition's host needs a publish (heavy) and perhaps config.
- **repo_rules.py and squash_scan.py:** unchanged.

## Q-questions for Tuesday (defaults)
- **Q1** Budget value. (a) **Default:** 64 MiB. (b) 16 MiB, about 4.5 minutes worst case.
- **Q2** Item 21. (a) **Default:** its own kit later, with a scanner run on the seat's machine. (b) Fold it in here.
- **Q3** Item 274's host start. (a) **Default:** a heavy lane (S or C) does one local start of the oxpd1 publish. (b) Records it as design.
- **Q4** Kit size 12212 B. (a) **Default:** accept.
- **Model:** Opus, routing row C3 (`fleet/specs/model-routing.md:93`, a security surface). The id is `claude-opus-5-5` from `models_latest.json`. S5 is Tuesday's to fill.

## UNMEASURED / PREDICTED
- Hosted runs: that the four hosted guard steps stay clean on the real publish folders (the budget fires on none), the hosted Total and the guard counts. Kit Q2 covers a red there.
- The 18-minute figure is arithmetic.
- That windows python behaves the same.

## Outside the fences
None crossed.
- GitHub calls were `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR.
- Write verbs (`git init`/`add`, `tar`) ran only in `/private/tmp/claude-501/s/203893933550/scratchpad/f3035d/`. A hook refused two commands: an `rm -rf $S/work` (it never ran; nothing was deleted) and a `git -C $D/... init` with a variable path (re-run with literal scratch paths).
- No project file was written. No `cd`, no dotnet, no card read, no `4_Credentials`/`3_Access_Keys` file opened.
- An early scratch fetch went to the shared scratchpad folders `src/` and `base/`; my work then moved to `f3035d/`.

DRAFTER B3035D: DONE
