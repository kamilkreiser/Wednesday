From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X389 (kit B2867D): does the Lab print stub's dispose wait on its delayed handler? Measure it; only if it waits past 1 s, the stub's dispose cuts the planted delay short (BACKLOG 428 point 2; the PR 250 gate's item 7; sweep 0620 lane OX4).** Measure first; at most one commit, one test-infrastructure file, no product change. Gate **G2** (test infra; a load-sensitive class, see 204 and 247). Model `claude-opus-5-5` by the project's rule `<project>/CLAUDE.md:7` (row C2 `fleet/specs/model-routing.md:92` would give Sonnet; the project file wins: Q1). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **The scratch cells and the stub change are frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 9514b96a, GET tarball, `awk NR==n`; `PS` = `tests/Datasec.Suite.Lab.Tests/Print/PrintStub.cs` (183 lines, ASCII, LF), `PT` = `tests/Datasec.Suite.Lab.Tests/Print/PrintTests.cs` (212 lines))
- `PS:137-140`: after reading a request the handler waits `await Task.Delay(plantedRecordDelay);` (`PS:139`) with NO token, then records it (`PS:142-144`); `Silent` then waits `Task.Delay(Timeout.Infinite, context.RequestAborted)` (`PS:147`). `PS:63-68` says the delay "is not cut short when the client gives up". `PS:176-182` DisposeAsync: `StopAsync`, `DisposeAsync`, `_recorded.Dispose()`; nothing cancels the delay.
- `PT:189` R12: `PT:194` the stub `Silent` with a 12 s delay under `await using`; the command's bound is 10 s (`PT:22`); `PT:201` `Assert.Single(await stub.SeenAfterAsync(1, TimeSpan.FromSeconds(30), guard.Token));` waits for the record BEFORE the dispose. So R12's own dispose is PREDICTED not to wait (the delay is over by then); the wait the gate named happens when a stub is disposed INSIDE the delay (a failing R12 that leaves before `PT:201`, or a later cell): PREDICTED about 2 s (12 s delay minus the 10 s command), up to 12 s.
- Gate item 7 (RELAYED, BACKLOG 428 re-read): "StopAsync on dispose may wait on the in-flight delayed handler (up to 12 s) and it is not measured here"; owed "to the next change of the print stub". Point 1 of 428 landed in #257 (`PT:198` `Assert.Equal(0, atReturn);`).
- `PrintStub` is used by `PT` only (MEASURED: `git grep -n -F 'PrintStub' -- tests` lists only `PT` lines outside `PS`).

## THE RULES (CLOSED; else a STOP question)
1. **Scratch cells, never committed** (Step 2): two cells inserted after R12's `}` at `PT:202` in the clone, the file kept first and restored after (`cmp` equal):
```
    [Fact]
    public async Task R98_scratch_r12_dispose_time()
    {
        using CancellationTokenSource guard = ProbeTests.Guard();
        PrintStub stub = await PrintStub.StartAsync(PrintAnswer.Silent, guard.Token, plantedRecordDelay: TimeSpan.FromSeconds(12));
        (int code, _) = await ProbeTests.RunAsync(Args(stub.Port, ProbeTests.NewRunFolder(), stub.CertificateSha256, "--execute"), guard.Token);
        Assert.Equal(PrintCommand.Failed, code);
        Assert.Single(await stub.SeenAfterAsync(1, TimeSpan.FromSeconds(30), guard.Token));
        long start = System.Diagnostics.Stopwatch.GetTimestamp();
        await stub.DisposeAsync();
        Assert.Fail("SCRATCH R98 dispose ms " + System.Diagnostics.Stopwatch.GetElapsedTime(start).TotalMilliseconds.ToString("F0", CultureInfo.InvariantCulture));
    }

    [Fact]
    public async Task R99_scratch_dispose_inside_the_planted_delay()
    {
        using CancellationTokenSource guard = ProbeTests.Guard();
        PrintStub stub = await PrintStub.StartAsync(PrintAnswer.Silent, guard.Token, plantedRecordDelay: TimeSpan.FromSeconds(12));
        (int code, _) = await ProbeTests.RunAsync(Args(stub.Port, ProbeTests.NewRunFolder(), stub.CertificateSha256, "--execute"), guard.Token);
        Assert.Equal(PrintCommand.Failed, code);
        long start = System.Diagnostics.Stopwatch.GetTimestamp();
        await stub.DisposeAsync();
        Assert.Fail("SCRATCH R99 dispose ms " + System.Diagnostics.Stopwatch.GetElapsedTime(start).TotalMilliseconds.ToString("F0", CultureInfo.InvariantCulture));
    }
```
   Both END RED by design (`Assert.Fail` carries the figure); the seat reads each `SCRATCH R9x dispose ms <n>` from the log. A red at `Assert.Equal`/`Assert.Single` instead: STOP question.
