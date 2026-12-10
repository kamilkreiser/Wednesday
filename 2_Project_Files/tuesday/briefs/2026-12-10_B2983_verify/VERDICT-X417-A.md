# VERDICT X417-A: G1 gate round 1, whole-lane reader (B2983A)

Reader B2983A (claude-opus-5-5), for Tuesday s531. Reads and runs Thu 10 Dec 2026 16:28:24 to 16:31:42 AEDT (each clock from `date`). Under review: `datasecau/OXPd_2` branch `b2958b/x417-oxpd1-action-readme-and-reply-write`, commit `f0bc8a3d110b4c95013efe9dcbe2fe59f93cf001`, on main `e0ef74f4561409b0c2bf44f4c43baf40ab57bb83`.

Read whole: the commission B2983; the kit B2958B (stamped, last line `READ-WHOLE-BY-TUESDAY: DONE`) and its `.measured`; the stamp prep B2980; the seat's STATUS (`READY B2958B-X417: f0bc8a3d...`); `git show f0bc8a3d` (message and full diff); `Oxpd1ActionEndpoint.cs` (464 lines) and `Oxpd1ActionOperations.cs` (59 lines) and `Action/README.md` (53 lines) at f0bc8a3d; `Oxpd1AuthenticationAgent.cs` `Envelope` (497-530); `<project>/BACKLOG.md` items 454-456; the seat's `mutants_x417.py`, `mutants.out`, the three `mut-run-*.log`, `s2-agt.log`. Read in part: `ActionEndpointTests.cs` (N01-N03, N13, N18, N20, N23, N24), `ActionFakes.cs` (TestSignature, ActionRig).

Abbreviations: `EP` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1ActionEndpoint.cs`, `OP` = `.../Action/Oxpd1ActionOperations.cs`, `RD` = `.../Action/README.md`, `ET` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/ActionEndpointTests.cs`, `PW` = `tests/.../Action/ActionPayloadWriteTests.cs`. All line numbers at f0bc8a3d.

## Findings

No Blocker. No Major.

**Minor 1: the cell N20's name still overclaims; 454 closes by its "or a cell pins the two echoes" branch, not by its "the cell is true" condition.** `ET:549` `N20_no_text_the_endpoint_makes_holds_a_value_of_the_request`: its reply is a 500 fault written with the request's MessageID as RelatesTo (`EP:173` -> `EP:445-450` -> `Envelope(addressing, null, messageId, ...)`), so the name is still literally untrue. BACKLOG 454 says it "stays open until the sentence and the cell are true", while its Fix shape offers "N20 is renamed, or a cell pins the two echoes". Tuesday's Q2 (a) chose the second branch (N20 keeps its name; N01 `ET:38/:42`, N02 `ET:81` and now N23 `ET:595` pin the echoes). Not a defect of the change (the kit froze it); the records pass that ticks 454 should cite the Fix-shape branch it met so the "cell is true" wording is not read as met. DERIVED (by reading).

**Minor 2: the same overclaim survives in `EP`'s own summaries (pre-existing, outside the kit's frame).** `EP:13-14` "Every refusal is a SOAP 1.2 fault of fixed text: no value of the request, no id and no exception's text": every fault with addressing carries the MessageID as RelatesTo (`EP:445-450`). `EP:48-51` (AnswerAsync summary) lists handler throw/null/bound and the signer as Receiver faults but not the new writer refusal (`EP:187-190`). The kit's Rule 3 says "Nothing else in EP", so the seat was right not to touch them; a later lane owning EP should align them with `RD:35-36`. DERIVED.

**Minor 3: P01's "no signature" assertion is vacuous.** `PW:38` `Assert.Null(reply.Signature)`: the rig is built with no seam (`ActionFakes.cs:127`, `Oxpd1ActionSignatureOff`), so a 200 reply would also carry a null signature. The cell still discriminates by status 500, `FaultCode` "Receiver", the fixed text and no `ActionTriggeredResult` (`PW:33-37`), and `mUncaught` reds it. A seam-on variant would make "a fault is never signed" bite on this path. MEASURED (code read + the cell green with seam off).

