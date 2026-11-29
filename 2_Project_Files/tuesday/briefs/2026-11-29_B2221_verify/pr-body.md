## Why

The OXPd 1.x authentication agent endpoint (`Oxpd1AuthenticationAgentEndpoint.AnswerAsync`) promises that no
exception's text leaves it. One path broke that promise: a cancellation the host's handler threw while the request
itself was NOT cancelled (for example a time-out of the handler's own HTTP call) passed out of the endpoint as an
exception, carrying the handler's text, and the device got no SOAP answer. This change answers it as a Receiver fault.
It also adds cells for four shapes the endpoint already refused but no cell pinned. Every choice in it (the fix in the
endpoint's catch filter, the one landed cell row whose expectation flips, the rows chosen) is the coordinator's.

## What changed

Two files, both modified; no project file, lock file, package or other line changes.

- `src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs`: the handler's catch filter becomes
  `catch (Exception ex) when (ex is not OperationCanceledException || !cancellationToken.IsCancellationRequested)`.
  A cancellation the handler throws (or a canceled task it returns) while the request's own token is not cancelled is
  now a `Receiver` 500 fault with the fixed text `the agent could not answer`. Only a cancellation while the request's
  own token is cancelled (the host aborted the exchange) passes to the caller, as before. The method's summary says so.
- `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/AuthenticationAgentTests.cs`: G07 is renamed to state the rule. Its
  `handler-canceled` row now expects a Receiver fault (it pinned the old behaviour). Two rows are added: a handler's own
  `TaskCanceledException` carrying a detail (Receiver, and the detail is in no answer) and an aborted request (passes).
  Five rows pin shapes that were refused already: text beside the operation in the SOAP body and a header block marked
  `mustUnderstand="1"` (G05); a child element inside a value whose joined text is a valid id, and a server context id
  beyond the Basic Multilingual Plane (G06); a failure message beyond that plane (G08). 7 new cases.

## What proves it

- The agent test executable `Total: 51, Failed: 0` (44 before). On this change built over the current main, the whole
  solution `total: 2801`, `failed: 0`, locally and (as 2746 over the branch's own base) on both hosted legs. The
  release guards are unchanged (28 and 29 files): the published server references no agent project.
- Sixteen mutants of the endpoint each turn their intended cell red (re-run independently: 16 of 16 MATCH, the same
  red rows). Further runs outside the cells: a handler's cancellation of every form tried (no token, another token, the
  request's own token while it is not cancelled, a subclass, a returned canceled or faulted task, its own time-out, on
  each of the three operations) is answered as a Receiver fault with no detail in the body or in `ToString`; an aborted
  request's cancellation passes on each operation; a request cancelled after the handler answered still gets its
  answer.
- Secret scan and word scan clean over the added lines and the message.

## Named limits

1. An exception thrown by the request's body stream while it is read (before the handler is asked) passes to the
   caller whatever its type, a cancellation among them, also when the request's token is not cancelled, with its own
   message. The host maps the route and must answer such an exchange itself and never log the message.
2. A cancellation the handler throws while the host has aborted the request passes as a cancellation even when it is
   the handler's own (its message can carry the handler's text): the host has no exchange left to answer.
3. An `AggregateException` that wraps a cancellation is a Receiver fault, also when the request was aborted. A
   non-cancellation thrown while the request is aborted is also a Receiver fault; no cell pins that case.
4. A request cancelled after the handler has answered is still answered (the endpoint does not look at the token again;
   whether the host sends it is the host's).
5. Unchanged from the first slice: no answer is `Succeeded`; no caller check, route or TLS; no time bound on the
   handler; the request's message id is echoed as `RelatesTo`; how a device frames these calls is not measured; the
   strict reader's `MaxCharactersFromEntities` stays `0` (no DTD is accepted, so no entity is declared).

## Who decides

The coordinator lands this pull request (squash, pinned to the reviewed head). Nothing ran against a device, a
printer, a tenant, Azure, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
