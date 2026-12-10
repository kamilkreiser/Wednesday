From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X438 (kit B2994B, Lane H of sweep B2988, part 1): BACKLOG 169 (upload half), 202 (the upload sessions and the fields write), 193, 132 in the OneDrive, SharePoint and Teams modules.** One commit, gate **G1**. Fakes only: no Graph, tenant or Azure call. Drafter ran no build; a failure traced to this text: STOP question.

## WHY (MEASURED by drafter B2994 20:33-20:46, 748838db = 3a52f970 blobs; `OD` = `src/Datasec.Suite.OneDrive/`, `MF` = `OD/MyDriveFiles.cs`, `MB` = `OD/MyDriveBrowser.cs`, `ODR` = `OD/README.md`, `FT` = `tests/Datasec.Suite.OneDrive.Tests/FileTests.cs`, `SP` = `src/Datasec.Suite.SharePoint/`, `SB` = `SP/SharePointBrowser.cs`, `SPR` = `SP/README.md`, `ST` = `tests/Datasec.Suite.SharePoint.Tests/SharePointTests.cs`, `TMR` = `src/Datasec.Suite.Teams/README.md`, `UT` = `tests/Datasec.Suite.Teams.Tests/TeamsUploadTests.cs`; READ ONLY: `SF` = `SP/SharePointFiles.cs`, `TF` = `src/Datasec.Suite.Teams/TeamsFiles.cs`, `GC` = `src/Datasec.Suite.Graph/GraphClient.cs`)
- **169** `MF:141` takes a stored item with no size; SharePoint refuses one (`SF:288`, rows `nosize`, `sizenull` at `ST:280-281`). The scan to My Drive calls it (`src/Datasec.Suite.Server/Panel/ScanRoutes.cs:275`). Download half NOT in this kit: row `over` of F12 (`FT:219`) pins a sizeless download.
- **202** `GC:509-513`: a POST or PATCH answered 429 or 503 ends `NotResent`. No cell pins it for the session POST of OneDrive (`MF:133`), SharePoint (`SF:275`), Teams (`TF:109`) or SharePoint's fields PATCH (`SF:365`); F08 (`FT:150`) and U08 (`UT:161`) pin 409 only; no README line names it for those calls.
- **193** `SB:158` tests `!string.IsNullOrEmpty(library.WebUrl)`: a white-space address matches a list with the same white space; S06 has row `emptyweb` only, no absent row.
- **132** `MB:12` says "of the same forms" while `MB:239-242` follows four forms.

## RULES (CLOSED; else a STOP question)
1. **169** `MF:141` becomes `if (entry.Size != length)` (same throw); `MF:99` and `ODR:75-76` say the stored item must be a file whose size is the length sent, an answer with no size refused as SharePoint and Teams refuse it. The download text stays.
2. **193** `SB:158` uses `string.IsNullOrWhiteSpace`; `SPR:44-45` says "absent, empty or only white space".
3. **202** One line in the Limits of `ODR` (`## Limits, said plainly`), `SPR` and `TMR` (`## Limits`): the upload session POST (in `SPR` also the fields PATCH) answered 429 or 503 is not sent again and ends as the Graph layer's `NotResent`; whether the service acted is UNMEASURED.
4. **132** `MB:12` names the four children forms of `MB:240-241` instead of "the same forms".

