# COMMISSION B2732 (Tuesday s462, written 2026-12-07 08:28:42): ONE Opus G1 gate of NexusAI branch b2724b/four-reads-roles (RD-1069), round 1 of 2

**You are a read-only, adversarial gate reviewer** (Opus 5.5, class G1: who may read what). Subject: `acf8d1662aab9c84fe43f4d34fda640fee7bbb83..26889327e446858ca52de7ab615ee16578a1ec19` in `datasecau/Reporting_Dashboard_Au`. Read by Tuesday at GitHub: 2 commits, 0 behind main, 3 files: `backend/server.js` +24 -0, a new test file `__tests__/rd1069-four-reads-refuse-roles-without-config-read.test.js` +318, `scripts/verify-expected-counts.json` +3 -3. Re-measure, and re-read main: say so if it has moved.

**Read whole first:**
- the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2724B_SEAT-N223_nexusai-rd1069-four-reads-roles.md` (its Stamp included) and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2724B_DRAFTER-REPORT.md`;
- the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-07_B2724B_STATUS.md`: its claims are what you test, not evidence;
- the ruling: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-nexusai-rd1069-four-reads-roles-1205`.

**Answer each, from the code at the head:**
1. Does each of the four reads (`/api/log-analytics/diagnostics`, `/api/service-check`, `/api/setup/validate-all`, `/api/models/active`) refuse every role without `config.read`, before any work is done or any answer is written? Is there another route, method, alias or mount that gives the same answer to a refused role?
2. Who could lose something they need? Check administrators, an install with no sign-in, first-run setup, and `start-local.sh` (the STATUS says it calls `/api/models/active` with no session). Read each caller yourself.
3. Does the change do what the ruling's chosen option says, no less and no more? An unnamed role being refused is Tuesday's reading, not the product owner's: is it written that way everywhere?
4. Can each new test fail? Steps 1 to 6 took under four minutes by the STATUS clocks, so read the raw lane log for all 27 judge lines. For each mutant: which assertion failed? A time-out or a load error is not a kill.
5. Are the counts (7043 tests, 456 suites) the ones in the raw verify log, with both VERDICT lines? Is any existing test changed, skipped or made unable to reach its check by the new refusals?
6. Anything in the diff that neither the kit nor an ANSWER orders is attacked first.
7. PRIOR WORK: is the STATUS section true?

## SECOND SUBJECT (added 2026-12-07 08:56:25): N222, branch b2724a/feedback-list-text-and-scim-note (RD-1081 and RD-1062), round 1 of 2
**Two subjects, two separate verdicts: a fault in one never holds the other.** Do N223 first and write its verdict before you start here. Subject: `acf8d1662aab9c84fe43f4d34fda640fee7bbb83..3633cd3f04b438c0518c5610dee715d7da8c291e`. Read by Tuesday at GitHub: 2 commits, 0 behind main, 5 files: `static/js/feedback-admin.js` +11 -4, `static/js/entra-provisioning-ui.js` +4, two new test files, and the counts file +3 -3. Re-measure.
**Read whole:** the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2724A_SEAT-N222_nexusai-rd1081-rd1062-feedback-list-and-scim-note.md` (Stamp included), its report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2724A_DRAFTER-REPORT.md`, and the STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-07_B2724A_STATUS.md`.
8. RD-1081: can any stored feedback value still reach the admin page as markup or as a script link? Make your own census of that file's interpolations; attack the link guard with odd schemes, case, whitespace, control characters and relative addresses. Is any ordinary value now shown wrongly?
9. RD-1062: is each sentence of the SCIM panel true of what a save and a reload do in the code, for a stored token, a generated unsaved one and none? Is the behaviour unchanged?
10. Questions 4 to 7 above, for this subject (its counts: 7006 tests, 457 suites).
11. The two branches share only the counts file. Is there any other clash when both land, and what must the counts read then?

**Limits.** Git read verbs only in the project's checkout (no fetch, checkout, worktree, merge-tree or commit); GitHub by GET with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/4_Credentials/.gh-config'`. No whole-suite run: other seats use the machine; write NOT RUN for what you did not run. No call to any hosted site, no Jira, no mail, no board, no message to any person. Open no file under `4_Credentials` or `3_Access_Keys`. No `cd`; absolute single-quoted paths; one plain command per call; scripts in files. A zero needs a control that fires.

**Where you may write:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2732_verify/` (create it; STOP if it already holds anything): `VERDICT-N223.md` and `VERDICT-N222.md`, plus evidence. Scratch: a new folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/g2732/`.

**How to report.** Each verdict file: the verdict in two sentences first; then each finding with its severity (Blocker, Major, Minor, Info), file and line, what goes wrong for whom, and how you know; then the answers; then FOUND, TESTED (and not tested) and HOW. The LAST line of each is exactly `GATE B2732-N223: <GO|GO WITH FINDINGS|NO GO>` or `GATE B2732-N222: <GO|GO WITH FINDINGS|NO GO>`. Blocker or Major = NO GO. Reply under 150 words: both verdict lines, counts by grade, and each Blocker, Major or Minor in one line.
