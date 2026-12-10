STARTABLE: YES for R451 after the stamp. `stamp_check.py` rc 0: 6 of 6 claims measured, 0 TODO. Read list 30400 B by its count: the kit 10179 B, plus `<project>/CLAUDE.md` 12166 B, plus the R450 STATUS 8055 B. That is under the 60 KB cap.

# B2993 DRAFTER REPORT: kit R451 (records), Datasec / OXPd_2

Drafter B2993, Thu 2026-12-10. Clocks by `date`:
- 20:28:06 first read
- 20:28:22 board read
- 20:28:53 ls-remote
- 20:32:10 PR 289 re-GET after your addendum
- 20:33:08 sidecar measurements
- 20:33:23 final stamp_check

Writes: the kit `2026-12-10_B2993A_SEAT-R451_oxpd-records-look-approved-x434-fix-ruling.md` (10179 B), its `.measured` file (6 lines, rc 0) and this report. Scratch: `/private/tmp/claude-501/s/003450226067/scratchpad/b2993/`. Nothing was written under `!CODING`.

## BLUF
- **C-386** quotes Kam's 20:16:41 row whole (239 B, ASCII, double spaces kept). Python checked it byte-equal to the `kam_msgs.sh` read.
  - The coordinator's reading in C-386 says this closes the wait recorded in C-384 and in item 484. The printer test and the lab redeploy stay owed.
  - After your addendum, I removed "the landing" from the frozen text, so it no longer depends on PR state.
- **C-387** records the terminal ruling "as recorded by the coordinator from the terminal".
  - The records scanner (`r449_records.py:27`, `[XRT][0-9]{3}`) refuses "X434". So the default quote is "yes, do the fix round before landing", with a sentence saying the seat name is left out (Q-3).
  - The reading names the three fix points (B m1, A Minor 1, B I4) and says 461 and 477-481 stay open until the combined PR lands.
- **BACKLOG item 484 stays open, with an Evidence line.** R450 opened it for the approval wait. The look is approved (C-386). The line says "landed on main <sha>" only from the seat's own Step 1 GET. Still owed: the printer test, the lab redeploy, MN04's summary and the Large compose render. Whether the 10 strings are covered is Q-2.
- **New items 488 to 491:**
  - 488: the rail links apps that are switched off for the session (X432 A M1).
  - 489: PB01 does not fit-check the launcher or the rail (X432 B Minor 2).
  - 490: the widened write catch is pinned only in part, and two mutants survive (X434 A Info 1).
  - 491: the signer's message covers malformed XML and a non-Envelope root only loosely (X434 A Info 4).
  - Each quoted span was found once in its verdict by Python, and all are FORBID-clean.
- **Not filed again:** 485 (the 64 px strip). **Not filed:** A Minor 1, B m1 and B I4, because X436 fixes them.
- **Tick nothing.**

## Facts re-measured
- **PR 289** is MERGED: state closed, merged true, 2026-12-10T09:31:41Z, merge 3a52f970d0bbe6315aac50847598fd912cd51de0, head 98575609.
  - Measured by GET at 20:32:10. At 20:28:54 it was still open.
  - ls-remote shows main at 3a52f970, and the Action branch still at d5a69f97.
  - The kit does not refuse if main or the Action branch moves. The seat records it, and the items cite commit d5a69f97.
- **Records:**
  - CLARIFICATIONS `752210bc8dbadedf`, 4424 lines, top C-385.
  - BACKLOG `61e1b456f1127353`, 3882 lines, top 487. Both are R450's after-hashes.
  - Next free numbers are C-386 and 488 (0 hits each; controls 1 each). BACKLOG.md is at the project root.
- **R450 READY** is `C-384 C-385 | items 484 to 487 | ticked 424 457 458 | jira none`, matching your handover.
- **Duplicate greps** (`-o -i -F`, CLAR/BACKLOG) found nothing for each of: `screen designs are approved`, `go ahead with the build`, `d5a69f97`, `rl-x`, `launcher fit`, `mAnyCatch`, `TryNormalise`, `IsDeviceClient`. Controls: `restyle` 17/30, `C-38` 7.
- **PanelShell.cs** at 98575609 is 140 lines: `Rail(` is at :61 and its loop at :66. **There is no line 403**, so the handover's `:403` belongs to another file (PanelStyle.cs:399-401 holds the rail's doc comment). The kit cites 61-79.
- **PlaybookStyleTests.cs:** `GeometryFindings` is at :342 and its skip is at :369.
- **Panes** at 20:28: %0 Tuesday, %1519 and %1520 (shells). No b2993a/r451 lane or name exists.

## D-decisions
- **D1:** the verdicts are proved by substring and are not on the read list. Phrasing that named them as read whole made stamp_check count 60420 B, which was over the cap. I reworded it.
- **D2:** the kit's Step 5 freezes only the item spans. The item prose is left to the seat, as R450's D4.
- **D3:** there is no launch line. Use `BRIEF_SEAT_LEVEL=opus` (C-56).

## Questions for Tuesday (defaults)
- **Q-1** Jira: (a) none.
- **Q-2** Are 484's 10 launcher strings approved by C-386? (a) No, still owed.
- **Q-3** C-387 span: (a) leave out the trailing "X434" (the scanner would refuse it). S1 must restate the span as you recorded it. Your handover file has "yes, do the fix round before landing X434" (2 hits in NEXT-PICKUP-TUESDAY.md).
- **Q-4** history.md: (a) none.
- **Q-5** (report only) Item 485 could gain evidence from X432 B Minor 1, which rendered the strip in headless Chrome. The default is untouched.

## UNMEASURED
- Jira was not queried. I did not open the credentials.
- The terminal ruling is RELAYED (from the handover and the commission).
- X436's real paths: I did not read its commission.

## Outside the fences
None crossed. Read-only git (`ls-remote`) and `gh api -X GET` only. Hooks refused one `=====` separator before it ran.

DRAFTER B2993: DONE
