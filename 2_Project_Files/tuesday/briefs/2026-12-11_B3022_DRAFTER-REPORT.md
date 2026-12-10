STARTABLE: YES after the stamp (kit B3022A, seat X451). This is the X446 fix round on 1a561f2f. The seat rebases onto main 3eba0c4c and pushes with a lease. It makes ONE commit touching RS and SC:
- The signer's refusal message names all 9 normaliser refusal cases.
- New cell K15 has 9 rows (+9).
- Six one-clause mutants are given.
- There is no behaviour change.

# B3022 DRAFTER REPORT: OXPd_2 X451, the X446 fix round

Drafter B3022 (claude-opus-5-5), Fri 2026-12-11. `date` reads: 01:29:20 (start), 01:29:36, 01:32:52, 01:36:49, 01:37:07 and 01:37:31 AEDT. The kit did not exist at start (`ls`).

## Files written
- **Kit** `2026-12-11_B3022A_SEAT-X451_oxpd-x446-signer-message-fix-round.md`:
  - 10193 B, ASCII only (non-ASCII lines: 0).
  - Stamp slots S1-S7 are `____` in the template's labels. The last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Its `.measured`**: 15 of 15 claims measured.
  - `stamp_check.py <kit>` gives rc 0 in launch mode.
  - It also gives rc 0 in stamp mode, with `STAMP_CHECK_REPO` set to a clean scratch checkout at 1a561f2f. Its upper bound there is 68529 B (cap 153600).
- **This report.**

Scratch folder: `/private/tmp/claude-501/s/694832471137/scratchpad/b3022/`. It holds:
- `clone/`: the clean checkout at 1a561f2f.
- `rt1/`, `rt2/`: the round-trip checkouts.
- `texts/`: the frozen texts.
- `tools/gen.py`, `rt.py`, `mut2.py`.

## Re-measured base (gh api -X GET under OXPd_2's GH_CONFIG_DIR, 01:29:36)
- **Branch** `b3012a/x446-oxpd1-action-security-cells-2` = **1a561f2fe3712aa29e9d01458d3a25aa9d5ef016**. `matching-refs/heads/b3012a` returns exactly 1 ref, this one.
- **main** = **3eba0c4c7dbc17771b6566f575e94d888d457dd9**.
  - Compare 6ca09c66...3eba0c4c: ahead 1, behind 0, 4 paths, all `modified`: ci.yml, README.md, build/release_guard.py, build/tests/test_release_guard.py. None is an owned path.
  - At 3eba0c4c, RS a791f8d41f and SC 2ef51a055c are still the pre-X446 blobs, and NZ is b9a86f064f. So the rebase of X446's commit is clean. This is DERIVED from the contents API; this scratch does not contain 3eba0c4c.
  - ci.yml at 3eba0c4c has `FLOOR=166` (line 253).
- Open PRs: 0. `<project>/.tools/b3022a-x451` is absent. Briefs hold 0 `x451` names (control: x446 gives 2).
- **Main's push run** for 3eba0c4c is 48567814073 (`ci`). It was still `in_progress` at 01:29, so I have no hosted numbers. **Tuesday fills S2**: T, skipped, unit/floor (166 expected), guards, rules. The kit's `--total` is T + 11 (X446's +2 and K15's +9).
- Blobs at 1a561f2f: RS dda681b645, SC 38b15bb3e2, NZ b9a86f064f (78, 493 and 171 lines).

