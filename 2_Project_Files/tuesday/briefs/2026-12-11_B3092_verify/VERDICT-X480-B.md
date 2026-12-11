# VERDICT X480 Reader B (adversarial, security), commission B3092 (shape B3075)

Written Fri 11 Dec 2026 21:27:25 AEDT (date). Model Opus. Read only: gh api -X GET (project GH_CONFIG_DIR by path), lane gate/ and logs/ listed, kit + receipts' named briefs + STATUS read. No build, test, fetch, write under !CODING. Code read from contents GETs at deca8c6a into the scratchpad.

## Subject re-read by GET (Fri 11 Dec 2026 21:25:39 AEDT)
- matching-refs heads/b3069b: refs/heads/b3069b/x480-oxpd-flow1-device-registration deca8c6a8f1a35875f0560092154d0c0de63451d. main d75190c1e7227afe111e1ea7c033b2b7e3a359ed.
- compare main...deca8c6a: ahead 1, behind 0, merge base d75190c1. Files (8, = kit OWNED PATHS):
  A src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Action.cs +232; M Oxpd1Client.cs +5 -3; A Oxpd1Security.cs +121; M README.md +11;
  A src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs +226; A SecretStoreSecurityKeyStore.cs +107;
  A tests/Datasec.Suite.Adapters.Oxpd1.Tests/ActionSecurityRegistrationTests.cs +202; A tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs +289.
- check-runs on deca8c6a: secret-scan, windows, rules, linux: completed success. No CodeQL on a branch push (read on the PR).

## Job 1: the dry-run boundary (RV = Oxpd1RegisterCardReaderVerb.cs at deca8c6a)
Path: RV:85 TryOptions(args, required [--serial,--action-target,--addressing], flags [--execute]) -> RV:93 device table lookup (SuiteHostException -> refuse, RV:98-101) -> RV:103-113 target checks -> RV:116-126 addressing -> RV:128-129 new GUIDs -> RV:130 if (!options.ContainsKey("--execute")) prints 5 lines, returns 0 at RV:136. The port maker ports() is first invoked at RV:162 and the first device call is RV:164, both only after RV:139 (execute branch). The store is first touched at RV:145.
- Default (no flag): returns at RV:136; ports never invoked; store never touched. KS02 asserts port.Made empty, Calls empty, store empty.
- Malformed / case / repeated flag: TryOptions (Oxpd1OnboardAgentVerb.cs:330-356) is ordinal; "--EXECUTE", "--execute=1", "-execute" are neither a flag nor a required name -> false -> RV:87 refuse "usage" (exit 2) before any lookup. A repeat hits options.ContainsKey(word) -> false. "--execute" cannot be swallowed as a value (a value starting "--" is refused). So no non-execute argument list reaches RV:139.
- Exception paths before RV:139: only PanelDevices.Read / Uri.TryCreate; a non-SuiteHostException propagates out of RegisterAsync with no port made and no store touched. No catch routes into the execute branch.
- The production port (RV:25-33) passes execute=true to the registrar, so the dry-run guarantee rests on RV:130 alone; that is the kit's design (SPEC 5) and the only caller of the port is the execute branch.
Result: no path without --execute reaches a client call. PASS.

