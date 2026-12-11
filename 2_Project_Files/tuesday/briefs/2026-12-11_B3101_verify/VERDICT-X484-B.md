# VERDICT X484 Reader B (B3101, shape B3075): adversarial security read of OXPd_2 X484 (kit B3084A) at 76bcd833

Reader B, model Opus (claude-opus-5-5). Clocks are printed by `date`: start Fri 11 Dec 2026 23:35:26 AEDT; GETs at 23:35:42 and 23:37:34; written after 23:38:27 AEDT.
Read whole: commission B3101; commission B3075; the stamped kit B3084A (Read tool, 74 lines, last line `READ-WHOLE-BY-TUESDAY: DONE`); its REBASE-RECEIPT; the B3093 rulings incl. ROUND-2; B3094 APPLIED-AND-REMEASURED; the B3084 drafter report; the seat's STATUS (last line `READY B3084A-X484: 76bcd83366b6bd77fa0de89a7b2e3859f5de7b42`); the project's CLAUDE.md.
Code: read whole with `git --no-optional-locks show 76bcd833:<path>` in the lane clone, all 8 added files. Also read at 76bcd833: `Oxpd1CallbackCredentials.cs`, `Oxpd1CheckedAccessoriesEndpoint.cs` 30-200, `Oxpd1AccessoriesEvents.cs` 110-178, `Oxpd1NetworkCredential.cs`, `SecretStoreCallbackHashStore.cs`, and PR 314's `CardReportRoute.cs`, `CardReportHost.cs` and `ServerHost.cs` at 01d2df5a (GET contents).
Nothing was built, tested or fetched. Every run figure below is RELAYED from STATUS and the lane logs, not re-run.

## 0. Subject by GET (GH_CONFIG_DIR = project `.gh-config`, `gh api -X GET`, 23:35:42)
- `compare main...76bcd833`: ahead 1, behind 0, merge base 3192d24621bd9a7d5d2374b55628522080c082fb. Main is 3192d246. Eight files, all `added`:
  - `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1OwnedAccessory.cs` +211
  - `src/Datasec.Suite.Server/Oxpd1/OwnedAccessoryContexts.cs` +127
  - `src/Datasec.Suite.Server/Oxpd1/OwnedAccessoryRoute.cs` +226
  - `src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterOwnedReaderVerb.cs` +334
  - `src/Datasec.Suite.Server/Oxpd1/SecretStoreAccessoryHashStore.cs` +64
  - `tests/Datasec.Suite.Adapters.Oxpd1.Tests/OwnedAccessoryRegistrationTests.cs` +195
  - `tests/Datasec.Suite.Server.Tests/Oxpd1OwnedAccessoryCellTests.cs` +398
  - `tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs` +339
  These equal the kit's OWNED list (OAR, OAC, OAR2, RV, AHS, OET, OWT, ROT). No existing file is changed.
- Check-runs on 76bcd833: windows, rules, linux and secret-scan are `completed success`. No CodeQL runs on a branch push.
- Open PRs: only 314 (X481, head 01d2df5a, base 3192d246).

## 1. Credential issue and storage (Reader B job 1)
- **Generation.** The verb calls `Oxpd1CallbackCredentials.Issue(device.Serial)` (RV:256). Issue (landed, `Oxpd1CallbackCredentials.cs:79-87`) draws `RandomNumberGenerator.GetBytes(32)` (CSPRNG, 256 bits) and encodes it as 43 base64url characters. The random bytes are zeroed after use. The device key is checked as `IsDeviceKey` (1-64 ASCII letters, digits or hyphen) BEFORE the store is touched.
- **Storage.** Only `SHA-256(password)` is stored: unsalted, one iteration. That is adequate for a 256-bit random secret; a slow KDF buys nothing here. The store is `SecretStoreAccessoryHashStore` (AHS:22, AHS:59-63). The secret name is `oxpd1/accessory-hashes/` plus the lower-case hex of SHA-256(device key), so the key itself never appears in a name. The file is byte-for-byte the form of `SecretStoreCallbackHashStore`, with only the prefix and ToString changed.
- **Verification.** It is constant-time (`FixedTimeEquals`, landed). A device with no stored hash is compared against a per-instance random value.
- **Where the plaintext goes.**
  - It is sent once, inside the executed RegisterOwnedAccessory body (OAR:155, `shown == false`).
  - It is passed as `moreSecrets: [password]` (OAR:111, 196), so X480's client scrubs it from the record and the fault code.
  - The shown `Request` writes `Oxpd1Soap.Placeholder` (OAR:155). OE02 pins this, and mShowPassword reds OE02.
  - `Oxpd1NetworkCredential.Password` is `internal`, and its ToString is `[redacted]`. `IssuedOxpd1CallbackCredential.ToString` is `[redacted]`. Record and Result ToStrings hold the type and `Applied` only (OE06).
  - The verb prints no password. Its lines are fixed words plus the pair and the outcome name. It never prints `Request`, `FaultCode` or an exception (RV:228-232, 280-284, 318-332). RO04 and RO10 pin this; RO10's port throws with the issued password in its message, and that text appears on no line.
  - The route logs the operation name and the status only (OAR2:59, 109). mLogDevice reds OW12.
  - The production port opens its client with NO record file (RV:295-303).
  - Plaintext found nowhere else.
