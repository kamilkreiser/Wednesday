# VERDICT X484 Reader A (commission B3101, shape of B3075; kit B3084A; branch b3084a/x484-oxpd-flow1-accessory-registration @ 76bcd833)

Reader A, model Opus. Read verbs only. Clocks printed by `date`: start Fri 11 Dec 2026 23:35:23 AEDT, write 23:39:57 AEDT. No build, no test run, no fetch, nothing written under `!CODING`. GitHub GET only, under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. The head's 8 files were read as raw blobs by contents GET at 76bcd833 into my own scratchpad. Their `git hash-object` values equal the commit's file shas: bc1a41106e, 12c4bae9c1, 70b22bb9e0, 50301beac9, 398240ff20, 58cd450d96, 2c1c0bfedd, d02cd29b49. Read whole: both commissions, the kit (75 lines), REBASE-RECEIPT, the B3093 rulings (incl. ROUND-2), B3094, the B3084 drafter report, STATUS (33 lines, last `READY B3084A-X484: 76bcd833...`) and the project CLAUDE.md.

## Subject, re-read by GET (23:35:44 to 23:35:53 AEDT)
- main = 3192d24621bd9a7d5d2374b55628522080c082fb. `compare main...76bcd833`: status ahead, ahead 1, behind 0, merge base 3192d246. Branch head = 76bcd83366b6bd77fa0de89a7b2e3859f5de7b42.
- Files (8, all `added`, 1894 insertions):
  - `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1OwnedAccessory.cs` +211
  - `src/Datasec.Suite.Server/Oxpd1/OwnedAccessoryContexts.cs` +127
  - `src/Datasec.Suite.Server/Oxpd1/OwnedAccessoryRoute.cs` +226
  - `src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterOwnedReaderVerb.cs` +334
  - `src/Datasec.Suite.Server/Oxpd1/SecretStoreAccessoryHashStore.cs` +64
  - `tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs` +195
  - `tests/Datasec.Suite.Server.Tests/Oxpd1OwnedAccessoryCellTests.cs` +398
  - `tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs` +339
  These equal the kit's OWNED PATHS (kit:36; lane `gate/owned_x484.txt` and `gate/staged.txt`: 8 A, the same set). No csproj, lock, solution or existing file changed.
- Check-runs on 76bcd833: windows, rules, linux and secret-scan all `completed success` (12:22-12:32Z). There is no CodeQL check on a branch push, as the commission says.
- Commit 76bcd833: one parent 3192d246; author = committer = the repo's configured identity. The commit message (GET) is byte-equal to the lane's `scratch/commit_msg.txt` (cmp 0).
- **Slip (c), checked by GET:**
  - dcfff6d4 exists: one parent 4d170877, the same 8 paths.
  - All 8 of its blob shas EQUAL 76bcd833's. Nothing was lost; the rebase changed only the parent.
  - `branches-where-head` of dcfff6d4: empty. `pulls` of dcfff6d4: 0.
  - `matching-refs/` over all refs: the only b3084 ref is `refs/heads/b3084a/x484-oxpd-flow1-accessory-registration` at 76bcd833. Tags: 0.
  - Conclusion: no ref points at dcfff6d4.
- Open PRs: one, #314 (X481, `b3079b/x481-oxpd-flow1-card-report-callback`, 01d2df5a, base 3192d246).

## Findings by severity
- **Blocker:** none.
- **Major:** none.
- **Minor 1: two test-class comments overclaim "SYNTHETIC".**
  - `OwnedAccessoryRegistrationTests.cs:11` says "Every serial, address, user name and password is SYNTHETIC". But the cells use the address `127.0.0.1` (`:167`) and `https://127.0.0.1:7627/x` (`:91`).
  - `Oxpd1RegisterOwnedReaderVerbTests.cs:16` says "Every serial, address, pin and password is SYNTHETIC". But `DeviceHost = "127.0.0.1"` (`:25`) and the PrinterUri is `ipps://127.0.0.1:631/ipp/print` (`:266`).
  - The values are loopback, so nothing real is exposed. The comments are still untrue as written, against kit HOLDS ("visibly synthetic values (a `synthetic-` or `SYNTHETIC` prefix)").
  - The vendor and product ids 1008:69 and 2520:1040 are HP-demonstration and catalogue numbers. The kit requires an ENABLED catalogue row, so this is unavoidable and not counted.
  - Fix in a follow-up: say "every serial and password", or name loopback as the address.
