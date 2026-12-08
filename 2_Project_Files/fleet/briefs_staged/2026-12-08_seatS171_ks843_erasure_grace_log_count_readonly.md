# BRIEF: Seat S 171st, Secuura/Blockchain-S. READ-ONLY MEASUREMENT on Kintsugi: how many un-scoped Platform S erasure calls the KS-843 grace log recorded since 2026-11-05, COUNTS ONLY, nothing changed. PLAN FIRST (read, then ONE plan QUESTION), then WAIT for my written answer before any box connection.

## model: claude-opus-5-5
Routing row C6 (box work; read-only in this round). If your pane's model differs, say so in your first mail and touch no box.

No GO to change anything; the flip of SUBJECTS_ERASE_SCOPE_ENFORCED is NOT yours. You write nothing on the box. You read, count, report. Every statement is marked [R] (read today, file named) or [H] (hypothesis, not a fact).

## WHY YOU
Kam's card secuura-ks843-erasure-flip-trigger-1105 sets a 30-day clean window; the earliest flip date, 2026-12-05, has passed. Wednesday's tracking issue (WED-156, read by the coordinator in Linear on 8 Dec; the drafter of this brief had it quoted) says: count un-scoped Platform S erasure calls (the KS-843 grace log lines) since 2026-11-05 with a positive control; the 2026-10-12 read found 0 since the 10-07 deploy; zero may also mean Platform S makes no erasure calls at all, so the read must say which.  REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-171st/` (new: reads, mail, tools, HANDOVER.md).

## RULED BY KAM, NOT YET IN AN ARTEFACT
Card secuura-ks843-erasure-flip-trigger-1105 reads status ruled, verbatim: "ruling:  choice='a'  ruled_ts=2026-11-05T16:10:04.152401+11:00".
Option a, verbatim: "[a] Keep logged grace; flip after 30 days of zero un-scoped Platform S erasure calls". The card carries no longer detail text for a.
Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks843-erasure-flip-trigger-1105`; not ruled choice a means STOP and mail.

## WHAT THE CODE DOES [R unless marked; shared checkout, develop ref file reads 0e6479d7b6c0, folder dated 10 Nov, so STALE POSSIBLE]
Re-read ALL of this at develop's tip in your own clone and name the commit.
- The line: services/api-gateway/src/middleware/scopes.ts line 169, `logger.warn('[KS-843] erasure allowed by ROLE without the required scope - grace is ON', {...})` with fields requiredScope, role, connectorId, organizationId, tenantId, method, route, enforceFlag, grantedScopes. The api-gateway service logs it.
- UN-SCOPED = caller lacks `subjects:erase` but holds role `connector`, and the flag is not exactly the string true (read per request, scopes.ts around lines 150 to 175). Only then is the line written. A SCOPED caller passes silently: NO log line from this gate. Neither scope nor role: 403, NO KS-843 line. So the log counts only admitted un-scoped calls, not total calls.
- Doors using it: proxy.ts line 834 (GDPR erasure routes POST and GET /api/gdpr/erasures) and line 887 (/api/platform/organizations/erase-connector, KS-695 ask 3). Same text; the `route` field tells them apart. Count both, split by route.
- Where output goes: services/api-gateway/src/utils/logger.ts lines 22 to 34: winston Console always; in production ALSO files logs/combined.log and logs/error.log, 10,000,000 bytes by 5 files each. [H] they sit inside the container, lost on recreate, capped near 50 MB. I found no log driver or logging key in docker-compose.yml or docker-compose.production.yml [R, one grep, no control: re-check].
- A DB record exists: middleware/audit.ts line 313 inserts into audit_logs (user_id, organization_id, action, resource_type, resource_id, ip_address, details, success, created_at) for every mutating /api call, refused ones too (line 217); skipped if the DB is down. [H] read deriveAction (audit.ts lines 100 to 140) and name the exact action and resource_type for POST /api/gdpr/erasures. [H] audit_logs does not record the caller's scopes, so it counts erasure calls, not un-scoped ones.

## WHAT YOU MEASURE (counts and dates only)
1. THE HARD PART, FIRST AMONG YOUR PLAN QUESTIONS: container logs die when a container is recreated, and Kintsugi runs round k49 (REVISION head a884cf7f3765, by Seat S 170th's read of 8 Dec) [H: how many rounds since 5 November recreated api-gateway is yours to read from the box's REVISION record]. A k50 round (originate and tenant-provisioning only, by my answer to Seat D 104th) may run on the box today: your reads do not wait for it, and your STATUS says whether it ran before or after them. Establish read-only WHAT LOG WINDOW IS READABLE for the api-gateway container: its start time, the log driver, whether a log file is kept on disk or shipped elsewhere, and the first and last timestamp the readable logs hold. A period whose logs no longer exist is reported NOT MEASURABLE, never as zero. Give the window as dates and the days since 5 Nov outside it.
2. Any database source that records erasure calls with scope: search code and migrations at the tip for where an erasure request is recorded [R: data_deletion_log, migration 001 line 473, is a deletion record, not a request record]. If a table holds scope, it is a BETTER source and its SELECT text goes in the plan mail FIRST.
3. Count of lines holding the text `[KS-843]` in the readable window, per day, with the same window's total line count beside it. Count with a counting command on the box; a log line is counted, never copied off the box.
4. POSITIVE CONTROL, three parts, so zero can be told apart: (a) other api-gateway lines on every day of the window (total per day); (b) audit_logs rows per day whose action is the erasure action, for the same days, from the database, read-only session asserted before the count (the S 170th shape); (c) the same table's total rows, so a zero reads beside a plausible total. Then say which: UN-SCOPED CALLS ZERO (erasure calls seen, none un-scoped), NO ERASURE CALLS AT ALL (zero in both), NOT MEASURABLE (logs gone for part of the window), or N un-scoped calls seen, by day.
5. Any rotated or older log file for days the live stream lacks: file counts and dates only.

