# VERDICT X470 Reader A (B3077, G1 round 1): GO, no Blocker or Major; 3 Minor, 7 Info

Reader A (whole lane), Opus. Clock by `date`: started Fri 11 Dec 2026 19:27:36 AEDT, written 19:30:01 AEDT.
Read whole: commission B3077, the B3075 shape, the stamped kit B3057C (61 lines), B3064C rulings (round 1 and round 2), ANSWER-1, ANSWER-2, DRAFTER-REPORT, STATUS (27 lines, last line `READY B3057C-X470: 063dcb8a...`), OXPd_2 `CLAUDE.md`.
Instruments: `gh api -X GET` under the project GH_CONFIG_DIR; `git --no-optional-locks` show/diff/log/grep in `<lane>/clone` (HEAD = 063dcb8a); lane `logs/` read. No build, no test run, no write under `!CODING`. Test numbers below are RELAYED from STATUS and the lane logs.

## Subject, by GET (19:27:50)
- Branch `b3057c/x470-oxpd-up-pull-at-sign-in` head = `063dcb8ae540ab43857e178eeeb0013f27c1d918`; main = `111a61569bf4e4625b97947ef26a22d304795754` (unchanged).
- compare main...head: `ahead`, ahead_by 1, behind_by 0, 15 files:
  A `src/Datasec.Suite.Panel/Apps/UniversalPrint/AutoReleasedPage.cs` (ARP), A `src/Datasec.Suite.Server/Panel/PanelSignInPull.cs` (PSP2), A `tests/Datasec.Suite.Server.Tests/PanelPullAtSignInCellTests.cs` (PUC), A `tests/Datasec.Suite.Panel.UniversalPrint.Tests/AutoReleasedPageTests.cs` (ART);
  M UPR, UPP, UPS, UPV, SH, PR, PSS, UR, SHOST; M `tests/.../UniversalPrintPageTests.cs`, M `tests/.../UniversalPrintSettingsPageTests.cs` (ANSWER-1's two).
  = kit OWNED PATHS (M 9, A 4) + ANSWER-1 (M 2). Nothing outside. No PARTITION/STOP-list file touched (PageScan.cs, PanelAutoRelease.cs, PanelHeldJobs.cs, PanelUniversalPrintCellTests.cs, csproj, lock files, Server README: none in the list).
- check-runs on 063dcb8a: linux, windows, rules, secret-scan: each `completed success`.

## The amend (ANSWER-2): 3b5c14e5 -> 063dcb8a
- GET compare of the two is `diverged` (siblings on main), so it was checked by trees: both commits have parent 111a6156, the same author/committer `kamil.kreiser@datasec.com.au`, and a byte-identical message (sha256 equal, 2133 chars). `git/trees?recursive=1` of the two differ in exactly TWO blobs (plus their parent tree entries):
  - `AutoReleasedPageTests.cs` 9e76f971 -> 3ed1180f: line 19 a `const string Token = "<22-char literal>"` became `static readonly string Token = string.Concat(Enumerable.Repeat("so", 11));` with one added doc line above it. Length 22 kept.
  - `PanelPullAtSignInCellTests.cs` 07cf8be3 -> 478a861d: line 257's wrong form key literal became `new string('w', 21)`. Length 21 kept.
  - No other line changed. The old values were never printed (redacted in my terminal).
- Secret-shaped literals left in the added lines (all 1274 scanned; quoted runs of 16+ base64-ish chars listed): only path, type and header names, `"0123456789abcdef"` (the repeat seed of `OtherPin`, built at run time), `"devices/synthetic-0001/admin"` (a secret NAME, not a value), and `"SYNTHETICformkey000001"` (ART:18). Also `?t=SYNTHETICtoken000001` (PUC:291) and the job-id prefix `SYNTHETICjob`. Each is self-labelled synthetic and low entropy; hosted gitleaks on 063dcb8a passed and STATUS records a local gitleaks 8.30.1 run with 0 findings. None is a real secret. Info I5.

## 1. Diff against kit, rulings, ANSWER-1/2
Matches SPEC 1-6 in every point read, with these places where the code does a little more or less than the SPEC says. The seat named (2), (3) and (4) as READINGS in STATUS:
- **Minor M1 (Cancel 503 page).** Kit:16 says `503 TryLater with the text ...`. The code returns 503 with a new shell page, `AutoReleasedPage.RenderCancelFailed` (UR CancelJobsAsync; ARP:46-54), not the error page `PanelError.TryLater`. The text is exactly the text kit:16 asks for. S4 Q1 is kept: no text says a job was stopped, and AR01 refuses "cancelled" and "stopped". This is a deviation from the closed SPEC's wording that Tuesday has not ruled on. The seat's reason is that the TryLater page cannot carry that text. Tuesday should accept it or rule on it. It is not a fault.
- **Minor M2 (the hook catches only two exception types).** Kit:13 says `a throw, a cancel or 0 jobs: draw the launcher as today`. `SignInPullAsync` (UR, after :551) catches `PanelHeldJobsException` and `OperationCanceledException` only. Any other exception from a source becomes the host's 500 at `/panel/apps`, but only while the switch is on. This matches the seam's documented failure type and the existing `HeldAsync`/`PullPromptAsync` pattern, so it is acceptable. Tuesday should record it.
- **Minor M3 (comment true except in one case).** The `SignedOutAsync` summary (UR, before :693) says "No session, or a `t` absent ... is a 303 to the apps, and nothing is ended." `LiveSessionAsync` (PR:752-774) itself ends the panel session when the broker refuses the token (PR:766-769). So in that one case the request does end a session, though not through the new route. This behaviour is the same on every panel page, and the seat named it as reading (1). The comment and kit:15's "nothing ended" should be read as "the sign-out token path ends nothing".
- Info I1: an empty `PullSignOutSeconds` refuses the build (`seconds is not null` -> TryParse fails). SPEC 1 names only absent = 10, "else refuse", so this is consistent. Seat reading (3).
- Info I2: `SignInRelease` is matched ordinally, so `Off`/`ON` refuse the build. SPEC 1 is literal `off`/`on`; consistent.
- Shared-range fences (kit:27, S8): PR hook at :162-167 (inside :148-171); helper `EndSignInAsync` at :621-641, and the POST at :594-619 now calls it with the same order (profile, broker sign-out, EndSession, UI-context device end, cookie, then RenderDone): same behaviour. SHOST: 2 registrations right after :146 (`PanelSignInPull.Read`, `NotWiredPullCancel`), 3 maps right after :247. UR: :40 and :55-56 summary rewritten, methods appended at the end. SH: every existing overload passes `string.Empty` to `Write`, and `Append("")` writes nothing, so the output is byte-identical (AR04 pins it). UPS:195 untouched. The ANSWER-1 edits are exactly :347 50->54, the U21 list + `AutoReleasedPage`, `AutoReleasedView` after `AutoReleaseView`, and :271 6->9. Nothing else in either file; U18 and PageScan.cs untouched.
- Token (round-2 ruling): `NewSignOutToken` makes 16 bytes from `RandomNumberGenerator`, base64url (22 characters). `TryTakeSignOutToken` uses `CryptographicOperations.FixedTimeEquals` under the session lock and clears the token on success; a wrong or absent value clears nothing. `AppsAsync` calls `ClearSignOutToken()` before the hook. A repeated `t` is treated as absent (`tokens.Count == 1`). The token is per session (a field of `PanelSession`). The added lines contain no log call. The host filters `Microsoft.AspNetCore.Hosting.Diagnostics` to `LogLevel.None` (SHOST:78), so request URLs are not logged by the framework either (Info I3; Referer and expiry are Reader B's area).

## 2. Comments, README, commit message true at head
- Checked true: the ARP summary and its method docs; the UPP summary and the three constants' docs; the UPS enum docs; the UPV `AutoReleasedView` (it refuses negative counts, 0+0, and a pause outside 10-30); the SH overload doc; PSS docs (`_signInPull = true` at open, so the first call returns true; "never written to a log" holds for the added code); PSP2 docs (the key, never the value, in `SuiteHostException`); `IPanelPullCancel` and `NotWiredPullCancel` docs; the UR `SignInPullAsync`, `ReleasedAsync` and `CancelJobsAsync` docs; the PUC/ART class docs, the `StartAsync` doc (the cell's registration is added after the host's, so it wins) and PU13's limit comment.
- UPR:72-84: true. The release still needs a job source that the host does not wire yet (UPR "Not built" says so). The "Not built" line that was dropped ("the pull dialog H5 at sign-in ... never after a sign-in yet") is no longer true with the switch on, so dropping it is correct.
- Info I4: the UR summary (:40-ish) and UPR say "with the switch on, the launcher's first GET ... releases / leads to the dialog". They omit the conditions "the list succeeds and has at least one job", which the method doc states. This leaves something out but says nothing false.
- Commit message (30 lines): every claim checked against the code. It names the switch, the pause, the screen, PU01-PU13 and AR01-AR04 (S4). Subject = kit:41. It contains no seat id, no B-number and no person name: added lines and message regex `X4nn|Bnnnn` give 0, with the control `X470` firing (1); grep for kam, kreiser, tuesday, wednesday and friday gives 0. Non-ASCII: 0 in the added lines and 0 in the message. It ends with a `Co-Authored-By: Claude Opus 5.5` trailer, which is a tool attribution, not a person or a seat (Info I6; the squash message is Tuesday's).

## 3. Gates relayed (from STATUS and lane logs; not re-run)
- BASE: Server.Tests 1291, Panel.UniversalPrint.Tests 89, both failed 0.
- Red-first under stubs (K13 shape): PUC 16 cases, 14 failed, 2 passed (PU01, PU11); ART 6 cases, 5 failed, 1 passed (AR04). This equals the S4 prediction (PU13 red).
- Green: Server.Tests 1307 (= 1291 + 16), Panel.UniversalPrint.Tests 95 (= 89 + 6), 0 warnings. The whole run after the amend was 6361 = T 6339 + 22, failed 0, skipped 4. S4 predicted 22 new cases (PU 16, AR 6); the kit's 21 was superseded by S4's PU13. My count of the cases in the head files: PU01-PU11 are 11 Facts, PU12 is a Theory of 4, PU13 is 1 Fact, so 16; AR01 is a Theory of 3, plus AR02, AR03 and AR04, so 6. Total 22. Equal.
- Mutants (lane `logs/m*-PUC.log`, `mutants.out`, `mutant-oneshot2.out`; each total 16): mOneShotIgnored reds PU03 only (the valid rerun; the first run was invalid and the seat recorded it as D1); mSettingIgnored PU05, PU06, PU08; mTokenUnchecked PU09; mKeyUnchecked PU10; PU13 green under all four. This equals kit:38 and S4. Info I7: the mutants ran before the ANSWER-2 amend. The amend changed only the value of PU10's second wrong key (same length) and ART's Token, and PU10's no-key form is unchanged, so the red sets still hold by reading.
- ANSWER-1 counts: U20 54, U21 list, U35 9. Green.
- Rules: `RULES: clean (1233 files)` = 1229 + 4. Words clean. X4nn 0.
- Hosted (`logs/hosted3-2.out`): run 48742863430, `HOSTED 063dcb8ae540ab43857e178eeeb0013f27c1d918: PASS`. Total 6361 on both legs; skipped linux 4, windows 21; guards 48 and 49; unit 168, floor 168; secret-scan PASS with its planted control firing. All equal to S2's values.

## Findings table
| id | sev | where | what |
|---|---|---|---|
| M1 | Minor | UR CancelJobsAsync; ARP:46-54 | 503 draws its own shell page instead of the TryLater error page. Text exact; needs a Tuesday ruling on the SPEC wording. |
| M2 | Minor | UR SignInPullAsync | Catches only `PanelHeldJobsException`/OCE; any other throw from a source is a 500 at the launcher while the switch is on. |
| M3 | Minor | UR SignedOutAsync summary | "nothing is ended" is false in the broker-refusal case, because LiveSessionAsync ends the session (same as every page). |
| I1 | Info | PSP2 Read | An empty pause refuses the build. |
| I2 | Info | PSP2 Read | Switch values are case-sensitive. |
| I3 | Info | SHOST:78 | Hosting diagnostics are off, so URLs with `t` are not logged by the framework. |
| I4 | Info | UR:40 area, UPR:72-76 | The summaries leave out the list-success and at-least-one-job conditions. |
| I5 | Info | ART:18, PUC:24, PUC:291 | Self-labelled synthetic literals remain; scan-clean. |
| I6 | Info | commit trailer | A `Co-Authored-By` tool attribution. |
| I7 | Info | lane logs | The mutants predate the amend; still valid by reading. |
| -- | Info, for Tuesday | UR CancelJobsAsync | After Cancel (503 page or 303 apps) the released page's auto sign-out is gone, and the session lives until the 5-min idle (PSS:30). The SPEC does not cover this; for Reader B and the Sunday test. |

## PR BODY

Panel: Universal Print releases a user's held jobs at sign-in

**What changed**
- New deployment switch `Suite:UniversalPrint:SignInRelease` (absent, empty or `off` = off, the DEFAULT; `on` = on; any other value refuses the build, naming the key). New pause `Suite:UniversalPrint:PullSignOutSeconds` (absent = 10 s; an integer 10 to 30; else refuses the build). (`PanelSignInPull.cs`, registered in `ServerHost.cs`.)
- With the switch on, the launcher's FIRST `/panel/apps` GET of a panel session reads the user's held jobs once. A failed read or no job draws the launcher as before. The setting that applies then decides: the policy's fixed On or fixed Off, else the user's stored choice (never chose = On; a failed read = Off). Off goes to the existing pull dialog. On releases every held job once and shows the new released page (`AutoReleasedPage`): the sent and failed counts, "This screen signs you out in N seconds. Printing continues.", Cancel print jobs, and Stay signed in.
- The released page signs the user out after the pause with one `<meta http-equiv="refresh">` line in its head (a new head overload in `PanelShell`; every existing page byte-identical). The line opens `GET /panel/universalprint/signed-out?t=<token>`. The token is 16 random bytes per session, compared in fixed time, single use, and cleared on use and by the launcher; a wrong, absent, repeated or reused token ends nothing (303 to the apps). That GET ends the sign-in through the same helper the sign-out POST now uses (`PanelRoutes.EndSignInAsync`; the POST behaves as before). The device is asked to end its user session only when the UI-context header comes.
- Cancel print jobs (`POST /panel/universalprint/cancel-jobs`, form key required) calls a new seam `IPanelPullCancel`. The host registers `NotWiredPullCancel`, so Cancel answers 503 with "Your print jobs could not be stopped. They may still print." No text says a job was stopped.
- All three new routes refuse plain HTTP (403, no body).
- Three existing test counts move with the change: texts 54, the exported types list (+ `AutoReleasedPage`, `AutoReleasedView`), paths 9.

**Why**
- The product owner's answers of 2026-12-06 (as recorded in the kit; not re-read for this PR): never chose = On; the switch is per deployment; after the release the screen works as Workpath's does: "the count, Cancel print jobs and Stay signed in. The screen signs out by itself after the administrator's pause, and printing continues." The Universal Print user guide's Pull mode agrees. Until now the U3 On text promised a release at sign-in that nothing performed.
- The Cancel seam left unwired, the 10-30 s pause, the device-end rule and the narrow acceptance of the one-use token in the sign-out URL are the coordinator's rulings, not the product owner's word. The pause is a design figure (design 02 F59) and may change at the device test.

**Measured (relayed from the seat's report and the hosted run)**
- New cases 22 (PU01-PU13 in `PanelPullAtSignInCellTests`, 16 with PU12's 4 cases; AR01-AR04 in `AutoReleasedPageTests`, 6), as predicted.
- Red-first under compile-only stubs: every new cell red except PU01, PU11 and AR04, as predicted.
- Mutants: one-shot ignored reds PU03; setting ignored reds PU05, PU06 and PU08; token unchecked reds PU09; form key unchecked reds PU10. PU13 stays green under all four.
- Whole run 6361 (6339 + 22), failed 0. Hosted run 48742863430: linux, windows, rules and secret-scan success; 6361 on both legs; guards and unit floor unchanged. Repo rules clean (1233 files).
- The branch commit was amended once to build two synthetic test values at run time (the history secret scan had flagged them). No product line changed in the amend.

**NOT RUN**
- No printer. Unmeasured: whether the printer's browser follows the meta refresh line, and whether it sends the UI-context header on that GET (without it the device's own user session is not ended). These are for the Sunday device test.
- No Universal Print service and no tenant: every job source, setting store and cancel answer in the cells is a fake. No card-tap sign-in (not built).

**For records**
- A real `IPanelPullCancel` (today Cancel answers "may still print").
- A named limit: the release is taken at the session's FIRST launcher GET, so a session whose first launcher GET follows another page (a rail or a deep link) releases then (pinned by PU13).
- `src/Datasec.Suite.Server/README.md:559` still says no sign-in leads to the pull dialog, and it has no rows for the three new routes (another lane's file).
- The one-use sign-out token rides in the signed-out URL (browser history, proxy logs). This is accepted narrowly; no other token, code or session value goes in a URL.
- Turning the switch on with the lab job source prints the lab's held jobs at every sign-in of a user whose setting is On.

**Not deployed; not wired.** The switch is off by default, and the host wires no job source and no cancel.

VERDICT B3077A: GO
