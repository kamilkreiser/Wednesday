From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X333 (kit B2767A), lane CP2 = design note B2721F lane P2: after a scan starts the person sees the upload result page (C4), with a waiting page while the scan runs.** One commit. Gate **G1**, round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C2, `fleet/specs/model-routing.md:92`). No printer, `az`, Jira, deploy, mail or records file. Marks: MEASURED (sidecar `.measured`), RELAYED, PREDICTED. Drafted read-only for Tuesday s471 (B2767). **Hard stop 05:30 AEDT Tue 2026-12-08.**

## PLACES
**BASE** = main `3db58c9373fb271efa0d5e91b60f7a2de907354d` (MEASURED; PR 226 = CP1 and PR 225 = OX1 in it; 0 open pull requests) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2767a-x333`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s471/d2767/kitA-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `SV`/`PN` = `src/Datasec.Suite.Server`/`.Panel`, `ST` = `tests/Datasec.Suite.Server.Tests`. Branch `b2767a/x333-scan-result-page`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## WHY P2 AND NOT P3 (DERIVED, the note's own words)
`<tb>/2026-12-07_B2721F_COMMON-OPTION-PAGES-HOST-DESIGN.md` line 85 (column "Can start", line 82): P2 "after P1" (P1 = CP1, landed as PR 226). Line 86: P3 "after P2, and after queue lane OX1". OX1 has landed, but P2 has not, so P2 is first. Line 80: every lane edits `SV/ServerHost.cs`, `SV/README.md` and `CommonPaths.cs`, "so run them one at a time".

## THE AUTHORITY (RELAYED; read at source)
Design note lines 59-64 (C4) and 85 (P2's files). Line 60 ends "The result stays until pressed (C-326, Q5)." P2 does not close owed item 324 (note line 91). Owed items 398, 399 and 400 are NOT this lane's: they are kit B2767C's or are not built.

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **Paths** (`PN/Apps/Common/CommonPaths.cs`): `/panel/onedrive/scan-result`, `/panel/sharepoint/scan-result` and `/panel/teams/scan-result`, as literal constants (Q-1).
2. **Start:** `PanelRoutes.StartScanAsync` (`SV/Panel/PanelRoutes.cs:368`) answers its success 303 (`:424`) to the app's result path, not to the folder. The folder location it is given today is kept with the outcome as Done's target. Its three callers (`:356`, `SharePointRoutes.cs:438`, `TeamsRoutes.cs:260`) pass the app.
3. **Outcome** (new `SV/Panel/PanelScanOutcomes.cs`, one singleton): at most one outcome per panel session. It holds the app, Done's target, a state (Waiting or Final), the uploaded count, and per not-uploaded file its name and cause. It holds no file bytes, token, secret or scan id. It is dropped at Done, at the session's next scan start, and at `EndSession` (`PanelRoutes.cs:692`).
4. **Receiver:** `ScanRoutes.ReceiveAsync` records each file's outcome around `UploadAsync` (`ScanRoutes.cs:117`). The printer's own answer does not change: 200, or 502 at `:122` (Q-3). Files after the first failure are still not sent, and each is listed as Not sent. A scan forgotten without a receipt (tidy, abort, refusal) makes the outcome Final with no files and the cause NotConfirmed, so the page never waits forever.
5. **Causes** (`CommonViews.cs`, `CommonStrings.cs`): the landed NameExists, NoAccess and NotConfirmed, plus **Refused** (a plain refusal, for example over the size limit), **StoredFollowUpFailed** (stored, then the SharePoint columns or the Teams message failed) and **NotSent**. Each has a full and a short text.
6. **Pages:** new `PN/Apps/Common/ScanWaitPage.cs` (Waiting: "the scan is running", a Refresh link to the same path, no script). `UploadResultPage.Render` no longer throws above the profile's rows (`UploadResultPage.cs:26`): it draws the first rows and one line counting the rest. The P05 row that pins that throw changes by design; name it in STATUS.
7. **Route** (new `SV/Panel/ScanResultRoutes.cs`; mapped beside `CommonRoutes.Map(app)` at `ServerHost.cs:235`): GET, with the checks in `CommonRoutes.InfoAsync`'s landed order (`CommonRoutes.cs:55`). No outcome, or one of another app, is 404 NotFound. **Done** is a POST to the same path that carries the form key. It drops the outcome and answers 303 to the kept target (Q-2).
8. **READMEs:** one route row in `SV/README.md`; the Common README names the result route. `ServerHost.cs:202` (the phone entry) and `:240` (the receiver) do not move.

## OWNED PATHS (a property, then at least these)
Only files that carry CP2's change, or a cell that pins it: at least the 21 rows of `<src>/owned_x333.txt` (4 A, 12 M and 5 P; P = a landed expected 303 location or a receiver outcome that becomes the result path, each cell named in STATUS). Never: a deleted cell; `PanelSessions.cs`, `PanelSignIn.cs`, `PanelPhoneSignIn*.cs`, `PanelScanStarter.cs`, `Oxpd1PanelScanStarter.cs`; `Options/**`, `Hub/**`, `UniversalPrint/**`; `src/Datasec.Suite.Identity.Entra/**` (X334); the four test files of X335; a lock file; `.github/**`; `build/**`. Any other shape: prove it meets the property or STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
- A slot is unfilled, or the last line is not `READ-WHOLE-BY-TUESDAY: DONE`.
- A `<src>` file differs from S6.
- `<lane>` exists.
- `matching-refs/heads/b2767a` by `gh api -X GET` has a length other than `0` (control `heads/b27`).
- `gh` is not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`.
- `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`, or `<project>/.tools/heavy-slots` is not `2`.
- An `OXPd2` pane is live that S3 does not allow.

## THE WORK
0. The FIRST line of `<briefs>/2026-12-07_B2767A_X333_STATUS.md` is `PROGRESS B2767A-X333: PENDING`, written within 5 minutes. Then REFUSE AT ONCE. Then `cp -n` this kit into `<briefs>` and `cmp` it. Each step ends with a `WORKING:` line whose clock comes from `date` in the same command.
1. **Setup and PRIOR WORK.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. `cp -Rc '<src>' '<lane>/gate'`, then sha256 each file. `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `switch -c` the branch at S2. PRIOR WORK: the `b2767a` refs; `git -C '<clone>' --no-optional-locks grep -c -i -F 'scan-result' HEAD -- src` prints nothing, rc 1 (control: `'/info'` over `src/Datasec.Suite.Panel` prints rows); `<briefs>` holds no `x333` name. BASE run (HEAVY): locked restore, build, the Server and Panel.Common test executables, each `Total:`.
2. **Read** THE AUTHORITY, `ScanRoutes.cs:53-141`, `PanelRoutes.cs:368-427` and `:692-703`, `CommonRoutes.cs`, and `ST/PanelFakes.cs`. A source that differs from this kit is a STOP. Write predictions to `<lane>/scratch/predictions_x333.txt`: each new cell's red on BASE, the totals, rules 1148 + 4 = 1152, and guards 48, 46, 49, 47.
3. **Red first on BASE's product.** Cells name paths as literals. New `ST/ScanResultRoutesCellTests.cs`, labels `CR01` on (free, MEASURED). They cover:
   - each check of DESIGN 7, and per app the 303 to its result path;
   - Waiting, then Final for each cause, from a fake upload;
   - Done without the key (refused), and Done with it (outcome dropped, 303 to the target);
   - another session's outcome is never shown; the outcome is dropped at the next start and at sign-out.
   Add the page cells to `CommonPageTests.cs`. A predicted red that passes, or a `Total:` of 0, is a STOP.
4. **Green.** Build THE DESIGN to `0 Warning(s)`; Step 3's reds go green. Change pinners only as OWNED PATHS allows.
5. **Mutants** (`<lane>/gate/mutants_c3.py`; your rows go in `<lane>/scratch/mutants_x333.json` after Step 4; compile each NEW text once):
   - `mLocation` (the 303 goes to the folder again);
   - `mKeep` (Done drops nothing);
   - `mCross` (the outcome is read by app only, not by session);
   - `mThrow` (the TooManyEntries throw comes back).
   Each has its cell. The last line is `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`.
6. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2767A seat X333'`:
   - `git add` by name;
   - locked restore (lock files equal BASE), then build;
   - the whole solution `failed: 0`;
   - publishes, then `release_guard.py`;
   - `unittest` 162;
   - `repo_rules.py .` 1152.
7. **CHECKS:** OWNED PATHS by program, with a control; `gitleaks git --staged` clean (planted-token control); `words.py` on the added lines and the message. CodeQL local: NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.**
   - ONE commit with `-F '<lane>/gate/commit-message-x333.txt'`, under the configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`). Print `git log --format='%h %ae | %ce' -1`.
   - Fetch main. A landing on an owned path is `STOPPED: NEEDS TUESDAY main moved under <path>`; any other landing follows S3.
   - Push by sha, no force. The compare must read ahead 1 behind 0.
   - `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <5552 + new cases> --rules 1152 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. BASE run 47803146391 reads 5552 and 1148 (MEASURED). If main has moved, re-derive both by GET.
   - A red run is a STOP; never re-run it.
9. **CONTEXT BAND:** start no new step at about 70%. At about 75%, stop at a safe point and write `<briefs>/2026-12-07_B2767A_X333_HANDOVER.md`.
10. STATUS has a section per step, plus PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN and FOR TUESDAY. **The LAST LINE is exactly one of:** `READY B2767A-X333: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2767A-X333: next <step> | done <steps>`.

## HEAVY
Use ONE OXPd heavy slot, only through `<lane>/gate/heavy.py`, as X316's kit line 145 does. Every restore carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`; a restore error other than NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and of class 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`) are RECORDED, not a STOP. Every hosted red is a STOP.

## PARTITION (by program: `s471/d2767/disjoint2767.py` over main's tree)
- X333 against X334 (kit B2767B, sign-in options): 0 shared files.
- X333 against X335 (kit B2767C, tests of 398 and 399): 0 shared files.
- X333 against X332 (kit B2758B, the M577 and the test server, no repository write): 0 shared files.
- Control: planting X334's `EntraOptions.cs` into X333 raises its overlap to 1.
- X334 and X335 build in their own clones. Two heavy slots means X335 waits for a free one.

## STANDING LINES AND HOLDS
No message to any human. Never skip a failure. Never delete (MOVE to quarantine). Every count carries a control. No B-number, seat id or name goes in repository text. Write STATUS via a temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. Who else can call this with a value they choose: the person's session only. The outcome is keyed by the session's own id (from the landed `LiveSessionAsync`), never by a value in the request. If a step needs one: STOP.

## FOR RECORDS / FOR TUESDAY
324 stays open. G1 checks: BASE..head whole; a skipped check; can another session read or drop an outcome; does the page show a token or secret; a landed cell weakened (P05 is changed by design).

## Questions with defaults (none STOP-class)
- Q-1: paths `/panel/<app>/scan-result`.
- Q-2: Done is a POST with the key; (b) a plain link, with the outcome dropped at the next start.
- Q-3: the printer's answer is unchanged.
- Q-4: the causes of DESIGN 5.
- Q-5: push when green, if nothing else blocks.

## Stamp
- (S1) STAMP: STAMPED 22:59 by Tuesday s472; read whole: this kit (Read tool, 102 lines) and the B2767 drafter report. Source lines printed by Tuesday at BASE by GET (each matches its sentence): `PanelRoutes.cs:356` (OneDrive caller), `:368` StartScanAsync signature, `:424` the 303, `:692` EndSession; `SharePointRoutes.cs:438` and `TeamsRoutes.cs:260` (callers); `ScanRoutes.cs:53` ReceiveAsync, `:117` UploadAsync, `:122` the 502; `UploadResultPage.cs:26` the TooManyEntries throw; `ServerHost.cs:202` phone entry, `:235` CommonRoutes.Map, `:240` the receiver; `CommonRoutes.cs:55` InfoAsync. Who-decided grep (product owner/ruling/ruled/Kam/decided/agreed): 0 hits (control 'Tuesday' 9). SECURITY SURFACE (stamp rule 15): the new GET/POST route takes a session and the form key; who can choose a value: the person's own session only. The outcome is keyed by the session id from LiveSessionAsync, never by a request value; G1 must try another session's GET and POST. Outside the frame (rule 11): a GET with no outcome, an outcome of another app, a second scan started while one waits: each is covered by DESIGN 3/7 and Step 3's cells. Guard counts in Step 8 (48/49) are PREDICTED unchanged: a hosted guard count that differs while its line reads clean is a STOPPED: NEEDS TUESDAY question, never a re-run.
- (S2) BASE: BASE 3db58c9373fb271efa0d5e91b60f7a2de907354d (origin main by gh api GET at the stamp); its push run 47803146391: total 5552, skipped linux 4 / windows 21, rules 1148, unit 162, floor 162, guards 48/46/49/47 (RELAYED from the drafter's GET, not re-read); open PRs 0; matching-refs heads/b2767 0 (control heads/b27 18).
- (S3) PANES: OXPd panes allowed beside you: `Datasec/OXPd2-X334` (kit B2767B, sign-in options in src/Datasec.Suite.Identity.Entra, 0 shared files, holds the other heavy slot; launched after you) and, later, `Datasec/OXPd2-X335` (kit B2767C, 0 shared files, only when a slot frees). `Datasec/MPS-R438` is another project, not a bar. heavy-slots reads 2; no OXPd lock folder present at the stamp. A landing on main by X334 or X335 touches none of your owned paths: re-derive the hosted totals by GET on the new main, rebase your one commit onto it (no force on main; your branch push is by sha), and record it in DEVIATIONS; a landing on an owned path stays a STOP.
- (S4) Q-ANSWERS: Q-1 YES /panel/<app>/scan-result (default). Q-2 YES Done is a POST with the form key (default: a link never changes state). Q-3 YES the printer's answer unchanged. Q-4 YES the causes of DESIGN 5. Q-5 YES push when green. All five are the kit's defaults, approved by Tuesday s472 (not the product owner).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 -- `<project>/CLAUDE.md:7` and routing row C2 (`model-routing.md:92`) -- level opus -- no port used. Weekly gauge at the stamp 7d:72% (statusline).
- (S6) TOOLS-SHA: hashed by Tuesday at the stamp (7 files in `<src>`): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x333.txt 6c36fd292f0377896e4cd2e112d960ced6c362b660596b4f2775300b14d53d18; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; owned_x333.txt d89d28f542d48dfa2e6c5b8fd0f597f99cf7f9f41ae3b7c0caddf79a4aaddc7f; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea.
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop no later than 05:30 AEDT Tue 2026-12-08): latest start 00:30 AEDT 2026-12-08; push by 04:00; READY by 05:00; hard stop 05:30 AEDT Tue 2026-12-08.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X333 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2767A_SEAT-X333_oxpd2-cp2-scan-result-page.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: DONE
