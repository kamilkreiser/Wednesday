# VERDICT B3133A: G1 gate, X498 (kit B3132A), OXPd_2, branch b3132a/x498-oxpd-action-token-fallback

Reader A, 2026-12-12. READ-ONLY. No build, no git write, no message. GitHub by `gh api -X GET` under the OXPd_2 GH_CONFIG_DIR only. Scratch: `/private/tmp/claude-501/s/763807671397/b3133/`.

## Inputs read
- Commission `2026-12-12_B3133_X498-G1-GATE_COMMISSION.md` (whole).
- Kit `2026-12-12_B3132A_SEAT-X498_oxpd-sunday-action-token-fallback.md` (whole, 79 lines, Stamp S1-S8, last line READ-WHOLE-BY-TUESDAY: DONE).
- Drafter report `2026-12-12_B3132_DRAFTER-REPORT.md`, ANSWER-1 (Q-A to Q-D), ANSWER-2 (Q-E) (whole).
- Seat STATUS `<project>/1_Project_Definition/Briefs/2026-12-12_B3132A_X498_STATUS.md` (whole; last line `READY B3132A-X498: 8080ece67b0ade96ef2b399053b9bf2619d5223b`).
- RUN by GET: compare `3834af22...8080ece6`: status ahead, ahead_by 1, behind_by 0, 10 files = the kit's OWNED list (2 added: ITK, STK; 8 modified), +555 / -9; one commit, parent 3834af22. `heads/main` = 3834af227eb681602a4fa55513b009104a878d7b (unchanged); branch head = 8080ece67b0ade96ef2b399053b9bf2619d5223b; open PRs 0.
- RUN by GET: every touched file raw at both refs (ITK and STK 404 at base: control, the 8 others fetched), plus at head: `Oxpd1CallbackCredentials.cs`, `ISecretStore.cs`, `SecretValue.cs`, `SecretNames.cs`, `LocalSecretStore.cs` (grep), `SecretStoreCallbackHashStore.cs`, `Directory.Build.props`, both csproj of the C7 question, HP's `action.wsdl` and `actionagent.xsd`.
- RUN by GET: run 48898295370 (head 8080ece6, attempt 1, conclusion failure): secret-scan success, linux success, rules success, windows failure. READ (seat lane, read only): `logs/hosted/job-windows.log` and `logs/mutants.out`.

## Findings

### Blocker
None.

### Major
None.

### Minor
- **m1** `src/Datasec.Suite.Server/README.md:981-983` (L8; SPEC 7 text, verbatim as the kit words it) READ. The clause "an unregister or a re-registration leaves the earlier record, which the signature's binding to the device's current client still refuses" is broader than the code. The binding is device to client (`IsDeviceClient(device, clientId)`, EP:108), not token to client. A stale record names the SAME device. So a request with the old token, signed by that device's CURRENT client, is still taken. What actually stops a holder of the old token alone is the HMAC secret of the current client, not the binding. There is no exposure beyond what that secret already grants. The fault is in the kit's wording, not in the seat's work, and the kit is closed, so there is no change for the seat. Tuesday may want to say this one sentence more exactly in the PR body or in a follow-up.

