# FOR RECORDS: gate B2221 (lane L1 slice 1, the OXPd 1.x authentication agent, round 2 of 2)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **Lane L1 slice 1 round 2 DONE when the squash lands:** `Oxpd1AuthenticationAgentEndpoint.AnswerAsync` answers a
  cancellation the handler throws while the request's own token is NOT cancelled as a `Receiver` 500 fault with the
  fixed text `the agent could not answer` (the catch filter, `Oxpd1AuthenticationAgent.cs:386` at the head); only a
  cancellation while the request's own token IS cancelled passes to the caller. Seven new cases (agent executable
  44 -> 51); 16 mutants (gate re-run: 16 of 16 MATCH, red rows identical to the seat's). (RELAYED from the kit's FOR
  RECORDS, confirmed by the gate's own runs.)
- **The flipped G07 row (on purpose):** `handler-canceled` (a handler's `OperationCanceledException` with the request
  not cancelled) was `ThrowsAnyAsync<OperationCanceledException>` in round 1 and is now a `Receiver` fault with no
  detail; G07 renamed `G07_a_handler_that_fails_is_a_receiver_fault_with_no_detail_and_only_an_aborted_request_passes`
  (cell label `AuthenticationAgentTests.G07` unchanged). New G07 rows `handler-timeout` (Receiver) and `request-aborted`
  (passes).
- **DISCHARGED from gate B2207:**
  - F1 (Minor): DISCHARGED (the filter at `:386`; G07 `handler-canceled` and `handler-timeout`, red under
    `mCancelPasses`; `request-aborted` red under `mAbortCaught`).
  - F4 (Info, four unpinned properties): DISCHARGED for all four (`body-text`, `must-understand-1`, `value-child`,
    `server-astral`, plus `message-astral` for R16's other half; each red under its gate-derived mutant).
  - B2207 FOR-RECORDS owed line to L3b "catch an `OperationCanceledException` that `AnswerAsync` lets through when the
    request was NOT aborted": DISCHARGED (the endpoint does it).
  - B2207 FOR-RECORDS owed line to a later slice "cells for `mustUnderstand="1"`, text beside the operation in the body
    and a child element inside a value": DISCHARGED.
- **STILL OWED (unchanged by this round):**
  - B2207 F2: `MaxCharactersFromEntities = 0` (now `Oxpd1AuthenticationAgent.cs:407`; the same line at the landed
    `Oxpd1Soap.cs:104` on main 43edfe24) means no limit in .NET; `DtdProcessing.Prohibit` is the guard (`mDtdAllowed`
    re-proved). The coordinator's Q3: not in this pass.
  - B2207 F3: the request's MessageID echoed as RelatesTo (by design). F5: shapes outside HP's schema that reach no
    value (named limits).
  - To L3b (the host wiring): one POST route to `AnswerAsync` with the body stream and content type; the 1 to 5 s
    bound on the handler; a repeated sign-out treated as done; **an exception thrown by the request's body stream while
    it is read passes to the host whatever its type, a cancellation among them, also while the request's token is not
    cancelled** (R7; MEASURED by the gate's probe r7a to r7c; the host must answer it and never log its message).
  - Named limits of this round (gate VERDICT.md, Info): a handler's own cancellation that coincides with an aborted
    request passes as a cancellation, its message (which can carry the handler's text) with it; an
    `AggregateException` wrapping a cancellation is a `Receiver` fault even on an aborted request; a non-cancellation
    thrown while the request is aborted is a `Receiver` fault, and no cell pins it.
  - For lane L1d (the first device run): unchanged from B2207 (content type, addressing version, encoding, `Action`
    white space).
- Nothing here ran against a device, a printer, a tenant, Azure, a Microsoft host or HP.
