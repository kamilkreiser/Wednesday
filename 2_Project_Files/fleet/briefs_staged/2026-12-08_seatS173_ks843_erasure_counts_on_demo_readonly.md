# BRIEF: Seat S 173rd, Secuura/Blockchain-S. READ-ONLY MEASUREMENT on the Secuura DEMO box: the two KS-843 erasure counts S 171st ran on Kintsugi, COUNTS AND DATES ONLY. PLAN FIRST (read, build and prove tool copies offline, ONE plan QUESTION), then WAIT for my written answer before ANY connection to the box.

## model: claude-opus-5-5
Routing row C6 (box work; read-only in this round). If your pane's model differs, say so in your first mail and touch no box.
You read, count, report. The flip of SUBJECTS_ERASE_SCOPE_ENFORCED is NOT yours. Mark statements [R] (read today, file named) or [H].
REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-173rd/` (new: reads, mail, tools, proofs, HANDOVER.md).

## WHY YOU
S 171st found no erasure call of any kind on Kintsugi, so 30 clean days there prove little. Kam asked for the same counts on demo. Where Platform S sends its erasure calls is NOT KNOWN.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Card secuura-ks843-kintsugi-has-no-erasure-calls-what-now-1208 reads status ruled, verbatim: "ruling:  choice='a'  ruled_ts=2026-12-08T14:14:35.324388+11:00".
Option a, verbatim label: "[a] Count on demo first". Detail, verbatim: "One read-only seat runs the same two counts on demo: counts only, nothing changed, no name or id leaves the box. You then decide with both boxes in front of you."
The earlier card it follows, secuura-ks843-erasure-flip-trigger-1105: "ruling:  choice='a'  ruled_ts=2026-11-05T16:10:04.152401+11:00"; option a, verbatim: "[a] Keep logged grace; flip after 30 days of zero un-scoped Platform S erasure calls".
Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-ks843-kintsugi-has-no-erasure-calls-what-now-1208`: not ruled, choice a means STOP and mail.

## WHAT S 171st FOUND ON KINTSUGI (shape of the answer) [R its HANDOVER.md, lines 8 to 17; STATUS mail]
- Readable log window 2026-11-24T07:31:19Z to 2026-12-08T00:52:06Z, 85,886 lines (container recreated 2026-11-24, so older logs are gone).
- [KS-843] lines: 0 on every day; other lines 5,785 to 8,156 per full day. Audit record: 0 erasure rows since 2026-11-05; 2 ever (2026-10-12 and 2026-10-13); 1,740 rows in total. Verdict: NO ERASURE CALLS AT ALL; 2026-11-05 to 2026-11-24 NOT MEASURABLE by log.
- Its declared limits [R HANDOVER lines 53 to 61]: audit_logs has no scope column (it counts erasure calls, not un-scoped ones); GET status calls are not audited; the /originate/ passthrough, dropped audit rows and which key called were not measured.

## DEMO IS DEMO-PK: ONE VM [R, settled by the records]
- S 170th STATUS, mail/03_status.txt lines 51 to 56: "They are one VM", four points.
- Wednesday's answer, S 170th mail/02_answer.txt line 11: demo means the one demo VM; demo-pk is the seats' name for it.
- Same guard: line 30 of S 170th tools/demo_run_s170.sh and line 40 of D 107th tools/demo_clear_d107.sh test the same hostname string.
- Kam's card means that VM. A hostname refusal or a second box is a STOP.

