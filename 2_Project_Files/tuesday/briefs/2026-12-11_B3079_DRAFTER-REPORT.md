STARTABLE: kit A (B3079A, X479) YES once S4 answers Q2, Q7, Q8; kit B (B3079B, X481) YES once S4 answers Q2. They run in PARALLEL: kit B uses only BASE types.

# B3079 DRAFTER REPORT: kit C redrafted HP's way, plus the card-report callback route (re-commission, Tuesday s559)

Drafter B3079 (the second one; the first ran in s558 and left no file: `ls` of `2026-12-11_B3079*` before writing showed only the commission). Written Fri 11 Dec 2026 20:08 AEDT (`date`). Files written: the two kits, their `.measured` sidecars, this report. The old kit B3069A and every file of it are untouched.

## BLUF
1. **Kit A** `2026-12-11_B3079A_SEAT-X479_oxpd-flow1-card-trigger-handler.md` (68 lines, 26054 B, sha256 61e4ff25a8791293). This is HP's way. On the owned-accessory trigger the handler answers HidStopReading, HidClose, HidOpen and HidStartReading. HidStartReading carries our card-report callback (HP's schema requires it: actiondomain.xsd:1023) and a fresh random serverContextId. The card arrives at that callback (`HidReportAsync`) and is decoded only when the serverContextId matches. The next HID trigger answers ONE `ReserveAuthenticationContext` (D3). The completion is honoured only when its id equals the id the endpoint issued (B3072 item 3; cells CT08, CT15). That needs one small change to the endpoint (SPEC 0): the id is now made before the handler is asked. `decoder.Observe` is called on every reader start and revoke, and sessions are capped at the decoder's 64 (K11/K15b).
2. **Kit B** `2026-12-11_B3079B_SEAT-X481_oxpd-flow1-card-report-callback.md` (61 lines, 14687 B, sha256 378faea6f29f2387). The route needs a line in `ServerHost.cs`, which kit A must not touch, so it is a second kit as the commission says. The route is `POST /oxpd1/accessories/card-report`. It is mapped, but the shipped host is OFF (404 before any read). A host that turns it on passes in a credential set and a handler.
3. **Where the seam stays.** It is OFF every route. The callback route is kit B's own, and it is off by default. Neither kit registers the handler on the action route: that is the wiring lane, not drafted here.
4. `stamp_check.py` passes for both kits in launch and stamp mode (rc 0; A: 34 of 34 claims measured; B: 17 of 17; read list ranged, A 38220 B read whole, B 117365 B total).

## FACTS RE-MEASURED (instrument; control)
- Main: `gh api -X GET repos/datasecau/OXPd_2/commits/main`: 49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445 at 19:56:00, and the same at 20:08:18. Open PRs: 0. Tarball: 1249 files.
- `compare/111a6156...49ed8c93`: 3 commits, 42 files. Filtered to Agents, Oxpd1 and ServerHost paths, the only one is `src/Datasec.Suite.Server/ServerHost.cs`. So every AG pointer of kit B3069A still holds.
- Blobs (`git hash-object` on the tarball; for ServerHost and AR, equal to the contents API `.sha`):
  - AR `327b6a59e4`, SRM `f5f2470b8d`, ATY `531f913c0b`, AEP `179f65fb79`
  - SH `63ad0c9cae`, Accessories README `8cd6624b22`
- Refs:
  - `matching-refs/heads/b3079` 0 and `heads/b3069a` 0 (control `heads/b3050a` 1)
  - `.tools/` holds no `b3069a-x479`, `b3079a` or `b3079b` folder (control: `b3069b-x480` listed)
  - names in the project Briefs: x479/x481 0, x480 2 (control)
  - `2026-12-11_*` files naming X481: 0
