# VERDICT X463 reader B (B3049B, adversarial: bearer token and host allow-list)

Written Fri 11 Dec 2026 14:10:55 AEDT (date). Read only: clone at .tools/b3045a-x463/clone by git --no-optional-locks show/diff/log/grep; gh api -X GET under the project GH_CONFIG_DIR. No dotnet run, no fetch/checkout/commit, no write under !CODING. Read whole: kit B3045A with Stamp S1-S7, drafter report, seat STATUS, X462 HANDOVER, project CLAUDE.md.

## Subject re-read
- Clone HEAD: ef92d7d01f804c70964393527e34897852fd9a0b (expected ef92d7d0). Branch ref by GET: ef92d7d0...; main by GET: 7d93e45f3a7065f9b85b2c22959f22621ae9a37f.
- compare 7d93e45f...ef92d7d0 by GET: ahead 1, behind 0, 11 files: A CloudIppClient.cs, CloudIppClientOptions.cs, CloudIppError.cs, CloudIppException.cs, Datasec.Suite.UniversalPrint.Cloud.csproj, packages.lock.json (all src/Datasec.Suite.UniversalPrint.Cloud/), tests/.../Cloud/CloudIppClientTests.cs, tests/.../Cloud/FakeCloudHandler.cs; M Datasec.Suite.slnx, tests/.../Datasec.Suite.UniversalPrint.Tests.csproj, tests/.../packages.lock.json. EQUAL to gate/owned_x463.txt (11 rows, same paths, same A/M).

## 1. Host allow-list (CloudIppClient.cs, CC)
- Default allows no host, from code: CloudIppClientOptions.cs:6 AllowedHosts = [] ; CC:28 copies it with ToArray() at construction (later mutation of the options cannot widen it), null list or null entry throws (CC:28-32); CC:132 IsAllowedHost = Array.Exists over _hosts with Ordinal equality, so an empty array is false for every host; CC:47-50 refuses with HostRefused BEFORE the token is fetched (CC:53) and before any handler call. CX01 pins it (Untouched: handler 0 calls, issuer 0 calls).
- IsAllowed (CC:123-130): absolute, scheme exactly https, UserInfo empty, no query, no fragment, Port == 443, host compared WHOLE and Ordinal. Cases (READ, not run; no dotnet here):
  - case: System.Uri canonicalises a DNS host to lower case, so an upper-case address matches a lower-case entry; an entry written with capitals never matches (fail closed, not a leak). Info.
  - trailing dot: Uri.Host keeps the dot, so "print.test.invalid." is not equal to "print.test.invalid": refused (fail closed). No cell for it. Info.
  - port: any explicit port other than 443 refused (CX02 :8443 row); ":443" written out is the same port, same host: allowed, correct.
  - userinfo: refused (CC:126; CX02 u@ row), which also closes the "allowed@evil" trick.
  - IDN: Ordinal comparison of Uri.Host; a homoglyph or punycode form is a different string from an ASCII entry, so refused; the connection target (IdnHost) is the punycode of the same compared host. Fail closed. No cell. Info.
  - suffix/prefix tricks: refused (CX02 x./evil rows; mAnyHost kills them, relayed).
- **Redirects followed by the handler: Minor (carry forward, not a blocker).** The client hands the message to the CALLER's HttpMessageHandler (CC:69-73) and checks only the final status (CC:86-95). It never sets or checks redirect policy and never re-checks response.RequestMessage.RequestUri. With a plain handler (no redirect following) a 3xx is AnswerRefused (CX06 "status 302" row). But if a future caller passes an HttpClientHandler/SocketsHttpHandler with the default AllowAutoRedirect=true, a 3xx Location from the allowed host would make the handler send a request to a host NOT on the allow-list. The .NET redirect handler drops the Authorization header on a redirect and refuses https->http (runtime behaviour, UNMEASURED here), so the token should not follow, but the allow-list promise in the class summary (CC:10 "to an allowed host only") then holds only for a non-redirecting handler. RULE 4 forbids this library from building a handler, so no such caller exists at ef92d7d0. Ask: the Server wiring kit must build the handler with AllowAutoRedirect=false (and a cell for it), or the client should refuse when response.RequestMessage.RequestUri is no longer the sent address.

