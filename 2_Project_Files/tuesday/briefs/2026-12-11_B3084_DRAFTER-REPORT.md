STARTABLE: kit B3084A (X484) NO until two things hold: (1) X480 (kit B3069B) is LANDED, because this kit needs X480's `moreSecrets` parameter on `SendAdminReadAsync`, and it has none at 49ed8c93; (2) S4 answers Q1 and Q2 (both security). Once both hold: YES. It runs in PARALLEL with X479 and X481: it uses no type of theirs.

# B3084 DRAFTER REPORT: the owned-accessory registration that gives the card reader its context id (Tuesday s559)

Drafter B3084. Written Fri 11 Dec 2026 20:21 AEDT (`date`). Files written:
- `2026-12-11_B3084A_SEAT-X484_oxpd-flow1-accessory-registration.md` (73 lines, 32439 B, sha256 0eb112383054b336)
- its `.measured` sidecar (50 lines)
- this report

Nothing else was written. Main is 49ed8c934ea5d5fbfaf7dcc4f2cdd104847a8445, at the start and at 20:21. Open PRs: 0.

## BLUF
1. **What HP requires** (accessories.wsdl/xsd, read at source):
   - The context id reaches the "owner" only in an `OwnedAccessoryEvent` (accessories.xsd:411, :417).
   - That event goes to the callback of a `RegisterOwnedAccessory` record (xsd:425-475, :844; wsdl:294-296).
   - HP's demo registers VID 1008, PID 69, serial null, with no credential (demo instructions 22-32). Its callback stores the id (`AccessoriesCallbackHandler.cs:65-92`). Its Action agent loops without a bound until the id arrives (`SecureActionAgent.cs:183-189`), so HP coded for the trigger arriving before the callback.
2. **Kit B3084A builds that, off by default:**
   - The registrar: Register, Unregister, Resend, each a dry run unless asked.
   - `Oxpd1OwnedAccessoryContexts`: a context store fed by OwnedAccessoryEvent. Its `TryGet` has kit B3079A's seam signature, and it has a bounded arrival wait.
   - A second accessories route, `/oxpd1/accessories/owned-event`. It is NOT mapped.
   - The route's own persisted hash store, `oxpd1/accessory-hashes/`.
   - An operator verb, `oxpd1-register-owned-reader`. It is NOT in the verb list.
   - 8 new files, no existing file changed, 38 cells (PREDICTED).
3. **Why a second route and a second credential set** (measured):
   - `Oxpd1CallbackCredentials.Issue` replaces a device key's earlier credential (`Oxpd1CallbackCredentials.cs:75-87`).
   - Kit B3079A issues a fresh one at every reader start. The device keeps the registration's credential in non-volatile memory (wsdl:300). If both shared the card-report route's set, the first reader start would lock out every later OwnedAccessoryEvent, and after the next reboot no reader would start.
   - The host's own set (`ServerHost.cs:102`) holds the sign-in agent's credential, under the same key `device.Serial` (`Oxpd1OnboardAgentVerb.cs:285`). Issuing into it would break that agent.
4. `stamp_check.py`: rc 0 in stamp mode (`STAMP_CHECK_REPO` = the 49ed8c93 tarball) and rc 0 in launch mode.
   - 50 of 50 claims measured.
   - Read list 378102 B in total: it passes on rule (a), since every file over 15360 B is ranged. The kit plus the files read whole come to 49394 B.

## FACTS RE-MEASURED (instrument; control)
- **Main and refs** (`gh api -X GET`):
  - main 49ed8c93 twice.
  - Refs: `matching-refs/heads/b3084` 0, `heads/b3079a` 0, `heads/b3079b` 0, `heads/b3069b` 0 (X480 has not pushed). Control `heads/b3068a` 1.
- **Census** over `src/` and `tests/` of the tarball:
  - the new names: 0 files (control `IOxpd1ActionHandler` 7).
  - cell prefixes OE 0, OW 0, RO 0 (control `N` 14; `OG` 1 and `OV` 2 are taken, so not used).
- **Blobs** (`git hash-object`, first 10 hex):
  - `O/Oxpd1Client.cs` cf0e5f1447
  - `SO/SecretStoreCallbackHashStore.cs` c86a7b908f
  - `AG/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs` d99d6aa328
  - `ReaderCatalogue.cs` 4678aa52ec
  - NOTE: X480 changes `Oxpd1Client.cs`, so S2 must re-measure it on the post-X480 BASE.
