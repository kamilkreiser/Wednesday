# BRIEF: Seat S 172nd, Secuura/Blockchain-S. BOARD SEAT, two small items: (A) one follow-up ticket on the KS board, (B) one comment on Peter's ticket KS-412. PLAN FIRST (read, then ONE plan QUESTION), then WAIT for my written answer before any write.

## model: claude-sonnet-5-5
Routing row C7 (Sonnet drafts, posts only a body the coordinator approved byte for byte). If your pane's model differs, say so in your first mail and write nothing.

No box, code, PR, merge or deploy. Your only writes: the ticket (A) and the comment (B), each only after my written answer. Mark every statement [R] (read today, file named) or [H] (hypothesis).

## WHY YOU
Two ruled cards ask for a board write. REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-172nd/` (new).

## RULED BY KAM, NOT YET IN AN ARTEFACT
Card secuura-pr2318-ownership-check-through-gateway-two-effects-1208 reads status ruled, verbatim: "ruling:  choice='a'  ruled_ts=2026-12-08T14:14:28.880228+11:00".
Option a, verbatim: "[a] Accept both, ticket the budget", detail: "The fix merges with both effects once its check says yes. A follow-up ticket gives the ownership check its own budget at the gateway. The PR text states both effects."
Card secuura-premerge-ack-check-not-enforced-1208 reads status ruled, verbatim: "ruling:  choice='c'  ruled_ts=2026-12-08T14:15:59.003118+11:00".
Option c, verbatim: "[c] Put a comment on Peter's ticket", detail: "A board seat posts the two facts on KS-412 (the switch is unset; unticked PRs show green). Peter is notified by the comment."
Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <card id>` for each; not ruled with the stated choice means STOP and mail for that item.

## ITEM A: follow-up ticket, the ownership check gets its own request budget at the gateway
Idea: today every ownership check by the transfer service counts against one shared gateway budget keyed by sender address, and the sender is always the transfer service [H until you verify]. Want: the ownership check gets its own budget. State Backlog, related to KS-2049. The body says it follows PR 2318 (open, not merged at the time of this brief; gate 450 is checking it).
VERIFY at develop's tip in your own clone (name the commit), each marked [R] or [H]:
1. No per-caller key. The drafter did NOT trace the global limiter's key (`services/api-gateway/src/index.ts`, `trust proxy` at line 113 [R]; machine-caller limiter in `middleware/rateLimitEnforce.ts`, default 100, line 71 [R]). Find the key and say [R] or [H].
2. 300 default: `index.ts` line 490, `RATE_LIMIT_MAX_REQUESTS || (isNonProd ? '10000' : '300')` [R shared checkout]: 300 production, 10000 non-production.
3. 2000 default: `Blockchain/Dev/docker-compose.yml` line 497, `:-2000` with a KS-1374 comment [R]. `docker-compose.production.yml` line 105 holds `:-100` for the same name [R]: reconcile with the card and report.
4. `config/services.ts` line 55 holds another max (60 production, 100 otherwise) [R]: same limiter or another?
5. Whether PR 2318's head sends a forwarding header on the ownership call (the card calls it the build seat's read). Read the PR diff read-only.
Search the KS board for an existing ticket BEFORE creating one (ownership check, gateway, budget, rate limit; include archived and Done). A duplicate is a STOP and a mail.
Create it ONLY after my written answer approves the exact title and body. Read it back; report its id.

## ITEM B: one comment on KS-412 (Peter's ticket)
Read KS-412 whole first; say what it already records.
The comment carries EXACTLY two facts and nothing else: (1) the switch ENFORCE_PREMERGE_ACK is unset on the repository; (2) pull requests whose two boxes are unticked show both 'Pre-merge acknowledged' rows green. No recommendation, ask, other finding or person.
The card says these were REPORTED, NOT checked by Wednesday. Verify BOTH at source, read-only, before drafting:
- File: the workflow `.github/workflows/pr-premerge-ack.yml` in the repository root of the shared checkout [R, 139 lines]. In the drafter's copy: line 54 `ENFORCE: ${{ vars.ENFORCE_PREMERGE_ACK }}` for the Schemathesis job, line 84 for the Akto job, line 113 for the Linear-ticket job; the decision is lines 70 to 75 and 99 to 104: `if [ "${ENFORCE}" = "true" ]` then exit 1, else warning and exit 0. A third job, 'Linear ticket present', reads the same switch [R]; say which rows you saw. Re-read at develop's tip; name the commit and lines.
- Variable: run `gh auth status` first, then list the repository variables read-only as the project's own GitHub identity (launcher sets GH_CONFIG_DIR). A variable you may not list is NOT READABLE, never unset. Organization variables too if readable.
- ONE merged PR by number with unticked boxes and both rows green; quote the check run's warning line. First reports: gate 443 verdict.md line 69 (PR 2313, open at gate time; find a merged one) and S 168th's HANDOVER.md line 11.
If EITHER fact does not verify, post nothing and say so.
Post only after my written answer approves the exact text, byte for byte; read it back; report the comment id. Plain text, one or two short paragraphs, no heading or table.
[R] `comment_s168.py` (path below) REFUSES a ticket assigned to Peter or Stuart unless its key is in HUMAN_OK (it refused KS-1148 so). Read KS-412's assignee; if Peter, say so in the plan. Build and prove your copy with HUMAN_OK EMPTY (the refusal of KS-412 is then one of your proofs); the one-key edit is made ONLY AFTER my written answer, declared and counted, citing that ANSWER. This is MY ruling on the tool's guard, resting on Kam's option c above. Never edit the originals, never post by hand.

