# VERDICT X468 Reader B (adversarial, security) -- commission B3076, round 1

Reader B, Opus. Read only. The verdict file was opened at 19:04:51 AEDT and this text written at 19:08:06 AEDT (both clocks from `date`). Every code citation below is to the lane clone at `d23589a7861a85d1343c78d9c5fedad1f53e5275` (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3057a-x468/clone`), read with `git --no-optional-locks` read verbs and `sed`/`cat`. I ran no builds and no tests: every run result below is the seat's, relayed from STATUS and the lane `logs/`.

## Inputs read whole
I read these files whole:
- the commission B3076, and the shape commission B3075;
- the kit B3057A (59 lines);
- B3064A RULINGS, including round-2 ruling P-r2-2;
- ANSWER-1;
- the DRAFTER-REPORT;
- STATUS (25 lines, last line `READY B3057A-X468: d23589a7...`);
- the OXPd_2 CLAUDE.md.

## Subject, by GET (project GH_CONFIG_DIR)
- `branches/b3057a/x468-oxpd-up-registration` is at d23589a7861a85d1343c78d9c5fedad1f53e5275, and `commits/main` is at 111a61569bf4e4625b97947ef26a22d304795754.
- `compare` reports: ahead 2, behind 0, 21 files. These are the 11 added files and the 10 modified files that the kit's OWNED PATHS list names. Nothing else.
- The check-runs on d23589a7 (run 48740110150) are windows, linux, secret-scan and rules, each `completed success`.
- Both commits carry the same identity, `kamil.kreiser@datasec.com.au | kamil.kreiser@datasec.com.au`.

## 1. RS256 signing path
- **Signing code.** `RegistrationKeys.SignRs256` (RegistrationKeys.cs:159-179):
  - It refuses an invalid id as InvalidArgument and a missing record as NotFound.
  - It reads the record through the existing `ReadMaterial`; the material is disposed under `using`, and that disposal clears the key bytes (existing behaviour, README).
  - It imports the PKCS#8 key into a `using RSA`; an import failure becomes UnreadableMaterial.
  - It returns `SignData(data, SHA256, Pkcs1)`.
  - No key type appears on the surface. SG04 pins this by reflection over `RegistrationKeys` and `IRegistrationKeys`, and also checks that signing writes nothing.
- **Signer wrapper.** `RegistrationKeysSigner` (27 lines) only delegates. Its `ToString` is fixed.
- **Logs, messages and ToString.** I searched the added `src` lines for ILogger, Console, Debug, Trace, logging calls and interpolated exception messages. The only hit is the existing `Console.Out` writer passed to the verb (Program.cs).
  - `CloudDeviceTokenIssuerException` (CloudDeviceTokenIssuer.cs:20-41) is `internal sealed`, has a fixed message per reason and never sets an inner exception, as ANSWER-1 requires.
  - `PrintRegistryException` builds its message from the kind only.
  - These ToString methods are fixed or masked: the issuer, the signer, `PrintRegistryEntry` ("[redacted]"), `PrintRegistrationSettings` (counts only), `PrintRegistrationOutcome` (result and word only) and `UniversalPrintRegisterPorts`.
  - The token answer buffer is zeroed (CloudDeviceTokenIssuer.cs:133, 187, 192).
  - DT08, RG06 and RF10 assert that no id, serial, nonce, token, host or certificate prefix appears in any text. Each has a planted-needle control.
- **SHA-1 mutant.** `gate/mutants_p2.json` replaces SHA256 with SHA1 at the `SignData` line. `logs/mt-mSignerSha1.log` ends `UniversalPrint.Tests Total: 577, Failed: 1`, and the failing cell is SG02, which matches the kit's prediction. SG01 stays green by design (it verifies under any hash). See **m1** below: that run covered UniversalPrint.Tests only.

## 2. Lock files
- Each of the three lock diffs adds only these entries:
  - the `datasec.suite.adminapi` Project entry;
  - its two dependency lines, `Datasec.Suite.Graph` and `Datasec.Suite.UniversalPrint`, both `[1.0.0, )`. These match `AdminApi.csproj:3-4` at the head;
  - in `tests/Datasec.Suite.Server.Tests/packages.lock.json` only, one line `"Datasec.Suite.AdminApi": "[1.0.0, )"` under `datasec.suite.server`.
- Nothing else moved: no version, content hash or other package line changed, and no third-party package entered.
- The csproj gains exactly one ProjectReference. HC H12's list gains exactly `"Datasec.Suite.AdminApi"`, in ordinal order.
- The hosted restore runs `--locked-mode` and is green. This fits S4 LOCKS (P-r2-7).

## 3. Publish-guard change
- **Hosted counts.** I read the hosted guard lines by GET from the job logs.
  - At BASE run 48724887849: linux `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`; windows 49 and 47.
  - At head run 48740110150 (lane `logs/job-*.log`): linux 50 and 48 for oxpd1; windows 51 and 49 for oxpd1.
  - So every edition on both legs gains exactly 2 files.
- **Which files.** The local publish lists `scratch/pub-base` (50 files) and `scratch/pub-head` (52 files) differ by exactly `Datasec.Suite.AdminApi.dll` and `Datasec.Suite.AdminApi.pdb`.
- **Guard script.** `build/release_guard.py` is not in the diff.
- So the GUARD CHANGE line in STATUS is TRUE. One addition it does not state: the oxpd1 edition also gains the two files (46/47 to 48/49), because the reference is unconditional. The oxpd1 lock change is consistent with that. See Info i4.

## 4. Who can call each new entry with values they choose
- **The verb** (`universalprint-register`) can be run only by a person on the server machine. The values reach it through the process arguments and the environment; no route reaches it, and `ServerHost.cs` is untouched.
  - **Off by default:** an absent or empty value, or exactly `off`, is refused `not enabled` before the store is opened (UniversalPrintRegisterVerb.cs:54-58). Exactly `on` runs. Anything else, `ON` and `yes` included, is refused `options` (PrintRegistrationSettings.cs:117-119; UV01 and UV02 rows).
  - **Serial:** `--serial` must be in the device table, else it is refused `serial`. The serial is never sent: UV06 asserts it is absent from every path and body.
  - **Display name:** it must pass the name rule for all three suffixes, else it is refused `display name`.
  - **Model and flavours:** `--model` and `--flavours` are checked by rule; a repeated or unknown flavour is refused.
  - **Hosts and redirects:** ServiceBase must be https, port 443, with a host in AllowedHosts. The authority is limited by `EntraOptions` to the known hosts or the reserved `test` label (DeviceCodeOptions.cs:17-18). The production handler sets `AllowAutoRedirect = false` and `UseCookies = false`, and UV05 asserts both on the real `ProductionHandler()`.
  - **Order:** every refusal comes before the sign-in and sends nothing.
- **`PrintRegistry.TryFind(RegistrationId)`** (public) and **the issuer `IssueAsync(id)`** (called by `CloudDeviceTokenHolder`):
  - The id must parse as exactly 32 lower-case hex characters (RegistrationId.cs IsIdText), else the call ends NotFound before any store read (CloudDeviceTokenIssuer.cs:100). So no path traversal into `uprint-registry/by-id/<id>` is possible.
  - **NotFound** comes in four cases, and in each nothing is sent (`Service.Seen` empty):
    1. no index record (DT09);
    2. an index record whose target entry is missing (DT10);
    3. an index record whose entry holds another registration's id (DT11, checked with ordinal string equality at PrintRegistry.cs:162);
    4. no certificate (CloudDeviceTokenIssuer.cs:115-118, a sensible fourth case).
  - **InvalidArgument:** the device-token address breaks the host rule. That rule is https, port 443 and a host in AllowedHosts, applied again on every issue, so a store entry written under an older AllowedHosts value is checked again. An absent or empty AllowedHosts setting, or a malformed host in it, gives an empty list, which refuses every address (PrintRegistrationSettings.cs:174-178; DT12, three rows).
  - Exactly as S4 Q9/Q10 and ANSWER-1 require. The issuer does not read `Enabled`, per S4.
- **Index and entry put** (`PrintRegistry.Put`, internal): the entry is written first, then the index. If the index put fails, the entry is deleted and the call fails StoreFailed (PrintRegistry.cs:177-206; RG07).
- **Signing oracle.** `IRegistrationKeys.SignRs256(id, data)` is public, so any in-process holder of the material can have any stored key sign arbitrary bytes. This is the design the kit states (P2 step 6); the key itself never leaves. Info.

## Findings
No Blocker. No Major.

- **m1 (Minor, relay accuracy).** STATUS says mSignerSha1 reds "SignerTests.SG02 only (577/1)". That run covered UniversalPrint.Tests only (`mutants_p2.json` names only the `upSigner` suite).
  - By reading, DT03 in AdminApi.Tests would also red under that mutant. DT03 runs the real `RegistrationKeys` and asserts `VerifyData(..., SHA256, Pkcs1)` true (CloudDeviceTokenIssuerTests.cs:69).
  - In the same way, mHostRuleOff was measured at commit 1, before DT12 existed. At the head, DT12 would also red by reading, because the issuer uses the same `PrintRegistrationFlow.IsAllowedEndpoint`.
  - These are stronger coverage than predicted, not a gap. But "only" is suite-scoped, and the kit's rule "a different red set: STOP q" was never checked across AdminApi.Tests. The PR body should say so.
- **m2 (Minor, FOR RECORDS to the issuer's wiring / lane B).** The issuer cannot enforce no-redirect: it takes a bare `HttpClient` and only documents the rule (CloudDeviceTokenIssuer.cs:49, 66).
  - DT06 passes because its fake handler is the client's only handler, so the cell shows that a 3xx is not a 200. It does not show that redirects are off.
  - Suppose the future wiring passes a default `HttpClientHandler` (AllowAutoRedirect = true). A 307 or 308 answer to the token POST would then re-send the signed device assertion to a host the AllowedHosts rule never checked.
  - Owed when the issuer is registered: build it over a no-redirect handler (as `ProductionHandler()` does) and pin that with a cell, as UV05 does for the verb. Not live this wave: no host registers the issuer (STATUS FOR RECORDS; S4).
- **m3 (Minor).** The admin-only fence compares `Resource.IdnHost` to the Graph base host for exact, case-insensitive equality (UniversalPrintRegisterVerb.cs:172).
  - A trailing-dot form such as `https://graph.microsoft.com./` passes the fence and the resource rule. Whether Entra would issue a token for that scope is UNMEASURED.
  - The value comes only from the operator's own configuration, and the admin token still goes only to ServiceBase under the host rule. So this is hardening, not an exposure: strip a trailing dot before comparing, and add one UV03 row.
- **i1 (Info).** Suppose the rollback delete inside `PrintRegistry.Put` fails, after the index put has failed.
  - The entry stays with no index record, and the flow then deletes the local key. A later run prints `present` for that flavour, while the issuer returns NotFound for it.
  - This fails closed, but leaves a stuck flavour that needs manual cleanup. It falls under the stated orphan-report later work (D4).
- **i2 (Info).** Some buffers are not zeroed: the token form, which holds the signed assertion (bound to the nonce, so short-lived), the challenge body, and the copy of registry JSON (the registry is not secret, by design). The token answer and the key bytes are zeroed.
- **i3 (Info).**
  - The issuer certificate file, which is the trust root for the issued certificate, is refused when the file itself is a symlink. Its permissions and owner are not checked, and a symlinked parent folder is not refused.
  - The verb prints the device-code user code and the verification address once: D5's stated exception, and short-lived.
- **i4 (Info).** The AdminApi assembly now also ships in the oxpd1 edition (hosted 46/47 to 48/49). Expected from the unconditional reference. STATUS's GUARD CHANGE line names only the 48/49 to 50/51 pair.

## Tests (B-list item 3)
These security-relevant cells have no measured mutant: DT06, DT08, DT09, DT10, DT11, DT12, RG04, RG06, RG07, RF10, UV05 and UV08.

Each has an in-cell control, or a positive path that the same rig exercises: the DT11 control issues for the real id; DT08, RF10, RG06 and UV08 have planted needles; the UV01 control runs with the switch on. By reading, DT12 and DT03 are reddened by the existing mutants (m1). No assertion I read would pass on the defect it names.

## Check-runs (GET)
windows, linux, secret-scan and rules: all completed success on d23589a7861a85d1343c78d9c5fedad1f53e5275.

VERDICT B3076B: GO