- **Info 1: the exception path after `Issue` keeps the new hash and prints no OWED line.**
  - Verb `:254-258` then `:280-284`. If `RegisterAsync` throws after `Issue(device.Serial)`, the run prints `failed` and exits 8.
  - The new hash stays in the store and replaces any earlier one. No `OWED unregister-accessory` line is printed, although the device's state is unknown.
  - The kit (SPEC 5) requires only `failed` / 8 here, and RO10 pins that, so this is not a missing check. Carry it to the wiring lane: treat a throw after `Issue` as Unknown (OWED line) or as No (restore).
- **Info 2: the production port is untested.** `Oxpd1OwnedReaderPort` (verb `:38-85`, its record parse and choice (1)) is reached by no cell. The kit names no such cell. `Answer.Elements()` is right for the catalogue: the result element is `GetOwnedAccessoryRecordsResult` (`accessories.xsd:627`), whose children are `OwnedAccessoryRecord` (`:485`), and `Oxpd1Soap.ReadAnswer` returns that result element. A device frame is UNMEASURED.
- **Info 3: device URI normalisation in the foreign-record check is UNMEASURED.** The check compares the device's stored `uri` text with `callback.AbsoluteUri`, ordinal (verb `:248`; choice (5)). If a device normalises the stored URI, our own record reads as foreign and the run exits 14. That fails closed.
- **Info 4: one unnamed member, `ProductionPorts`** (verb `:298-303`, choice (4)). The kit names "a production port" but not this maker. It adds no behaviour and follows the card-reader verb's form. Accepted.
- **Info 5: the mOnByDefault mutant text differs from the kit's wording.** The kit says "`Off` has an endpoint over a fresh set". The mutant (`scratch/mut/specs.json`) builds an endpoint over a store that throws, so OW09 reds on 503 rather than 401. The red set is as PREDICTED either way.
- **Info 6: a loose doc sentence in the verb** (`:96-97`): "an outcome's name, the pair and the exit code only". The lines also hold fixed words and refusal reasons, and no line prints an exit code. True in spirit: no value is printed.
- **Info 7: duplicated route code with X481** (section X481 below).

## 1. Diff against the kit, the rulings and B3094 (Reader A item 1)
- **SPEC 1 `OAR`** matches the kit:
  - The record checks; refusals name the parameter, never the value (`:41`, `:132`).
  - Timeouts 5/5. `ToString` is the type name; the result's `ToString` is the type name + Applied.
  - Registrar soapAction `<ns>/IAccessoriesService/<op>`; body in ACX order with no `serverContextId`; callback children in the common ns, as `Oxpd1Writer.cs:943-956` writes them.
  - Dry run: no setting read, nothing sent, the placeholder in place of the password. Execute: ONE `SendAdminReadAsync` with `moreSecrets` [password] or [], and Applied mapped as the writer maps it.
  - "No retry" holds: the doc of `Oxpd1Client.cs:126-131` at main.
- **SPEC 2 `AHS`:**
  - `diff` against main's `SecretStoreCallbackHashStore.cs` differs ONLY in the doc comment, the class name, the prefix `oxpd1/accessory-hashes/` and the ToString text.
  - The Limits (i) and (ii) are in the top doc comment, with the stamp-correction (5) wording "cannot be read by this server today".
  - `ISecretStore.Put(string, ReadOnlySpan<byte>)` copies, so the verb's `ZeroMemory(before)` after a restore `Put` is safe.
- **SPEC 3 `OAC`:**
  - The `arrivalWait` bound, `MaxEntries` 64 and ONE lock as specified.
  - Put/replace, with a new key dropped at the cap and PulseAll. Revoke removes only when the ids are ordinal-equal. A HidReport keeps nothing.
  - `TryGet`: the B3079A seam signature, `Monitor.Wait` re-checked, empty on false.
- **SPEC 4 `OAR2`:** `Off`/`On`, `Path`, `Category`, `HandleAsync(context, host, logger)`; 404 with no byte read; 403; one Authorization line; the challenge on 401; the ActionRoute exception form; one log template. NOT mapped (verified below).
- **SPEC 5 `RV`:**
  - Verb name and exit codes 16/17. Records, port interface, `RegisterAsync` signature, args and flags.
  - Callback refusal exactly the enrol verb's form (`Oxpd1EnrolPanelKeyVerb.cs:90-100,122-141` at main), with the path = `Oxpd1OwnedAccessoryRoute.Path`.
  - Dry-run lines and order. Execute: UNDO line first, one read, records unread 16, foreign record 14, issue, one register; Yes 0, No restore 17, Unknown OWED 16. Resend: no read, no credential.
  - An exception prints one `failed` line and exits 8. NOT wired.
  - The Limits are in the top doc comment with the corrected wording.
