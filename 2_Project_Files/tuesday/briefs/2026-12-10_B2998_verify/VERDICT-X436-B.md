# VERDICT X436 B: adversarial reader (G1 round 2, OXPd 1.x Action and Security agents, the X434 fix round)

Reader B2998B (claude-opus-5-5), for Tuesday s535. Commission `2026-12-10_B2998_X436-G1-GATE-R2_COMMISSION.md`, read whole. Reads and runs from `date` = Thu 10 Dec 2026 21:01:33 AEDT to 21:05:26 AEDT.
Under review: `e52ac6be9125985c97cf8aa8aefe512d5400258f` on `b2992a/x436-oxpd1-action-x434-fix` of `datasecau/OXPd_2`. Line numbers are at e52ac6be. `EP` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`, `OP` = `.../Action/Oxpd1ActionOperations.cs`, `TY` = `.../Action/Oxpd1ActionTypes.cs`, `RD` = `.../Action/README.md`, `AR` = `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs`, `PW` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionPayloadWriteTests.cs`, `NF` = `.../Action/ActionSeamFaultTests.cs`.

Read whole: the commission; kit B2992A (stamped, last line `READ-WHOLE-BY-TUESDAY: DONE`, S1 CORRECTION noted); drafter report B2992; VERDICT-X434-A and -B; the seat STATUS (last line `READY B2992A-X436: e52ac6be...`); `git show e52ac6be` (message and whole diff) and `git diff 3a52f970 e52ac6be --stat`; at e52ac6be whole: `EP` (474 lines), `NF` (161), `IOxpd1ActionSignature.cs` (49); `OP:1-45`, `TY:95-130`, `AR:55-105`, the PW diff 1098165..e52ac6be whole.