## 2. The token
- Byte check before use: CC:54 IsHeaderSafe (CC:134-150) refuses empty and any byte < 0x21 or > 0x7E BEFORE the header is built (CC:67) and before any handler call; refusal is TokenRefused. CX04 rows 0x20, 0x7F, 0x0D, 0x0A, 0xC3 (handler 0 calls); mAnyByte 6 reds relayed. Enforced.
- Log: the library has no logger and no logging reference (csproj CP:1-8 references UniversalPrint only). Nothing writes the token anywhere.
- Exception message: CloudIppException.cs:18-26 fixed text per reason, base(MessageOf(reason)), no inner exception (CC:81, CC:109 wrap and discard the handler's/reader's exception). CX08 asserts host, token text and id absent and InnerException null on all five reasons. ToString() of the client is the bare type name (CC:121). The only exception passed through unwrapped is OperationCanceledException when the caller's own token is cancelled (CC:75-78, CC:103-106): it carries no token from this code. Clean.
- Non-allowed host: the token is fetched only after IsAllowed passes (CC:47 before CC:53). Only via the redirect case above (Minor), where the runtime strips Authorization.
- Resend: one invoker.SendAsync per call (CC:73), no loop, no retry; on 401/403 it throws and does not send again (CX05 asserts 1 handler call, 1 issuer call, then the NEXT caller-initiated call gets token 2). Note (Info): a SocketsHttpHandler may itself retry a request on a dead pooled connection to the SAME host; that is handler behaviour, outside this library.
- 401/403 drop: CC:86-90 is the first test on every response, Invalidate(id, token) before the throw, so every response path with 401 or 403 drops the held token; CloudDeviceTokenHolder.Invalidate (src/Datasec.Suite.UniversalPrint/Registration/CloudDeviceTokenHolder.cs:145-168) disposes the held token when the refused lease is from that entry and generation. Exception paths (send failed, cancelled) never saw a status and correctly do not invalidate. mNoInvalidate 2 reds relayed. Holds.
- Info: Encoding.ASCII.GetString (CC:67) makes a managed string copy of the token for the header that is not zeroed when the lease is disposed (CC:53 using); unavoidable with AuthenticationHeaderValue. Info only.

## 3. L03 / references
- src/Datasec.Suite.UniversalPrint.Cloud/...csproj: one ProjectReference ../Datasec.Suite.UniversalPrint/..., InternalsVisibleTo UniversalPrint.Tests; no PackageReference. Its lock file lists only project entries (secrets, universalprint), no package.
- src/Datasec.Suite.UniversalPrint/...csproj at ef92d7d0: references Datasec.Suite.Secrets only; UNCHANGED (not in the diff). git grep of "UniversalPrint.Cloud" over *.csproj, *.slnx, *.props, *.targets at ef92d7d0: only Datasec.Suite.slnx:29 and the UP.Tests csproj:8. UniversalPrint does NOT reference Cloud; nothing pulls network code back into UniversalPrint. L03 (SurfaceTests, untouched) reads typeof(RegistrationKeys).Assembly, the library; relayed green 573/0 and L03 alone 1/0 in STATUS.
- slnx: one line added (29) below the UniversalPrint line. TL: +6 lines, a project entry only, no package.

## 4. Hosted and words
- check-runs on ef92d7d0 by GET: total_count 4: linux completed success, windows completed success, rules completed success, secret-scan completed success. (No CodeQL Analyze run on the branch push; expected on the PR. Info.)
- STATUS hosted line (relayed, not re-read from logs): run 48702350948, total 6322 on every total line (= S2 6296 + 26), failed 0, skipped 4/21, guard clean 48/49, Ran 168 floor 168, RULES: clean (1227 files), HOSTED ... PASS. Equal to the Stamp's --total 6322 and --rules 1227.
- My own scan of the commit message plus every added line (654 lines): non-ASCII 0; seat id X4nn 0; B-number B\d{4} 0; person names (owner's name, coordinator seat names) 0. The commit's author/committer is the repository's configured identity (required by the kit), not text in the message or files. Info.

## Findings
- Minor: redirect following is the caller handler's choice; the allow-list is not re-checked on a redirect hop (CC:69-95). Carry to the Server wiring kit: AllowAutoRedirect=false plus a cell, or a RequestUri re-check in the client.
- Info: capitalised or trailing-dot allow-list entries never match (fail closed); no cells for trailing dot or IDN.
- Info: managed string copy of the token in the header is not zeroed.
- Info: handler-level connection retry to the same host is outside this library.
No Blocker, no Major.

VERDICT B3049B: GO
