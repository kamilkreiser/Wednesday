# VERDICT X453 reader B (adversarial), commission B3031, G1 round 1

Read at: Fri 11 Dec 2026 08:37:35 AEDT (start, `date`) to 08:38:29 AEDT (GitHub GET, `date`).
Subject: datasecau/OXPd_2 branch `b3030a/x453-oxpd-panel-rail-switched-off-apps` at 4fa8e8fb489ac26111d20b3e6cfd02144c1b1a83.
Clone `<lane>/clone` HEAD printed: 4fa8e8fb489ac26111d20b3e6cfd02144c1b1a83; parent bd3625cf (= merge-base with main; GET main = bd3625cf; compare ahead 1 behind 0). Diff bd3625cf..4fa8e8fb: 4 files M, +91 -2 (the kit's 4 owned paths only). Line refs below are at 4fa8e8fb (copies in my scratchpad), not BASE.

## 1. [ThreadStatic] scope in PanelRail.Render
- `PanelShell.cs:147-170`: `off` is `[ThreadStatic]`; Render saves `outer`, sets `off = appsOff`, `try { return render(); } finally { off = outer; }`. The callback is `Func<RenderedPage>` (synchronous): there is no await between set and restore, so no continuation can run on another thread with the set, and nothing else can run on this thread inside the window.
- Only host caller `PanelRoutes.cs:916-918` (WriteAsync): the off set is built BEFORE the scope (`Enum.GetValues<PanelApp>().Where(live.IsOff).ToHashSet()`, a fresh snapshot; `PanelSession.IsOff` takes `_sync`, `PanelSessions.cs:395-401`), then `PanelRail.Render(..., render)` runs the page delegate synchronously; the first await (`Response.Body.WriteAsync`, :941) is after the scope has closed. The page HTML is an eagerly built string (`StatePage.cs:113`, `PanelShell.cs:44` take `Rail(...)` as a string), so nothing lazy is read outside the scope.
- Parallel/nested: `git grep` over `src/Datasec.Suite.Panel` for `Parallel.`, `Task.Run`, `async`, `await`, `.Result`, `ThreadPool`: 0 hits, so no render fans out to another thread (which would lose the set: fail-open to links, display only). No nested Render exists in src; if one were nested the inner set replaces (not unions) and the outer is put back by `finally` (correct LIFO restore).
- Exception: `finally` restores under any throw; `PanelRenderException` is caught by WriteAsync only after Render's finally has run, so the 500 error page is rendered unscoped (all links) -- display only, Info. F11 pins the restore after a throwing render (SFT:243-244), and the seat's mLeak mutant (`off = appsOff` in finally) red F11 at SFT:242 on both bases (logs `mLeak-Panel.log`, `mLeak2-Panel.log`: total 15, failed 1). OK.

## 2. HttpContext.Items keyed by the private object
- Key `LiveSessionItem` is `private static readonly object` (`PanelRoutes.cs:64`): no other type can set or spoof it. Set only at `PanelRoutes.cs:754`, AFTER the broker's GetTokenAsync succeeds; the refusal path (`:748-752`) calls EndSession and returns null before the set, and the no-cookie path returns before it too. So a broker-refused or session-less request is never scoped.
- `git grep LiveSessionAsync` at 4fa8e8fb: 26 callers in PanelRoutes, CommonRoutes, MailflowRoutes, ScanOptionRoutes, ScanResultRoutes, SharePointRoutes, TeamsRoutes, UniversalPrintRoutes; all of them reach the page writer through `PanelRoutes.RenderAsync`/`ErrorAsync` -> the one private WriteAsync (grep: no other `.Html`/`Response.Body.WriteAsync` of a panel page in Server). Every live-session rail page is therefore scoped.
- Sign-out: `SignOutAsync` (`:587-623`) uses `SessionOf`, never LiveSessionAsync, so the signed-out page is never scoped (and StatePage draws no rail when signed out, `StatePage.cs:111-114`). Phone sign-in / phone link / SignInRoutes renders (`Oxpd1/*`) have no live panel session: unscoped, as before.
- Items is per HttpContext (per request); no cross-request or cross-session path exists. The set is computed at write time from the held session, so a switch-off later in the same request (`PanelRoutes.cs:238`, OneDrive root 403) is reflected on that 403 page.
- Info (no action): if the session ends on ANOTHER request mid-flight (StartScanAsync `Ended` paths, `:399-404`, `:437-443`), this request's SignInAgain error page is still scoped with that ended session's own off apps: same session, same user, effect only fewer links. Not a wrong-session leak.

## 3. Public PanelRail.Render; enforcement independent of the rail
- `PanelRail` is public (needed: Server is not in the Panel csproj's InternalsVisibleTo list, which names only test assemblies). Referencing assemblies: Server and test projects only. `IsOff` is internal and its only reader is `PanelShell.cs:72`; a caller choosing any set can only turn rail links into `rl-x` marks on the page it renders itself. The class summary T3-T4 (`PanelShell.cs:143-145`) states exactly this: true.
- Gates are untouched and read the session, not the rail: `CommonRoutes.cs:93`, `MailflowRoutes.cs:213`, `:328`, `PanelRoutes.cs:197`, `ScanOptionRoutes.cs:249`, `ScanResultRoutes.cs:100`, `SharePointRoutes.cs:362`, `:552`, `TeamsRoutes.cs:238`, `:279` (403 NotAllowed). Launcher tiles (`PanelRoutes.cs:165-168`) unchanged. CI14 asserts `/panel/teams/guide` 403 with the NotAllowed page after SwitchOff (CRT:389-391) and graph Total 0. The rail is display, not enforcement. OK.
- Info: Mailflow at Compact is not marked on the rail (rail hidden at Compact; Tuesday's S4 Q2 answer). Info: nested Render replaces rather than unions (no caller nests).

## 4. Hosted, identity, words
- GET check-runs on 4fa8e8fb: linux, rules, secret-scan, windows: all completed/success (head_sha 4fa8e8fb; completed 2026-12-10T21:23:56Z to 21:35:39Z UTC). Exactly four runs.
- Logs `<lane>/logs/job-linux.log`: total 6285, skipped 4, GUARD clean (48 files); `job-windows.log`: total 6285, skipped 21, GUARD clean (49 files); `job-rules.log`: RULES clean (1217 files). STATUS hosted line: run 48650833185 attempt 1, total 6285 both legs, rules 1217, unit Ran 166, floor 166, skipped 4/21, guards 48/49, HOSTED PASS. Matches S2 moved main (6283 + 2 = 6285, rules 1217, unit 166 floor 166, skipped 4/21).
- Commit: author and committer kamil.kreiser@datasec.com.au (configured identity). Message = M1, blank, M2-M5 verbatim. Non-ASCII in message 0; in added lines 0; in the 4 whole files at 4fa8e8fb 0. Pattern `[XB][0-9]{3,4}`, `b3030`, `x453`, `seat`, Kam/Kamil/Kreiser/Tuesday/Wednesday over message + added lines: 0 hits (control `_X453_ B3030` fires 1). "Backlog 488" is a backlog item number, not a seat id or B-number.
- No PR open for the branch yet (GET pulls: 0); not a finding (PR is Tuesday's).

## Findings
- Blocker: none.
- Major: none.
- Minor: none.
- Info: (a) a render that throws PanelRenderException falls back to an unscoped 500 error page (all links; display only). (b) a concurrent sign-out/broker end can leave this request's error page scoped with that same ended session's off apps (fewer links only). (c) nested Render replaces, not unions; no caller nests. (d) STATUS notes the kit measured 75 lines 13364 B vs the stamp's 76 lines 10235 B (Tuesday-side bookkeeping, not lane code).

VERDICT B3031B: GO
