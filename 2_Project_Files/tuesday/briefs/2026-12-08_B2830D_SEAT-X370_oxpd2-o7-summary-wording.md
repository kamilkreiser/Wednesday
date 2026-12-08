From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X370 (kit B2830D): two summaries say what their code does (BACKLOG 418 and 405). Comments only: every changed line is a `///` line.** One commit, gate **G2**. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; row C2, `fleet/specs/model-routing.md:92`). Marks: MEASURED, DERIVED, RELAYED, PREDICTED. **No edit is frozen; the drafter compiled and ran nothing in this project; no STOP check ran on a real output (a failure traceable to this wording is a `STOPPED: NEEDS TUESDAY` question).**

## WHY (lines MEASURED at main 36cfa7e3 by GET; both files unchanged since f0daf636)
- **418** (`<project>/BACKLOG.md:3284`, PR 236 gate Info 2, RELAYED): the summary of `LeavesUnknown` (`SP/SharePointFiles.cs:208`-`:217`, method `:218`) says at `:210` "a session gone (404 on a piece)", while a 404 on the status read also ends as the session gone: `src/Datasec.Suite.Graph/GraphClient.cs:239`-`:243` (`if (answer.Status == 404)` -> `GraphFailure.UploadSessionGone`, on either request; the status read is the `readStatus` branch, `:220`-`:224`). The same summary already says "(404, 408 and 429 apart)" of the status read (`:213`); keep that consistent.
- **405** (`BACKLOG.md:3193`, PR 232 gate G2 Info): the summary of `CauseOf` (`SV/Panel/ScanRoutes.cs:162`-`:170`) says at `:164`-`:166` that a 408 or 416 status answer "that ends the upload once its retries are spent is NotConfirmed"; the arm (`:176`) takes EVERY such answer: a 416 on the status read fails at once with no retry, and a call other than the pieces (the session's creation) throws its status with no retry; each is NotConfirmed, never a success (RELAYED from the gate; "Text precision only").
**Who else can call this with a value they choose:** nobody new (comments only; no code changes).

## THE RULES TO BUILD (CLOSED)
1. `SP/SharePointFiles.cs:210`: "a session gone (404 on a piece or on the status read)" (or words to that effect); the rest of the summary unchanged.
2. `SV/Panel/ScanRoutes.cs:164`-`:166`: every status answer of 408 (a time-out) or 416 (a range not taken) is NotConfirmed, whether or not retries were spent (a 416 on the status read and a status thrown by a call other than the pieces have none), as whether the last piece landed is not known. The rest of the summary unchanged.
3. Nothing outside those two summaries; no code line, no README (the SharePoint and Server READMEs are not owned).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2830d-x370`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-d`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `SP` = `src/Datasec.Suite.SharePoint`, `SV` = `src/Datasec.Suite.Server`. Branch `b2830d/x370-summary-wording`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## OWNED PATHS
Property: `git diff --name-status --no-renames <BASE>` lists exactly the 2 rows of `<src>/owned_x370.txt`, each `M`, and every `+`/`-` line of `git diff -U0 <BASE>` (headers apart) matches `^[+-][[:space:]]*///`. Any other path or line: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file not as S6; `<lane>` exists; `matching-refs/heads/b2830d` by GET not 0 (control `heads/b2827` 1); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; an OXPd2 pane S3 does not allow; an `x370` name in `<briefs>` (your STATUS and kit copy excepted).

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2830D_X370_STATUS.md`: `PROGRESS B2830D-X370: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Every step APPENDS `WORKING: Step <n> <what> <clock>` (`date` in the same command); no later publish drops one.
1. **Setup, PRIOR WORK, BASE.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; `clone.py '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `git grep -c -F 'a session gone (404 on a piece)' -- SP/SharePointFiles.cs` prints 1 and `git grep -c -F 'that ends the upload once its retries are spent is NotConfirmed' -- SV/Panel/ScanRoutes.cs` prints 1 (control for both: `git grep -c -F 'LeavesUnknown' -- SP/SharePointFiles.cs` prints a count). Read the READ LIST. BASE (HEAVY): locked restore, build; Total of the SharePoint and Server test executables whole (0: STOP).
2. **The change.** Rules 1-2. Build `0 Warning(s)` (a broken XML doc comment warns); both totals = Step 1, Failed 0 (a summary changes no cell). Both PRIOR WORK phrases now print nothing (the old wording is gone; print the new lines with `awk`).
3. **No mutants** (no behaviour changes; say so in NOT RUN).
4. **Chain** (every restore/build/publish `CI=true`, `-p:NuGetAudit=false`; restore `--locked-mode`): `git add` the 2 by name; OWNED PATHS with the `///` property (plant a non-comment line in `SP/SharePointFiles.cs`: the property FIRES; quarantine); lock files equal BASE; whole solution `failed: 0` (`TIMEOUT=1800`); the four `ci.yml` publishes with `release_guard.py`; `unittest` 162; `repo_rules.py .` count = S2's rules count.
5. **CHECKS:** OWNED PATHS by program (plant `SV/README.md`: fires); `gitleaks git --staged` clean (planted `ghp_` control finds 1); `words.py` on added lines and the message (`--control` prints `CONTROL FIRED: 13 of 13`); bytes outside printable ASCII in the 2 staged files 0 (planted `\xc3\xbc` counts 1); CodeQL NOT RUN.
6. **Commit, MOVED-MAIN, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x370.txt'`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. GET main; moved with an owned path changed: STOP; else fetch, rebase (conflict: abort, STOP), Steps 2 and 4, then `STOPPED: NEEDS TUESDAY main moved to <sha40>: hosted numbers?`. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total> --rules <Step 4's count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. Red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% stop safely, `<briefs>/2026-12-08_B2830D_X370_HANDOVER.md`, last line `HANDOVER B2830D-X370: next <step> | done <steps>`.
8. STATUS: a section per step, PRIOR WORK, READ LIST, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS (418 and 405 close on landing). **LAST LINE:** `READY B2830D-X370: <sha40>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## READ LIST (34856 bytes by program with this kit; ranges named; lines at 36cfa7e3)
`<project>/CLAUDE.md`; `<project>/BACKLOG.md` 3193-3199, 3284-3291; `SP/SharePointFiles.cs` 145-235; `src/Datasec.Suite.Graph/GraphClient.cs` 148-156, 215-250; `SV/Panel/ScanRoutes.cs` 155-182.

## HEAVY, PARTITION, HOLDS
ONE OXPd slot via `<lane>/gate/heavy.py`, a new label per job; a wait is not a refuse; never move another lane's lock; a restore error but NU1900 is a STOP. RECORDED locally: 247 (a `Datasec.Suite.Server.Tests` cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`, `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch); any hosted red is a STOP.
**Partition** (`d2830/partition2830.py`, run by the drafter, `PARTITION: 0 shared paths`; its planted control put `SharePointFiles.cs` into X357's set and FIRED on this kit): no path of X356, X357, X358, X359, X360, X361, M194, X365, X366, PR 242 or PR 244, nor of kits X367, X368, X369; no test project. No printer, Azure, deploy or relay.
A READY without `## PRIOR WORK` is returned. No message to a human; no Jira; never skip a failure; never delete (quarantine); no B-number, seat id or name in the repo; STATUS and HANDOVER built whole to a temp file, then `os.replace`d. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 the model for a comments-only seat: (a) Opus per the project's own rule (`<project>/CLAUDE.md:7`); a Sonnet seat would break it. Q2 the words: (a) the seat's, inside Rules 1-2; the gate reads them against the code lines named.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count if main moved): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X370 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2830D_SEAT-X370_oxpd2-o7-summary-wording.md'"`

READ-WHOLE-BY-TUESDAY: ____
