# BRIEF: Seat U 41st, Secuura/Blockchain-U. DIAGNOSIS ONLY: why four CI jobs are red on develop. READ AND REPRODUCE, NO PUSH. One STATUS with a fix plan per job, then WAIT.

CONTEXT: Seat K 114th merged PR 2317 (KS-1831) into develop and recorded, FOUND, NOT FIXED: four red jobs on develop head 87f83d77 (Code Security Gates, Akto, k6 smoke, Playwright), also red on 2ce4a5aa (the demo-pk round's pin); inside Code Security Gates, the shell suites `ks2366_legacy_cert_anchor_repair` and `package_format_gate` fail. Nobody has diagnosed them. You find out, per job, WHY it is red and since WHEN, and propose the smallest fix. You change nothing in the repo.

## CONTEXT RULES
- Read your pane statusline at boot and after each reproduction. At 70 percent: write `REC/HANDOVER.md`, send the STATUS with what is done and not, WAIT.
- NO `cd` (absolute paths); zsh rules (no shell word starting with an equals sign); never `rm` (use `mv -n`); no clock typed by hand; no at-sign in text you write; a zero from a search needs a positive control.
- Read `uptime` before every heavy run; wait while load1 is 24 or more.

## model: claude-opus-5-5
Lane U, model Opus. If your pane's model differs, say so first.

## IDENTITY
Seat U 41st (lane U, pane `Secuura/Blockchain-U`). Record folder `REC` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatU-41st/`. Ordinal: `/usr/bin/grep -a -i -c 'seat u 41st'` in `history.md` must be 0 (it was 0 at Wednesday's read; positive control `seat u 40th` = 2). Mail to Wednesday only: `[Secuura/Blockchain-U -> Wednesday] <KIND> ... (Seat U 41st)`, body line 1 exactly `Seat U 41st`, no at-sign. Every launcher warning goes VERBATIM into your first mail.

## AUTHORITY
Grant row in `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` (card `secuura-grants-reask-after-stop-1206` = b): close, merge, archive and board clearing to END OF SUNDAY 2026-12-13; build lanes on tickets with real work left, each behind its QA gate. Re-read it at boot. This seat is a DIAGNOSIS, inside that row: reads of GitHub Actions runs and logs (GET only), a clone in YOUR scratchpad, local runs of the failing suites there. NOT covered: any push, branch, PR, comment, re-run of a workflow, Linear or Jira write, deploy, box or database contact, any message to a person.

## WHAT YOU DO
1. Per red job on develop head (read the head first; K 114th's 87f83d77 may have moved): the failing step and the first error lines, verbatim, with the run id and log line.
2. Since when: walk develop's history back to the last green run of that job; name the first red commit and its PR. Say if a job has never been green in the window you can read.
3. Class each failure: (a) code or test defect in the repo; (b) CI environment, secret or third-party service (Akto, k6 target, browser install); (c) flaky (green and red on the same commit).
4. For `ks2366_legacy_cert_anchor_repair` and `package_format_gate`: reproduce in a clone at the develop head in your scratchpad; give the exact command, its output, and the cause in the code (file and line).
5. Per job, the smallest fix you would make (files, what changes, how it is proven), and whether it needs a ticket (none exists that Wednesday knows of).

## ONE STATUS MAIL
`[Secuura/Blockchain-U -> Wednesday] STATUS: develop red jobs diagnosis (Seat U 41st)`. Body line 1 `Seat U 41st`. Per job: cause, class, first red commit, reproduction, proposed fix, ticket or not. Each evidence file in REC with full sha256. Then `REC/HANDOVER.md`, a `history.md` entry prepended at the top, a session wrap mail, WAIT.

## STOPS
Anything not in this brief; any write to GitHub, the board or a box; an authorization error; a secret value printed (names only).

RULED BY KAM, NOT YET IN AN ARTEFACT
- none: this diagnosis rests on the standing grant row only.

PROVENANCE:
- Four red jobs on 87f83d77 and 2ce4a5aa; shell suites ks2366_legacy_cert_anchor_repair and package_format_gate; Wednesday routes | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatK-114th/HANDOVER.md | read 2026-12-08 (line 13)
- PR 2317 merged by K 114th; four red jobs found, not fixed | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08 (line 47)
- No seat u 41st in history; seat u 40th = 2 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08 (grep -c)
- Form, context rules, grant row and card | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatU40_wallet_fix_round_after_gate447.md | read 2026-12-08 (lines 1 to 30)

COORDINATOR'S STAMP. Wednesday wrote this brief herself after Kam's "keep working through the secuura tickets" (2026-12-08). Unread by Wednesday: the CI runs and logs, the workflow files, the two shell suites. Model: Opus (diagnosis on a repo; no gate row).
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 21:09
