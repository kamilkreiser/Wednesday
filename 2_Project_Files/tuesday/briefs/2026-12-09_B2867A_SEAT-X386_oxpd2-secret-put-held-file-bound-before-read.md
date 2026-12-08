From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X386 (kit B2867A): secret-put's two checks of the 1024-byte bound each get a kill of their own where one can exist, and the `nonascii` row gets a mutant only it kills (BACKLOG 425; the PR 255 gate's F2 and F3, Info; sweep 0620 lane OX1).** One commit, one test file, no product change. Gate **G1** (secret handling; tests only). Model `claude-opus-5-5` (row C3, `fleet/specs/model-routing.md:93`; `<project>/CLAUDE.md:7` agrees). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **The cell and the mutants are frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 9514b96a, GET tarball, `git grep --no-index -n` / `awk NR==n`; `VB` = `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs`, `OV` = `tests/Datasec.Suite.Server.Tests/Oxpd1OnboardAgentVerbTests.cs`, 490 lines)
- `VB:63` `private const int MaxValueBytes = 1024;`. `VB:160` `FileInfo file = new(...)`; `VB:161` `if (!file.Exists` (the file's state is read here, once). `VB:168` `if (file.Length is 0 or > MaxValueBytes)`: the bound on the file's LENGTH, before any read. `VB:176` `File.ReadAllBytesAsync`; `VB:178` an `IOException` or `UnauthorizedAccessException` of the read is refused `file`. `VB:185` `if (bytes.Length is 0 or > MaxValueBytes || !IsValueShape(bytes))`: the bound on the BYTES, after the read. `VB:373` `if (b is < 0x21 or > 0x7E)` (IsValueShape).
- `OV:241-244` rows over1024, del, tab, nonascii of OV08 (`OV:245`); the 1025-byte file at `OV:268`; nonascii `[A, 0xC3, 0xBC, B]` at `OV:277`. OV10 (`OV:327`) stores 1024 bytes. OV11 ends at `OV:364`; `OV:366` is the helper `Onboard`.
- Gate (RELAYED, BACKLOG 425 re-read at the project root): "a mutant dropping only ONE of the two checks survives every row"; "The `nonascii` row is not uniquely killed by any run mutant". Owed: "a row or mutant for each check of the bound, and a mutant that the nonascii row alone kills".
- **Reachability (DERIVED by reading; the sweep's open question):** a 1025-byte file reaches `VB:185` only after `VB:168` refused it, and a file under 1025 bytes at `VB:161` cannot grow before `VB:176` without a seam the verb does not offer (`SecretPutAsync(string[] args, ISecretStore store, TextWriter output)`, `VB:144`). So `VB:185`'s bound has NO row that kills it alone: recorded as a named limit, not built. `VB:168`'s bound CAN be killed alone: when another handle holds the file open with no sharing, `VB:168` refuses a 1025-byte file as `value shape` BEFORE the read, and without `VB:168` the read fails and the answer is `file`. A 1024-byte held file is the control that the hold blocks a read on this platform (PREDICTED on macOS, Linux and Windows: .NET's FileShare.None; MEASURED by the seat at Step 2).
**Who else can call this with a value they choose** (G1): the operator, with a file path; the cell proves the bound is checked on the length before the bytes are read.

## THE RULES TO BUILD (CLOSED; else a STOP question)
1. **OV12**, inserted directly after OV11's `}` at `OV:364`: one blank line, then exactly these 28 lines (indent 4; ASCII only); the old blank `OV:365` and `OV:366` follow unchanged:
```
    /// <summary>secret-put of a file another handle holds open with no sharing: a file over 1024 bytes is refused as its value
    /// shape by its length before any read, and a file of 1024 bytes reaches the read, which the held handle refuses (the
    /// control that the hold blocks a read on this platform). Nothing is written.</summary>
    [Theory(Timeout = HostRig.CellTimeoutMilliseconds)]
    [InlineData(1024, "file")]
    [InlineData(1025, "value shape")]
    public async Task OV12_secret_put_of_a_held_file_refuses_over_the_bound_before_any_read(int length, string word)
    {
        string path = Path.Combine(Path.GetTempPath(), "synthetic-secret-put-" + Guid.NewGuid().ToString("N") + ".txt");
        await File.WriteAllBytesAsync(path, Enumerable.Repeat((byte)'A', length).ToArray(), Ct);
        try
        {
            MemorySecretStore store = new();
            StringWriter output = new();
            using (new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.None))
            {
                int exit = await Oxpd1OnboardAgentVerb.SecretPutAsync(["secret-put", "--name", AdminSecret, "--from-file", path], store, output);
                Assert.Equal(2, exit);
            }

            Assert.Empty(store.ListNames());
            Assert.Equal("secret-put: refused: " + word + "\n", output.ToString());
        }
        finally
        {
            File.Delete(path);
        }
    }
```
   (`git diff -U0` of the drafter's scratch build of the result: removed 0, added 29 (the blank and the 28): MEASURED on that copy, never compiled.)
2. Nothing else changes: no other cell, row, helper, summary or file.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2867a-x386`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy exactly `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2867a/x386-secret-put-held-file-bound`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`: "Tuesday lands a pull request by SQUASH, pinned to the reviewed head"). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly `OV`, `M`. Write it to `<lane>/gate/owned_x386.txt`. `VB` changed in the commit (beyond a mutant applied and undone): STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE` | a `<src>` sha256 not as S6 | `<lane>` exists | `matching-refs/heads/b2867a` by GET not 0 (control `heads/b2860a`: 1 at drafting) | `<project>/.tools/dotnet/dotnet --version` not 10.0.404 | an OXPd2 pane S3 does not allow | an `x386` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK (budget: Steps 1-6 in one window; heavy steps 5: base, cell, mutants, survivor, chain)
0. FIRST line of `<briefs>/2026-12-09_B2867A_X386_STATUS.md`: `PROGRESS B2867A-X386: PENDING`, within 5 minutes. REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step APPENDS `WORKING: Step <n> <what> <clock>` (`date`, same command).
1. **Setup, PRIOR WORK, BASE.** Make `<lane>/{logs,scratch,keep,_quarantine/locks,dotnet-home,gate}`; `cp` the five tools. Write `owned_x386.txt` and `commit-message-x386.txt` whole (subject `Secret-put: a held file over 1024 bytes is refused by its length before any read`), sha256 in STATUS. `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -n -P '\bOV12_' -- tests/Datasec.Suite.Server.Tests` prints nothing (control `\bOV11_` prints `OV:355`; this git's `-E` has no `\b`; `OV12_` exists in `tests/Datasec.Suite.Panel.OneDrive.Tests`, another class, out of this scope); `git grep -c -F 'FileShare.None' -- OV` prints nothing. An open PR or branch holding `OV` (GET): STOP. Re-print every WHY line by `grep -n` at BASE. Read the READ LIST. BASE (HEAVY): locked restore, build, the Server test executable whole; print its Total (0: STOP).
2. **The cell.** Rule 1. Build `0 Warning(s)` (an analyzer warning on a new line is a STOP question). Selector run `-method Datasec.Suite.Server.Tests.OperatorVerbs.Oxpd1OnboardAgentVerbTests.OV12_secret_put_of_a_held_file_refuses_over_the_bound_before_any_read` (print `OV:18` `public sealed class Oxpd1OnboardAgentVerbTests` and namespace `OV:10`; Total 2, 0: STOP): both rows green. **A red 1024 row means the hold does not block a read on this platform: `STOPPED: NEEDS TUESDAY the held-file control is red at BASE` with its first failure.** The Server executable whole: Total = Step 1 + 2 (2 rows: DERIVED), Failed 0.
3. **Mutants** (`<lane>/scratch/mutants_x386.json` in the `mutants_c3.py` form; suite `server` exactly as `<project>/.tools/b2836c-x373/scratch/mutants_x373.json` (sha256 `d74d6cf1f676e963e2482ff9b80da46e880cb8914ae71c225c753afc29ec2b0d` at drafting; READ-ONLY): project, exe and prefix), cells `Oxpd1OnboardAgentVerbTests.OV07`, `.OV08`, `.OV10`, `.OV12`, `SecretPutEntraTests.EV01`, `.EV02`, `.EV03`, `.EV04`. Two rows, both in `VB`, each OLD a whole line with its newline (count 1 at 9514b96a, python `str.count`):
   - **mFileBoundDropped** OLD `        if (file.Length is 0 or > MaxValueBytes)` NEW `        if (file.Length is 0)`; expected `Oxpd1OnboardAgentVerbTests.OV12`.
   - **mHighBytesTaken** OLD `            if (b is < 0x21 or > 0x7E)` NEW `            if (b is < 0x21 or 0x7F)` (bytes 0x80 and up taken, DEL still refused); expected `Oxpd1OnboardAgentVerbTests.OV08`.
   PREDICTED rows (drafter's trace): mFileBoundDropped reds OV12 `1025` only (the read fails, the answer is `file`); OV08 `over1024` stays green (`VB:185` refuses it the same way: that is the gap the gate named). mHighBytesTaken reds OV08 `nonascii` only (exit 0, stored); `del` (0x7F) and `tab` stay green; EV01-EV04 hold no byte above 0x7E. **Kill census** (MEASURED at 9514b96a): `git grep -l -F 'SecretPutAsync'` over `tests` prints `OV` and `tests/Datasec.Suite.Server.Tests/SecretPutEntraTests.cs` only; only `tests/Datasec.Suite.Server.Tests/Datasec.Suite.Server.Tests.csproj` references the Server csproj (`tests/Datasec.Suite.Lab.Tests/BoundaryTests.cs` reads it as text), so the suite's whole run is the census and `mutants_c3.py`'s MATCH ("at least these, nothing outside") is its predicate. JSON sha256 in STATUS first. Compile each NEW once, one at a time, undone after (error: STOP question). ONE `run`, owner `'B2867A seat X386'`: 2 MATCH, undone equal True. From each `logs/mt-<name>.log` print every OV08 and OV12 row's PASS/FAIL and first failing assertion; a row outside the PREDICTED set, or a time-out instead of an assertion: STOP question. DIFFER with only 247 extras: re-run that one once; otherwise STOP.
4. **Survivor (the named limit, MEASURED, never a STOP when it survives).** `apply` **mBytesBoundDropped** (OLD `            if (bytes.Length is 0 or > MaxValueBytes || !IsValueShape(bytes))`, count 1; NEW `            if (bytes.Length is 0 || !IsValueShape(bytes))`) into `<lane>/keep`; heavy build; heavy whole run of the Server executable; `undo` (equal True). PREDICTED Failed 0 (no row reaches `VB:185` alone). Print the Total line. A red here is a finding for FOR RECORDS (which row, its first failure) and a STOP question.
5. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`). `git add` the 1 file by name; OWNED PATHS; lock files equal BASE. Whole solution `failed: 0` (`TIMEOUT=1800`). The four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` = S2's rules count (no new file: DERIVED).
6. **CHECKS:** OWNED PATHS by program (plant `VB`: fires; quarantine). `git diff -U0 <BASE> -- OV`: count lines starting `-` or `+` other than the two file headers (`--- a/`, `+++ b/`): removed 0, added 29. No changed line names `OV08_`, `OV10_`, `OV11_` or `EV0` (the drafter ran this on its scratch build of Rule 1: 0 each; control `OV12_`: 1). `gitleaks git --staged` clean (a planted `ghp_` finds 1). `words.py` on the added lines and the message (`CONTROL FIRED: 13 of 13`; the drafter's run on Rule 1's lines and the subject: `WORDS: clean`). Non-ASCII bytes ADDED 0 (a planted `\xc3\xbc` counts 1). CodeQL NOT RUN.
7. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x386.txt'`, the configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main. Moved with `OV` or `VB` changed: STOP. Moved otherwise: rebase (conflict: abort, STOP), redo Steps 2 and 5, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 2> --rules <Step 5's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (drafter's read of 9514b96a, push run 48141204665: success, `total: 5932` on linux and windows, `RULES: clean (1172 files)`, `Ran 162 tests`, skipped 4 / 21, GUARD clean 48 / 49). Red: STOP, never re-run.
8. **CONTEXT:** at about 70% start no new step; at about 75% stop safely and write `<briefs>/2026-12-09_B2867A_X386_HANDOVER.md`, last line `HANDOVER B2867A-X386: next <step> | done <steps>`.
9. **STATUS:** a section per step, plus PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN and FOR RECORDS (425 closes on landing for the `VB:168` check and the nonascii row; the limit that stays: `VB:185`'s bound has no row of its own, measured by Step 4's survivor). **LAST LINE** is one of: `READY B2867A-X386: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`), `STOPPED: NEEDS TUESDAY <q>`, `BLOCKED: <reason>`, or the HANDOVER line.

