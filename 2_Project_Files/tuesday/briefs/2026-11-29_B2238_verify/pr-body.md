## Why

The shared Graph layer (`src/Datasec.Suite.Graph`) sent a request again after a 429 or 503 whatever its method. For a
GET that is harmless; for a POST that sends something (a mail, a channel post, a printer registration) it could do the
thing twice. No send has run against a tenant yet; this lands before any does. The rule, its default, the reading of a
401 and the new failure kind are this change's design choices, set out below; none is a measured Graph behaviour.

## What changed (8 files, all under `src/Datasec.Suite.Graph/` and `tests/Datasec.Suite.Graph.Tests/`)

- `GraphResend.cs` (new): the rule, `ByMethod` (the default), `Allowed`, `Never`.
- `GraphRequest.cs`: an optional last constructor parameter `resend` (every landed caller compiles unchanged) and the
  property `Resend`; a value outside the three is `ArgumentOutOfRangeException` naming `resend`.
- `GraphClient.cs`: after a 429 or 503 a request goes again only when `MayResendAfterThrottle` allows it (`Allowed`, or
  `ByMethod` and the method's name ordinally `GET`, `HEAD`, `PUT` or `DELETE`); otherwise the call ends at once as
  `NotResent`. After a 401 the landed one refresh and one more send stay, except under `Never` (the 401 stands, no
  refresh). The walk passes `ByMethod` (its pages are GETs). The upload loop is unchanged.
- `GraphFailure.cs`: `NotResent`, appended last (the landed twelve keep their numbers). `GraphCallException.cs`: one doc
  line (the wait is also carried for a not resent call).
- `README.md` (new): the rule as a table, why a 401 goes again, why a POST or PATCH does not after a 429 or 503, and
  the limits.
- `ResendTests.cs` (new): cells S01 to S08, 28 cases, against the landed fake handler. `ThrottleTests.cs`: the landed
  cell that sent a POST twice on a 503 is renamed (`AnAllowedPostIsRetriedAndEachAttemptBuildsItsOwnContent`) and its
  request given `Allowed`; its assertions are unchanged.

## What changes for the landed callers

- Unchanged: every GET (Mailflow, SharePoint, Teams, OneDrive, the CSA store, the registration poll) and every walk.
- Now `NotResent` on a 429 or 503 instead of sent again: the `createUploadSession` POSTs of SharePoint, OneDrive and
  Teams; SharePoint's column-value PATCH; the CSA store's PATCH (wrapped as `CsaStoreException(GraphFailed)`); the
  Universal Print registration submit. Each module may give a request `Allowed` in its own change, with a cell.
- The piece uploads keep their own retry rule.

## What proves it

- The Graph test executable `Total: 231, Failed: 0` (203 plus 28); the whole solution on this branch merged onto the
  current main `total: 3019`, `failed: 0`; locked restore and build with 0 warnings.
- Ten mutants of the rule, the 401 condition, the throttle gate, the failure kind, the walk, the wiring and the request,
  each turning exactly its expected cells red.
- A probe of a 429 then 201 on a POST under each rule: one send under `ByMethod` and `Never`, two under `Allowed`.
- Repository rules, the build tests, the secret scan and the word checks clean; the release guards unchanged.

## Named limits

- How Microsoft Graph really answers a 401, 429 or 503 on a send (whether it acted) is not measured; a request that is
  sent after a 401 relies on a 401 meaning "not applied".
- `ByMethod` trusts a PUT or DELETE to be idempotent at the service; a DELETE sent again may be answered 404.
- A content factory that hands out one stream it holds cannot build a second send (against the fake the second attempt
  ends the call as `Transport`); such a caller must give `Never`. A factory that throws lets its exception leave the
  call.
- The README of the Universal Print registration module still says the layer re-sends its submit; that module's own
  change brings it in line.

Nothing here ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