- **X480 gate:** `SendAdminReadAsync` has no `moreSecrets` at BASE (grep 0 in its signature). Control: 5 hits in the file, from `SendWriteAsync`/`SendAsync`.
- **HP's demo:** the zip at `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9/` was re-extracted by this drafter. Its sha256 values equal those B3074 recorded: INS c15695836bfc, SAA 7eb7585a34ba, ACH b63c108ce0a8.
- **Every `file:line` in the kit** was printed by `awk NR==`/`grep -n` over the tarball or the extracted demo before writing. The literal ones are in the sidecar.
- **Partition program** (`/private/tmp/claude-501/s/285198160596/scratchpad/b3084/tools/part.py`):
  - **Side 1:** the OWNED list against the STOP list (X477, X478, X479, X480 exact, X481, X482, records, read-only). Result: 0 hits.
  - **Side 2:** the STOP lists of B3079A, B3079B, B3068A, B3068B, B3069B and B3080A against the OWNED list. Result: 0 OTHER hits. It did report two kinds of expected hits:
    - The X480 folder glob, 7 hits, on `O/Oxpd1OwnedAccessory.cs` and `OT/OwnedAccessoryRegistrationTests.cs`. These are cleared only by X480 being LANDED, which is a REFUSE AT ONCE.
    - B3080A's own "nothing under `src/`, `tests/`" fence.
  - **Planted control:** `ServerHost.cs`, `AG/Action/README.md` and `O/Oxpd1Client.cs` gave 3 hits (FIRED).