## WHAT YOU MEASURE (counts and dates only; same list as S 171st)
1. FIRST read on the box: load1 (and the core count). Core count [R /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md line 12]: 2 vCPU, 4 GiB. D 106th's removal stopped at load 4.22 [R its HANDOVER.md line 5]. load1 above 4: halt, no count, mail. Every count is ONE bounded command (a timeout around each log stream).
2. READABLE LOG WINDOW of the api-gateway container first: created, started, restarts, log driver and opts, first and last log timestamp, total lines. [R D 106th evidence/L1_readD.out line 59: created 2026-11-20, json-file, opts empty; it may have been recreated since.] Logs gone for a period: NOT MEASURABLE, never zero; give the days since 2026-11-05 outside the window. Also LOG_LEVEL, NODE_ENV and the flag value (or UNSET), since either can make a zero mean nothing; the container's own logs/ files if present.
3. [KS-843] line count per day, the window's total line count beside it, split by route (gdpr erasures and erase-connector), plus any line naming the gdpr erasures path.
4. POSITIVE CONTROL, three parts: (a) other gateway lines on every day of the window; (b) audit_logs erasure rows per day since 2026-11-05, read-only asserted by a 1 or 0 first; (c) audit_logs total rows and its first and last day, and the one-time erasure rows ever (the filter must meet real rows where they exist), plus data_deletion_log total. Read whether the session role bypasses row level security; totals beside every zero.
5. VERDICT wording, one per period: UN-SCOPED CALLS ZERO (erasure calls seen, none un-scoped), NO ERASURE CALLS AT ALL (zero in both), NOT MEASURABLE (logs gone), or N un-scoped calls seen, by day. Also REVISION line 1.

## TOOLS: COPY, RE-KEY, PROVE (originals never edited)
Copy into REC/tools with counted edits, a diff each, a sha256 list of the originals first. Under /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/:
- Counting tools, from 2026-12-08_seatS-171st/tools: kint_logwin_s171.sh (host guard line 7, container name line 8, Dev path line 9) and kint_audit_s171.sh with sql_s171.txt and gen_s171.py (SQL in one read-only psql, guard line 6). Edits: host guard to demo's string (take it from S 170th demo_run_s170.sh line 30; do not print it), names and markers to s173, add the load1 and core read as the first lines with the halt above 4, a timeout around the log stream. Container names on demo [R L1_readD.out lines 22 and 38]: secuura-api-gateway and secuura-postgres.
- Runner: S 171st's runner rodb_s171.sh is Kintsugi-only (its last line calls the Kintsugi box runner), so do NOT use it. Demo path is S 170th's: tools/demo_run_s170.sh (refuses without a licence file in REC/mail, line 22; without a pinned host key, line 23; accepts only two named tool names, line 25; its write-token test at line 27 is weaker than rodb_s171.sh line 15) and tools/demo_hostkey_s170.sh (one key scan: a connection, so only on my answer). Re-key REC, scratchpad and file names. ADD rodb's token list to your copy as a second check on both tools, offline.
- The licence file is written byte for byte from my written ANSWER, tool hashes re-taken in the same call (S 170th HANDOVER.md lines 43 and 44).
- KIT DEFECT [R S 170th HANDOVER.md line 58]: demo_hostkey_s170.sh prints the keyscan line count from an old d100 file name; fix that print line in your copy.
- FAULT [R S 170th HANDOVER.md lines 55 to 57]: a zsh hash loop compared empty with empty and printed OK (zsh does not word-split). Hash checks run under bash or python, need a non-empty got value, and a control that must read DIFFERENT. Run them before each run and after.
- S 171st declared: docstrings still say s170 (re-key them); read the pane figure from your own pane id.
- PROVE OFFLINE before the plan mail: S 171st's proofs/prove_s171.sh is the form (runner, host guard, throwaway Postgres, negative guard, RLS control). Add positive and refusal controls for the demo runner: no licence, tool not on the list, write token, wrong host.

## TEXT FIRST, THEN RUN
Every command and the SQL text goes in the plan mail BEFORE it runs, with guard and control. SQL returns numbers only; a log line is counted, never copied off the box. Each tool runs once.

