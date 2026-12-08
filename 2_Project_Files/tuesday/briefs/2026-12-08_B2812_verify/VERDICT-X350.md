# VERDICT B2812: G1 gate, round 1, seat X350 (kit B2808), head 9973bb5d091db143467fec95b985aae85e2d22fc

Gate: claude-opus-5-5, read-only. Base main a6245b774fd71b61faf06645264841cccc2a8730. Paths: `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`; line numbers at head 9973bb5d (read with `git show 9973bb5d:<path>` in the seat's clone).

Precondition: the STATUS's last line is `READY B2808-X350: 9973bb5d091db143467fec95b985aae85e2d22fc` (MEASURED, `tail`). The branch ref by GET is 9973bb5d; compare a6245b77...9973bb5d by GET: ahead 1, behind 0, 7 files. Main by GET is still a6245b77.

## FOUND

- **F1 Minor (stale text outside the owned set; doc truth).** After this head the host wires the settings store, but three places in the Panel library still say it does not:
  - `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md:7-8`: "It also serves U3 and its confirmation, over a settings store it does not wire yet".
  - same file `:96-97`: the settings page "answers TryLater while users choose until the host wires the store".
  - `src/Datasec.Suite.Panel/Apps/UniversalPrint/UniversalPrintPaths.cs:8-9` (class summary): "`Settings`, `AutoRelease` and `AutoReleaseSave`, over a settings store it does not wire yet".
  These files were outside the kit's owned paths (the seat was right not to touch them), but the STATUS's workspace rule report says "Deferred: none ... Open: none". This needs an owed BACKLOG item for the records pass. Not a code defect. Instrument: `git grep -n -i -E 'NotWiredAutoRelease|no settings store|store .* not wire' 9973bb5d -- src docs '*.md'`, then reading both files.
- **F2 Info (a claim in the record is overstated).** STATUS FOR RECORDS (and kit line 43) say "UP42 and AS03 pin two users on one device to two records". UP42 (`ST/PanelUniversalPrintCellTests.cs:1071-1089`) asserts `Assert.Single(AutoReleaseNames(rig))` (`:1088`): only the first user writes, and the second user reads On. So UP42 pins "the second user does not read the first user's value", not two records. Only AS03 row `twousers` (`ST/AutoReleaseStoreCellTests.cs:89-106`) pins two records. The property itself does hold: by AS03, and by UP42 under mDeviceKey. The records pass should quote this as it is.
- **F3 Info (weak assert, the kit allows it).** UP41's last request (`ST/PanelUniversalPrintCellTests.cs:1066`) accepts 200 or 503. With both holds off, the fake reads `_stored` (null), so 200 is the only answer this code gives. A regression where an aborted request poisons the session to 503 would pass. The kit's A4 text says "200 or 503", so this is not a deviation.
- **F4 Info (design-accepted privacy property).** The record name is an unsalted SHA-256 of `<tenant>/<subject>` (`SV/Panel/SecretStoreAutoRelease.cs:119`). Someone who holds the store and knows the tenant and a candidate user can confirm that user by hashing, so the name is pseudonymous, not anonymous. The subject is compared ordinally (`src/Datasec.Suite.Sessions/TokenBroker.cs:205`), so a change in the case of the broker's user value would start a fresh record, which reads On. This matches design note B2768B section 2.1 and the README Limits. No change asked.
- **F5 Info (process).** STATUS D3: one seat command used `cd` against the kit's "Never cd". Nothing depended on the folder. No effect on the head.

No Blocker. No Major.

## Answers to the six questions

1. **Who can read or change whose choice.** The record name is built only in `NameOf` (`SV/Panel/SecretStoreAutoRelease.cs:110-120`): `_subjects().TryGetSubject(session.Handle, session.Device, ...)` (`:112`), then `Prefix + hex(SHA-256(tenant + "/" + subject))` (`:119`). `session.Handle` and `session.Device` are server-held fields of `PanelSession` (`SV/Panel/PanelSessions.cs:166-181`), and the session is found by the cookie through `PanelRoutes.LiveSessionAsync`. The routes pass only `session` to the store (`SV/Panel/UniversalPrintRoutes.cs:420`, `:457`). No form, query or header value reaches the name; `key` and `auto` are checked before the read (`:381-405`), and `auto` is only the value written. When the broker cannot give the subject (`TryGetSubject` false; `TokenBroker.cs:192-210` answers false on a missing session, a device mismatch, a passed idle deadline, or a grant subject that does not equal the session user), the store throws `PanelAutoReleaseException` (`:112-115`) with no fallback. A throw from the broker itself (ValidateSerial, disposed) is inside the try, so it is also the one failure (`:77-81`, `:98-102`). Two users on one device: two distinct subjects give two names (AS03 `twousers`). One user on two devices gives one name (AS03 `twodevices`). Pinned by AS04: no record written, and the fake was asked exactly (Handle, Device).
2. **Failure paths.**
   - A missing record: `TryGet` false gives null (`:55-58`), which the route reads as On (`UniversalPrintRoutes.cs:458`).
   - An unreadable store, a factory throw, a broker throw, or an empty or null tenant (`ArgumentException.ThrowIfNullOrEmpty`, `:118`): each becomes `PanelAutoReleaseException`, no inner exception, fixed message (`:73-81`, `:94-102`). The route answers 503 TryLater (`:426-429`, `:464-466`, `:471-477`).
   - A value other than exactly one byte 0x30 or 0x31 throws (`:66-69`).
   - A token already cancelled: `ThrowIfCancellationRequested` sits outside the try (`:52`, `:88`), so the OperationCanceledException passes through unchanged. The route returns with no page when `RequestAborted` is set (`:422-425`, `:460-463`).
   - Logging: none. There is no logger or log call in `SecretStoreAutoRelease.cs`, `PanelAutoRelease.cs`, `UniversalPrintRoutes.cs` or `src/Datasec.Suite.Secrets` (`git grep -c -i 'ILogger|Log(Information|Warning|Error|Debug)'` rc 1; positive control: ILogger hits in Graph and Server/Oxpd1). `ToString` is a fixed text (`:106`). The exception carries no inner exception and no data.
3. **Item 400 order.** `NotWiredHeldJobs` stays at `SV/ServerHost.cs:144`, and no job source is wired in this diff. `ISessionSubjects` is registered once (`SV/ServerHost.cs:146`) as `GetRequiredService<TokenBroker>()`, the singleton that `SV/Composition/LibraryWiring.cs:58` constructs and `:63` exposes as `ITokenBroker`. No other `ISessionSubjects` registration exists in `src` (git grep), so there is no second broker. UP32 asserts `Assert.Same(TokenBroker, ISessionSubjects)` (`ST/PanelUniversalPrintCellTests.cs:808`).
4. **Can each cell fail; the mutants by logic.**
   - A1 UP27 `on`: a wrong offered value fails byte-equality.
   - A2 UP39: a store read before the form-size check makes ReadCalls 1.
   - A3 UP40: the code judges `auto` (`:395-399`) before the policy (`:402`); swapping them gives 403 for "yes".
   - A4 UP41: a route that did not pass `RequestAborted` to the store would never end the hold, so `Ended` times out.
   - A5 UP32: IsType, Same, a round trip through the real store, and one name.
   - A6 UP42: the second user must read On.
   - B1-B8, which are AS01-AS08: the name is written out independently (AS01), never-chose is null with no write (AS02), the keying (AS03), the broker miss (AS04), bad values (AS05), the failure map (AS06), the cancellation is not wrapped and opens no store (AS07, so moving the check into the try fails it), and the store is resolved per call (AS08, so a resolution in the constructor fails it).
   - Counts: A +9, B +23, total +32, as the kit says.
   - mNoTenant hashes `subject` alone: AS01 name not equal; AS03 `twotenants` collapses to one name.
   - mDeviceKey hashes `tenant/device`: AS01 name not equal; AS03 `twousers` gives one name; UP42 has the second user read Off.
   - mAnyValue (`Length == 0`): AS05 `0x32`, `0x00` and `0x6f` read as a value; `0x31 0x30` reads as On.
   - mCatchAll (the read's catch narrowed): AS06 `*-read` rows let a non-PanelAutoReleaseException escape.
   - mNotWired: UP32 fails IsType; UP42's save gets 503, not 303.
   - The extra AS05 reds under mNoTenant and mDeviceKey (D5) follow by logic: the planted record is under the true name, so a renamed read finds nothing, returns null, and the expected throw does not come.
   - All PREDICTED sets hold. The extra reds were RELAYED from the seat's run; I did not run them.
5. **Scope and text.**
   - `--name-status` a6245b77..9973bb5d: exactly the 7 owned rows (2 A, 5 M). `src/` changes are the 4 frozen `.cs` files plus `SV/README.md` (an owned row).
   - Each of the 4 `.cs` blobs at the head matches its `<aft>` file by sha256 (first 16 hex, which also match S6): aa833926..., 311aa52f..., 19b7882e..., a9de1aac....
   - Secret-shaped literals: none in the added lines. I grepped for `ghp_`, AKIA, BEGIN, password and secret assignments. The test tenants are synthetic zero GUIDs and the users `@example.test`.
   - B-number, seat id or names: none in the added lines or the commit message. I grepped for `B[0-9]{4}`, `x3[0-9]{2}`, seat, tuesday, kam and kreiser. The commit identity is the repo's configured address (author = committer), and the trailer is the standard Co-Authored-By.
   - The Server README is true to the code: the one byte `1`/`0`, the prefix, the hash of `<tenant>/<user>`, the subject from the broker only, fail on a broker miss, failure gives 503, no record for a user who never chose (`SV/README.md:511-516`). The Limits (`:758-760`) are also true: `ListNames` opens every record (`src/Datasec.Suite.Secrets/LocalSecretStore.cs:200-216`), there is no delete path in the adapter, a tenant move reads On, and no job source is wired.
   - Stale text outside the Server README: F1.
6. **Hosted proof by GET.**
   - `commits/9973bb5d.../check-runs`: total_count 4. windows, secret-scan, rules and linux are each completed/success.
   - Run 47981723255: head_sha 9973bb5d, event push, attempt 1, conclusion success.
   - Job logs (`--allow-escape-sequences`):
     - linux: "Test run summary: Passed!", total: 5813, failed: 0; GUARD clean (48 files), oxpd1 edition (46).
     - windows: Passed!, total: 5813, failed: 0; GUARD clean (49), oxpd1 edition (47).
     - rules: "Ran 162 tests", "RULES: clean (1167 files)".
   - 5813 = the expected total.

## TESTED (by reading; MEASURED by GET or git where named)
- The whole diff a6245b77..9973bb5d (src and tests).
- The new adapter against the interface, the broker's `TryGetSubject`, `PanelSession`, the three routes' catch arms and the DI wiring.
- The kit (with its Stamp), the store part of design note B2768B, the STATUS (DEVIATIONS D1-D12, FOR RECORDS), BACKLOG items 392 and 400, `cells_x350.txt` sections A and B, and the frozen mutant json.
- The sha256 of the 4 frozen files.
- Hosted check runs and job-log totals by GET.

## NOT TESTED
- Nothing was built or run by the gate. The mutant outcomes are DERIVED from the code and RELAYED from the seat's run.
- CodeQL. UP41 timing on a real host.
- Whether the broker's `SessionUser` is an oid or a UPN in production; the case-stability of the key depends on it (F4).
- No printer, device or Azure.
- The secret-scan job log was not opened; its success is MEASURED by check-run conclusion only.

## HOW
Read-only git verbs in `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2808-x350/clone'` (`show`, `diff`, `grep`, `log`, `merge-base`), with no fetch, checkout or commit. `gh api -X GET` with the OXPd_2 `GH_CONFIG_DIR` (check-runs, refs, compare, run, job logs). `shasum -a 256` of the head blobs against `<aft>`. Job logs went to the gate's scratchpad only. The one write is this file.

GATE B2812-X350: GO WITH FINDINGS
