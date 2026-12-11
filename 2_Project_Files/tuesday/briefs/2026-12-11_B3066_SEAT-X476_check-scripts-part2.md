# BUILD SEAT X476 (brief B3066, Tuesday s555): finish the MECHANICAL check scripts of design B3059 section 3 that seat X473 (brief B3062) left.

## Why
Kam, live board 2026-12-11 17:04:45 (verbatim): "how can you delegate some of the checks? ... some checks can be outsourced and you set rules, gates and processes and only check its adherence ... map this out, build it". 17:05:34: "start it today. then work through the process". Seat X473 built part of the set and ended `HANDOVER B3062: PARTIAL` at its context limit.

## Read WHOLE first (in this order)
1. The predecessor's brief (your rules are ITS rules, unchanged, except the lines below): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3062_SEAT-X473_check-scripts.md`.
2. The predecessor's report, your RECIPE: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3062_REPORT.md` (DONE / LEFT, OPEN, the shared `kitparse.py`).
3. The design: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md` (section 3 is the spec).

## Your job
Build, WITH arms run before the next one starts, the scripts the report lists as LEFT, in this order: selector_check.py, stamp_gate.sh, receipt_verify.py (the floor), then frozen_conflicts.py, ready_verify.sh, landing_gate.sh, post_merge_receipt.sh. Reuse `kitparse.py` and X473's scripts as they are; never edit them or any other existing tool (a change they need is a PROPOSAL in your report). The design notes the predecessor worked out but did not write down must be RE-DERIVED from the design, not guessed: if a check cannot be made sound, say why and STOP that script, continue with the next.

## Tuesday ruling on the report's OPEN item 2 (Tuesday's, coordinator)
A lane whose STATUS last line is `HANDOVER B...`, `PARTIAL...` or `BLOCKED:` is NOT live for partition purposes (as status_watch.sh treats them); partition_check lists it as RESUMABLE. Keep that behaviour; nothing to change.

## Where you write (ONLY these)
New files in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/`, arms in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tests/` (fixtures under `tests/fixtures/b3066/`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/.trials/` (already git-ignored), and your report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3066_REPORT.md`. Nothing else. Two OXPd build seats (X468, X470) are live and use the OXPd project: you only READ it, as the B3062 brief says.

## Context band
At ~70% start no new script; at ~75% finish the report with DONE / LEFT and last line `HANDOVER B3066: PARTIAL`.

## Done
Report: PRIOR WORK (what X473 left and its state as you found it), SCRIPTS (path, bytes, sha256 by program), ARMS (command, rc, printed lines, fire and quiet), PROPOSALS, OPEN. Last line exactly: `HANDOVER B3066: DONE` (or PARTIAL as above, or `STOPPED B3066: <reason>`).
