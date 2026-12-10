# X453 G1 round 1, reader A (whole lane), commission B3031
Started Fri 11 Dec 2026 08:37:34 AEDT (date); written 08:38:50 AEDT onward (date).

## What I read
- Commission B3031 whole; kit B3030A whole; drafter report B3030 whole; STATUS B3030A-X453 whole; BACKLOG item 488 whole (BACKLOG.md:3914-3921); OXPd_2 CLAUDE.md whole; CLARIFICATIONS C-375, C-376, C-386, C-387, C-388 (4354-4442).
- Clone `.tools/b3030a-x453/clone`: HEAD 4fa8e8fb489ac26111d20b3e6cfd02144c1b1a83 (expected 4fa8e8fb); parent bd3625cf5cfa76ec0d7c990b814aefd0184e37c1 (= main by GET). Read verbs only (`git --no-optional-locks` show/diff/grep/log/rev-parse/cat-file); no build run.
- GET by gh at 08:38: main bd3625cf; branch head 4fa8e8fb; check-runs on 4fa8e8fb: linux, rules, secret-scan, windows, all completed success (4 runs, no others).

## 1. Diff bd3625cf..4fa8e8fb against Rules 1-3, T1-T10, M1-M5
4 files, all M: PanelShell.cs +32 -1, PanelRoutes.cs +7 -1, ShellFrameTests.cs +25, CommonRoutesCellTests.cs +27 (91 added, 2 removed). Matches OWNED PATHS exactly; 0 A.
- Rule 1: T1 at PanelShell.cs:60 (new line after BASE :59, inside Rail's summary); T2 at PanelShell.cs:72 replaces BASE :71. Byte-equal to the kit.
- Rule 2: PanelRail at PanelShell.cs:143-171, after ShellPlaces (ends :141) with one blank line (:142). Summary T3/T4 at :144-145. `[ThreadStatic] private static IReadOnlySet<PanelApp>? off;` :150. Render :153-167: ThrowIfNull both (:155-156), `outer = off` (:157), `off = appsOff` (:158), try return render() / finally off = outer (:159-166). IsOff :170 as written. Three one-line summaries (:149, :152, :169). Nothing else.
- Rule 3: PanelRoutes.cs:62 blank, :63 T5, :64 T6 (after BASE :61); :754 T7 before `return session;` (:755, BASE :751); :916-918 T8-T10 replace BASE `page = render();` (:912). Launcher (:155-172) unchanged. Nothing else in PanelRoutes.
- Commit message: M1, blank, M2-M5 verbatim (git log %B); author and committer kamil.kreiser@datasec.com.au, configured identity.
- No change the kit did not name. No behaviour change beyond the rail's marking: the scope is read only by Rail (PanelShell.cs:72; `PanelRail.IsOff` has no other caller, git grep); every other page written in scope (error pages, launcher, sign-out ask) either has no rail (ErrorPage/PanelFrame, RenderLauncher passes rail null, PanelShell.cs:53) or renders unchanged when no app is off (empty set => IsOff false => BASE bytes). PanelRenderException from render() still propagates to the same catch (PanelRoutes.cs:920) after the finally restores.
- Mark is BASE's `rl-b rl-x` span (PanelShell.cs:75), no class or stylesheet change (PanelStyle.cs untouched).
- Added lines: non-ASCII 0. Some added lines exceed 120 chars (e.g. ShellFrameTests F11 asserts, the Render summary at 123); the rules check passed and existing lines in these files are as long (PanelShell.cs:65). Info only.

## 2. Every new summary or comment true at 4fa8e8fb
- PanelShell.cs:60 (T1) TRUE: Rail writes `rl-b rl-x` span when target is null (:72-76), the same branch Universal Print takes (LauncherPage.Target gives it null).
- PanelShell.cs:144-145 (T3/T4) TRUE: scope is per Render call; the only reader is Rail (:72), so a caller naming any apps changes only links on that render's rail; the host (PanelRoutes.cs:917) names the session's IsOff apps.
- PanelShell.cs:149 TRUE: thread-static, set only inside Render and restored in finally, so null outside any Render on that thread.
- PanelShell.cs:152 TRUE: restores `outer` (the value before the call) in finally (:165), nesting included.
- PanelShell.cs:169 TRUE (:170).
- PanelRoutes.cs:63 (T5) TRUE: set at :754 only after the broker gave the token; read only at :916 in WriteAsync, the writer of every panel page (RenderAsync/ErrorAsync :897-908).
- CommonRoutesCellTests.cs CI14 summary (:368-371) TRUE: body asserts mark 1 and link 0 on the next page, /panel/teams/guide 403 NotAllowed, and the every-app-on control links Teams.
- ShellFrameTests.cs F11 summary (:224-227): "After the render, and after a render that throws, a page links every app again" is LOOSE: no page ever links Universal Print, and the control checks only the Teams link (:242, :244). Minor m1 below.

## 3. Cells F11 and CI14
- F11 (ShellFrameTests.cs:228-247) calls the product: `PanelRail.Render(...)` around `PanelShell.Render` (Page, :250-251). Pins: Teams span once, Teams link 0, other three app links once, `class="rl-b` 7 (Apps + 5 apps + Sign out). Controls: unscoped Page links Teams after the scoped render (:242) and after a throwing render (:243-244); null arguments throw (:245-246).
- CI14 (CommonRoutesCellTests.cs:372-393, asserts :380-392) calls the real host route through PanelAppRouteCellTests.StartAsync and rig.GetAsync of /panel/onedrive/guide; control = same page before SwitchOff links Teams (:379-381); after SwitchOff: span once, link 0; /panel/teams/guide 403 with the NotAllowed page; graph.Total 0.
- Red without what they pin (relayed from STATUS, measured by the seat at both 244ec064 and bd3625cf): red-first F11 only + CI14 only with SH:71 as BASE; mRailRead reds F11 and CI14 exactly; mKeep reds CI14 only; mLeak reds F11 only (SFT:242, the control after the scoped render), no extra red. Reasoned from the code: each is consistent (mKeep leaves Items unset => unscoped render => Teams linked; mLeak leaves Teams set on the thread => :242 sees 0 links).
- Playbook cells PB01-PB12 and every existing rail cell: the diff touches no existing test line (additions only in SFT and CRT; PlaybookStyleTests.cs, ShellPlacesTests, StatePageTests, TeamsPlacesTests unchanged); `PanelRail` occurs in tests only in F11 (git grep), so all Panel cells still render unscoped. Server cells now render inside a scope that is empty unless an app is off, byte-equal to BASE (census in kit: no Server cell compares a rail page with an app off); whole run 6285 failed 0 (relayed) and hosted linux/windows 6285 failed 0 (relayed) agree.

## 4. BACKLOG 488
Its words: "this item stays open until the rail offers no link to an app that is switched off for the session"; Fix shape: "the rail reads the session's apps and draws an app that is switched off as a mark that is not a link, or leaves it out; a cell that pins the rail of a session with one app switched off (no link to it), proved red on the code at 98575609".
- Mark not a link: MET (PanelShell.cs:72-76 via PanelRoutes.cs:916-918, session from :754).
- Cell pinning a session with one app off, no link: MET (CI14; F11 at the Panel level).
- Red on the code at 98575609: the seat proved red at 244ec064 (relayed); PanelShell.cs is byte-identical between 98575609 and bd3625cf (git diff --stat empty, measured by me), so the Panel half of the red stands for 98575609. MET in markup. Render on a printer or browser UNMEASURED. Item 488 can be ticked by a records pass at the landed sha.

## Findings
- Blocker: none.
- Major: none.
- Minor m1: F11 summary, ShellFrameTests.cs:225-226, says a page "links every app again" after the render; Universal Print is never linked and only Teams is checked. Suggested fix (not required for GO): "a page links Teams again". Could be a backlog line.
- Info i1: Mailflow at Compact is not marked on the rail (kit S4 Q2 (a); rail display:none at Compact, PanelStyle.cs:477).
- Info i2: the rail reads the session's IsOff at write time, so an app switched off earlier in the same request is marked; an ended session is never set in Items (LiveSessionAsync returns null before :754 on a broker refusal; sign-out uses SessionOf). Adversarial depth is reader B's.
- Info i3: STATUS notes the kit measures 75 lines / 13364 B vs the stamp's 76 / 10235 B; not a lane defect.

## PR BODY
Panel: the rail marks an app switched off for the session and links it no longer

What changed
- The left rail of the panel pages linked every app the launcher links, including apps switched off for the session; the host answers those 403 NotAllowed. The rail now draws an app switched off for the session as the existing rl-x mark that is not a link, the mark Universal Print already has. No class and no stylesheet change.
- Panel (src/Datasec.Suite.Panel/PanelShell.cs): new public static class PanelRail. PanelRail.Render(appsOff, render) runs one page render with the named apps off on a thread-static set and puts back the previous set in a finally block. Rail reads PanelRail.IsOff before the launcher's target.
- Server (src/Datasec.Suite.Server/Panel/PanelRoutes.cs): LiveSessionAsync keeps the live session on the request (HttpContext.Items, private key) once the broker has given its token; WriteAsync renders the page inside PanelRail.Render with that session's switched-off apps, or unscoped when the request has no live session. The launcher and every app gate are unchanged; a switched-off app is still refused 403 NotAllowed by its own gate.

Cells
- F11 (tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs): a render with Teams named off draws Teams as the rl-x mark, no Teams link, the other three app links once, 7 rail items; after the render and after a render that throws, a page links Teams again; null arguments are refused.
- CI14 (tests/Datasec.Suite.Server.Tests/CommonRoutesCellTests.cs): on the real host route, the OneDrive guide page links Teams with every app on; after Teams is switched off for the session the same page shows the mark once and no Teams link, the Teams guide is 403 NotAllowed, and no Graph call is made.
- Red first: with the rail line as on main, F11 and CI14 were the only reds.
- Mutants, as measured by the build seat (relayed): the rail line put back reds F11 and CI14 exactly; the session not kept on the request reds CI14 only; the scope not restored after a render reds F11 only. Each was undone and the tree checked clean.
- Existing cells unchanged: every playbook cell and every other rail cell still renders without a scope.

Hosted (relayed from the build seat's run on this head, main at the merge of pull request 297)
- linux: total 6285, failed 0, skipped 4; windows: total 6285, failed 0, skipped 21; guards clean (48 and 49 files).
- rules: 166 unit tests, floor 166; repository rules clean over 1217 files. secret-scan: no leaks.
- Local: build 0 warnings; Panel.Tests 201 to 202, Server.Tests 1269 to 1270, whole run 6285 (main's 6283 plus 2), failed 0.

NOT RUN
- No printer, no device, no browser: the rendered look of the marked rail is unmeasured (markup only).
- No tenant, no Azure. The repository rules' hash half for supplied source was not run locally.
- Mailflow at the Compact profile is not marked on the rail; the rail is not drawn at Compact.

Records
- Backlog 488 met in markup at this head: the rail offers no link to an app switched off for the session (cells F11 and CI14); render on a printer unmeasured.

## VERDICT
GO: no Blocker, no Major; one Minor (m1, F11 summary wording), three Info.
VERDICT B3031A: GO