## D-LINES (decisions the drafter made)
- D1: a separate route with its own persisted credential set, not kit B's card-report route (BLUF 3).
- D2: the hash is PERSISTED in the secret store, not in memory. The device keeps the registration across our restarts, so its reboot events must still verify. The contexts themselves stay in memory, and recovery after a restart is `--resend` (Q7; wsdl:668 says the same ids are resent).
- D3: `TryGet` copies kit B3079A's seam signature, but the kit does not implement kit A's interface. So the two kits run in parallel, and the wiring lane writes a one-line adapter.
- D4: a bounded arrival wait (0 to 3 s; the wiring lane chooses it) answers HP's trigger-before-callback race. HP's demo waits with no bound (Q3).
- D5: the registrar sits in `src/Datasec.Suite.Adapters.Oxpd1/` as a NEW file, because it needs the client's internal `SendAdminReadAsync`. That folder is X480's declared turf in five kits, hence the X480-LANDED gate.
- D6: ContextRevoked removes an id only when it equals the stored one, so a late revoke cannot erase a newer context.
- D7: a store limited to 64 entries, failing closed (Tuesday's B3079A Q8 reading).
- D8: on a register refused with `No`, the verb puts the earlier hash back. A failed re-registration then cannot lock out a record the device still holds.
- D9: the verb reads the owned records first and refuses a foreign one (exit 14), because a registration REPLACES any record of the same pair (wsdl:289-290). Shared records cannot be read through the catalogue at BASE.
- D10: no `serverContextId` in the record. The credential already names the device (Q6).
- D11: seat X484 is new; no file in Tuesday's briefs named it before this drafter (`ls | grep -c -i x484` = 2 after writing: the kit and its sidecar).
- D12: the cell count is computed: OE 10 (OE01 Theory 5 + 5 Facts), OW 13, RO 15 (RO01 Theory 6 + 9 Facts), so 38 in all. Red-first predicts all 38 red.

## FOR TUESDAY
1. **[SECURITY] Q1, the registration's callback credential.**
   - Default (a), NOT applied: a per-device password goes inside the RegisterOwnedAccessory request body (admin, HTTPS, pinned, scrubbed by X480's `moreSecrets`). The device then keeps it in non-volatile memory.
   - (b) is HP's demo: no credential. A stranger who reaches the route could plant or revoke context ids. A wrong id makes our HidOpen fail, so this is a denial of the card path.
2. **[SECURITY / OPERATIONS] Q2, exclusive ownership.**
   - HP: owned registration means "exclusive use by a single web application", and it REPLACES any owned OR shared record of the same pair (wsdl:283, 289-290).
   - On the lab printer, the first `--execute` can take the reader away from whatever uses it today (HP's own sign-in, or an installed solution).
   - The verb refuses on a foreign owned record. It cannot see shared ones.
   - The first real registration needs the product owner's word.
3. **[SECURITY] Kit B3079A interaction:** if the wiring lane sets a non-zero `arrivalWait`, kit A must call `TryGet` OUTSIDE its session lock. Otherwise one waiting trigger stalls every device for up to 3 s. Kit A's SPEC says "no sink or seam call runs under it" but does not name `contexts.TryGet`. Confirm this at kit A's stamp.
4. **Sequencing:** X480 must LAND first. S2 must then re-measure the `Oxpd1Client.cs` blob and the WHY pointers into it, since X480 edits that file.
5. **S8 shared files:** none are edited. The route is unmapped on purpose, because `ServerHost.cs` is kit B3079B's.
6. **Not built here** (the wiring lane):
   - mapping the route `On`
   - the adapter to `IOxpd1AccessoryContexts`
   - listing the verb
   - choosing `arrivalWait`

## UNMEASURED
- Every device behaviour and every frame.
- Whether the device sends the OwnedAccessoryEvent with our `networkCredentials` as HTTP Basic.
- Whether Soap12 is the binding the device wants. HP's 1.7 note asks for `GetSupportedCallbackBindings` (accessories.xsd, record callback remarks); not read further.
- Which comes first: the owned Action trigger or the OwnedAccessoryEvent callback.
- Whether the owned trigger fires at all for this registration.
- Which VID/PID the lab reader has.
- Whether a shared or owned record already exists on the lab printer.
- Whether `uri`, `vendorId` or `productId` are on `Oxpd1Soap`'s deny-list. Not read; the seat prints it at Step 1 and STOPs q if any is listed.
- None of the frozen code was compiled. Every count and red set is PREDICTED.

## WHAT SUNDAY'S 1PM TEST NEEDS BEYOND THIS KIT (each named; NONE done; each needs the product owner's word where marked)
1. **Land, in order:**
   - X480 (kit B3069B)
   - then this kit (X484), in parallel with X479 (kit B3079A) and X481 (kit B3079B)
   - X477 and X478 for the sign-in pages and codec, as already planned
2. **A wiring lane (not drafted).** In `ServerHost.cs` (after X481 lands) it must:
   - register `Oxpd1OwnedAccessoryContexts` with a chosen `arrivalWait`
   - map `Oxpd1OwnedAccessoryRoute.Path` with `Oxpd1OwnedAccessoryHost.On(new Oxpd1CallbackCredentials(new SecretStoreAccessoryHashStore(...)), contexts)`
   - add the one-line adapter to kit A's `IOxpd1AccessoryContexts`
   - register kit A's handler on the action route with the signature seam on
   - set `Oxpd1CardReportHost.On(handler.CallbackCredentials, handler)`
   - list `oxpd1-register-owned-reader` (and X480's verb) in the verb list

   Lab only. The sign-in is not switched before Fri 18 (Tuesday's B3083 reading).
3. **Deploy** that build to the host the lab printer calls. Its hostname must equal `SuiteHostOptions.HostName`, since the verb refuses a callback on another host. **[product owner]**
4. **Run X480's verb `--execute`** (Action and Security agents on the printer). **[product owner]**
5. **Read the lab printer's owned records** (the verb's dry run plus one `--execute` read) and name the reader's VID/PID. Then run `oxpd1-register-owned-reader --reader <vid>:<pid> --execute`. **[product owner; Q2]**
6. **Sunday checks for this piece:**
   - the device POSTs an OwnedAccessoryEvent (ContextCreated) to `/oxpd1/accessories/owned-event` with our Basic credential, and gets 202
   - the store holds an id of 32-128 characters
   - the owned Action trigger then gets kit A's four operations
   - unplugging gives a ContextRevoked that clears the id
   - `--resend` after a server restart brings the id back
   - capture the frames, with no id, password or serial in any log
7. **Afterwards:** UNDO with `unregister-accessory <vid>:<pid>` (the verb prints it first) if the lab printer must go back to how it was.

DRAFT B3084: DONE
