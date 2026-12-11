# VERDICT X459 reader B (B3046B), adversarial. Read only; `date` at start Fri 11 Dec 2026 12:41:50 AEDT, at write 12:44:23 AEDT.

Brief read whole. Also read: kit B3037A (whole), ANSWER-1 to ANSWER-4, seat STATUS (whole), B3036 diagnosis (whole). No dotnet run by me: every test number below is RELAYED from the seat's STATUS.

## Subject proven (MEASURED)
- Clone HEAD `git --no-optional-locks rev-parse HEAD` = 501d1c17e130e31cc3e848558ac5ee26a35f0a75; one parent 1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f.
- `gh api -X GET compare/1b9ae8c5...501d1c17`: ahead 1 behind 0; files:
  modified src/Datasec.Suite.Panel/PanelAssets.cs; modified src/Datasec.Suite.Panel/PanelStyle.cs; modified src/Datasec.Suite.Server/Panel/PanelSessions.cs; modified src/Datasec.Suite.Server/README.md; added src/Datasec.Suite.Server/RequestTiming.cs; modified src/Datasec.Suite.Server/ServerHost.cs; modified tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs; modified tests/Datasec.Suite.Server.Tests/PanelScreenTimeoutCellTests.cs; added tests/Datasec.Suite.Server.Tests/RequestTimingCellTests.cs.
  Equal to `gate/owned_x459.txt` (7 M, 2 A, same nine paths, printed).
- `compare/1b9ae8c5...30bdb7c5`: ahead 1 behind 0; files: src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs, .../Callbacks/README.md, .../Security/README.md, tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs, .../Action/ActionFakes.cs. Shared paths with the nine: **0** (comm -12). `compare/30bdb7c5...501d1c17`: ahead 1 behind 1. Branch tip by GET = 501d1c17; main by GET = 30bdb7c5. No PR yet on the branch.

## 1. RequestTiming.cs and its wiring
- What it logs (RequestTiming.cs:11, :28-29): category `Datasec.Suite.Server.RequestTiming`, Information, template `request {Method} {Route} {Status} {Milliseconds} ms`. Method = `MethodOf` (:38-39), which maps to one of four constants GET/POST/HEAD/OTHER, so even the caller's method text never reaches the log. Route = `RouteEndpoint.RoutePattern.RawText` or `(none)` (:27): the constant template the code mapped, never the request path. Status = int; ms = long.
- Never logs query, header, cookie, token, user name or body: the only request-derived inputs read are `Request.Method` (normalised as above), the matched endpoint and `Response.StatusCode`. No header, cookie, query, body, user, claim or exception is read. Every mapped template is a constant (ServerHost.cs:200-257); the two with secrets name parameters only: ScanRoutes.cs:47 `/jobs/scan/{scan}/{secret}`, PhoneLinkRoutes.cs:49 `/p/{link}`. No `BeginScope` anywhere in src (grep 0), and `Microsoft.AspNetCore.Hosting.Diagnostics` stays None (ServerHost.cs:78) so the framework's request scope (which carries the path) is not made. Relayed: RT02 green and mPath reds RT02 + P17, mQuery reds RT02 (STATUS).
- Throw or block: `ThrowIfNull` on pipeline-supplied args only; the whole log call is inside `try { } catch (Exception) { }` (:25-35), so a logger failure cannot change the answer; an exception from `next` propagates unchanged through `finally`. It awaits only `next`; the log write is synchronous (Info below).
- Order: `app.Use(RequestTiming.InvokeAsync)` (ServerHost.cs:186) is the first of the host's own middleware, before `UseExceptionHandler` (:191) and `PanelPathGuard` (:199); WebApplication's implicit UseRouting runs before user middleware, so the endpoint is set when `finally` runs (relayed RT01 line `GET /panel/apps 200`). A 500 is timed with status 500. Correct.