- **Nothing outside the kit** but Info 4 and the seat's declared choices.

## 2. Comments, commit message, product text (Reader A item 2)
- Every doc comment was read against the code and against main:
  - `accessories.xsd` :451 and :497: SerialNumber max 256, may be null.
  - `accessories.wsdl` :285-286: "To match a single accessory that does not have a serial number, use the empty string". This backs `Oxpd1OwnedAccessory.cs:26-27`.
  - The library's 256-character address rule: `Oxpd1Writer.cs:217`.
  - The quoted "Owner" sentence: the kit WHY, ACX:417.
  - The "device key from the credential" claim (`OwnedAccessoryContexts.cs:9-10`): Tuesday s563's reading in kit S1.
  - "NOT mapped" (`OwnedAccessoryRoute.cs:40`) and "NOT in the verb list" (verb `:90`): no existing file changed, and main's A03 cell pins the mapped `/oxpd1` routes.
  - All true, but Minor 1 and Info 6.
- The commit message is true at the head. It holds every item kit Step 7 names, including both Limits with the corrected wording. It ends with a `Co-Authored-By` trailer.
- Scans over the 8 files and the commit message (python `re`):
  - `X4nn` 0 and `B3nnn` 0. Controls `_X484_`, `b3084a/x484` and `B3084A` fire.
  - Non-ASCII 0.
  - `kam|product owner|ruled|ruling|decided|agreed|tuesday|kreiser|first real`: 0 hits in product text. The only "Owner" hit is HP's quoted sentence at `OwnedAccessoryContexts.cs:8`.
- **KNOWN RECORD DEFECT check:**
  - No comment, test name or commit message in this diff quotes or attributes anything to Kam or the product owner. So there is no id to put beside `decision_queue.sh show`, and none was run.
  - STATUS:31's "the first real --execute on any printer is the product owner's word" is NOT in product text: 0 hits for `first real` in the 8 files and the commit message. It lives only in STATUS, and it restates Tuesday's R2 ("needs the product owner's word"), a Tuesday ruling. The PR body below words it as R2 does, as a requirement, not as his ruling.

## 3. Relayed gates (NOT re-run by this reader)
All of these are from STATUS lines 7-18 and 24-26 and the lane logs, read only. Each matches the kit's prediction.
- **Red-first:** 38 of 38 red (10 OE + 28 OW/RO, NotImplementedException). The kit:29 and Step 3 prediction is 38, all red.
- **Green:**
  - Adapters.Oxpd1.Tests 414 -> 424 (+10, kit +10).
  - Server.Tests 1324 -> 1352 (+28, kit +28).
  - 0 warnings.
- **Mutants:** each red set as PREDICTED, measured at 4d170877 and again at 3192d246.
  - The lane's `logs/mut-*.log` (the later round) show `failed: 1` of the target class, and the failing name is the predicted cell:
    - mShowPassword: OE02 (Server classes 0 red)
    - mRevokeAny: OW02
    - mNoCap: OW04
    - mSharedPrefix: OW08
    - mOnByDefault: OW09
    - mLogDevice: OW12
    - mNoForeignCheck: RO05
    - mNoRestore: RO07
  - Each mutant text in `scratch/mut/specs.json` matches its kit name, but Info 5.
- **Whole run:** `whole2.log` total 6531 failed 0. That is 6493 + 38.
- **Rules:** 1286 = 1278 + 8. Main moved, so it is main's 1278 + 8; the kit's 1270 was at 4d170877.
- **Hosted:** `logs/hosted-76bcd833.out` ends `HOSTED 76bcd833...: PASS`.
  - linux total 6531 x2, failed 0, skipped 4.
  - windows total 6531 x2, failed 0, skipped 21.
  - `RULES: clean (1286 files)`, unit 168, floor 168.