**Info 1: LIMIT stated, but implicitly.** `RD:52` "`Operation` checks only the action name and the payload's namespace; one the writer refuses is a 500 Receiver fault." and `OP:17-19` "nothing else of the payload is checked". Honest: neither claims more than the code (`OP:25-33` checks only the name and the element's namespace). Neither says in words that a payload the writer accepts but BASE's summary called illegal (an attribute outside the domain namespace, a foreign child element) is still SENT to the device. The PR body below says it. DERIVED.

**Info 2: `RD:36` "no header value"** sits beside "the request's MessageID as RelatesTo", and the MessageID is a SOAP header block. Read as "no HTTP header value" it is true. Kit Rule 1's frozen text, equal word for word. DERIVED.

**Info 3: code scanning on the branch ref is vacuous until a PR opens.** `code-scanning/alerts?ref=refs/heads/b2958b/...&state=open` = 0 and `code-scanning/analyses?ref=` that branch = 0: no CodeQL analysis exists on it (check-runs on f0bc8a3d: rules, linux, windows, secret-scan only; CodeQL ran on main e0ef74f4 twice). Repo-wide open alerts 0. Read CodeQL on the PR's run. MEASURED.

**Info 4:** `src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs:80-85` still answers any exception type outside the three caught ones with 400, no body (not owned here; the seat names it in FOR RECORDS). Which types can reach it is B2983B's question.

## The commission's questions, answered

1. **Change = kit's FROZEN text, inside OWNED PATHS: YES.** MEASURED. `git diff --name-status --no-renames e0ef74f4 f0bc8a3d` = `M EP, M OP, M RD, M ET, A PW` exactly (= `owned_x417.txt`). One parent `e0ef74f4...` (`git log --format='%H %P'`). Compare by GET: ahead 1, behind 0, 5 files; `matching-refs/heads/b2958b` = that one ref at f0bc8a3d; main by GET still e0ef74f4; open PRs 0.
   - Rule 1: `RD:35-38`, joined and compared by program to Rule 1's sentence + BASE's second sentence: equal. Every other RD line equal to BASE except the one added line `RD:52` (Rule 4). Non-ASCII added 0.
   - Rule 3: `EP:182-190` is the BASE `Envelope(...)` call unchanged inside `try`, catch `when (ex is ArgumentException or InvalidOperationException or XmlException)` returning `Fault(addressing, messageId, "Receiver", "the agent could not answer", operation, label)` (same text as `EP:173`). EP diff +10 -1, nothing else.
   - Rule 4: `OP:16-19` summary only; code lines `OP:21-36` byte-equal to BASE.
   - Rule 2: `ET:11` says "N01 to N24"; N23 `ET:595`, N24 `ET:634`; N20 keeps its name. Rule 5: `PW` class `ActionPayloadWriteTests`, P01 `PW:20` with the kit's handler and payload `"\u0001"`.
   - Seat deviation D5 (P01 via `Record.ExceptionAsync`; N23's completion plants the marker in `actionResultPayloadType`; N24 adds `seam.VerifiedEnvelope`): additions within the cells' meaning, no weakening.
2. **Does any LEGAL payload's reply change: NO.** DERIVED by the diff: the success path makes the same `Envelope(addressing, TriggeredReplyAction, messageId, ...)` call with the same arguments and the same `Signed(...)` after; the only new behaviour is on an exception. MEASURED by my scratch build at f0bc8a3d: the whole Agents test exe Total 361, Failed 0, including N03 (`ET:95`, two operations, names, authorization, payload element) and N18 (`ET:514`, each builder's operation compared to exact XML): the wire guard holds.
3. **New cells red on the pre-change code and green after: YES as predicted.** MEASURED twice:
   - Seat's logs (`s2-agt.log`, `mut-run-*.log`, `mutants.out`), checked against the code: at BASE product only P01 red (ArgumentException 0x01 from `XmlUtf8RawTextWriter.InvalidXmlChar` through `EP` line 182 = BASE); mSwap reds only N24 (401 expected, 400 actual, `ET:644`); mUncaught reds only P01; mEcho reds N01 and N23 only (`Single()` on a missing RelatesTo, `ET:42`, `ET:615`). The mutant script's OLD/NEW strings match the f0bc8a3d text; mUncaught's NEW is BASE's line 182.
   - My own run (scratch copy by `git archive f0bc8a3d`, outside the repo; the project's dotnet 10.0.404; Agents test project only, Release, 0 Warning(s) 0 Error(s)): after = 361/0 failed. BASE `EP` bytes with the new cells: Failed 1, red P01 only (N23 and N24 green at BASE, as the kit predicts: they pin behaviour the code already had). mSwap (parse block moved above the signature block): red N24 only. Extra mutants of mine: catch narrowed to `XmlException` only: P01 red; context written into the triggered id: N01 + N23 red; context written into the completed reply: N23 red; completed RelatesTo set to null: N23 red (and N02 rows). Restored: 361/0.
4. **454, 455, 456 closed as BACKLOG states: YES** (with Minor 1 on 454's wording).
   - 454: the README sentence (`RD:35-36`) now names exactly the two echoes the code writes: `EP:181` id = trigger name + "." + GUID, `EP:185`/`EP:219` messageId as RelatesTo (and every fault's RelatesTo, `EP:445-450`, covered by "the request's MessageID as RelatesTo"). Fix shape "or a cell pins the two echoes": N01/N02 at BASE, N23 adds the planted-marker absence in both good replies with a control that the marker reached the handler.
   - 455: Fix shape's second branch, "catch the reply's write and answer the Receiver fault": `EP:183-190`; P01 pins it; mUncaught and my mNarrow red it.
   - 456: "a cell that sends a malformed body with the seam on and verify failing, asserts 401 and that the parse was never reached; a mutant that swaps the order": N24 sends `not xml <` with `Verifies = false`, asserts 401, `Refused().Body`, `seam.Calls == ["verify"]`, the verified bytes, fallback empty; the swap mutant reds it (seat's and mine). The mutant lives in the lane, not in a repo mutant set (the repo has no mutant files: `git ls-tree` grep for mutant/stryker 0).
5. **README true line by line against the code: YES for the changed lines** (`RD:35-38`, `RD:52`); unchanged lines checked by reading where they touch this change (`RD:18` order of checks = `EP:55-178`; `RD:21` a throwing `Sign` = `EP:243-250`; `RD:24` id form = `EP:181`; `RD:51` a fault is never signed = `EP:445-446` passes signature null). Info 2 on "no header value".
6. **LIMIT stated honestly: YES, implicitly** (Info 1).
7. **Hosted run 48477821930: GREEN, MEASURED by job logs by GET** (`gh api -X GET --allow-escape-sequences .../actions/jobs/<id>/logs`): run head_sha f0bc8a3d, event push, ci, completed success, attempt 1; jobs rules, windows, linux, secret-scan all success attempt 1. linux: `total: 6213` x2, `failed: 0`, `skipped: 4`, `GUARD: clean (48 files)`, `0 Warning(s)`, `0 Error(s)`. windows: `total: 6213` x2, `failed: 0`, `skipped: 21`, `GUARD: clean (49 files)`, 0/0. rules: `RULES: clean (1213 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`. All as the STATUS claims (= BASE 6210 + 3, 1212 + 1).
8. **No seat id or B-number in the landing text:** grep of the commit message and every added line for `B[0-9]{4}`, `X4[0-9]{2}`, seat, tuesday: 0 hits (no positive control was run on this grep; the message and the 118 added lines were also read whole in the diff, with no id seen).

## PR draft (plain; no seat ids or B-numbers)

**Title:** OXPd 1.x Action route: a reply the writer refuses is the Receiver fault; cells pin verify before parse and the two echoes

**Body:**

Answers the three findings of the gate on the Action route (#279).

- **Reply write (finding 2).** The triggered reply's envelope is now written inside a `try`. An `ArgumentException`, `InvalidOperationException` or `XmlException` from the writer (for example a handler payload holding U+0001) answers the 500 Receiver fault with the fixed text "the agent could not answer", the same answer as a handler that throws. Before, the exception left the endpoint and the host route answered 400 with no body. Any other exception type passes as before. No handler is registered on main, so this was latent.
- **README (finding 1).** The rule on echoed values now says what the replies carry: the trigger name inside the answer's id (trigger name, a dot, a new GUID) and the request's MessageID as RelatesTo; no header value and no exception's text.
- **Verify before parse (finding 3).** New cell N24: with the signature seam on and verification failing, a body that is not XML is refused 401 with the fixed refusal, the seam saw only `verify`, and no handler was asked. Swapping the parse above the signature check turns it red (400).
- **Cells.** N23: a good ActionTriggered and ActionCompleted with a planted value in the context and payload type; the id starts with the trigger name and a dot, RelatesTo is the MessageID in both, and the planted value is in neither reply. P01: a payload the writer refuses is 500 Receiver, unsigned, the handler asked once, nothing thrown.
- **Limit (unchanged behaviour, now documented).** `Oxpd1ActionOperations.Operation` checks only the action name and that the payload element is in the action domain's namespace. A payload the writer accepts is sent as built, including one with attributes or child elements outside that namespace, which the old summary said were not allowed but which were never checked. Enforcing that in `Operation` is a separate change.
- **Not changed.** No reply to a legal payload changes. The host route (`src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs`) still answers any other escaped exception with 400 and no body.

Mutants run locally: parse-above-verify reds N24; removing the new `try` reds P01; a null RelatesTo on the triggered reply reds N01 and N23. CI: total 6213, failed 0 on linux and windows; repository rules clean (1213 files).

## FOUND / TESTED / HOW

**FOUND:** the change is the kit's frozen text in exactly the five owned paths, one commit on e0ef74f4; hosted green with the predicted numbers; the three findings are closed as their Fix shapes state; the README's changed lines are true against the code; no legal reply changes. Three Minors (N20's name; EP's own summaries; a vacuous P01 assertion) and four Infos, none blocking.

**TESTED (MEASURED):** diff name-status and parent; GitHub GETs (run, jobs, job logs, compare, matching-refs, main, open PRs, check-runs, code-scanning alerts and analyses); a scratch build and whole Agents test run at f0bc8a3d (361/0); BASE `EP` with the new cells (P01 red only); seven mutants in the scratch copy (above), restored to 361/0; README Rule 1 equality by program; non-ASCII and id greps on the added text.

**NOT TESTED:** the whole solution locally (hosted job logs read instead); CodeQL on the branch (none exists; Info 3); adversarial writer-refusal inputs and the exception types that reach `ActionRoute.cs:80-85` (B2983B's part); any printer, device or Azure; the README's unchanged lines beyond those listed in answer 5.

**HOW:** `git -C <lane>/clone` read verbs only (`show`, `diff`, `log`, `ls-tree`, `archive`, `--no-optional-locks`); `gh api -X GET` with OXPd_2's `GH_CONFIG_DIR`; scratch under `/private/tmp/claude-501/s/776100334921/scratchpad/b2983a/` (source copy, `ep_base.cs`, `tools/mut.py`, build and job logs). Nothing written under `/Volumes/Datasec_DEV/!CODING/`; no PR, push, comment or message.

VERDICT B2983A: GO
