# VERDICT X480 Reader A (commission B3092, shape B3075 Reader A list)

Reader A, model claude-opus-5-5. Started Fri 11 Dec 2026 21:25:24 AEDT (`date`); GitHub reads Fri 11 Dec 2026 21:25:52 AEDT; written after Fri 11 Dec 2026 21:27:53 AEDT (`date`).
Method: read verbs only. `gh api -X GET` under GH_CONFIG_DIR=<OXPd_2>/4_Credentials/.gh-config (passed by path, no file opened). The 8 head files were read by contents GET at deca8c6a, and the two M files plus the cited BASE files at d75190c1, into my scratch folder `/private/tmp/claude-501/s/957473529696/scratchpad/b3092a/`. In the lane I read only `gate/`, `scratch/` (listing) and `logs/`. I did not read the lane clone. No build, test, fetch or write outside this file.
Read whole: commission B3092, commission B3075, kit B3069B (64 lines, 26276 B), CHECK-RECEIPT (B3073D), REBASE-RECEIPT (B3078D; read with long lines cut at 500 columns), rulings B3072 (lane D: no FOR-TUESDAY items), fix report B3071D, drafter report B3069, ANSWER-1, STATUS (last line `READY B3069B-X480: deca8c6a8f1a35875f0560092154d0c0de63451d`), project CLAUDE.md.

## Subject, re-read by GET (21:25:52)
- matching-refs heads/b3069b: `refs/heads/b3069b/x480-oxpd-flow1-device-registration deca8c6a8f1a35875f0560092154d0c0de63451d`. Main `d75190c1e7227afe111e1ea7c033b2b7e3a359ed`. Open PRs 0.
- compare d75190c1...deca8c6a: ahead 1, behind 0, merge base d75190c1, 8 files:
  - added `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Action.cs` +232
  - modified `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Client.cs` +5 -3
  - added `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Security.cs` +121
  - modified `src/Datasec.Suite.Adapters.Oxpd1/README.md` +11
  - added `src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs` +226
  - added `src/Datasec.Suite.Server/Oxpd1/SecretStoreSecurityKeyStore.cs` +107
  - added `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ActionSecurityRegistrationTests.cs` +202
  - added `tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs` +289
  These equal the kit's OWNED PATHS (M OC, OR; A OA, OS, KS, RV, GAT, RVT) and `<lane>/gate/owned_x480.txt` (8 rows). Nothing is outside them.
- Check-runs on deca8c6a: secret-scan, windows, rules, linux all `completed success`. No CodeQL on a branch push: it is read on the PR.
- Commit: one parent; author and committer are the repo's configured address. Subject matches the kit's frozen subject exactly.

## 1. Diff against kit, rulings and ANSWER-1
- OC (`Oxpd1Client.cs:130-145`): one last optional `moreSecrets` passed to `SendAsync`, plus its doc sentence. Nothing else changed. Matches SPEC 1.
- OA (`Oxpd1Action.cs`): matches SPEC 2.
  - Record checks: id not empty; name 1-100 printable; target absolute https, no user info, <=256; token 8-32 no space.
  - AgentContext 1-256; timeouts 1-300 with default 5, the same as `Oxpd1SignInAgent` (`Oxpd1Writer.cs:166-176,202-204`).
  - Fixed triggers (`:18,217-224`), `Unfiltered` with an empty value. Polling false/60 (`:227-228`). action.xsd order.
  - Shown token is the Placeholder (`:226`). ToString returns the type name (`:77,102`).
  - Dry run returns before any send (`:171-174`). Execute makes ONE `SendAdminReadAsync` with `moreSecrets` = [token] (`:178-179`).
  - The Applied map is byte-equal in shape to the writer's (`Oxpd1Writer.cs:636-641`). Undo is null on No (`:186-187`).
- OS (`Oxpd1Security.cs`): matches SPEC 3.
  - security.xsd order; `reserved` 0; no callback URIs and no accessory ids (Q4).
  - Shown form has the Placeholder twice (`:105-106`). `moreSecrets` = [client id, secret] (`:79`).
  - PEM header check (`:29`); 1-8 service ids, none empty and none twice (`:35`).