## Step 1: every refusal NZ can make (read at 1a561f2f)
`NZ` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`. Each refusal exit of `TryNormalise`, by program:

| NZ line | Refusal | Named by the OLD message? |
|---|---|---|
| 57-60 | `root is null`, or not LocalName Envelope in SOAP 1.2/1.1. The null half cannot happen after a successful `Load`, which throws "Root element is missing" (DERIVED). | yes |
| 63-66 | `bodies.Count != 1` | yes |
| 69-71 | `Holds(root)`: an Envelope attribute value holds xmlns | **no: case (a)** |
| 69-71 | `Holds(bodies[0])`: a Body attribute value holds xmlns | loosely, under "a Body this module refuses" |
| 69-71 | `HoldsXmlnsOutsideNames(bodies[0])`: xmlns in any text, CDATA, comment, PI or attribute value under the Body | loosely, under "a Body this module refuses" |
| 77-80 | `XmlException`: malformed XML | yes |
| 77-80 | `XmlException`: a DTD (`NZ:42` `DtdProcessing.Prohibit`) | **no: beyond (a) and (b)** |
| 77-80 | `XmlException`: over the size cap (`NZ:45` `MaxCharactersInDocument = MaxCharacters`, 65536) | **no: beyond (a) and (b)**, Reader A I-2 |
| 77-80 | `RegexMatchTimeoutException` (`NZ:18-26`, the 2 s bound on all four patterns) | **no: case (b)** |

**Beyond (a) and (b), added and said here: the DTD and the size cap.**
- Neither is malformed XML: a DTD is well-formed but refused by the settings, and the cap is a limit.
- The new message also names the two Body xmlns cases plainly, in place of the old loose clause "a Body this module refuses as it refuses a request's" (kit Q1).

That gives 9 cases.

## Frozen texts (in the kit, round-tripped)
- **OLD2/NEW2 (RS:64)**
  - OLD: `"the reply does not normalise: malformed XML, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, or a Body this module refuses as it refuses a request's"`.
  - NEW: `"the reply does not normalise: malformed XML, a DTD, more characters than the size cap, a root that is not a SOAP 1.1 or 1.2 Envelope, not one SOAP Body, the text xmlns in an Envelope attribute value, in a Body attribute value or anywhere under the Body outside a name, or a normalising pattern that ran past its time bound"`.
  - Both use `nameof(replyEnvelope)`.
- **OLD1/NEW1 (RS:57-58, the Sign summary)**: the case list is replaced by "its message names each case the normaliser refuses". This stops two lists drifting apart. It is a comment-only edit in the same file. See Q2.
- **OLD3/NEW3 (SC:11)**: `K01 to K14` becomes `K01 to K15`.
- **CELLS**: K15 is a Theory with 9 rows, one per case's words, inserted after SC:436 (the end of K14).
  - It signs `<s:Envelope` with a real `Oxpd1ResponseSigner`.
  - It runs `Assert.Throws<ArgumentException>("replyEnvelope", ...)`, then `Assert.Contains(words, refused.Message, StringComparison.Ordinal)`.
  - By program, each row's words occur exactly once in NEW2.
- **MESSAGE**: 12 lines, 628 B, sha256 `52a195dc2c1417b55c505ba8df5b5e5c1a401354f8b4df72eff8e8221f669534`, with the Co-Authored-By trailer.
  - The subject says "names each case the normaliser refuses; one cell pins it".
  - The body says "This closes the message half of BACKLOG item 491". This follows repo precedent: earlier commits say "BACKLOG item 424" and "BACKLOG item 245".
  - It does not repeat X446's "names every refusal" claim as an unproven statement: K15 pins each case.
- **Round trip**: `rt.py` parsed the kit's own fenced blocks and applied them to fresh checkouts at 1a561f2f, twice (draft and final kit).
  - Blobs: RS `6e7b2721a517c7623550ae6dc4f6ad0dda173962` (78 lines), SC `299187c5a85811d699ad9d541024db92f6877f5b` (519 lines).
  - numstat: RS +3 -3, SC +27 -1. That is 30 added lines.
  - The MESSAGE block is byte-equal to the tested file (`cmp`).

## Step 2: cell, census, mutants
- **Census (ledger s539)**: I ran `git grep -i` over the WHOLE `tests/` tree for the message's words. The patterns were `does not normalise|size cap|time bound|Envelope attribute value|refuses as it refuses`.
  - There were 2 hits, both unrelated comments: `Server.Tests/HostRig.cs:294` and `Sessions.Tests/TestClock.cs:6`, which say "time bound".
  - The signer is used in tests only at SC:264 (K08) and SC:310 (K09). K09 at SC:318 asserts the type only.
  - The action fakes sign by their own fake (`ActionFakes.cs:105`).
  - **So no existing cell asserts the text, and no third owned path is needed.** The expected reds below are the full list, not a PREDICTED-MINIMUM.
- **Red-first** (Rule 1 alone, against OLD2): 6 rows red and 3 green ("malformed XML", "a root that ...", "not one SOAP Body"). I checked this by substring logic on the frozen texts.
- **Mutants**: each deletes one substring of NEW2 (count 1 for each, by `mut2.py`), and each leaves only its own row missing:
  - mDtd ` a DTD,`
  - mCap ` more characters than the size cap,`
  - mEnvAttr ` an Envelope attribute value, in`
  - mBodyAttr ` in a Body attribute value or`
  - mUnder ` or anywhere under the Body outside a name,`
  - mTimeout `, or a normalising pattern that ran past its time bound`
- **What is measured and what is not**:
  - MEASURED: the substring logic.
  - PREDICTED: that the code compiles and that xUnit gives these red/green results. No build was run, as the commission requires.
  - The `Assert.Throws<T>(string paramName, Func<object?>)` and `Assert.Contains(string, string, StringComparison)` overloads are from xunit.v3 4.0.3 (Directory.Packages.props) and were not compiled. A compile fault traced to the kit text is STOP q under the kit's Rules.
- **Totals**: Agents.Tests 372 (X446 STATUS, Step 3) -> 381. Whole run: T + 11.

## Words and seat-id checks (as commissioned)
- `words.py` (`<src>` copy, sha16 1863886bb7e2a421) on MESSAGE and the 30 added lines: `WORDS: clean (2 files)`, rc 0. Every class is 0 and there are 0 bytes outside ASCII.
- On the subject, NEW1, NEW2, NEW3 and CELLS (5 files): `WORDS: clean (5 files)`, rc 0.
- `--control`: `CONTROL FIRED: 13 of 13`, harmless line 0.
- Seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])`: 0 in MESSAGE, added lines, NEW2 and CELLS. Control `x _X451_ y` gives 1.

