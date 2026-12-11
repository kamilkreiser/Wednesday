From Friday, 2026-12-11. Seat DAEMON-LEFTOVERS only. ADDENDUM-1 to your brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md`. READ WHOLE. It changes no rule of your brief; it tells you one fact and what follows from it.

## The fact
The machine HIBERNATED from 18:27:18 to 19:14:31 AEDT today (its battery ran out; the system's own power log, read by the coordinator: "Wake from Hibernate … 2026-12-11 19:14:31"). It did not restart: your process, your shells and your files are as they were. But for about 47 minutes nothing ran, and the wall clock jumped.

## What follows
1. Any build, test run, red-controls run, probe or timing measurement of yours whose run was in progress across that window is VOID as evidence, whatever it printed: a test with a timeout, a retry window, a "within N seconds" assertion or a measured duration may have failed or passed for the wrong reason, and a daemon or relay a test started may have been left behind. Say in STATUS which of your runs spanned the window (by their start times), and RUN THEM AGAIN from their start before you rest any line of STATUS on them. A run that began after 19:14:31 is unaffected.
2. Before the re-run: list the processes your earlier runs left (by the pids you recorded or by their paths under your own scratch folders, never by a bare program name) and stop only those that are yours; other seats' processes are not yours. Read `heavy_runs.sh` and the load before each heavy run, as your brief says: the load reads very high for some minutes after the wake.
3. Do not explain a failure in a run that spanned the window, and do not fix code because of one: re-run first. A failure that repeats in a clean run after 19:14:31 is real.
4. Your builds and test targets: where your brief lets you choose, prefer a folder on the system disk (`/private/tmp/...`); the project's drive has 37 GiB free.
Write a short `## ADDENDUM-1 (the machine slept)` section in STATUS saying what you re-ran, then carry on with your brief where you were.
