## Why

The card sign-in of the design on an OXPd 1.x device starts when the device sends its owned card reader's
`HidReportEvent` to the server. Every device callback must present that device's own secret (the architecture's
per-device callback credential), never be known by its address. This change adds the first slice of the card path: the
endpoint that takes HP's two accessories callbacks, and only behind the device's callback credential. Nothing here
decodes a card, reserves a context or signs anyone in; nothing has run against a device or a reader.

## What changed (5 new files, no file changed)

All under `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/` and
`tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`. No project, lock, props, slnx or workflow file; no
package and no project reference.

- `Oxpd1CheckedAccessoriesEndpoint.cs`: the one public way in takes `Oxpd1CallbackCredentials` and a handler factory
  per device. `AnswerAsync` calls `TryVerify` FIRST: a refused caller gets 401 and the fixed Sender fault "the caller
  is not a registered device" (the host sends `Oxpd1CheckedAgentEndpoint.Challenge`), with no byte of the body read
  and no handler asked. A passed call is read as one SOAP 1.2 request of `HidReportEvent` or `OwnedAccessoryEvent`
  with the landed strict parser, every value checked against HP's committed `accessories.xsd` (digits-only ids, the
  schema's bounds), handed once to the handler of THAT device, and answered 202 with an empty body (HP's two
  operations have an input and no output). Faults keep the landed agent's statuses: 400 Sender, 500 Receiver or
  MustUnderstand, each with a fixed English text.
- `Oxpd1AccessoriesEvents.cs`: the event types; `DeviceKey` is always the credential's, never a value of the body.
  No `ToString` holds a key, an id, a serial number or a report byte.
- `README.md`: what the folder does, its rules and its limits.
- `AccessoriesCallbackTests.cs` (cells C01 to C12, 50 cases) and `FakeCardReader.cs` (a reader that exists only in the
  test project), over the landed credential fakes.

## What proves it

- The agent test executable `Total: 145, Failed: 0` (95 plus 50); the whole solution on this branch (one commit on the
  current main) `total: 3069`, `failed: 0`; locked restore and build with 0 warnings; release guards unchanged.
- Eleven mutants (the credential check skipped, the device taken from the body, the action unchecked, either committed
  action refused, the serial bound, empty data, the context id, the Receiver fault, the cancellation filter, the 202,
  an empty report list), each turning its expected cells red.
- A probe of a passed credential whose body's serial number and server context id name ANOTHER device: the event
  still carries the credential's device key and reaches only that device's handler.
- Repository rules, the build tests, the secret scan and the word checks clean.

## Named limits

- How an OXPd 1.x device frames either callback, whether it presents its credential at the first call or after a 401,
  and how it treats 202, 400, 401 or 500 is not measured; every cell runs against a fake reader.
- The ordinal's order, lost events and the read window are not checked here (a later slice, with the cards library).
- The reading is stricter than HP's schema for some forms (a sign or white space around a number), and looser for two:
  an attribute on an element of the event is read past, and the timestamp is checked for its length only, not read as
  a date and time; neither puts a value in the event.
- The host does not wire this endpoint yet, and the bare `Oxpd1AuthenticationAgentEndpoint` still answers any caller:
  a card sign-in's pre-prompt answer must go through `Oxpd1CheckedAgentEndpoint`.

Nothing here ran against a printer, a reader, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
