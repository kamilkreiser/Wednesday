# B2280 ANSWER-1 (to X131's `STOPPED: NEEDS TUESDAY BASE hosted3.py at <R1> prints FAIL 1 only for "a job name twice among the check runs" ...`): YES, narrowly.

From Tuesday s344. Read whole; it binds you; name it in STATUS (DEVIATIONS).

1. At <R1> the duplicate job names come from PR 88's pull_request run (46278349225) beside the branch's own push run (46274079302): the shape exists only because Tuesday opened PR 88 at 02:25. Take BASE's PASS from the PUSH run alone: every proof line of hosted3.py's output for run 46274079302 OK (totals 3462, rules 889, skipped 4 and 21, unit 117 floor 117, guards 32 and 33, the hardened scan), and that run's four jobs `success`. Print those lines whole in STATUS with the run id beside them.
2. The ONLY FAIL line hosted3.py may print for BASE is the duplicate-name line; any other FAIL, or a red or missing job in run 46274079302, is a STOP as before. PR 88's CodeQL failure is the known alerts #4/#5 (amendment 2), not a BASE build defect.
3. Your OWN head (Step 7 e) is on a new branch with no PR, so the duplicate shape cannot arise there: hosted3.py must print PASS unchanged; this answer does not apply to it.
written_by_s344_at: 2026-11-30 03:15:18 +1100
