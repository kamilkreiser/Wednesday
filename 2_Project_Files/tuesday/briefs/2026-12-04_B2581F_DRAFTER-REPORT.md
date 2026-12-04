STARTABLE: YES (after the Stamp; one unknown, the mode-000 probe, is the seat's Step 2 and has a STOP outcome written)

# B2581F drafter report: lane F, seat M189, MPS MPSCALC-121 (sweep B2580 lane MB1)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2581F_SEAT-M189_mps-121-real-unreadable-file-browser-step.md` (121 lines, 0 non-ASCII bytes, 6 four-underscore runs = 5 Stamp slots + READ-WHOLE). Sidecar `.measured` beside it: stamp_check 64 claims, 64 measured, rc 0. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2581F/` (tarball of main `88b8cb93`, `jr.py` Jira reader, `mpscalc121.txt`).

## BLUF
- MPSCALC-121 is NOT fixed on main, but what is left is small. The product side is built: MPS #238 shows the approved sentence and the add chain no longer wedges. The ticket's comment 41701 leaves one clause open: "the browser step with a folder drop or a mode-000 file: NOT MET as written". The only browser test injects the read failure in the page.
- The lane is **test-only**. It adds one Playwright test to `web/e2e/feedback-unreadable-file.spec.ts`: a real mode-000 file, chosen through the dialog's own file input by path, shows the approved sentence. It also corrects that spec's header comment. One commit, no product change, no new word.
- The new test is green at base by design, because the product is already built. Red proof is by two mutants of `attachments.ts` (MU1 reason swap, MU2 catch removed), plus two premise controls (no chmod; an injected override).
- Why it can now be scripted: this is DERIVED from the Playwright 1.63.0 source and was not run. A string path goes to a co-located Chrome as `localPaths` through `DOM.setFileInputFiles`, so Chrome does the read itself. Kit B2535A1 said "Playwright cannot script either", but that was never measured. The seat's Step 2 probe settles it. If the probe does not reach the read failure, the seat STOPs and that becomes a records finding.

## Facts re-measured (instrument, control)
- MPS main `88b8cb937512a4d876934cbe2878df22ae40824d` by `gh api -X GET git/ref/heads/main` at 15:43:47 and 15:47:14. 1 open PR, #240 (3 files, 0 under `web/`). `matching-refs/heads/b2581` 0 (control `b2575` 1).
- `compare 56be6107...88b8cb93`: the 3 `web/` files are all in `web/src/api/generated/`. `web/src/feedback/` and `web/e2e/` are unchanged since #238, so comment 41701's line references hold.
- Jira GET MPSCALC-121: Backlog, 3 comments. Text printed in the scratch file.
- PRs naming 121: 2 (#178, #238). Control: MPSCALC-358 returns 3.
- Records counts for 121: BACKLOG.md 4, JIRA.md 3, CLARIFICATIONS.md 9 (controls 1802, 497, 1302).
- Panes: none for MPS (control: the list holds `tuesday`). Locks: none. `lsof` 5180-5199: nothing. Port 5195 is in 0 SEAT kits of 12-03/12-04 (5193 in 2, 5194 in 1).
- Toolchains: node v24.22.2, Chrome 158.0.8127.107. `id -u` 501.
- Rule 8 (which CI jobs read the changed file): only the web job's stub Playwright step reads the spec. The 4 python-side `os.walk` hits read no spec content, so the dotnet and python jobs are not run.

## D-decisions (drafter's)
- D1: YOURS is the one spec file. `web/src/feedback/**` is read-only, and any product edit is HOLD 72.
- D2: the builder row is C2 and the gate is G2 (tests-only). The level stays `opus` per the commission.
- D3: no frozen test text. The seat writes it; THE WORK gives its shape and THE PROPERTY gives what must hold.

## Q-questions for Tuesday (each with a default)
- Q-1: owned path. The commission says `web/src/feedback/**` and its tests, but the spec lives in `web/e2e/`. Default: own the spec only.
- Q-2: folder drop. Default: not built. The clause reads "or", and the input refuses a directory.
- Q-3: failure while fingerprinting. Default: outside the lane.
- Q-4: unmet premise, for example a root runner. Default: the test FAILS, never skips.
- Q-5: Default: opus, C2 builder, G2 gate.
- Stamp S7 port: the drafter suggests 5195 (free at 15:45).

## Chain table
| step | inputs (made by) |
|---|---|
| 0 | the kit; the project checkout (exist) |
| 1 | clone (0) |
| 2 | clone at S2 (0); node (exists); node_modules (2's npm ci) |
| 3 | base counts and the probe (2); the test (3) |
| 4 | green 3 |
| 5 | green 4 |
| 6 | commit (5) |
| 7 | 6 |

## UNMEASURED
- Whether Chrome 158 on macOS reports a mode-000 file chosen by path with size > 0 and fails its read: PREDICTED, and Step 2's probe measures it.
- All base suite counts. Comment 41701 RELAYS 262 passed and 17 skipped in stub mode at #238.
- Whether hosted CI's `ubuntu-latest` web job runs as a non-root user: measured at the PR's run.
- Lint of the new test. Mutant compile: the drafter compiled nothing, so a mutant compile error is a STOP question.
- STOP-severity checks never run on a real output by the drafter: the premise controls, the mutant red sets and the added-lines prototype check. A failure traceable to the kit's wording is `STOPPED: NEEDS TUESDAY`.

## NEEDS KAM
None. The sentence is already ruled (C-201/C-206), and the lane adds no word and changes no product line.

## Outside-the-fences disclosure
- Read in Tuesday's tree: the commission B2581, the form B2561, sweep B2580, DRAFTER_RULES, the kits B2561C (whole) and B2535A1 (by grep), the tail of B2575 (stamp and launch form), the `launch_when_cool.sh` header, model-routing rows, and models_latest.json lines.
- Read in the project: CLAUDE.md (whole), CLARIFICATIONS.md lines 758, 3765, 3766, 3802 and 3805, root-record counts, and folder listings.
- Read only: `playwright-core/lib/coreBundle.js` inside seat M187's clone at `<P>/.tools/b2561c-m187/clone/web/node_modules/`. I read it by python, read-only. That is another seat's tree, which is now landed and idle.
- Nothing was written outside my kit, sidecar, report and scratch. No Jira write, no git verb other than rev-parse, no npm, Vitest, Playwright, Chrome run or lock, and no `decision_queue.sh` call.
