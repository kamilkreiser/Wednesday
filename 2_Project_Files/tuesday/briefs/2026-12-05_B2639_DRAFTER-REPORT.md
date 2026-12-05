STARTABLE: YES (after Tuesday stamps S1 to S8. At 14:53 to 15:00 AEDT neither the clone nor the origin blocks an adoption.)

# DRAFTER REPORT, commission B2639 (seat X273, successor of X272 on lane A / OXHR slice 1)

Drafter: read-only Opus, for Tuesday s413. First `date` 14:53:05 AEDT, last 15:01:56 AEDT, Sat 2026-12-05.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2639_SEAT-X273_oxpd2-host-teams-scan-and-mail-send-finish.md` (91075 bytes, 277 lines, sha256 8d4e1f970a9c1e1568084c03adbd0c298f427ed7f3c080a2a517f4c95e5c1b12). It has 9 four-underscore lines: S1 to S8 and READ-WHOLE.
Sidecar: same path + `.measured` (187 lines). `stamp_check.py <kit>`: 187 claims, 187 measured, rc 0. Of those, 106 sidecar lines are carried from X272's sidecar (same line text, same literal) and 81 are the drafter's own.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s413/d2639/` (`build_kit.py`, `side.py`, `manual.txt`, `state.txt`, `misc.txt`, `logs-read.txt`, `checks-copy-run.txt`, `x272-checks-copy.py`, `idscan.py/.txt`, `staged.diff`, `afr-*.cs`, `carry-check.txt`).

## BLUF
The kit is X272's stamped kit with the parts the commission names rewritten:
- Names: seat X273, files `2026-12-05_B2639_X273_*`, pane `Datasec/OXPd2-X273`. The lane, clone and branch stay X266's.
- BASE is 9033a91a.
- Step 0/1 ADOPT X272's staged index. The refusal checks are the ones the commission lists.
- The reading list is cut to the commission's list.
- The work is Step 6 from the locked restore, then Steps 7 and 8.
- The window is 120/105/150.
- FOR TUESDAY carries the G1 brief and X272's DEVIATIONS.

A program checked that these sections are carried line for line (`carry-check.txt`, 21 ranges, every line found): THE AUTHORITY, D1-D9, OWNED PATHS, SHARED FILES, FACTS, NEW CELLS, MUTANTS, REQUIRED, CONTROLS, TOOLS, CORRECTIONS 1-2, STANDING, HOLDS, PRIOR WORK table, FOR RECORDS, the G1 brief, and Q-D1, Q-D3-7 and Q-D9.

## Facts re-measured (instrument; control)
- **origin main:** 9033a91a5600faa85b85f17944b79d5f2b859351, committed 03:19:17Z. 0 open PRs. `matching-refs heads/b2631a` 0 (control `heads/b26` 15). Push run 47472587615: ci, push, success. Source: `gh api -X GET` at 14:53:44.
- **Clone:** HEAD 9033a91a, branch `b2631a/x266-host-teams-scan-and-mail-send`, rev-list 9033a91a..HEAD 0. BASE RULE rc 0. `origin/main` in the clone is 9033a91a.
  - porcelain: 11 staged rows (9 `M `, 2 `A `), nothing unstaged, no `??`.
  - staged stat: 11 files, +1231, -35.
  - staged sha256: 788d6b29...1cfff, equal to X272's HANDOVER.
  - worktree-vs-index sha256: e3b0c442... (empty).
