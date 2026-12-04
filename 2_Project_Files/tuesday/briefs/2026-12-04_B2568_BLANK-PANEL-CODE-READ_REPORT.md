# B2568 REPORT | BLANK PANEL CODE READ (Datasec/OXPd_2, X228's K1 tap)

Read-only investigator for Tuesday. Written 2026-12-04 ~13:15 AEDT (`date` printed `Fri  4 Dec 2026 13:14:27 AEDT`).
Marks: MEASURED (read it; path:line@sha), DERIVED (reasoned from MEASURED lines), UNMEASURED, RELAYED.

**SHA NOTE (read first).** The project checkout `2_Project_Files` does NOT hold `1f21ed82` (`git cat-file -t 1f21ed82`
-> "Not a valid object name"; its newest commit is `6e2629bc` of 2026-11-20, a CI skeleton). The X228 run's own clone
`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2547c-x228/clone` DOES hold it (`cat-file -t` = commit; HEAD =
`1f21ed82abcc179ed5009cf50c1edea5c938d76f`). Every code line below is read there with `git show 1f21ed82:<path>`.
**The server that answered the tap was built at `86a7a2f1`, not `1f21ed82`** (RELAYED: B2547A's READY line
`server datasec-suite-server:86a7a2f13df5`, quoted in the kit's S2). `git diff 86a7a2f1 1f21ed82` on the entry: only
`private` -> `internal` on helpers (PanelRoutes.cs) and seven new `MapGet` lines for SharePoint/Teams/Mailflow
(ServerHost.cs); `PanelPathGuard.cs` identical (`diff --quiet` rc 0); `MapPost(PanelRoutes.EntryPath, ...)` present at
both. So the entry's behaviour below holds for the deployed build (MEASURED by diff).

## BLUF

The blank body is most likely **our server answering the device's GET with an empty-bodied 405**, because **the button
was registered with no `initialPostQueryFormatString`, so the device opens the target by GET, and `/panel/entry` is
POST-only.** Ranked:

1. **GET to a POST-only route -> 405, no body, no Content-Type, no `<title>` (most likely).**
   - The executed register carried no format string: the device's own read-back after B1 shows `browserTarget` =
     `webApplication{uri .../panel/entry, binding Plain}` and nothing else; `initialPostQueryFormatString` count 0 in
     `session/b1-button/oxpd1-client.log` and in `logs/b1-button-dry.out:4` (MEASURED, run logs).
   - HP: "If the format string is null, the embedded browser will perform an initial HTTP get request"
     (`contracts/oxpd1/hp/..._uiconfiguration_2010_04_14/uiconfiguration.xsd:77`, and `:373`) (MEASURED@1f21ed82).
   - The lab verb cannot set one: options list `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs:402-404` has no
     post/format option, and the record is built `new Oxpd1TopLevelButton(buttonId.Value, buttonTitle, buttonTarget,
     buttonPosition ?? 1)` at `Oxpd1Command.cs:656` (no `InitialPostQueryFormatString` init) (MEASURED@1f21ed82). The
     library supports it (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs:352-358`, written at `:914-916`).
   - The server maps the entry as POST only: `src/Datasec.Suite.Server/ServerHost.cs:194`
     `app.MapPost(PanelRoutes.EntryPath, PanelRoutes.EntryAsync)`; no `MapGet` for `/panel/entry` in `:186-212`
     (MEASURED@1f21ed82, same at 86a7a2f1).
   - This host answers GET on a POST-only route with 405: the cell `tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs:78,81`
     asserts `MethodNotAllowed` for GET on the POST-only agent route (MEASURED as test text; that it passed in CI is
     UNMEASURED here). For `/panel/entry` the same: DERIVED.
   - The 405 has no body: the framework writes it; the host has no status-code-pages middleware (`git grep -c
     StatusCodePages 1f21ed82 -- src` rc 1; control `UseExceptionHandler` 1 hit in ServerHost.cs) (MEASURED). Its only
     host-added header is `Cache-Control: no-store` (`src/Datasec.Suite.Server/Panel/PanelPathGuard.cs:66-73`;
     README `src/Datasec.Suite.Server/README.md:192-193` names "the framework's own 404 and 405"). An `Allow: POST`
     header from the framework: UNMEASURED.
   - Why that renders as "blank with Datasec X228 in the nav bar": HP's browser spec, the Title Panel row: "if the HTML
     header `title` element is omitted, the title panel displays the title that was assigned to the corresponding
     `topLevelButton`" (`1_Project_Definition/Source_Documents/2026-11-19_library-from-friday-nas-backup/OXPd/OXPd1-NET-Java/Docs/oxpd-browser-use-model-and-ui-configuration-service-specification.md:153`,
     MEASURED, project library copy). Every HTML page our server renders carries a `<title>`
     (`src/Datasec.Suite.Panel/PanelFrame.cs:52`, `PanelShell.cs:61`, `Hub/HubFrame.cs:33`, `States/StatePage.cs:104`;
     ErrorPage renders through PanelFrame with `ErrorTitle`, `ErrorPage.cs:51`) (MEASURED@1f21ed82). So the screen the
     product owner saw (button title, blank body) means the device did NOT render any page of ours: it got an
     empty-bodied answer, or nothing yet (DERIVED). Whether HP treats an empty 4xx as a "load failure" (spec `:244`,
     `:754`: a failure shows an error dialog) or as an empty document: UNMEASURED; the observation fits the latter.

2. **Even with a POST, the entry would still answer empty (400) today.** Had the button posted the format string the
   README designs (`token=$AUTHUSER_OPAQUEAUTHNTOKEN$` and `device=$DEVICE_SERIAL_NUM$`,
   `src/Datasec.Suite.Server/README.md:186-188`), the device lists **no** sign-in agent (`logs/r-ag.out:5`: empty
   `GetAuthenticationAgentRecordsResult`, MEASURED), so no opaque token exists; HP: "An OXPd macro that currently has no
   value ... will expand to the empty string" (`uiconfiguration.xsd:86`, MEASURED). `token=` -> length 0 ->
   `PanelRoutes.cs:89-92` sets 400 and returns with no body (MEASURED@1f21ed82; test row `PanelNoStoreCellTests.cs:26,41`
   `"form" -> rig.EntryAsync(client, "token=")` expects 400). Blank again (DERIVED). README `:188`: "The landed sign-in
   agent writer writes no such string yet" (MEASURED).

3. **Every early refusal of the entry is an empty body** (lower likelihood for this tap, but the same blank symptom):
   not-HTTPS 403 (`PanelRoutes.cs:68-72`), wrong content type 415 (`:74-78`), over 8192 bytes 413 (`:80-85`), bad
   token/device 400 (`:89-93`), an exception before the answer starts 500 with no body (`ServerHost.cs:177-184`)
   (MEASURED@1f21ed82). Only 403 SignInAgain (`:101-105`) and 503 TryLater (`:107-112`) render an HTML error page.
   Not-HTTPS is unlikely: TLS terminates in Kestrel in the container (`packaging/linux/compose.json:16-18`,
   `https://0.0.0.0:8443`, MEASURED) and azbridge forwards raw TCP; the X228 self-check over the same path got `ok`
   (`logs/selfcheck-x228.body`, MEASURED) (DERIVED: `IsHttps` true for the device's request).

4. **Not our answer at all** (device side: trusted-sites, the device's TLS trust of our chain, or still loading when
   he looked). One connection reached azbridge at 13:03:51 AEDT and was held 59 s (`logs/azb1.azb.out:20-27`, MEASURED);
   whether any HTTP request completed over it, and from which source address: UNMEASURED. HP's default UI inactivity
   timeout is 60 s (spec `:542`, MEASURED); the 59 s hold matching it is a coincidence or the browser closing:
   UNMEASURED.

## WHAT /panel/entry ANSWERS (at 1f21ed82; identical at deployed 86a7a2f1)

| Request | Status | Content-Type | Body | Headers set by us | Source |
|---|---|---|---|---|---|
| GET (what this button sends, DERIVED) | 405 (framework) | none (DERIVED) | empty (DERIVED) | `Cache-Control: no-store` | ServerHost.cs:194; PanelPathGuard.cs:66-73; AgentRouteCellTests.cs:81 (analogue) |
| any, not HTTPS | 403 | none | empty | no-store (guard) | PanelRoutes.cs:68-72 |
| POST, not urlencoded | 415 | none | empty | no-store | :74-78 |
| POST, body > 8192 | 413 | none | empty | no-store | :80-85, :733-754 |
| POST, token absent/empty/>6144 or bad device key | 400 | none | empty | no-store | :87-93 |
| POST, broker refuses token on device | 403 | `text/html; charset=utf-8` | ErrorPage SignInAgain (has `<title>`) | CSP, no-store, nosniff | :95-105, :772-808 |
| POST, 64 sessions live | 503 | text/html | ErrorPage TryLater | CSP, no-store, nosniff | :107-112 |
| POST, all good | 303 | none | empty | `Location: /panel/apps`, `Set-Cookie: __Host-dspanel=<id>; Path=/; Secure; HttpOnly; SameSite=Strict`, no-store | :114-117; PanelPaths.cs:10 |
| route throws before answer | 500 | none | empty | no-store | ServerHost.cs:177-184 |

Redirects: only the success path (303 -> `/panel/apps`, a GET page that then needs the cookie, `ServerHost.cs:195`).
The `OXPd.UIContextId` header is NOT read by the entry (`PanelRoutes.cs:47` says it is for the scan POST; `:66-118`
never reads it) (MEASURED).

## WHAT AN OXPd 1.x PANEL BROWSER NEEDS TO RENDER SOMETHING (from the repo's HP text only)

- A body in a MIME type it accepts: `text/html`, `text/plain`, `application/xhtml+xml` among others; "MIME types not
  listed generate an error dialog" (spec `:298-308`, MEASURED). HP's schema: "The web application will return xhtml
  content to be displayed" (`uiconfiguration.xsd:377`, MEASURED@1f21ed82). Our pages are `text/html; charset=utf-8`
  with `<!DOCTYPE html>` (`PanelRoutes.cs:51`, `PanelFrame.cs:47`) - accepted type per spec (MEASURED); whether the
  M577's firmware renders our HTML5 frame: UNMEASURED (spec `:288-292` lists HTML4/HTML5/XHTML1.0 by UI family).
- A `<title>` to replace the button title in the title panel (spec `:153`).
- The target inside the device's trusted sites (spec `:679`, and `:796` for ReserveUIContext): whether trusted-sites
  is set on this M577: UNMEASURED.
- Whether a 303 + `Set-Cookie` on the first answer is followed and the cookie kept: UNMEASURED (README `:188-189`
  says so itself).
- What the device does with a 4xx/empty body (error dialog vs empty page): UNMEASURED; spec says only that a resource
  that "fails to load" shows the browser error (`:244`).

## FOUND / TESTED

READ (all with git read verbs or plain file reads):
- At 1f21ed82 (run clone): `ServerHost.cs` 1-215 whole; `PanelRoutes.cs` 1-260, 585-610, 720-809; `PanelPathGuard.cs`
  whole; `Oxpd1Writer.cs` 285-420; `Oxpd1Command.cs` 396-405 and grep; `uiconfiguration.xsd` 60-135, 255-300,
  360-420; `Adapters.Oxpd1/README.md` 100-112; `Server/README.md` 180-215; `PanelNoStoreCellTests.cs` 1-80;
  `AgentRouteCellTests.cs` 70-85; `compose.json` whole; grep of `boot.sh`, Panel `<title>`/DOCTYPE, `ErrorPage.cs`.
- `git diff 86a7a2f1 1f21ed82` on ServerHost.cs, PanelRoutes.cs, PanelPathGuard.cs.
- Run logs: `azb1.azb.out`, `b1-button.out`, `b1-button-dry.out`, `selfcheck-x228.body`, `k1-wait-x228.log`,
  `r-ag.out`, `r01-first-contact.out`, `u01-undo-owed.out`, `gate.log`; `session/b1-button/` grep-only of
  `oxpd1-client.log` and diff of `summary.txt`.
- Brief B2547C (THE READING `:42-48`, Q3 `:62`, S1-S3) and STATUS B2547C (`:75-115`, incl. its own DERIVED row `:115`,
  which this report confirms and extends).
- HP browser spec (project library copy) lines cited above.

NOT READ: the server's log on the VM (out of reach); `4_Credentials/`, `3_Access_Keys/`, any `device-info` file;
`azb-env.sh`; `Oxpd1OnboardingCatalogue.cs` (whether onboarding's button carries a format string); `PanelSessions.cs`;
`Oxpd1CallbackCredentials.IsDeviceKey`; the HP Knowledge-Base / Support-Forum files on browser behaviour; any test run
(nothing was built or executed).

## HOW

`git -C '<project>/2_Project_Files' cat-file -t 1f21ed82` (failed) and `log --all`; `git -C '<run clone>' cat-file -t`,
`log -3`, `rev-parse HEAD`, `ls-tree -r --name-only`, `show 1f21ed82:<path> | cat -n | sed -n`, `grep -n`,
`grep -c` (with positive control), `diff --stat` / `diff` / `diff --quiet` 86a7a2f1..1f21ed82; `cat -n`, `/usr/bin/grep`,
`sed -n` on logs, brief, STATUS and the HP spec. No fetch, checkout, build, curl, az, ssh or device call.

## WHAT SETTLES IT (smallest first)

1. **One GET against the live entry, same path as the self-check (Mac, azbridge up, no device write).**
   `curl -sS --max-time 20 --cacert '<ROOT>' -o <lane>/entry-get.body -D <lane>/entry-get.hdr -w 'http %{http_code} | type %{content_type} | size %{size_download}\n' 'https://printsuite.mock.datasec-rd.com/panel/entry'`
   PREDICTED: `http 405 | type  | size 0`, headers with `cache-control: no-store` (DERIVED). Optional twin:
   `-X POST -H 'Content-Type: application/x-www-form-urlencoded' --data 'token=&device=x'` PREDICTED `400 | | 0`.
   This proves what our server returns to a GET; it does not prove the device sent a GET.
2. **The device's method, from the VM (az run-command; Tuesday's call, Datasec tenant rules apply).** Our host logs
   no request lines: `Microsoft.AspNetCore.Hosting.Diagnostics` is off (`ServerHost.cs:77`), the panel routes log
   nothing (`PanelRoutes.cs:32-33`), the route matcher is held at Warning (`:78`). What could still show, window
   **2026-12-04 02:03:40Z to 02:05:00Z**: (a) VM azbridge journal (`journalctl` for the azbridge unit `boot.sh:260`
   enables): one RemoteForward connection at ~02:03:51Z, closed ~02:04:50Z; (b) `docker logs --timestamps --since
   2026-12-04T02:03:40Z --until 2026-12-04T02:05:00Z <server container>`: a `Microsoft.AspNetCore.Routing.EndpointMiddleware`
   Information line "Executing endpoint '...'" naming a 405 endpoint vs the POST entry, or a Kestrel TLS handshake
   failure line. Whether the framework emits those lines at the deployed default levels is UNMEASURED (no appsettings in
   the repo; framework behaviour not in the repo's docs). If (b) shows nothing, the log cannot settle it; go to 3.
3. **A local run with a device-shaped request (no VM, no device):** start the host via the test rig and send
   `GET /panel/entry` with an `OXPd.UIContextId: <32 alnum>` header and an HP-shaped User-Agent (spec `:405`); record
   status/headers/body. A new cell (code lane) asserting the GET's answer would pin it in CI.
4. **Device-side confirmation (approval-class device write; Tuesday/Kam):** the cheapest discriminator is a second
   test button whose target is a GET page with a `<title>`, e.g. `/panel/apps` (kit Q3 option b): with no cookie it
   answers 403 SignInAgain with our error page (`PanelRoutes.cs:131-135`). PREDICTED: the title panel then shows our
   error title, not "Datasec X228" (DERIVED from spec `:153`). If it shows that, the device renders our HTML and the
   blank is the empty 405.

## CANDIDATE CODE CHANGES (code lane; nothing written by this investigator)

The code clearly returns an empty, title-less answer to this request (405 by GET; 400 by a POST with no token).
- **A. Lab (Oxpd1Command):** add a `--button-post <format string>` option feeding `InitialPostQueryFormatString`
  (library already supports it, `Oxpd1Writer.cs:352-358`), and register the entry button with
  `token=$AUTHUSER_OPAQUEAUTHNTOKEN$&device=$DEVICE_SERIAL_NUM$` per `Server/README.md:186-187`. Needed for the entry to
  work at all; it still fails (400) until kit B2558's sign-in agent issues the opaque token.
- **B. Server (PanelRoutes/ServerHost):** never answer the device's browser with an empty body on `/panel/entry`:
  map `GET /panel/entry` to `ErrorAsync(context, 400 or 403, PanelError.SignInAgain)` (an HTML page with a title), and
  make the entry's early 400/415/413 write `ErrorPage` (General or SignInAgain) instead of a bare status. Keep the
  not-HTTPS 403 bare (security rule, `PanelRoutes.cs:25-26`). Sketch:
  `app.MapGet(PanelRoutes.EntryPath, static ctx => PanelRoutes.NotHttps(ctx) ? Task.CompletedTask : PanelRoutes.ErrorAsync(ctx, StatusCodes.Status403Forbidden, PanelError.SignInAgain));`
  Cells NS01 (`PanelNoStoreCellTests.cs:22-58`) would need the "form" row's expectation re-read (status kept, body
  now HTML).
- **C. Kit/brief correction:** brief B2547C `:12` and Q3 `:62` call the target "a POST"; with the lab as it is, the
  button's target is opened by GET (DERIVED from rank 1). Any next button kit should state the method it registers.
