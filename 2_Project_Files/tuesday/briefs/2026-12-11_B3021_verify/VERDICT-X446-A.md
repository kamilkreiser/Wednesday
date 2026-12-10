# VERDICT B3021 Reader A (whole lane), OXPd_2 X446 at 1a561f2fe3712aa29e9d01458d3a25aa9d5ef016

Reader A, claude-opus-5-5. Reads 01:26:12 to 01:27:33 Fri 2026-12-11 AEDT (`date`). Read only: lane clone `.tools/b3012a-x446/clone` by `git --no-optional-locks` (rev-parse, log, diff, grep); `gh api -X GET` under OXPd_2's GH_CONFIG_DIR; no build, no write under `!CODING`.

## Subject as measured
- Clone HEAD 1a561f2fe3712aa29e9d01458d3a25aa9d5ef016, parent 6ca09c66 (one commit). Author/committer kamil.kreiser@datasec.com.au (configured identity). Message equals the kit's frozen COMMIT MESSAGE (no trailer).
- `diff --stat 6ca09c66 1a561f2f`: exactly the 7 owned paths (AE, SG, AR, RS, SF, PW, SC), 42+ / 7-. No NZ, AF or Server path.
- Check-runs on 1a561f2f by GET: linux, secret-scan, rules, windows: all completed/success (4, no other).
- Branch head by GET = 1a561f2f. **Main by GET at 01:27 = 3eba0c4c** (moved since S2): compare 6ca09c66...3eba0c4c is 1 commit (PR 294, release guard) touching `.github/workflows/ci.yml`, `README.md`, `build/release_guard.py`, `build/tests/test_release_guard.py`: disjoint from the 7 owned paths (see I-1).
- Added lines and message: non-ASCII 0; `X4[0-9]{2}|B[0-9]{4}` 0 (control `X446` fires 1).