## CELLS AND PREDICTION
**F07** (`FT`) + row `nosize` (a 201 file answer with id and name, no size): MalformedItem, 2 requests. **F15** (`FT`, rows 429, 503) the session POST answered that status: `GraphCallException` `NotResent`, that status, 1 request, as F08's shape. **S06** (`ST`) + rows `absentweb` (library web address null, lists as `byname`: `Synthetic.ListId`) and `blankweb` (library web address `"   "`; lists `Documents` at another address and `B` at `"   "`: `Synthetic.ListId`). **S17** (`ST`, 429, 503) `UploadAsync`'s session POST: `NotResent`, 1 request. **S18** (`ST`, 429, 503) columns read, then the fields PATCH answered that status: `NotResent`, 2 requests. **U12** (`UT`, 429, 503) as F15.
At BASE **red = F07 `nosize`, S06 `blankweb`** (print each). Mutants (applied, run, undone, `git diff --quiet`): **mSizeOptional** Rule 1 undone: F07 `nosize` red only; **mBlankWeb** Rule 2 undone: S06 `blankweb` red only; **mResendAll** `GC:511` `!MayResendAfterThrottle(method, resend)` read as `false`, run on the three test projects: all 8 rows of F15, S17, S18, U12 red (fail or time-out; other reds printed). Else STOP. Totals: OneDrive +3, SharePoint +6, Teams +2; PREDICTED hosted **T+11**, RULES **1216**.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2994b-x438`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b2994b/x438-oxpd-graph-modules-upload-rules` (push only it); launch name `Datasec/OXPd2-X438`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder, first on `PATH`. Tuesday lands by squash (`<project>/CLAUDE.md:82`).
**OWNED PATHS** (`<lane>/gate/owned_x438.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `MF`, `MB`, `ODR`, `FT`, `SB`, `SPR`, `ST`, `TMR`, `UT`. **Any other path (`SF`, `TF`, `GC`, a fake, `src/Datasec.Suite.Identity.Entra/**`, Mailflow, UniversalPrint, Server, BACKLOG.md, Jira): STOP.**
**PARTITION** (breach = STOP): **X437** (`src/Datasec.Suite.Server/Oxpd1/{PhoneLink,PanelPhoneSignIn,PhoneLinkRoutes,AgentHandlers}.cs`, the Server README, `EntraSignIn.cs`, `EntraTests.cs`, three Server.Tests phone cell files), **X436** (`src/Datasec.Suite.Adapters.Oxpd1.Agents/{Action,Security}`, its test file), **X435** (`build/release_guard.py`, its test, `ci.yml`, root `README.md`), **R451** (CLARIFICATIONS.md, BACKLOG.md), **X439** (`1_Project_Definition/{Design,Registers}`; not `ODR`, `SPR`, `TMR`), **X440** (none); 0 shared. Heavy slots shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2994b` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x438` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not MF `6913b5fe00`, MB `a334c69d81`, ODR `46e3d508f8`, FT `3f4c977a7d`, SB `b52bff3425`, SPR `b36d172de8`, ST `aa18ffea70`, TMR `1823c767b1`, UT `6fa2c24573` (S2 may name a move).

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B2994B_X438_STATUS.md`: `PROGRESS B2994B-X438: PENDING` within 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command; temp + `os.replace`).
1. **Setup.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`; tools; owned list; `<lane>/gate/commit-message-x438.txt` (subject `OneDrive, SharePoint, Teams: a stored upload without a size is refused, a blank library address falls to the name, a throttled session or write is not sent again`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or unlanded branch on an owned path: STOP. Re-print WHY lines by `grep -n` (mismatch: STOP q). All dotnet via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`): restore, build, the three test projects' Totals; Total 0: STOP.
2. **Tests first.** Compile the cells and each mutant once (error: STOP question). Red = F07 `nosize`, S06 `blankweb` only, else STOP.
3. **Rules 1-4.** Build 0 warnings; Failed 0; Totals = Step 1's + 3, + 6, + 2; run the mutants.
4. **Chain:** `git add` the 9 by name; OWNED PATHS by program (plant `SF`: fires; quarantine); lock files equal BASE; ONE whole-solution run via `heavy.py`: `failed: 0`; `python3 -I build/repo_rules.py .` = `RULES: clean (1216 files)`.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both, 0 (control `_X438_` fires); non-ASCII ADDED 0.
6. **Commit, push, hosted.** ONE commit `-F` the message; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+11> --rules 1216 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux <S2> --guard-windows <S2>`. **Main moved** (X437 may land first): rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 11. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-10_B2994B_X438_HANDOVER.md`, last line `HANDOVER B2994B-X438: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutants, 247, 204, NOT RUN; FOR RECORDS: 169's upload half, 202's three modules and the fields write, 193, 132 met at `<sha40>`; 178 met at BASE (`UT` rows `.` and `..`; the team id rule exact). **LAST LINE:** `READY B2994B-X438: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole at BASE: `<project>/CLAUDE.md`, `src/Datasec.Suite.Graph/GraphResend.cs`. By `awk` range: `MF` 92-147, `MB` 8-16, 236-270, `ODR` 70-100, `SB` 137-175, `SPR` 40-50, 98-112, `SF` 268-300, 355-370, `TF` 100-115, `GC` 505-520, `FT` 1-50, 134-158, 328-335, `ST` 1-30, 137-182, 270-353, 406-421, `UT` 1-35, 145-172. 247 (Server.Tests cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a red ALONE of `ContextTests.N08`/`N14`, `ScanTests.S08`/`S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`; `Assert.Single()` empty or `TimedOut`/`Answered`): RECORDED in a LOCAL whole run, never a STOP; hosted red: STOP. No printer, tenant, Azure or human message; quarantine; no B-number or seat id in the repo. **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults
Q1 169 on the live scan path: (a) refuse, as SharePoint and Teams; (b) leave for a tenant read. Q2 a rig that cannot answer 429 or 503: (a) STOP question; (b) drop that row.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total T; guard counts; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
