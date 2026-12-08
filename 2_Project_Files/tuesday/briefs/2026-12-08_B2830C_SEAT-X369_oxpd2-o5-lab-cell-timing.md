From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X369 (kit B2830C): Lab cell R07 counts on the stub's own record, bounded (BACKLOG 267; 292's R07 half), plus one Lab README sentence (gate B2802 F1). The product-side clock seam is OUT.** One commit, gate **G2**. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET)
- **267** (`<project>/BACKLOG.md:2062`, RELAYED): R07 (`LT/Print/PrintTests.cs:120`) went red five times under load, `Assert.Single() Failure: The collection was empty` at the count (`:131` now); owed: "make the count wait on the stub's own signal". PR 139 raised its bound 2 s -> 10 s; **292** (`BACKLOG.md:2274`): the class's end is not proven.
- The stub records only after reading the whole body (`LT/Print/PrintStub.cs:87`-`:108`, enqueue `:107`); `Seen` is a snapshot (`:56`): a record made after the command returns is never counted (DERIVED: a test race).
- **Dropped on reading (MEASURED):** the guard half: `LT/ProbeTests.cs:13` is 120 s (PR 172); item **294** (P06, OXPD2-95) is TICKED (`BACKLOG.md:2291`). `ProbeTests.cs` is NOT owned. OXPD2-89/95: references only; no Jira write.
- **OUT:** R07's wait on a clock seam in the Lab print command (292: "a product change"), and 292's W11 half (Server cell).
- **README F1** (`tuesday/briefs/2026-12-08_B2802_verify/VERDICT-X345.md:9`, Minor): `LC/README.md:352` "only a mode changed by hand makes this shape" over-claims: a umask without the owner's search bit, or a folder another program puts there, does too (item 376's F2, `BACKLOG.md:2956`-`:2958`).
**Who else can call this with a value they choose:** nobody (tests and a README).

## THE RULES TO BUILD (CLOSED)
1. `PrintStub` gains `internal Task<IReadOnlyList<PrintSeen>> SeenAfterAsync(int count, TimeSpan bound, CancellationToken token)`: returns the snapshot as soon as it holds `count` records, or at the bound (no throw at the bound), signalled by the enqueue (no poll under 50 ms); and test-only `internal TimeSpan PlantedRecordDelay { get; init; }` (default zero), awaited after the body read, before the enqueue, without the abort token. Nothing else changes.
2. R07 ends `Assert.Single(await stub.SeenAfterAsync(1, TimeSpan.FromSeconds(30), guard.Token));` in place of `Assert.Single(stub.Seen);`; its text otherwise unchanged.
3. **R11** (new, after R10 `:176`): `R11_a_request_the_stub_records_after_the_command_has_ended_is_still_counted`: a Silent stub with `PlantedRecordDelay` 12 s (above the 10 s bound of `Args`): Failed, `failed: ResponseTimedOut`, and `Assert.Single` of `SeenAfterAsync(1, 30 s, guard)`. STATUS prints that `stub.Seen` at the command's return was EMPTY (the planted delay makes the sighted shape).
4. `LC/README.md:352` names the three causes (a hand-changed mode, such a umask, another program's folder); no other README line.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2830c-x369`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-c`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `LT` = `tests/Datasec.Suite.Lab.Tests`, `LC` = `src/Datasec.Suite.Lab/Commands/Oxpd1`. Branch `b2830c/x369-lab-r07-stub-signal`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 3 rows of `<src>/owned_x369.txt`, each `M`. Any other path (`ProbeTests.cs`, a Lab command source): STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2830c` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x369` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2830C_X369_STATUS.md`: `PROGRESS B2830C-X369: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Every step APPENDS `WORKING: Step <n> <what> <clock>` (`date` in the same command); no later publish drops one.
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -E 'SeenAfterAsync|Task R11_' -- LT` prints nothing (control `Task R10_` prints `LT/Print/PrintTests.cs:1`); `git grep -c -F 'only a mode changed by hand' -- LC/README.md` prints 1. Read the READ LIST. BASE (HEAVY): locked restore, build, the Lab test executable whole; its Total (0: STOP).
2. **The change.** Rules 1-4; build `0 Warning(s)`; Lab Total = Step 1 + 1, Failed 0; R11's STATUS line from Rule 3 printed. `git grep -c -F 'only a mode changed by hand' -- LC/README.md` now prints nothing.
3. **Mutant:** `<lane>/scratch/mutants_x369.json` (`mutants_c3.py` form, lines 1-40); suite `lab`: project `LT/Datasec.Suite.Lab.Tests.csproj`, exe `LT/bin/Release/net10.0/Datasec.Suite.Lab.Tests`, prefix `LT/`, cells `PrintTests.R07`, `PrintTests.R11`. Row **mNoWait** (`SeenAfterAsync`'s body returns the snapshot at once): expected `PrintTests.R11`. sha256 in STATUS before the run; compile NEW once (an error: STOP question); ONE `run`, owner `'B2830C seat X369'`; MATCH and undone; DIFFER with only class-204 extras: re-run once; else STOP.
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 3 by name; OWNED PATHS; lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `LT/ProbeTests.cs`: fires; quarantine); `git diff <BASE> -- LC/README.md` changes 1 line only (`--numstat` `1 1`; control: the same on a planted 2-line edit prints `2 2`); `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and the message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in the 3 staged files 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x369.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 1> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2830C_X369_HANDOVER.md`, last line `HANDOVER B2830C-X369: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (267 closes on landing; 292 keeps its W11 half and R07's product clock seam; OXPD2-89/95 are a records pass's). **LAST LINE:** `READY B2830C-X369: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (59206 bytes by program with this kit; ranges named; lines at 36cfa7e3)
`<project>/CLAUDE.md`; `<project>/BACKLOG.md` 2062-2075, 2274-2285; `LT/Print/PrintStub.cs` whole; `LT/Print/PrintTests.cs` whole; `LT/ProbeTests.cs` 1-36; `LC/README.md` 340-356; `tuesday/briefs/2026-12-08_B2802_verify/VERDICT-X345.md` 1-17; `gate/mutants_c3.py` 1-40.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP. A local red of R07 or R11 is NOT class 204: STOP.
**Partition** (`d2830/partition2830.py`, drafter's run `PARTITION: 0 shared paths`, planted control FIRED): no path of X356-X361, M194, X365, X366, PR 242, PR 244, X367, X368, X370; no shared test project. No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 own `PrintStub.cs` (unlisted by the sweep): (a) yes. Q2 README: (a) name the causes; (b) drop it. Q3 R11's 12 s: (a) accept.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X369 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2830C_SEAT-X369_oxpd2-o5-lab-cell-timing.md'"`

READ-WHOLE-BY-TUESDAY: ____
