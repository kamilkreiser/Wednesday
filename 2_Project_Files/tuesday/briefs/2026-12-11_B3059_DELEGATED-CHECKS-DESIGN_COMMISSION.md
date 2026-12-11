# COMMISSION B3059 (Tuesday s553, Fri 2026-12-11): DESIGN of delegated checks for the coordinator seats. Write only your output files.

## Why (Kam, live board, verbatim)
- 17:01:41: "You keep holding back.  I know its not the GPU, and its not credits.  Why so few agents during the build process?"
- 17:04:45: "how can you delegate some of the checks?  I still value / need you to coordinate and check things.  but surely some checks can be outsourced and you set rules, gates and processes and only check its adherence.  If you agree, map this out, build it and then send it to wednesday and Friday to adopt"
Tuesday agreed (board bf-ac58f948064a). Measured at 17:02: 0 build seats live, load1 2.70 of 24; the coordinator's serial kit stamp is the bottleneck.

## Read whole
- `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md` (the 16-item stamp checklist: what Tuesday does by hand today).
- `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/_rules_card_tuesday.md` sections checks-that-can-fail, qa-gate-and-merge, enforcement-in-the-path, autonomy-grants-and-signature-classes.
- Tools that exist: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/` (stamp_brief.py, stamp_check.py, stamp_paths_check.py, pr_checks_wait.sh, main_checks_wait.sh, launch_when_cool.sh, status_watch.sh: read each header) and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
- Two worked examples from today: stamp of kit `2026-12-11_B3050A_SEAT-X466_*` (see `0_Brain/daily_tuesday/2026-12-11.md` lines about 15:43-16:45: two STOPs traced to stamp faults the census would have caught) and the X466 landing (DELTA 2585 item 1 in `0_Brain/tasks/NEXT-PICKUP-TUESDAY.md`, line 80 area; read only lines 80-83).

## Produce
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md`, last line `DESIGN B3059: DONE`:
1. Inventory every check Tuesday runs per kit and per landing (stamp checklist items, census by program, BASE blob equality, owned-path disjointness between live lanes, predicted-red measurement, READY verification at GitHub, pre-merge table/alerts/mergeable/main re-read, post-merge main checks + hosted). For each: MECHANICAL (a script decides), DELEGABLE (an agent with written rules decides, leaves a receipt), or COORDINATOR-ONLY (rulings, authority, signature classes, anything Kam-facing). Justify each COORDINATOR-ONLY.
2. The design: a CHECKER seat role (its brief template, its inputs, the receipt format with every instrument named, its STOP conditions), how it runs in parallel with drafters and builders, and what the coordinator still does: ADHERENCE AUDIT (sample rate, always-audited classes such as security surfaces and anything merged to main, how a failed audit escalates and what it costs the checker's lane).
3. What to BUILD: scripts that turn MECHANICAL checks into one command with a PASS/FAIL receipt (name each, inputs, outputs, its red-proof), and the checker brief template file. Keep the merge itself and every signature class with the coordinator.
4. Rollout: pilot on Tuesday's OXPd lanes first (this weekend), the measure of success (build seats live, kit-to-launch time, audit failure rate), then the hand-off note for the Wednesday and Friday seats: client-neutral, no Datasec names, code or findings (cross-seat mail is coordination only).
5. A 6-line BLUF a non-developer can read, for Kam.
Also write `..._B3059_BLUF-FOR-KAM.md` (the BLUF alone).

## Rules
Model Opus. Read only outside your two output files. Never open `4_Credentials/` or `3_Access_Keys/`. Never `cd`. Never type a clock (print `date`). No board, mail, GitHub or Jira writes. Reply to Tuesday in under 60 words.
