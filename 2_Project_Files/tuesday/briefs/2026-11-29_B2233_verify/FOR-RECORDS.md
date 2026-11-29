# FOR RECORDS -- OXPd lane L3b slice 1, the host route of the OXPd 1.x authentication agent (gate B2233, round 1 of 2)

For the records pass. Head `fe70baec5d9f83aafb083041b8c911091f1ac9be` on `b2225/x113-l3b-agent-route`, one commit, one
parent `171e1be42c7a13e6c3fabbe99f9b057d2fb08760` (PR 74). Gate verdict: `VERDICT.md` in this folder. Every choice in
the lane (D1 to D9, Q1 to Q10) is the coordinator's (Tuesday's), none the product owner's.

## What landed (when the squash lands)
- `POST /oxpd1/agents/authentication` on the server host, mapped once, POST only, HTTPS only (403 over plain HTTP
  before any body byte is read: gate probe P02, no `100 Continue` sent). The request's body stream, content type and
  abort token go to the landed `Oxpd1AuthenticationAgentEndpoint`; the reply is written as the endpoint made it
  (status, content type, bytes: gate probe P05, 9 of 9 shapes byte-equal). Framing: the reply goes out chunked, with
  no `Content-Length` (P05); whether an M577 accepts a chunked agent answer is UNMEASURED.
- The host's handler runs under `Oxpd1AgentHostOptions.HandlerBound` = 4 s (`BoundedAgentHandler`): at the bound its
  token is cancelled and the call is a Receiver fault. Until sign-in is wired, `NotWiredAgentHandler`: prompt calls are
  Receiver faults; a sign-out and its repeat are done. The answer types have private constructors and no `Succeeded`
  factory, so no code in the server can build a sign-in answer (read at `Oxpd1AuthenticationAgent.cs`).
- R7: an exception of the body read never leaves the route (400 with no body; nothing written once aborted).
- One project reference (the Agents project); one `Project` entry in each Server lock file; H12's list gains it; the
  published server gains `Datasec.Suite.Adapters.Oxpd1.Agents.dll` and `.pdb` (guards 28/29 -> 30/31).
- Cells A01 to A10 (18 cases); twelve kit mutants re-run by the gate: see VERDICT.

## DISCHARGED (owed lines)
- Gate B2207, owed to L3b: one POST route to `AnswerAsync` with the body stream and content type -- DISCHARGED
  (`ServerHost.cs:82`, `Oxpd1/AgentRoute.cs:30`; A01, A03). The 1 to 5 s bound -- DISCHARGED for a handler that
  returns its task (`AgentHandlers.cs:13`, `:54`, `:60`; A06, A07), with the limit of finding F2 (a handler that blocks
  before returning its task is not bounded). A repeated sign-out treated as done -- DISCHARGED for the host's handler
  that holds no session (`AgentHandlers.cs:79`; A05); the first slice that holds sessions owns it again. The
  not-aborted cancellation line -- already discharged by the endpoint (gate B2221); the route's 400 also covers it (A08
  `canceled`).
- Gate B2221 R7 (an exception of the body stream passes to the host whatever its type; the host must answer it and
  never log its message) -- DISCHARGED (`AgentRoute.cs:33`, `:38`; A08, A09, A10; gate probe P09: no request value in
  90 captured log lines at Trace).
- Kit B2197's note (the route's address is the one the agent record names) -- DISCHARGED in the README section.

## MUST NOT LEAVE THE LAB (named limit R22, stated plainly)
**This route maps the BARE landed endpoint: no caller check, no device credential read. No build of this host may
leave the lab (no deployment, no customer, no pilot device on a reachable network) until a later L3b slice wires the
checked endpoint (lane AZ-1X's `Oxpd1CheckedAgentEndpoint`, seat X114, branch `b2226/x114-oxpd1-callback-credential`)
onto this route.** Until then any client that reaches the address over HTTPS can call it; its answers sign nobody in.

## Owed to the next L3b slices (new from this gate)
1. (F1) **Forwarded headers.** No code of the host reads a forwarded header, but the framework adds its
   forwarded-headers handling when the configuration key `FORWARDEDHEADERS_ENABLED` is true (gate probe P01, set on the
   command line: a plain-HTTP POST with `X-Forwarded-Proto: https` then reached the handler, 200; default host 403 on
   all five header shapes). The same key as the environment variable `ASPNETCORE_FORWARDEDHEADERS_ENABLED` is the
   framework's documented form (UNMEASURED here). This turns `IsHttps` true for every HTTPS-only route of the host, the
   landed OXPd 2 routes included. The slice that wires the device credential must pin, by a cell, that the host's
   HTTPS rule does not follow a forwarded header, or the deployment must be recorded as never setting that key without
   a known-proxy list. No deployment of the host exists at `171e1be4` (`deploy/azure/main.bicep` declares no host).
2. (F2) **A handler that blocks before returning its task is not bounded** (gate probe P07: a handler that held its
   thread 1.5 s under a 300 ms bound was answered 200 `Continued` after 1.55 s, its token never cancelled). The bound
   starts only when the handler returns its task. The sign-in handler of slice 3 must never block before it returns,
   or the bound must start the call on another thread. The README line "a handler that does not read its token keeps
   running after the bound; the route answers without it" is true only for a handler that returns its task first.
3. (F3) Two mutants no cell turns red (gate mutants, VERDICT): the request's abort token not handed to the endpoint,
   and the bound's token not linked to the request's. Slice 2 or 3 should add the cell (an aborted request cancels the
   handler's token at once).
4. The body read has no bound of the host's own: Kestrel's minimum data rate ended an unended body at 5.6 to 6.0 s
   (400, no body, gate probe P03), past the 4 s handler bound; a body trickled at 300 bytes a second held the call
   12 s with no answer (a 60000-byte body at that rate holds it about 200 s).
5. `HandlerBound` has no validation: a registration of -1 ms (infinite) removes the bound; -2 ms or 60 days make every
   call a Receiver fault (P07). No configuration reads it today.

## Not built (the kit's D2, unchanged)
The Entra wiring (settings, the Entra HTTP client without redirect or default Authorization header, the secret
credential, the refresher in place of the not-wired one, the sign-in's pending bound sized to the fleet; gate B2194's
L3b items) and gate B2196's L3b items (`MyDriveFiles` with its download client, F1, F2, F4, F5); the sign-in start and
redirect routes with an authenticated, rate-limited caller; the handler that answers from sign-in state; the device's
credential on this route (lane AZ-1X); the registry and its connection string; the HID report event route.

Nothing here ran against a device, a tenant or a Microsoft host, and no client id, credential or sign-in appears in it.
