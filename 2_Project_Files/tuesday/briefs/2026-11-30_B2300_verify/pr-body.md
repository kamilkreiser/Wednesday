## Why

A printer running OXPd 1.x signs its user in through the server's authentication agent. Until now the agent's
route checked no caller and its handler signed nobody in. This change wires the Microsoft sign-in end to end on that
route: the prompt page the device opens, the sign-in's callback, and the post-prompt answer that hands the device the
signed-in user and a session handle. Its second commit makes a callback end only the sign-in its state started, makes
an unreadable Graph answer a failed read, and states in the README what the first commit leaves open. Its third
commit puts a time bound on the Server tests' two raw-socket helpers and on every CI job, so a test that waits on a
server that never answers is a named red cell and a job that does not end is a bounded one.

## What changed (24 files: 6 added, 18 modified; three commits, landed as one)

- `src/Datasec.Suite.Server/Oxpd1/`: `SignInRoutes.cs` (GET `/oxpd1/signin` and GET `/oxpd1/signin/callback`),
  `SignInFlow.cs` (the started sign-ins and each context's outcome, at most 64 for at most 10 minutes; a context ends
  only by the callback of the sign-in it holds), `SecretStoreCallbackHashStore.cs` (the device credential's hash in the
  secret store), `AgentHandlers.cs` (the per-device handler replaces the one that signed nobody in), `AgentRoute.cs`
  (the credential is checked before any byte of the body is read).
- `src/Datasec.Suite.Server/`: `ServerHost.cs` (the two routes, the checked endpoint, the hosting-log filter and where
  it yields), `Composition/LibraryWiring.cs` (the Entra options, token client, sign-in and refresher),
  `Composition/SuiteHostOptions.cs` (three settings), `README.md`, the project file (one reference to Identity.Entra)
  and its lock file.
- `src/Datasec.Suite.Adapters.Oxpd1.Agents/`: the `Succeeded` post-prompt answer and `Oxpd1AuthenticatedUser`, every
  value checked against HP's committed limits.
- Tests: `SignInCellTests.cs` and `SignInFakes.cs` added (the fakes can hold a token answer, so a cell orders two
  callbacks); the landed agent route, composition and host cells pass the device credential, and the cells that pinned
  the old wiring say what is wired now; the Agents tests gain three cells.
- Test bounds: `HostRig.cs` gains `RawBound` (each call of `RawHttp.SendAsync` and `HostRig.RawPostAsync` ends at 30 s
  as a `TimeoutException` naming the helper and the cell; a call that ends first is unchanged), the address seam
  `RawPostToAsync` and a planted `SilentServer`; `SignInFakes.cs` routes `RawHttp.SendAsync` through the bound; cells
  S24 and H19 send each helper to that server before and after the TLS handshake.
- CI: `.github/workflows/ci.yml` gains one `timeout-minutes` line per job (linux 15, windows 25, secret-scan 5, rules 5,
  each about three times the longest green run); `build/tests/test_pipeline_controls.py` sets the three fingerprints
  (the secret-scan job, the rules job, the whole workflow) to the new text, as its own rule asks.

## What proves it

- 66 new test cases (Server.Tests 114 in all, Agents.Tests 158); the whole solution `total: 3474`, `failed: 0` on
  Linux and Windows.
- Without the bound, S24 and H19 never end (a run of the Server tests ended only by a wall from outside, with those two
  cells and no other reported as long running); with it each ends at the bound.
- Each rule is seen red by a planted fault (25 in all): a header value outside the nonce rule, a context read from
  the query, a state kept after its callback, an error read as a code, an unknown or a twice-taken context answered,
  the credential check or its challenge skipped, a sign-out that ends nothing, a throwing refresher, no start limit,
  no lifetime, a state written to the log, a failed user read completed, no session handle in the answer, an
  unchecked e-mail, the prompt page over plain HTTP, a `Location` taken from the request, an ending that ignores the
  state, a lone surrogate answered `500`, the hosting-log filter removed, a call still running at the bound awaited instead of
  failed, a timeout that names no cell, and the POST helper named wrongly.
- No context id, state, code, nonce, token, handle, name or e-mail appears in the host's log at Trace or in a page
  but where the code puts it.

## Named limits

- Against fakes only: how Microsoft Entra, Microsoft Graph and a printer send or answer each request is not measured.
- A real device's agent calls are answered `401` until the device's record carries the callback credential, and no
  device sends the sign-out notification until its record turns it on.
- A context id is bound to no device: whoever knows one can start or replace its sign-in, any device whose credential
  checks can take, cancel or drop it, and starts from two addresses can fill the 64 contexts. Code scanning reports
  the prompt page's two start conditions (`Oxpd1/SignInRoutes.cs` lines 75 and 82, `cs/user-controlled-bypass`); the
  README names them beside this limit; both reports are closed as won't fix.
- A logging rule scoped to one provider below `Warning` re-enables the hosting request lines, which carry a
  callback's code and state, for that provider. No settings file is shipped.
- The sign-in flow lives in memory: a restart drops every started sign-in.
- The time bounds name a wait only inside the two raw helpers; a wait anywhere else ends at its job's `timeout-minutes`
  with no cell named. How GitHub ends a job at that limit is not measured here.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