## HOW YOU READ THE BOX READ-ONLY (find, do not invent)
Seat S 170th's tools, in place at `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/tools/` [R, listed]: `rodb_s170.sh` (runner; refuses any tool not under its own tools folder and any write token, then calls D 102nd's boxrun for Kintsugi only), `kint_counts_s170.sh` (SELECT-only counts), `kint_rev_s170.sh` (REVISION and hostname check). Proofs: proofs/prove_s170.sh. COPY them into `REC/tools` re-keyed, with counted edits and a diff; never edit the originals. Prove with a positive and a refusal control, offline.
- S 170th declared a fault you must NOT copy [R]: a hash-check loop compared empty with empty under zsh (no word-splitting) and printed OK. Hash checks run under bash or python, need a non-empty got value, and a control that must read DIFFERENT.
- The runner refuses redirects, rm, mv, cp, `docker` plus verbs it lists (run, rm, cp, exec -it, compose, others) and the words INTO, SET followed by a space, COPY, COMMENT, CREATE followed by a space. [H] plain `docker logs`, `docker inspect` and `docker ps` pass; prove it offline. Your text must avoid those words.
- Container names you find in the records and name by file; never print a hostname. [H] the service is api-gateway.

## TEXT FIRST, THEN RUN
Every command and SQL text goes in the plan mail BEFORE it runs, with guard and control. SQL returns numbers only; session read-only asserted by a 1 or 0 before the first count. Row level security [R: S 170th found the session role bypasses it]: still read the total beside any zero.

## ORDER
1. Read this brief whole and the card output; identity check on your seat name in `5_Project_History/history.md` (zero hits for `seat s 171st` before you write your entry; non-zero is a STOP and a mail).
2. Re-read the code facts at develop's tip; correct any that differ.
3. Build and prove your tool copies offline.
4. ONE plan QUESTION: `[Secuura/Blockchain-S -> Wednesday] QUESTION: plan, KS-843 grace log count (Seat S 171st)`, body line 1 exactly `Seat S 171st`, to Wednesday only: the commands and SQL, controls, tools and proofs, what you will NOT measure, the pane statusline figure, launcher warnings VERBATIM. Then WAIT.
5. Run only what the answer allows; outputs to files in `REC/reads`.
6. ONE results mail: `[Secuura/Blockchain-S -> Wednesday] STATUS: KS-843 grace log count (Seat S 171st)`: readable window, counts per day, controls, the verdict wording from item 4, what was NOT measured.
7. HANDOVER.md in `REC`, then WAIT. Mail Wednesday only.

## CONTEXT LINES
At 78 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT for a successor.

## STOPS
Any write of any kind on the box (INSERT, UPDATE, DELETE, DDL, a file, a container verb, a restart, a tool copied onto it). Any output that carries a person's id, email, name or address (counts and dates only; a log line is counted, never copied off the box). Production. An authorization error: report it, never work round it. Anything the tools refuse. Any connection to demo or demo-pk. A card that does not read ruled, choice a. 

## NOT YOURS
The flip, any fix, PR, merge or deploy, any other box, no az, nothing on Linear, no person told. Never open a file in 4_Credentials or 3_Access_Keys; never print a key, token, hostname, address or password.

## AUTHORITY
Kam's ruling above and nothing wider: read-only counts on Kintsugi after my written answer. NOT covered: the flip, any change, any person told.

I did not read: any box, the code (the drafter's reads, marked [R] as its own), the 2026-10-12 read, container names, compose logging beyond one grep, deriveAction's output strings, the Platform S key code.

PROVENANCE:
- card ruled choice a, option a text | /private/tmp/claude-501/s/921454668326/scratchpad/card.txt | read 2026-12-08
- grace log line, per-request flag read | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/middleware/scopes.ts | read 2026-12-08
- erasure doors lines 834 and 887, flag name | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/routes/proxy.ts | read 2026-12-08
- logger transports, file rotation | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/utils/logger.ts | read 2026-12-08
- audit_logs insert on mutations | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/middleware/audit.ts | read 2026-12-08
- develop ref of the shared checkout | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/.git/refs/heads/develop | read 2026-12-08
- S 170th runner and write-token list | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/tools/rodb_s170.sh | read 2026-12-08
- S 170th tool list, zsh hash-loop fault | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/HANDOVER.md | read 2026-12-08
- deletion log table, line 473 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/001_initial-schema.sql | read 2026-12-08
- form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS170_wallet_signin_exposure_counts_readonly.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 11:22
