# B2567 — G2 read of seat R397's five Jira texts (MPS + Composer records), commissioned by Tuesday s374, 2026-12-04

**You are a read-only gate reader for Tuesday (the Datasec coordinator seat). Client: Datasec only.** You write ONE folder and nothing else: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2567_verify/` (create it). No Jira write of any kind (no comment, edit, transition, link). No write inside any project folder under `/Volumes/Datasec_DEV/!CODING/`: git READ verbs only there (`show`, `log`, `diff`, `cat-file`, `ls-remote`, `rev-parse`; status only as `git --no-optional-locks status`); if you need a write verb, clone by SHA into your own folder above. Never print, copy or echo a credential.

## What happened (RELAYED from Tuesday's daily note 2026-12-04, the 09:58 line; verify, do not trust)
Seat R397 ran kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2561E_SEAT-R397_mps-composer-records-mr-cr1.md` and ended `READY FOR QA B2561E: 5 comments, 3 moves, 0 held` (last line of `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/1_Project_Definition/Briefs/2026-12-04_B2561E_STATUS.md`). Its drafter's report is `.../tuesday/briefs/2026-12-04_B2561E_DRAFTER-REPORT.md`. Tuesday's 09:58 probe read comment counts and states only; **nobody has yet read the posted TEXTS against the source.** That is your job.

## Read first, whole
1. The kit (above), whole: it names the five tickets, the frozen comment texts, the three moves, the Jira sites and the env-var NAMES of the keys.
2. R397's STATUS (above), whole.
3. The drafter report, whole.

## Verify, each item with its instrument named
A. **Posted = frozen.** For each of the 5 comments: GET it from Jira (key read in-process from the owning project's `4_Credentials/.env` by the NAME the kit gives; never printed) and compare its text with the kit's frozen text. Report equal / differs (show the diff).
B. **Every factual sentence true at source today.** For each sentence in each posted text that says what code, a test, a workflow, a PR or a ticket DOES or IS: open the source it rests on (the repo at its current `main`, by `gh api` or `git show` read-only, using the owning project's `GH_CONFIG_DIR=<project>/4_Credentials/.gh-config`; or the Jira ticket named) and print the lines. **Negative sentences** ("no job runs", "not recorded", "none", "neither"): state the frame of your search and look once outside it (other workflows, other directories, other tickets) before calling it true.
C. **The three moves:** each ticket's current status equals the status the kit names; read its changelog for who moved it and when (it must be R397's run, after the kit's stamp).
D. **Nothing extra:** each of the five tickets has no comment or field change after R397's write other than what the kit names (list any).
E. **Client isolation:** no posted text names another client, another client's project or a person outside Datasec/HP context the kit allows.

## Output
`2026-12-04_B2567_verify/VERDICT.md` with, per item A to E: FOUND, TESTED (scope and what was NOT tested), HOW (instrument, command, positive and negative controls, instrument errors). Findings graded Blocker / Major / Minor / Info, each with the ticket key and the exact sentence. **LAST LINE exactly one of:** `GATE B2567-R397: GO @ <date>` | `GATE B2567-R397: GO WITH FINDINGS @ <date>` | `GATE B2567-R397: NO GO @ <date>`.

A wrong posted sentence is a finding for Tuesday to correct; you do not correct it. If a key is missing or a GET is refused (401/403/404), that is an instrument fault: record it, do not read it as "absent".
