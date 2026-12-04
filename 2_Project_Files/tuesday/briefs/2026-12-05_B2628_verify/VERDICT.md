# VERDICT B2628: G1 gate of X264 (OXPd 1.x agent route frame recorder, owed 270's code half; kit B2620F), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 10:25:04 AEDT, last GET 10:31:58 AEDT, written 10:32 AEDT 2026-12-05.
Head `9fb1394ceca4c64973c90eee50532cdd0f9dbad3` on `b2620f/x264-oxpd1-agent-frame-recorder` (pull request 187, open; one parent
`bf950869242df2b24db9f81a3f798d2dbbc6d5a6`; `pulls/187` base sha `d515a971...` = `commits/main` at 10:27:09). `compare main...9fb1394c`:
ahead 1, behind 1, merge base `bf950869`, 3 files (`added AgentFrameRecorder.cs +446 -0`, `modified AgentRoute.cs +8 -2`,
`added AgentFrameRecorderCellTests.cs +459 -0`). GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of head,
base `bf950869` and main `d515a971` unpacked under `fleet/state/s405/d2628/{head,base,main}`; `diff -rq base head` lists exactly the
three paths; `diff -ruN base head` (`d2628/head.diff`, 943 lines; 913 added = 793 non-empty + 120 empty, 2 removed) read whole, and
`AgentFrameRecorder.cs` (446 lines) and `AgentFrameRecorderCellTests.cs` (459 lines) read whole at head, `AgentRoute.cs` `:25`-`:133`.

## Answers

1. **No value of a request reaches the line, a scope, an exception text or a buffer that outlives the request, by the code.**
   - **The line.** The only logger call is `AgentFrameRecorder.cs:50` `factory.CreateLogger(Category).LogInformation(Template, shape.Describe())`;
     `Template` is the constant `"OXPd 1.x agent frame: {Shape}"` (`:35`). `Describe` (`:226`-`:235`) appends fixed words,
     `Outcome.ToString()` (an enum name, `:174`-`:199`) and `Number(int)` (`:246`, invariant culture) only; `Place` (`:237`-`:244`) the same.
     `Oxpd1FrameShape` (`:217`-`:223`) holds an enum, an `int` and four `Oxpd1FrameSlot`s; `Oxpd1FrameSlot` (`:203`-`:213`) ten `int`s.
     No exception is passed to the logger and the recorder opens no scope.
   - **`Counter.Add`** (`:398`-`:428`): reads `reader.Value` only for `.Length` (whitespace, text, CDATA, comment) and for the
     white-space test `IsXmlWhiteSpace` (`:414`, `:433`-`:444`), into `int` fields; every other node kind is `Other++`. The 9 private
     fields and `Other`'s backing field are `int` (FR07 asserts 10 fields, numbers only).
   - **Exception text.** `Finish` (`:43`-`:61`) catches every exception and writes nothing (`:53`-`:56`), then clears in `finally`
     (`:57`-`:60`). `Oxpd1FrameShapeReader.Read` (`:260`-`:296`) maps `XmlException` to `NotXml` and any other to `Failed`; neither
     message is kept or logged.
   - **The capture stream's fields** (`:71`-`:75`): `Stream _inner`, `HttpContext _context`, `byte[] _kept` (65537 bytes),
     `int _count`, `int _finished`, instance only (FR07 `:259`-`:260` pins `Byte[], HttpContext, Int32, Int32, Stream`). No static field
     but constants in any recorder type (`SwitchKey`, `OnValue`, `Category`, `CaptureLimit`, `Template`, `Soap12` are `const`; FR07 `:254`-`:257`).
   - **Disposal.** `using Oxpd1CaptureStream? capture` (`AgentRoute.cs:41`) disposes at every exit of `HandleAsync` after the
     declaration (the three `return`s in the catches `:50`, `:56`, `:62` and the normal end after `:72`'s write); `Dispose(true)`
     (`:155`-`:163`) runs `Finish` once (`Interlocked.Exchange`), whose `finally` runs `Clear` = `CryptographicOperations.ZeroMemory(_kept)`
     and `_count = 0` (`:118`-`:122`). The 403 path (`:29`-`:33`) returns before the declaration: nothing is kept or written.
   - `Shape()` wraps `_kept` in a `MemoryStream(kept, 0, count, writable: false)` (`:284`), no copy. Copies the recorder does not own:
     the `XmlReader`'s own byte/char buffers and the strings `reader.Value` makes for a beside-node (kit OUTSIDE THE FRAME (i), (ii);
     GENERAL KNOWLEDGE: not zeroed, unreferenced after `Read` returns). See I1 for one more such path the frame does not name.
   - Request scope: the line is written inside the host's request scope (GENERAL KNOWLEDGE: request id, path, connection id; no header,
     query or body value). FR02's provider records every `BeginScope` state's text (`CellTests.cs:446`-`:451`) and finds no planted value.
