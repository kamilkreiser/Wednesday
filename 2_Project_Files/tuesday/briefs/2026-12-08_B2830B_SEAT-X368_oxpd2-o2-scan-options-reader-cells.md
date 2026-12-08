From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X368 (kit B2830B): one device-stub cell per failure class of the scan options page's production reader (BACKLOG 415). A new test file only.** One commit, gate **G2**. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET)
`<project>/BACKLOG.md:3263`, item 415 (PR 234 gate F1, Minor, RELAYED): "Owed before part 2 sends anything: one device-stub cell per failure class." `Oxpd1PanelDeviceOptions` (`SV/Panel/PanelDeviceOptions.cs:107`), one admin-credentialed scan call per read, refuses on: no device record (`:143`), an answer other than `Answered` or a missing value (`:153`), any other exception (`:164`), each `PanelDeviceOptionsException` with the fixed text "The device's scan options were not read." (`:89`-`:93`). A default set with no file type or colour mode throws inside `.First()` (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs:338`, `:341`). Every cell swaps the reader for a fake: `OT2/ScanOptionRoutesCellTests.cs` holds `PanelDeviceOptions` on 1 line (the seam) and `Oxpd1PanelDeviceOptions` on 0 (`grep -c`).
**Overlap (the sweep's warning):** scan-options part 2 would own `PanelDeviceOptions.cs` and `ScanOptionRoutes.cs`; no part-2 kit exists (grep of today's and yesterday's kits, MEASURED). This kit touches neither (a NEW file), so part 2 may land either side. 415 stays open for F4-F6.
**Who else can call this with a value they choose:** nobody (a test file only).

## THE CELLS TO BUILD (CLOSED; new class `PanelDeviceOptionsReaderTests` in `OT2/PanelDeviceOptionsReaderTests.cs`, namespace `Datasec.Suite.Server.Tests.PanelCells`, prefix `DO`, free at f0daf636 by `git grep`, control `SQ` 18)
Form: `OT2/PanelScanStartDeviceTests.cs` (N26-N29: a loopback HTTPS device on the rig's pin, `ScanStartDevice` `:291`; synthetic values; no-value log check). The device answers GetBasicOptionsProfile and GetDefaultBasicOptions, each an ASSUMPTION (say so). The reader as the host binds it, or direct (`SV/Datasec.Suite.Server.csproj:24` InternalsVisibleTo); say which.
- **DO01** (control): both answered: lists, file type and colour mode come back; each call seen once, as administrator.
- **DO02** no device record: a device name the table lacks: refused, the device saw 0 requests.
- **DO03** not `Answered`, rows `profilefault`, `defaultsfault` (a SOAP fault), `nocredential` (the store lacks the admin secret): refused.
- **DO04** a missing value, rows `noprofile`, `nobasic` (answered with no profile / no option set): refused.
- **DO05** any other exception, rows `nofiletype`, `nocolormode` (a default set lacking that element), `wrongpin` (the device presents another certificate), `malformed` (an answer that is not XML): refused.
Each refusal: `PanelDeviceOptionsException`, the fixed `Message`, no inner exception; no log line holds the admin value plain or as its Basic header.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2830b-x368`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-b`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `SV` = `src/Datasec.Suite.Server`, `OT2` = `tests/Datasec.Suite.Server.Tests`. Branch `b2830b/x368-scan-options-reader-cells`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 1 row of `<src>/owned_x368.txt`, `A`. Any other path (the reader, the routes, `ScanOptionRoutesCellTests.cs`, a shared rig): STOP; a cell needing one is a STOP question.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2830b` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x368` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2830B_X368_STATUS.md`: `PROGRESS B2830B-X368: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Every step APPENDS `WORKING: Step <n> <what> <clock>` (`date` in the same command); no later publish drops one.
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'Oxpd1PanelDeviceOptions' -- tests` prints nothing and `git ls-files OT2/PanelDeviceOptionsReaderTests.cs` prints nothing (control `git grep -c -F 'HostType("IPanelDeviceOptions")' -- tests` prints 1 file). Read the READ LIST. BASE (HEAVY): locked restore, build, the Server test executable whole; its Total (0: STOP).
2. **The cells.** Build `0 Warning(s)`; Server Total = Step 1 + 11 (DERIVED from the list above: 2 facts + 9 rows; recount by program from the file), Failed 0; a filtered run of the class first (`-class Datasec.Suite.Server.Tests.PanelCells.PanelDeviceOptionsReaderTests`; print its Total; 0: STOP).
3. **Mutants:** `<lane>/scratch/mutants_x368.json` (`mutants_c3.py` form, lines 1-40); suite `server`: project `OT2/Datasec.Suite.Server.Tests.csproj`, exe `OT2/bin/Release/net10.0/Datasec.Suite.Server.Tests`, prefix `SV/`. Rows on `SV/Panel/PanelDeviceOptions.cs`: **mOutcomeIgnored** (`result.Outcome != Oxpd1Outcome.Answered || ` removed): `PanelDeviceOptionsReaderTests.DO03`; **mCatchPassesOn** (the catch-all's throw -> `throw;`): DO05; **mNoRecordReads** (the record check passes an unknown name on to a default device): DO02 (write its NEW so it compiles). sha256 in STATUS before the run; compile each NEW once (an error: STOP question); ONE `run`, owner `'B2830B seat X368'`; all MATCH and undone; DIFFER with only class-247 extras: re-run once; else STOP.
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 1 path by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `SV/Panel/PanelDeviceOptions.cs`: fires; quarantine); `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); every value SYNTHETIC; non-ASCII bytes 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x368.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + Step 2's added count> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2830B_X368_HANDOVER.md`, last line `HANDOVER B2830B-X368: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (415's cells half lands; F4 to F6 stay with part 2). **LAST LINE:** `READY B2830B-X368: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (56887 bytes by program with this kit; ranges named; lines at 36cfa7e3)
`<project>/CLAUDE.md`; `<project>/BACKLOG.md` 3263-3270; `SV/Panel/PanelDeviceOptions.cs` whole; `OT2/PanelScanStartDeviceTests.cs` 1-160, 280-420; `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` 325-345; `OT2/ScanOptionRoutesCellTests.cs` 520-545; `gate/mutants_c3.py` 1-40.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (`d2830/partition2830.py`, drafter's run `PARTITION: 0 shared paths`, planted control FIRED): no path of X356-X361, M194, X365, X366, PR 242, PR 244, X367, X369, X370; shares the Server test PROJECT with X356-X358, X365, X367. No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 a new file: (a) yes. Q2 vs part 2: (a) this lands first; part 2 reads this file only.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X368 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2830B_SEAT-X368_oxpd2-o2-scan-options-reader-cells.md'"`

READ-WHOLE-BY-TUESDAY: ____
