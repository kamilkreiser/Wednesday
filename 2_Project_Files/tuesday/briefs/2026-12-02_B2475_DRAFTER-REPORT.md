STARTABLE: YES

# B2475 drafter report: kit for seat X193, OXPd panel lane L9 (the panel test scaffold)

Drafter: read-only, Opus, for Tuesday s363. First `date` `Wed  2 Dec 2026 16:33:05 AEDT`; kit written after `16:42:17`; sidecar filled and `stamp_check.py` rc 0 at about `16:48:12` (`date`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s363/d2475/`.

- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2475_SEAT-X193_oxpd2-panel-scaffold.md` (69735 bytes, `wc -c`).
- Sidecar: `...SEAT-X193_oxpd2-panel-scaffold.md.measured` (140 claims). `stamp_check.py <kit>` printed `stamp_check: 140 claims, 140 measured, 0 not measured`, rc 0.
- Seat tools: `<d>/seat-tools/` (nine files; `heavy.py` left for Tuesday to place, Stamp S8).

## BLUF
1. **The lane is small and startable now, beside X192:** 11 paths (9 A, 2 M). Eight frozen files (3 test project files, 3 `SkeletonTests.cs`, the slnx, the panel csproj) written by `apply_l9.py`; 3 lock files written by ONE unlocked restore. 3 new cells (Total +3), 3 mutants.
2. **The lock-file proof** (kit section THE LOCK FILES, L1 to L8): the files are absent before; ONE unlocked restore without `CI`; each file's birth time and mtime fall inside that job's clock window; the log names each new project; the bytes are PREDICTED equal to the landed panel lock file `3244787c...` (the five landed copies are byte-equal); no landed lock file is rewritten; the locked restore with `--force` accepts all 60 and leaves them byte-equal; the staged and committed blobs are checked again. A byte difference with the same package set is a DEVIATION; a different package set is a STOP.
3. **Hosted predictions at main `4d19333a`:** total 4087 (4084 + 3), succeeded 4083 on Linux and 4066 on Windows, skipped 4/21, rules 996 (987 + 9), unit 133 with floor 133, guards 40/41.
4. **The release guard, `repo_rules.py` and the unit-test floor need no change.** No STOP question is owed on commission item 4.
5. **One breach by time with X192 (Q4).** X192's pre-push rebase rule (its kit line 98) STOPs on any change under `S/` at any depth or under any `tests/Datasec.Suite.Panel.*` folder. This lane makes both kinds of change. So Tuesday lands this lane only after X192 is READY or has landed. From this lane's side, X192 landing first is not a stop.

## Facts re-measured (instrument; control)
- main `4d19333ac10e218f140677ea294006b5324d4d5e` (`gh api -X GET commits/main`, 16:33:39). Open PRs: 0. `matching-refs/heads/b2475`: 0. `.private`/`.permissions.push`: `true true`.
- Push run `ci` 46817170696, attempt 1, 4 of 4 success. Linux total 4084, succeeded 4080, skipped 4, GUARD 40; Windows total 4084, succeeded 4063, skipped 21, GUARD 41; rules 987 files, floor 133/133 (from the saved logs by `grep -o`). `hosted3.py` printed PASS. Control `--total 4085`: FAIL 4, rc 1.
- Tree: 987 blobs, not truncated. The three new folders hold 0 paths (control: Teams 6). There are 56 csproj, 56 `packages.lock.json` and 56 slnx project lines, plus the Server's `packages.oxpd1.lock.json`.
- Landed panel test projects: 5 csproj `985eb4d9`, 5 lock files `3244787c` (6270 bytes, 161 lines, no final line feed), 5 `PageScan.cs` `6e659827`. Each `SkeletonTests.cs` differs from Teams' in the namespace line only (`diff`).
- `AssemblyMarker` is `internal` (`AssemblyMarker.cs:6`), so the `InternalsVisibleTo` lines are needed to compile.
- `Microsoft.Testing.Platform.xml:3824` holds the zero-tests exit-8 sentence (`grep -n -i -F`), which is why each project gets one cell.
- `lockcache.py` over the landed panel lock file: 17 packages, 0 missing from `<project>/.tools/nuget-packages`. Control (absent folder): 17 missing.
- `<d>/sim` (BASE tree, scratch git index only):
  - `apply_l9.py` check/apply/re-apply/check printed `6 ABSENT, 2 BASE`, `APPLIED 8 of 8`, `APPLY REFUSED` (rc 1), then `0 ABSENT, 0 BASE, 8 FROZEN`.
  - `mutants_c3.py --list` printed `LIST: 3 mutants, 3 suites, 3 cells`; the bad row was `LIST REFUSED`; apply/undo ×3 each printed `equal True`.
  - `words.py`: control 13 of 13; `WORDS: clean (2 files)`.
  - `repo_rules.py` (lock files stood in by the landed copy): `RULES: clean (996 files)`.
  - B2xxx/X1xx scan of the added lines and the message: 0 (control `_B2475_`/`_X193_`: 2).
- X192's kit: line 24 forbids it any csproj, slnx or `InternalsVisibleTo`; line 94 names L9 as the owner of the slnx and the Panel csproj; line 98 is the rebase rule. Today's and yesterday's 32 SEAT kits: 0 lines name the new projects or the Panel csproj (control: X192's kit, 1 line naming `Panel.Teams.Tests`).
- Machine: `heavy-slots` reads `2` and a line feed; load1 12.01 at 16:37 and 27.99 at 16:42; 721 GiB free; live panes X192 and X191 (R387's pane was not listed at 16:37).

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1 to S8 | Tuesday's stamp |
| 1 | `<src>` (9) and `heavy.py`; origin; S2 numbers; X192 STATUS | drafter scratch; Tuesday; GitHub; X192 |
| 2 | BASE files; `scaffold_l9.json` | Step 1 |
| 3 | `apply_l9.py`, json, `mutants_l9.json`; restored and built BASE; empty `keep-compile` | Step 1 |
| 4 | the pinned tree, `locks-new.sha256`, `mutants_c3.py` | Steps 3, 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree, `locks-new.sha256`, `words.py`, message | Steps 5, 3, 1 |
| 7 | the commit, `origin/main`, `run_step.py`, `hosted3.py` | Steps 7a/7b, 1 |

## D-decisions (Tuesday's as coordinator)
- D1 names: Hub, Common, UniversalPrint. D2 frozen eight plus restore-written locks. D3 the landed skeleton cell. D4 no `PageScan.cs` copy. D5 three mutants, one edit. D6 no README, package, props, guard, rules, ci or floor change. D7 landing order against X192.

## Q-questions (each with its default)
- Q1 names: default `Panel.Hub.Tests` / `Panel.Common.Tests` / `Panel.UniversalPrint.Tests`, namespace equal to the project name.
- **Q2 (STOP-CLASS): default a.** NuGet's one unlocked restore writes the lock files, proved by L1 to L8. Alternative b: freeze a byte copy of `3244787c` (the B2159 D2 form). An offline restore error under a means STOP.
- Q3: default no `PageScan.cs` copy now.
- **Q4 (STOP-CLASS): default a.** Build and push now beside X192; land only after X192 is READY or has landed. Alternative b: launch only after X192 lands.
- Q5: default no Jira by the seat; a records pass may file the ticket.
- Q6: default three mutant rows. Alternative: one row and a named limit for the other two.
- Q7: default one G2 gate on Opus, round 1 of 2, an Opus seat, READY at Step 0 + 180, push by Step 0 + 160, pane `Datasec/OXPd2-X193`.

## UNMEASURED
- A fresh unlocked restore of a NEW project, with no lock file present, behind the runner's closed proxy. The RELAYED precedent is X103's unlocked restore, which rc 0 and wrote changed lock files; the cache holds every package.
- Whether NuGet writes byte-identical lock files on a fresh write (PREDICTED; L5 handles a difference).
- NuGet's exact `Restored` line wording (L4 says so).
- Every build and test number.
- Whether a `--no-restore` mutant build works for these suites (RELAYED: B2159's `mPanelRenamed` matched).

## Outside-the-fences disclosure
- Wrote only the kit, its sidecar, this report, and scratch under `<d>/` (including `<d>/seat-tools/`, as drafter B2474 did with `d2474/seat-tools`).
- `git init` and `git add` ran in `<d>/sim`, a scratch folder in the TUESDAY tree (no commit). Its three lock files are scratch copies made to measure `repo_rules.py`.
- GitHub: GET only, under OXPd's `GH_CONFIG_DIR`, including the tarball of main. No Jira call. No project repo write. No dotnet run.
- Read the B2159 X84, B2200 X103 and X192 STATUS files: last line or one grep line each, not whole.
- One hook-refused `rm` of a non-existent scratch folder (nothing deleted).
- No card id read. No decision-queue call.