### Info
- **i1** `src/Datasec.Suite.Server/Oxpd1/SecretStoreActionTokens.cs:64` READ. `Put` accepts any device key of 1 to 64 printable ASCII characters, as SPEC 3 says. That is wider than `Oxpd1CallbackCredentials.IsDeviceKey` (letters, digits, hyphen). Such a record is written but `TryVerify` never takes it (STK:114). This fails closed.
- **i2** `src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs:203-206` READ. The record is written before the action register, as SPEC 6 says. An exception inside the register is caught at :223, prints "failed" and leaves the record. The undo lines do not name the record. The class doc (store as it stood at the throw) and L8 (removed by hand) cover this.
- **i3** Wrapping only: `Oxpd1ActionEndpoint.cs:10-12` (rewrapped, uses `<see cref="Tokens"/>` where SPEC 2 has backticks: the seat's D1), `Oxpd1RegisterCardReaderVerb.cs:47-49` (rewrapped), and `Action/README.md:58` (one unwrapped line). READ. The text equals the SPEC.
- **i4** `IOxpd1ActionTokens.cs:10-13` READ. A doc summary on the method, beyond SPEC 1's type doc. Doc only.
- **i5** STK:99 READ. The store is read only for a token-shaped candidate, so timing tells a shaped value from an unshaped one. It also tells an existing record from a missing one, but only to someone who already holds a token (the name is a domain-separated SHA-256). This is the residual the stamp names (S1, item 15).
- **i6** Commit message READ. Its only host-like text is the attribution trailer `noreply@anthropic.com`. It names no person or project host. The commit author is the repo's identity, as the kit says.

## 1. CODE against SPEC 1-7 (READ; diff RUN by GET, every changed line accounted)
- Line count: 555 added = ITK 15 + EP 9 + AR 2 + ACR 1 + CTW 5 + RCV 6 + STK 214 + SRD 4 + WRT 258 + RCT 41. 9 deleted = EP 3 (2 summary lines, the old :61), AR 1, ACR 1, RCV 1 (doc), SRD 1 (row :30), WRT 1 (class summary "WR01 to WR09" becomes "WR01 to WR16"), RCT 1 (FakePort return line). No other changed line.
- **SPEC 1 ITK**: namespace, signature and type doc are word for word.
- **SPEC 2 EP**:
  - `Tokens` member after `Parser` (EP:35-37), doc word for word.
  - EP:66-67 is word for word: `if (!credentials.TryVerify(request.Authorization, out string device)` / `&& (Tokens is null || !signature.On || !Tokens.TryVerify(request.Authorization, out device)))`.
  - The summary's order sentence adds the clause (i3).
- **SPEC 3 STK**:
  - The members: `internal sealed`, namespace `Datasec.Suite.Server.Oxpd1`, over `Func<ISecretStore>`, resolved per call. `Prefix` = `"oxpd1/action-tokens/"`. `TokenLength` = 32. `IsToken`: 32 characters, ASCII letters or digits, `-` or `_`.
  - Record name (STK:198-212): the prefix and lower-case hex of SHA-256(ASCII `"oxpd1 action token name\n"` followed by the token's UTF-8). This is 84 characters and valid under `SecretNames`.
  - Record value (STK:69-74): SHA-256(token) || ASCII(deviceKey).
  - `Put`: throws ArgumentException with `nameof`, and the message holds no value. It checks the token, then the device key 1-64 printable ASCII, and zeroes the value in `finally`. `ISecretStore.Put` takes a span and the store copies it, so zeroing is safe.
  - `Delete`: does nothing for a value that is not a token.
  - `TryVerify`: the candidate rules are as written. It reads the store once, with one `TryGet`, only for an IsToken candidate. It makes one `FixedTimeEquals` on every path. With no record, or a record of 32 bytes or fewer, it compares against `_decoy`, 32 random bytes drawn once in the constructor. It returns true only when the values are equal AND the rest of the record passes `IsDeviceKey`; otherwise it returns `""`. There is no logger. `ToString` = `"SecretStoreActionTokens"`.
- **SPEC 4 CTW**:
  - `ActionTokens` sits after `Contexts` (CTW:163-165), doc word for word.
  - It is set at CTW:140, right after `Contexts = contexts;`, inside the private on-constructor that both the cells' seam and `On` (production seam) reach.
  - The Off constructor (CTW:97-103) is unchanged, so `ActionTokens` is null. `ToString` is unchanged.
- **SPEC 5 ACR:33**: word for word. No other code line.
- **SPEC 6 RCV**:
  - `tokens` and `Put(device.Serial, token)` come right after the token draw (:203-204), before the action register.
  - `tokens.Delete(token)` is the first line of `case Oxpd1Applied.No:` (:213). Unknown keeps the record.
  - The :47 clause is replaced as written. No output line changed.
- **SPEC 7 docs**: AR:25 phrase, AR Limits line, SRD:30 appended sentence and SRD L8 (:981-983) are all word for word.

## 2. SECURITY (READ)
Inputs, who chooses them, and the bound that stops each case:
- **Authorization header** (any network caller of POST /oxpd1/agents/action; the route needs HTTPS, ACR:37):
  - Two or more lines become null (ACR:44), so there is no candidate and no store read.
  - Over 256 characters (`MaxAuthorizationLength`, STK:144) there is no candidate.
  - Bearer (ignore case): the rest, exact. Leading or trailing space fails IsToken.
  - Basic (ignore case): `Convert.TryFromBase64String` into a buffer sized `len/4*3+3`. It never throws; a buffer too small or bad base64 returns false. The text after the FIRST colon is read as ASCII. Non-ASCII bytes become `?`, which fails IsToken. The user name is ignored, which is SPEC Q1(a).
  - Raw: the whole value.
  - (a) Exceptions: no path from a chosen value throws. `HashInto` and `NameOf` run only on shaped text or `""`. Only a store failure throws (SPEC: it propagates). ACR:67-72 turns it into 503 with no body and a fixed log line, and the exception text is never written.
  - (b) Taken wrongly:
    - Wrong or short token: SHA-256 differs or IsToken fails.
    - Other device: the token is taken, then the binding check `IsDeviceClient(device, clientId)` at EP:107-108 refuses. WR12 other-device covers this.
    - Seam off: `!signature.On` (EP:67). WR16.
    - Switch off: `Tokens` is null because the Off tap never sets it (CTW:97-103, ACR:33). WR10.
    - Production seam: the token is reachable with the switch on, but the HMAC verify at EP:107 refuses an unsigned request. WR13.
    - The token path is unreachable unless `Tokens` is set AND `signature.On`. `Tokens` is set only by the on-constructor.
  - (c) Leak: STK has no logger. The ArgumentException texts are fixed. `SecretValue.ToString` is a mask. The route logs fixed words only (ACR:99-112). No added line prints a token. KS06 and the seat's token census (relayed) agree.
- **Store record bytes** (written only by the register verb's operator through `Put`; internal): a record of 32 bytes or fewer goes to the decoy compare. If the device part is not a device key, the result is false.
- **Device key**: in `Put` it comes from the panel table's `device.Serial` (the operator's configuration). In `TryVerify` it comes from the record and is gated by `IsDeviceKey`.
- **Confirmed by reading**:
  - ONE store read per call, and only for an IsToken candidate (STK:99, short-circuit `shaped &&`).
  - ONE FixedTimeEquals per call on every path (STK:112, unconditional).
  - The decoded Basic buffer is zeroed (STK:179), and so are the stored copy (STK:128), the presented hash (STK:125), and the UTF-8 copies in `HashInto` and `NameOf`. `SecretValue` is disposed, which zeroes it.
  - The switch-off and seam-off refusals are byte for byte main's: the same `Refused()`, and the condition reduces to main's expression.
  - The signature and its binding run after a token is taken (EP:102-118).
- **Residual**: i5, and m1's stale-record nuance.

## 3. CELLS (READ; mutant reds RELAYED from the seat's `logs/mutants.out`, which I read)
- **WR10** (8 rows, switch off, a record for A stored): each row is 401 with the challenge and no signature header.
  - The `wrong-password` row changes the last base64 character of HostBasic. 26 + 1 + 43 = 69 bytes, so there is no padding and the change alters the password, not the framing.
  - `signature-header` uses `Oxpd1ActionNames.SignatureHeader` beside a good credential.
- **WR11** (4 rows): 200 and the signature header, over `BoundSeam` (On, verifies, binds A only), through `OnBound(null)`.
- **WR12**: 5 rows through the host, plus `bearer-trailing-space` through `DirectAsync(new BoundSeam(), ...)` as Q-B rules. 401. The 5 host rows also check the challenge and the absence of the signature header.
- **WR13**: production seam, unsigned Bearer token: 401, no signature header.
- **WR14**: as Q-A words it.
  - The name holds neither the token nor DeviceA.
  - The value holds no token bytes, its first 32 bytes are SHA-256(token), and the rest equals ASCII(DeviceA).
  - Delete empties the prefix.
  - `Off.ActionTokens` is null; an on tap's is not.
- **WR15**: `PrefixBrokenStore` throws on TryGet under the prefix: 503 and an empty body.
- **WR16**: endpoint over `Oxpd1ActionSignatureOff` with Tokens holding the token: 401.
- **KS06**:
  - Yes: one record, `TryVerify("Bearer " + token)` gives `Serial`.
  - No (17): no record.
  - Unknown (16): one record.
  - In all three, the output does not contain the token (checked by booleans).
- **No assertion removed or loosened**: the 2 deleted test lines are the class summary and the FakePort return. The return keeps `Applied.Yes` and `record.Id` for every existing cell; `ActionApplied` defaults to Yes.
- **Mutants**: for each, whether a cell would see it (READ), against the seat's measured reds (RELAYED, read in `mutants.out`). All 8 are equal to the kit's sets as widened by ANSWER-1 Q-C and Q-D.

| Mutant | READ: would a cell see it | RELAYED: seat's red set |
|---|---|---|
| mNoTokenPath | WR11 x4 (the token is never taken). WR15 (the store is never read, so the answer is 401, not 503). | WR11 x4 + WR15 |
| mNoSeamGate | WR16 | WR16 |
| mOffTokens | WR14's `Assert.Null`. WR10 stays green because the seam is off. | WR14 |
| mDeviceLost | WR11 (the binding refuses `""`). KS06's `Equal(Serial)`. | WR11 x4 + KS06 |
| mBearerOnly | WR11 basic, basic-empty-user | WR11 basic, basic-empty-user |
| mVerbNoPut | KS06 | KS06 |
| mVerbNoDelete | KS06 | KS06 |
| mValueIsToken | WR14, WR11 x4, KS06 | WR14 + WR11 x4 + KS06 |

  Each mutant's build was ok (RELAYED). Constant time and the decoy are not cells; they were checked by reading in section 2.

## 4. Windows C7 (RUN by GET, READ)
- `tests/Datasec.Suite.Contracts.Tests/Datasec.Suite.Contracts.Tests.csproj:10` has ONE ProjectReference, `src/Datasec.Suite.Adapters.Oxpd2`. Its one Compile glob is `contracts/oxpd2/generator/**`.
- `Datasec.Suite.Adapters.Oxpd2.csproj` has 0 ProjectReference (grep count 0; control: Contracts.Tests 1).
- `Directory.Build.props` has 0 ProjectReference or Compile items naming Oxpd1 or Server (control: the word `Project` 4 hits).
- None of the 10 changed paths is in that closure.
- Job 150382487230's log (the seat's copy) shows ONE failure: `GatewayStubTests.C7_healthcheck_answers_healthy` (11 s 122 ms), OperationCanceledException at GatewayStubTests.cs:37. Totals: 6662, failed 1, succeeded 6640, skipped 21.
- I agree with ANSWER-2. The PR's own windows run is the judge, and a second C7 red is investigated before any merge.

## 5. Hygiene (RUN)
- Over the 555 added lines and the commit message: non-ASCII 0; `X4[0-9]{2}` 0; `B3[0-9]{3}` 0; the names kam, kreiser, tuesday, wednesday, friday, philip, anupam 0.
- Domain-like strings: 0 in the added lines; in the message, only the attribution trailer (i6). Credential patterns (`password=`, `secret=`, key headers, 64-hex) 0.
- Controls: a planted line fires 1 each on non-ASCII, X4xx, B3xxx and name. The domain grep fired on the trailer.
- The tokens are synthetic: `SYNTHETICactiontoken0000000000NN`.

## PR BODY

**Server: the OXPd 1.x action route also takes the action agent's runtime token, lab switch only**

### What changed
- Behind the existing lab switch `Suite:Oxpd1:CardTap` (off by default), `POST /oxpd1/agents/action` also takes the runtime token that the card reader verb registered the action agent with, in place of the device's callback credential.
- The token is taken only with the signature seam on. The OXPd signature, and its client's binding to the token's device, are still checked after the token is taken.
- With the switch off, nothing changes.
- `IOxpd1ActionTokens` (new, agents) and `Oxpd1ActionEndpoint.Tokens` (null by default). The first check is now: the credential, or (seam on, `Tokens` set) a runtime token.
- `SecretStoreActionTokens` (new, server) works over the host's secret store:
  - It keeps SHA-256(token) and the device key under `oxpd1/action-tokens/<hex SHA-256 of a label and the token>`, never the token itself.
  - It reads the token as Basic with any user name, as Bearer, or alone.
  - It makes at most one store read per call, and only for a token-shaped value.
  - It makes one constant-time compare on every call, with a random decoy when there is no record.
- Card tap wiring: only the tap that is on carries the token store. The action route passes it to the endpoint.
- Card reader verb: keeps the token's hash before the action register, removes it when the device did not take the register, and keeps it when the result is unknown. Its output lines are unchanged.
- Docs: the agents' action README and the server README (action route row, Limit L8).

### Cells
- WR10: switch off, every form is refused exactly as main refuses it (8 rows).
- WR11: switch on, each of the 4 forms is taken for the bound device.
- WR12: refused for a wrong, short, unknown, trailing-space, two-line or other-device token (6 rows; the trailing-space row runs against the endpoint directly).
- WR13: the production seam refuses an unsigned token.
- WR14: the record's form; only a tap that is on has a token store.
- WR15: a token store read that throws gives 503 with no body.
- WR16: the token path needs the seam on.
- KS06: the verb keeps the record on Yes, removes it on No, keeps it on Unknown, and no output line holds the token.

### Measured (relayed vs re-run)
- RELAYED from the seat:
  - S0 Server.Tests 1378/0.
  - Red-first 1401/7, equal to the prediction.
  - After the work: 1401/0, build with 0 warnings and 0 errors.
  - 8 of 8 mutant red sets equal to the kit and ANSWER-1.
  - Whole run 6662/0.
  - `RULES: clean (1320 files)`.
  - Censuses at 0, with controls that fire.
- RE-READ by the gate (GET):
  - Compare: ahead 1, behind 0, the 10 OWNED files.
  - Hosted run 48898295370 at 8080ece6: linux success, rules success, secret-scan success, windows failure.
  - The windows job log shows a single failure, `Contracts.Tests` C7.
  - The mutant log equals the relayed sets.
- Nothing was built or run by the gate.

### Limits
- L8: the action route also takes the card reader action agent's runtime token while the switch is on. Its record stays until removed by hand: an unregister or a re-registration leaves the earlier record, which the signature's binding to the device's current client still refuses.
  - Gate note: the binding is device to client, so a stale token of the SAME device signed by that device's current client is still taken. What really stops someone holding only an old token is the current client's HMAC secret.
- Through the host, a trailing space after the token is trimmed before the route reads it, and the request is taken (ANSWER-1 Q-B, MEASURED 200 through the host). The cause is named as the HTTP server's header trim, UNMEASURED by source.
- PREMISE: HP's contract in the repo names the action agent's runtime token only for calls the solution makes to the printer (action.wsdl:241), and the ActionTriggered message carries no token field (actionagent.xsd:303-318). Which Authorization the printer sends, if any, is UNMEASURED: Sunday's first-trigger record decides whether this path is used.

### What is NOT run
No device, no printer, no `oxpd1-register-card-reader --execute` (registration), no deploy.

### Windows C7 note
- The hosted windows leg at 8080ece6 was red on `Datasec.Suite.Contracts.Tests.GatewayStubTests.C7_healthcheck_answers_healthy` only: the gateway stub host start was cancelled at its 10 s guard.
- Contracts.Tests references only `Adapters.Oxpd2`, which references no project, so no changed file can be loaded by it.
- There is an earlier unreproduced windows C7 failure under BACKLOG item 78.
- This PR's own windows run judges the leg. A second C7 red is investigated before any merge.

VERDICT B3133A: GO
