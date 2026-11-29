# FOR RECORDS: gate B2233 (G1, round 1 of 2), OXPd lane L3b slice 1, the host route of the OXPd 1.x authentication agent

For the records pass (seat R348 or its successor). Every number here was measured by the gate (Opus, read-only, in
scratch `fleet/state/s340/g2233/`) unless it is marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2225/x113-l3b-agent-route` at `fe70baec5d9f83aafb083041b8c911091f1ac9be` (one commit, parent
  `171e1be4`, PR 74), 10 files (4 A, 6 M) under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`.
  Main is now `3e53a9da150e254cf6e326c6f082f2737ddbfc64` (PR 76, X114 AZ-1X): the branch is ahead 1, behind 2; the
  squash onto 3e53a9da is clean (`git merge-tree --write-tree` = `8a6597ef78d7b0a35492cc509d3237bf09db7bc6`, 836 files,
  equal to main's tree plus the head's 10 blobs). No path overlap with PR 75 or PR 76.
- Lane L3b slice 1 (plan r2 row C17 and line 76; work package WP2.1's agent side on the host):
  `POST /oxpd1/agents/authentication` over HTTPS only (403 over HTTP, nothing read) hands the request's body stream,
  content type and abort token to the landed agent endpoint and writes its reply as it made it; the host's handler
  runs under a 4-second bound (its token cancelled at the bound, a Receiver fault); until sign-in is wired no prompt
  call is answered (Receiver faults) and a sign-out and its repeat are done; an exception of the body stream never
  leaves the route (400 with no body; nothing written once the request is aborted; its text never written or logged).
  Cells A01 to A10 (18 cases); H12's expected references gain the agent project; twelve mutants turn the cells red.
- Totals on the squash tree (gate's local runs, macOS arm64): whole solution `total: 2991`, `failed: 0`,
  `succeeded: 2987`, `skipped: 4` (main 3e53a9da's push run 2973, RELAYED from Tuesday's reader
  `fleet/state/s339/main_pr76/hosted.out`, `HOSTED 3e53a9da...: PASS`; 2973 + 18 = 2991); `RULES: clean (836 files)`
  (832 + 4); release guards 30 (linux) / 31 (windows) (28 / 29 + 2: the agent's `.dll` and `.pdb`).

## DISCHARGED by this landing

- Gate B2207's owed L3b lines: the one POST route with the body stream and content type (`ServerHost.cs:82`,
  `Oxpd1/AgentRoute.cs:31`; A01, A03); the 1 to 5 s bound (`AgentHandlers.cs:13`, `:54`, `:60`; A06, A07); a repeated
  sign-out done (`AgentHandlers.cs:79`; A05); its cancellation line was already discharged by the endpoint (gate B2221).
- Gate B2221's owed L3b lines: the same three, and R7, an exception of the body stream passing to the host whatever
  its type (`AgentRoute.cs:33` and `:38`; A08, A09, A10).
- Kit B2197's FOR TUESDAY line (the route's address is the one the agent is registered with, HP
  `authentication.xsd:73`): the README section `## The OXPd 1.x agent route`.

## THE CONDITION (named limit R22, the commission's sentence)

**This route maps the BARE landed endpoint `Oxpd1AuthenticationAgentEndpoint`, which checks no caller. Main
3e53a9da now holds `Oxpd1CheckedAgentEndpoint` (PR 76), which this route does not use. No build of this host may
leave the lab until a later L3b slice wires the checked endpoint (the device's callback credential) onto this route.**

## Owed by this gate to later slices (each a finding of VERDICT.md)

- To the L3b slice that wires the checked endpoint: (F1) the README line "the network credentials of the agent record
  are not built" became untrue when PR 76 landed (the credential module is built in the Agents project; only its
  wiring on this route is not): rewrite it when the checked endpoint is wired; (F2) with the framework's forwarded
  headers turned on by configuration (`FORWARDEDHEADERS_ENABLED`, which the deployment environment can set as
  `ASPNETCORE_FORWARDEDHEADERS_ENABLED`), a plain-HTTP request carrying `X-Forwarded-Proto: https` passes the HTTPS
  check of this route (and of the landed OXPd 2 routes): MEASURED by the gate's probe; the host has no rule or cell
  that pins it off. Before any build leaves the lab, the host either refuses that setting or a cell pins `IsHttps`.
- To the same slice (Info): a request body that stalls is ended by the framework, not by the host: with Kestrel's
  defaults a SOAP body that sent 64 bytes and stopped was answered `400` after 5.5 to 5.7 s (MEASURED by the gate's
  raw-TLS probe G09, chunked and over-long Content-Length alike; the log names the data-rate rule), which is later
  than the device's 5 s response time-out the writer registers. The 4 s bound starts only after the read. Whether
  the host should set its own body time-out is a question for the slice that wires sign-in.

## Not built (the next L3b slices, kit D2; RELAYED from the kit)

The Entra wiring (settings, the Entra HTTP client without redirect or default Authorization header, the secret
credential, the refresher in place of the one not wired, the sign-in's pending bound sized to the fleet; gate
B2194's L3b items) and gate B2196's L3b items (`MyDriveFiles` with its download client, F1, F2, F4, F5); the sign-in
start and redirect routes with an authenticated, rate-limited caller; the handler that answers from sign-in state;
the device's credential on this route (the checked endpoint of PR 76); the registry and its connection string; the
HID report event route.

## Statement

Nothing here ran against a device, a tenant, a Microsoft host or HP, and no client id, credential or sign-in appears
in it. How a device frames the calls and treats each answer is UNMEASURED.
