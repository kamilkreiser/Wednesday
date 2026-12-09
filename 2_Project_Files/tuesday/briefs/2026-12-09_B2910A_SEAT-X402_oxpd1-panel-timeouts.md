From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X402 (kit B2910A, lane L3 of plan read B2908): a signed-in panel session left untouched ends after 3 minutes, a press starts the 3 minutes again, outcome pages keep no return timer (BACKLOG 383). Tests first.** One commit, model `claude-opus-5-5`, level opus. **Frozen: the anchors only. The drafter ran nothing: a failure traceable to this kit's wording is a STOP question.**

## WHY (MEASURED at main 23369c11 by GET; `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`, `PS` = `SV/Panel/PanelSessions.cs`, `SR` = `ST/ScanResultRoutesCellTests.cs`, `TC` = `ST/PanelScreenTimeoutCellTests.cs`)
- Who decided (RELAYED, `<project>/1_Project_Definition/CLARIFICATIONS.md` C-326, board 2026-12-06 10:21:20, "q4 -b, q5 - a"): Q4 b "3 minutes." untouched, then signed out; Q5 a "Yes: they stay until pressed. A signed-in user is still signed out at the Q4 limit." Outcome screens: release result, scan upload result, error screens (`tuesday/briefs/2026-12-06_B2704_OXPD-B2-QUESTIONS.md:90`). Ask C-323; owed `<project>/BACKLOG.md:3021`. Lane: Tuesday's (B2908 L3).
- Today: `PS:30` `IdleTimeout` 330 s; `PS:99` each `Find` sets `LastUse` (a press resets); `PS:133` sweep drops at `>=`. `SV/Oxpd1/PanelSignIn.cs:382`, `SV/Oxpd1/PanelPhoneSignIn.cs:481` give the broker `PanelSessions.IdleTimeout` (they follow, unedited); `SV/Panel/PanelRoutes.cs:696` every app page renews the broker.
- No panel page or script holds a timer (`http-equiv` 0 in `src/Datasec.Suite.Panel` outside `Hub/`; `PanelAssets.cs:16-30` only disables buttons): Q5 holds at BASE; T02 pins it.
- **Out (Tuesday's call):** 384, the entry page ("down the line", C-322; C-325's start-on-open covers the near term). The printer's OWN time-out: Q1.

## RULES (CLOSED; else a STOP question)
1. `PS:29-30` become exactly: `    /// <summary>The idle time after which a session is dropped: three minutes with no request (the product owner's answer of 2026-12-06, C-326 Q4); the panel's own sign-ins give the broker the same idle time.</summary>` and (A1) `    internal static readonly TimeSpan IdleTimeout = TimeSpan.FromMinutes(3);`.
2. Unchanged, anchored, each once: (A2) `            entry.LastUse = _time.GetTimestamp();` (`PS:99`); (A3) `>= IdleTimeout` (`PS:133`); (A4) `        b.Append("</head>\n");` (`src/Datasec.Suite.Panel/PanelFrame.cs:54`).
3. `SR` CR10 "window" row: `            for (int step = 0; step < 8; step++)` -> `            for (int step = 0; step < 11; step++)`; `                rig.Clock.Advance(TimeSpan.FromMinutes(4));` -> `                rig.Clock.Advance(TimeSpan.FromSeconds(170));` (checks 0..1700 s inside the 30 min window, `src/Datasec.Suite.Jobs/ScanTypes.cs:12`; final read 1870 s past it, `SV/Panel/ScanRoutes.cs:517`). DERIVED: 4 min steps outlive 180 s; CR10 is the one existing red.
4. Nothing else: no page, script, Hub, README, `SV/Oxpd1/**`, warning screen, device setting.
5. `/usr/bin/grep -c 'FromSeconds(330)'` on `PS` = 0 (BASE 1; control `SV/Oxpd1/AgentHandlers.cs`: 1).