- **Mutant texts read** (`scratch/mut/specs.json`). Each is a real defect of the kind its name says. Lane logs `logs/mut-*.log` each show exactly the predicted cell prefix red (mShowPassword: OE02 in Adapters, 0 in Server). This is relayed, not re-run.

## 2. Who can register or revoke what (Reader B job 2)
- **Route side.** The device key comes from the credential, never the body:
  - `Oxpd1CheckedAccessoriesEndpoint.AnswerAsync` runs `TryVerify` before any body byte is read and passes `device` to the handler (`:123,128`).
  - `Oxpd1OwnedAccessoryEvent.DeviceKey` is "the device whose callback credential the call presented" (`Oxpd1AccessoriesEvents.cs:121,138-139`).
  - OAC's key is `(event.DeviceKey, VendorId, ProductId, SerialNumber)` (OAC:95, 126).
  - So device A's credential can only put, replace or revoke ids under A's own key. It cannot touch B's (an mNoForeignCheck-class defect is not possible on the route).
  - Revoke removes only when the stored id equals the event's id, compared ordinal (OAC:110). mRevokeAny reds OW02.
  - OW03 pins the device-key part of the key: a lookup under another device key is false. No mutant was run for it; a mutant that dropped the key would red OW03.
- **Which inputs the device chooses (request side):** vendorId, productId, serialNumber, the event code and the accessoryContextId. All are schema-checked by the landed endpoint.
- **Verb side.**
  - The operator chooses `--serial`, which selects a device-table entry. The device key and user name are `device.Serial` (RV:255-256).
  - The operator also chooses `--reader`, which must be an ENABLED `ReaderCatalogue` row (RV:306-315), and `--callback`, which must be https, default port, no user info, query or fragment, at most 256 characters, path exactly `Oxpd1OwnedAccessoryRoute.Path`, and host equal to `Suite:HostName` (RV:155-199). So the credential can only be pointed at this server's own route.
  - The device-table entry supplies the host, the pin and the admin-secret name (RV:220).
  - The foreign-record check is RV:248: a record of the same pair whose callback is not ordinal-equal to ours (null included) gives exit 14 and nothing issued. mNoForeignCheck reds RO05.
- **Carried residual: the ONE shared 64-entry cap.** OAC:20 and OAC:102 hold one cap for every device. Any registered printer (or anyone with admin on one) can fill it by choosing vendor, product and serial, and a second device's new key is then dropped until revokes. It is **NOT stated as a Limit in code or in the commit/PR text**:
  - OAC's summary (OAC:11-12) and the commit body say only "a new key beyond 64 is dropped". Neither says the cap is shared across devices or can be filled by one registered printer.
  - It is written only in the seat's STATUS and the kit's S1.
  - See finding M1.

## 3. Off by default (Reader B job 3)
- The route is not mapped. `git grep` at 76bcd833 over `src/` for `OwnedAccessoryRoute|Oxpd1OwnedAccessoryHost|Oxpd1RegisterOwnedReaderVerb|Oxpd1OwnedAccessoryContexts|SecretStoreAccessoryHashStore|Oxpd1AccessoryRegistrar|accessory-hashes|owned-event` finds nothing outside the five new src files themselves.
  - Control: the five files hit, which is why they were excluded from the printed result.
  - `ServerHost.cs` is not in the diff (compare: 8 files, all added).
  - No verb list names `oxpd1-register-owned-reader`.
- `Off` is `new(null)` (OAR2:21). Off means 404 with no byte read and one `off 404` log line (OAR2:67-72). OW09 pins this, including `Request.Body.Position == 0`; mOnByDefault reds OW09.
- **Every way to turn it on.** Both of the first two are code changes; no setting reads into it:
  1. A wiring change that maps `Oxpd1OwnedAccessoryRoute.Path` in `ServerHost.cs` AND hands `HandleAsync` a host built by `Oxpd1OwnedAccessoryHost.On(credentials, contexts)`. Both halves are needed: an unmapped path is the framework's 404, and a mapped path with `Off` is this route's 404.
  2. Changing `Off`'s initialiser (the mOnByDefault shape).
  3. There is no `IConfiguration` read in OAR2 or OAC, so there is no configuration switch.
- The verb is reached only by code that calls `RegisterAsync`. No dispatch exists.

