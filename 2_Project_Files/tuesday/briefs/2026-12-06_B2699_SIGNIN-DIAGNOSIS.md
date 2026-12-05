# B2699 — OXPd M577 "Sign in with Microsoft" failure: diagnosis (read-only)

From a read-only diagnosis agent for Tuesday s444, 2026-12-06. Nothing written in the OXPd project; no az, no network, no printer.
Marks: **MEASURED** (file:line at a named commit, or a command), **DERIVED** (reasoning from measured lines), **UNMEASURED**.

## FOUND

**The "Sign in with Microsoft" button on the printer's entry page links to a stub route. The route always answers 503 with the panel's General error page and starts no sign-in. This is designed behaviour, and a test pins it. It is not a fault in the sign-in route, and the `OXPd.AuthenticationContextId` header never comes into play on this path.**

- The button's href is `HubPaths.Microsoft` = `/panel/hub/microsoft`: `src/Datasec.Suite.Panel/Hub/SignInPromptPage.cs:18`, `src/Datasec.Suite.Panel/Hub/HubPaths.cs:20` (deployed `1dd593c6`) / `:21` (main). MEASURED.
- That path is mapped to `PanelRoutes.MicrosoftPageAsync`: `src/Datasec.Suite.Server/ServerHost.cs:198`. MEASURED at both commits.
- `MicrosoftPageAsync` = `NotHttps(context) ? Task.CompletedTask : ErrorAsync(context, 503, PanelError.General)`: `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:810`. Its doc comment at `:807-808` says "503 with the error page General: the Microsoft step is drawn, not live. Nothing is started." MEASURED at both commits.
- `ErrorAsync` always passes a null reference: `ErrorPage.Render(error, null)` at `PanelRoutes.cs:812-813`. A null reference draws no "Reference:" line (`src/Datasec.Suite.Panel/ErrorPage.cs:43`). The page is: title `ErrorTitle` "Something went wrong" (`PanelStrings.cs:154-155`); body `ErrorGeneral` "The request could not be completed." (`PanelStrings.cs:164-165`, mapped at `ErrorPage.cs:39`); then one link, `PanelPaths.Apps`, with the text "Apps" (`ErrorPage.cs:49-50`). MEASURED. **This matches the product owner's photo exactly** (title, sentence, "Apps" link, no Reference line, no Microsoft logo; RELAYED, Tuesday's reading in ANSWER-2).
- The behaviour is pinned on purpose. Test `E03_a_get_of_the_hub_microsoft_path_draws_the_error_page_general_with_503` at `tests/Datasec.Suite.Server.Tests/PanelEntryPageCellTests.cs:56-64` (main). `src/Datasec.Suite.Server/README.md:28` (deployed) says "`GET /panel/hub/microsoft` | `503` with the error page General: the Microsoft step is drawn, not live". The Hub README at main lists under "Not built": "the Microsoft sign-in behind H1's link" (shown in `git diff 1dd593c6 origin/main -- src/Datasec.Suite.Panel/Hub`). MEASURED. The stub came in with commit `a1c8ead` (2026-12-04, #165) (`git log -S MicrosoftPageAsync`). MEASURED.
- The deployed build and main are the same on this whole path. Between `1dd593c6` and `origin/main` (`68bd66d0`), the only changes to SignInRoutes.cs, the Hub folder and the README are doc comments. ServerHost.cs gains only two SharePoint scan routes. PanelRoutes.cs and ErrorPage.cs do not change. MEASURED (`git diff 1dd593c6 origin/main -- <those paths>`).

**Why the dry-run probe passed while the printer failed (DERIVED).** The probe called `/oxpd1/signin`, the agent's prompt route, directly with a header it made itself (kit line 30, `probe_x297.py`). It never followed the entry page's button. The printer followed the button to `/panel/hub/microsoft`, which the probe never requested. So the probe tested a different route from the one the printer used.

**Which way the product owner reached the entry page (DERIVED, strong).** He saw the prompt page titled "Sign in to this printer". Three GETs produce it: `GET /panel/entry` (`PanelRoutes.cs:804`, `ServerHost.cs:196`), `GET /panel/hub/sign-in` (`:197`), and `GET /oxpd1/signin` when a sign-in setting is refused (`SignInRoutes.cs:134-139` deployed). The setting-refusal case is contradicted by the 302 the probe got at 21:25:25 UTC (STATUS, RELAYED). The device's own Sign In → "Datasec X233 agent" path calls `/oxpd1/signin`, so it would have shown Microsoft (302) or a plain 400 text, never this prompt page. So he almost certainly tapped the **X228 home-screen button**, whose `browserTarget` is `https://printsuite.mock.datasec-rd.com/panel/entry`, binding Plain (X228 STATUS line 72, RELAYED). His words fit: "down the line, this screen wont be required as its the default path" (ANSWER-2). On 2026-12-04 the same button gave a blank body, consistent with the GET route not existing yet (405) before `a1c8ead`.

## TESTED (scope)
- Read at: the deployed image's commit **`1dd593c6d1433a33b0697ff83f8b49443ce87876`** (the server runs `datasec-suite-server:1dd593c6d143`; X237 STATUS line 127, RELAYED) and the newest main ref on this machine, **`origin/main` = `68bd66d0e318f2bf0fc7ec1ea61056337bb3e714`** (2026-12-06 07:06 +11). Both were read from the object store of `.tools/b2691a-x295/clone` (`git rev-parse`; `merge-base --is-ancestor 1dd593c6 origin/main` true). MEASURED.
- The project's own checkout `OXPd_2/2_Project_Files` is on branch `b1764/wp03-ci-skeleton` at `6e2629b`. Its `origin/main` is the initial commit `7e1a01c` (never fetched) and it holds no `src/Datasec.Suite.Panel`. It was **not used**. MEASURED.
- Also read: the HP fleet specifications vendored under `1_Project_Definition/Source_Documents/.../Knowledge-Base/`, the analysis file `C1`, and the X228, X233, X237 and X297 STATUS, BRIEF and ANSWER files.
- **NOT tested:** no build, no test run, no request to the server or the printer, no docker or server log read (no az). Every runtime claim below comes from source.
- Two things are not measured: what the M577 sent on its two kept-alive connections, and the status code it got for the press. UNMEASURED.

## HOW
- `git -C <clone> show <rev>:<path> | cat -n` for SignInRoutes.cs, PanelRoutes.cs, ErrorPage.cs, PanelStrings.cs, SignInPromptPage.cs, HubPaths.cs, ServerHost.cs, PanelEntryPageCellTests.cs and the server README.
- `git grep -n -E 'ErrorGeneral|ErrorTitle|PanelError\.General'` at origin/main. It found every General caller (PanelRoutes 78, 85, 190, 273, 333, 710, 722, 810, 831; Mailflow, SharePoint and Teams routes). `git grep -l 'ErrorPage.Render'` at `1dd593c6` shows that PanelRoutes.cs is the only file in src that renders the error page. MEASURED.
- `git grep -n` for `MicrosoftPageAsync|HubPaths.Microsoft|SignInPrompt|StartPath` (the route map and the link). `git diff 1dd593c6 origin/main` on the path files. `git log -S MicrosoftPageAsync`.
- Controls: BACKLOG.md and CLARIFICATIONS.md have 0 lines matching `hub/microsoft|HubPaths\.Microsoft|drawn, not live`. The positive control `panel/hub` in BACKLOG.md returned lines 2430, 2596, 2602, 2871 and 2877. So no backlog item names this path in those words. MEASURED (other wording of the same item is possible, so this is no proof of absence).

## The request path (button → page), file:line at `1dd593c6`
1. The printer opens the X228 home-screen button target with a GET of `/panel/entry` (DERIVED above). This hits `ServerHost.cs:196` → `PanelRoutes.EntryPageAsync` (`PanelRoutes.cs:804`) → `SignInPrompt()` (`:797`) → `SignInPromptPage.Render(new SignInPromptView(false,false,true), Standard)`. The answer is 200 with a prompt page of 782 bytes (probe ENTRY size, RELAYED). It sets no cookie and starts no sign-in (`:801-802`).
2. The page's one button is `<a class="btn" href="/panel/hub/microsoft">Sign in with Microsoft</a>` (`SignInPromptPage.cs:18`, `:36`; `HubStrings.cs:111`). A plain link: no form, no query, no OXPd header added by our page (`HubPaths.cs:4-5`).
3. The press sends `GET /panel/hub/microsoft`, same origin, so it can reuse a kept-alive connection. This fits the forwarder log: no new connection at 21:32:33 (DERIVED). It hits `ServerHost.cs:198` → `MicrosoftPageAsync` (`PanelRoutes.cs:810`) → `ErrorAsync(503, General)` (`:812`) → `WriteAsync` (`:819-848`) → `ErrorPage.Render(General, null)`. The answer is 503 with the page in FOUND.
4. Nothing is logged on this path. PanelRoutes logs nothing (its doc, `PanelRoutes.cs:34-35`: "nothing is logged"). Request lines are off (`ServerHost.cs:78`, `Microsoft.AspNetCore.Hosting.Diagnostics` at `LogLevel.None`). MEASURED.

## CANDIDATES (ranked)
| # | Candidate | For | Against | Verdict |
|---|---|---|---|---|
| 1 | **Stub `/panel/hub/microsoft` → 503 General** (`PanelRoutes.cs:810`) | The button's href goes exactly there (`SignInPromptPage.cs:18`). Its output matches the photo exactly: title, sentence, Apps link, no Reference (`ErrorPage.cs:39-51`, `PanelRoutes.cs:812-813`). Pinned by test E03 and the README. A same-origin link fits the kept-alive connection. | None in source. The status code the device got is UNMEASURED. | **MOST LIKELY (near certain from source)** |
| 2 | Missing `OXPd.AuthenticationContextId` at `/oxpd1/signin` (Tuesday's lead) | The press does carry no such header. The vendored HP specification says the device sends it only on the **initial** request of an agent prompt (AuthenticationAgent spec line 284; Authentication spec line 341; C1 line 158). | The button never targets `/oxpd1/signin`. If it did, a missing header would give **400 text/plain "The request does not carry one authentication context id."** (`SignInRoutes.cs:110-117` main / `:107-114` deployed, body at `:85`), not the panel page. | **REJECTED as the cause of this page.** It stays a real constraint on any fix (see below). |
| 3 | Rate limit, 6 starts per 60 s (`SignInRoutes.cs:44-47`, `:121-125`) | none | It renders **TryLater**, "The service is busy. Try again later." (`PanelStrings.cs:158-159`), not General. The route was never reached. | REJECTED |
| 4 | Flow or Entra full → 503 (`SignInRoutes.cs:132-135`) | none | Also TryLater. The route was never reached. | REJECTED |
| 5 | Refused sign-in setting (`SignInRoutes.cs:137-141`, `:186`) | none | It renders the **prompt page** again, not the error page. The probe got 302 at 21:25:25. | REJECTED |
| 6 | Unhandled exception | none | `UseExceptionHandler` answers **500 with no body** (`ServerHost.cs:178-185`), so the printer would show a blank page, not our page. | REJECTED |
| 7 | Page render failure → 500 General (`PanelRoutes.cs:826-831`) | It draws the same page. | The prompt page rendered moments before. The error page has fixed inputs. No render input differs on this path. | VERY UNLIKELY |
| 8 | Entry POST refusals 415/413 → General (`PanelRoutes.cs:76-87`) | Same page. | A plain `<a href>` sends a GET, not a POST. These refusals would also have shown before any prompt page. | VERY UNLIKELY |
| 9 | Session, cookie or UI-context checks (e.g. `PanelRoutes.cs:327-333`, scan POST) | `:333` renders General. | It sits behind a live panel session (`:306-310` → SignInAgain first). The entry GET sets no cookie (`:801-802`). | REJECTED |
| 10 | Wrong scheme or host in a redirect | none | No redirect happens on this path. The 302 Location in the probe was correct. | N/A |

## RECOMMENDED FIX
The defect is a product gap, not a bug: the H1 prompt page that the home-screen button opens offers a Microsoft button that is drawn but not wired (README "Not built"). The fix forks, and the product owner should choose:

- **(a) Use the path that is already built: the device's own sign-in.** The product owner stated the target on 2026-12-04: "All work path apps (after sign in) divert to the Microsoft login screen and flow" (X233 STATUS line 156, RELAYED). That is the agent route. On the M577: Sign In → "Local Device" drop-down → "Datasec X233 agent". Per the HP specification, the device then GETs `/oxpd1/signin` with the header on that initial request, and `StartAsync` answers 302 to Microsoft (`SignInRoutes.cs:144-146`).
  - No code change is needed to *try* this. But it is UNMEASURED whether the M577 sends the header and whether its browser follows a 302 to `login.microsoftonline.com` (`SignInRoutes.cs:22-23`, the code's own UNMEASURED note).
  - The 2026-12-04 agent attempt showed a blank body. That was on an older image, where `/oxpd1/signin` gave a 500 with no body (X237 jp-1, RELAYED). So it says nothing about the header: the parameter binding could have failed before the header check ran (DERIVED).
- **(b) If the home-screen button must also start a Microsoft sign-in,** wire `/panel/hub/microsoft` to a **real start that needs no `OXPd.AuthenticationContextId`**. A browser-target button press is not an agent prompt, so the header never arrives (specification lines cited in candidate 2). Pointing the link at `StartAsync` would turn the 503 page into a 400 text page.
  - What it needs: a panel-side Entra start bound to a server-made state (and a short-lived cookie), with a callback that opens a panel session.
  - Files: `PanelRoutes.cs:810` (replace the stub), `ServerHost.cs:198`, and a new start in the Entra flow. The `README.md:28` row, test E03 and the Hub README "Not built" line change with it.
  - This is new design. It signs the user into the *panel*, not the *device*, so it needs a product decision.
- **(c) Smallest honest interim step** (UX): until (b) exists, the hub Microsoft route (or the prompt page served on the entry GET) should say how to sign in, e.g. "Use Sign In on the printer and choose Datasec", instead of a generic error. Files: `PanelRoutes.cs:810`, HubStrings, test E03.

**A test that would pin the fix** (for (b)): a server cell that GETs `/panel/entry`, **extracts the button's href from the returned HTML**, and requests it the way a browser follows a link, sending no `OXPd.*` header and no cookie. It then asserts the answer is not `ErrorPage.Render(General, null)`, i.e. it is a 302 to the tenant's authorize address. For (a), keep a `SignInCellTests` cell that sends the header only on the first request, as the specification says, and asserts 302. Add a negative cell: the same GET without the header gets 400. The existing cells cover this; check that one exists.

**Server logs (docker, 2026-12-05 21:31–21:34 UTC).** For this path they **can neither confirm nor refute** the stub: `MicrosoftPageAsync` writes nothing, PanelRoutes logs nothing (`:34-35`), and request lines are off (`ServerHost.cs:78`). What a log read *could* show:
- A `Datasec.Suite.Server.Oxpd1.SignIn` Warning in the window would point to candidate 5. None is expected.
- Any Error or crash line would point to candidate 6.
- Absence of both is consistent with candidate 1.

Proving that the press hit `/panel/hub/microsoft` needs a request log that is not on today, e.g. a temporary `Hosting.Diagnostics` Information level on the mock server, or a recorder. (`Oxpd1:AgentFrameRecorder` records agent frames only, per its name: UNMEASURED for panel routes.)

## OPEN QUESTIONS
1. Did the product owner start from the X228 home-screen button or from Sign In → "Datasec X233 agent"? DERIVED: the button. Ask him. This decides whether (a) has been tried at all.
2. Does the M577 send `OXPd.AuthenticationContextId` on the agent prompt's first GET, and does its browser follow the 302 to Microsoft and render that page? UNMEASURED. The next printer session should test exactly this (fix path a).
3. Which product does the owner want: the device sign-in only (a), or also a panel-only Microsoft sign-in from the home-screen button (b)? A product decision.
4. The status code and route the M577 actually received for the press: UNMEASURED (request logging off).
5. Whether the BACKLOG carries the "Microsoft sign-in behind H1's link" item under other wording: not found by the pattern used (see HOW).