## 4. CHOICES INSIDE THE SPEC (1)-(7) and OWN SLIPS (a)-(c), judged by the kit
- **(1) ACCEPT.** An unparsable vendor or product id reads as unanswered: exit 16, nothing issued. Stricter than SPEC 5, fails closed. Untested (Info 2).
- **(2) ACCEPT.** One log line on 404, 403, 503 and 400 and on every endpoint reply; an aborted request is silent. This is SPEC 4's "exceptions as ActionRoute".
- **(3) ACCEPT.** `RegisterBody` is internal static so that OE03 validates the envelope as sent. A method, not a writable static.
- **(4) ACCEPT as Info 4.** `ProductionPorts`.
- **(5) ACCEPT.** The compare is with the AbsoluteUri that is actually registered: the right reading of "ordinal-equal to `--callback`".
- **(6) ACCEPT.** OW13 matches the kit's cell text. The words off/on are pinned in OW09 and OW12. Pinning them in OW13 would have broken the predicted red set.
- **(7) ACCEPT.** The two length limits are internal consts, not public surface.
- **(a) Recorded breach of "never cd"** (kit PLACES). Nothing was written by it. Info.
- **(b) Caught by the seat** and re-run green. Info.
- **(c) Confirmed harmless by GET** (Subject above): no ref at dcfff6d4, its blobs are identical to 76bcd833's, no PR. Force-with-lease only on the seat's own branch. Info.

