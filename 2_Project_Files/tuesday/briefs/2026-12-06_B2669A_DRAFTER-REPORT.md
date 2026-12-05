STARTABLE: YES — kit B2669A (seat X285, lane OXU2, owed 301) is stamp-ready at BASE 43bbc0bd; its launch waits for a free heavy slot (both are held by X283 and X284).

# Drafter report B2669A (commission B2669, Tuesday s432, 2026-12-06)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2669A_SEAT-X285_oxpd2-universalprint-jobmap-301.md` (243 lines, 71750 bytes); sidecar `<kit>.measured` (166 lines). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s432/d2669a/`; seat tools in its `seat-tools/`. First `date`: `Sun  6 Dec 2026 01:16:23 AEDT`.

## BLUF
- One commit, 8 files modified (3 code, 2 READMEs, 3 test files), 18 frozen edits applied by `edits_x285.py`. Prototype diff stat (scratch git repo of BASE's eight files): **8 files, +134 / -19**. Nothing was compiled or run.
- (a) `JobMap.Add` sweeps **before** both key checks (BASE: after, `JobMap.cs:73`). New cell JM06 has 2 rows and a one-tick-under control. (b) There is no code change for UserMatch. New cell UM04 has 6 rows, all written as `\u` escapes. (c) `RegistrationId.ToString()` now returns `"[registration]"`, the same pattern as `ReleaseGrantId`. New cell RS04 checks it. A log census over the module finds 0 lines, so there is no log line to mask. The mask covers any line a later host writes.
- Executable total: BASE's + 9. Hosted total 5107 -> 5116 (PREDICTED). Rules count stays 1128.
- 5 mutants. `--list` printed `LIST: 5 mutants, 1 suites, 3 cells`; apply and undo printed equal for 5 of 5. RP-A red proof (PREDICTED): `Failed: 3` (JM06 x2, RS04).
- `stamp_check` exit 0: 166 claims, 166 measured. `stamp_check --selftest` printed `selftest: OK`. Tool selftests: `edits_x285.py rawcheck --control` printed opener 2 and verbatim-close 0; `words.py --control` printed `CONTROL FIRED: 13 of 13`.

## Facts I re-measured, with instruments
- Main: `git ls-remote origin refs/heads/main` printed `43bbc0bd5d0bd7007b1c728f35d12c25bfab905e` at 01:16:23 and again at 01:26. **It has NOT moved** from Tuesday's 01:13 read. `commits/main` matches. Open PRs: 0. The 7 check-runs at BASE are all `success`. `compare/2e356dc0...43bbc0bd`: ahead 3, behind 0, 15 files. 0 of the 15 name UniversalPrint (control: 5 name README).
- Row files: 87 at 43bbc0bd (53 src + 34 tests; computed by program over the 1128-file tarball). This matches the sweep.
- Sweep row read: holds at BASE. `JobMap.cs:68` is the printer-key check and `:73` is `SweepHeld();`. The cloud-key check is at `:63`.
- Owed 301 is at `BACKLOG.md:2341` (controls: 300 at :2333, 302 at :2348; sha256 `5cbe02f2...`). It names no C-entry: `C-<n>` appears 0 times in its 7 lines (control: 305 in the whole file). **Path note:** CLARIFICATIONS lives at `<OXPd_2>/1_Project_Definition/CLARIFICATIONS.md`, not at `<OXPd_2>/CLARIFICATIONS.md` as the commission says. I did not need to read it.
- Log census: pattern `\.Log[A-Za-z]*\(|CreateLogger|ILogger`.
  - 0 lines in each of: `src/Datasec.Suite.UniversalPrint`, its tests, and `src/Datasec.Suite.AdminApi/UniversalPrint`.
  - Control: 4 lines in `src/Datasec.Suite.Server`.
  - The landed cell L03 (`SurfaceTests.cs:232`) already fails if the module references a logging assembly.
- Callers of `RegistrationId`'s text form: none. Jobs and Lab reference the module but name `RegistrationId`, `JobMap` and `LinkLedger` on 0 lines (control: 10 lines). AdminApi reads `.Value` (`PrintRegistrationSubmission.cs:34`).
- Toolchain: dotnet `10.0.404` (drive-local) and gitleaks `8.30.1`. `heavy-slots` reads `2\n` (`od -c`, 01:21). Repository `private` and `permissions.push` both true. `matching-refs/heads/b2669a` 0 (control `heads/b26` 24).
- Seat tools: 6 programs copied with `cp -n` from `d2668a/seat-tools`. Each sha256 equals B2668A's THE TOOLS list. `heavy.py` is `df9add82...`, the same as B2668A's S7.
- gitleaks over scratch copies of the 8 AFTER files: `no leaks found`. Planted control: `leaks found: 2`.
- Over the 134 added lines:
  - `words.py`: clean.
  - Bytes outside printable ASCII: 0. Trailing spaces: 0.
  - Banned call names: 0. `oxpd2`: 0.

## Partition (S3), from every side
Measured by `disjoint2669a.py` over BASE's tree; output in `<d>/disjoint.txt`.
- **No overlap in changed paths.** OXU2's 8 files overlap neither X283's 7 changed paths nor X284's 5 (0 and 0).
- **OXU2 landing first stops neither seat.** 0 of OXU2's paths are on X283's STOP list (B2667A `:211`) and 0 are on X284's (B2668A `:196`).
- **Neither seat landing first stops OXU2.** 0 of X283's and 0 of X284's changed paths are on OXU2's 21-path STOP list. 0 of their paths fall inside the OXU2 glob.
- All 6 planted controls printed True.
- One caveat: B2667A's "NO line in ... any README" fences X283's own writes. It is not a STOP on a README change that lands on main.
- Live state: 2 live OXPd panes (titles "OXPd2 SharePoint scan 345-346" at %1572 and "OXPd_2 signin server README" at %1575; tmux list at 01:21). Load1 was 10.36.

## D-decisions (all Tuesday's defaults; detail in the kit)
- D1: sweep first, before both key checks. This changes the coordinator's B2531B D7 order. The landed summary (`:9`) and README (`:45`) already say "every add sweeps first".
- D2: the read methods are unchanged; only their text changes.
- D3: UM04 is a cell, not just a README rule.
- D4: the `ToString` mask.
- D5: README text.
- D6: no new value.

## Q-questions for Tuesday (7; STOP-class: Q-U1, Q-U2, Q-U3)
- **Q-U1 (STOP):** which form for the sweep. Default: sweep first, before both checks. Alternatives: remove at job end only (the host's wiring; no module code), or sweep only before the printer key (the sentence read literally; mutant `mSweepAfterCloudKey`).
- **Q-U2 (STOP):** UM04 cell. Default: the cell. Alternative: README rule only.
- **Q-U3 (STOP):** the mask. Default: `ToString` returns `[registration]`. Alternatives: a separate masked property, or README text only.
- **Q-U4:** reads stay as they are; text only. Alternative: reads hide aged entries.
- **Q-U5:** one G1 gate.
- **Q-U6:** Opus, level C3, round 1 of 2.
- **Q-U7:** names; READY at Step 0 + 180. Launch only when a slot is free.

## UNMEASURED / PREDICTED
- **Not compiled.** No C# in this lane was compiled, by me or anyone. All test numbers are PREDICTED.
- **UM04's six expected values** rest on general knowledge of `OrdinalIgnoreCase` (simple case mapping, no normalization). A wrong row stops the seat for a Tuesday question.
- **The UM04 mutants' expected reds:** the `InvariantCultureIgnoreCase` mutant assumes ICU treats composed and decomposed forms as equal. The `Ascii.EqualsIgnoreCase` mutant is assumed to compile and return false for non-ASCII letters.
- **Hosted numbers at BASE** (5107, 162, 1128, guards) are RELAYED from B2668A FACT 7 and its stamp S2, which use the same BASE. I measured only the check-run conclusions.
- **Universal Print executable Total at BASE:** not known. The kit uses BASE's + 9.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 numbers | drafter's scratch; Tuesday (S7); GitHub; stamp |
| 2 | files at BASE, edits program, expected diff | Step 1 clone; `<src>` |
| 3 | built BASE, edits program, mutants json, empty `keep-compile` | Steps 1, 2 |
| 4 | compiled AFTER tree, empty `redproof/keep`, BASE blobs | Steps 1, 3 |
| 5 | green tree, empty `keep` | Step 4 |
| 6 | tree after mutants, expected diff | Steps 5, 1 |
| 7 | staged tree, `words.py`, message file | Steps 6, 1 |
| 8 | commit, `origin/main`, `hosted3.py`, S2 numbers | Steps 7, 1; stamp |

No step needs a file that a later step makes.

## Outside-the-fences disclosure
- **Writes.** Only the kit, its sidecar, this report, and files under my scratch folder `d2669a/`.
  - My scratch git repo `proto-git` (no remote) used `-c user.name/user.email` for its single local base commit. Same as B2668A's drafter did. It is not a project repo.
  - Earlier versions are moved, not deleted, to `d2669a/_quarantine_1/`.
- **Commission discrepancy.** The commission's grep `universal|oxu` over the briefs folder matched only `2026-12-03_B2517U_universal-print-on-oxpd/`, an analysis folder with no DECISIONS section. The module's real kit history is named `oxpd2-up-*` (25 files). I read the DECISIONS of the newest module kit, B2605B (X254), and the release core's own kit, B2531B D7.
- **Reads outside the scratch tarball.** `<OXPd_2>/BACKLOG.md` (lines 2333-2348); `<OXPd_2>/CLAUDE.md` (grep only); `ls` of `.tools` and `Briefs/`; `od -c heavy-slots`; `tmux list-panes`; the drive-local `dotnet --version`.
- **Not done.** No decision_queue verb, no Jira, no az, no mail, no board post, no device. No test or build run. No lock taken.
