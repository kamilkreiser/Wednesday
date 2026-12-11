# VERDICT X463 reader A (B3049A, G1 round 1, whole lane)

Read at Fri 11 Dec 2026 14:08:59 AEDT (printed by `date`). Read only: git --no-optional-locks read verbs on the lane clone, gh api -X GET, cat/shasum. No dotnet run by this reader: every test number below is RELAYED from the seat's STATUS and its lane logs (logs/s4-*.log, logs/hosted3.out), which I read.

## Subject, re-read
- Lane clone HEAD = ef92d7d01f804c70964393527e34897852fd9a0b (= expected ef92d7d0).
- Compare GET 7d93e45f...ef92d7d0: status ahead, ahead_by 1, behind_by 0. Branch b3045a/x463-oxpd-up-cloud-ipp-client = ef92d7d0; main = 7d93e45f3a7065f9b85b2c22959f22621ae9a37f (unmoved).
- Files by GET (11): M Datasec.Suite.slnx; A src/Datasec.Suite.UniversalPrint.Cloud/{CloudIppClient,CloudIppClientOptions,CloudIppError,CloudIppException}.cs, .../Datasec.Suite.UniversalPrint.Cloud.csproj, .../packages.lock.json; A tests/Datasec.Suite.UniversalPrint.Tests/Cloud/{CloudIppClientTests,FakeCloudHandler}.cs; M tests/Datasec.Suite.UniversalPrint.Tests/{Datasec.Suite.UniversalPrint.Tests.csproj,packages.lock.json}. Equal to gate/owned_x463.txt (11 rows) and to the local diff --name-status.
- Commit parent 7d93e45f; author/committer address at datasec.com.au (local part not printed).

