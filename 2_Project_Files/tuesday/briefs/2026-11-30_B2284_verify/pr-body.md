## Why

A printer running OXPd 1.x signs its user in through the server's authentication agent. Until now the agent's
route checked no caller and its handler signed nobody in. This change wires the Microsoft sign-in end to end on that
route: the prompt page the device opens, the sign-in's callback, and the post-prompt answer that hands the device the
signed-in user and a session handle. Its second commit makes a callback end only the sign-in its state started, makes
an unreadable Graph answer a failed read, and states in the README what the first commit leaves open.

## What changed (21 files: 6 added, 15 modified; two commits, landed as one)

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

## What proves it

- 64 new test cases (Server.Tests 112 in all, Agents.Tests 158); the whole solution `total: 3472`, `failed: 0` on
  Linux and Windows.
- Each rule is seen red by a planted fault (22 in all): a header value outside the nonce rule, a context read from
  the query, a state kept after its callback, an error read as a code, an unknown or a twice-taken context answered,
  the credential check or its challenge skipped, a sign-out that ends nothing, a throwing refresher, no start limit,
  no lifetime, a state written to the log, a failed user read completed, no session handle in the answer, an
  unchecked e-mail, the prompt page over plain HTTP, a `Location` taken from the request, an ending that ignores the
  state, a lone surrogate answered `500`, and the hosting-log filter removed.
- No context id, state, code, nonce, token, handle, name or e-mail appears in the host's log at Trace or in a page
  but where the code puts it.

## Named limits

- Against fakes only: how Microsoft Entra, Microsoft Graph and a printer send or answer each request is not measured.
- A real device's agent calls are answered `401` until the device's record carries the callback credential, and no
  device sends the sign-out notification until its record turns it on.
- A context id is bound to no device: whoever knows one can start or replace its sign-in, any device whose credential
  checks can take, cancel or drop it, and starts from two addresses can fill the 64 contexts. Code scanning reports
  the prompt page's two start conditions (`Oxpd1/SignInRoutes.cs` lines 75 and 82, `cs/user-controlled-bypass`); the
  README names them beside this limit, and this pull request waits until they are settled.
- A logging rule scoped to one provider below `Warning` re-enables the hosting request lines, which carry a
  callback's code and state, for that provider. No settings file is shipped.
- The sign-in flow lives in memory: a restart drops every started sign-in.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