2. **Off for every switch value but the exact `on`, and off with `RequestServices` null: yes.** `IsOn` (`:38`-`:40`):
   `context.RequestServices?.GetService(typeof(IConfiguration)) is IConfiguration configuration && string.Equals(configuration[SwitchKey], OnValue, StringComparison.Ordinal)`.
   Null `RequestServices` -> `null is IConfiguration` false; a missing key -> `null` != `"on"`; `On`, `ON`, `" on"`, `true`, `1`, `yes`,
   `off`, empty -> false (ordinal). FR03's 8 rows assert 0 lines of the category. Off, `(Stream?)capture ?? body` (`AgentRoute.cs:45`)
   hands the landed `ReadMark` itself. (The KEY is matched case-insensitively by configuration, GENERAL KNOWLEDGE; only the VALUE
   is exact. Environment form `Oxpd1__AgentFrameRecorder` also maps to it, as the kit says.)
3. **The answer is unchanged on and off; a failure INSIDE the capture or the writer cannot change it; two unguarded recorder steps
   could in principle (m1).**
   - On, every read goes `endpoint -> capture -> ReadMark -> request body`: `Read`/`ReadAsync` forward to `_inner` with the same
     buffer, count and token and return the same `n` (`:128`-`:147`); `Keep` (`:165`-`:170`) cannot throw (`Math.Min` bound, span copy).
     An exception of the body stream passes through unchanged, and `ReadMark.WasRead` is still set (the capture calls ReadMark's
     overloads), so the route's catch filters (`:47`, `:52`, `:58`) choose the same status.
   - The line is written in `Dispose`, i.e. after `:72`'s `WriteAsync` of the answer; `Finish` swallows every exception.
   - FR04 asserts six on/off pairs byte-equal in status, content type and body, handler counts equal, 0 lines off and 6 on.
     Stronger evidence from the mutant run: under `mOnByDefault` EVERY host in `Datasec.Suite.Server.Tests` ran with the recorder
     ON, and only FR03 and FR04 went red (`mt-mOnByDefault.log`: `Total: 517, Errors: 0, Failed: 2`), so every landed
     `AgentRouteCellTests` and `SignInCellTests` cell kept its answer with the recorder on.
   - **But** `IsOn(context)` and `new Oxpd1CaptureStream(...)` (`AgentRoute.cs:41`) sit outside every try. `IsOn` now runs on
     EVERY request (off included) and calls `RequestServices.GetService` and the configuration indexer; an exception there (a
     configuration provider that throws, a disposed scope; or an `OutOfMemoryException` for the 65537-byte buffer when on) leaves the
     route, and `ServerHost.cs:178`-`:184`'s handler answers 500 in place of the endpoint's answer. With the host's own providers
     this does not happen (GENERAL KNOWLEDGE; UNMEASURED), so it is theoretical, but the recorder summary's "A failure of the recorder
     never changes the route's answer and is never thrown" (`AgentFrameRecorder.cs:19`) is not true by construction for these two steps.
4. **The reader never asks for text inside the Header or the body's element.** `ReadEnvelope` (`:298`-`:350`): every element child
   of the envelope that is not the SOAP Body is `reader.Skip()`ed (`:345`); the Header before the Body is skipped uncounted, any other
   element counted `Other` then skipped (`:340`-`:343`). `ReadBody` (`:354`-`:380`): every element child of the Body is counted and
   `Skip()`ed (`:367`-`:371`). `Counter.Add` is reached only for non-element nodes at depth 1 or 2 (`:320`-`:324`, `:374`). The
   element names and namespace URIs read at `:300`, `:327`-`:328` are compared to constants and not kept; no attribute is read.
   Skip still decodes the subtree in the reader's own buffers (kit (i)).
