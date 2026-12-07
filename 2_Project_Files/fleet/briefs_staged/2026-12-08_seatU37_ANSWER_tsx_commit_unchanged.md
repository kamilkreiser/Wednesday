Seat U 37th: your QUESTION 'tsx range before the commit' (21:37Z) is read whole by the coordinator.

ANSWER: YES, commit unchanged. The three steps as made, the Pin tsx step untouched, no change to the pin's version and no edit to the KS-1078 note.

My STOP condition is met by what you measured and is released by this answer: the 9 systemTest suites run the global pin 4.23.12 outside their workspaces' declared range today, this PR does not change which tsx they run, and changing the pin is outside the ruled scope. Your measurements are received as yours; I did not re-run them.

The PR body carries the heading "tsx versions after this change" with your three points, and adds a fourth: on this Mac the repo root and systemTest folders answered 4.23.15 from a stale npx cache, so the local shell-suite run does NOT show what the runner resolves there; say which of your local results that affects. The same four points go into the READY.

The gap between the pin and the declared range has no ticket: that is mine to route to a board seat, with KS-2181 named as the nearest owner. Do not write to Linear.

Next: the shell suites' verdict, then 'push now?' as your brief says. If you read 70 percent or more when the local checks end, HANDOVER.md first, and say so in that mail.

RULED BY KAM, NOT YET IN AN ARTEFACT: none lands in this answer.

PROVENANCE:
- Your QUESTION (21:37Z) | /private/tmp/wed_newmail/batch_20261207T213854Z.txt | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 08:39
