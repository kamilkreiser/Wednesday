STARTABLE: YES (once Tuesday stamps S1 to S8: BASE main `7e2c053c` holds the landed test project `tests/Datasec.Suite.Panel.UniversalPrint.Tests` with its slnx line, its InternalsVisibleTo and a lock file, so this lane needs NO shared file, csproj, lock or slnx change and does not wait on X212 / pull request 149; its ten new paths overlap no path of lanes A, B, D, X211 or pull request 149, checked from both sides)

# B2531 lane C (U4, seat X216): Secure pick page, pull dialog, release result. Drafter report

Drafter: read-only, Opus, for Tuesday s368. First `date` was `Thu  3 Dec 2026 10:21:54 AEDT`; the kit was written by about 10:31; the sidecar, the prototype and the checks were done by 10:36:30.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2531C_SEAT-X216_oxpd2-up-pick-page.md` (270 lines, sha256 `9d58a940...`), sidecar `.measured` (263 lines, sha256 `93dc76d4...`). `stamp_check.py` prints `263 claims, 263 measured, 0 not measured` (rc 0). Unfilled slots: 9 (`grep -c -F '____'` -> 9: S1 to S8 and the last line).

## BLUF
- **Lane scope:** three pages, rendering only, from the approved v2 screens: U1 (the Secure pick page, with an empty state and a list-read error state on the landed state template), H5 (the pull dialog) and H6 (the release result). 10 new files: 8 under `src/Datasec.Suite.Panel/Apps/UniversalPrint/` and 2 under `tests/Datasec.Suite.Panel.UniversalPrint.Tests/`. No file is modified.
- **Cells, mutants and gate:** 22 cells with 36 cases, and 13 mutants, each decided by its own cell's clause. ONE G1 gate (Q-C6). Predicted numbers: the lane executable goes from `Total: 1` to `Total: 37`; hosted total from 4401 to 4437; rules from 1027 to 1037.
- **What this lane draws less than the screens (each is a Q with a default):** no script behaviour (selection count, Select all, the countdown). No expiry sentence, because the hold period is UNMEASURED per the plan. Only pages and time as job metadata, as the plan says. Rows per page are 1/4/6, worked out from the stylesheet so that the form's submit fits the content area; the design draws 4. The pull dialog has two actions (H5's), not F17's three. The result page has sent and failed lines only. The release buttons are in the content, because the shell's footer is outside the form and the page rules forbid a `form` attribute.
- **One cross-project reader to watch:** `Datasec.Suite.Panel.Tests` R07 (`PageRuleTests.cs:103`) reads every exported type of the panel assembly. The kit makes the seat run that project at Steps 1, 5 and 6, and adds a local guard (U21).

## Facts re-measured (instrument named)
- main = `7e2c053c87471b9c8101e32e0d009231b1ac1b3d` (`gh api -X GET git/ref/heads/main`, 10:22). Open pull requests: 149 only (`pulls?state=open`). Pull request 149 changes 10 files and none is under the lane's paths (`pulls/149/files`). `compare` main...`b2523c/x212-panel-docs` reads ahead 1, behind 0. `matching-refs/heads/b2531` reads 0; the control `heads/b25` reads 9.
- BASE tarball: 1027 files; 0 archive paths matching certificates, keys, `.key` or `.pem` (`tar -tzf | grep -c`).
- Main's push run 46987777940, all 7 check runs `completed success` (`check-runs`). From the job logs (`--allow-escape-sequences`): linux and windows `total: 4401` (two lines each); skipped 4 and 21; failed 0; guards 40/38 and 41/39; rules `Ran 146 tests`, `UNIT-TEST FLOOR: ran 146, floor 146`, `RULES: clean (1027 files)`.
- The test project already exists. The csproj names the panel project and xunit.v3. Its `packages.lock.json` is byte-equal to the Teams test project's (`diff -q`, rc 0). It holds `SkeletonTests.cs` with 1 indented `[Fact` (column-1 count 0). It is in the slnx at `:56`, and its `InternalsVisibleTo` is at `src/Datasec.Suite.Panel/Datasec.Suite.Panel.csproj:10` (`awk NR==` and `grep -n`).
- The panel csproj holds 0 `ProjectReference` (`grep -c -i`), so the views are the panel's own and nothing depends on lane B.
- `PageScan.cs` copies differ. The Panel.Tests copy (sha256 `af120ffc...`) allows `h3` and `b`; the Teams copy (`ce6f7923...`) does not (`diff`). The state template writes `h3` and `b`, so D9 copies the Panel.Tests one.
- No `.cs` file calls `StatePage.Render` or `MessageDialog.Over`: `grep -rln -E` over `src/` lists only `States/README.md`.
- Stylesheet heights, for the rows-per-page arithmetic (`grep -n` over `PanelStyle.cs`): `.cnt` `:64`-`:66`, `.pad` `:70`-`:72`, `.btn-p` `:95`-`:97`, `.row` `:154`-`:156`. Every class the frozen markup writes is defined in the design-system part.
- The approved screens: C-207 (`CLARIFICATIONS.md:2742`), "Approve the v2 screens for build". The U1, H5 and H6 pages at 800x600 were read with `sed`/`grep`. The document's rows are at `:141`, `:142`, `:176` and the answer-10 line at `:221`.
- dotnet `10.0.404` (drive-local `--version`). `heavy-slots` reads `2\n` (`od -c`). Load was `12.70 11.08 9.89` at 10:28.
- Seat tools: 6 copied with `cp -n` from `s367/d2523A/seat-tools/`. The five sha256 values equal kit X211's list, and `heavy.py` is `df9add82...`, the value the commission names.
- **Prototype (the drafter's re-statement, NOT the project's C# scanners):** `<d>/tools/proto.py` rebuilds the shell from `PanelShell.cs` and the four shell pages from the frozen markup. It runs the PageScan rules (tags, attributes, origins, one script, secrets, ASCII) and the design-system class check. All four pages are clean. The exact strings of U05, U07, U08, U10, U13, U15 and U17 hold. The planted `<img>` and `zzq` controls fire.

## D-decisions (all Tuesday's defaults; markup FROZEN)
D1 paths `/panel/universalprint/{held,release,pull}`. D2 has 27 texts. D3 has four views: pull count of at least 1; a result with sent + failed equal to 0 is refused. D4 sets rows per page 1/4/6 with the arithmetic, plus the row markup. D5 is U1 plus `RenderListUnavailable` on `StateKind.ServiceUnavailable`. D6 is H5: Release all or Release it as a POST, and Not now as a link to the apps. D7 is H6: sent and failed with state tags, Sign me out and Stay signed in. D8 is the folder README in the Teams README's form. D9 is `PageScan.cs` copied byte for byte from Panel.Tests.

## Questions for Tuesday (each with its default, in the kit)
- **Q-C1:** is a shared file or a slnx line needed? Default: none (measured). If the seat finds one is needed, that is a STOP.
- **Q-C2:** the pull dialog actions. Default: H5's two. Alternative: F17's release/stay/cancel, which is also the plan's wording.
- **Q-C3:** rows per page. Default: 1/4/6. Alternatives: (a) 2/4/6, letting the button clip on Compact; (b) refuse Compact.
- **Q-C4:** the expiry sentence. Default: not drawn (UNMEASURED hold period).
- **Q-C5:** job metadata. Default: pages and time only.
- **Q-C6:** the gate. Default: G1. Alternative: G2.
- **Q-C7:** script behaviour. Default: none, since the script is a shared file.
- **Q-C8:** where the release buttons sit. Default: inside the content form.
- **Q-C9:** the result lines. Default: sent and failed only.
- **Q5:** Opus, round 1 of 2.
- **Q6:** names and window. READY at Step 0 + 240 minutes; push by Step 0 + 210.

## UNMEASURED
- How the panel browser draws a native checkbox with class `cb`, and its touch size.
- The rows per page on a real M577; every size.
- Whether the C# compiles: nothing was compiled; the Step 4 compile pass with each mutant is the check.
- Whether R07 and the whole solution stay green. Expected yes: no public property name holds a secret word (DERIVED).
- Pull request 149's landing time.
- Whether a held job stays fetchable (the plan's own UNMEASURED); this is why there is no expiry sentence.

## Chain inputs (each produced by an earlier step or present at BASE)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` + `heavy.py`; origin; S2's numbers | drafter scratch; S8; GitHub; stamp |
| 2 | BASE files; the approved pages | Step 1 clone; `Panel_Screens_v2/` (present) |
| 3 | DECISIONS; reading; Panel.Tests `PageScan.cs` | kit; Step 2; Step 1 clone |
| 4 | restored, built BASE; lane files; empty `_quarantine/`, `keep-compile` | Steps 1, 3 |
| 5 | compiled tree; json; empty `keep` | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; `words.py`; message file | Steps 6, 1 |
| 8 | commit; origin/main; `hosted3.py`; S2 numbers | Steps 7, 1; stamp |

## Outside the fences (disclosure)
- Writes:
  - The kit, its sidecar and this report.
  - Under the new scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2531C/`: `base.tar.gz` and `base/`, `hosted/` (3 logs), `seat-tools/` (6 files), `tools/measure.py`, `tools/proto.py` and `stamp_check.out`.
  - **One stray write:** `/tmp/claude-501/x` (115 bytes, the output of one `grep -rln`), outside the scratch folder. It was not deleted (fence: never delete); Tuesday may quarantine it.
- One in-place edit of the kit used Python with `os.replace` (two sentence replacements, each asserted once). `stamp_check.py --init` wrote the sidecar skeleton, and `measure.py` filled it.
- Reads outside BASE, all READ ONLY: the screens folder (U1, H5 and H6 pages, the doc, `screens.tsv`), `CLARIFICATIONS.md` (lines `2742`-`2756` plus a `grep` for gate B), `02_architecture.md` (a `grep` for F17), the project `CLAUDE.md`, and `BACKLOG.md` (a `grep` for OXPD2-67).
- Also read: the siblings' kits A, B and D, by `grep` only for the partition. Their files were not opened whole.
- `Source_Documents/`: excluded from every `grep` (`--exclude-dir`). No key folder was read.
- No git verb was run on any project repo. GitHub calls were GETs only, under OXPd's `GH_CONFIG_DIR`. There was no build, test, device, tenant, Azure, Jira or browser call. `tmux list-panes` was read only.