2. **The stub change, only when Step 2's R99 figure is above 1000 ms** (`PS` only; `git diff -U0` on the drafter's scratch build: removed 6, added 19):
   a. After `PS:41` `private readonly SemaphoreSlim _recorded;` add `    private readonly CancellationTokenSource _stopping;`.
   b. `PS:43`: the constructor's parameter list ends `SemaphoreSlim recorded, CancellationTokenSource stopping)`; after `PS:50` `_recorded = recorded;` add `        _stopping = stopping;`.
   c. `PS:66` `    /// after the command has ended.` becomes `    /// after the command has ended. The stub's dispose cuts the wait short, and then no record is made.`
   d. After `PS:93` `var recorded = new SemaphoreSlim(0);` add `        var stopping = new CancellationTokenSource();`. `PS:111` becomes `        app.Run(context => Answer(context, answer, seen, recorded, plantedRecordDelay, stopping.Token));`. `PS:114` becomes `        return new PrintStub(app, certificate, new Uri(bound).Port, seen, connections, recorded, stopping) { PlantedRecordDelay = plantedRecordDelay };`.
   e. `PS:117`: `Answer`'s parameter list ends `TimeSpan plantedRecordDelay, CancellationToken stopping)`. `PS:139` becomes these 9 lines (indent 12): `try` / `{` / `    await Task.Delay(plantedRecordDelay, stopping);` / `}` / `catch (OperationCanceledException)` / `{` / `    // The stub is stopping: the delayed record is not made.` / `    return;` / `}`.
   f. In DisposeAsync: before `PS:178` `await _app.StopAsync();` add `        await _stopping.CancelAsync();`; after `PS:180` `_recorded.Dispose();` add `        _stopping.Dispose();`.
   Nothing else: no `PT` change in the commit, no other file, R12 and its 12 s unchanged.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2867d-x389`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2867d/x389-print-stub-dispose-cuts-delay`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`: "Tuesday lands a pull request by SQUASH, pinned to the reviewed head"). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `PS`, `M`. Write it to `<lane>/gate/owned_x389.txt`. `PT` or any `src/` path in the commit: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE` | a `<src>` sha256 not as S6 | `<lane>` exists | `matching-refs/heads/b2867d` by GET not 0 (control `heads/b2860a`: 1 at drafting) | `<project>/.tools/dotnet/dotnet --version` not 10.0.404 | an OXPd2 pane S3 does not allow | an `x389` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK (budget: Steps 1-6 in one window; heavy steps 5: base, scratch timing, stub, re-timing, chain)
