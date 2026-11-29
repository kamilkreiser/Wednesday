## Why

A printer's OXPd 1.x sign-in agent record names the address its sign-in agent calls (HP's `authentication.xsd`, the
element `authenticationAgent`). The agent endpoint itself has landed in `Datasec.Suite.Adapters.Oxpd1.Agents`; this
change gives it its address on the server host, so that a later change can register a printer's sign-in agent against
the host. Sign-in itself is not wired: until it is, no answer of this host signs anyone in. Every choice in this change
(the route only, before the Entra wiring; one fixed path with no value in it; a 4-second bound on the host's handler;
prompt calls answered as faults until sign-in is wired; a 400 with no body for a failed body read) is the
coordinator's.

## What changed

10 files, all under `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/` (4 added, 6 changed).

- **`Oxpd1/AgentRoute.cs`**: `POST /oxpd1/agents/authentication`. A request that did not come over HTTPS is `403`
  before anything else is read. Otherwise the request's body stream, its content type and its abort token go to the
  agent endpoint, and the endpoint's reply is written as it made it (status, content type, bytes). An exception the
  endpoint lets through (only its read of the body stream lets one through) never leaves the route: `400` with no
  body while the request is not aborted; nothing once it is aborted. No exception text is written or kept; the route
  has no logger.
- **`Oxpd1/AgentHandlers.cs`**: `Oxpd1AgentHostOptions.HandlerBound` = 4 seconds (inside the 1 to 5 seconds HP
  recommends, below the 5-second response time-out the landed agent writer registers; read from no configuration);
  `BoundedAgentHandler` runs the host's handler under it and cancels the handler's token at the bound (a Receiver
  fault); `NotWiredAgentHandler` is the host's handler: a pre-prompt or post-prompt call is a Receiver fault, a
  sign-out and its repeat are done.
- **`ServerHost.cs`**: the three registrations (before the tests' seam) and the one `MapPost` line. No middleware is
  added.
- **The server project file** gains one project reference (the agent project, which has no package); NuGet added one
  project entry to each of the two Server lock files. The landed reference cell lists the new reference. The published
  server gains the agent's `.dll` and `.pdb`.
- **README**: the route, the bound, the not-wired handler, the two failure answers and the limits below.

## What proves it

- Cells A01 to A10 (18 cases) against the host on a loopback port with synthetic handlers: the Server test executable
  `Total: 61, Failed: 0`; the whole solution green on both hosted legs of the branch push (`total: 2934`); release
  guard 30 and 31 files (main 28 and 29: exactly the agent's `.dll` and `.pdb` added).
- Twelve mutants of the change each turn exactly their intended cells red (re-run independently).
- Independent probes on loopback: a plain-HTTP call is `403` before any body byte is read (no `100 Continue` is sent);
  the reply bytes, status and content type equal the endpoint's own for nine request shapes; every other method is
  `405` with nothing reaching the handler; no request value reaches any log line at Trace; two calls for one context at
  once are answered independently.
- Secret scan and word scan clean over the added lines and the message.

## Named limits

1. **The route checks no caller**: no credential of the device is read, so any client that reaches the address over
   HTTPS can call it (its answers sign nobody in). The device credential on this route is a later change; no build of
   this host leaves the lab before it.
2. The host follows the framework's forwarded-headers handling if a deployment turns it on: then a plain-HTTP request
   that says it was forwarded over HTTPS is treated as HTTPS (this host's OXPd 2 routes too). Nothing here turns it on.
3. The handler bound starts when the handler returns its task: a handler that blocks before returning is not bounded,
   and a handler that ignores its token keeps running after the bound.
4. The read of the body has no time bound of the host's own: a body that never ends or arrives very slowly holds a
   call past the 4-second bound until the framework's request limits end it.
5. A failed write of the reply is not caught (as on the OXPd 2 routes). The reply is sent chunked, with no
   `Content-Length`.
6. How a printer frames the agent's calls and what it does with each answer (a Receiver fault, a `400` with no body, a
   chunked reply, an answer after its own time-out) is not measured: every request in the cells is an assumption.

Nothing ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