## 4. Verb safety (Reader B job 4)
- **Bare call (no `--execute`):**
  - It validates the arguments and reads configuration only (device table, `Suite:HostName`).
  - It prints the PLAN, UNDO and `DRY RUN: nothing sent` lines and exits 0 (RV:203-218).
  - The port maker is never called and the store is untouched. RO02 and RO03 assert `port.Made` empty, `Calls` empty and the store empty.
- **No cell reaches a real device or network:**
  - Server cells use `FakePort` and `MemorySecretStore`.
  - OE cells use a client on 127.0.0.1 whose admin setting is unset: OE05 ends `NoCredential` before any connection, and the dry runs send nothing.
  - `ProductionPorts` is referenced by no cell and no product code.
- **Failed or partial write restores (`No`).** RV:261-271 puts the earlier hash back, or deletes when there was none. RO07 covers both arms; mNoRestore reds RO07.
- **Fail closed on unparsable vendor/product (choice (1)).** RV:62-66 returns `Answered == false`; the verb then exits `Owed` 16 before any issue (RV:242-246). RO06 covers not-Answered through the fake. See I3.
- **`--resend --execute`:** no read and no credential (RV:221-234). RO09 covers it.

## 5. Fail closed (Reader B job 5)
- **Refusals:** RO01's six rows, plus the usage, serial, host-name and addressing refusals. All exit 2 before any port or store use (RV:132-199). The device-key form refusal is in Issue, before Put.
- **Cap:** a new key at the cap is dropped (OAC:102). Waiters are still pulsed and find false. mNoCap reds OW04.
- **Exceptions:**
  - Before Issue (port maker, read, hash read): nothing has been written.
  - At Issue (bad device key): nothing written.
  - AFTER Issue (the register throws, or the restore's Put or Delete throws): the new hash is kept and an earlier one is NOT restored. The line is `failed`, exit 8, with no `OWED` line.
  - The kit requires only "one line failed, exit 8" for an exception, so this is not a finding against the kit. It is a limit for the wiring lane (I1).

## 6. X481 (PR 314) interaction
- **Files and dependencies.** The file sets are disjoint. X484 uses no X481 type and X481 uses no X484 type, so neither depends on the other. Both reuse the landed `Oxpd1CheckedAccessoriesEndpoint`. Each route copies the action route's ReadMark (duplicated code, not a conflict).
- **Two accessory-callback routes, by design (kit:10):**
  - `/oxpd1/accessories/card-report` (X481; its host's `On(credentials, handler)` takes whatever credential set the wiring passes, meant to be kit B3079A's per-reader-start set).
  - `/oxpd1/accessories/owned-event` (X484, over the persisted `oxpd1/accessory-hashes/` set).
  - The paths differ, so the routes cannot collide.
- **What the wiring lane must reconcile:**
  - **(a) DI by type.** X481's `ServerHost.cs:102` registers ONE singleton `Oxpd1CallbackCredentials` over `SecretStoreCallbackHashStore` (the sign-in agent's set), and `Oxpd1ActionRoute` resolves it by type (`:209`). The owned route's credentials must be built as `new Oxpd1CallbackCredentials(new SecretStoreAccessoryHashStore(...))` and must NOT be registered as a second `Oxpd1CallbackCredentials` singleton. With a second one, the last registration wins for the action route, and every action-route caller would be checked against the accessory hashes.
  - **(b)** The owned route must not be given the host set either. If it were, the verb-issued credential would never verify, and an issue there would replace the sign-in agent's.
  - **(c)** Both endpoints accept BOTH HidReportEvent and OwnedAccessoryEvent. OAC ignores HidReport. The card-report handler's treatment of an OwnedAccessoryEvent is X479's.
  - **(d)** R3: `TryGet` runs outside kit A's session lock, with `arrivalWait` chosen there.
  - **(e)** Off behaviour differs: X484 logs `off 404`; X481's Off logs nothing. This is cosmetic.
  - **(f)** `ServerHost.cs:102` (kit:10's pointer) drifts when X481 lands. It is a pointer, not an overlap.

## 7. Choices (1)-(7) and slips (a)-(c), judged by the kit
- **(1)** Unparsable pair means unanswered and exit 16. This is stricter than SPEC 5 ("Answered only for Oxpd1Outcome.Answered") and fails closed: accepted. No cell drives `Oxpd1OwnedReaderPort` (I3).
- **(2)** One log line on 404, 403, 503, 400 and every reply; nothing on abort. This is the ActionRoute form the kit cites for exceptions. No value is logged: accepted. OW09 and OW12 pin it.
- **(3)** `RegisterBody` is internal static so that OE03 validates the as-sent form: accepted. It is a test seam only and is not public.
- **(4)** `ProductionPorts` maker: this is SPEC 5's "production port" in the card-reader verb's form. It is unreferenced, and it is accepted.
- **(5)** The foreign check compares against `callback.AbsoluteUri`, ordinal. A device echo that differs in case or form is treated as foreign and refused (fail closed): accepted.
- **(6)** OW13 follows the kit's cell text. The words off and on are pinned in OW09 and OW12: accepted.
- **(7)** The two length limits are internal consts: accepted (no public surface beyond SPEC).
- **Slip (a)**, `cd` in a read command: no write. Recorded (Info).
- **Slip (b)**, stale stub binaries: caught by NotImplementedException in the log, then re-run green. Recorded (Info).
- **Slip (c)**, confirmed by GET (23:37:34):
  - `commits/dcfff6d4...` exists, with parent 4d170877 and 8 files.
  - The branch list (paginated) has no branch at dcfff6d4.
  - `branches-where-head` for dcfff6d4: 0. Tags at dcfff6d4: 0.
  - PRs with head `b3084a/x484...`: 0.
  - Nothing was lost: in the lane clone, `git diff dcfff6d4 76bcd833 -- src tests` is 0 lines.

## 8. Known record defect check
- `git diff 3192d246 76bcd833 | grep -i -E "kam|product owner|owner's|ruled|decided|agreed|tuesday|word|B3nnn|X4nn"` and the commit message: no attribution of a ruling to anyone.
  - The only hits are the words "password" and "word" in code.
  - Control: `limits` hits 2 in the diff.
- The STATUS phrase "the first real --execute on any printer is the product owner's word" is NOT in product text: 0 hits for `product owner` and `--execute` in the commit body, and 0 in the diff.
- `decision_queue.sh show` is not needed: there is no quotation to check.

## 9. Relayed gates (not re-run)
- Red-first: 38 of 38 (10 OE, 28 OW/RO), matching kit:29's PREDICTED 38.
- Mutants: 8 of 8 as PREDICTED, at 4d170877 and at 3192d246.
- Whole run: 6531 = 6493 + 38, failed 0.
- Rules: 1286 = 1278 + 8.
- Hosted: hosted3 PASS, run 48781661298, at the numbers above.
- Cells no mutant reds (B3075 Reader B 3; each was red only at red-first, against stubs): OE01, OE03-OE06, OW01, OW03, OW05-OW07, OW10, OW11, OW13, RO01-RO04, RO06, RO08-RO10. None of them is a security cell the kit gave a mutant to. OW03 (device isolation) and RO10 (no password on a failed line) are the security-relevant ones without a mutant (I4).

## FINDINGS
**Blocker: none. Major: none.**

**Minor**
- **M1.** The carried residual (ONE 64-entry cap shared by every device, fillable by one registered printer or its admin, which drops other devices' new keys until revokes) is not stated as a Limit in code or in the commit/PR text. OAC:11-12 and the commit body say only "a new key beyond 64 is dropped". The kit's S1 carried it to the wiring lane without requiring the text, so this is not a kit breach. Commission B3101 asks for it stated, not silently present.
  - Remedy, with no code change: add the sentence to the PR body (Reader A's `## PR BODY`) as Limit (iii): "the 64-entry context cap is shared by every device; a registered printer, or anyone with admin on it, can fill it, so another device's new reader id is dropped until revokes; per-device caps are the wiring lane's question".

**Info** (limits for the wiring lane; none is a kit breach)
- **I1.** An exception AFTER `Issue` (register throws, or the restore's Put or Delete throws) keeps the new hash, does not restore an earlier one, and prints `failed` (exit 8) with no `OWED unregister-accessory` line. The kit asks only for "failed, 8". The device may hold either password, so the operator gets no undo hint.
- **I2.** DI hazard when wiring, as in section 6(a): never register a second `Oxpd1CallbackCredentials` singleton by type; build the owned route's set over `SecretStoreAccessoryHashStore`.
- **I3.** Choice (1)'s fail-closed parse in `Oxpd1OwnedReaderPort` (RV:50-73) is reached by no cell. Neither is the production port's GetOwnedAccessoryRecords parsing, nor the executed register's `moreSecrets` scrub through the client's record (that scrub is X480's landed mechanism; the port opens no record file).
- **I4.** No cell posts as a SECOND device's credential to show it cannot revoke or replace the first device's id. Isolation is structural (endpoint plus key), and OW03 pins the key part. No mutant was run for it.
- **I5.** `TryGet` with a non-zero `arrivalWait` blocks a thread in `Monitor.Wait`. R3 (outside kit A's lock) stands, and the wiring lane chooses the wait.
- **I6.** The hash is unsalted SHA-256: correct for a 256-bit CSPRNG secret. Stated here so a later reader does not flag it.
- **I7.** Slips (a), (b) and (c) are recorded. On (c), nothing was lost and no ref is left at dcfff6d4 (section 7).

VERDICT B3101B: GO
