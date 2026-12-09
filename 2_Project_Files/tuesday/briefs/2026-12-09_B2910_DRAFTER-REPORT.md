# B2910 DRAFTER REPORT: kit L3, panel screen time-outs (BACKLOG 383), letter B2910A, seat X402

Drafter B2910 for Tuesday s513, Wed 2026-12-09, Datasec / OXPd_2 only. Two files written: the kit `2026-12-09_B2910A_SEAT-X402_oxpd1-panel-timeouts.md` (11362 B, 67 lines, 0 non-ASCII bytes by python, last line `READ-WHOLE-BY-TUESDAY: ____`, Stamp slots `____`; measured 16:05:13) and this report. Over the 6-10 KB target by 1.4 KB (X398's kit was 13.2 KB); cut further only by dropping source lines. Nothing was compiled, run, pushed, stamped or launched; nothing under `!CODING` written; no git write verb; the printer was not touched; nobody messaged.

## HEADLINE
- **The kit is one value and its cells.** `PanelSessions.IdleTimeout` 330 s -> 3 min (`PS:30`), plus one amended cell (`ScanResultRoutesCellTests` CR10, whose 4 min steps outlive 180 s) and a new cell file (T01-T04, 5 cases). OWNED narrowed from the commission's proposal to 3 paths. `src/Datasec.Suite.Panel/States/**`, `PanelShell`, `PanelFrame` and `PanelProfile` are not needed. Q5 (outcome screens wait) already holds at BASE: no panel page or script has a timer. A page-side timer cannot go in the proposed paths, because the script lives in `PanelAssets.cs` and `http-equiv` is refused by the seven `PageScan` copies (`tests/Datasec.Suite.Panel.Tests/PageScan.cs:22-25`). That is Q4, default not built.
- **The printer's own time-out was 60 s** (range 10-300) in the M577's EWS Display Settings saved on 2026-11-24 14:37 (`<project>/.tools/b2044/ews/m1/m09__hp_device_DisplaySettings_Index.html`, `id="InactivityTimeout" value="60"`). MEASURED from that saved file; today's value is UNMEASURED. If it still holds, the screen goes home at 60 s, before the host's 180 s. This is the likely cause of his C-323 complaint, and no host change fixes it. Step 1b re-reads it read-only (Q1). Tuesday should expect a LIMIT to card: raising the device setting is his call, or a page-hold lane (`OXPd.resetUIInactivityTimer`, used today only by the Hub's phone wait, `PhoneSignInPage.cs:173-174`; UNMEASURED on the M577).
- **The design figure was 300 s.** `SV/Oxpd1/AgentHandlers.cs:82-85` says the device's time-out is "300 seconds ... until a page has reported one", and `SV/README.md:222,848` says the same. The 60 s capture contradicts that figure.

## SCREEN LIFETIME: EVERY PLACE IT IS DECIDED AT 23369c11 (15 = 14 in code + the device setting)
Found by program: `git grep -n -E '<14 patterns>'` over `src/Datasec.Suite.{Server,Panel,Jobs,Sessions}` in the X398 seat clone at 23369c11. Per-file counts: ScanTypes 1, PhoneSignInPage 5, AgentHandlers 2, PanelPhoneSignIn 1, PanelSignIn 2, PanelSessionEnder 1, PanelSessions 3, ScanRoutes 1, TokenBroker 6. Control: `-w PanelSessions` in `PanelRoutes.cs` = 19.
1. `SV/Panel/PanelSessions.cs:30` IdleTimeout 330 s (the panel session). **Changed by the kit.**
2. `PanelSessions.cs:99` `Find` renews `LastUse`, so a press resets the timer (`Count` :47-57 and `IsLive` :115-123 do not renew).
3. `PanelSessions.cs:133` the sweep drops a session at `>=`.
4. `SV/Panel/PanelRoutes.cs:696` every app page renews the broker (`GetTokenAsync`). A broker refusal ends the panel session (:700).
5. `src/Datasec.Suite.Sessions/TokenBroker.cs:654` `IdlePassed`: the broker's own idle deadline.
6. `SV/Oxpd1/PanelSignIn.cs:382`: the broker idle for the sign-in on app open = constant 1. It follows the change with no edit.
7. `SV/Oxpd1/PanelPhoneSignIn.cs:481`: the same for the phone sign-in. It is also at :617 on X398's head 4fdae5bd.
8. `SV/Oxpd1/AgentHandlers.cs:85,137`: 330 s for the printer's own sign-in. Not changed (Q2).
9. `SV/Panel/ScanRoutes.cs:517`: an open scan is forgotten once its session is not live (window `src/Datasec.Suite.Jobs/ScanTypes.cs:12`, 30 min). It is bound to constant 1 (Q3).
10. `PanelRoutes.cs:608-614` with `SV/Panel/PanelSessionEnder.cs:59`: HP's EndUserSession is called on the sign-out POST only, never on idle.
11. `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs:173-174`: `OXPd.resetUIInactivityTimer()` holds the device's timer during the phone wait.
12. `PhoneSignInPage.cs:198` ReturnLine: an ended phone page returns to the prompt after 10 s (Q6). `:200` RefreshMeta refreshes after 5 s.
13. `PhoneSignInPage.cs:137` WaitLife 5 min (with PollMargin :143 and the setTimeout poll :181).
14. `SV/Oxpd1/PanelSignIn.cs:217` ContinuePage: a 0 s refresh to `/panel/apps` after sign-in.
15. The M577's own Inactivity Timeout (EWS Display Settings). The host writes it nowhere: the adapter's UIConfiguration calls are buttons and EndUserSession only (`Oxpd1Writer.cs:113-114`, `Oxpd1Session.cs:38`).
No timer in the panel's own pages: `http-equiv` in ErrorPage/PanelFrame/PanelShell/StatePage = 0 each, with the control at `PhoneSignInPage.cs` hits above. `PanelAssets.cs:16-30` has no `setTimeout`.

## OVERLAP BY PROGRAM (fnmatch over owned and STOP lists; script in my scratchpad `/private/tmp/claude-501/s/840439208448/scratchpad/b2910/overlap.py`)
- `B2910: X398 0; X399 0; X400 0; R443 0; B2909 0; COMMISSION-FORBIDDEN 0`
- `CONTROL B2910+planted src/Datasec.Suite.Server/README.md: X398 1; X399 1; X400 0; R443 0; B2909 0; COMMISSION-FORBIDDEN 1` (the control fired).
- Inputs: X398 kit :33 and its live head 4fdae5bd (GET compare: 6 files, all under its owned list); X399 kit :31; X400 kit :24; R443 records only; B2909's kit :34 (contracts/oxpd1, two READMEs; it names X402 disjoint too).
- **Value coupling, not path:** X398/X399's `PanelSignIn.cs` and `PanelPhoneSignIn.cs` read `PanelSessions.IdleTimeout`, so their broker idle becomes 180 s. X398's new cells advance only `PhoneLink.LinkLife` before any session (`PhoneLinkRouteCellTests.cs:117` at 4fdae5bd), so no red is DERIVED. Not run.

## SIDECAR
- FOUND: every kit citation read by `cat -n`/`awk NR`/`/usr/bin/grep -n` over blobs fetched by `gh api git/blobs` at 23369c11 into my scratchpad (`m/`). Main re-GET at 15:51:41: `23369c110b648b4bf2f86bbfc705066863edc576`, unchanged from the commission. OLD-text counts at BASE (`grep -c -F`): `step < 8` 1, `FromMinutes(4));` 1 (absent `FromSeconds(170)` 0), A2 1, `>= IdleTimeout` 1, `FromSeconds(330)` in PS 1, PanelFrame `</head>` 1. sha256 at BASE: PS `8c54858ee4bbd57d6572c9977ff37cc1d98e19ce3ecae049ca85871313008309`, SR `87275ecbbc6b0d3b48594decd5f3d8694e1a638c934157bb967665dc13eb2ace`. Probes: `matching-refs/heads/b2910a` 0, control `heads/b2836` 4; no open PR; no `.tools/b2910a*`; `x402` names in `<briefs>` 0 (control `x398` 2). Tools sha256 at 16:03 are equal to X398's S6.
- TESTED: nothing compiled or run. The red lists, the +5 count and CR10's being the only existing red are DERIVED. The census of other cells relies on `Advance(` values over 180 s and on uses of the constant (ScanResultRoutes:294, PanelPhoneSignIn:195-201,538,795 are links, not sessions; PanelCell:182,658 and SignInAgainPage:171 at 331 s; Tidy/End use the constant). Advances that add up across several presses are covered only by the seat's Step 2 "other red: STOP".
- NOT TESTED: whether mOutcomeReturn (a refresh in PanelFrame's head) reddens any Server cell outside T02. The DERIVED reason it should not: Server cells compare ErrorPage bytes made by the same code, and `http-equiv` assertions occur only in `PanelPhoneSignInCellTests.cs`, which covers Hub pages. A DIFFER there is a STOP question. Also not tested: mNoPressReset reddening anything beyond T03 and CR10. And today's device value.
- HOW: `gh api` with the commission's `GH_CONFIG_DIR` (I opened no file under 4_Credentials or 3_Access_Keys myself). `git grep`/`cat-file` `--no-optional-locks` in `<project>/.tools/b2891a-x398/clone`. Records (BACKLOG 383/384, C-323..C-327, history.md:96-113), B2704 Q4/Q5, the b2044 EWS capture and `ews_admin.py` were read from disk, read-only.

## PRIOR WORK (for the kit's Step 1)
- PS was landed by 8 commits, 7c4dede5 (2026-11-30, 330 s since then) to 2bc821b2. SR: 76bc5667, 892c977a. No branch named b2910a. The b2820/x358 QR page time-out branch was superseded (X395 S1); it is Hub-only.
- history.md:96-103 recorded C-326 and the note under 383, with "no design text ... or code for owed items ... 383". The note under BACKLOG 383 says "nothing is built".

## LAUNCH LINE
Seat X402, kit B2910A, launch name `Datasec/OXPd2-X402`, lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2910a-x402`, branch `b2910a/x402-panel-timeouts`, level opus (claude-opus-5-5). Launch after Tuesday stamps S1-S7. The seat may share the one heavy slot with X398/X399/X401.

## OPEN QUESTIONS (defaults; Tuesday answers at S4)
- Q1: the printer's own time-out. (a) Step 1b reads it read-only by EWS GET; a value under 180 s is a LIMIT to card. Pre-read 60 s.
- Q2: AgentHandlers 330 s. (a) Unchanged, FOR RECORDS. With the printer's own sign-in, re-pressing the app button within the broker's 330 s reopens a panel session without a new sign-in.
- Q3: (a) Accept: an open scan whose upload has not begun 180 s after the last press is lost, a LIMIT.
- Q4: (a) No page timer and no warning screen.
- Q5: (a) `SV/README.md` is not edited. Lines 280, 318, 331 and 845-848 say 330 s and go stale. For the first README lane after X399.
- Q6: (a) The Hub's 10 s ended-page return stays out.
- Q7: (a) A mutant compile error is a STOP question.
- Suggested S2: total 5960 and rules 1173 at 23369c11 (5986 / 1175 if X398 lands first). PREDICTED.

DRAFTER B2910: DONE
