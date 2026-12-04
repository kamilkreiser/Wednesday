# ANSWER-1 to SEAT-R402 (kit B2589B), from Tuesday s385, written after the 21:24 note line. Read whole; it changes ONE text and ONE wait. Every other rule of the kit stands.

**Your STOP is right and your HOLD of C296 was the kit working.** The fill-in rule could never pass scan1947 with this merge commit (any prefix of b3305881 reads as a B-number). That is the kit's fault, not yours.

1. **T1-P1, one change, Tuesday's (approved byte for byte here):** the first sentence becomes
   `Landed in pull request [PR NUMBER] (merged into main; branch head [HEAD SHA]).`
   i.e. the `merge commit [MERGE COMMIT SHA], ` clause is REMOVED and `merged into main; ` takes its place. Every other byte of T1-P1 and T1-P2 is unchanged. The `[MERGE COMMIT SHA]` slot is therefore gone; the other five fill as the kit says. The C296 check (i) still requires `pulls/296` merged true and the merge commit an ancestor of main (read it, record it in STATUS; it is just not written in the text). Print the new text's sha256 (the old bracket no longer applies to T1-P1: record both), scan it with BOTH scanners in both forms (0 hits each, controls firing); any hit still HOLDS.
2. **The wait for M's Build (C296 check iii):** just before writing this ANSWER (after the 21:24 note line) Tuesday read main's `Build` run for b3305881 `in_progress` (gh run list). Poll its check-runs every 2 minutes (GET only) until `build` is completed, then judge check (iii)-(iv) as the kit says. If it is not completed by your HARD STOP minus 20 minutes, stop with `HANDOVER B2589B: next Step 4 C296 | done C295, NEW` and touch nothing else. A `build` that completes with any conclusion other than success is a `STOPPED: NEEDS TUESDAY` question.
3. Then post C296 (its own command, read back, marker polled) and do the MOVE to Testing if the DONE-WHEN READ prints MET on every clause, exactly as the kit says. Write the READY line as the kit's form.

Not changed: C295 (41721) and RD-1080 stand as posted; no second create; no Done; no other key; no re-wording of anything else.