## READ LIST (lines at 9514b96a)
`<project>/CLAUDE.md`; `OV` 200-365; `VB` 135-200, 365-381; `tests/Datasec.Suite.Server.Tests/SecretPutEntraTests.cs` 1-60; mutants_x373.json; `gate/mutants_c3.py` 1-40; `gate/heavy.py` 1-30. 32582 bytes (MEASURED by program over the files at 9514b96a) plus this kit.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock. A restore error other than NU1900: STOP. | RECORDED locally (never a STOP): 247: a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`. 204: a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch. Any hosted red is a STOP. | **Partition** (drafter's `partition2867.py`, planted `PanelPhoneSignInCellTests.cs` FIRED): `OV` is shared with no live kit (X384, X385, X380, X383, N229-N231), no other lane of this commission (B2867B-D) and no open PR (0 at drafting). B2867C (seat X388) and X384 build and run the same Server test PROJECT: one heavy slot. No printer, Azure, deploy or relay. | A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo. STATUS and HANDOVER whole to a temp file, then `os.replace`. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 the `VB:185` bound: (a) recorded as a named limit by Step 4's survivor, the lane goes on to READY; (b) the lane STOPs with that finding before any commit (the sweep's wording "STOPs with the answer"). | Q2 the nonascii kill: (a) mutant only (no new row); (b) also a row of one byte 0x80. | Q3 a mutant compile error: (a) STOP question; (b) the seat's nearest equivalent.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X386 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2867A_SEAT-X386_oxpd2-secret-put-held-file-bound-before-read.md'"`

READ-WHOLE-BY-TUESDAY: ____