## CENSUS (new `TC`, class `PanelScreenTimeoutCellTests`, namespace and `PanelRig` as `ST/PanelTidyCellTests.cs:1-30`)
- **T01** Theory `2:59`, `3:00`: `OpenAsync`; +179 s / +180 s; GET `PanelPaths.Apps`: 200 / 403 body `ErrorPage.Render(PanelError.SignInAgain, null).Html`; `rig.Sessions.Count` 1 / 0.
- **T02** `OpenAsync`; GET `PanelPaths.OneDriveBrowse + "?folder=SYNTHETICnohandle0001"`: 404, body `ErrorPage.Render(PanelError.NotFound, null).Html` (as `ST/PanelCellTests.cs:279-281`), `http-equiv` 0, `<script` 1; GET `PanelPaths.Script` (no cookie): `setTimeout`, `setInterval`, `location` 0 each; +179 s `Count` 1 (`Count` never renews, `PS:47-57`); +1 s `Count` 0; GET Apps 403 SignInAgain.
- **T03** `OpenAsync`; +170 s GET Apps 200; +170 s GET Apps 200; +179 s `Count` 1; +1 s GET Apps 403.
- **T04** `Assert.Equal(TimeSpan.FromSeconds(180), PanelSessions.IdleTimeout)`.
- AMEND CR10 (Rule 3). KEEP the rest: `PanelTidyCellTests.cs:30,144`, `PanelEndCellTests.cs:94` use the constant; `PanelCellTests.cs:182,658`, `SignInAgainPageCellTests.cs:171` advance 331 s. PREDICTED +5 cases.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b2910a-x402`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py`, `words.py`); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `X395K` = `<briefs>/2026-12-09_B2887A_SEAT-X395_oxpd2-phone-entry-link-v2.md`. Branch `b2910a/x402-panel-timeouts`, push only it. Launch name `Datasec/OXPd2-X402`. Never `cd`.
**OWNED PATHS:** `git diff --name-status --no-renames <BASE>` = exactly `M SV/Panel/PanelSessions.cs`, `M ST/ScanResultRoutesCellTests.cs`, `A ST/PanelScreenTimeoutCellTests.cs` (`<lane>/gate/owned_x402.txt`). **Any other edit (`src/Datasec.Suite.Panel/**`, `SV/Oxpd1/**`, `SV/README.md` included): STOP.** Disjoint by path from X398, X399, X400, R443, X401 (drafter's program, planted control fired); X398/X399 READ the constant (value-coupled only).

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b2910a` by GET not 0 (control `heads/b2836`: 4); `<project>/.tools/dotnet/dotnet --version` not 10.0.404; a pane S3 does not allow; an `x402` name in `<briefs>`; `git show <BASE>:<path> | shasum -a 256` not `8c54858e...` (`PS`) or `87275ecb...` (`SR`).

## THE WORK
0. FIRST line of `<briefs>/2026-12-09_B2910A_X402_STATUS.md`: `PROGRESS B2910A-X402: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date` in that command).
1. **Setup** as `X395K` Step 1 (names x402; subject `Panel: a signed-in panel session left untouched ends after three minutes`; body: rule, cells, Step 1b's LIMIT if any). PRIOR WORK as there (landed: `PS` 8 commits 7c4dede5..2bc821b2, 330 s since 7c4dede5; `SR` 76bc5667, 892c977a). `git grep -n PanelScreenTimeout -- ST` empty (control `-w PanelTidyCellTests`: 1 file). Re-print WHY by `grep -n`. BASE heavy: locked restore, build, `ST` whole; Total (0: STOP).
1b. **DEVICE READ (Q1 a), read-only.** Own tool in `<lane>/gate/` (shape: `<project>/.tools/b2044/gate/ews_admin.py`, READ-ONLY): GET `https://npi5a4e46.local/hp/device/DisplaySettings/Index` (host RELAYED `ews_admin.py:31`); only if it asks a sign-in, ONE EWS sign-in with `OXPD_M577_ADMIN_USER`/`OXPD_M577_ADMIN_PASSWORD` read BY NAME in-process from `/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.env` (never shown, saved, on argv or in env), ONE GET, sign out. Parse `id="InactivityTimeout"`'s value. **No POST to a `Save` path, no setting, no OXPd call.** Print `DEVICE INACTIVITY: <n> s` or `NOT MEASURED: <reason>` (not a STOP). Drafter's PRE-READ (saved file, may be stale): **60 s**, range 10-300 (`<project>/.tools/b2044/ews/m1/m09__hp_device_DisplaySettings_Index.html`, 2026-11-24 14:37). `<n>` < 180: FOR RECORDS `LIMIT: the M577 returns home at <n> s untouched, before the host's 180 s; a page holding the screen past it is UNMEASURED`.
2. **Tests first** (product untouched): `TC` + Rule 3; build 0 errors; `ST` whole red exactly T01 (`3:00`), T02, T03, T04. Other red: STOP.
3. **Rules 1-5.** `0 Warning(s)`; `ST` whole Failed 0; Total = Step 1's + 5 (else STOP question).
4. **Mutants** (`<lane>/scratch/mutants_x402.json`, sha256 in STATUS first; suite `server`: project `ST/Datasec.Suite.Server.Tests.csproj`, exe `ST/bin/Release/net10.0/Datasec.Suite.Server.Tests`, prefix `src/`, cells `PanelScreenTimeoutCellTests.T01`..`.T04`, `ScanResultRoutesCellTests.CR10`). MATCH = `mutants_c3.py:140`.
   - **mIdleOld** OLD `TimeSpan.FromMinutes(3)` (A1); NEW `TimeSpan.FromSeconds(330)`. Red: T01 T02 T03 T04.
   - **mSweepAfter** OLD A3; NEW `> IdleTimeout`. Red: T01 T02 T03.
   - **mNoPressReset** OLD A2; NEW `            _ = entry;`. Red: T03 CR10.
   - **mOutcomeReturn** `src/Datasec.Suite.Panel/PanelFrame.cs`, OLD A4; NEW `        b.Append("<meta http-equiv=\"refresh\" content=\"30;url=/panel/apps\">\n</head>\n");`. Red: T02.
   ONE `run`, owner `'B2910A seat X402'`: 4 of 4 MATCH, undone equal. Compile error or DIFFER (247-shape included): STOP question.
5. **Chain** as `X395K` Step 5 (`git add` the 3 by name); `repo_rules.py .` = S2's count + 1 (PREDICTED).
6. **CHECKS** as `X395K` Step 6 (plant `SV/README.md`: fires; quarantine); Rule 5.
7. **Commit, push, hosted** as `X395K` Step 7, `--total <S2's total + 5> --rules <Step 5's count>`, other flags as there. Red: STOP, never re-run.
8. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-09_B2910A_X402_HANDOVER.md`, last line `HANDOVER B2910A-X402: next <step> | done <steps>`.
9. STATUS as `X395K` Step 9; FOR RECORDS: Step 1b; `SV/README.md:280,318,331,845-848` still say 330 s (Q5); `SV/Oxpd1/AgentHandlers.cs:82-85` 330 s (Q2); Q3's LIMIT. **LAST LINE:** `READY B2910A-X402: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## SECURITY (into STATUS)
A left session or copied cookie dies 180 s after the last press, not 330 (T01, T03); the printer's own sign-in stays 330 s (Q2).

## READ LIST, HEAVY, HOLDS
At BASE: `<project>/CLAUDE.md`; whole `PS`, `ST/PanelTidyCellTests.cs`; `SR` 1-30, 270-305; `ST/PanelFakes.cs` 392-560; `ST/PanelCellTests.cs` 270-285; `SV/Panel/PanelRoutes.cs` 583-618, 651-705; `SV/Panel/ScanRoutes.cs` 505-525; `X395K` Steps 1, 4-7, 9; `ews_admin.py`.
HOLDS as `X395K` (one heavy slot, 247/204 RECORDED, quarantine, no B-number in the repo, STATUS by `os.replace`, **no history.md entry**); the printer only by Step 1b.

## Questions with defaults
Q1 the printer's own time-out: (a) Step 1b reads it; under 180 s is a LIMIT for Tuesday to card (EWS setting: his call); (b) not read. Q2 `AgentHandlers.cs:85` 330 s (printer's own sign-in, `SV/Oxpd1/**`): (a) unchanged, FOR RECORDS; (b) STOP until owned. Q3 an open scan whose upload has not begun 180 s after the last press is forgotten (`ScanRoutes.cs:517`, was 330): (a) accept, LIMIT; (b) keep such a session live (not built). Q4 a page that signs out at 3:00 or a warning screen (`StateKind.TimeoutWarning`, unserved): (a) not built (needs `PanelAssets.cs` and seven `PageScan` copies, `http-equiv` off the list, `tests/Datasec.Suite.Panel.Tests/PageScan.cs:22-25`; timing unruled); (b) widen. Q5 `SV/README.md` (X398/X399's): (a) not edited, FOR RECORDS; (b) wait for X399. Q6 the Hub's 10 s return of an ended phone page (`PhoneSignInPage.cs:198`), a signed-out page, not a Q5 outcome: (a) out, FOR RECORDS; (b) STOP. Q7 mutant compile error: (a) STOP question.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (and hosted total and rules count): ____ (drafter's PREDICTED at 23369c11: 5955 + 5 = 5960, rules 1172 + 1 = 1173, RELAYED from X398's STATUS Step 7; after an X398 landing 5986 / 1175)
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____ (drafter's at 16:03 equal X398's S6)
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
