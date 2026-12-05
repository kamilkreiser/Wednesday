STARTABLE: YES — lane F (OXP, seat X271) has actionable page work at OXPd main 06cfc211: 303 m1 (which control wins, by a reader of the posted values), 303 i2 (a handle given twice) and 303 i1 (the paths summary) are open at source, and 314's page parts are words; queued behind X266 and X267 for a heavy slot

# B2636F drafter report (commission B2636, lane F = OXP, seat X271)

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2636F_SEAT-X271_oxpd2-up-release-form-and-page-texts.md` (68167 bytes). Sidecar beside it: `.measured` (29916 bytes), `stamp_check.py <kit>` -> `163 claims, 163 measured, 0 not measured`, rc 0. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s411/d2636f/` (seat tools in `seat-tools/`). Reading total for the seat about 170 KB (the kit 68, the project CLAUDE.md 12, the edits program 17.5, the expected diff 17.4, five landed files, two verdicts' findings, the X216 sections), well inside one Opus window. First `date` 13:35:11 AEDT.

## 1. Differences from sweep B2630 found at source (FIRST, as the commission asks)
1. **Main moved** `bc60ff07` -> `06cfc211` (pull request 188). `compare` printed `[1,0,3]`: `.github/workflows/ci.yml`, `build/tests/test_oxpd1_edition.py`, `build/tests/test_release_followups.py`. It touches none of this lane's paths. The unit count and floor are now 161 (`ci.yml:253 FLOOR=161`; rules log `Ran 161 tests`). The tree still holds 1125 files, equal by `cmp` to B2630's `tree.txt`.
2. **303's "word the error state" is ALREADY ON MAIN.** `UniversalPrintStrings.cs:190` reads `"No print job is released from this page."`. Commit `0b61c05f` (pull request 160) changed it; I read that commit's patch by GET. B2630 marked the item CARRIED. Kit X224 kept the key name `JobsStayHeld` on purpose (its Q-F2-2). **To records:** 303's m2 half can be ticked against PR 160. I did not check whether R415's list holds it (I do not read that kit).
3. **"Make a row's Print send only its job" cannot be done by the page alone.**
   - The page scan's attribute list (`PageScan.cs:22`-`:25`) holds 12 names, with no `form`, `formaction` or `id`.
   - Forms do not nest (GENERAL KNOWLEDGE).
   - So the kit pins WHICH WINS in a pure reader, `HeldJobsPage.ReadRelease`, which the host calls. This is Q-F1.
4. **314's On text and the two status lines are the screen design's own wording.** They name designed parts that are not built yet:
   - auto release at sign-in: `02_architecture.md:81` F17 and `:113` F53;
   - the server admin console where a Printer Administrator registers printers: `:111` F51 and `:379` C16. Deviation register row DEV-06 is RULED on C-14 "As assumed".

   The sweep said "correct" them. The kit KEEPS them and writes in the README what the host owes before it serves U3 and U4. Rewording an approved screen text is the product owner's decision (Q-F4).
5. **314 I-1's page part is words only.** The re-check of the policy and the form key on the post stays with OXHR2, as the commission says.
6. **Line pointers.** The form spans `HeldJobsPage.cs:45`-`:53` (the sweep said `:52`). `AutoReleaseConfirmPage.cs:22`-`:25` and `UniversalPrintStrings.cs:210` and `:213` match.
7. **A neighbouring file the lane must not edit.** `Apps/Common/CommonLayout.cs:71`-`:72` (lane OXA's, outside this lane) reads `UniversalPrintText.PrintSelected` and `Refresh`. `Panel.Common.Tests` pins their text. So no UP string or key changes, and the kit runs the Common executable too.
8. **Seat id X271 appears in other files.** `grep -c -i X271` printed 1 in the commission and 4 in lane E's kit (`2026-12-05_B2636E_SEAT-X270_...`). That kit names its neighbours; I counted it only and did not read it. No other kit uses X271, so the id is kept.

## 2. Facts re-measured (instrument; control)
- **Main.** `commits/main` returned `06cfc211b38c8382502b0045efb6e6af872fcd1d` at 13:35:17. Open PRs: 0. Check-runs: 7 of 7 `completed success`.
- **Push run 47457399500**, read from the job logs with colour stripped:
  - linux: `total: 4985`, `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`;
  - windows: `total: 4985`, `skipped: 21`, `GUARD: clean (49 files)` and `(47 ...)`;
  - rules: `Ran 161 tests`, `UNIT-TEST FLOOR: ran 161, floor 161`, `RULES: clean (1125 files)`.
- **Owned files.** 17, the same as B2630.
- **Disjointness.** `disjoint2636f.py` (a copy of B2631A's program) checked the lane against X266's 11 paths, X267's 4 files, lane D's 5, lane E's 34 and the 4 records files. It printed `pairs with F 5 overlapping 0` and `F owns exactly 17: True`. All four controls printed `True`.
- **Test census at BASE.** The UP test project has 36 labels: 20 `[Fact]` and 45 `[InlineData(`, so 65 cases (DERIVED; gate B2584 RELAYED 65/0). AFTER: 40 labels, 22 + 58 = 80.
- **BASE to AFTER hashes and line counts.** Five files, all in the kit's THE FILES.
- **The edits program.**
  - `proto` printed `GROUP all: 14 edits in 5 files, 0 new files`, rc 0.
  - Re-apply control: rc 1 at `EDIT E01 ... OLD-count 0`.
  - `rawcheck` printed `RAW-OPENERS TOTAL 0`; its control printed opener 2 and close 0.
- **The added lines.** 145 added and 12 removed. Every byte is printable ASCII (0 outside). Longest line 156 (BASE's longest is 159).
  - `words.py` printed `WORDS: clean (1 files)`; its control printed `CONTROL FIRED: 13 of 13`.
  - B-number and seat-id count 0 (control 3); `oxpd2` 0 (control 1); the forbidden calls 0 each (control 1).
  - `gitleaks dir` printed `no leaks found`; a planted control printed `leaks found: 2`.
- **Mutants.** `mutants_c3.py --list` printed `LIST: 9 mutants, 1 suites, 40 cells`. Each mutant's OLD occurs once in the AFTER file.
- **A Python model** of U36 to U39 (`model_check.txt`, DERIVED, not the C#): AFTER red on none; each mutant red only on its expected cells.
- **Machine and repo.** dotnet `10.0.404` (drive-local); gitleaks `8.30.1`. `heavy-slots` reads `2\n`; one lock `wave1-heavy.lock.d` was held at 13:48 (another lane's run). Lane folder absent (`x271|b2636` 0, control `x26` 9); Briefs 0 (control 24); `matching-refs/heads/b2636f` 0 (control `b26` 14). `[private, push]` is `[true,true]`. The shared checkout `<repo>` does not hold BASE (rc 128; HEAD `6e2629b`); deploy key and identity are present.
- **Cards** (read with `decision_queue.sh show` into scratch):
  - `datasec-oxpd-299-default-options-set-1205`: ruled a.
  - `datasec-oxpd-panel-font-1205`: ruled a.

## 3. D-decisions (frozen in the kit)
- **D1:** `HeldJobsPage.ReadRelease(picks, jobs)`, a pure reader that the host calls.
- **D2:** a row's Print wins and the ticks are not read. With no row Print, the ticks are released in the order posted. The reader returns null for two row Prints, a value that is not a handle, a tick given twice, more than 6 ticks, or nothing.
- **D3:** `Render` throws `ArgumentException("A job handle given twice is refused.", nameof(view))` on a repeated handle (ordinal comparison). A bad handle still fails as `BadHandle`.
- **D4:** no shown text changes. The confirmation summary and README say the checks belong to the drawn page only. Two README Limits lines name what is owed before U3 and U4 are served.
- **D5:** no rendered byte, string, class or key changes.

## 4. Q-questions for Tuesday (each with its default)
- **Q-F1 (STOP-CLASS), 303 m1's form.** Default: the pure reader in the page. Alternatives: (a) words only, leaving the reader to the host; (b) split the form, which the scan's attribute list does not allow; (c) drop the row Print, which is a design change.
- **Q-F2 (STOP-CLASS), which wins.** Default: the row's Print wins and the ticks are not read. Alternatives: the ticks win, or a form holding both is refused.
- **Q-F3, a handle given twice.** Default: `ArgumentException`. Alternative: `BadHandle`.
- **Q-F4 (STOP-CLASS), 314's texts.** Default: KEEP them and add README Limits lines. Alternative: reword now, which needs the product owner's card first and changes U24, U25, U27 and U31.
- **Q-F5, cap on ticks.** Default: more than 6 is refused. Alternative: no cap.
- **Q-F6, gate.** Default: ONE G1 gate.
- **Q-F7, model.** Default: Opus C2, round 1 of 2.
- **Q-F8, names and timing.** Default: X271, branch `b2636f/x271-oxpd2-up-release-form-and-page-texts`, pane `Datasec/OXPd2-X271`. READY at Step 0 + 180; QUEUED behind X266 and X267.
- **Q-F9, mutants.** Default: 9 rows. Alternative: one more for the reader's ordinal compare.

## 5. Item 299, the font and the grants
- **299 is not touched.** This lane builds no print or scan option; the README's `## Not built` keeps the job's options.
- **The font is not touched.** The lane writes no style or font line.
- **No grant is needed.** There is no device, tenant or Azure action.

## 6. UNMEASURED
- Nothing of the C# was compiled. The frozen code and the nine mutants' NEW texts get their first compile at the seat's Step 3 (a STOP on any error). The analyzer and nullable behaviour of `ReadRelease` is unproven.
- Every test number is PREDICTED: UP executable 65 -> 80; hosted 4985 -> 5000; rules 1125; unit and floor 161.
- The Python model is not the C#.
- How much heavy time the lane takes: 90 minutes is a DERIVED estimate.
- When a slot frees.
- Whether R415 already ticks 303's m2 half.
- Whether lane E's landing changes `PanelHtml.Handle` or `IsHandle`. The kit makes that a STOP in SHARED FILES AND MAIN.

## 7. Outside-the-fences disclosure
- **Writes.** Only the kit, its sidecar, this report and scratch under `s411/d2636f/`. Superseded scratch versions were moved to `d2636f/_quarantine/`, never deleted.
- **Not run.** No build, test, az, docker, ssh, Jira, mail or browser. No `decision_queue.sh list`. No `/tmp`. No `cd`.
- **GitHub.** Reads only, by `gh api -X GET` under OXPd's `GH_CONFIG_DIR`. No token was printed.
- **Reads in the OXPd project folder.** `BACKLOG.md` (copied into scratch with `cat` redirection), `CLAUDE.md`, `CLARIFICATIONS.md` (grep), `Design/02_architecture.md` (grep), `Registers/DEVIATION-REGISTER_DRAFT.md` (grep), `Panel_Screens_v2*` (grep), `Analysis/A3...` (sed). No `Source_Documents/` and no key folder.
- **Not read.** Lane D's and lane E's kits, reports and scratch. The only contact was the `grep -c` count of X271 across the briefs, which counted lane E's kit.

LAST READ: Sat  5 Dec 2026 13:56:43 AEDT