## Verified at source (MEASURED)
- `git cat-file -p e52ac6be`: parent `1098165aef7f949eb2069e330575c55f14b08005`; `1098165a`: parent `3a52f970d0bbe6315aac50847598fd912cd51de0`. `git diff --quiet d5a69f97 1098165a -- src/Datasec.Suite.Adapters.Oxpd1.Agents tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests` rc 0 (the rebase changed nothing of X434). `diff --name-status 3a52f970 1098165a` = M of the 8 X434 paths; `1098165a e52ac6be` = M of EP, OP, TY, RD, PW and A of NF; `--stat 3a52f970 e52ac6be` 9 files, +352 -27 (EP 36, OP 7, TY 9, RD 6, SG 2, SR 6, ET 2, PW 150, NF 161) = the commission. `src/Datasec.Suite.Server` untouched (`diff --quiet` rc 0).
- GitHub GET (OXPd_2's own `GH_CONFIG_DIR`, 21:02:52): `matching-refs/heads/b2992a` = that one ref at e52ac6be; compare 3a52f970...e52ac6be ahead 2 behind 0, 9 files; main still 3a52f970; open PRs 0. Run 48518213541: ci, push, completed success, attempt 1; jobs linux, windows, secret-scan, rules all success attempt 1. Job logs (`gh api -X GET --allow-escape-sequences .../jobs/<id>/logs`, each names e52ac6be): linux `total: 6238` x2, `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`, 0 Warning(s) 0 Error(s); windows `total: 6238` x2, `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`, 0/0; rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1217 files)`; secret-scan `no leaks found` x3 (the other matches are the planted controls). Expected 6238 / 1217: met.
- Code scanning on `refs/heads/b2992a/x436-oxpd1-action-x434-fix`: open alerts 0, **analyses 0**: vacuous, as round 1; read CodeQL on the PR's run.
- My scratch build (`git archive e52ac6be`, the project's dotnet 10.0.404, Agents test project Release, 0 Warning(s) 0 Error(s)): AGT Total 370, Failed 0 (21:04:36).

## Findings

### Blocker
None.

### Major
None.

### Minor
None.

### Info
- **I1. The seam catch's request-token half is unpinned at verify and bind.** `EP:101`'s filter is `EP:180`'s text exactly, so the code is right, but no cell pins "an `OperationCanceledException` from verify or bind while the request's token is live is the 500 fault" (F05 pins that only for `Sign`, `NF:79-90`). MEASURED: my mutant **mSeamOceAlways** (`EP:101` becomes `when (ex is not OperationCanceledException)`) built 0 errors and ran **370/0, survives**. Not a defect; the summary's claim rests on the code, as round 1's A Info 1 for the write catch. A later cell: F05's shape at `ThrowAt = "verify"`.
- **I2. P05 has no witness that its race ran** (`PW:121-168`): the loop counts neither accepts nor refusals, so on a starved runner (flipper never scheduled) its GREEN is vacuous. Its GREEN is deterministic by construction (the checked copy is `Operation`'s own, MEASURED below), and its RED was shown 3 of 3 by the seat and by my mutants, so this costs only the mutant-kill guarantee on such a runner. Two counters and `Assert.True(accepted > 0 && refused > 0)` would close it. DERIVED.
- **I3. The commit message names the wrong window.** e52ac6be's body: "so a caller that changes its element **after the call** can no longer change what was checked". After-call changes were already closed at d5a69f97 (round 1 B T3; my T7 below); this fix closes a change **during** the call (round 1 B m1). For the squash's PR text: "while `Operation` runs". Words only; the code and `OP:20-21`, `RD:53-54`, `TY:122` are true. DERIVED.
- **I4. A handler that mutates its own element's content while `Operation` copies it can make `Operation` throw `NullReferenceException`** (XLinq is not thread-safe; MEASURED T5: 185700 NREs in 3 s). Outside `Operation`'s documented `ArgumentException`, but it comes from the handler's own call, so `EP:180`'s catch turns it into the 500 Receiver fault; no accepted copy was foreign. Same class at BASE (`new XElement(payload)` was already there). Record line only.
- **I5. Pre-signature 500 vs 401.** A seam that throws now answers the 500 Receiver fault with a fixed body (`EP:103`, `Fault(null, null, ...)`, `EP:455-456`), where before it escaped to `AR:80-85`'s 400 with no body. The caller has already passed the callback credential (`EP:58`), and both answers are unsigned and distinguishable from a 401 refusal, so no new oracle. A real seam should answer false, not throw, for a malformed signature header (that is a 401 at `EP:106-109`); worth one line in the seam's contract (`IOxpd1ActionSignature.cs:14-15` says nothing of throwing) when a real seam is wired. DERIVED.

## The commission's questions, each with file:line at e52ac6be

**(a) Copy-then-check: can the checked object and the written object differ? NO.** MEASURED and DERIVED.
- `OP:32` `XElement copy = new(payload);` is the one read of the caller's element; `OP:33` checks `copy.Name.NamespaceName`; `OP:38` builds `PayloadType` from `copy.Name.LocalName` and stores `copy`. No read of `payload` after `OP:32` (`git show` of `OP:23-39`).
- Other references to the checked copy: `copy` goes only to the internal constructor (`TY:105-111`), stored in `private readonly checkedPayload` (`TY:103`), whose only reader is `TY:124` (`new(checkedPayload)`, a new instance per read). `git grep "new Oxpd1ActionOperation("` at e52ac6be: 1 hit, `OP:38`. `InternalsVisibleTo` names only the test assembly. `ToString` (`TY:127`) shows the action name only. No escape.
- Subclasses: MEASURED T6, an `XElement` subclass handed to `Operation`: `Payload` is a plain `System.Xml.Linq.XElement` in the domain namespace (`XElement`'s copy constructor is not virtual and copies by the base type). XText/XCData subclasses: round 1 B T1 measured they do not survive the copy (`CloneNode` is internal), and nothing in this diff changes that.
- A handler holding the original: it can change it during and after the call; neither reaches the stored copy (T4, T4b, T5, T7).
- **Racing measurement, round 1's shape re-run against e52ac6be** (console harness over my scratch Release `Datasec.Suite.Adapters.Oxpd1.Agents.dll`, sha256 `7dee602e...677e`, built from `git archive e52ac6be`, run 21:04:12-21:04:21):
  - T4 (round 1's exact shape, 3 s, name flips between the domain and `urn:foreign`, same local name): accepted 3482849, refused 1207374, **accepted-but-foreign 0** (round 1 at d5a69f97: 53940), PayloadType mismatch 0.
  - T4b (local name flips too, to `ForeignPayload`): accepted 1067082, refused 1253842, foreign 0, PayloadType not the domain's 0.
  - T5 (name, a foreign child and an `xmlns:f` attribute flip together): accepted 875613, refused 231001, foreign 0, other: NullReferenceException 185700 (I4).
  - T7 (caller renames, adds a child and an attribute after `Operation`): stored copy unchanged, 0 children, 0 attributes.
- P05 bites: my mutants **mCheckOriginal** (`OP:33` checks `payload.Name`) and **mTypeFromOriginal** (`OP:38` takes `payload.Name.LocalName`) each red **P05 only** (370, failed 1).

**(b) The seam catch.**
- *Request's own cancellation into a 500 or a signed fault: NO.* `EP:101` and `EP:257` are byte-equal to `EP:180`/`EP:196`/`EP:223` (`ex is not OperationCanceledException || !cancellationToken.IsCancellationRequested`); `cancellationToken` is `AnswerAsync`'s (`EP:55`), passed to `Signed` at `EP:201` and `EP:233` (`EP:245`), and is `context.RequestAborted` at `AR:66`. Any OCE (incl. `TaskCanceledException`) while that token is cancelled fails the filter and reaches `AR:68`, which writes nothing. Pinned: F03 (`NF:50-62`; mSeamUnfiltered reds it, seat log RELAYED) and F04 (`NF:64-76`; mSignUnfiltered). A non-OCE thrown while the request happens to be cancelled is a 500 (round 1 I3's class), not "the request's cancellation". The live-token OCE half at verify/bind: I1.
- *Fault body carrying a request value, handler or exception text: NO.* `EP:103` passes addressing null and MessageID null (the parse has not run), fixed code and reason; `ex` is never read (`EP:101-104`, `EP:257-260`). `FaultBody` (`EP:459-473`) writes only code and the fixed literal. F01/F02 assert the text and no `Marker` (`NF:92-101`).
- *A fault signed: NO.* `Fault` passes signature null (`EP:455-456`); `Refused` too (`EP:240-241`); the signer runs only in `Signed` (`EP:255`) and its fault path returns `Fault(...)` (`EP:259`). The route sets the header only from `reply.Signature` (`AR:95-98`). F01, F02, F05 assert `Signature` null.

**(c) Rule 2 kept the `if (signature.On)` test intact: YES.** `EP:93` `if (signature.On)` is unchanged context in the diff (it moved from :92 to :93 because the summary gained one line); the `bool signed; try {...} catch ... { return Fault(...); }` (`EP:95-104`) and `if (!signed) { return Refused(); }` (`EP:106-109`) sit inside it. Seam off: `TryVerify` is never called and `EP:63-66` still refuses a signature header before the body is read. `TryVerify ... && IsDeviceClient` (`EP:98-99`) keeps the short circuit: bind is not asked after a failed verify (F02's Calls `["verify","bind"]` and the seat's N14 rows). MEASURED (diff) and my AGT 370/0.

**(d) Does any catch now swallow something that failed closed better before? NO.**
- `EP:101` (new): before, any throw from verify/bind escaped to `AR:80-85`: 400, no body, unsigned, log `none 400 none 0`. Now: 500 Receiver, fixed body, unsigned, log `none 500 none 0`, handler never asked (F01/F02 `Seen` empty). Both refuse; neither reaches the parse or the handler. The request's cancellation still propagates. See I5 on 500 vs 401.
- `EP:257` (narrowed from `catch (Exception)`): only the request's own cancellation now escapes, and `AR:68` writes nothing for it, which is at least as closed as the old unsigned 500 to an aborted request. Every other signer throw is still the unsigned 500 (F05).
- Nothing previously caught at the handler (`EP:180`, `:223`) or write (`EP:196`) catches changed.
- Not catchable and unchanged: stack overflow, access violations, fail-fast (round 1 I1).

## FOUND / TESTED / HOW

**FOUND:** the change is the commission's 9 paths in two commits on 3a52f970, X434's rebased byte-equal; hosted green at 6238 / 1217. Copy-then-check holds: the race round 1 measured (53940 foreign accepts) is 0 of 3482849 under the same shape, and 0 under two harder shapes. The seam catch and the narrowed signer catch pass the request's own cancellation, never carry request or exception text, never sign a fault, and keep the `On` test. No Blocker, Major or Minor; five Infos (I1 an unpinned filter half, MEASURED by a surviving mutant; I2 P05 has no race witness; I3 the commit message's "after the call"; I4 NRE under a content race; I5 pre-signature 500).

**TESTED (MEASURED):** parents, name-status, stat and rebase equality by git; GitHub GETs (matching-refs, compare, main, open PRs, run, jobs, four job logs, code-scanning alerts and analyses); scratch build and AGT run at e52ac6be (370/0); mutants mSeamOceAlways (survives), mCheckOriginal (P05 only), mTypeFromOriginal (P05 only), restored (`cmp` equal) and rebuilt 370/0; harness T4, T4b, T5, T6, T7.

**NOT TESTED:** the seat's own mutants mSeamUnfiltered/mSignUnfiltered/mSignOceAlways and red-first runs (STATUS, RELAYED; reader A's part); the route under an ASP.NET host (AR paths DERIVED by reading); the whole solution locally (hosted job logs read instead); P05 on a single-core runner (I2, DERIVED); CodeQL (no analysis on the branch); any printer, device or Azure.

**HOW:** `git -C <lane>/clone --no-optional-locks` read verbs only (`cat-file`, `show`, `diff`, `grep`, `rev-parse`, `archive`); `gh api -X GET` under OXPd_2's `GH_CONFIG_DIR`; scratch under `/private/tmp/claude-501/s/882685201562/scratchpad/b2998b/` (`after/` archive and mutants, `h/` harness and `h-run.log`, `agt-*.log`, `logs/job-*.log`); dotnet with `DOTNET_CLI_HOME` in the scratchpad. Nothing written under `/Volumes/Datasec_DEV/!CODING/`; no checkout, PR, push, comment or message.

VERDICT B2998B: GO
