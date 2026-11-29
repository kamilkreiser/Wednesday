## Why

The server host needs the route an OXPd 1.x printer's sign-in agent record points at, so that a printer's
sign-in calls reach the landed agent endpoint (`src/Datasec.Suite.Adapters.Oxpd1.Agents`). This is the first slice
of the host wiring: the route alone, with no sign-in behind it. Every choice in it is the coordinator's.

## What changed (10 files, all under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`)

- `Oxpd1/AgentRoute.cs` (new): `POST /oxpd1/agents/authentication`. A request that did not come over HTTPS is `403`
  before anything is read. Otherwise the request's body stream, `Content-Type` and abort token go to
  `Oxpd1AuthenticationAgentEndpoint.AnswerAsync`, and the reply's status, content type and bytes are written as the
  endpoint made them. An exception the endpoint lets through (its read of the body stream) never leaves the route:
  `400` with no body while the request is not aborted, nothing written once it is aborted; no text, no log line.
- `Oxpd1/AgentHandlers.cs` (new): `Oxpd1AgentHostOptions.HandlerBound` = 4 seconds (inside HP's recommended 1 to
  5 seconds, below the 5-second response time-out the landed agent writer registers); `BoundedAgentHandler` cancels
  the handler's token at the bound and the call is a Receiver fault; `NotWiredAgentHandler`: a prompt call throws (a
  Receiver fault, so no answer signs anyone in), a sign-out and its repeat are done.
- `ServerHost.cs`: three registrations and the one `MapPost` line. `Datasec.Suite.Server.csproj`: one project
  reference (the agent project, no package). The two `packages.lock.json`: one project entry each, written by NuGet.
- `HostCellTests.cs`: the reference cell H12 lists the new reference (one line).
- `README.md`: the route, its bound, the not-wired handler and the limits.
- `AgentRig.cs`, `AgentRouteCellTests.cs` (new): cells A01 to A10, 18 cases, against the host on 127.0.0.1 with
  synthetic handlers.

## What proves it

- The whole solution on this branch merged onto the current main: `total: 2991`, `failed: 0` (main 2973 plus 18);
  the Server test executable `Total: 61, Failed: 0`; locked restore and build with 0 warnings.
- Twelve mutants of the route, the bound and the handler, each turning exactly its expected cells red, re-run on the
  merged tree.
- The publish gains exactly the agent's `.dll` and `.pdb` (release guard 30 files on linux, 31 on windows).
- Repository rules, the build tests, the secret scan and the word checks clean.

## Named limits

- **The route maps the agent endpoint that checks no caller.** No credential of the device is read on this route, so
  any client that reaches the address over HTTPS can call it; its answers sign nobody in. A later slice wires the
  checked endpoint onto this route; until then no build of this host leaves the lab.
- A request body that never ends holds a call past the 4-second bound until the framework's request limits end it
  (the bound starts after the read).
- A handler that ignores its token keeps running after the bound; the route answers without it.
- A failed write of the reply is not caught (as on the OXPd 2 routes).
- How a printer frames the agent's calls and what it does with a Receiver fault or a `400` with no body are not
  measured: the cells' requests are assumptions built from HP's committed descriptions.

Nothing here ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
