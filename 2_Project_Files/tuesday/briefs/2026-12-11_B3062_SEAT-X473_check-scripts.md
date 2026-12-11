# BUILD SEAT X473 (brief B3062, Tuesday s554): build the MECHANICAL check scripts of design B3059 section 3, with arms.

## Why
Kam, live board 17:04:45 (verbatim): "how can you delegate some of the checks? ... some checks can be outsourced and you set rules, gates and processes and only check its adherence ... map this out, build it". 17:05:34: "start it today. then work through the process". Design: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md`: READ IT WHOLE FIRST. Section 3's table is your spec; section 1 says what each check is for.

## PRIOR WORK CHECK (first; into your report)
Read the headers of every existing tool in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/` (stamp_check.py, stamp_paths_check.py, stamp_brief.py, pr_checks_wait.sh, main_checks_wait.sh, launch_when_cool.sh, status_watch.sh) and `tuesday/DRAFTER_RULES.md`. Reuse; never duplicate logic an existing tool has. Never edit an existing tool (they are live): a change it needs goes in your report as a proposal.

## Where you write (ONLY these)
New files in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/` (the design's names), arms in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tests/`, scratch clones under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/.trials/` (add `.trials/` to `/Volumes/Datasec_DEV/TUESDAY/.gitignore` in the same action, then `git -C /Volumes/Datasec_DEV/TUESDAY check-ignore` it), and your report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3062_REPORT.md`. Nothing else.
Another seat (X473's sibling, X472) is building the NAS pool and `tuesday/qa_overlay/`: never touch either.

## ORDER (design 4a): kit_census.py, base_blobs_check.py, partition_check.py, state_words.py, selector_check.py, frozen_conflicts.py, stamp_gate.sh, receipt_verify.py, then ready_verify.sh, landing_gate.sh, post_merge_receipt.sh.
Ship each script WITH its arms run before the next one starts. If time runs short, the first five plus stamp_gate.sh and receipt_verify.py are the floor.

## Every script
`python3 -I` or bash 3.2; read-only on project repos (GET and git read verbs: show, log, ls-tree, cat-file, rev-parse, diff; `git --no-optional-locks status`); prints a table and one `RESULT <name>: PASS|FAIL|NOT-RUN` line; rc 0 PASS / 1 FAIL / 2 usage / 3 could not run. NOT-RUN is never PASS. stderr never discarded. Each has a header saying what a bare call does.
GitHub: `GH_CONFIG_DIR=<passed in> gh api -X GET ...` only. The OXPd project is `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (READ ONLY: never fetch, checkout, worktree or write there; for a checkout at a sha, `git clone --no-checkout` from it into `.trials/` and check out there).

## Arms (design section 3 names each; run every fire AND quiet arm; paste output in the report)
The real red-proofs: kit_census.py on `tuesday/briefs/*B3050A*launcher-tile-on.md.pre-s551-stamp` at 894acec6 must FAIL naming SPT:207 (find the exact file with ls; if absent, say so and build an equivalent planted fixture). base_blobs_check one-hex change FAILs. partition_check: a planted live lane FAILs, a finished lane is not counted. stamp_gate.sh: a child that cannot run gives NOT-RUN, never PASS; `--post` FAILs a 0-byte kit. receipt_verify.py: a changed tool sha, a zero without a control, a kit END sha mismatch each FAIL.

## Rules
Never `cd` (absolute paths); never delete (move to `tuesday/_quarantine_<date>/`); quoted heredocs; never type a clock; never commit, push, mail, post or tap; never open 4_Credentials/ or 3_Access_Keys/ (the gh config dir is passed as an env var, not read); never GET a hosted, demo or production host.

## STOP (`STOPPED B3062: <reason>` as the report's last line)
An existing tool must change for yours to work; a check cannot be made sound (say why); anything needs a ruling.

## Done
Report: PRIOR WORK, SCRIPTS (path, bytes, sha256 by program), ARMS (command, rc, printed lines, fire and quiet), PROPOSALS (changes to existing tools or DRAFTER_RULES, e.g. the CENSUS-PATTERNS block), OPEN. Last line exactly: `HANDOVER B3062: DONE`.