## 1. Diff against RULES 1-4 and the Stamp
- RULE 1: the six old-lane keep files hash to the HANDOVER's prefixes (CC e1571a28a863734e, CO fad97c29a2794b6b, CE e1c9944359002b91, CR b9d0cff65b979f26, CT 5b68656d84d5b7b1, FH f37f9946f66a4865); old mut.py bcad8445467448711959. Equal.
- RULE 2, diff of keep text vs the committed blobs: CC = E2 (line 4 `using Datasec.Suite.UniversalPrint.Ipp;` above the Registration using) + E1 (line 7 namespace); CO, CE, CR = E1 only (line 1); CT = E3 exactly (using at CT:6; blank + L1 + L2 at CT:30-32 after the ScannedExtensions line; CT:302 `var files = ScannedFolders`); FH: no change (E4). CP = P1-P8 exactly; SX = P9 directly below the UniversalPrint csproj line (+1 line); TP = P10 directly below the UniversalPrint ProjectReference (+1 line). TL: +6 lines, the project entry datasec.suite.universalprint.cloud only; CL 18 lines, a restore-shaped lock (Secrets + UniversalPrint project entries, empty RIDs).
- RULE 3: all eleven blob sha256 prefixes at ef92d7d0 EQUAL the kit (CC 6951ef08ff9ff053, CO 9f514ec31224580f, CE 7ddd522c2cd24335, CR a1e24a7e9eb618d8, CP 06b0606f94591262, CL fe1fb83e38d374ea, CT eb3f2b9c91f11edb, FH f37f9946f66a4865, SX 12853410405de8db, TP 9403920231acad14, TL 147c7d323800b3fb).
- RULE 4: no SocketsHttpHandler / HttpClientHandler / HttpClient in CC (it uses HttpMessageInvoker over the caller's handler, CC:69, disposeHandler false). Host rule, 0x21..0x7E, no resend, 401/403 drop: held as the keep text holds them (unchanged by the kit).
- Stamp: SF blob 8ed565ab56 and UP csproj 43c8428b0b unchanged at ef92d7d0; nothing under src/Datasec.Suite.UniversalPrint/ touched. rules count 1227 (S1) used.
- Commit message: sha256 of gate/commit-message-x463.txt 6f597b58d8868cea (= kit); the commit body is M1, blank, M2-M7 word for word, LF.
- Any change the kit did not name: NONE found.

## 2. Comments and M1-M7 true at ef92d7d0
- M1/M2/M3 "a new library beside UniversalPrint holds the network code, so UniversalPrint still references no network assembly": CP:3 references UniversalPrint only; UP csproj blob unchanged; L03 (SF:232-250, reads typeof(RegistrationKeys).Assembly at SF:235 and the UP csproj at SF:248) passed (RELAYED, logs/s4-L03.log). TRUE.
- M3 "One HTTPS POST per call to an allowed host (none by default)": CC:61 HttpMethod.Post, one invoker.SendAsync CC:73; CC:123-132 https + port 443 + ordinal host match; CO:6 AllowedHosts = []. TRUE.
- M4 "the device token as a Bearer header": CC:67. "a 401 or 403 drops the held token": CC:86-89 calls Invalidate, which drops the held token when the refused copy is the current one (CloudDeviceTokenHolder.cs:141-170). TRUE (see Info 3).
- M5 "nothing is resent": one SendAsync, no loop or retry in CC. TRUE. "Cells CX01 to CX09 use an in-process handler only": Rig CT:40 FakeCloudHandler; CX09 CT:298-299 one public ctor taking HttpMessageHandler. TRUE.
- M6 "CX09 finds no Microsoft host name in the scanned folders": CT:25-26 HostRule, CT:31-32 three folders, CT:310-311 Assert.Empty; control CT:312. TRUE (93 files, RELAYED).
- M7 "Backlog 191 in part: the print service host rule". Consistent with STATUS FOR RECORDS.
- CC:9-13 summary: TRUE (no connection opened: caller's handler, CC:69; resends nothing; 401/403 drop). CC:39-42: see Minor 2. CO:5: TRUE (CC:132 ordinal whole compare). CR:6, 9, 12, 15, 18: TRUE against CC:123-130, 134-150, 79-82, 86-89, 92-115. CE:3-6 "fixed text per reason ... no inner exception": TRUE (CE:9-26; base(message) only); "The one exception": see Minor 1. FH:7, 11-14, 20, 35: TRUE (FH:43-62 records under lock; default Answer throws FH:21-22). CT:14-17: TRUE.

## 3. Cells, red-first, mutants, L03 (RELAYED from STATUS + logs, read by me)
- Do CX01-CX09 pin what they name: CX01 default options refuse and touch neither handler nor issuer (CT:100-105) yes. CX02 nine off-rule rows refused before any call (CT:107-122) yes. CX03 one POST, HTTP/1.1, Bearer = token 1, application/ipp, body bytes, answer, one issue (CT:124-144) yes. CX04 five non-header bytes never sent (CT:146-161) yes. CX05 401/403: one call, no resend, next call fetches token 2 (CT:163-184) yes. CX06 five non-answers refused, one call (CT:186-211) yes. CX07 send failure = SendFailed with one call; pre-cancelled = cancelled, untouched (CT:220-238) yes. CX08 five fixed messages, no host/token/id, no inner (CT:240-293) yes. CX09 one public ctor with the handler, no Microsoft host in 3 folders, floor 85 (CT:295-313) yes.
- STUB class filtered: total 26, failed 25 (CX01, CX02 x9, CX03, CX04 x5, CX05 x2, CX06 x5, CX07, CX08), CX09 green = kit prediction 26/25 exactly (logs/s4-stub-test.log read: 25 failed lines, these names). Green 26/0.
- Mutants vs kit: mAnyHost 5 (CX01, CX02 other/x./evil rows, CX08) = 5; mNoBearer 3 (CX03, CX05 x2) = 3; mNoInvalidate 2 (CX05 x2) = 2; mAnyByte 6 (CX04 x5, CX08) = 6; mAnyRequestId 1 (CX06 "request id + 1") = 1. All exact; logs read for each.
- UP.Tests whole 573 / failed 0 (547 + 26), logs/s4-whole.log and s5-whole.log. L03 alone: total 1, failed 0, "passed ...SurfaceTests.L03_TheLibraryReferencesNoNetworkIdentityOrLoggingAssemblyAndNoPackage". SF unchanged (blob 8ed565ab56) so L03 still reads the UniversalPrint library (SF:235) and its csproj (SF:248), not the test or Cloud assembly. YES.
- Hosted (RELAYED, logs/hosted3.out last line "HOSTED ef92d7d0...: PASS"): run 48702350948 attempt 1, total 6322 linux and windows, failed 0, skipped 4/21, guard 48/49, Ran 168, floor 168, RULES: clean (1227 files).

## Findings
- Minor 1. CE:4 "The one exception of the cloud IPP client" overstates: CC:45-46 throw ArgumentNullException, CC:53 lets RegistrationException (invalid id, issuer failure) and ObjectDisposedException from the holder through unwrapped, CC:75-78 rethrows cancellation. Reads as "the client's own exception type". Inherited keep text, not a kit deviation; a later commit can say so.
- Minor 2. CC:40 "The token comes from the holder and is cleared when the call ends": the CloudDeviceToken copy is zeroed by Dispose (CloudDeviceToken.cs:60-64, using at CC:53), but CC:67 makes a managed string of the token for the header that is not cleared (lives until GC). True of the copy, not of every form the token takes. Inherited text.
- Info 3. "a 401 or 403 drops the held token" (CC:12, CC:41, CR:15, M4): Invalidate drops only when the refused copy is the current generation (CloudDeviceTokenHolder.cs:166), by design so a stale copy cannot drop a renewed token. True in effect.
- Info 4. No cell pins VersionPolicy RequestVersionExact (CC:64; CX03 checks Version only), nor that the token copy is disposed after the call. Not claimed by any M-line.
- Info 5. The CX06 302 row pins that a 302 answer is refused; whether a real caller handler follows redirects (and carries the header) depends on the handler the caller supplies, not on this client. Reader B's surface.
- Info 6. STATUS Open (1)/(2): the kit's "912 namespaced files" and "59 other lock files" were the drafter's counts; measured 560 of 560 and 58 others unchanged. Drafter wording only; the rules hold.
No Blocker, no Major.

## PR BODY

UniversalPrint.Cloud: an IPP client for the print service with the device token

What changed
- New library src/Datasec.Suite.UniversalPrint.Cloud (namespace Datasec.Suite.UniversalPrint.Cloud): CloudIppClient, CloudIppClientOptions, CloudIppError, CloudIppException. The client sends one HTTPS POST of application/ipp per call, through the handler the caller supplies (it builds no handler of its own and opens no connection itself), with the device token from CloudDeviceTokenHolder as a Bearer header. An address must be https on port 443 of an allowed host, compared whole, with no user, query or fragment; the default options allow no host. A token that is empty or holds a byte outside 0x21 to 0x7E is refused before anything is sent. A 401 or 403 drops the held token (when the refused copy is the current one) and nothing is resent. Answers must be 200 application/ipp with this request's id. Every refusal is a CloudIppException with a fixed message per reason and no inner exception: no host, address, token or id in any message.
- The library references UniversalPrint only (never the reverse) and makes its internals visible to UniversalPrint.Tests. Added to Datasec.Suite.slnx. UniversalPrint.Tests references it; its lock file gains the one project entry, and the new library has its own lock file written by the restore.
- Cells CX01 to CX09 in tests/Datasec.Suite.UniversalPrint.Tests/Cloud, with FakeCloudHandler, an in-process handler that records each call. CX09 now scans the new library's folder too (93 files, floor 85) and finds no Microsoft host name.

Why a new library
- UniversalPrint has a standing cell (SurfaceTests L03) that refuses any network, identity or logging assembly referenced by the UniversalPrint library. With the client inside UniversalPrint, L03 failed with System.Net.Http and System.Net.Primitives. L03 is kept as it is. The network code moves to its own assembly, the same pattern as Jobs.Transport beside the job library; the cells stay in UniversalPrint.Tests so the test helpers they use need no copy. L03 is green again and still reads the UniversalPrint library itself.

Cells
- CX01 default options allow no host. CX02 nine addresses off the rule are refused before the handler or the token issuer is called (http, ipps, user info, query, fragment, port 8443, other host, sub-host, suffix host). CX03 one POST, HTTP/1.1, Bearer with the issued token, application/ipp, the request bytes, the answer returned. CX04 five token bytes that cannot be a header are never sent. CX05 a 401 or 403 drops the token, nothing is resent, the next call sends a new token. CX06 five answers that are not this request's IPP answer are refused. CX07 a send failure is SendFailed; a cancelled call is cancelled and touches nothing. CX08 each message is fixed and names no host, token or id. CX09 one public constructor taking the handler; no Microsoft host name in the scanned folders.

Red first and mutants (as measured, local)
- With the client stubbed: 26 run, 25 failed (CX09 green, as it does not call the client). Green: 26 of 26.
- Each mutant alone, class filtered, then undone: any host allowed 5 red (CX01, CX02 three host rows, CX08); no Bearer header 3 (CX03, CX05 x2); no token drop 2 (CX05 x2); any token byte 6 (CX04 x5, CX08); any request id 1 (CX06). All as predicted; each compiled with 0 warnings.
- UniversalPrint.Tests whole: 573 run, 0 failed (547 before plus 26). L03 passed.

Hosted (as measured on this commit)
- CI run passed: total 6322 on Linux and Windows, 0 failed, skipped 4 and 21, guards clean on 48 and 49 files; rules: 168 unit tests (floor 168), RULES clean (1227 files); secret scan clean.

NOT RUN
- No call to the print service, no tenant, no printer. The client is exercised only through the in-process handler. Whether the print service accepts the device token in this Bearer form is unmeasured.

Records
- Backlog 191 in part: the print service host rule (allowed hosts, none by default). New library with no Server reference yet; no README in this commit (it comes with the Server wiring).

VERDICT B3049A: GO