## 2. Idle change (PanelSessions.cs)
- Only :29-30 changed (3 -> 5 min). `Find` (:84-102) sweeps and slides under one lock, so there is no window between the check and the slide: a request that finds its session has just reset LastUse, and a concurrent sweep cannot drop it until another 5 min pass. Can a session outlive 5 min? No: `Find`, `IsLive`, `Count`, `Open` each sweep first (`>=`, :133); a dead entry may sit in memory but is never returned. A request running past 5 min (an upload) can see its session swept meanwhile: pre-existing, documented in README (scan lines), unchanged in kind.
- Tap vs expiry: expiry is judged at server arrival, so a tap sent at 4:59 that arrives after 5:00 is refused (SignInAgain). Same rule as before; the margin over the owner's 3-minute floor is now 2 min, which covers the 20-30 s tap-to-page time B3036 measured.
- Broker follows: PanelPhoneSignIn.cs:798 and PanelSignIn.cs:391 pass `PanelSessions.IdleTimeout`; every panel page but sign-out goes through `LiveSessionAsync` (PanelRoutes.cs:735-756) which slides the broker right after the panel. Agent-token sessions: 300 s panel < 330 s broker (AgentHandlers.cs:86), order kept.
- `sessions.Drop`: PanelSessions.Drop (:105-112) and PanelRoutes.cs are byte-unchanged (PanelRoutes not in the nine). Call sites: PanelRoutes.cs:612 (sign-out) and :750 (broker refusal), both via EndSession :767. Same on every path. Relayed: T05 green; mNoDrop reds T05 + P23 x7 (ANSWER-2).

## 3. PanelAssets.cs and PanelStyle.cs
- Nothing is ever disabled by the tap: the new handler (PanelAssets.cs:42-52) only appends `is-tapped` to the link and `is-busy` to body, returns true, never cancels, sets no `disabled`, no `pointer-events`, no timer, no `location` (T06 pins the last three). `is-busy` has no CSS rule at all (grep: only PanelAssets.cs:49). The two CSS rules (PanelStyle.cs:449, :489) change only outline/border/background. So on error, Back or timeout the card stays a working link: Kam's 10:07 "cannot tap" cannot be produced by this code (and B3036 found the cards were never disabled).
- Encoding: no server-rendered markup is added; the script writes only two constant class names. CSP (PanelFrame.cs:39) `script-src 'self'`: the code lives in the served external script, and `document.onclick = function` is a DOM property assignment, not an inline handler attribute, so no `unsafe-inline` is needed. No other `onclick` in src (grep), so nothing is overwritten.

## 4. Hosted and hygiene (MEASURED)
- `gh api -X GET commits/501d1c17/check-runs`: total 4: rules success 01:30:17Z, secret-scan success 01:31:25Z, windows success 01:37:15Z, linux success 01:37:36Z. Combined status API: 0 statuses. No CodeQL/Analyze run among them (seat said so too; Tuesday's to read on the PR).
- STATUS hosted line (relayed): HOSTED PASS run 48690637291 attempt 1; linux total 6294, skipped 4, failed 0; windows total 6294, skipped 21, failed 0; guards 48/49; unit 168 floor 168; RULES clean (1219 files) per ANSWER-3.
- Commit message and the 216 added lines: non-ASCII 0; `[XBRS]nnn(n)` ids 0 (control "X459 B3037" fires); names (kam, kreiser, tuesday, wednesday, friday, claude, drafter, seat, M577) 0. Whole nine files at 501d1c17: non-ASCII 0; the only id-pattern hits are `X509C` (X509Certificate2) in ServerHost.cs, pre-existing, false positives. Author/committer = the configured @datasec.com.au identity.

## Findings
- Info 1: a 500 logs route `(none)`: the exception handler clears the endpoint before the finally runs (framework behaviour; kit D4; UNMEASURED). Timing and status still logged; no leak.
- Info 2: the log write is synchronous per request at Information (default level, no settings file); a backed-up console provider would slow answers. Same provider path as existing lines; UNMEASURED.
- Info 3: framework middleware ahead of user middleware (host filtering, Kestrel 400s) is not timed; ServerHost.cs:185 "first" is true of the host's own middleware.
- Info 4: tap mark may persist after Back if the browser restores the page from cache; cosmetic only (link still works). Already a kit/STATUS LIMIT.
- Info 5: RT02 plants query, unmapped path, link and cookie but no header/token/user-name value; their absence is proven by code reading (above), not by a cell.
- Info 6: walk-away exposure of a printer-held cookie grows 3 -> 5 min; ruled by the stamp S4 Q2 (records lane); the printer's own 180 s Inactivity Timeout LIMIT stands.
- Info 7: commit message "the stylesheet draws it" reads as covering `is-busy`, which has no rule; it draws the tapped link. Wording only (frozen M3, kit text).
No Blocker, no Major, no Minor.

VERDICT B3046B: GO
