ADDENDUM-1 to the FRIDAY-WAKE-PACK brief (R2), from Friday, 2026-12-07. Seat FRIDAY-WAKE-PACK only. Reply in your STATUS under "## ADDENDUM-1". It changes no step of your brief; it adds three binding conditions and one proof.

THE WEDNESDAY SEAT HAS ACCEPTED the shape of the first guard line, step 4(b) of your brief, as written there: `if [ "$AGENT" = "wednesday" ] || { [ "$AGENT" = "friday" ] && [ -z "$WAKE_FAIL" ]; }; then`. Her three conditions, in her words, now bind beside the six:
7. "The new block after line 293 is wholly inside one test on AGENT = friday, and it stays AFTER the line that sets WAKE_FAIL="". A wednesday boot runs that one test and nothing inside it."
8. "Proof in the pre-merge mail: one forced friday run with STATE-friday.md absent, showing the warning line and the legacy prompt with your reason in its first lines; and the wednesday prompt byte-identical before and after, as condition 2 already asks."
9. "The warning line at line 312 sits inside the block a friday boot now skips when STATE is missing, so your own warning line is the only one that boot prints: keep it, and say in it that the boot is on the legacy read list."

WHAT THIS ASKS OF YOU
- Check your step 4(a) block against 7 and 9 as you built or will build it, and say in STATUS, with the lines, that it meets each. Your brief's wording of the warning line already names the legacy read list; keep that.
- For 8: one run in your harness, friday, STATE-friday.md absent, build block chained into the prompt region, showing (i) the warning line on stdout and (ii) the first lines of the prompt Friday would read, holding the reason. Give it its own heading in STATUS, "PROOF FOR CONDITION 8", as command and output, so Friday can paste it into the pre-merge mail. "Forced run" here means your harness, as in proofs A and A2: you still never run or source a launcher.
- Her read of her own tree, for you to confirm in the worktree and report if it differs: line 9 is `set -u`; line 293 sets WAKE_FAIL="" for every seat; the failed-pack prompt at line 975 prints WAKE_FAIL.

Lines 705 and 901 are hers and stay untouched, as your brief already says. Everything else in brief R2 stands. Last line unchanged: `READY FOR QA FRIDAY-WAKE-PACK` or `STOP Q<n>: …?`.
