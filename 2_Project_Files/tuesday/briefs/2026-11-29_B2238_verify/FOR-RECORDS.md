# FOR RECORDS: gate B2238 (G1, round 1 of 2), OXPd, the Graph layer's re-send rule (kit B2231, seat X117)

For the records pass (seat R348 or its successor). Every number here was measured by the gate (Opus, read-only, in
scratch `fleet/state/s340/g2238/`) unless it is marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2231/x117-graph-no-resend` at `332135b818b3c84815363ce1a9c3687ff929aeea`, ONE commit, one parent
  `3e53a9da` (PR 76), 8 files (3 A, 5 M), all under `src/Datasec.Suite.Graph/` and `tests/Datasec.Suite.Graph.Tests/`;
  its eight blobs are the kit's prototype byte for byte, its message the kit's `commit-message.txt` byte for byte.
- Main moved while the gate worked: PR 77 (lane L3b slice 1, `src/Datasec.Suite.Server/**` and its tests only) landed
  as `71c27cdf550cb19f054f1ac90fcad370a55d31bc` (one parent 3e53a9da, tree `8a6597ef`, 836 files). No path overlap; no
  change under the Graph folders, `src/Datasec.Suite.Logging`, `Directory.*.props`, `global.json`, `NuGet.config` or
  the slnx (`git diff --quiet` rc 0). The squash onto 71c27cdf is clean: `git merge-tree --write-tree` =
  `482372995d8a0f37ccba3bc00a1fefeea1729de5` = the gate's worktree write-tree, 839 files.
- WP3.8's layer, a change to its throttle rule (the landed B1832 Q5 default "every method" replaced by its
  alternative plus a per-request rule): each `GraphRequest` carries `GraphResend` (`ByMethod` default, `Allowed`,
  `Never`). After a 429 or 503 a GET, HEAD, PUT or DELETE goes again within the landed bounds; a POST, a PATCH or any
  other method ends at once as the new `GraphFailure.NotResent` (sent once; whether the service acted is not known),
  carrying the status and the server's readable wait; `Allowed` lets a caller vouch for a second send, `Never` forbids
  every second send. After a 401 every request but a `Never` one is refreshed once and sent once more (RFC 9110
  section 15.5.2, RELAYED; whether Graph ever acts and answers 401 is UNMEASURED). A time-out or a failure below HTTP is
  still never sent again. Walk pages are GETs (unchanged); the piece upload keeps its own rule. Cells S01 to S08 (28
  cases) against the landed fake; ten mutants; one landed cell renamed and made `Allowed`. Against a fake only.
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" and Q2 "a" in words; Q3 to Q9 the defaults. Q2 is ALSO the
  product owner's decision (card named in the kit's S4; no repository text names who decided anything, and none does:
  `words.py` clean over the added lines and the message).

## Totals (gate's runs, macOS arm64)

- Head on 3e53a9da: Graph executable `Total: 231, Failed: 0` (BASE 203, RELAYED from the seat; + 28); whole solution
  `total: 3001`, `failed: 0`, `succeeded: 2997`, `skipped: 4`. Hosted push run of the head re-read by the gate:
  `HOSTED 332135b8...: PASS` at 3001 / 835 / 28 / 29 (control `--total 3002` FAIL 4).
- Squash on 71c27cdf (tree 48237299, 839 files): Graph `Total: 231, Failed: 0`; whole solution `total: 3019`,
  `failed: 0`, `succeeded: 3015`, `skipped: 4` (main 71c27cdf's push run `HOSTED 71c27cdf...: PASS` at 2991 / 836 /
  30 / 31, read by the gate; 2991 + 28 = 3019); `RULES: clean (839 files)` (836 + 3); build/tests `Ran 117 tests` OK;
  publish linux / windows `GUARD: clean (30 files)` / `(31 files)` (unchanged from main 71c27cdf); `checks_gr.py`
  against 71c27cdf `CHECKS: 12 of 12 PASS`. The route of PR 77 and this lane's cells are green together.

## What changes per app module (each owed to its own lane; nothing built here)

- **Mailflow** (`MailReader.cs:113`, `:146`, GETs): nothing. Its slice-2 send (kit B2227, not landed): a 429 or 503 on
  the send ends `NotResent`, which that kit's D9 reads as `SendOutcomeUnknown` (draft kept); its D10 limit is closed
  for 429 and 503 and stands for a 401 (D2). E3.4 meets a kept draft on `NotResent`: Mailflow's to settle.
- **SharePoint** (`SharePointBrowser.cs:90`, `:115`, `:146`, `:202`, `:250`: GETs and walks, unchanged):
  `createUploadSession` (`SharePointFiles.cs:110`) and the column-value PATCH (`SharePointFiles.cs:195`) now end
  `NotResent` on a 429 or 503. Owed: `Allowed` on either only with a cell and a reason it is harmless twice.
- **OneDrive** (`MyDriveBrowser.cs:106`, `MyDriveFiles.cs:171`: GETs, unchanged): `createUploadSession`
  (`MyDriveFiles.cs:133`) as SharePoint's.
- **Teams** (`TeamsBrowser.cs:94`, `:140`: unchanged): `createUploadSession` (`TeamsFiles.cs:109`) as SharePoint's. Its
  slice-3 channel post (kit B2229, not landed): `NotResent` on 429 or 503; a 401 is sent again once (D2).
- **Identity, the CSA store** (`CsaStore.cs:229` GET unchanged): the card-collection PATCH (`CsaStore.cs:137`) ends
  `NotResent` on a 429 or 503, wrapped as `CsaStoreException(GraphFailed)`; stays `ByMethod` until its lane answers
  whether a second write is harmless.
- **Identity.Entra** (`SessionGraphTokens`): nothing.
- **AdminApi, Universal Print registration** (LANDED by PR 73): the submit (`PrintRegistrationClient.cs:82`, POST, its
  `client-request-id` header passed as the fourth positional argument, still compiles) ends `NotResent` on a 429 or 503
  (no second cloud printer from the layer; its R15 and gate B2224's FOR-RECORDS line closed for those statuses); the
  poll (`:100`, GET) unchanged. **Owed (finding F1):** `src/Datasec.Suite.AdminApi/UniversalPrint/README.md:50-51`
  still reads "The Graph layer retries a 429 or a 503 within its bounds, and so re-sends a submit with the same request
  id"; untrue after this landing for 429/503 (true only of a 401: one more send after the refresh). The AdminApi lane's
  next change rewrites it.
- **Server** (`LibraryWiring.cs:26`, makes the client): nothing.
- No `new HttpMethod(` anywhere in `src/` (every caller uses the uppercase statics); no `switch` on `GraphFailure`
  outside the layer (`git grep 'GraphFailure\.'` outside the layer 0 lines at the head), so `NotResent` breaks no
  exhaustive switch; a later one must handle it.

## Named limits carried (README and gate)

- How Graph really answers a 401, 429 or 503 on a send (whether it acted): UNMEASURED.
- `ByMethod` trusts PUT and DELETE to be idempotent at the service (RFC 9110 section 9.2.2); a DELETE sent again may be
  answered 404 (README). **Finding F2 (owed to the README, no landed caller affected):** a PUT whose service-side
  effect is not idempotent (for example a content PUT with a rename-on-conflict behaviour, a Graph option RELAYED from
  general knowledge, UNMEASURED) would go again under `ByMethod`; the README does not tell such a caller to give `Never`.
  No landed caller sends a PUT through `SendAsync`.
- A factory over one held stream cannot build a second send. Gate probe G05 (under `Allowed`, 503 then 201): the first
  send carried the 4 bytes; the second attempt ended the call as `Transport`, `Attempts` 2, with the fake recording ONE
  send (DERIVED by reading: the first message's disposal disposed the content and its stream, so the second
  `StreamContent` read a disposed stream; the kit's O3 guessed "a short body"). So no spent body reached the fake; such
  a caller must still give `Never` (README) or it reads a false `Transport`.
- The method compare is ordinal on `HttpMethod.Method`: a lower-case or mixed-case `get` is NOT sent again (the safe
  side), although .NET's `HttpMethod.Equals` and `==` call `new HttpMethod("get")` equal to `HttpMethod.Get` (gate
  probe G04, MEASURED on .NET 10.0.404); a name with a space, tab, zero-width space, Cyrillic or fullwidth letter is
  refused by the `HttpMethod` constructor (`FormatException`) before the layer.
- Nothing here ran against a tenant, a printer, a device, a Microsoft host or HP.
