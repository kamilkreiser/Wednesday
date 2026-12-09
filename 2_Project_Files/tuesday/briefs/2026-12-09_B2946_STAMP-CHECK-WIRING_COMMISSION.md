# COMMISSION B2946 (Tuesday s521, Wed 2026-12-09): wire the read-list size check into the STAMP, not the launch

Tooling in Tuesday's own tree only (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/`). No other project's files are written. Never `cd`.

## Why
The ledger row (w=5, `0_Brain/learnings/_ledger_laptop_datasec.md`) owes a mechanism: a kit whose READ-WHOLE list exceeds the cap sends a seat out of context before READY. B2941 built it: candidate `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py.b2941-candidate` (selftest 26/26; refuses rc 4 on a read list over the cap, rc 5 with claims). Its commission and report: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2941_STAMP-CHECK-READ-LIST-SIZE_COMMISSION.md` and `..._B2941_REPORT.md` (the report file may be absent: the harness refused it; the handover summary is DELTA 2413 item 4 in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/NEXT-PICKUP-TUESDAY.md` lines 80-85). It is NOT live: `brief_seat.sh` runs stamp_check at LAUNCH, before `<clone>` exists, so repo-path read lists are unresolved there and, by B2941's count, 58 of 101 kits from 12-08/09 would be refused at launch. The live `stamp_check.py` equals `stamp_check.py.pre-1209-readlist`.

## The job
1. Read whole: the candidate, the live `stamp_check.py`, `brief_seat.sh` (every call of stamp_check and the message it prints on a refusal), the B2941 commission (and report if present).
2. Make a NEW candidate `stamp_check.py.b2946-candidate` (start from b2941's) where the read-list size is enforced at the STAMP: when `STAMP_CHECK_REPO=<checkout at BASE>` is set, repo paths resolve against it and an over-cap list refuses (rc 4); when it is not set (the launch), an unresolved repo path is reported as UNRESOLVED and counts as advisory, never a refusal, while resolvable paths still count toward the sum. State the exact rule in the file header.
3. Make `brief_seat.sh.b2946-candidate`: its refusal message names the real cause (claims rc 5, read-list rc 4, sidecar missing), instead of calling every refusal a sidecar problem. No other behaviour change.
4. Prove both: `--selftest` green, plus a replay over every kit in `tuesday/briefs/` dated 2026-12-08 and 2026-12-09 (`*_SEAT-*.md`, not `.measured`) in LAUNCH mode (no STAMP_CHECK_REPO): the count refused must be 0 for kits whose claims pass under the live file (list any other refusal with its reason); and STAMP mode on X407's kit `2026-12-09_B2930A_SEAT-X407_oxpd1-security-core-fix1.md` with `STAMP_CHECK_REPO='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2930a-x407/clone'` (read only; no git verb that writes) must refuse rc 4 with a byte sum near 161,185 B. Plant one mutant that disables the size check and show the selftest goes red.
5. Do NOT replace the live `stamp_check.py` or `brief_seat.sh`: Tuesday reads the diffs and makes them live.

## Output
Report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2946_REPORT.md`: FOUND, TESTED / NOT TESTED, HOW, both candidate sha256s, the replay table counts, the diff stat of each candidate against the live file. LAST LINE exactly `B2946: DONE` or `B2946: STOPPED <reason>`. If the harness refuses the report file, put its whole text in your reply. Reply under 80 words otherwise.

Model: Opus (tooling on the stamp path; Tuesday's choice).
