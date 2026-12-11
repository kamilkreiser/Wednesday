# VERDICT X457 reader B (B3044, adversarial; G1 round 1)

Clock printed by `date`: start Fri 11 Dec 2026 12:23:01 AEDT; findings at 12:25:09 AEDT.
Read only throughout: clone via `git --no-optional-locks` read verbs; GitHub via `gh api -X GET` and `gh run view --log` (GET) under the OXPd_2 GH_CONFIG_DIR path; no `cd`; no dotnet run (every local run below is RELAYED from the seat's STATUS); no write under `!CODING`.

## Subject as read
- Clone HEAD `45c48268537becfd7e1d7917e432d8be31b9df68`, one parent `1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f`.
- GET main ref = `1b9ae8c5cff9b8c289bf857bc466c91c6c6a403f`. GET compare main...branch: status ahead, ahead_by 1, behind_by 0, head 45c48268, files (all `modified`):
  - src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs
  - src/Datasec.Suite.Adapters.Oxpd1.Agents/Callbacks/README.md
  - src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md
  - tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs
  - tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionFakes.cs
- `gate/owned_x457.txt` printed: the same 5 paths. EQUAL.
- Diff stat 5 files, +48 -6. Open PRs for the branch: 0.

## B1 Product change, Oxpd1ActionEndpoint.cs (authentication path)
- The whole product delta is two places: AE:31-32 adds `internal Func<byte[], XDocument?> Parser { get; init; } = Oxpd1AuthenticationAgentEndpoint.Parse;` and AE:115 `XElement? root = Parser(envelope)?.Root;` replaces the direct `Oxpd1AuthenticationAgentEndpoint.Parse(envelope)?.Root`. Nothing else in AE moved (diff read whole).
- Constructor callers at 45c48268 (`git grep 'new Oxpd1ActionEndpoint'`, whole tree): exactly two. `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:39` (`new Oxpd1ActionEndpoint(credentials, Signature, Dispatch, options.HandlerBound)`, no initializer, so the default) and `tests/.../Action/ActionFakes.cs:128` (the rig). `src/Datasec.Suite.Server/**` unchanged by the diff (`git diff --quiet` true). The host also ships the seam OFF (ActionRoute.cs:35-36 `Oxpd1ActionSignatureOff`).
- Runtime at the host: the default is the method group of the same static `internal static XDocument? Parse(byte[] body)` (AA:424), called with the same `envelope` array at the same place. Order unchanged: credential 401 (AE:61-64), seam-off signature header 401 (AE:66-69), content type, 65536-byte read, seam-on verify AND bind 401 (AE:96-113), then the parse (AE:115). Same parse, same order, same 401 paths: byte-for-byte the same behaviour. Only cost: one delegate allocation per endpoint (ActionRoute builds one per request). Info.
- Who can set the seam: `internal` + `init`. The Agents csproj's only `InternalsVisibleTo` is `Datasec.Suite.Adapters.Oxpd1.Agents.Tests` (csproj line 3); no `[assembly: InternalsVisibleTo]` anywhere in the tree and none in Directory.Build.props (git grep, whole tree: every other IVT line belongs to another project). No `<AssemblyName>` override anywhere, so only the tests project carries that name; it is referenced only by `Datasec.Suite.slnx:31`, by no src project. No reflection in src touches it (git grep Reflection/BindingFlags/GetProperty/UnsafeAccessor in src: only unrelated Oxpd2 enum and JSON lines). Datasec.Suite.Server has no IVT into Agents. Nothing outside the test assembly can set it, reflection aside.
- Default-null or mis-set seam: the parse line sits after the signature block in source, so no value of `Parser` can skip the verify or bind or move the parse above them. A null (settable only from the test assembly, the rig's `??` prevents it) would throw NullReferenceException at AE:115, AFTER the signature check, and propagate (not a fault reply); unreachable from the host. Info. A mis-set parser could only change what is parsed after a verified signature; test-only.
- B1: no finding above Info.

## B2 Can N25 pass with the defect present?
- The cell's parser lambda logs `"parse"` into `seam.Calls`, the same list `TestSignature.TryVerify`/`IsDeviceClient`/`Sign` append to (ActionFakes.cs:93, 102, 108). One list, appended in real call order, no helper copy: the cell asserts on the endpoint's own `rig.Endpoint` (rig built with `parser:`), and the Parser the endpoint calls is the one the rig set (ActionFakes.cs:128-131). Expected lists are right: verifies=true gives verify, bind (ClientOfDevice set to ClientA, the seam's ClientId), parse, sign, 200, one fallback call; verifies=false short-circuits `&&` so bind is not called: ["verify"], 401 with `Refused().Body`, fallback empty.
- mHoist (the defect the item names: the T3 line moved above `if (signature.On)`) reds both N25 rows: true gives parse first; false gives ["parse", ...] or a Sender fault instead of 401. Relayed from STATUS, measured at e4f7ee50, 03e90567 and 1b9ae8c5: mHoist red N25(False)+N25(True) exactly; mDirect red N25(True) only; red-first (T3 out) N25(True) only.
- **Finding B2-m1 (Minor, test gap; not this kit's to fix):** N25 sees only a parse made THROUGH `Parser`. Mutant **mDual**: keep T3 at AE:115 and add, after AE:95 `byte[] envelope = ...ToArray();`, an unused direct `_ = Oxpd1AuthenticationAgentEndpoint.Parse(envelope);` (or any `XDocument.Parse`/`XmlReader` over the bytes). The body is parsed before the signature; N25(True) still logs verify, bind, parse, sign; N25(False) on "not xml <" gets null, ignored, still 401 with ["verify"]. Every N25 assertion and N13/N24 stay green (by reading; NOT RUN: no dotnet here). This is the limit of any seam, the same family as the 2026-12-10 gate's m1, one level up. Cheap close for a later lane: a source cell or rule asserting AE holds no direct `Parse(` call (today `git grep -E 'Parse\(' -- .../Action/` at 45c48268 prints 0 lines; AE only names the method group at AE:32). Recommend the PR body or the records pass name it; it does not stop 456's stated fix shape ("a parse seam or a counter the cell can read"), which is met.
- B2 otherwise clean.

## B3 Hosted and words
- GET check-runs on 45c48268: total 4: rules success, secret-scan success, windows success, linux success, all in run 48687745075 (push, branch b3035c/x457-oxpd-agents-follow-ups, head 45c48268, attempt 1, success). No CodeQL (expected: it runs on the PR).
- Job logs of run 48687745075 read by GET myself: linux `total: 6292` x2, `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)`, `0 Warning(s)`; windows `total: 6292` x2, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)`; rules `RULES: clean (1217 files)`, `UNIT-TEST FLOOR: ran 168, floor 168`; secret-scan `no leaks found` x3, `objects of this commit not among them 0`. EQUALS STATUS's hosted line (6292/6292, 4/21, 48/49, 168/168, RULES 1217).
- Commit message (85 chars max line), 48 added lines, and the 5 files whole at 45c48268: non-ASCII bytes 0 each. Seat ids, B-numbers, person names (`[XBRS]\d{3,4}`, `s\d{3}`, Tuesday, Wednesday, Kam, Kreiser, seat, and other names): 0 hits in message and added lines. Message equals the kit's M1-M7.
- Info: author/committer `Kam Kreiser <kamil.kreiser@datasec.com.au>` = the clone's configured user.email (the repo's configured identity, as Step 6 requires; main's own commit is by the GitHub noreply identity via squash). The branch name carries the kit number `b3035c/x457`; a branch name is not repo content and a squash will not carry it. Info.

## The seat's three open points
1. AT:11 `(N01 to N24)` with N25 present: **Minor** (stale count in a summary; no behaviour, no test effect). Rule 3 froze it, so the seat was right not to touch it; owe it to the records pass or the next Action-cells lane.
2. The `cd` in a Step 1 read-only grep: **Info, no effect.** It wrote nothing (STATUS), the shell ran inside the lane's own clone, and every value it printed (WHY lines, IVT, ActionRoute:39, AA:424) I re-read independently at 45c48268 and they hold. A rule slip, not a result risk.
3. BASE at 1b9ae8c5: GET run 48685603997 = event push, branch main, head_sha 1b9ae8c5, ci, attempt 1, success: main's own push run of the landing commit (#301; parent 03e90567). Its job logs read by GET myself: linux total 6290 x2, skipped 4, GUARD 48; windows total 6290 x2, skipped 21, GUARD 49; rules RULES clean (1217 files), floor 168/168. STATUS figures EQUAL. 45c48268 is 6292 = 6290 + 2 (the two N25 rows), rules 1217 with 0 files added (5 M, 0 A): **consistent. Info.**

## Severity tally
Blocker 0. Major 0. Minor 2 (B2-m1 mDual seam-bypass test gap; AT:11 stale count). Info 5.

VERDICT B3044B: GO