- Every `file:line` in both kits was printed by `awk NR==` over the tarball before writing (the pointer table is in this session's output; the sidecars hold the literal ones).
- Census, both kits (written in each): 0 hits with controls that fired.
  - The cell prefixes `SG` (taken, `UniversalPrint.Tests/Registration/SignerTests.cs`) and `CR` (taken, `ScanResultRoutesCellTests.cs`) were in use at this main.
  - So kit A's security cells are renamed SG -> **SX**, and kit B uses **CK**.
- Partition program (`/private/tmp/claude-501/s/285198160596/scratchpad/b3079/tools/part.py`): over both OWNED lists against X477, X478, X480 (paths from their kits), the records files and kit B's read-only list, "RESULT hits 0". The planted `ServerHost.cs` into X479 and `AG/Action/README.md` into X481 gave "RESULT hits 4" (FIRED).

## D-LINES (decisions the drafter made)
- D1: kit C's `HidReadReportAction` path is dropped (B3074 D1: HP never uses it; the bytes come to the callback). `Oxpd1HidReadResult` and `TryReadHidRead` are gone.
- D2: ONE class serves both interfaces, so one lock holds one session table. `Oxpd1CardTriggerHandler` implements `IOxpd1ActionHandler` (the triggers and completion) and `IOxpd1AccessoriesCallbackHandler` (the callback).
- D3: there is no time limit on a reader session. Only a held card expires (`cardLifetime`, default 10 s, 1 s to 2 min), and the reserve it started expires with it.
- D4: the callback is checked by a per-start credential from the handler's own `Oxpd1CallbackCredentials`, over a private in-memory hash store. It is issued into HidStartReading's `networkCredentials` and forgotten on revoke. This is Q7 for Tuesday (security).
- D5: the card value reaches a new sink with the reserved `authenticationContextId`: `IOxpd1CardReservedSink.CardReservedAsync(read, authenticationContextId)`. This closes B3074 D7 inside the library.
- D6: on `ContextResent` the handler also restarts the reader. It calls `Observe` with a `ContextCreated` event so the ordinal restarts at 1, as HP's Stop/Close/Open/Start does (B3074 D14).
- D7: `MaxSessions` equals `Oxpd1CardDecoder.MaxReaders` (64). A reader opens only for a session-matched event, so the decoder cap cannot be used up by device-chosen serials (B3073 K11 N1, K15b (vi)). This is Q8 for Tuesday.
- D8: the endpoint change (SPEC 0) is in kit A. `AG/Action/**` is kit C's own turf in every other kit's partition. Kit A owns 9 paths: 4 M, 5 A.
- D9: kit B depends on no kit A type (`On(Oxpd1CallbackCredentials, IOxpd1AccessoriesCallbackHandler)`, both at BASE), so A and B run in parallel. Their cells use a test-local recording handler.
- D10: the cell count is computed. A: 26 (CT03 2, CT05 5, 14 CT Facts, 5 SX). B: 6. Red-first for A predicts 25 red and CT14 green (SPEC 0 is real code, not a stub).

## FOR TUESDAY
1. **[SECURITY] Kit A Q7.** The card-report password goes inside an Action operation payload (`HidStartReadingAction.callback.networkCredentials`). That goes against AR:22 "no builder takes a password". Default (a) is NOT applied. The alternative (b) is HP's demonstration: no credential, so anyone who can reach the route could post card bytes for a session. Also check whether `SO/AgentFrameRecorder.cs` (a frame recorder at BASE) could ever record an Action REPLY body once the wiring lane registers the handler. Not read by the drafter: UNMEASURED.
2. **[SECURITY] Kit A Q2** (carried): the one reserve, once wired, starts a sign-in on the device.
3. **[SECURITY] Kit A Q8:** 64 sessions per server; the 65th device gets no card until a revoke or a restart.
4. **[SECURITY] Kit B Q2:** the route is mapped on every shipped host, answering 404 while off. That adds a public POST path, against the product owner's 2026-12-09 word that keeps this off the route until after Fri 18 Dec.
5. **CONFLICT for the product owner.** His 2026-12-11 card (`datasec-oxpd-card-tap-callback-correction-1211` = a) puts this path in Sunday's 1pm test (`datasec-oxpd-sunday-test-time-1211` = b). His 2026-12-09 word holds the seam off every route until after Fri 18 Dec (kit A Q4). For Sunday to exercise this path, someone must: (i) land kits A and B; (ii) build and land a wiring lane (seam on, handler on the action route, `Oxpd1CardReportHost.On`, the `IOxpd1AccessoryContexts` filler); (iii) deploy that to whatever host the device calls. Every one of those steps needs his word.
6. **S8 shared file:** kit B edits `src/Datasec.Suite.Server/ServerHost.cs`, which was lane X470's fence (PR 309, landed, not live). Check the B3080 kits for any ServerHost edit before both launch.
7. **The context id has no filler** (kit A Q1, carried). The only real filler measured is the legacy `OwnedAccessoryEvent`. It needs a `RegisterOwnedAccessory` registration (kit B3069B Q2: not built anywhere). Without it, no reader is ever started on a device.
8. **Seat ids.** X479 is reused for kit A (B3069A never launched; its lane folder is absent). X481 is new and named nowhere else.

## UNMEASURED
- Every device behaviour, and the frames of every trigger, operation, callback and completion.
- Whether a device accepts four operations in one answer.
- Whether it posts HidReportEvent to the HidStartReading callback with the given `networkCredentials` as HTTP Basic.
- Whether the HID trigger fires after HidStartReading (B3074 Q5 items 1-3).
- Whether the HID trigger's own serverContextId is ours (kit A Q3: read, not compared).
- The Reserve result's root name (Q5; HP's demonstration differs from its schema).
- Whether `Guest:` is accepted.
- None of the frozen code was compiled (no build by the drafter).
- Every predicted count and red set is PREDICTED.
- `HostRig.StartAsync`'s `also` replacing a registered singleton was read, not run.

## WHAT SUNDAY'S 1PM DEVICE TEST MUST CHECK FOR THIS PATH (only if items 5(i)-(iii) are done and the product owner allows it)
1. `GetActionServiceProfile` lists `HidReportEventTrigger`, `OwnedAccessoryEventTrigger` and the four HID actions.
2. On reader plug or resend, an `OwnedAccessoryEventTrigger` reaches `/oxpd1/agents/action` and our answer of four operations is taken (the completion arrives, no fault).
3. The device POSTs HidReportEvent to `/oxpd1/accessories/card-report` with the Basic credential we issued (202), and its serverContextId equals ours. Capture one frame.
4. A tap gives a `HidReportEventTrigger` AFTER the callback, and our ONE reserve completes with a `ReserveAuthenticationContextResultPayload` (capture the root name).
5. The completion's `actionOperationId` equals the id we issued, and one card reaches the sink.
6. A second tap gives a second, separate reserve. A revoke (unplug) stops the callback (401 after Forget).
7. Record the frames, with no card value, password or serial in any log.

DRAFT B3079: DONE
