# VERDICT X451 (B3024, G1 gate round 2)

Started: Fri 11 Dec 2026 05:54:27 AEDT

## Progress
- Phase 0: commission read, file opened.
- Phase 1: subject measured (Fri 11 Dec 2026 05:54:51 AEDT): clone HEAD b172fbc5, parent e71c9997, main 3eba0c4c; 2 ahead 0 behind, 7 files; HEAD~1..HEAD = M RS, M SC only; check-runs 4/4 success; commit body sha256 = kit MESSAGE 52a195dc...
- Phase 2: NZ read whole at HEAD (blob b9a86f064f = main); 9 refusal cases enumerated; substring logic on OLD2/NEW2 and 6 mutants rerun by program in scratchpad (Fri 11 Dec 2026 05:55:36 AEDT)
- Phase 3: cells, commit wording, closed-list re-check done; verdict written (Fri 11 Dec 2026 05:56:20 AEDT)

## Subject as measured
- Repo datasecau/OXPd_2. Lane clone `.tools/b3022a-x451/clone` read by `git --no-optional-locks` (rev-parse, show, diff, log, grep, cat-file, patch-id) only; `gh api -X GET` under OXPd_2's GH_CONFIG_DIR passed by path. No build (none of the claims needed one: every claim below is read from source or relayed from the seat's measured STATUS).
- Branch `b3012a/x446-oxpd1-action-security-cells-2` by GET = b172fbc5963e3409108ff0bcb902c46e539134b2 (matching-refs 1). Main by GET = 3eba0c4c7dbc17771b6566f575e94d888d457dd9 (unmoved). Compare: ahead 2, behind 0, 7 files.
- Check-runs on b172fbc5 by GET: windows, rules, secret-scan, linux: completed/success (4).
- HEAD~1 = e71c9997; its stable patch-id 9c2688f8 equals that of 1a561f2f (round 1's gated commit): the rebase changed no content.
- Fix commit b172fbc5: `diff --name-status --no-renames HEAD~1 HEAD` = M RS, M SC only (RS +3 -3, SC +27 -1). Blobs at head: RS 6e7b2721a517, SC 299187c5a858 = the kit's Rule 3; NZ b9a86f064f = main's (untouched).
- Commit body (cat-file, after the header blank line): 12 lines, 628 B, sha256 52a195dc...9534 = the kit's frozen MESSAGE. Author/committer: configured identity. Non-ASCII in the diff: 0. Seat-id / B-number regex over the diff: 0.

## 1. B M-1: every refusal the normaliser can make (enumerated from NZ at head, not from the kit)
NZ = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`. `TryNormalise` (NZ:37-82) returns false at exactly four sites; the catch at NZ:77 takes two exception types. Every exit, and the words of RS:64 that name it:
| # | NZ line | Refusal | Words in RS:64 |
|---|---|---|---|
| 1 | NZ:53 -> NZ:77 | XmlException from Load: not well-formed (also bad encoding, undeclared prefix) | "malformed XML" |
| 2 | NZ:42 -> NZ:77 | XmlException: DtdProcessing.Prohibit on any DOCTYPE | "a DTD" |
| 3 | NZ:45 -> NZ:77 | XmlException: MaxCharactersInDocument = MaxCharacters (NZ:16, 65536) | "more characters than the size cap" |
| 4 | NZ:57-60 | root null (unreachable after a successful Load) or not LocalName Envelope in SOAP 1.2/1.1 | "a root that is not a SOAP 1.1 or 1.2 Envelope" |
| 5 | NZ:63-66 | bodies.Count != 1 | "not one SOAP Body" |
| 6 | NZ:69 Holds(root) (NZ:131-140) | an Envelope attribute value holds xmlns | "the text xmlns in an Envelope attribute value" |
| 7 | NZ:69 Holds(bodies[0]) | a Body attribute value holds xmlns | "in a Body attribute value" |
| 8 | NZ:69 HoldsXmlnsOutsideNames (NZ:91-120) | text, CDATA, comment, white space, PI target/data or attribute value under the Body holds xmlns | "anywhere under the Body outside a name" |
| 9 | NZ:18-26, 156-168 -> NZ:77 | RegexMatchTimeoutException (2 s bound on the four patterns, all inside the try) | "a normalising pattern that ran past its time bound" |
Result: 9 cases, the kit's count and set; the message names each one. No branch exists that the message misses: there is no other `return false` in TryNormalise, and any other exception type is not a refusal (it propagates as a throw, not false). RS:62-64 is the only throw site, reached exactly when TryNormalise is false, so the one constant message covers all nine. BACKLOG 491's close condition ("until the message covers every case the normaliser refuses") is MET at b172fbc5 for the message; its fix shape (RS:57-58 summary "takes in" the cases) is met by pointer: "its message names each case the normaliser refuses" (RS:57).

## 2. The new cells (K15, SC:438-462)
- K15 is a Theory of 9 rows (SC:443-451), one per case. It builds the real `Oxpd1ResponseSigner` over a real key (SC:454-456, K08's setup), signs `<s:Envelope` (malformed), asserts `ArgumentException` with paramName "replyEnvelope" (SC:459), then `Assert.Contains(words, refused.Message, StringComparison.Ordinal)` (SC:461).
- Each row asserts its own case: by program (scratchpad, on the kit's OLD2/NEW2 plus .NET's " (Parameter 'replyEnvelope')" suffix), every row's words occur exactly once in NEW2; no row is a substring of another; no single word satisfies two rows (each row is a multi-word clause unique to its case).
- Red on the old message: the six rows of the new cases (DTD, size cap, Envelope attribute, Body attribute, under the Body, time bound) occur 0 times in OLD2, so they are red on it; the three rows of the cases OLD2 already named (malformed XML, root, Body count) are green on OLD2 by design. Seat MEASURED the same (STATUS Step 2: total 381, failed 6, exactly those six, at SC:461).
- Green on the new: all 9 occur in NEW2 (seat: 381/0, Step 3; whole run 6272/0; hosted PASS 6272 both legs).
- Mutants: re-derived by program, each of the six cuts has count 1 in NEW2 and leaves ONLY its own row unmatched; seat MEASURED 6 of 6 (STATUS Step 3).

## 3. Commit wording against the frozen text and the diff
- Byte-equal to the kit's MESSAGE (sha256 above).
- Against the diff: "names each of the nine cases" TRUE (section 1); "among them the text xmlns in an Envelope attribute value, more characters than the size cap and a normalising pattern that ran past its time bound" TRUE (RS:64); "the summary of Sign points to it" TRUE (RS:57-58); "Cell K15 (nine rows) pins the words of each case in the message" TRUE (SC:443-461); "closes the message half of BACKLOG item 491" TRUE (section 1); "never sent to a device; nothing else changes" TRUE: the only other hunk is SC:11's "K01 to K15", the kit's NEW3; no executable product line changed (one string literal, two summary lines).
- This corrects round 1's I-2 / M-1 overstatement ("names every refusal") with a claim that is now true.

## 4. Nothing outside the closed list (HEAD~1..HEAD)
- Paths: RS and SC only. Hunks: RS:57-58 (NEW1), RS:64 (NEW2), SC:11 (NEW3), SC:438-462 (CELLS, after K14's end). Each equals its kit block (blobs equal the kit's round-trip blobs). Nothing else.
- main..HEAD: the 7 owned paths only; HEAD~1 patch-equal to the round-1 GO commit.

## Findings
- Blocker: none. Major: none. Minor: none.
- I-1 (Info, wording) RS:64 "anywhere under the Body outside a name": NZ:130 also refuses xmlns in a processing instruction's TARGET, which XML grammar calls a name. NZ's own summary (NZ:87-88) defines the unread names as element, attribute and prefix names only, so the message matches the module's own usage; a PI target holding xmlns is the rarest case. Records only.
- I-2 (Info) K15 makes only the malformed case; the other eight rows pin words, not the branch that reaches them (SC:439-440 says so for the time-out). Sufficient: RS:64 is the one throw site for every false (section 1), and K09 (SC:294) already pins the DTD and Body-less shapes false.
- I-3 (Info) "malformed XML" also stands for the other XmlException sources (bad encoding, undeclared prefix): loose but true.
- I-4 (Info, outside the list, pre-existing) NZ:44 MaxCharactersFromEntities = 0 means no limit, harmless under NZ:42 Prohibit (the drafter's Q4, R454 records).
- I-5 (Info) The seat's NOT RUN: repo_rules R5 hash half (no supplied-source folder in a clone).

## PR BODY
OXPd 1.x Action and Security: a live cancellation at the seam's verify or bind is pinned; the signer's refusal names each case; limits written down

What changed (cells and comments only; no route wiring; no behaviour change but one exception message):
- Action: new cell F06 (rows verify, bind): a cancellation of no token from the signature seam's verify or bind, while the request's token is live, is the 500 Receiver fault, unsigned, nothing thrown, the handler never asked.
- Action: cell P05 now counts the other thread's renames and the operations made and checked, and asserts both above 0, so its race is shown to have run.
- Action: the seam's TryVerify contract says a malformed signature header answers false (the 401 refusal), never a throw; the README's Limits name the rule that a handler does not change its payload element on another thread while Operation copies it (it fails closed as the 500 Receiver fault); one comment above the reply write's catch says why no cancellation rises there.
- Security: the signer's ArgumentException message names each of the nine cases the normaliser refuses: malformed XML, a DTD, more characters than the size cap, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, the text xmlns in an Envelope attribute value, in a Body attribute value or anywhere under the Body outside a name, and a normalising pattern that ran past its time bound. The summary of Sign points to the message. New cell K15 (nine rows) pins the words of each case in the message. K13's summary says its one-second bound is machine-dependent for the mutant that drops the linear-time option.

Commits: the Action and Security change, and a follow-up that widens the signer's message to every refusal of the normaliser and adds K15.

Cells: Agents.Tests 370 -> 381 (+11: F06's two rows, K15's nine rows); P05 strengthened.

Mutants (measured by the lane, relayed; each applied, run, undone):
- seam catch without its live-token half: F06 verify and bind red only.
- P05 flipper idle (loop body emptied): P05 red only. Renames removed with the counter kept: green, an equivalent for this witness.
- reply-write catch back to the three old types: P03 red only.
- reply-write catch with no filter: no red; an equivalent mutant (the write takes no token and runs no handler code).
- normaliser patterns without NonBacktracking: K13 attribute row red at 1801 ms (whole run) and 1306 ms (K13 only); text row green.
- K15 against the old message: the six rows of the newly named cases red, the three already named green. Six one-clause cuts of the new message (DTD, size cap, Envelope attribute, Body attribute, under the Body, time bound): each reds only its own row.

Hosted (relayed, on the current main): linux and windows total 6272 each, failed 0, skipped 4 / 21, 0 warnings, guards clean (48 / 49 files); rules ran 166, floor 166, rules clean (1217 files); secret-scan clean. Check-runs linux, windows, rules, secret-scan: success.

NOT RUN: repo_rules R5 hash half (no supplied-source folder); no device, tenant or Azure run; every cell runs against fakes; K15 makes only the malformed case (the other rows pin the words of one fixed message).

Records: BACKLOG 491 met (the message now covers every case the normaliser refuses, pinned by K15); 492, 493, 494, 495 met; 461 point 3 noted with this run's times (points 1 and 2 already on main); 490 breadth pinned by P03, its cancellation half an equivalent mutant (no cell possible).

VERDICT B3024: GO