## HOW LAST SEATS REACHED LINEAR (find, do not invent)
Python scripts in each seat's `tools/` folder, reading the board key themselves (you never open the credentials file). Copy the newest, re-keyed with counted edits and a diff; prove offline with a positive and a refusal control:
- Filing: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-168th/tools/file_s168.py` (the newest; listed by me, not read) and its ancestor `.../2026-12-07_seatS-164th/tools/file_s164.py` (dry run by default [R, the drafter's read]).
- Comment: `.../2026-12-08_seatS-168th/tools/comment_s168.py` (allow-listed key, approved sha, expected comment count, no at-sign, no double post) and read-back `.../2026-12-08_seatS-168th/tools/strict_s168.py`.
- S 171st and 170th wrote nothing on Linear [R].
Hash checks: bash or python, with a control that reads DIFFERENT.

## ORDER
1. Read this brief and both cards; identity check on your seat name in `5_Project_History/history.md` (zero hits for `seat s 172nd` before you write your entry; non-zero is a STOP and a mail).
2. Read KS-412 whole and search the board (item A).
3. Verify the facts at develop's tip and at source (both items).
4. Build and prove your tool copies offline.
5. ONE plan QUESTION: `[Secuura/Blockchain-S -> Wednesday] QUESTION: plan, budget ticket and KS-412 comment (Seat S 172nd)`, body line 1 exactly `Seat S 172nd`, to Wednesday only: ticket title and body in full, comment text in full, each fact marked [R] or [H], board search words and hits, KS-412's assignee, tools and proofs, the pane statusline figure, launcher warnings VERBATIM. Then WAIT.
6. Write only what the answer approves; read each write back byte for byte.
7. ONE results mail: `[Secuura/Blockchain-S -> Wednesday] STATUS: budget ticket and KS-412 comment (Seat S 172nd)`: identifiers, comment id, read-back result, what did not verify.
8. HANDOVER.md in `REC`, then WAIT. Mail Wednesday only.

## CONTEXT LINES
At 70 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT for a successor.

## STOPS
Any message to a person other than the one approved comment. Any change to KS-412 other than that comment (no state, label, assignee or description edit). Any repository setting change: the switch is NOT to be set. Any box. Production. A card not ruled with the stated choice. A duplicate. An authorization error: report it, never work round it. Anything the tools refuse.

## NOT YOURS
Setting the switch, any PR comment, code change, merge or deploy, any other ticket write. Never open a file in 4_Credentials or 3_Access_Keys; never print a key or token.

## AUTHORITY
Kam's two rulings above and nothing wider, each write only after my written answer. NOT covered: enforcing the check, telling anyone, any other write.

I did not read: KS-412, the KS board, PR 2318, the limiter's key function, any develop tip (code facts are from the shared checkout, develop ref file 0e6479d7b6c0, possibly STALE: re-read in your own clone), the repository variables, any merged PR's check run.

PROVENANCE:
- card A ruled choice a, option a text | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-pr2318-ownership-check-through-gateway-two-effects-1208.txt | read 2026-12-08
- card B ruled choice c, option c text | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-premerge-ack-check-not-enforced-1208.txt | read 2026-12-08
- workflow reads the switch, decides pass or fail | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/.github/workflows/pr-premerge-ack.yml | read 2026-12-08
- 300 default, line 490 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/index.ts | read 2026-12-08
- 2000 default, line 497 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/docker-compose.yml | read 2026-12-08
- machine limiter, default 100 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/api-gateway/src/middleware/rateLimitEnforce.ts | read 2026-12-08
- develop ref of the shared checkout | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/.git/refs/heads/develop | read 2026-12-08
- gate 443 verdict, rows green | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate443-ks1536-gdpr-asks-platform-role-directly/verdict.md | read 2026-12-08
- S 168th record, comment refusal, tool list | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-168th/HANDOVER.md | read 2026-12-08
- comment tool | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-168th/tools/comment_s168.py | read 2026-12-08
- ticket filing tool | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-164th/tools/file_s164.py | read 2026-12-08
- form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS171_ks843_erasure_grace_log_count_readonly.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 14:29
