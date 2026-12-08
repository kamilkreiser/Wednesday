From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X361 (kit B2821C): DA15's closed port can no longer be taken by another test's listener (BACKLOG 419). First MEASURE the cause; change only the test.** One commit, gate **G2** (tests only). Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen. The drafter compiled nothing in this project; it ran ONE loopback probe outside it (below). No STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY
`<project>/BACKLOG.md:3291`, item 419: DA15's closed-port half went red once on hosted Windows, `Expected: TransportFailed`, `Actual: TlsFailed` (`DeviceAuthCellTests.cs:335`). The log by GET (job 147069423804, run 47945391289 attempt 1; `<src>/da15_red_windows_excerpt.txt`, MEASURED): one red, 23:35:55, 336ms, `total: 5772`, `failed: 1`; the Oxpd1 test assembly (port-0 stubs) ran 23:35:34 to 23:36:07, around it. At f0daf636 (MEASURED): `TlsStub.ClosedPort()` (`:603`-`:610`) stops a port-0 listener and returns its port, free for any listener until DA15 connects (`:331`-`:335`); `TlsFailed` is raised only for `HttpRequestError.SecureConnectionError` (`src/Datasec.Suite.Adapters.Oxpd2/DeviceAuth/DeviceTokenClient.cs:297`-`:299`), i.e. after a TCP accept. **The drafter's probe** (macOS, MEASURED; `<src>/port_probe_*`): a listener on the freed port gives `SecureConnectionError`; the freed port is bindable by another listener; a port held bound but not listening is never handed out, but a connect to it TIMES OUT on macOS (not the fix). 19 test files hold loopback listeners (drafter's census); fixed ports named in tests: 631, 7627, 8443 only.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2821c-x361`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s484/d2821/kit-tools-c`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `OT` = `tests/Datasec.Suite.Adapters.Oxpd2.Tests`. Branch `b2821c/x361-closed-port-cell`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE RULES TO BUILD (after Step 1; lines at BASE f0daf636)
1. `OT/DeviceAuthCellTests.cs` `TlsStub.ClosedPort()`: returns the first port of a FIXED list of at least 8 candidates in 20000-31999 (below the default ephemeral ranges, Linux 32768-60999, Windows and macOS 49152-65535: DERIVED, UNMEASURED on the runners) that a `TcpListener` on 127.0.0.1 binds and stops just now; never 631, 7627 or 8443; none binds: fail naming the list. Its summary says why. DA15's text is unchanged.
2. New `DA19_the_closed_port_lies_below_the_ephemeral_ranges_and_no_port_zero_listener_is_given_it`, placed after DA18: `1024 <= port < 32768`; 500 port-0 loopback listeners in turn (each stopped at once) never receive it; a `TcpListener` then binds it (free) and stops.
**Who else can call this with a value they choose:** nobody (a test file only).

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 1 row of `<src>/owned_x361.txt`, `M`. Any other path: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2821c` by GET not 0 (control `heads/b2814` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x361` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2821C_X361_STATUS.md`: `PROGRESS B2821C-X361: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` and a `date` clock (same command).
1. **MEASURE THE CAUSE, before any change.** (a) GET the job log (`gh api -X GET --allow-escape-sequences repos/datasecau/OXPd_2/actions/jobs/147069423804/logs`; OXPd's `GH_CONFIG_DIR` as a variable): one red, DA15 at `:335`, `Actual:   TlsFailed`, enclosed by the Oxpd1 assembly's run, as the excerpt. (b) `git grep -n` at BASE: `TlsFailed` is thrown at one line of `DeviceTokenClient.cs`, the `SecureConnectionError` catch. (c) TRIAL in `<lane>/scratch/portprobe` (`<src>/port_probe_*` copied, built and run through heavy.py): its lines match `port_probe_out.txt`. **(a) or (c) otherwise: the cause is not shown to be in the test: `STOPPED: NEEDS TUESDAY <what differs>`.** STATUS section CAUSE: the three reads, and the cause (mechanism MEASURED on macOS; DERIVED for the Windows run).
2. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'DA19_' -- tests` prints nothing (control `DA18_` prints 1). Read the READ LIST. BASE (HEAVY): locked restore, build, the Oxpd2 test executable whole; its Total (0: STOP).
3. **The change.** Rules 1 and 2; build `0 Warning(s)`; Oxpd2 Total = BASE + 1, Failed 0.
4. **Mutant:** `<lane>/scratch/mutants_x361.json` (`mutants_c3.py` form, lines 1-40); suite `oxpd2`: project `OT/Datasec.Suite.Adapters.Oxpd2.Tests.csproj`, exe `OT/bin/Release/net10.0/Datasec.Suite.Adapters.Oxpd2.Tests`, prefix `OT/`, cells `DeviceAuthCellTests.DA15`, `DeviceAuthCellTests.DA19`. Row **mEphemeralClosedPort**: `ClosedPort()`'s new body -> the base body (`:605`-`:609`), expected `DeviceAuthCellTests.DA19`. sha256 in STATUS before the run; compile NEW once (an error: STOP question); ONE `run`, owner `'B2821C seat X361'`; MATCH and undone; DIFFER with only class-247 extras: re-run once; else STOP.
5. **Chain** (every restore, build, publish `CI=true`, `--locked-mode` on restore, `-p:NuGetAudit=false`): `git add` the 1 path by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` file count = S2's rules count.
6. **CHECKS:** OWNED PATHS by program (plant `src/Datasec.Suite.Adapters.Oxpd2/DeviceAuth/DeviceTokenClient.cs`: fires); `gitleaks git --staged` clean (planted `ghp_` control finds 1, quarantined); `words.py` on added lines and the message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in the staged file 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x361.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved: an owned path changed by GET is a STOP; else fetch, rebase (conflict: abort, STOP), Steps 3 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?` unless S2 names them. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 1> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (f0daf636's push run 48015939155: PASS, total 5823, rules 1167). Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2821C_X361_HANDOVER.md`, last line `HANDOVER B2821C-X361: next <step> | done <steps>`.
9. STATUS: CAUSE, a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (item 419 closes on landing). **LAST LINE:** `READY B2821C-X361: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (27249 bytes by program, ranges named; lines at f0daf636)
`<project>/CLAUDE.md`; `OT/DeviceAuthCellTests.cs` 1-40, 316-337, 436-470, 570-615; `src/Datasec.Suite.Adapters.Oxpd2/DeviceAuth/DeviceTokenClient.cs` 285-305; `OT/Support.cs` 30-70; `gate/da15_red_windows_excerpt.txt`; `gate/port_probe_out.txt`; `gate/mutants_c3.py` 1-40.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot through `<lane>/gate/heavy.py`, a new label per job (the probe too); a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. Local classes 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch) are RECORDED; any hosted red is a STOP.
**Partition** (`d2821/partition2821.py`, run by the drafter, `PARTITION: 0 shared paths`): no path of X356, X357, X358, held PR 242, X359, X360 or M194; no shared test project (control: a planted shared path FIRED). No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole, to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 the fix: (a) the fixed list (this kit); (b) a retry when the port proves taken (racier). Q2 DA15 keeps asserting `TransportFailed` only: (a) yes (never widened to `TlsFailed`).

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X361 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2821C_SEAT-X361_oxpd2-o6-closed-port-cell.md'"`

READ-WHOLE-BY-TUESDAY: ____