5. **The token question is untouched (D1).** `token|password|secret|credential|bearer|authoriz` over the 913 added lines: the hits are
   `CancellationToken` (the stream overrides and the cells' `Ct`), the route's unchanged `authorization` argument (`AgentRoute.cs:45`,
   the same variable as BASE `:39`) and the cells' synthetic `rig.Authorization`/`rig.Password`/`PLANTED` values used as the ABSENCE
   probes (control: `Authorization` 4 hits in `AgentRoute.cs`). `AgentFrameRecorder.cs`'s only hit is its summary's "no credential
   reaches it" (`:18`). The recorder never reads `Request.Headers`; it holds `HttpContext` only for `RequestServices` (`:39`, `:48`).
   The route's body carries no Microsoft token (kit FACT 3). Nothing added stores, logs or relays a token.
6. **Mutants as predicted, each red for its cell's reason; THE FILES' AFTER hashes hold at the head (3 of 3).**
   - sha256 at head: `AgentRoute.cs` `e412f5ac...a347e`, `AgentFrameRecorder.cs` `1e911f7c...09e2`, `AgentFrameRecorderCellTests.cs`
     `dfff7eae...e40a` = THE FILES; base `AgentRoute.cs` `3a997361...ccb0` = THE FILES' BASE. Json `473b5ff6...044` = kit.
   - `s5-mutants.out`: `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`, `mutants rc 0`; each `applied` line's before-hash is the AFTER hash.
   - `mValueInLine` (Describe + the Authorization header): FR01 `Assert.Equal() Failure: Strings differ` at `:72`, the actual line ending
     in the synthetic `Basic ...` value; FR02 `Assert.DoesNotContain() Failure` at `:114` with the AgentFrame line matched. Reasons right.
   - `mOnByDefault` (`?? OnValue`): FR03 row `"(absent)"` `Assert.Empty() Failure` at `:142` (a Recorded line); FR04 `Expected: 0 Actual: 6`
     at `:182`. Only the absent row can go red under this mutant (the others are non-null): right.
   - `mNotCleared` (`_kept.AsSpan(0, 0).Clear()`): FR08 `Assert.True() Failure` at `:278` (count still zeroed, bytes not). Right.
   - `mWhiteSpaceCData` (`reader.Value.Length > 0`): FR06 at `:232` (`WhiteSpaceCDataNodes = 1` for `ab`) and ALSO FR02 at `:102`
     (the planted CDATA after the Body now reads `white space 1`). Expected column "at least FR06"; FR02 is a listed cell, red for a
     reason it asserts: MATCH (I3).
   - `mRouteNotWired` (endpoint handed `body`): FR01 at `:72` `outcome NoBody; bytes 0` vs `Recorded; bytes 761`; FR02 at `:101`
     lengths not found. Right.
   - Compile pass: `s3-build.log` and the five `s3-compile-*.log` each one `0 Warning(s)` and one `0 Error(s)` line, 0 ` error ` lines;
     gate.log clocks in order (09:50:47 .. 09:55:19 compile rows; `mb-`/`mt-` from 10:00:37). STATUS `:80`-`:86` `equal True` x5.
   - The mutant and compile runs were on the pre-rebase tree (`4baca52d` + the group); the rebase onto `bf950869` brought only
     `build/**` and `.github/**` (STATUS `:166`), the three blobs are unchanged, and the kit forbids a mutant re-run (I4).
7. **Behind 1: disjoint, and nothing these cells or the route use moved.** GET `commits/d515a971`: one parent `bf950869`; files
   `modified SV/Oxpd1/Oxpd1OnboardAgentVerb.cs`, `modified SV/README.md`, `added ST/SecretPutEntraTests.cs`; intersection with the three
   PR paths 0. `diff -rq base main` lists exactly those three. `cmp` base = main = head for `ST/HostRig.cs`, `ST/AgentRig.cs`,
   `ST/CellBoundTests.cs`, `SV/ServerHost.cs`, `ST/CompositionRig.cs`, `ST/CellWatch.cs`, `ST/CertificateWatch.cs` (7 of 7). The verb
   change adds a const `EntraClientSecretName` and a private `IsImportName`; `Oxpd1OnboardAgentVerb|SecretPutEntra|EntraClientSecretName|IsImportName`
   counts 0 in each of the three PR files (control: 10 in the verb file). `SecretPutEntraTests.cs` declares one top-level
   `public sealed class SecretPutEntraTests` and a private nested `RecordingHandler` (no clash with `AgentFrameRecorderCellTests`, its
   nested `FrameRig`/`FrameLogs`/`PlantedShape`); it names no `AgentFrame`/`AgentRig`/`AgentCalls` (its 4 hits are `HostRig.CellTimeoutMilliseconds`
   in its cell attributes, which `CellBoundTests.B01` reads the same way). README: PR 186 changed `:386` and `:478`-`:482`; the two
   sentences FOR RECORDS names are at `:135` and now `:596` (was `:595`) (I5). No Major. The combined tree is what the PR's
   `pull_request` run builds (CHECKS).
8. **Hosted run and PR checks:** see CHECKS.

**PR 187 title and body against the diff.** Title "OXPd 1.x agent route: add a frame recorder, off unless switched on, that writes
one log line of node counts and lengths per request, with cells proving no request value reaches any log line": true (per HTTPS
request through the route while on; the 403 for plain HTTP writes none, `AgentRoute.cs:29`-`:33`, I6). Body: "One commit on main
bf950869" (true: one parent), "main has since moved by one squash, PR 186, whose three files are not among these three" (true, answer 7),
"one modified file (the agent route) and two added (the recorder and its cells)" (true: `pulls/187` additions 913, deletions 2,
changed_files 3, commits 1), "The seat's hosted run on this head: HOSTED PASS (its STATUS)" (true: `s8-hosted3.out` last lines
`HOSTED 9fb1394c...: PASS`, `hosted3 rc 0`; run 47445324989; CELL-WATCH 0 in the four job logs), "Lands by squash, pinned to the
reviewed head, after its QA gate" (a process statement). No claim the diff does not make true.

