From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X453 (kit B3030A, Lane R): BACKLOG 488.** One commit, gate **G1**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3030 at 244ec064)
`SH` = `src/Datasec.Suite.Panel/PanelShell.cs`, `PR` = `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`, `SFT` = `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs`, `CRT` = `tests/Datasec.Suite.Server.Tests/CommonRoutesCellTests.cs`; READ ONLY: `LP` = `src/Datasec.Suite.Panel/LauncherPage.cs`, `PS` = `src/Datasec.Suite.Panel/PanelStyle.cs`, `PSS` = `src/Datasec.Suite.Server/Panel/PanelSessions.cs`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`.
- **488** `SH:71` (`Rail(`, `SH:61-85`) takes `LP.Target(app)` (`LP:151-158`): all but Universal Print link, whatever the session holds. Switched-off apps live only in the Server: `PSS:391-401` (`IsOff`), set on a root-list 403 (`PR:235`), read by the launcher (`PR:160-166`) and each app gate (`PR:194-198`, 403). Panel internals are tests-only; each rail page is written by `PR:912` (`WriteAsync`) after `PR:731-752` (`LiveSessionAsync`). So ONE Server path, `PR`; none of X449's four.

## RULES (CLOSED; else a STOP question)
1. `SH:71` becomes T2; T1 a new line after `SH:59`.
2. **PanelRail**, public static class in `SH` after `ShellPlaces`, a blank line before: summary T3, T4; `[ThreadStatic] private static IReadOnlySet<PanelApp>? off;`; `public static RenderedPage Render(IReadOnlySet<PanelApp> appsOff, Func<RenderedPage> render)`: `ThrowIfNull` both; `outer = off`; `off = appsOff`; `try { return render(); } finally { off = outer; }`; `internal static bool IsOff(PanelApp app) => off is not null && off.Contains(app);`; one-line summaries; nothing else.
3. **Server** (BASE line numbers). After `PR:61` a blank line, T5, T6. T7 before `PR:751` (`return session;`). `PR:912` becomes T8-T10. Nothing else in `PR` (launcher unchanged).
The mark is BASE's `rl-b rl-x` span (`SH:74`): classes `rl-b rl-x rl-on-app lt-i lt-<icon> rl-t`, all in `PS` (`:442`, `:485-489`), unchanged; PB06, PB11 (`PBT:235-256`, `:368`) render unscoped.
```
T1     /// An app <see cref="PanelRail"/> names off for the page is a mark that is not a link, as Universal Print is.
T2             string? target = PanelRail.IsOff(app) ? null : LauncherPage.Target(app);
T3 /// The apps switched off for one page's render: the rail draws each as a mark that is not a link. The host names a
T4 /// session's switched-off apps; any other caller may name any apps, and the only effect is fewer links on that rail.
T5     /// <summary>The key of the request's live panel session, kept for the rail of the page written for it.</summary>
T6     private static readonly object LiveSessionItem = new();
T7         context.Items[LiveSessionItem] = session;
T8             page = context.Items.TryGetValue(LiveSessionItem, out object? held) && held is PanelSession live
T9                 ? PanelRail.Render(Enum.GetValues<PanelApp>().Where(live.IsOff).ToHashSet(), render)
T10                 : render();
M1 Panel: the rail marks an app switched off for the session and links it no longer
M2 The rail linked apps switched off for the session (the host answers them 403
M3 NotAllowed). The host keeps the live session on the request and renders each
M4 page in PanelRail.Render with its switched-off apps; the rail draws each as the
M5 rl-x mark, not a link. Cells F11 and CI14. Backlog 488.
```
T1-T10: the text after the label and ONE space is the line, leading spaces included.

## CELLS AND PREDICTION
**F11** (`SFT`, `[Fact]` after F10) `F11_the_rail_draws_an_app_off_for_the_page_as_a_mark_not_a_link`: `PanelRail.Render(new HashSet<PanelApp> { PanelApp.Teams }, () => Page(PanelProfile.Standard))` holds `<span class="rl-b rl-x"><span class="lt-i lt-tm"></span><span class="rl-t">Teams</span></span>` (SPAN) once, `href="/panel/teams/joined"` 0, the other three app links once, `class="rl-b` 7; after it, and after an `InvalidOperationException` thrown inside, `Page(Standard)` links Teams (control); a null argument throws `ArgumentNullException`.
**CI14** (`CRT`, `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` after CI13) `CI14_the_rail_marks_an_app_off_for_the_session_and_does_not_link_it`: `PanelAppRouteCellTests.StartAsync(new AppGraph(), Standard)`, open; GET `/panel/onedrive/guide` 200 holds `<a class="rl-b" href="/panel/teams/joined">` (control); `SwitchOff(PanelApp.Teams)`; again 200: SPAN once, `href="/panel/teams/joined"` 0; `/panel/teams/guide` 403 NotAllowed; graph Total 0.
Red-first (cells + Rules 2-3, `SH:71` as BASE): **red = F11, CI14 only**.
Mutants (run, undone, `git diff --quiet`); census of `tests/`: `rl-x` on 6 lines (`SFT:64`, `ShellPlacesTests.cs:28,51`, `StatePageTests.cs:39`, `PBT:405`, `TeamsPlacesTests.cs:18`), unscoped; `rl-b` in Server.Tests: 0 files (control Panel.Tests 4); no Server cell compares a rail page with an app off (L11, G02, G03, CI04).
- **mRailRead** T2 back to BASE's line: reds **F11, CI14** exactly.
- **mKeep** T7 deleted: red **CI14** only.
- **mLeak** the `finally`'s `off = outer;` becomes `off = appsOff;`, filter `~ShellFrameTests`: **PREDICTED-MINIMUM F11**; extra reds of later rail renders on that thread (F03) are expected, not a STOP: print them.
Any other red: STOP q. Panel.Tests **+1**, Server.Tests **+1**, whole **T+2** (PREDICTED, unmeasured); tracked files +0 (4 `M`, 0 `A`): RULES = S2's.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3030a-x453`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3030a/x453-oxpd-panel-rail-switched-off-apps` (push only it); launch name `Datasec/OXPd2-X453`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x453.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `SH`, `PR`, `SFT`, `CRT`. **Any other (`LP`, `PS`, `PSS`, `PBT`, a README, `PanelPhone*`/`PhoneLink*`): STOP.**
**PARTITION** (breach = STOP), both sides: this seat owns the 4 above; **X449's PR** owns `StoreCertificate.cs`, `ScanRoutes.cs`, Server `README.md`, `CompositionCellTests.cs`; **records seats** `BACKLOG.md`, `CLARIFICATIONS.md`. 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3030a` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x453` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not SH `6931839f7d`, PR `c1e034d10e`, SFT `8e9e1e47e6`, CRT `d4a7a75468` (a moved READ ONLY file is no refuse: re-print its WHY lines and the census).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3030A_X453_STATUS.md`: `PROGRESS B3030A-X453: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x453.txt` (M1, a blank line, M2-M5, each without its label; sha256 `df848eebf8d4c8fb`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's lines (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); totals of Panel.Tests and Server.Tests; 0: STOP.
2. **Tests first.** F11, CI14, Rules 2-3; compile (error: STOP q); red as predicted, else STOP. Cell runs may filter by class.
3. **Rule 1.** 0 warnings; Failed 0; Totals = Step 1's + 1, + 1; then mRailRead, mKeep, mLeak, reds as predicted.
4. **Chain:** `git add` the 4; OWNED PATHS by program (plant `LP`: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X453_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+2> --hardened-scan` plus `--rules --skipped-linux --skipped-windows --unit --floor --guard-linux --guard-windows`, each S2's value. **Main moved**: rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 2, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3030A_X453_HANDOVER.md`, last line `HANDOVER B3030A-X453: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutant reds, NOT RUN (device, browser); FOR RECORDS at `<sha40>`: 488 met in markup (render unmeasured). **LAST LINE:** `READY B3030A-X453: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. `awk` ranges at BASE (42518 B with CLAUDE.md): `SH` 1-140, `PR` 55-62, 724-752, 893-915, `SFT` 1-22, 55-70, 205-230, `CRT` 1-36, 88-110, 244-272, 345-403, `LP` 139-158, `PSS` 390-410, `PBT` 230-256, 360-410. HEAVY: `heavy.py` queues, never a STOP; whole run last. No device, tenant, Azure, HP or human message; quarantine, never delete; no seat id in repo or history.md.

## Questions with defaults
Q1 unpredicted red: (a) STOP q; (b) go on. Q2 a cell unwritable: (a) STOP q; (b) drop it. Q3 a warning on the `[ThreadStatic]` field: (a) STOP q naming it; (b) suppress.

## Stamp
- (S1) STAMP: Tuesday s543 at 07:34. Kit read whole with the Read tool (76 lines, 10235 B). Source lines printed by Tuesday at 244ec064 in the drafter's scratch clone for every WHY sentence: SH:57-86 (Rail, :71 target, :74 rl-x span), LP:150-158 (Target, UP null), PSS:391-410 (IsOff/SwitchOff, internal, locked), PR:59-62, :158-167 (launcher), :193-199 (403 NotAllowed gate), :233-236 (SwitchOff on refusal), :731-752 (LiveSessionAsync, return session at :751), :903-916 (WriteAsync, render() synchronous at :912). Checked: Directory.Build.props:5 ImplicitUsings enable (Linq for T9); PanelAppRouteCellTests.StartAsync(AppGraph, PanelProfile, ...) internal static at :631, already called from CRT:77; the CI14 SwitchOff shape exists at CRT:166 (rig.Sessions.Find(cookie)!.SwitchOff); CommonPaths.cs:15/:27 hold /panel/onedrive/guide and /panel/teams/guide. Who-decided words in the kit: 0 (grep Kam|ruling|product owner|decided). Mutants read against the Rules: mRailRead (T2 back) reds F11 and CI14; mKeep (T7 gone, no session on the request, render unscoped) reds CI14 only; mLeak PREDICTED-MINIMUM F11 as written, extra reds printed, not a STOP. Frozen texts words.py and seat-id regex: drafter-run (report lines 26-30), relayed.
- (S2) BASE (main sha40; hosted Total T; guard counts; skipped; unit/floor; rules count): main 244ec064bad2632746f70645023d2b939e1177c8 (GET by Tuesday 07:20:50); hosted3 PASS on 244ec064 (s542 read): Total T 6282, guards linux 48 windows 49, skipped linux 4 windows 21, unit 166 floor 166, rules 1217. BASE blobs SH 6931839f7d, PR c1e034d10e, SFT 8e9e1e47e6, CRT d4a7a75468 (rev-parse by Tuesday). MOVED MAIN EXPECTED: PR 297 (X449: StoreCertificate.cs, ScanRoutes.cs, Server README.md, CompositionCellTests.cs; disjoint from the 4 owned paths) may land before or during this seat. If main is PR 297's merge, its hosted Total is 6283 (fba2c5a7's hosted run, both legs) and rules 1217, unit 166 floor 166: then --total 6285; rebase only if the seat's branch is cut before it lands (the kit's moved-main clause).
- (S3) PANES AND SLOT: At the stamp only %0 (Tuesday) is a seat pane; the heavy slot is FREE (X449's pane %2218 closed by pane_close rc 0; its PR 297 runs only hosted checks). No other OXPd2 seat is live; a records seat may launch beside this one later (BACKLOG.md, CLARIFICATIONS.md only), which is not a STOP.
- (S4) Q-ANSWERS: Drafter report Q1 (a) ambient PanelRail.Render scope + HttpContext.Items, 2 src files; Q2 (a) Mailflow at Compact not marked on the rail (the rail is display:none at Compact, PS:477); Q3 (a) 497, 485, 486 stay out; Q4 (a) kit size accepted. Kit Q1 (a) STOP q; Q2 (a) STOP q; Q3 (a) STOP q naming the warning. All Tuesday's.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json level opus) -- build seat, product code + cells, routing table Opus row -- P1 OXPd -- 7d gauge 63% at boot.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (shasum -a 256 by Tuesday at the stamp).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start at launch; push by launch + 90 min; READY by launch + 120 min; hard stop launch + 150 min (write HANDOVER and stop).

READ-WHOLE-BY-TUESDAY: DONE
