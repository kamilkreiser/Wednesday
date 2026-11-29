## Why

The OXPd 1.x context calls (the sign-in reserve and release, and the open, start reading, stop reading and close of an
HID accessory) landed with four open points: the guest credential carried the value of the client's device
administrator password setting; a reserve whose returned id the client's mask changed threw after the request was
sent; a caller's cancellation while a request was out threw with no undo; and a device fault code was passed on with
the call's own ids in it. The strict answer reader also carried `MaxCharactersFromEntities = 0`, which in .NET means no
limit, under a comment that said "no entity expansion". This change fixes all five in the same module.

## What changed (four files modified, none added, deleted or renamed)

- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs`: `internal const string GuestPassword = "oxpd-guest";` and an
  internal `SendContextGuestAsync` that sends HTTP Basic `guest` with that fixed value and reads no setting. The echo
  sender `SendGuestAsync` is unchanged.
- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Context.cs`: `CallAsync` sends through `SendContextGuestAsync`; a token
  canceled before the send throws a plain `OperationCanceledException` and sends nothing; a cancellation while the
  request may be out throws the new public `Oxpd1ContextCanceledException : OperationCanceledException`, whose `Undo`
  is the call's undo (a fixed message, no inner exception). The end moves into `Finish`: a reserve's id is taken only
  while the client's answer is still HP's `common:Nonce`, else the reserve ends `MalformedAnswer` with no id and no
  undo; the undo is built by one helper `UndoOf`; a fault code has the call's own context id and agent id (D form)
  replaced by `[removed:id]`, ignoring case.
- `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Soap.cs`: the reader's settings move into `ReaderSettings()`; the
  `MaxCharactersFromEntities = 0` line is removed, so the reader keeps .NET's own bound; `DtdProcessing.Prohibit` is
  named as the guard.
- `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ContextTests.cs`: N07 no longer has a missing-setting row and asserts that
  no setting is read; new cells N11 to N15 (13 cases).

## The choices (each the coordinator's)

- The guest password half is a fixed, non-secret value of the module, never a setting's value, so the device
  administrator password no longer travels with a context call. The committed service descriptions admit "either guest
  or device administrator credentials" for all six; the value "{anything}" for guest's password is HP's test service
  specification's (HP's SDK documents, not committed here). The value holds a character outside the nonce alphabet,
  so the client's mask can never change a context id.
- A cancellation is reported conservatively: one that came before any byte left, once the send has started, is still
  reported as "may have taken effect", with its undo.
- The echo calls, the module README and the writer are unchanged.

## What proves it

- N11 (the fixed header whatever the setting holds, the setting read 0 times), N12 (the reader's settings and a
  declared entity refused, with its control), N13 (a masked reserve id ends malformed and never throws), N14 (the
  cancellation before and after the send, the undo and the message), N15 (fault codes with the call's ids).
- Fifteen mutants turn their cells red; the whole solution and both hosted legs are green.

## Named limits

- Whether a printer accepts `guest` with this value for any of the six is not measured (the service descriptions say
  "Invalid credentials will result in a 403 response"; a 403 would end each call `Forbidden`, not applied).
- A fault code longer than 256 characters is cut by the client before the ids are replaced, so a part of an id that
  straddles the cut stays; an id in another form (the agent id without dashes, an id split by the device), the server
  context id and the callback address are not replaced.
- The client's record file holds each envelope as sent, so it holds the context ids.
- The echo calls still send the setting the caller names; the writer's executed calls under a caller cancellation keep
  their form; the agent host's own reader still has `MaxCharactersFromEntities = 0` (another project).

Nothing here ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