**The commit.** GET `commits/9fb1394c`: one parent; author and committer the same `@datasec.com.au` address; message 287 bytes, 0 above
0x7F; underscore-aware `B2xxx|X1xx-X2xx` scan 0 over the message and the 913 added lines (control `_B2620_ _X264_` 2);
`seat|brief|ruling|tuesday|wednesday|kam|kreiser|commission` 0 and 0 (control fires); added lines 0 characters above 0x7E.

## CHECKS

`commits/9fb1394c.../check-runs` read by GET: at 10:27:39 AEDT linux, windows (PR run) and Analyze (csharp) were `in_progress` and
`CodeQL` read `completed neutral` "1 configuration not found"; at 10:31:52 AEDT **12 rows, all `completed success`**. Push run
`47445324989` (suite 128301639575): linux, windows, rules, secret-scan. Pull request run `47446471494` (event `pull_request`, attempt 1,
suite 128304573573; it builds the merge of the head into `d515a971`, i.e. the behind-1 combination): linux (done 23:28:40Z), windows
(23:31:28Z), rules, secret-scan. PR dynamic CodeQL `47446466527` (suite 128304559445): Analyze (actions), (python), (csharp).
`CodeQL` (github-advanced-security, suite 128304791358): success, "No new alerts in code changed by this pull request". `pulls/187` at
10:31:52: `mergeable` true, `mergeable_state` `clean`. Nothing dismissed.
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 10:31:52 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs:41`; claim at `AgentFrameRecorder.cs:19` | `Oxpd1AgentFrameRecorder.IsOn(context)` (`RequestServices.GetService` + the configuration indexer, now run on EVERY request, off included) and `new Oxpd1CaptureStream(...)` (65537-byte allocation) are outside every try/catch; an exception there leaves the route and `ServerHost.cs:178`-`:184` answers 500 in place of the endpoint's answer. The summary says "A failure of the recorder never changes the route's answer and is never thrown". No measured way to make the host's own configuration throw (UNMEASURED; GENERAL KNOWLEDGE that the shipped providers do not). | Not a fix-round item for this lane (every line frozen; theoretical). Record for the next lane that touches the route: guard `IsOn` (false on any exception) and the construction, or soften the sentence to "a failure while it keeps or writes". |
| I1 | Info | `AgentFrameRecorder.cs:69`-`:171` | `Oxpd1CaptureStream` overrides `Read(byte[],..)`, `ReadAsync(byte[],..)` and `ReadAsync(Memory)` but not `Read(Span<byte>)` or `CopyTo`; the base `Stream.Read(Span)` and `CopyTo(Async)` rent an `ArrayPool<byte>.Shared` buffer and return it uncleared (GENERAL KNOWLEDGE), which would leave request bytes in a pooled buffer that outlives the request. The landed endpoint reads only by `ReadAsync(buffer.AsMemory(read), ..)` over its own array (`Oxpd1AuthenticationAgent.cs:315`), which the override serves directly, so today no pooled copy is made; `ReadMark` has the same shape off (pre-existing). FR08 itself uses `CopyToAsync` (test only). Not named in OUTSIDE THE FRAME. | Name it with (i) when the device kit or the next route lane is written. |
| I2 | Info | `AgentFrameRecorder.cs:229`, Q-D5 | The line carries the body's byte count and each beside-node's length; with the fixed envelope known, the byte count bounds the summed length of the request's values (context id, ids, language). Lengths are what Q-D5 chose; no value is written. | Recorded. |
| I3 | Info | STATUS `:104`, `:211` | `mWhiteSpaceCData` also turned FR02 red (`:102`, the planted CDATA after the Body counts as white space). Listed cell, right reason, "at least" column: MATCH. | No action. |
| I4 | Info | STATUS `:96`-`:107`, `:166`-`:169` | Compile pass and mutants ran on `4baca52d` + the group; the push is on `bf950869` (PR 185: `build/**`, `.github/**` only). After the rebase: restore, build, Server.Tests 517/0, whole solution 4976/0, unittest 160 OK, rules 1124; publishes and guards not re-run locally (hosted guards clean 48/46, 49/47). | No action. |
| I5 | Info | `SV/README.md:135`, `:596` at main | With the switch on, "the route writes no log line" and "The host's own code writes no log line." are not true; the kit's FOR RECORDS owes a README line naming the switch. PR 186 moved the second sentence from `:595` to `:596`. | Records: cite `:596`. |
| I6 | Info | `AgentRoute.cs:29`-`:41` | No line for a non-HTTPS request (403 returns before the capture). The title's "per request" holds for requests that reach the endpoint step. | No action. |
| I7 | Info | STATUS DEVIATIONS `:189`-`:196` | A `cd` into the read-only tools folder at Step 0; one duplicate whole-solution call ended by pid (no slot taken, one stray load line); pane title differs from the kit's name. Process only; no measured number changes. | Recorded. |

Counts: Blocker 0, Major 0, Minor 1, Info 7.

## FOUND / TESTED / HOW

- **FOUND:** one commit on `bf950869`, three paths as THE FILES, each byte-equal to its AFTER hash; the recorder writes only fixed
  words, an enum name and integers, holds no text and no static state, skips the Header and the body's element, zeroes its kept bytes
  at the route's end on every path after the declaration, and is off for every value but the exact `on` and with no services; the
  answer is unchanged on and off (FR04, and every landed route cell green with the recorder on under `mOnByDefault`); no token handled;
  mutants 5 of 5 as predicted with the right reasons; PR 186 disjoint and no rig file moved; title and body true; one Minor (m1).
- **TESTED (read-only):** the commission; the sibling B2625 commission and B2603's Limits; kit B2620F whole (two pages) with its Stamp;
  STATUS whole; the B2599 VERDICT for the form; the diff and the two new files whole; `AgentRoute.cs` `:25`-`:133`;
  `Oxpd1AuthenticationAgent.cs:270`-`:335`; `Oxpd1CheckedAgentEndpoint.cs:30`-`:60`; `ServerHost.cs:176`-`:192`; PR 186's README and
  verb diffs; `SecretPutEntraTests.cs` type declarations and name counts; lane `s5-mutants.out`, the five `mt-` logs' `[FAIL]` blocks and
  totals, the json rows, `s3-*` compile logs, `gate.log` compile/mutant lines, `s8-hosted3.out` tail and CELL-WATCH counts of the four
  hosted job logs; GETs `pulls/187`, `commits/main`, `compare main...9fb1394c`, `commits/d515a971`, `commits/9fb1394c`, check-runs,
  `actions/runs?head_sha`.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet, per the commission); m1's and I1's .NET behaviour is GENERAL
  KNOWLEDGE; the request-scope contents are GENERAL KNOWLEDGE (FR02 measures them only for the test host); the PR run's job logs
  (conclusions only); CodeQL beyond its check-runs.
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs into `fleet/state/s405/d2628/`); `diff -rq`/`diff -ruN`, `cmp`,
  `shasum -a 256`, `sed -n`, `/usr/bin/grep -i` with positive controls; `python3 -I` only over my copies (message and added-line scans,
  the json rows). Nothing written in any project; no credential file opened; the lane read only.

GATE B2628-X264: GO WITH FINDINGS
