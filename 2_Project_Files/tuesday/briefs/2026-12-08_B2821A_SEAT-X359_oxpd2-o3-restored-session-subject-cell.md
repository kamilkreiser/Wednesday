From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X359 (kit B2821A): one cell reads the user of a session brought back at a restart (BACKLOG 407). Tests only.** One commit, gate **G2** (tests only; the read sits on the session surface, so the gate runs on Opus). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen: you write the cell to the rules below. The drafter compiled and ran nothing in this project (no lock, no build); no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY
`<project>/BACKLOG.md:3207`, item 407 (RELAYED from the security gate of pull request 230, its Info 4): no SJ cell reads a session the restore brought back. MEASURED at f0daf636: the word `restor` is on 0 lines of `ST/SessionSubjectsTests.cs` (control `SJ08_` on 1); a restored session enters the handle table at `src/Datasec.Suite.Sessions/TokenBroker.cs:849` inside `RegisterRestoredLocked` (`:837`), its activity clocks set from the record at `:842`-`:843`; the read is `TryGetSubject` (`:192`), its idle test `IdlePassed` (`:654`, wall OR monotonic).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2821a-x359`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2821/kit-tools-a`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `ST` = `tests/Datasec.Suite.Sessions.Tests`. Branch `b2821a/x359-restored-session-subject-cell`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE CELL TO BUILD (lines at BASE f0daf636)
`SJ09_a_session_brought_back_at_a_restart_answers_its_user_on_its_own_device_and_none_once_its_idle_time_has_passed`, placed after SJ08 in `ST/SessionSubjectsTests.cs`; the class summary says SJ01 to SJ09 (its only other edit). Using the file's own `SignInAs` and `AssertNone` and the `Kit` of `ST/Support.cs` (`Restart()` at `:261`):
1. Sign in OXPd 1.x user 1 on device 1 and user 2 on device 2, idle `Data.Idle` (30 min, `Support.cs:83`).
2. `kit.Clock.Advance(5 min)` (inside the 10-minute `RestartWindow`, `src/Datasec.Suite.Sessions/TokenBrokerOptions.cs:15`); `kit.Restart()`; `LastRestore` equals `new RestoreResult(2, 0, 0, 0)`.
3. The first handle on serial 1 answers true with `Data.User(1)`; the first handle on serial 2 answers none; the second handle on serial 2 answers `Data.User(2)`.
4. Advance 24 min (29 min after the last activity): the first handle still answers `Data.User(1)`. Advance 2 min (31): it answers none. No `SignedOut` event was raised by any read; `kit.SessionNames()` still holds 2 (the reads wrote nothing).
**Who else can call this with a value they choose:** nobody new (a test file only).

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 1 row of `<src>/owned_x359.txt`, `M`. Any other path: STOP. Edits to `src/**` exist only while a mutant is applied, and are undone.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2821a` by GET not 0 (control `heads/b2814` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x359` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2821A_X359_STATUS.md`: `PROGRESS B2821A-X359: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock (same command).
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'SJ09_' -- tests` and `git grep -c -i -F 'restor' -- ST/SessionSubjectsTests.cs` print nothing (control: `git grep -c -F 'SJ08_' -- ST` prints 1). Read the READ LIST. BASE (HEAVY): locked restore, build, the Sessions test executable whole; its Total (0: STOP).
2. **The cell.** Write SJ09; build fails only on names SJ09 adds. The executable whole: Total = BASE + 1, Failed 0; print the new name. **SJ09 is green at BASE behaviour** (it pins what the code does): its proof is Step 3.
3. **Mutants:** `<lane>/scratch/mutants_x359.json` (`mutants_c3.py` form, lines 1-40); ONE suite `sessions`: project `ST/Datasec.Suite.Sessions.Tests.csproj`, exe `ST/bin/Release/net10.0/Datasec.Suite.Sessions.Tests`, prefix `src/Datasec.Suite.Sessions/`, cells = `SessionSubjectsTests.SJ09` plus every cell that restarts a broker (property: a body calling `Restart()` or `new TokenBroker(`; the drafter's census at f0daf636, 12: `ExpiryCellTests.E08`, `RecordCellTests.P03`, `R01`-`R05`, `R07`-`R10`, `RefreshBoundCellTests.F12`; recount by program, a different count is a STOP). Rows (OLD texts built by program from the file; each must occur once): **mRestoredNoHandle**: `TokenBroker.cs:849` `_byHandle[Convert.ToHexString(record.HandleHash)] = state;` -> `_ = state;`, expected `SessionSubjectsTests.SJ09`; **mRestoredActivityNow**: `:842`-`:843` -> `LastActivityWall = nowWall,` and `LastActivityTimestamp = nowTimestamp,`, expected `SessionSubjectsTests.SJ09`. sha256 of the json in STATUS before the run; compile each NEW once (an error: STOP question); ONE `run`, owner `'B2821A seat X359'`; all MATCH, all undone; DIFFER with only class-247 extras: re-run once; else STOP.
4. **Chain** (every restore, build, publish `CI=true`, `--locked-mode` on restore, `-p:NuGetAudit=false`): `git add` the 1 path by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` file count = S2's rules count (no file added).
5. **CHECKS:** OWNED PATHS by program (plant `src/Datasec.Suite.Sessions/TokenBroker.cs`: fires); `gitleaks git --staged` clean (planted `ghp_` control finds 1, quarantined); `words.py` on added lines and the message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in the staged file 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x359.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved: an owned path changed by GET is a STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?` unless S2 names them. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 1> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (f0daf636's push run 48015939155: PASS, total 5823, rules 1167). Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2821A_X359_HANDOVER.md` (done / in hand / next / processes / decisions), last line `HANDOVER B2821A-X359: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (item 407 closes on landing). **LAST LINE:** `READY B2821A-X359: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (35061 bytes by program, ranges named; lines at f0daf636)
`<project>/CLAUDE.md`; `ST/SessionSubjectsTests.cs` whole; `src/Datasec.Suite.Sessions/TokenBroker.cs` 186-214, 650-657, 750-862; `ST/Support.cs` 186-300; `ST/RecordCellTests.cs` 80-100; `src/Datasec.Suite.Sessions/TokenBrokerOptions.cs` 10-20; `gate/mutants_c3.py` 1-40.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot through `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. Local classes 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED; any hosted red is a STOP.
**Partition** (`d2821/partition2821.py`, run by the drafter, `PARTITION: 0 shared paths`): no path of X356, X357, X358, held PR 242, X360, X361 or M194; no shared test project (control: a planted shared path FIRED). No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole, to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 the cell pins the restored session's idle clock from its record (step 4): (a) yes. Q2 the mutant suite's cell list is the restart census: (a) yes.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X359 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2821A_SEAT-X359_oxpd2-o3-restored-session-subject-cell.md'"`

READ-WHOLE-BY-TUESDAY: ____