0. FIRST line of `<briefs>/2026-12-09_B2867D_X389_STATUS.md`: `PROGRESS B2867D-X389: PENDING`, within 5 minutes. REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** Make `<lane>/{logs,scratch,keep,_quarantine/locks,dotnet-home,gate}`; `cp` the four tools. Write `owned_x389.txt` and `commit-message-x389.txt` whole (subject `Lab print stub: its dispose cuts the planted record delay short`), sha256 in STATUS. `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F '_stopping' -- PS` prints nothing (control `_recorded`: 4); an open PR or branch holding `PS` (GET): STOP. Re-print every WHY line by `grep -n` at BASE. Read the READ LIST. BASE (HEAVY): locked restore, build, the Lab test executable whole; print its Total (0: STOP).
2. **Measure (quiet run).** Copy `PT` to `<lane>/keep/PrintTests.cs.base`; insert Rule 1's cells; heavy build (`0 Warning(s)`; a warning or error: STOP question); heavy run `-method Datasec.Suite.Lab.Tests.Print.PrintTests.R98_scratch_r12_dispose_time -method Datasec.Suite.Lab.Tests.Print.PrintTests.R99_scratch_dispose_inside_the_planted_delay` (print `PT:11` namespace `Datasec.Suite.Lab.Tests.Print` and `PT:17` `public class PrintTests`; Total 2, 0: STOP); print both figures and `uptime`'s load1. Restore `PT` from the copy, `cmp` equal, `git status --short` shows `PT` clean. PREDICTED: R98 under 1000 ms; R99 about 2000 ms.
   **Decision:** R99 at or under 1000 ms (and R98 too): no change is owed: `STOPPED: NEEDS TUESDAY dispose waits R98 <n> ms, R99 <n> ms: close 428 point 2 by record?` (no commit). R99 above 1000 ms: Step 3. R98 above 1000 ms: STOP question (R12's own dispose waits; the premise of this kit is wrong).
3. **The stub.** Rule 2 (write the whole new `PS` to a temp file, `os.replace`). Heavy build `0 Warning(s)`. Re-run Step 2's measurement exactly (insert, build, run, restore, `cmp`): R99 at or under 1000 ms and R98 at or under 1000 ms (PREDICTED both near 0), else STOP question with both figures. Then `-class Datasec.Suite.Lab.Tests.Print.PrintTests`: R01 to R12 green (Total = the class's count at BASE, printed in Step 1). The Lab executable whole: Total = Step 1's (no cell added: DERIVED), Failed 0.
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`). `git add` `PS` by name; OWNED PATHS; lock files equal BASE. Whole solution `failed: 0` (`TIMEOUT=1800`): this is the loaded run; R12 must be green in it. The four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count (no new file: DERIVED).
5. **CHECKS:** OWNED PATHS by program (plant `PT`: fires; quarantine). `git diff -U0 <BASE> -- PS`, counting lines starting `-` or `+` other than the file headers (`--- a/`, `+++ b/`): removed 6, added 19. No changed line names `R07_`, `R12_` or `SeenAfterAsync` (the drafter ran this on its scratch build of Rule 2, removed lines included: 0 each; control `_stopping`: 4). No `R98`/`R99`/`SCRATCH` text anywhere in the commit (`git grep -c -E 'R9[89]_|SCRATCH R9' -- tests` prints nothing, MEASURED at 9514b96a; control `git grep -c -E 'R1[12]_' -- PT` prints 2). `gitleaks git --staged` clean (a planted `ghp_` finds 1). `words.py` on the added lines and the message (`CONTROL FIRED: 13 of 13`; the drafter's run on Rule 2's lines and the subject: `WORDS: clean`). Non-ASCII bytes ADDED 0 (a planted `\xc3\xbc` counts 1). CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x389.txt'`, the configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main. Moved with `PS` or `PT` changed: STOP. Moved otherwise: rebase (conflict: abort, STOP), redo Steps 3 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (no test added: total unchanged, DERIVED; drafter's read of 9514b96a, push run 48141204665: success, `total: 5932` on linux and windows, `RULES: clean (1172 files)`, `Ran 162 tests`, skipped 4 / 21, GUARD clean 48 / 49). **An R12 red on either hosted leg is a STOP that names the load class; never a re-run.**
7. **CONTEXT:** at about 70% start no new step; at about 75% stop safely and write `<briefs>/2026-12-09_B2867D_X389_HANDOVER.md`, last line `HANDOVER B2867D-X389: next <step> | done <steps>`.
8. **STATUS:** a section per step, plus PRIOR WORK, READ LIST, 247, 204, LOAD (the load1 beside every timing and heavy job), DEVIATIONS, NOT RUN and FOR RECORDS (428 point 2 closes on landing with the R98/R99 figures before and after; the scratch cells are not in the repository, so the figure is a record, not a guarded cell). **LAST LINE** is one of: `READY B2867D-X389: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`), `STOPPED: NEEDS TUESDAY <q>`, `BLOCKED: <reason>`, or the HANDOVER line.

## READ LIST (lines at 9514b96a)
`<project>/CLAUDE.md`; `PS` whole; `PT` 1-30, 115-140, 186-212; `gate/heavy.py` 1-30. 26527 bytes (MEASURED by program over the files at 9514b96a) plus this kit.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock. A restore error other than NU1900: STOP. | RECORDED locally (never a STOP): 247: a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`. 204: a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch. **An R12 red, or a timing taken under a load1 above 4, is never RECORDED as a pass: re-time once in a quiet slot, then a STOP question.** Any hosted red is a STOP. | **Partition** (drafter's `partition2867.py`, planted `PanelPhoneSignInCellTests.cs` FIRED): `PS` is shared with no live kit (X384, X385, X380, X383, N229-N231), no other lane of this commission (B2867A-C) and no open PR (0 at drafting); `PrintStub.cs` was in the read lists of X369 and X378, both LANDED. The only lane in the Lab test project. No printer (the stub is on 127.0.0.1), Azure, deploy or relay. | A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo. STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 model: (a) Opus by the project's rule; (b) Sonnet by row C2. | Q2 the bound: (a) 1000 ms on R99 (the in-flight case the gate named); (b) on R98 only (R12 as written). | Q3 a committed timing cell beside R12: (a) none (load-sensitive; the figure is a STATUS record); (b) a cell asserting the dispose under a bound.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X389 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2867D_SEAT-X389_oxpd2-lab-print-stub-dispose-cuts-delay.md'"`

READ-WHOLE-BY-TUESDAY: ____
