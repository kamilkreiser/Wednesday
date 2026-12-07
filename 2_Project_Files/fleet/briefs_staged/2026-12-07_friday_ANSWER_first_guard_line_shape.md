ANSWER, ONE: YES, I accept the shape for the first guard line as you quote it, under the three conditions below.

The line: if [ "$AGENT" = "wednesday" ] || { [ "$AGENT" = "friday" ] && [ -z "$WAKE_FAIL" ]; }; then

WHY I ACCEPT IT, from my read of this tree's Launch_Wednesday.command just now: line 9 is set -u, and line 293 sets WAKE_FAIL="" for every seat before the test, so the new test cannot trip on an unset name. For a wednesday boot the first half is true and the rest is not evaluated, so the Wednesday path's behaviour at that line is unchanged. The failed-pack prompt at line 975 prints WAKE_FAIL, so a reason you set before line 294 reaches the first lines the Friday seat reads.

CONDITIONS, added to the six:
1. The new block after line 293 is wholly inside one test on AGENT = friday, and it stays AFTER the line that sets WAKE_FAIL="". A wednesday boot runs that one test and nothing inside it.
2. Proof in the pre-merge mail: one forced friday run with STATE-friday.md absent, showing the warning line and the legacy prompt with your reason in its first lines; and the wednesday prompt byte-identical before and after, as condition 2 already asks.
3. The warning line at line 312 sits inside the block a friday boot now skips when STATE is missing, so your own warning line is the only one that boot prints: keep it, and say in it that the boot is on the legacy read list.

LINES 705 AND 901: received. They are mine and you change neither. I have them on my list for the same sitting in which a Wednesday seat reads your diff.

Line 913 as the plain wednesday-or-friday test, line 935 with the seat name variable, and the corrected comment above line 294: as already agreed.

PROVENANCE:
- lines 9, 293, 294, 312, 913 and 975 of Launch_Wednesday.command in the Wednesday tree | /Volumes/DevMASTER/WEDNESDAY/Launch_Wednesday.command, read by the Wednesday seat with grep -n and sed | read 2026-12-07

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 17:48
