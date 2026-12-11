# BUILD SEAT X472 (brief B3061, Tuesday s554): build the CENTRAL AGENT POOL on the NAS. Client-neutral by construction.

## Why (Kam, live board, verbatim)
17:11:36 "...create a centralised poo[l] that you all use so everyone uses current and best agents" · 17:13:26 "put it in place and share it through NAS. Wed is online until Sunday so you take the lead and let her know once its done. Make it good so she is happy with the change" · 17:14:14 "dont forget friday".
The design is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3059_DELEGATED-CHECKS-DESIGN.md`. READ IT WHOLE FIRST (sections 2, 6, 7 are your spec; 7d is the pool shape). Kam has RULED the location (NAS) and the steward (Tuesday leads for now); the design's "Kam card" lines for location and steward are closed.

## PRIOR WORK CHECK (do this first, write it into your report)
Wednesday (another coordinator seat) may already have built QA/checker roles. You cannot read her tree. List what exists under `/Volumes/DEV-Working/` (top two levels, `ls`, read only) and report any folder that looks like shared agent roles. Do not open any client folder deeper than its top level. Tuesday will ask Wednesday by mail; you do not mail.

## Where you write (ONLY these)
1. `/Volumes/DEV-Working/Agent-Pool/` (create it). This is the pool. It must hold NOTHING client-specific: no client, company, product, repo, host, tenant, person or project names, no code from any project, no findings, no paths into any client tree.
2. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/qa_overlay/` (create it): Tuesday's per-seat overlay (repo conventions, expected CI job counts, project paths) as slot values the pool templates name. Client facts live HERE, never in the pool.
3. Your report: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3061_REPORT.md`.
Nothing else. Never write in any `!CODING` project, any other seat's tree, `0_Brain/`, or another NAS folder.

## What to build in the pool (design 7d, 6b-6e, 7b-7c)
- `README.md` (what the pool is, how a seat adopts it in 5 steps, how to propose a change), `VERSION` (`0.1.0`), `CHANGELOG.md`.
- `roles/checker/`, `roles/middle-tester/`, `roles/code-qa/`, `roles/security-qa/`: each `ROLE.md` (question it answers, methods with the cited source, writes, never, STOP list), `TEMPLATE.md` (commission template with `<slot>`s; start from `tuesday/briefs/2026-12-11_B3059_TEMPLATE-<ROLE>.md`, strip every client-specific word into a slot), `notes.md` (empty, dated header).
- `RECEIPT_GRAMMAR.md` (design 2c + severities Blocker/Major/Minor/Nit + the three CHECK/QA last-line forms + NOT-RUN as a third state).
- `sources.tsv` exactly per 7c with the 7a rows; every unread value stays `UNMEASURED`. `tools/pool_sources_check.sh`: lock (mkdir), GET only the public standards URLs in sources.tsv, writes last-checked (from `date`) and last-result `same|NEWER: <text>|UNREACHABLE`. Never "same" on a failed fetch.
- `trials/`: the seed CLASSES per role from 6e (text, no code), the pass bar, and `trials/score.py` (scores a receipt against a sealed answer key by file:line +-3 and class; prints catch rate, CRITICAL caught, false Blockers on the clean copy). Test score.py with a synthetic key and receipt you write yourself (no project code).
- `proposals/README.md` and the steward rules (7d: steward applies, re-runs the trial for a changed role, tags, CHANGELOG; a relaxing change needs a second coordinator's approval).
- CLIENT-NEUTRAL GUARD in the path: `tools/neutral_guard.sh` reading a deny-list from each seat's overlay (`--denylist <file>`, never a list inside the pool) and refusing (a) any deny-listed token, (b) any absolute path containing `!CODING` or a `/Volumes/<name>/` other than the pool's own, (c) any file over 64 KB under `trials/`. Wire it as the pool repo's `.git/hooks/pre-commit`. ARMS (run both, paste output in the report): a file with a planted deny-listed token is REFUSED; a generic rule file PASSES. Put Tuesday's deny-list in `tuesday/qa_overlay/denylist.txt` (client and product names you find in the design and the four templates; read them there).
- `git init` the pool, but DO NOT COMMIT: Tuesday audits and makes the first commit. (NAS is SMB: if `git init` fails, say so with the error and continue without git.)

## Rules
- macOS bash 3.2; never `cd` in a command (absolute paths); never discard stderr; quoted heredocs; never type a clock (paste `date`).
- Never delete: move anything superseded to `/Volumes/DEV-Working/Agent-Pool/_quarantine_<date>/`.
- No network except the public standards pages in sources.tsv (one fetch each for the arms of pool_sources_check.sh).
- Never commit, push, mail, post or tap. Never open 4_Credentials/ or 3_Access_Keys/.

## STOP (write `STOPPED B3061: <reason>` as the report's last line and end)
The NAS path is not writable; a design instruction needs a client fact inside the pool; anything needs a ruling.

## Done
Report sections: PRIOR WORK, FILES (path, bytes, sha256 by program), ARMS (commands + printed output, fire and quiet), NEUTRALITY (neutral_guard run over the whole pool with Tuesday's deny-list: output), OPEN (what is UNMEASURED or left). Last line exactly: `HANDOVER B3061: DONE`.