## Read list (`wc -c`)
- Seat: kit 10193 + `<project>/CLAUDE.md` 12166 + awk ranges at 1a561f2f (RS 55-68 906, NZ 15-82 3054, SC 1-16/284-321/424-437 3591) = **29910 B**, under 60 KB.
- Mine: the commission 5267 B, plus the template set and verdicts (74459 B by `wc -c`), RS and NZ whole, and SC in parts.

## Questions for Tuesday (each with a default)
- **Q1 (in kit)**: the old clause "a Body this module refuses as it refuses a request's". Default **(a) replace it** with the two named Body xmlns cases. (b) keep it as well.
- **Q2**: the Sign summary (RS:57-58) now points to the message instead of repeating the list. X446's Rule 4 had it name the same cases. Default **(a) point to the message** (one list, no drift). (b) a full list in the summary as well, which makes the kit about 0.3 KB longer.
- **Q3**: DTD and size cap are added beyond (a) and (b). Default **(a) yes**: both are refusals the old text did not name. (b) leave them inside "malformed XML".
- **Q4 (records note only, R454)**: `NZ:44` `MaxCharactersFromEntities = 0` means "no limit" in .NET, not "none". It does no harm, because `NZ:42` Prohibit stops any entity declaration. Not this round.
- **Q5**: S2 hosted numbers come from main 3eba0c4c's push run 48567814073, which was in progress at drafting. Tuesday reads them at the stamp.

## UNMEASURED / RELAYED
- No compile and no test run, as the commission requires: all reds and the 381 total are PREDICTED.
- The rebase cleanliness is DERIVED from contents-API blob equality.
- Verdict quotes are RELAYED from B3021 A and B.

## Outside the fences
- None crossed. Git write verbs (clone, checkout) ran only in my scratchpad clones.
- The X446 lane clone was used as a clone source only.
- GitHub: `gh api -X GET` only. No `4_Credentials` or `3_Access_Keys` file was opened. No build.
- Hooks refused two commands before they ran, so nothing executed:
  - a scratch-clone `checkout` through `$S`, read as outside the scratchpad and re-issued with a literal path;
  - an advisory on reading a pipeline's `$?`, re-run unpiped.
- One `stamp_check.py --init <kit>` call had its arguments in the wrong order and failed with rc 1, writing nothing. It was re-run correctly.

DRAFTER B3022: DONE