- **Tools:** `<src>` and `<lane>/gate` both match THE TOOLS, 6 of 6. `mutants_x266.json` 4334b86d..., `x272-checks.py` 4233fc1d..., `x272-commit-msg.txt` 21cd1b77... (subject 224 chars). `predictions.txt` 273982.... `keep` holds 12 entries; there is no `out`.
- **Processes and locks:** `pgrep b2631a-x266` printed nothing, rc 1. No `wave1-*` lock folder. `heavy-slots` reads '2\n'.
- **Panes:** one OXPd2 pane, %1503 (X269, lane D), running its mutant run.
- **Lane B's commit (06cfc211..9033a91a):** 4 files (+294/-11), none of them ours or on the STOP list. In `AgentFrameRecorderCellTests.cs` the indented `[InlineData(` count goes 18 -> 26 (Fact 6 -> 6, Theory 2 -> 5, Member/ClassData 0). So Server.Tests should be 569 + 8 = **577** (DERIVED).
- **`x272-hosted-main.out`** (X272's hosted3.py read of BASE): total 4993 on both legs, skipped 4/21, GUARD 48/49, Ran 161, FLOOR 161, RULES 1125, PASS. So the targets are --total 5036, --rules 1127, --guard 48/49.
- **ci.yml at 9033a91a:** the publish lines are :79, :85, :114, :118 and the guard lines :81, :87, :116, :120. Unittest is at :254 and repo_rules at :260.
- **Drafter's run of a byte-equal COPY of `x272-checks.py`** over the staged index: `CHECKS PASS 8 of 8`, rc 0. All 8 controls fired.
- **Seat-id scan** for X273/B2639 (case-insensitive, underscore-aware) over the 1231 added lines plus the message: 0. Controls `_X273_`, `_x273_` and `_B2639_` fired.
- **Last four main push runs:** 5m41s to 8m32s. BACKLOG 287 and 312 are still `[ ]` (:2215, :2415).

## Window arithmetic (kit HEAVY)
- Adoption and reading: 25
- Step 6 heavy: 60 (restore 5, build 5, Server.Tests 5, solution 10, publishes 20, guard/unit/rules 5, waits 10)
- Checks: 10
- Commit and push: 10

That gives **push by +105**. The hosted run adds 15, so **READY at +120**. There is no new heavy job after +90. **HARD STOP at +150** (READY + 30).

## Chain inputs (kit CHAIN INPUTS)
Every Step 6-8 input exists at BASE or in X272's lane. Steps 3-5 are done.

## D-decisions (the drafter's; Tuesday may overturn)
- **D-A: the staged diff is FROZEN.** The kit narrows THE CONTROLS ("yours to fix") and the Compile HOLD. Any TS/MC/L13/L14 red or compile error becomes `STOPPED: NEEDS TUESDAY`. Reason: the compile pass and the mutant run were made on exactly this diff, and the commission says no mutant re-run.
- **D-B: a `main` move uses X272's ff form** (`fetch` + `merge --ff-only`, staged index kept; the staged sha must stay 788d6b29...). After it, Step 6 runs again from 6.2.
  - The hosted numbers for a `main` that S2 does not name are a STOP, never guessed. This tightens the carried line "re-derive from the new main's push run".
- **D-C: lane D's landing is NOT a STOP** while it touches only SignInRoutes, SignInCellTests, PanelScanStartDeviceTests or CompositionCellTests. `ST/CompositionRig.cs` stays a STOP, because it is on the carried STOP list.
- **D-D: Step 6.4 STOPs on a Server.Tests total other than 577.**
- **D-E: the X273/B2639 id scan is the seat's own extra check.** `x272-checks.py` is run unedited, in place.
- **D-F: REFUSE now expects `keep` PRESENT (12 entries) and `out` ABSENT.** X272's kit refused on `keep`.

## Q for Tuesday (each with a default)
- **Q1 (D-A):** Is a red or compile error on the frozen diff a STOP, rather than the seat's fix? Default: yes.
- **Q2 (D-B):** Is a `main` that S2 does not name a STOP for the hosted numbers? Default: yes. S2 should name lane D's PR and its delta if one is open.
- **Q3 (D-C):** Should a lane-D landing that touches `CompositionRig.cs` stay a STOP? Default: yes.
- **Q4 (D-D):** Is a Server.Tests total other than 577 a STOP? Default: yes.
- **Q5:** Is X272's commit message used unchanged (224-char subject)? Default: yes.
- Plus the kit's Q-D1 to Q-D9: Q-D2 and Q-D8 are rewritten, the rest are carried.

## UNMEASURED
- Publish timings in this lane.
- The local GUARD counts for the oxpd1 editions, 46/47 (RELAYED from X266's S2).
- Whether a staged-index `merge --ff-only` keeps the index on a future move. It is DERIVED from git's two-way merge; X272 did it with unstaged changes only.
- Toolchain versions (RELAYED).
- Nothing was built or tested by the drafter.

## Outside the fences
None. The drafter wrote only the kit, its sidecar, this report and the scratch folder; the kit and sidecar went through a temp file and `os.replace`. In `<clone>`, and in X269's clone for one `status --porcelain`, it ran read git verbs only, all with `--no-optional-locks`. `gh` was `-X GET` only, under OXPd's GH_CONFIG_DIR. No cd, no /tmp, no write in `<project>`.
- The one run of a program: a COPY of `x272-checks.py`, which only reads git.
- The one `--init` of the sidecar was rewritten by `side.py`.
