# COMMISSION B2578 (Tuesday s378, 2026-12-04, written after the 15:18 note line): ONE kit for the NexusAI follow-on of gate B2577 F1 (RD-1064's remaining raw count writes in the user table) plus its records

**Why.** Gate B2577 on NexusAI seat N218 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2577_verify/VERDICT.md`, read WHOLE, F1 first) found that the user table still writes sheet and pixel counts raw. In `updateUserTable` (index.js 5512 at K `0ea115aa`), `+=` joins a text value on as text (5547-5554). The one-user branch then writes `${stats.sheets}` (5599), simplex and duplex (5604-5605) and three `.toLocaleString()` pixel cells (5608-5610) raw into `tbody.innerHTML`. `renderUserTable` writes `${u.sheets}` (5663) raw. The gate's probe made 5 `img` elements in the one-user view and 1 in the all-users view from one text value, and 0 from the count 5. BASE is the same, so this is not a regression. Tuesday's call: RD-1064 stays OPEN until this lands. N218 itself is NexusAI PR 295 (open at 15:18, merge-commit landing pinned to 0ea115aa). Re-read main at source: if PR 295 has landed, base on that main. If it has not, base on 0ea115aa's branch and say so in STARTABLE.

**You are a read-only DRAFTER** (Opus). Rules: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole). Write ONLY these files:
- one kit, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2578_SEAT-N<nnn>_nexusai-rd1064-user-table-counts.md`, plus its `.measured` sidecar, filled so that `python3 -I -B /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit>` exits 0;
- one report, `2026-12-04_B2578_DRAFTER-REPORT.md`, whose first line is `STARTABLE: ...`;
- scratch files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2578/`.

No write in any project. Git read verbs only. GitHub GETs only, under NexusAI's own `GH_CONFIG_DIR` (`/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/4_Credentials/.gh-config`; the repo is `datasecau/Reporting_Dashboard_Au`); never print a token. No Jira write, no deploy, no Azure. Seat number: the next free N (`ls /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs | /usr/bin/grep -o -i 'SEAT-N[0-9]*' | sort -t N -k2 -n -u | tail -3`; N218 is the newest seen, so N219 is PREDICTED).

## What the kit does
- **The fix.** Every count cell F1 names goes through the file's own `escapeHtml`, or is coerced to a number before the write. Pick one, state why, and keep what reads correctly for a number today (`toLocaleString` grouping included: a coerced number keeps it, an escaped string does not; measure both). Re-find the lines by content at the base, because the line numbers will have moved.
- **Sweep.** Sweep the rest of `updateUserTable` and `renderUserTable` for other raw count interpolations. The gate swept only the percent writes. List each hit: fixed in this kit, or out of scope with its reason.
- **Tests.** Add cells to the existing `__tests__/rd1064-a-dashboard-count-fields-are-text.test.js`, in the form of N218's D11. Each cell lifts the shipped function, plants a markup value, and reads the cell back as text with no element added. Cover both views. Add a number control that pins today's display (e.g. `1,234` stays `1,234`). A mutant that removes each escape (or coercion) must turn its own cell red. List the mutants with their exact OLD/NEW text.
- **Counts and verify.** Update the counts file (`_updated`, tests, suites) by the project's own command, as N218 did. Local verify and CodeQL as in kit N218 (`2026-12-04_B2571_SEAT-N218_nexusai-rd1064-percent-cell.md`).
- **Census (stamp checklist item 6).** `git grep` the landed tests for the functions' names and for literals of the current output. List every cell that pins today's output.
- **Records.** The kit drafts JIRA-TEXTS for Tuesday (not posted by the seat): an RD-1064 comment saying what landed (sha slot) and whether RD-1064 can now close, with any remaining raw site named. The seat writes FOR RECORDS in its STATUS. F2's corrected JT-4 wording for N218 is Tuesday's, not this kit's.
- **End of round.** READY ends the round: the branch is pushed and no PR is opened. Tuesday opens the PR and lands it by NexusAI's rule: MERGE COMMIT pinned, `--min-checks 7`. After landing, Tuesday runs a G1 gate (security-shaped).
- **Kit sections.** The kit also carries:
  - a PRIOR-WORK CHECK (branches and Briefs for `b2578`, `rd1064`, `user-table`, `updateUserTable`);
  - questions with defaults;
  - Stamp slots;
  - the model line: Opus;
  - the launch line, through `launch_when_cool.sh` + `brief_seat.sh`.
- **Partition.** No other NexusAI seat is live (s378's pane list at 15:18 showed only `B2575 MPS` besides Tuesday). Re-read it.
- **Target.** READY = Step 0 + 90 minutes.

Return in your final message: the kit path, the STARTABLE line, stamp_check's result, and any NEEDS KAM item (none expected).