- KS (`SecretStoreSecurityKeyStore.cs`): matches SPEC 4. Names follow the form of `SecretStoreCallbackHashStore`: `oxpd1/security-secrets/`+sha256hex, `oxpd1/security-response-key`, and `oxpd1/security-clients/`+sha256hex(device key). Device-client Put, TryGet and Delete are internal.
- RV (`Oxpd1RegisterCardReaderVerb.cs`): matches SPEC 5 line by line.
  - Arguments: `TryOptions` with 3 required options and the flag `--execute` (`:85`). Device and options as the enrol verb (`:90-101,142`). Target refusals as listed (`:103-113`). Addressing 2004/2005 (`:115-126`).
  - Dry run prints the 5 lines in the kit's order, returns 0, calls no port and does not touch the store (`:130-137`).
  - Execute: the UNDO lines come first (`:139`), then the response key if none is held (`:145-152`), Issue + PutDeviceClient (`:160-161`), then the security register with [actionId] (`:163-164`).
  - Ends: security No forgets the client and deletes the device client, exit 17 (`:167-171`). Security Unknown prints OWED, makes no action call, exit 16 (`:172-175`).
  - Token is 24 random bytes in base64url and is not kept (`:178`). Action Yes/No/Unknown give 0/17/16, each with the security OWED (`:181-194`).
  - Any exception prints one `failed` line, exit 8, and passes on no text (`:196-201`). The verb is not in the verb list (Q1).
- OR (`README.md:88-98`): one bullet right after the eight-writes bullet, as SPEC 6 says.
- ANSWER-1: mActionFirst's red set {KS03, KS05} was accepted. The seat recorded it in STATUS and the READY summary.
- Not named by the SPEC:
  - `ProductionPorts` (`RV:204-212`), a port maker. Info (I1).
  - The client id also refuses a space. Info (I2).
  Neither breaks the closed SPEC.

## 2. Comments, README, commit message true at head; no ids, names or non-ASCII
- My regexes over all 8 head files gave 0 hits each: X4nn, B3nnn, a person-name list, and non-ASCII (control string fired 1/1/1/1). The STATUS records the seat's words.py on the commit message and added lines as clean (relayed). The commit message is ASCII and has no ids. Its trailer is the standard co-author line.
- **Minor M1** `Oxpd1Security.cs:7-8`: "(a client id and its secret, which HP takes on a register and never gives back)". In HP's contract only `clientSecret` is write-only: security.xsd:81 says "This is a write only property ... a Get will not return a value". `clientId` (security.xsd:63-74) carries no such note. As written, the sentence also claims HP never returns the client id. Fix: "a client id, and its secret, which HP takes on a register and never gives back".
- **Minor M2** `Oxpd1RegisterCardReaderVerbTests.cs:15-16`: "every client id, secret and token a cell reads was made by the code under test inside the cell". This is false for KS01, which reads the file's own `SyntheticClientId` and `SyntheticSecret` (`:49-59`), and for KS05, which reads `SyntheticSecret` (`:205`). Both are defined once in the file (`:32,34`), which ruling R3 allows. Only the sentence is wrong. Fix: "...a cell reads is either defined here (test- prefix) or made by the code under test inside the cell".
- Everything else checked is true at the head:
  - `Oxpd1Action.cs:9-13,29`: id compared case-sensitively per action.xsd; the token is write-only per action.xsd "a Get will not return the value set"; `pollingIntervalMinutes` has no minOccurs, so it is required.
  - `:94-97,105-112`.
  - `Oxpd1Client.cs:130-132`.
  - `SecretStoreSecurityKeyStore.cs:8-16`.
  - `RV:11-13,39-49,55-59,67-71,204-206,223`.
  - GAT header `:9-15`. Its claim that the executed call ends before any connection is borne out by GA07 NoCredential.
  - README `:88-98`: "a dry run reads no setting, opens no connection" matches OA `:167-174`. Placeholder "scrubbed-value text" matches `Oxpd1Soap.cs:30-34`.

