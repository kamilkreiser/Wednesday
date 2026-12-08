From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X367 (kit B2830A): panel-key enrolment follow-ups of PR 233's security gate, BACKLOG 410 (code + cells), 411 (one cell), 413 (one cell).** One commit, gate **G1** (security-shaped: a key's record). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET)
- **410** (`<project>/BACKLOG.md:3228`, F1 Minor, RELAYED): K6 (`ON/Oxpd1PanelKeyEnrolment.cs:256`-`:273`) writes the record after the register outside any catch (Yes promote `:260`, No delete `:265`, No restore `:269`); a throw reaches the verb's catch-all (`SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:154`-`:159`): `failed`, exit 8, no owed line. Gate's fix: `StoppedUnknown` plus the owed line, one cell.
- **411** (`BACKLOG.md:3235`, F2 Minor): `:221` `byte[]? current = rotate ? record ?? configuredHash : null;` No cell holds a record AND a configured hash (PE04 `OT/PanelKeyEnrolmentTests.cs:110`, PE08 `:162`): the mutant `configuredHash ?? record` stays green (DERIVED by the gate), a lockout.
- **413** (`BACKLOG.md:3249`, F4 Info): `ProductionPorts` gives its client no record file (`SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs:187`); with one, `_recorder` (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs:68`) would log the key. No cell pins it.
**Who else can call this with a value they choose** (G1): nobody new: the operator's command-line verb gains no input, route or caller text; a throw of the host's own store maps to an existing outcome.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **K6 throws.** Each post-register write (`:260`, `:265`, `:269`) in its own `try`/`catch (Exception)`; a throw returns `StoppedUnknown`, executed, **button state as answered** (Yes `Written`, No `NotWritten`), record state **as put before the register** (`current is null ? Set : TwoSlots`), no read back. The `StoppedUnknown` summary (`:67`) names this end; the verb is unchanged (owed line `:174`, exit 16).
2. **PE12** (new, after PE11 `:246`), Theory; `FakeRecords` gets `PutThrowsAt` (n-th Put throws; 0 never) and `DeleteThrows`. `yesrotate`: `Rotating(Current)`, Yes, 2nd Put throws: `(StoppedUnknown, true, Written, TwoSlots)`, held `Two(Current, fresh)`, calls `list, register`. `norestore`: same, No: `(.., NotWritten, TwoSlots)`. `nodelete`: new key, No, Delete throws: `(.., NotWritten, Set)`, held `fresh`.
3. **PE13** (new): rotation, record `Current` AND `configured: Configured`: Enrolled; `RecordAtRegister` single `Two(Current, fresh)`.
4. **EK07** (new, after EK06 `OT2/Oxpd1EnrolPanelKeyVerbTests.cs:298`): rotation, Yes, the store's 2nd `Put` throws (a wrapper over `MemorySecretStore`): exit 16, output `oxpd1-enrol-panel-key: StoppedUnknown (executed); button Written; key record TwoSlots\n` + the owed line (EK05 `:278`).
5. **EK08** (new): `ProductionPorts(store, owned)(options)` adds one `Oxpd1Client` whose private `_recorder` (reflection) is null; **control in the cell:** a client made with a temp record file reads non-null.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2830a-x367`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `ON` = `src/Datasec.Suite.Onboarding`, `OT` = `tests/Datasec.Suite.Onboarding.Tests`, `SV` = `src/Datasec.Suite.Server`, `OT2` = `tests/Datasec.Suite.Server.Tests`. Branch `b2830a/x367-panel-key-followups`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 4 rows of `<src>/owned_x367.txt`, each `M`. Any other path (a README: 412/414 wait; `Oxpd1Client.cs`): STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2830a` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x367` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2830A_X367_STATUS.md`: `PROGRESS B2830A-X367: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -E 'Task (PE1[23]|EK0[78])_' -- tests` prints nothing (control `Task PE11_` prints 1). Read the READ LIST. BASE (HEAVY): locked restore, build, the Onboarding and Server test executables whole; each Total (0: STOP).
2. **Tests first.** Rules 2-5; build; PE12 and EK07 red, PE13 and EK08 green (they pin landed behaviour). Print each.
3. **The change.** Rule 1; build `0 Warning(s)`; Onboarding Total = Step 1 + 4, Server = Step 1 + 2, Failed 0.
4. **Mutants:** `<lane>/scratch/mutants_x367.json` (`mutants_c3.py` form, lines 1-40); suites `onboarding` (`OT/<name>.csproj`, exe `OT/bin/Release/net10.0/<name>`, prefix `ON/`) and `server` (same form under `OT2`, prefix `SV/`). Rows: **mPromoteUncaught**, **mRestoreUncaught**, **mDeleteUncaught** (that write outside its catch): `PanelKeyEnrolmentTests.PE12`; **mTableFirst** (`record ?? configuredHash` -> `configuredHash ?? record`): PE13; **mClientRecords** (a temp record file in `ProductionPorts`): `Oxpd1EnrolPanelKeyVerbTests.EK08`. sha256 in STATUS first; compile each NEW once (error: STOP question); ONE `run`, owner `'B2830A seat X367'`; all MATCH, undone; DIFFER with only 247 extras: re-run once; else STOP.
5. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 4 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
6. **CHECKS:** OWNED PATHS by program (plant `Oxpd1Client.cs`: fires; quarantine); EK03 unchanged and green; `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and message (`--control` prints `CONTROL FIRED: 13 of 13`); non-ASCII bytes in the staged files 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x367.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 3 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 6> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (36cfa7e3's push run 48042218740: PASS, total 5858, rules 1169, drafter's GET). Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2830A_X367_HANDOVER.md`, last line `HANDOVER B2830A-X367: next <step> | done <steps>`.
9. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (410, 411, 413 close on landing; 412 and 414 stay). **LAST LINE:** `READY B2830A-X367: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (61374 bytes by program with this kit; ranges named; lines at 36cfa7e3)
`<project>/CLAUDE.md`; `<project>/BACKLOG.md` 3228-3256; `ON/Oxpd1PanelKeyEnrolment.cs` 1-130, 180-300; `SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs` 140-195; `OT/PanelKeyEnrolmentTests.cs` 100-175, 270-360; `OT2/Oxpd1EnrolPanelKeyVerbTests.cs` 225-320; `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs` 40-70; `gate/mutants_c3.py` 1-40.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (`d2830/partition2830.py`, drafter's run `PARTITION: 0 shared paths`, planted control FIRED): no path of X356-X361, M194, X365, X366, PR 242, PR 244, X368-X370; shares the Server test PROJECT with X356-X358, X365, X368 (heavy neighbour). No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 end: (a) `StoppedUnknown` + existing owed line; (b) a new outcome and sentence. Q2 Yes-then-promote-failed button: (a) `Written`; (b) `MayBeWritten`. Q3 `nodelete` leaves a hash no device holds, so the table key stops proving the device (412's shape): (a) FOR RECORDS; (b) STOP.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X367 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2830A_SEAT-X367_oxpd2-o1-panel-key-enrolment-followups.md'"`

READ-WHOLE-BY-TUESDAY: ____