## 1. Diff against the kit's Rules (each hunk accounted for)
- Rule 1 (492): SF:10 `(F01 to F06)`; SF:13 the added clause byte-equal; F06 Theory at SF:93-108 with rows "verify", "bind", the named method, seam `new() { ThrowAt = where, Canceled = true }`, F01's body (Record.ExceptionAsync, Assert.Null(thrown), AssertUnsignedReceiver, Fallback empty), calls `["verify"]` / `["verify","bind"]`. MATCH.
- Rule 2 (493): PW:133-134 counters, PW:141 `Interlocked.Increment(ref renames);` inside the flipper loop, PW:164 `made++` after the two asserts, PW:173-174 the two asserts with the frozen messages, after `finally`. MATCH.
- Rule 3 (490): AE:196 comment, byte-equal, directly above the catch. MATCH.
- Rule 4 (491): RS:64 message byte-equal to the rule's text; RS:56-58 summary names the same four cases. MATCH. This is the only product-visible change (an exception message); the Rule names it, no test or src reads the old text (`git grep -i "does not normalise"`: RS:57, RS:64 only; the Security README:20 says only "throws").
- Rule 5 (495): SG:14-17 summary adds the frozen sentence byte-equal (summary reflowed to a multi-line block: formatting only). MATCH.
- Rule 6 (494): AR:55-57 bullet after the old line 54, text equal to the rule (wrapped). MATCH.
- Rule 7 (461 (3)): SC:399-404 K13 summary adds the frozen sentence. MATCH.
- Changes the kit did not name: NONE. Product behaviour changes beyond a Rule: NONE (the only non-comment src change is Rule 4's message string).

## 2. Every new comment and README sentence is TRUE at 1a561f2f
- AE:196 "No cancellation rises in this write (it runs no handler code and reads no token); the filter matches the catches around it." TRUE. The write is `Envelope(..., w => WriteTriggeredResult(w, id, answer.Operations))` (AE:194); WriteTriggeredResult (AE:434-454) takes no token; `answer.Operations` is a product-made array snapshot (Oxpd1ActionTypes.cs:137, 143, class sealed); `Oxpd1ActionOperation` is sealed with an internal constructor (Oxpd1ActionTypes.cs:101, 105) and its `Payload` is a deep copy of a private element (:124). The same filter text is at AE:101, AE:180, AE:224, AE:258.
- SG:15-16 "A malformed signature header answers false (the endpoint's 401 refusal), never a throw (a throw is its 500 Receiver fault)." TRUE as contract: false -> AE:106-108 Refused(), RefusedStatus = 401 (Callbacks/Oxpd1CheckedAgentEndpoint.cs:13); a throw -> AE:101-103 Fault "Receiver" (500, AE:457). See I-3 for the one throw that is not a 500.
- AR:55-57 "...the copy is not thread-safe and can throw (a NullReferenceException among others), which the endpoint answers as the 500 Receiver fault, so it fails closed." TRUE for a copy made inside the handler call: Oxpd1ActionOperations.cs:32 `new(payload)` runs in the handler's TriggeredAsync, which AE:178-182 catches to the 500 Receiver fault. NRE source: BACKLOG 494 (RELAYED from a gate, not re-run). See I-4.
- RS:56-58 and RS:64: TRUE against NZ: malformed XML (NZ:77 XmlException), root not a SOAP 1.1/1.2 Envelope (NZ:57-61), not one Body (NZ:63-67), a Body refused as a request's is (NZ:69-72). See I-2 for the regex time-out.
- SF:10-13: TRUE: F06 throws `new OperationCanceledException()` (SF:173, a cancellation of no token) at verify or bind; the endpoint's token is the test's live token (ActionFakes.cs:152).
- SC:401-403: TRUE as a relay: 1275-1319 ms on 2026-12-09 is BACKLOG 461's (3) text; 1319/1000 = 1.32. The bound is SC:422 `< TimeSpan.FromSeconds(1)`; the mutant is NZ:20, NZ:22 NonBacktracking (both patterns).

## 3. Cells and mutants
- F06 calls the real `Oxpd1ActionEndpoint.AnswerAsync` through ActionRig (ActionFakes.cs:127, 152) with a test seam (the seam is the interface; there is no real seam on main but the Off one, BACKLOG 495). Red without AE:101's live-token half: mSeamLiveHalf (`ex is not OperationCanceledException`) lets the OCE out, so `Assert.Null(thrown)` fails both rows. Seat: F06 verify and bind red only (STATUS:13). AS PREDICTED.
- P05 calls the real `Oxpd1ActionOperations.Operation`. mFlipIdle: the kit's literal wording (renames removed, increment kept) is GREEN (STATUS:14): a kit-prediction fault (Tuesday's stamp), ruled in ANSWER-1 (a); the emptied-body variant (renames and increment removed, SpinWait) is P05 red only (STATUS:15, 19, 36). Consistent with ANSWER-1. The witness proves the flipper looped, and with both renames in the same iteration as the increment it proves renames ran in any form the source keeps. `made > 0` has no measured mutant (I-6).
- mWriteOld (AE:197 old three types): P03 red only (STATUS:21). AS PREDICTED; P03 calls the real endpoint with a handler that nulls a product array entry (PW:177-192), so the write throws a NullReferenceException.
- **mWriteNoHalf, is it really equivalent? YES, by the code, not only unobserved.** `true` does not compile (CS7095 as error, STATUS:22); the seat ran the exact equivalent `catch (Exception)`: no red. An observable difference needs an OperationCanceledException from inside AE:194's write while the token is cancelled. Nothing in the write can raise one: no token is passed (AE:434); the operations list is a product array (handler code can null an entry from another thread, which gives NullReferenceException, not OCE); each operation is sealed and product-built; `Payload` copies a private XElement, and XLinq's deep copy clones nodes to their base types (a handler's XText subclass or lazy XStreamingElement content is materialised or dropped at `Operation` time, inside the handler call), so `WriteTo` runs only framework code. Equivalent.
- mLinear (M9): K13 attribute row red 1801 ms (whole run) and 1306 ms (K13-only), text row green 0 ms, load1 7.5-12 (STATUS:23). AS PREDICTED (kit: K13 red; Q2 not reached). Relayed, not re-run.
- Totals: Agents.Tests 370 -> 372 (+2, STATUS:10, 20); whole run 6263 failed 0; rules 1217 (STATUS:25); hosted HOSTED PASS at 6263 / 1217 / 162 floor 162 (STATUS:29), = S2 + 2. Relayed; the four check-runs re-read by GET above.

## 4. BACKLOG points, quoting each item
- **492** "stays open until a cell pins the live-token cancellation from the seam's verify" ("and the same at bind if the lane chooses"): F06 verify and bind. MET.
- **493** "two counters, the other thread's renames and the operations made and checked while it ran, both asserted above 0 at the end": PW:133-134, 141, 164, 173-174. MET.
- **491** "the message at line 63, and the summary of `Sign` above it, say that the reply does not normalise in words that take in malformed XML and a root that is not a SOAP Envelope as well as the Body cases; no change of behaviour; a cell only if a test reads the message": RS:56-58, 64; no test reads it. MET (I-2 Info).
- **495** "one line in the summary of `TryVerify`: a malformed signature header answers false (the refusal), never a throw": SG:15-16. MET.
- **494** "none owed (record only); a later lane may name the rule that a handler does not change its element while `Operation` copies it, as a limit": AR:55-57. MET (the optional limit is now written).
- **490** "this item stays open until cells red both mutants" / fix shape "one that pins the breadth ... and one that pins the cancellation half": breadth pinned by P03 (mWriteOld red); cancellation half has no cell and cannot have one (mWriteNoHalf equivalent, section 3). By the item's own words PARTLY met; closing it rests on the coordinator's S4 Q3 ruling (equivalent mutant recorded), which the records pass should quote.
- **461** "this item stays open until (1) and (2) are said and (3) is noted at any re-run of the mutants": (1), (2) said on main (461's 2026-12-10 evidence: RS line 63 and Security README 44, 71-72); (3) noted in K13's summary (SC:401-403) and re-run here with 1801 / 1306 ms. All three points now met at 1a561f2f; the records pass may tick it (records' call).

## Findings
- **I-1 (Info)** Main moved to 3eba0c4c (PR 294: ci.yml, README.md, build/release_guard.py, its test) after the seat's hosted run; branch is now 1 behind. Disjoint from the 7 owned paths, so no textual conflict; the hosted numbers (6263, floor 162) are at the old main and the moved ci.yml has not run on this tree. The PR's own run (or a post-squash main run) shows it; the kit's moved-main clause applied only up to the push.
- **I-2 (Info)** RS:64 does not name NZ's RegexMatchTimeoutException refusal (NZ:77), nor the size cap (an XmlException, so inside "malformed XML" only loosely). 491's fix shape is met; the commit line "names every refusal of the normaliser" overstates slightly. No behaviour effect; the message is never sent to a device (491's symptom).
- **I-3 (Info)** SG:16 "a throw is its 500 Receiver fault": a cancellation thrown while the request's own token is cancelled passes to the caller (AE:101, cell F03), not a 500. Frozen text; the AnswerAsync summary (AE:49-51) says the exception.
- **I-4 (Info)** AR:55-57 "fails closed" holds when `Operation` is called inside the handler's TriggeredAsync (AE:178-182). A race that does not throw is not covered by the sentence; the namespace check runs on the copy (Oxpd1ActionOperations.cs:33), so what is kept still passes the only check there is.
- **I-5 (Info)** 490 is partly met by its own words; its closure is a coordinator ruling (S4 Q3), not a cell.
- **I-6 (Info)** P05's `made > 0` assert has no measured mutant (the kit named none); mFlipIdle's literal form being green was a kit fault, ruled by ANSWER-1 and recorded in STATUS.

No Blocker, no Major, no Minor.

## PR BODY
OXPd 1.x Action and Security: a live cancellation at the seam's verify or bind is pinned; limits written down

What changed (cells and comments only; no route wiring; no behaviour change but one exception message):
- Action: new cell F06 (rows verify, bind): a cancellation of no token from the signature seam's verify or bind, while the request's token is live, is the 500 Receiver fault, unsigned, nothing thrown, the handler never asked.
- Action: cell P05 now counts the other thread's renames and the operations made and checked, and asserts both above 0, so its race is shown to have run.
- Action: the seam's TryVerify contract says a malformed signature header answers false (the 401 refusal), never a throw; the README's Limits name the rule that a handler does not change its payload element on another thread while Operation copies it (it fails closed as the 500 Receiver fault); one comment above the reply write's catch says why no cancellation rises there.
- Security: the signer's ArgumentException message and summary name malformed XML, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, or a Body refused as a request's is. K13's summary says its one-second bound is machine-dependent for the mutant that drops the linear-time option.

Cells: Agents.Tests 370 -> 372 (+2, F06's two rows); P05 strengthened.

Mutants (measured by the lane, relayed; each applied, run, undone):
- seam catch without its live-token half: F06 verify and bind red only.
- P05 flipper idle (loop body emptied): P05 red only. Renames removed with the counter kept: green, an equivalent for this witness.
- reply-write catch back to the three old types: P03 red only.
- reply-write catch with no filter: no red; an equivalent mutant (the write takes no token and runs no handler code).
- normaliser patterns without NonBacktracking: K13 attribute row red at 1801 ms (whole run) and 1306 ms (K13 only); text row green.

Hosted (relayed): linux and windows total 6263 each, failed 0, skipped 4 / 21, 0 warnings, guards clean; rules ran 162, floor 162, rules clean (1217 files); secret-scan clean. Check-runs linux, windows, rules, secret-scan: success.

NOT RUN: repo_rules R5 hash half (no supplied-source folder); no device, tenant or Azure run; every cell runs against fakes. The hosted run was at the previous main; main has since gained the release-guard change (build and ci.yml only, no shared path).

Records: BACKLOG 491, 492, 493, 494, 495 met; 461 point 3 noted with this run's times (points 1 and 2 already on main); 490 breadth pinned by P03, its cancellation half an equivalent mutant (no cell possible).

VERDICT B3021A: GO
