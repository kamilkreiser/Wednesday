# FOR RECORDS: gate B2230 (lane L1x, OXPd 1.x context calls, ROUND 2 OF 2)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **Lane L1x (plan r2 row C12) round 2 DONE when the squash lands** (RELAYED from the kit's FOR RECORDS, confirmed by
  this gate's reads and runs): the context calls carry HTTP Basic `guest` with a fixed, non-secret value of the module
  (`Oxpd1Client.GuestPassword` = `oxpd-guest`) and read no setting, so the device administrator password no longer
  travels with them (the echo calls unchanged); a reserve whose returned id the client's mask changed ends
  `MalformedAnswer` with no id and no undo, and no path throws after a request left but the caller's own cancellation,
  which throws `Oxpd1ContextCanceledException` carrying the undo (one before the send sends nothing); a device fault
  code is shown with the call's own ids replaced; the strict reader keeps .NET's default bound on characters from
  entities (10,000,000, MEASURED by this gate) and names `DtdProcessing.Prohibit` as the guard. Cells N11 to N15 (13
  cases) and N07 changed; fifteen mutants turn them red (re-run by this gate on the rebased head). Against a stub only:
  whether an M577 accepts this guest value for the six calls is UNMEASURED.

## Round-1 findings: discharge (this gate's grades in VERDICT.md)

- B2210 F1 (a masked reserve id threw after the send): DISCHARGED. `ReturnedId` takes the id only while
  `Oxpd1ContextCatalogue.IsNonce(result.Answer?.Value)` (`Oxpd1Context.cs:336`); `Finish` ends it `MalformedAnswer`
  (`:319`-`:321`); N13 masked-tail / masked-whole green; mutants `mMaskedIdTaken`, `mNonceChars` and the gate's
  `gMaskedStaysAnswered` red N13. The trigger is also closed at its root: the mask's two values (`oxpd-guest` and its
  Basic form) each hold a character no nonce can hold (N11, gate `gGuestPasswordAlnum`).
- B2210 F2 (the guest credential carried the admin password's value): DISCHARGED for the six context calls (gate probe
  GA1: 12 of 12 executed calls, setting holding the admin value or null, password half the fixed value, admin value
  False, setting reads 0). The fixed value is a COORDINATOR DECISION (D1, Q1 "a"), not a value HP gives: HP's committed
  descriptions say only "either guest or device administrator credentials ... Invalid credentials will result in a 403
  response"; "password={anything}" is in no committed contract file (it is HP's test-service specification, RELAYED).
  The echo calls still send the setting their caller names (R15, OX-B's lab names a guest-only setting).
- B2210 F4 (a caller cancellation in flight threw with no undo): DISCHARGED (N14; gate probes GB1, GB2, GB4).
- B2210 F6 (a fault code carried a context id): DISCHARGED for the call's own context id and agent id (D form) in a
  code of at most 256 characters (N15, `mFaultIdKept`, gate `gFaultCaseKept`, `gAgentIdFormN`); open in other forms
  (below).
- B2207 F2 (`MaxCharactersFromEntities = 0` in `Oxpd1Soap.cs`): DISCHARGED in this module (`ReaderSettings()`, no
  such line, N12, `mEntityNoLimit`, `mDtdParse`, gate `gReaderUnused`). STILL OPEN in the agent host:
  `src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs:407` at main d483f570 (R19; X106's lane, not
  this one).

## Open after this round (none blocks; for the coordinator)

1. A device fault code longer than 256 characters is cut by the client BEFORE the ids are replaced, so a part of an
   id that straddles the cut stays in `FaultCode` and the result's `ToString` (gate probe GD1: 16 characters of the
   accessory id kept). Also not replaced: the agent id without dashes (R13), an id split by the device, the server
   context id and the callback address of a start of reading. Fix shape (one line, OX-A or a later L1x item): replace
   the ids before the cut, i.e. hand `WithoutIds` the uncut code, or cut after the replace.
2. The client's record file holds the context ids and the agent id (R14, unchanged; gate probe GD2: the reserved id
   and agent id present, neither the admin value nor the fixed guest value nor its Basic form).
3. The echo calls' guest value (Q1 d) and the writer's cancellation form (R18): later OX-A / OX-B items.
4. The module README's "The password. It is read at each call from the setting `AdminPasswordSetting` names"
   (`README.md:125`) no longer holds for the context calls (Q6 kept the README unchanged; OX-A's file).
5. L1d (device run): whether the M577 accepts `guest` with `oxpd-guest` for the six; a 403 there is Q1's cost
   (`Forbidden`, applied No), then Q1's alternative b (a separate optional guest setting) is the fallback.

## Owed to lane L1 (the agent host)

- The host catches `Oxpd1ContextCanceledException` (or any `OperationCanceledException`) from an executed call and
  sends its `Undo` (a dry run until its `Execute` is set): the close of an open, the stop of a start; a reserve's carries
  none (no id read). A cancellation the host sees before the send is a plain `OperationCanceledException` and nothing
  was sent. A canceled exception may also come when no byte left (gate probe GB4: 12 of 60 race runs threw the derived
  type with 0 requests seen): the undo is then harmless by HP's text (`IllegalOperation`), conservative by design (R17).
- A disposed client: in flight the call ends `TimedOut`, applied Unknown, with its undo (GB5); an executed call on an
  already disposed client throws `ObjectDisposedException` before any request (GB5, 0 requests).

## Hand-off to lane L6 (seat X110, launches only after this lands)

L6's kit must re-read at its stamp, from the squash of this head (tree d42775db on main 171e1be4, as the gate measured it):
- the sender shapes: `Oxpd1Client.SendContextGuestAsync` (`Oxpd1Client.cs:166`, fixed `GuestPassword`, no setting
  read, no `NoCredential` branch) beside the unchanged `SendGuestAsync` (`:148`, reads `AdminPasswordSetting`),
  `SendAdminReadAsync` (`:129`) and `SendWriteAsync` (`:110`); a scan-client call must pick its sender and credential
  explicitly (admin for a write) and must NOT reuse the context sender;
- the guest constant `GuestPassword = "oxpd-guest"` (`Oxpd1Client.cs:38`) and that it is in every guest context
  request's mask list (so a scan answer holding that text would be masked as a password);
- the end shapes: `Finish` / `UndoOf` / `ReturnedId` / `WithoutIds` (`Oxpd1Context.cs:316`, `:341`, `:335`, `:351`),
  the cancellation form (`ThrowIfCancellationRequested` before the send, `Oxpd1ContextCanceledException` after, `:298`
  to `:307`), and the fault-code rule (the call's own ids replaced by `[removed:id]`, ignoring case, AFTER the client's
  scrub and 256 cut: open item 1 above);
- the reader: `Oxpd1Soap.ReaderSettings()` (`Oxpd1Soap.cs:101`), `Parse` reading with it; no
  `MaxCharactersFromEntities` line may come back (`checks_l1x2.py` check 10 is the form);
- the totals: main's own push-run totals after this landing (2929 / 825 on 171e1be4 if nothing else lands first).

Nothing here ran against a device or a tenant.