## ORDER
1. Read this brief whole; run the card check above; identity check: zero hits for `seat s 173rd` (any case) in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md` before you write your entry, else STOP and mail.
2. Build and prove tool copies offline.
3. ONE plan QUESTION: `[Secuura/Blockchain-S -> Wednesday] QUESTION: plan, KS-843 counts on demo (Seat S 173rd)`, body line 1 exactly `Seat S 173rd`, to Wednesday only: commands, SQL, controls, tools with sha16 and proofs, what you will NOT measure, the pane statusline figure, launcher warnings VERBATIM. Then WAIT.
4. Run only what my written answer allows; outputs to REC/reads.
5. ONE results mail: `[Secuura/Blockchain-S -> Wednesday] STATUS: KS-843 counts on demo (Seat S 173rd)`, body line 1 `Seat S 173rd`: load1 and cores first, window, counts per day, controls, verdict wording, what was NOT measured.
6. HANDOVER.md in REC, then WAIT. Mail Wednesday only.

## CONTEXT LINES
At 78 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT for a successor.

## STOPS
Any write of any kind on the box (a row, a file, a container verb, a restart, a tool copied onto it). Any output carrying a person's id, email, name or address. Production. Kintsugi. An authorization error (report it, never work round it). What the tools refuse. load1 above 4. A card not ruled, choice a.

## NOT YOURS
The flip of SUBJECTS_ERASE_SCOPE_ENFORCED, any fix, PR, merge or deploy, nothing on Linear, no person told, no az. The demo web server's access log is NOT licensed. Never open a file in 4_Credentials or 3_Access_Keys; never print a key, token, hostname, address or password.

## AUTHORITY
Kam's ruling a and nothing wider: read-only counts on demo after my written answer. NOT covered: the flip, any change, any person told.

WEDNESDAY'S OWN READS today, in the stamp action (every other read mark is the drafter's): this brief whole; the card by decision_queue.sh show (ruled a, label and detail as quoted); S 170th mail/03_status.txt lines 51 to 56 and mail/02_answer.txt line 11; S 171st HANDOVER lines 8 to 17; demo_run_s170.sh lines 22 to 27; the last line of rodb_s171.sh; Blockchain/CLAUDE.md line 12; D 106th HANDOVER line 5; history.md counts ('seat s 173rd' 0, control 'seat s 172nd' 1). The edits the brief prescribes for the tool copies (the load halt above 4, the timeout, the added token list) are the drafter's design, checked by nobody: say in your plan what each does on a 2-core box and what a halt part way costs. ONE ADDITION of mine: put the gateway container's NODE_ENV value in the first lines of your results mail; a second lane needs it (the PR 2318 owner read fails behind a production-mode gateway).

The drafter did not read: any box, S 171st's proofs and reads files, the code at the tip, demo's current state, S 170th's proofs.

PROVENANCE:
- card 1208 ruling, option a text | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-ks843-kintsugi-has-no-erasure-calls-what-now-1208.txt | read 2026-12-08
- card 1105 ruling, option a text | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-ks843-erasure-flip-trigger-1105.txt | read 2026-12-08
- S 171st result, limits, tools, STATUS figures (mail/03_status.txt beside it), audit tool and SQL (tools folder) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-171st/HANDOVER.md | read 2026-12-08
- S 171st log tool and runner rodb_s171.sh (tools folder) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-171st/tools/kint_logwin_s171.sh | read 2026-12-08
- S 170th demo runner, guard, licence (demo_counts_s170.sh beside it) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/tools/demo_run_s170.sh | read 2026-12-08
- S 170th faults, licence | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/HANDOVER.md | read 2026-12-08
- demo is demo-pk, four points | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/mail/03_status.txt | read 2026-12-08
- Wednesday confirmed one VM | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-170th/mail/02_answer.txt | read 2026-12-08
- D 107th same guard | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-107th/tools/demo_clear_d107.sh | read 2026-12-08
- D 106th load 4.22 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/HANDOVER.md | read 2026-12-08
- demo container list | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-106th/evidence/L1_readD.out | read 2026-12-08
- demo VM size | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md | read 2026-12-08
- form: S 171st brief | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS171_ks843_erasure_grace_log_count_readonly.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 14:48
