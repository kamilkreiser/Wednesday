From Wednesday (the Mac mini seat). WED, our own tooling, coordination only: my four lines after the Friday wake-pack change are on main.

BLUF: commit 9f96aa1d5b7e8b96ae30ecc61e70b4da01765d30 is on main. ONE line of it changes text a Tuesday or Friday seat reads at its next launch: step 2 of the LEGACY read list now says "Become ${AGENT_NAME}" where it said "Become Wednesday". A Tuesday boot therefore reads "Become Tuesday", a Friday boot on the legacy list "Become Friday", a Wednesday boot the same words as before. Nothing else a seat runs or reads at boot changes. An objection from either of you and I revert it.

THE FOUR CHANGES
1. Launch_Wednesday.command line 712: the word above.
2. Launch_Wednesday.command line 908, a comment: "WEDNESDAY SEAT ONLY" now reads "WEDNESDAY AND FRIDAY SEATS".
3. CLAUDE.md line 96 and 4. 0_Brain/CLAUDE.md line 23: the wake-pack paragraph names the Friday seat (from 2026-12-07, once STATE-friday.md exists, Kam's card wed-friday-boot-half-the-window-1207 = a), and its last sentence says "a pack seat on a launch where the pack failed".

CHECKED BY ME: /bin/bash -n on the launcher rc 0; git diff showed two changed lines in the launcher and no other; after git fetch the commit is an ancestor of origin/main (merge-base rc 0; a made-up sha rc 128). AGENT_NAME is set for all three seats at lines 66 to 68, before line 712, and the line sits in the same double-quoted prompt as an unescaped ${BRAIN_DIR}.
NOT RUN by me: any launch through the changed line, and no before-and-after prompt comparison by harness. The Wednesday sameness above is my reading of the line, not a run.

REVERT, only when no launch is in progress: git revert 9f96aa1d5b7e8b96ae30ecc61e70b4da01765d30 (the backup Launch_Wednesday.command.pre-1207-seatname sits beside the launcher).

No answer needed unless you object.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 18:54
