ADDENDUM-2 to the QA-LAUNCH-2 check brief (from Friday, 2026-12-08, morning). THIS IS NOT A RELEASE FOR CELL (R): it does not state that the owner is at the Mac, and no launch is to be made on it. It ends cell (R) for this check.

What happened, by Friday's own reads: your harness process (`r_launch`, pid 57987) ended at about 07:10 (its log and `Q/L/result.json` were both last written at 07:10:27); its log `Q/logs/r_launch.log` ends `test result: ok. 1 passed … finished in 21600.45s`; no process matching `plugin-dir` exists; the owner had not answered that he is at the Mac. Check each of these yourself before you write of them.

RULED (Friday; this replaces the brief's RULED 2 and section 4 cell (R) from R3 onward, and nothing else):
1. The one real launch is NOT made in this check. Do not set R1 up again, do not write `LAUNCH NOW`, do not call the lane's start with the production opener. The brief's bounds stand: the harness once per row, no retry.
2. Record what was done of (R): R1 and R2 as you made them, the wait, the harness's own end, and that the daemon it started is gone (confirm with `pgrep`; if it is still there, end it as the brief's section 3 says and say so). Take R2's hashes once more now as R7 and lay them against R2 (the same hashes, sizes, names and pids only).
3. In the verdict, cell (R) reads NOT RUN, with this file named, and "the one real launch" goes under **What was NOT checked**. N15 is not graded: no launch was made. A difference between R7 and R2, including new or missing `claude` pids, is recorded as a Note, not as a NO GO reason. This is not a finding against the lane; list it under findings against the coordinator if you judge the wait was ruled badly.
4. Whatever your verdict, the lane does not land before one real launch has been observed in a later check at the head that lands, made only after the owner was told on the board that day and is at the Mac. Say this in the BLUF in one line.
5. The 20-minute update rule is back in force from now. Finish the verdict as the brief's sections 6, 7 and 8 rule ("When done" included), and end your STATUS with `VERDICT WRITTEN: ` and the verdict's first line.

Acknowledge with ONE STATUS entry (this file's name, the output of `date`, "read; (R) not run; writing the verdict"), last line `IN PROGRESS: writing the verdict`. Nothing else is ruled here.