## 3. Gates relayed from STATUS (relayed, NOT re-run by this reader)
- Hosted run 48760590327 PASS: total 6493 = main 6472 + 21, both legs; skipped 4/21; GUARD 50/51; RULES clean 1262 (= 1256 + 6); unit 168, floor 168. The lane's `logs/hosted-deca8c6a.out` tail reads "HOSTED deca8c6a...: PASS", "RULES: clean (1262 files)", "UNIT-TEST FLOOR: ran 168, floor 168".
- Against the kit's predictions:
  - +21 new cases (12 + 9): matches. Locally Adapters.Oxpd1.Tests went 402 to 414 and Server.Tests went 1299 to 1308.
  - Red-first: all 21 red, as predicted.
  - Rules: +6 new files, as predicted.
- Mutants, against the kit plus ANSWER-1:

  | Mutant | Red set (STATUS) | Kit / ANSWER-1 | Lane log `mut-r2-*` |
  |---|---|---|---|
  | mTokenShown | {GA02} | = kit | failed 1 of 414 |
  | mSecretShown | {GA05} | = kit | failed 1 of 414 |
  | mActionFirst | {KS03, KS05} | = ANSWER-1 | failed 2 of 9 |
  | mUndoAfter | {KS03} | = kit | failed 1 of 9 |
  | mRawName | {KS01} | = kit | failed 1 of 9 |

  The same sets were recorded at BASE, 49ed8c93 and d75190c1.
- The seat's four choices where the SPEC is silent, judged by the kit:
  - (a) Client secret is printable ASCII with no space: **not a finding.** The SPEC says "secret 8-32". HP's type is xs:string. The issued secret is 32 base64url characters (`Oxpd1SecurityCredentials.cs:22`), so nothing issued is refused. The house meaning of "printable ASCII" is 0x21-0x7E with no space (`Oxpd1OnboardAgentVerb.cs` IsValueShape doc). I2 adds that the client id is held the same way (`OS:27`) and STATUS does not list it: Info.
  - (b) Device key = the table entry's serial: **not a finding.** SPEC 4 says "the device key's hash". `device.Serial` is the table key the verb looked up. The landed enrol verb also keys its records by `device.Serial` (`Oxpd1EnrolPanelKeyVerb.cs` EnrolAsync call).
  - (c) The verb does not check the target's host name: **not a finding against the kit; Info I3.** The kit's RV refusal list is in parentheses and closed: https, default port, no user info, query or fragment, and the exact path. It names no host check. But the landed enrol verb, which the kit says to refuse "as", does refuse a target on another host (`Oxpd1EnrolPanelKeyVerb.cs:122-141`, `:137` "The key travels only to this server's own entry: a target on another host is refused."). A mistyped host under `--execute` would register an action agent whose card events go to that host, covered by this server's security agent. The verb is unwired (Q1), so this is a limit for the wiring lane. Severity is Reader B's to rule (B3092 B item 4).
  - (d) Undo order on Unknown: **not a finding.** The kit says "Action `No`/`Unknown`: `OWED` line for the security undo, 17/16". The code does that (`RV:186-193`). On action Unknown, the action agent's UNDO line was already printed first (`:139`).

## Info (none blocks)
- I1: `ProductionPorts` (`RV:204-212`) is not named by the SPEC. It mirrors the landed `Oxpd1EnrolPanelKeyVerb.ProductionPorts` (`:187`). It has no caller (the verb is unwired) and no cell. I read it as part of "a production port over the registrar".
- I2: The client id refuses a space (`OS:27`). STATUS's list of readings names only the secret.
- I3: There is no host check on `--action-target` (see 3c). This is for the wiring lane.
- I4: The action-end No and Unknown branches (`RV:186-193`) have no cell. The kit's KS05 covers security ends only, so nothing is missing against the kit.
- I5: KS05's fault-code scenario builds the fault from the record's issued client id and secret (`RVT:267`), not from the file's synthetic constants. That is stronger than the kit's wording.
- I6: STATUS Step 0 noted that the kit's sha256 at launch (c7455786...) differs from S1's 89267bbb.... I read that as the pre-stamp hash (the stamp edits came after it). It is noted here and is not a gate item.

## PR BODY
Adapters: OXPd 1.9 action and security agent registration, and a dry-run card reader verb

