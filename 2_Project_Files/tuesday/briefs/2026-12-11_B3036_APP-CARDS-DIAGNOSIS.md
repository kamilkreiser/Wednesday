# DIAGNOSIS B3036: app cards on the M577 (Datasec / OXPd_2), re-aimed to A (the tap-to-app delay) and B (the idle sign-out)

Diagnosis agent B3036 for Tuesday s544. Read only. Started `date` Fri 11 Dec 2026 10:08:42 AEDT; file written after `date` 10:16:55 AEDT.
Code read by `gh api -X GET` (raw contents) at three commits: BEFORE 46522dcb2802 (#286, the old lab image), AFTER 3a52f970d0bb (#289, the lab image since 12-10 21:37), MAIN bb19c12c819a (#298). The stale local clone was not read. Marks: MEASURED (read or counted by me), RELAYED (from another file), DERIVED (my inference), UNMEASURED.

## BLUF

1. **The cards can be tapped. Confidence high.** The OneDrive page appeared on the printer, and the launcher card is the only link to OneDrive on that page (the header's Apps button is hidden on the launcher, and the launcher has no rail). Each available card is a plain `<a href>` set to display:block. There is no `disabled`, no `pointer-events`, no `z-index`, no overlay, no JS click handler and no tabindex (MEASURED, with a positive control). The original "tap disabled" hypothesis is refuted.
2. **A, the 20 to 30 s delay: the restyle did not add any server-side wait.** Every server file on the tap-to-OneDrive path is byte-identical between BEFORE and AFTER: `BrowseAsync`, `LiveSessionAsync`, the token broker, Entra, `MyDriveBrowser` and `GraphClient` (MEASURED by GitHub compare: PR 287 to 289 changed only the panel UI, the font routes and the launcher and sign-out render calls). So the old image makes exactly the same calls. **No measurement exists of tapping an app on the old image.** On 12-10 he saw the old Apps page and said "all worked", but no S line says he opened an app. "The old image was faster" is UNMEASURED.
   - **Top cause, by evidence (DERIVED, medium-low confidence): the tap gives no visible feedback, combined with a slow first app page.** The page has no pressed or `:active` state and no loading sign. So for the whole server and network time, the printer shows the unchanged launcher, and a working tap reads as "disabled".
   - The 20 to 30 s itself is not attributed. Candidates, ranked: (i) the first Graph call of the server process since the 21:37 deploy (cold DNS and TLS to Graph); (ii) per-connection cost through the lab path (printer → this Mac's azbridge → Azure Relay → VM), with the CSS and JS refetched on every page (`no-store`); (iii) a Graph 429 or 503 retried within `MaxRetryAfter` 30 s; (iv) a token refresh bounded at 30 s (unlikely right after sign-in).
   - **Still on main: yes.** Nothing on main changes this path's timing or adds tap feedback.
   - **Smallest fix shape:** a pressed or loading state on the card. That is a `.lts a:active` rule, plus one ES5 line in the existing script that adds a class on link click. It goes with a measurement on Sunday, cold tap and warm tap. The server cannot time requests today: `ServerHost.cs:78` at bb19c12c sets `Microsoft.AspNetCore.Hosting.Diagnostics` to `LogLevel.None`.
3. **B, the idle sign-out: the server already follows his rule, at exactly 3 minutes with zero margin.** The rule is: at least 3 minutes, any click extends, sign-out overrides.
   - `PanelSessions.IdleTimeout = TimeSpan.FromMinutes(3)` is at `src/Datasec.Suite.Server/Panel/PanelSessions.cs:30`, identical at 3a52f970 and bb19c12c. Every page request with the session cookie slides it (`:99`), and the sweep drops a session at `>= 3 min` (`:133`).
   - The broker session from the phone sign-in gets the same 3 minutes (`Oxpd1/PanelPhoneSignIn.cs:798`), and every page's token read slides it.
   - Sign-out POST ends both: `broker.SignOut` then `EndSession` at `PanelRoutes.cs:611-612` (bb19c12c).
   - **What most likely cut him off (DERIVED):**
     - The clock runs only on requests that reach the server. The last request reached it by about 10:07:07, so the server drop fell at about 10:10:07. He was looking at the OneDrive page from about 10:09.
     - The X454 forwarder was closed at 10:10:26 (MEASURED in the X454 STATUS) when ANSWER-1 read DONE. Any tap after that could not reach the server at all.
     - The printer's own Inactivity Timeout is 180 s (RELAYED, CLARIFICATIONS line 4394). Whether a touch inside the OXPd page resets it is UNMEASURED.
   - **Fix shape:** raise `PanelSessions.IdleTimeout` to give margin (for example 5 minutes, the broker's value following it). Keep the printer's Inactivity Timeout at or above it. Never close the forwarder on DONE while he may still be at the printer.

## A. The tap-to-app-page delay

### A0. What the forwarder recorded (MEASURED from `<project>/.tools/b3033a-x454/logs/azb-1.azb.out` and `watch.txt`; the log's clocks are UTC, 23:06 = 10:06 AEDT; the watcher polls every 5 s)
- The azbridge log has 10 connection starts after the base health check:
  - five at 10:06:18 to 10:06:24;
  - five at 10:07:00, 10:07:00, 10:07:02, 10:07:05 and 10:07:06.
  - **None after 10:07:06** until close at 10:10:26.
- Closes:
  - short-lived: 10:07:02, :04, :05, :07, which fits the 10:07:00-06 burst at 1-2 s each;
  - longer: 10:07:17, :18, :19, :29, which fits the 10:06:18-24 set at about 55-65 s each;
  - resets: 10:08:36 and 10:08:52 (the inbound peer 192.168.8.147, DERIVED as his phone).
- Printer sockets (peer 192.168.8.157): 2 at 10:06:19, 3 at 10:06:24, 4 at 10:06:59, 1 at 10:07:20, **0 from 10:07:30**.
- **Reading (DERIVED):**
  - Every byte the printer fetched arrived by 10:07:30 at the latest, so the OneDrive page he saw at about 10:09 was already on the printer by then.
  - Fit: Apps page loaded about 10:06:18-24; he tapped about 10:06:30-40; the printer's 4th socket opened about 10:06:55-59, followed by the 10:07:00-06 burst (page, CSS and JS are separate connections); the page was complete about 10:07:07. That gives 20 to 30 s from tap to page, matching his own estimate.
  - Azbridge does not show request paths (TLS ends on the server), so which connection carried the slow part cannot be told from this log.
- His S1 ("cannot tap", board 10:07:24) came within seconds of the page completing. That fits a tap with no feedback during a 20-30 s wait.

### A1. What runs between the tap and the OneDrive page (the code; identical BEFORE and AFTER)
- `PanelRoutes.BrowseAsync` at 3a52f970 `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:180` (bb19c12c `:183`):
  - `LiveSessionAsync` (:187 / :190): broker `GetTokenAsync`, in memory unless the token is within `RefreshMargin` 5 min of expiry; then a refresh bounded by `RefreshTimeout` **30 s** (`TokenBrokerOptions.cs:9,12`) and Entra `RequestTimeout` **30 s** (`EntraOptions.cs:88`).
  - Then `MyDriveBrowser.ListRootAsync` (:226 / :229): Graph `GET me/drive/root/children?$select=…`, all next pages read. `SessionGraphTokens` asks the broker again.
  - `GraphClient` (`GraphOptions.cs`): `AttemptTimeout` 100 s; 429 and 503 retried with `MaxRetryAfter` **30 s**; `MaxTotalWait` 60 s; fallback waits of 1 s up to 15 s.
- Then the printer fetches `/panel` CSS and JS, both `Cache-Control: no-store` (`NoStore` at bb19c12c `PanelRoutes.cs:869-873`, used by `AssetAsync` :676). BEFORE also loaded both with no-store (`PanelFrame.cs:53,58` and `PanelShell.cs:62,73` at 46522dc), so that is not new.
  - The stylesheet source grew from 35,689 to 46,259 bytes (`PanelStyle.cs`, +30%, MEASURED by `wc -c` of the C# file, not the served CSS).
- HTTP client: `SocketsHttpHandler` with no timeout of its own, so the default `HttpClient.Timeout` of 100 s applies (`LibraryWiring.cs` ~:209-211).
- **Timeouts in the 20-30 s band on this path:** the broker refresh (30 s), the Entra request (30 s) and Graph Retry-After (≤ 30 s). None is expected on the first page after a fresh sign-in: the token is minutes old, and the user has no throttling history. All three are UNMEASURED; the server log cannot show them (no timing log).

### A2. Ranked causes
| # | Cause | Evidence | Status |
|---|---|---|---|
| 1 | **No tap feedback** on the card, so a working but slow tap looks dead. | FOUND: the launcher card `<a>` (AFTER and MAIN `LauncherPage.cs:93`) has only `:focus` styling (`PanelStyle.cs:448`), no `:active`. The script (`PanelAssets.cs`) acts only on form submit, not on links. TESTED: OneDrive did open, and the burst timing fits a 20-30 s wait (A0). | Still on main: **yes**. Fix: `.lts a:active` (and `.rl-b:active`) pressed colour, plus a one-line ES5 handler that adds a `busy` class to the page on any link click. Cheap, and right regardless of the cause of the slowness. |
| 2 | **Cold first Graph call** on the server: the first OneDrive list since the 21:37 deploy, with DNS, TCP and TLS to graph.microsoft.com and JIT. | DERIVED only. The burst pattern fits a slow page response followed by fast asset fetches. No server timing exists (`ServerHost.cs:78` sets Hosting.Diagnostics to None). | UNMEASURED. Test Sunday: tap OneDrive, go back, tap OneDrive again (warm), then SharePoint. Cold slow and warm fast means this cause. |
| 3 | **Lab path per-connection cost**: printer → Mac azbridge → Azure Relay → VM, a new relay rendezvous and TLS per connection. The printer used up to 5 connections for one navigation, with assets refetched because of no-store. | MEASURED: 5 new connections in 10:07:00-06 for one navigation. Lab-only: a customer deployment has no relay. | Present BEFORE too. Fix if needed: let the CSS and JS be cached (a versioned path plus `max-age`), so one page means one connection. |
| 4 | Graph 429/503 with Retry-After ≤ 30 s, or a broker or Entra refresh at 30 s. | Code bounds FOUND (A1). No sign that they fired. | UNMEASURED; needs a server log. |
| 5 | Render cost of the new CSS on WebKit 534 (the rail's 7 icons drawn with `::before`/`::after` and one `rotate(45deg)`). | DERIVED, weak: it could add a second or two, not 20-30 s. | Not tested. |

The causes from the original commission, checked and ruled out:
- **Cards not tappable:**
  - each available card is `<li><a href="…">` with display:block, 100% width and height, a white background, and absolutely positioned spans inside;
  - `pointer-events` 0, `z-index` 0, `onclick` 0, `aria-disabled` 0, `tabindex` 0 in `PanelStyle.cs` + `LauncherPage.cs` + `PanelShell.cs` + `PanelAssets.cs`, at both AFTER and MAIN;
  - positive control: `position: absolute` 48 in the same set;
  - `disabled` 6, all inside the form-submit script and its comment (buttons only).
- **The panel browser (RELAYED, CLARIFICATIONS:4064):** "names itself as WebKit 534", runs ES5, has no `fetch` or `Promise`, and has cookies on. Nothing in AFTER needs grid, flex gap, `inset`, `:has` or custom properties: the launcher uses floats and absolute positioning.
- **`rl-x` or switched-off marks on every card:**
  - The launcher marks a card `lt-off` (not a link) only when `session.IsOff(app)` or the app is Universal Print (bb19c12c `PanelRoutes.cs:165-169`).
  - `IsOff` is set only after Graph answers 403 on an app's root list (`SwitchOff` at PanelRoutes:238, SharePointRoutes:568, TeamsRoutes:295, MailflowRoutes:356). On a fresh session no app is off.
  - `rl-x` is only on the rail's Universal Print item (`PanelShell.cs:74` AFTER).
  - Not the cause.
- **Could the test cells have caught it?** No. The cells (PB01-PB10, Y13, the shell cells) pin rendered bytes, contrast and geometry. None runs a real WebKit 534, measures time, or checks for tap feedback. A slow server path and a missing pressed state are invisible to byte cells. A cell could pin that `.lts a:active` exists once the fix lands.

## B. The idle sign-out (his rule: at least 3 min of no activity; any click extends; sign-out overrides)

| Timer | Where (bb19c12c) | Value | Extended by | Ended by sign-out |
|---|---|---|---|---|
| Panel session (the cookie `__Host-dspanel`) | `src/Datasec.Suite.Server/Panel/PanelSessions.cs:30` `IdleTimeout = TimeSpan.FromMinutes(3)`; slide at `:99` (`entry.LastUse = …` in `Find`); drop at `:133` (`>= IdleTimeout`) | 3 min exactly | every page request carrying the cookie (`SessionOf` → `Find`). The assets (CSS, JS) carry no session check and do not count. | yes: `SignOutAsync` → `EndSession` → `sessions.Drop` (`PanelRoutes.cs:612`, `:767`) |
| Broker session of the phone sign-in | `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:798` passes `PanelSessions.IdleTimeout` (3 min); `TokenBroker.cs:654-656` `IdlePassed` (`>=`) | 3 min | every page's `GetTokenAsync` → `ActivityLocked` (`TokenBroker.cs:330,390,667-671`) | yes: `broker.SignOut(session.Handle, session.Device)` (`PanelRoutes.cs:611`) |
| OXPd sign-in agent session (the printer's own sign-in path, not the phone path) | `src/Datasec.Suite.Server/Oxpd1/AgentHandlers.cs:85` (approx.) `IdleTimeout = TimeSpan.FromSeconds(330)` | 330 s | broker activity | broker sign-out |
| The printer's own Inactivity Timeout | device setting, lab M577 | 180 s, set 2026-12-09 20:53 (RELAYED, CLARIFICATIONS:4394) | touches on the panel; whether a touch inside the OXPd page counts is UNMEASURED | n/a |

- PanelSessions is byte-identical between 46522dc and bb19c12c (`diff` MEASURED), so this did not change with the restyle.
- **Against his rule:**
  - *At least 3 min:* met, with zero margin (`>=`). The timer starts at the request's arrival, which comes after the tap by the network time.
  - *Any click extends:* met for clicks that reach the server. A tap the browser is still processing, a tap on a non-link, or a tap after the forwarder closed does not extend it.
  - *Sign-out overrides:* met.
- **What he likely hit on 12-11 (DERIVED):** the last request was about 10:07:07, so the server drop came at about 10:10:07. He noticed the OneDrive page at about 10:09, so a tap after about 10:10:07 got the error page SignInAgain. Separately, X454 closed the forwarder at 10:10:26 when ANSWER-1 read DONE, so any later tap got no server at all.
  - The 20-30 s wait plus his time writing to Tuesday ate the window.
  - Which of the three he saw (an error page, a browser error, or the printer's home screen) is UNMEASURED.
- **Fix shape (no code written):**
  1. Give margin: `PanelSessions.IdleTimeout` to, for example, 5 min. The broker value follows it through PanelPhoneSignIn. This is a product-owner ruling on the number.
  2. Keep the printer's Inactivity Timeout at or above the server's (now 180 s; raise it with it).
  3. Lab practice: keep the forwarder open for a few minutes after DONE, or until he says he has left the printer.
  4. Optional: count the asset requests (CSS and JS) as activity. They follow every page, so this is cosmetic.

## NOT checked
- No server log or container log (Holds: no az, no lab server). Server timing is not logged anyway (`ServerHost.cs:78`).
- No printer and no Graph call. The actual Graph latency from the VM, and DNS or IPv6 behaviour on the VM, are UNMEASURED.
- Whether the old image's app tap was faster: no record of anyone opening an app on 46522dc from the printer by the phone sign-in path (history.md grep found no such row; not exhaustive).
- Whether the M577 resets its own Inactivity Timeout on touches inside the OXPd browser.
- The PR 290-298 code beyond the files listed: only the session, timeout and launcher files were diffed against main. The compare list shows no change to `PanelSessions.cs`, `TokenBroker`, `GraphClient` or `BrowseAsync`'s callees, apart from `MyDriveBrowser.cs` (#293, the sizeless-download refusal, not the list path; not read line by line).
- The restyle kits B2979A, B2982A and B2984A were not read; the code was read instead.
- `AgentHandlers.cs` line number quoted from the BACKLOG and the 78-92 excerpt (approx. :85).

DIAGNOSIS B3036: DONE
