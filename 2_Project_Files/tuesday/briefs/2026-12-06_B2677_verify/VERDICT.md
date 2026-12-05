# VERDICT B2677: G2 gate of OXPd_2 pull request 202 (seat X286, kit B2676A, lane PK, round 1 of 2)

Gate reviewer: Opus (claude-opus-5-5), read-only. Read 2026-12-06 04:03 to 04:06 AEDT.
Head `2c5c0d5f467b18f1faec07c0ded95ee333e70b14`, branch `b2676a/x286-panel-hub-readmes-and-h07`, one commit on `dea675b3eda8fbaae54614f359712d52f5542dc1`.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s436/g2677/` (head files under `head/`).
Evidence in this folder: `E1_github_state.txt` (main, PR, check-runs, runs by GET at 04:05:37), `E2_local_diff_dea675b3..2c5c0d5f.diff`, `E3_gh_compare.json`.

## What was read (whole, Read tool)
- The diff `dea675b3..2c5c0d5f` from the clone (173 lines), and the GET compare.
- At the head: `HubPaths.cs` (25 lines), `Hub/README.md` (57), `Panel/README.md` (99), `HubPageTests.cs` (460); and the renderers H07 iterates: `HubViews.cs`, `SignInPromptPage.cs`, `ConfirmingPage.cs`, `LinkBadgePage.cs`, `HubFrame.cs`, `HubStrings.cs`.
- `ServerHost.cs` lines 180 to 225, `PanelRoutes.cs` lines 785 to 819; by grep: `Oxpd1/SignInRoutes.cs`, `SharePointRoutes.cs`, `TeamsRoutes.cs`, `MailflowRoutes.cs`, `PanelProfile.cs`.
- STATUS (194 lines + READY line) whole; the kit whole (239 lines, two parts); logs `mt-*`, `mb-*`, `s1/s4/s5-hub`, `s4-panel`, `s4-rph-*`, `s3-cmp-*`, `s5-mutants.out`, `s4/s6-solution.out` and `.load`, `s6-unittest`, `s6-rules`, `s6-guard-*`, `s7-*`, `s8-push.out`, `s8-hosted3.out`, and the four hosted job logs by grep.
- Design rows for E05: `1_Project_Definition/Panel_Screens_v2/screens.tsv` rows 4 to 8, 12; `01_Panel_Screens_v2.md:139`, `:143` (read only).

## Main
- `commits/main` by GET at 04:03:18 and 04:05:37: `dea675b3eda8fbaae54614f359712d52f5542dc1`. Main has NOT moved: `dea675b3..main` is empty, so nothing there touches a path or type this change relies on. Lane OXA (X287) has not landed.

## Diff agreement (Source 1)
- Local `git diff dea675b3..2c5c0d5f`: 4 files, `+38 -41` (`diff --stat`). GET compare: ahead 1, behind 0, 4 files, each `modified`, `+38 -41`.
- Blob ids: 4 of 4 equal (compare `sha` vs `git rev-parse 2c5c0d5f:<path>`). `+`/`-` line multisets: 4 of 4 equal.
- Patch text: 3 of 4 found verbatim in the local diff; the 4th (`HubPageTests.cs`) differs ONLY in hunk-header context labels (`public sealed class HubPageTests` locally vs the nearest member name on GitHub) and the trailing no-newline marker of the API patch. Negative control: a patch with one byte appended is not found (False).
- The local diff is byte-equal to the drafter's frozen `x286_expected.diff` (sha256 `baafe54d...8ba1278` both, = THE TOOLS line).
- **They agree.**

## Answers to the six questions

### Q1. Does any README or summary sentence say more than its code line?
No sentence says MORE than the code. One says LESS (F1, Minor). Checked against the head:
- E01 (`Panel/README.md:6`-`:9`): SharePoint folder scan page `ServerHost.cs:208`-`:209` -> `SharePointRoutes.cs:263`, renders `LibraryScanPage` `:320`; Teams channel scan `:212`-`:213` -> `TeamsRoutes.cs:165`, `ChannelScanPage` `:199`; Mailflow new-email form `:216`-`:217` -> `MailflowRoutes.cs:161`, `MailComposePage` `:181`. True.
- E02 (`Panel/README.md:95`-`:97`): no SV reference to `HubPaths.Confirming/LinkBadge/Cancel`, `ConfirmingPage`, `LinkBadgePage`, `StatePage`, `MessageDialog`, `Apps.Common`, or any UniversalPrint page (only the launcher flag `PanelRoutes.cs:149`). The one non-States use of `StatePage` is `Apps/UniversalPrint/HeldJobsPage.cs:123`, itself unserved. True.
- E03 (`Hub/README.md:5`-`:8`): H1 only, `SignInPromptView(false,false,true)` at `PanelProfile.Standard` (`PanelRoutes.cs:797`), on the entry GET (`ServerHost.cs:196`) and `HubPaths.Prompt` (`:197`); `HubPaths.Microsoft` (`:198`) -> `MicrosoftPageAsync` = 503 + `ErrorPage` General (`PanelRoutes.cs:810`, `:812`-`:813`). True, but the route list is incomplete (F1).
- E04 (table `:30`-`:31`): "the host: Microsoft only" / "not served yet". True.
- E05 (`:52`-`:55`): H3 "Microsoft sign-in (number match)" with 4 outcome variants (screens.tsv rows 4 to 8), H7 "Sign-in error (AI01-AI09)" (row 12); "hands off to Microsoft's own full page" = `01_Panel_Screens_v2.md:139`. Matches.
- E06 (`HubPaths.cs:5`-`:7`): Prompt and Microsoft answered; 0 SV files name the other three paths. True.

### Q2. Does H07 see every page the hub can render?
Yes. The hub's public renderers are `SignInPromptPage.Render(SignInPromptView, PanelProfile)`, `ConfirmingPage.Render(ConfirmingView, PanelProfile)` and `LinkBadgePage.Render(PanelProfile)` (`HubFrame` is `internal`, a frame taking arbitrary content, not a page). The input space: `SignInPromptView` 3 bools, all-false refused (`HubViews.cs:35`-`:38`) -> 7; `ConfirmingView` method 1..3 x stage 1..2, everything else refused (`:61`-`:70`) -> 6; `LinkBadgePage` no view -> 1; `PanelProfile` has exactly Standard, Compact, Large (`PanelProfile.cs:7`-`:17`; other values refused by `PanelShell.BodyClass`, H14). 3 x (7 + 6 + 1) = 42 = exactly what `Pages()` x `Profiles()` yields. No page the renderers can produce is missing from `Pages()`. The renderers read nothing else (no clock, no settings): every string comes from `HubStrings`, `StateStrings.SignInApp`, `PanelStrings.Cancel`, `StateRules.Tag`.

### Q3. Can the control pass while the probe is dead? Is `Assert.Equal(42, scanned)` a real guard?
- The control's input ("Use a passkey, a device code or a QR code" planted into a Large confirming page) holds every word of the list, so it is a page the probe `Assert.Empty(OtherMethods(...))` WOULD flag. The control asserts `OtherMethods(planted)` equals a LITERAL `["passkey","device code","qr","code"]`, not the field: an `OtherMethods` that returns nothing, or an emptied `OtherMethodWords`, fails the control; an `OtherMethods` that always returns words fails the probe on all 42 pages. `Assert.NotEqual(confirming, planted)` proves the plant took. So the finder cannot be dead while the control passes.
- `Assert.Equal(42, scanned)` counts probe executions: an empty or shrunken `Pages()`/`Profiles()` fails it. It does NOT prove the 42 pages are distinct (F3, Info).

### Q4. Was anything else lost with `Classes`?
No. `Classes(` at BASE in the Hub test project: 1 line (its definition, `:416`); at the head: 0 (rc 1). No reflection in the Hub tests (`GetMethod|NonPublic|InternalsVisibleTo` 0, rc 1; H17's reflection reads exported types of the Panel assembly, not test helpers). The other `Classes` helpers (Common, SharePoint, Teams, UniversalPrint test projects) are separate private copies in separate assemblies, unchanged (word grep lists identical at BASE and head but for the Hub line). `OpenTag` and `ClassAttribute` stay used by `Undefined` (`:427`, `:429`). The build was `0 Warning(s)` with `TreatWarningsAsErrors` (s3/s4/s5/s6 build logs).

### Q5. Do both mutants red at the probe, and does the red proof show the OLD H07 blind?
- `mt-mQrOnConfirmingLarge.log`: H07 `[FAIL]`, `Assert.Empty() Failure: Collection was not empty`, `Collection: ["qr", "code"]`; Total 43, Failed 1.
- `mt-mCodeOnLinkBadgeLarge.log`: H07 `[FAIL]`, `Assert.Empty() Failure`, `Collection: ["code"]`; Total 43, Failed 1.
- Both are `Assert.Empty` failures: H07's only `Assert.Empty` is the probe (`:153`); the control is `Assert.Equal` (`:162`). So the probe, not the control. The stack line reads `(151,0)` (the enclosing `foreach`), a Release sequence-point mapping (STATUS D-4; F4, Info). `s5-mutants.out`: `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`.
- RP-H (`s4-rph-hub.log`): Total 43, Failed 0 with BASE's `HubPageTests.cs` (sha `0aca7903...` per STATUS) and `mQrOnConfirmingLarge` applied (build `s4-rph-build.log` 0/0). Same mutant, same page (Large confirming), red under the new H07. Consistent with the source: BASE's H07 iterated `Combos()` and rendered prompts only. The tree state of the RP-H run is RELAYED from STATUS (the log itself does not name the files); not re-run by this gate.

### Q6. Hosted push run and check-runs on the head (GET at 04:04:55 and 04:05:37)
- Push run `47544640443` (`ci`, push, attempt 1): completed, success. Jobs: secret-scan, linux, windows, rules: each completed success, attempt 1. Seat's job-log reads (`s8-hosted3.out`, `logs/hosted/`): linux total 5151 x2, skipped 4, failed 0, GUARD 48 and 46; windows total 5151 x2, skipped 21, failed 0, GUARD 49 and 47; rules `Ran 162`, floor 162/162, `RULES: clean (1129 files)`; secret-scan `no leaks found` x3 with planted controls firing. = S2 numbers + 0.
- Check-runs on the head, 12:
  - push run: `rules` completed success; `windows` completed success; `linux` completed success; `secret-scan` completed success.
  - pull_request run `47545480191` (in progress): `secret-scan` completed success; `rules` completed success; `linux` in_progress; `windows` in_progress.
  - `CodeQL` (github-advanced-security) completed **neutral**; `Analyze (actions)` completed success; `Analyze (python)` completed success; `Analyze (csharp)` **in_progress** (dynamic run `47545478534` in progress).
- **CodeQL C# analysis and the PR-event linux/windows jobs were still running at the read; not waited for.** The `CodeQL` umbrella check reads `neutral` while `Analyze (csharp)` is still running.

## Findings

### F1 (Minor): the Hub README's route list for H1 omits the OXPd 1.x start route
- FOUND: `Hub/README.md:5`-`:7` says the host serves H1 "on the panel entry's GET and on `HubPaths.Prompt`". A third route also answers 200 with exactly that page: `GET /oxpd1/signin` (`Oxpd1SignInRoutes.StartPath`, `SignInRoutes.cs:35`, mapped in both editions at `ServerHost.cs:193`, outside the `#if` at `:188`-`:191`) renders `PanelRoutes.SignInPrompt` (`SignInRoutes.cs:140`) when the host refuses a sign-in setting at the start (its own summary `:96`: "answers 200 with the panel's sign-in prompt page instead"). The sentence is not false about what H1 is (H1 alone, Microsoft only, Standard all hold: every caller uses `SignInPrompt()`, `PanelRoutes.cs:797`), but as the owed-332 sentence saying which routes serve the hub it is incomplete. The omission is in the kit's FROZEN text (E03), present at BASE as well; the seat wrote what was frozen.
- TESTED: `git grep -n` over the head for `SignInPrompt` callers: 3 in src (`PanelRoutes.cs:797`, `:804`, `SignInRoutes.cs:140`); Hub README names neither `oxpd1/signin` nor `StartPath` nor `1.x` (rc 1, negative control) while it names `HubPaths.Prompt` (count 1, positive control). NOT tested: no request was sent to a running host.
- HOW: `git --no-optional-locks grep -n -E 'SignInPrompt\b|SignInPrompt\(' 2c5c0d5f -- src tests`; `git grep -n -i -E 'oxpd1/signin|StartPath|1\.x' 2c5c0d5f -- src/Datasec.Suite.Panel/Hub/README.md` (rc 1); `git grep -c -F 'HubPaths.Prompt' ...` (1).
- Suggest: FOR RECORDS as a follow-up text item (one clause: "and on the OXPd 1.x start route when a sign-in setting is refused"); not a reason to hold this change.

### F2 (Info): owed 311's "control run through the page loop" is met by the shared finder, not literally
- FOUND: the planted control renders one page directly (`HubPageTests.cs:159`) and calls `OtherMethods`; it does not pass through `Pages()`. The loop's liveness rests on the `42` count and the mutants. This is Tuesday's D2 reading (S4 Q-P2 answered "yes"), and per Q3 it does close F3's first point (the control now exercises the probe's own predicate).
- TESTED: reading `:144`-`:163`. HOW: Read tool, whole file.