**What changed**
- `Oxpd1AgentRegistrar` (`Oxpd1Action.cs`, `Oxpd1Security.cs`) makes HP's OXPd 1.9 `RegisterActionAgent`/`UnregisterActionAgent` and `RegisterSecurityAgent`/`UnregisterSecurityAgent` from the committed bindings.
  - It sits beside the writer's closed list of eight writes and does not extend it.
  - Each call is a dry run unless `execute` is set. A dry run reads no setting and opens no connection, and the envelope it returns shows the placeholder in place of the token, client id and secret.
  - An executed call sends one admin request, with those values scrubbed from the record and the fault code.
  - The action agent has two fixed triggers (`OwnedAccessoryEventTrigger`, `HidReportEventTrigger`, both `Unfiltered`) and polling off.
  - The security agent has `OXPdHMAC`, `OXPdResponseSignature`, the action agent as its one service agent, and no accessory id or callback address.
- `Oxpd1Client.SendAdminReadAsync` takes an optional list of extra values to scrub.
- `SecretStoreSecurityKeyStore` keeps the HMAC client secrets, the response key and each device's issued client id in the host secret store, under hashed names. No name holds a client id or device key.
- Operator verb `oxpd1-register-card-reader`:
  - By default it plans only: it prints the two registrations, the two UNDO lines and "DRY RUN: nothing sent", and calls nothing.
  - With `--execute` it prints the UNDO lines first, issues the keys, and registers the security agent. Only when that is applied does it register the action agent, with a random token that is not kept.
  - Ends: exit 16 when an end is unknown (OWED line), 17 when the device does not take a registration, 8 on any failure. No line holds a serial, client id, secret, token, address, path, fault text or exception text.
  - It is not wired into the server's verb list.
- Cells: GA01-GA07 and KS01-KS05 (21 cases), all against fakes, no socket.

**Why**
The product owner asked to build sign-in flow 1 (card tap) the OXPd 1.9 way, with agent registrations of its own for Action and Security. The design had no client of the device's OXPd 1.9 Action or Security service. This lane adds the registration and a guarded operator path to it. The coordinator's rulings (not the product owner's) set the defaults:
- the verb is not wired;
- no `RegisterOwnedAccessory`;
- unfiltered triggers;
- no accessory ids;
- the runtime token is random and not kept.

**Measured (relayed from the seat's STATUS and its hosted run; not re-run by the gate)**
- Hosted run 48760590327 at deca8c6a: PASS. Linux, windows, rules and secret-scan all success. Total 6493 = main 6472 + 21. Skipped 4/21. GUARD 50/51. RULES clean 1262. Unit 168, floor 168.
- Red-first: all 21 new cases red on stubs.
- Mutant reds: mTokenShown {GA02}, mSecretShown {GA05}, mActionFirst {KS03, KS05}, mUndoAfter {KS03}, mRawName {KS01}.
- Both request bodies validate against HP's committed action.xsd and security.xsd (GA03, GA04).

**NOT RUN**
- No device, no socket and no registration on any printer.
- No HID trigger and no card-tap frame.
- The verb is not run from the server's verb list (not wired).
- No `RegisterOwnedAccessory`.
- No route, no phone, no reader, no tenant.
- How a printer answers these calls is UNMEASURED.

**FOR RECORDS** (from STATUS)
- The verb list (wiring lane, after lane A).
- The Server README's verb row.
- `RegisterOwnedAccessory` (the device run decides whether the HID trigger fires without it).
- The device run (the product owner's).
- Seat readings:
  - the secret (and the client id) is held to printable ASCII with no space;
  - the target check keeps the enrol verb's 256-character cap;
  - the verb has no host-name check (a limit the wiring lane should close, as the enrol verb does);
  - the device key is the table serial;
  - on an action No or Unknown end only the security OWED line is printed (the action UNDO line was printed first).

Not deployed; not wired.

## Findings summary
Blocker 0. Major 0. Minor 2: M1 (`Oxpd1Security.cs:7-8`, a comment says HP never returns the client id) and M2 (`Oxpd1RegisterCardReaderVerbTests.cs:15-16`, a comment says every value a cell reads was made by the code under test). Info 6 (I1-I6).

VERDICT B3092A: GO