## X481 (PR 314) interaction (commission NOTE)
- **Files.** PR 314 (open, head 01d2df5a, base 3192d246; its check-runs incl. CodeQL/Analyze success) touches:
  - `SO/CardReportHost.cs` A, `SO/CardReportRoute.cs` A
  - `ServerHost.cs` M (+2): `AddSingleton(Oxpd1CardReportHost.Off)` and `MapPost(Oxpd1CardReportRoute.Path, ...)`
  - `AgentRouteCellTests.cs` M (A03's pinned `/oxpd1` route list gains `/oxpd1/accessories/card-report`)
  - `Oxpd1CardReportRouteCellTests.cs` A
  Disjoint by name from X484's 8 paths. **No textual conflict either way.**
- **No dependency.** X484 references no X481 type, and X481 references no X484 type.
- **No name clash:** `Oxpd1CardReportHost`/`Route` vs `Oxpd1OwnedAccessoryHost`/`Route`; Category `...Oxpd1.CardReport` vs `...Oxpd1.OwnedAccessory`; paths `/oxpd1/accessories/card-report` vs `/oxpd1/accessories/owned-event`. Each `ReadMark` is a private nested class.
- **Two accessory-callback routes and separate credential sets, by design** (kit WHY:10, drafter D1):
  - card-report takes HidReportEvents over kit B3079A's per-reader-start set.
  - owned-event takes OwnedAccessoryEvents over X484's persisted `oxpd1/accessory-hashes/` set.
  - The host's `oxpd1/callback-hashes/` set stays the sign-in agent's.
  - All three are keyed by `device.Serial`. This is not a conflict: an issue into one set never replaces another, and OW08 pins that.
- **Duplication (Info 7).** The two routes' `HandleAsync` bodies and `ReadMark` streams are near copies, and the two host classes have the same Off/On shape. One difference matters for wiring: X481's `HandleAsync(context, host)` logs through the context, while X484's takes an `ILogger` argument.
- **What the wiring lane must reconcile:**
  1. Register an `Oxpd1OwnedAccessoryHost` (Off by default, like X481's line) and `MapPost(Oxpd1OwnedAccessoryRoute.Path, ...)`. Supply an `ILogger` of `Oxpd1OwnedAccessoryRoute.Category` from the logger factory.
  2. Add `/oxpd1/accessories/owned-event` to A03's pinned list. After PR 314 that list holds card-report.
  3. Turn on with `On(new Oxpd1CallbackCredentials(new SecretStoreAccessoryHashStore(...)), contexts)` and a chosen `arrivalWait` (0-3 s).
  4. Write the one-line adapter from `TryGet` to kit B3079A's `IOxpd1AccessoryContexts`, called OUTSIDE kit A's session lock (R3).
  5. Write `Oxpd1CardReportHost.On(handler.CallbackCredentials, handler)` for X481.
  6. List `oxpd1-register-owned-reader` in the verb list.
  7. Decide whether to fold the two route bodies into one helper.
  8. Decide per-device caps, the carried 64-entry residual.
  9. Decide Info 1, the exception path after Issue.
- **Landing.** If PR 314 lands first, this branch becomes behind 1 with no overlap, and main's hosted totals change (X481's cells). The kit's "Main moved" rule then applies to any re-measure.

## PR BODY
OXPd 1.x owned card reader registration and its context callback, off by default

**What changed.** Eight new files and no existing file changed: no csproj, lock, solution, ServerHost or Program change.
- `Oxpd1AccessoryRegistrar` (Adapters.Oxpd1) makes HP's RegisterOwnedAccessory, UnregisterAccessory and ResendOwnedAccessoryEvent calls over the client's pinned admin connection.
  - Each call is a dry run unless asked. A dry run reads no setting, sends nothing, and shows the envelope with the placeholder in place of the callback password.
  - An executed call sends one request with no retry. The password is scrubbed from the record and the fault code.
  - `Oxpd1OwnedAccessoryRecord` checks its values and refuses by parameter name, never by value.
- `Oxpd1OwnedAccessoryContexts` is the in-memory context store fed by OwnedAccessoryEvent.
  - ContextCreated and ContextResent put the id per device key, vendor id, product id and serial.
  - ContextRevoked removes an id only when it equals the stored one.
  - A new key beyond 64 is dropped (fails closed).
  - `TryGet` (kit B3079A's seam signature) may wait 0-3 s for an id that has not arrived yet.
- `SecretStoreAccessoryHashStore` is the owned callback's own persisted hash store (`oxpd1/accessory-hashes/`). An issue there never replaces the sign-in agent's credential (`oxpd1/callback-hashes/`).
- `Oxpd1OwnedAccessoryRoute` / `Oxpd1OwnedAccessoryHost` serve POST `/oxpd1/accessories/owned-event` behind the landed checked accessories endpoint.
  - Off by default: 404, with no byte of the body read.
  - On: 403 over plain HTTP, 401 with the challenge without a credential.
  - One log line per call, with no value in it.
- `oxpd1-register-owned-reader` is the operator verb.
  - Dry run by default.
  - `--execute` prints the undo line first, then reads the owned records once. It refuses when the read is unanswered (16) or when a record of the pair names another callback (14).
  - It then issues the device's credential and registers once. A register the device does not take returns the store to what it held before (17). A register whose end is unknown keeps the new hash and prints OWED (16).
  - `--resend` resends the event without a read or an issue.

**Cells.** 38 new: OE01-OE06 (10), OW01-OW13 (13), RO01-RO10 (15). All run against fakes, in-memory stores and in-memory HTTP contexts: no socket, no device.

**Measured (by the seat; relayed, not re-run by the gate):**
- red-first 38 of 38
- Adapters.Oxpd1.Tests 414 -> 424; Server.Tests 1324 -> 1352; 0 warnings
- whole run 6531 = 6493 + 38, failed 0
- repo rules 1286 = 1278 + 8
- hosted on 76bcd833: linux 6531 (skipped 4) and windows 6531 (skipped 21), failed 0; rules clean 1286; unit 168, floor 168; secret-scan clean; all four check-runs success
- **Mutants**, each red on exactly its predicted cell, measured on two bases:
  - password shown in the dry run: OE02
  - revoke of any id: OW02
  - no cap: OW04
  - shared hash prefix: OW08
  - on by default: OW09
  - device key logged: OW12
  - no foreign-record check: RO05
  - no restore on refusal: RO07

**Limits:**
- (i) The callback password is kept in the printer's non-volatile memory, and anyone with admin on the printer is trusted by design.
- (ii) Shared records of the same vendor/product pair cannot be read by this server today, so a registration replaces one unseen.
- Carried residual: a registered printer, or anyone with admin on it, chooses the vendor, product and serial it posts. It can fill the one shared 64-entry cap, so another device's new key is dropped until revokes happen. Per-device caps are the wiring lane's question.
- An exception after the credential is issued keeps the new hash (exit 8, no OWED line).

**NOT wired, NOT run:**
- The route is not mapped in ServerHost, and nothing turns it on.
- The verb is in no verb list.
- There is no adapter to kit B3079A's `IOxpd1AccessoryContexts`.
- No device, reader, registration, callback from a device or real frame was used.
- The production port's record parse is exercised by no cell.
- Every device behaviour (binding, Basic credential on the event, event order, URI normalisation) is UNMEASURED.
- The first real `--execute` on any printer needs the product owner's word (Tuesday's ruling R2): it can take the reader from whatever uses it today.
- Not deployed; not wired.

## VERDICT
No Blocker, no Major. Minor 1 (two test-class comments overclaim SYNTHETIC for loopback addresses) and Info 1-7 are for a follow-up or the wiring lane.

VERDICT B3101A: GO