### F3 (Info): `Assert.Equal(42, scanned)` guards count, not distinctness
- FOUND: a `Pages()` that returned one page 14 times would keep `scanned == 42`. H15 and H17 share `Pages()`; H01 checks the body class per profile; no cell checks the 14 pages per profile are distinct. Today `Pages()` builds 14 distinct views (read `:353`-`:371`), so no defect now.
- TESTED: reading only. NOT tested: no mutation of `Pages()` was run.

### F4 (Info): mutant stack line `(151,0)` points at the `foreach`, not the probe line `:153`
- FOUND: both `mt-*.log` stack lines read `HubPageTests.cs(151,0)`. The assertion kind (`Assert.Empty`) identifies the probe without ambiguity; STATUS records it as D-4.
- HOW: `cat` of both `mt-*.log`; `Assert.Empty` occurrences inside H07: 1 (`:153`), control `Assert.Equal` at `:158`, `:162`.

### F5 (Info): two short wrapped lines in the READMEs
- FOUND: `Hub/README.md:55` ends early ("...Privacy and About;") and `Panel/README.md:97` ("...For the shell: the"), because the frozen edits replaced lines without re-wrapping the following paragraph. Markdown renders the paragraph the same; cosmetic only.

### F6 (Info): pull-request checks still running at the read
- FOUND: `Analyze (csharp)` and the PR-event `linux`/`windows` were `in_progress`; `CodeQL` reads `neutral`. Tuesday's landing check (seven green) should be read after these finish.

## The PR description
Its claims check out against the evidence: 4 files `+38 -41` (= compare); Hub 43/0, Panel 175/0, solution 5151/0 twice (STATUS, logs); RP-H and mutants as Q5; hosted run `47544640443` totals 5151, rules 1129, unit 162/162, secret scan clean (Q6). "The control cannot pass while the probe is dead" holds per Q3. The description's "the hub's Microsoft path answers as the host maps it" is vague but not false.

## Scope and holds (spot checks)
- 4 rows, each `M`, exactly the kit's four paths; no csproj, lock, slnx, props, `.github`, `build` path (compare file list). `[Fact]`/`[Theory]` counts unchanged (H07 stays one `[Fact]`; 18 cells H01 to H18 present at head).
- Commit message and added lines: seat's checks (`s7-checks.out` 9 of 9 with controls; `s7-words.out` clean; gitleaks clean with control) RELAYED; not re-run.

## NOT RUN by this gate
No build, no test, no mutant, no RP-H re-run (logs and source reading only). No request to a host. No wait for CodeQL C# or the PR-event jobs.

## Count
Blocker 0, Major 0, Minor 1 (F1), Info 5 (F2 to F6).

GATE B2677-X286: GO WITH FINDINGS