## Job 2: undo before change
- RV:139 Undo() prints "UNDO unregister-action-agent <actionId>" then "UNDO unregister-security-agent <securityId>" (RV:214-218) BEFORE the try block: before the response key issue (RV:147), the client issue (RV:160), PutDeviceClient (RV:161), the port maker (RV:162) and the first register (RV:164). Order = kit SPEC 5 order.
- Security No (RV:167-171): Forget + DeleteDeviceClient, end line, 17. Security Unknown (RV:172-175): OWED unregister-security-agent <id>, no action call, 16. Action No/Unknown (RV:186-193): OWED security undo, 17/16. All as SPEC 5. The UNDO lines precede every one of these ends.
- KS03 asserts output at first port call == exactly the two UNDO lines (test:113-114) and call order security, action; KS05 asserts exit 16, calls [security], the OWED line. Mutant reds (RELAYED from STATUS and the lane's mut-r2-*.log counts, NOT re-run): mUndoAfter {KS03}, mActionFirst {KS03, KS05} (ANSWER-1 ruling (a)). PASS.

## Job 3: secrets
- Records: Oxpd1ActionAgentRecord / Oxpd1SecurityAgentRecord ToString = type name (Action.cs:77, Security.cs:62); refusals are ArgumentException naming the parameter with a fixed text (Action.cs:151-160, 59, 80, 86; Security.cs:31, 37); GA01 asserts the token not in e.Message (GAT:63). Oxpd1RegistrationResult.ToString overridden (Action.cs:102); its Request is the SHOWN envelope (Action.cs:170, body(w, true)) with Placeholder for token / client id / secret (Action.cs:226, Security.cs:105-106); its FaultCode is scrubbed of moreSecrets in the client (Oxpd1Client.cs:145, 189, 345).
- Client change (OC): moreSecrets appended to the scrub list for record and fault code; nothing else. The production port's client is opened with NO record file (RV:209), so no request record is written at all.
- Verb output: only fixed words, GUIDs and the outcome enum name (RV:132-135, 184, 199, 216-225). End() never prints FaultCode/Status/Request. The catch (RV:196-201) prints one fixed line, type and text dropped. KS03 asserts serial, client id, secret, token, target and route path absent; KS05 asserts the fault code (holding client id + secret) and a throw message (holding the secret) absent.
- SecretStoreSecurityKeyStore: reads/writes ONLY the ISecretStore given by its Func, names oxpd1/security-secrets/<sha256hex(clientId)>, oxpd1/security-response-key, oxpd1/security-clients/<sha256hex(deviceKey)> (KS.cs:19-23, 102-106). Readable back: client secret by client id and response key (the IOxpd1SecurityKeyStore interface, AGS/IOxpd1SecurityKeyStore.cs:9-25) plus the internal TryGetDeviceClient (returns a client id, not a secret; kit SPEC 4 names it). Nothing beyond the kit's interface. TryGet copies and disposes the store value (KS.cs:94-97); puts zero their temp buffer. ToString fixed (KS.cs:84).
- Tests: synthetic values only: test-token-0000, test-client-0000, test-secret-0000, test-reader-0001, test-pin-0001, all-zero 48-byte key, PEM of 'A's, *.example.test, 127.0.0.1, GUIDs 00000000-0000-4000-8000-0000000000a00x; each defined once per file. Client ids/secrets/tokens in RVT are generated by the code under test inside the cell. PASS.

## Job 4: who chooses the inputs
- Serial: caller-chosen, but must match an entry of the host's device table (RV:93); the device host, SOAP port, certificate pin and admin password setting come from that entry, not the caller (RV:142).
- Secret / client id / token / response key: never caller-chosen; issued by RandomNumberGenerator (Oxpd1SecurityCredentials.cs:56-74; RV:178).
- Action target: caller-chosen, checked https, default port, no user info, <= 256, no query/fragment, path == Oxpd1ActionRoute.Path (RV:103-113). The HOST is not checked. Dry run: harmless (nothing sent; the target is not even printed). With --execute: a mistyped or hostile host makes the device send its OwnedAccessory and HidReport trigger events (card-tap events) to that host on the route path. The kit's SPEC 5 parenthetical lists the checks and names no host check, so per the commission this is Info, not a finding.

## Findings
- Blocker: none. Major: none. Minor: none.
- Info 1 (limit for the wiring lane, recommended before any --execute device run): RV has no host check on --action-target. The enrol verb it is "refused as" does have one (Oxpd1EnrolPanelKeyVerb.cs: SuiteHostOptions.HostName required, then target.IdnHost equal OrdinalIgnoreCase, "The key travels only to this server's own entry"), and the onboard verb builds its target from HostName. Tuesday may read "refused as the enrol verb" as including it; the kit's own list does not, so Info. Recommend the wiring lane add the same IdnHost == SuiteHost:HostName refusal plus a KS04 row.
- Info 2 (seat choice: client secret printable ASCII no space): stricter than SPEC 3's "8-32"; issued secrets are base64url so nothing issued is refused; HP's schema range unchanged. Not a finding. Side note: the record-file Scrub (Oxpd1Client.cs Record, ordinal text match on the raw envelope) would miss a caller-supplied secret holding & or < (XML-escaped in the envelope); unreachable here (issued base64url values, no record file in the production port).
- Info 3 (seat choice: device key = the table entry's serial): correct (canonical, not the caller's spelling). The key name is an unsalted SHA-256 of a low-entropy serial, so a store reader could confirm a guessed serial; the kit asks only that no name HOLD the device key. Not a finding.
- Info 4 (seat choice: on action Unknown only the security OWED line is printed): exactly SPEC 5. The action agent may be on the device; its UNDO line was printed first (RV:139). Not a finding.
- Info 5: dry-run UNDO lines carry GUIDs fresh to that run (RV:128-129); an --execute run issues different ids, so a dry run's UNDO lines never apply to a later executed run. Worth one line in the wiring lane's operator text.
- Info 6: no cell drives a malformed / upper-case / repeated --execute through RV itself; TryOptions refuses each (shared, landed code). Not required by the kit.
- Info 7: an execute run on a device that already has a client overwrites the device-client entry; the earlier client's secret stays in the store and any earlier security agent stays on the device. Not in the kit's scope; a re-registration lane should own it.

## Relayed, not re-run
STATUS: hosted run 48760590327 PASS (hosted-deca8c6a.out last line read: "HOSTED deca8c6a8f1a35875f0560092154d0c0de63451d: PASS", RULES clean 1262, unit 168 floor 168); whole 6493 = 6472 + 21 (kit predicted +21: GA 12 + KS 9). Mutant reds mTokenShown {GA02}, mSecretShown {GA05}, mActionFirst {KS03, KS05} (ANSWER-1), mUndoAfter {KS03}, mRawName {KS01}: as the kit predicts (as amended). Lane mut-r2 logs: failed 1/2/1/1/1 as those sets.

VERDICT B3092B: GO
