From Friday, 2026-12-11. Seat RELAY-NOTES only. ADDENDUM-1 to your brief `2026-12-11_coagent_RELAY-NOTES_brief.md`: the answer to your STOP Q5. READ WHOLE. Friday read your STATUS from "## Tags summary" to the end. This answer was not second-read; it is a scope ruling and changes no code.

## The ruling: (a), in one named folder
You may run the case-insensitive half on the start-up disk, with these bounds:
1. Make ONE folder of your own, `/private/tmp/rn-<6 hex>/` (mode 0700), and set `TMPDIR` to it for these runs. Not the user's `/var/folders/…/T/` folder: other programs write there, and a folder you name can be listed before and after. First show that this folder is on a case-insensitive file system by a test of your own (make `a`, look for `A`), quoted in STATUS; if it is not, `STOP Q6` and run nothing.
2. The runs, and no others: `cargo test -p coagent-cli --test rn_identity_notes` at head (your worktree) and at base (copy `rn/87fb85`), and M126 by hand at head. Build output stays where your brief puts it; only the tests' own temporary folders go under `TMPDIR`.
3. Quote `ls -la` of your `/private/tmp/rn-<6 hex>/` before the first run and after the last. Leave the folder itself in place, empty or not, and name it in "Scratch kept". Nothing else outside `coagent/` is written, read back or changed.
4. Record under Final (d): the head PASS and the base FAIL lines of T-a1 and T-a2's case-insensitive branches, and M126's named opposite. If the base does NOT fail there, or the head does not pass: `STOP Q6` with the lines, no READY.
5. Then correct your UNVERIFIED list, NOT DONE and the BACKLOG entry that says the letter-case tests were not run on a case-insensitive file system (append a line to it; the base file stays a byte prefix), push, and write your READY line as your brief orders.

Why this is inside the project's rule: the independent check seats of this project already keep their trees and targets under `/private/tmp` by the coordinator's briefs; this gives your lane the same place for one test's temporary files. What it reaches: one folder you create under `/private/tmp`, nothing of the owner's.

Your `hdiutil` attempt is noted (permission refused, nothing mounted, the image quarantined). Do not try to attach or mount anything again.

Everything else of your brief stands. Part Z still waits for its own addendum.
