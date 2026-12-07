# BRIEF: Seat S 160th, Secuura/Blockchain-S. BOARD seat (Sonnet, as the two board seats before it today; the nearest routing-table row is C7, where Sonnet drafts first and the coordinator approves every text). One READ-ONLY census of the KS board to choose the NEXT BUILD LANES. Reads and one plan mail only: no Linear write, no code, git, PR, merge or deploy until Wednesday's licence mail.

Marks: [R] read by the drafter (source in PROVENANCE), [C] carried from a named record, not re-read, [N] not established. Every board fact below is [C] or [N]: the drafter had no Linear access.

Kit: Seat S 159th's `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-159th/tools/` (lin, find, show, gh, ghq, readback, latest, inbox, mail_send, among 16 files; the drafter listed them, opened only `gh_s159.py` and `ghq_s159.py` heads) and its HANDOVER.md [R]. Re-key by counted derive, pre-edit copies kept, ast check, allow-lists re-aimed, expected mention count 0. Whether the kit's find/lin tool paginates is [N]: you check it before any count.

## CONTEXT RULES
- Open NO memory note. Read this brief once; read S 159th's HANDOVER.md; open nothing else whole.
- Long outputs to files in your record folder; read back counts, rc and needed lines only. At 75 percent context on the pane statusline write HANDOVER.md and mail one line to Wednesday.
- NO `cd`; zsh rules; never `rm` (`mv -n`); keys only inside python, never printed; no git in the shared checkout; no clock typed by hand.
- CODE SOURCE: the shared checkout on disk is weeks stale: never read code from it. Read code only from GitHub, by sha, read only, as the project identity: S 159th's `gh_s159.py` [R head] reads `Secuura/Distributed_Secuura` at one pinned ref (env `S159_REF`, re-key it to yours: pin develop's tip sha once, say it in the plan). Its token comes from `gh auth token` under `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config`, read inside the process, never printed. Verbs in its docstring: commit, tree, grep, dockerfiles, runs. The tree call has a truncated flag: report it. Use `ghq_s159.py commits PATH` for the last commits on a path.

## model: claude-sonnet-5-5
If your pane's model field reads anything else, say so in your first mail.

## IDENTITY
Seat S 160th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-160th/`. Ordinal [R: /usr/bin/grep -i -c over history.md, 2026-12-07]: 'seat s 160th' 0, control 'seat s 159th' 1; re-run it. Mail to Wednesday only: `[Secuura/Blockchain-S -> Wednesday] <KIND> ... (Seat S 160th)`, body line 1 `Seat S 160th`. No at-sign anywhere in any text you write.

Boot: save preflight output to a file and read its warnings; any warning goes verbatim into the plan mail.

## WHY YOU EXIST (see RULED BY KAM below)
Kam wrote on the live board at 2026-12-07 17:48:29: 'thanks.  Keep working through the secuura tickets'. Wednesday's reading: it restates the standing board-clearing grant and adds no new limit. The plan mail names these words as the reason for the lanes.

## AUTHORITY (register rows, read by the drafter in `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`)
Line 11 [R], row 'WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED; every Kintsugi deploy is its own card first'. EXPIRES cell: END OF SUNDAY 2026-12-13, which is Wednesday's reading (option b names no date). Scope cell, exact:
"Secuura/Blockchain KS board. RENEWED with their earlier limits: the close, merge and archive row (given 2026-11-25) and the board-clearing row (given 2026-11-06), both marked DEAD below: Done and archive by evidence for merged, gated work with nothing open; merges of gated PRs under the TESTED row; build lanes on tickets with real work left, each behind its QA gate. **NOT RENEWED: the DEPLOY grant (given 2026-11-23) stays DEAD. No Kintsugi deploy starts without its own card ruled by Kam.** Unchanged and his: demo (Stuart's nod), production, money, messages to people, irreversible steps; tickets waiting on Stuart, Peter or Kam are carded."
Line 15 [R], row 'WEDNESDAY: CLOSE ON MERGE for 2 weeks (Secuura): merged and gated work goes to Done without waiting for Kintsugi', to END OF MONDAY 2026-12-14. Requires: fix merged on develop, QA gate passed at the merged head, nothing else open on the ticket, not payment, no Peter/Stuart/pending-Kam wait. A ticket whose own scope names a live run on a box as its acceptance stays open (Wednesday's reading).
DEPLOY GRANT IS DEAD: no deploy, no box command of any kind. This seat does NOT hold the grant: Wednesday does; you propose, she licenses.

## RULES
Reads only until the licence. NO write to Linear (no state change, comment, label, archive, new ticket, relation) before a licence mail from Wednesday naming sha256 values for each text. No message to any person (Stuart, Peter). Searches carry a positive control for every zero. Board searches match substrings in title, description and comments [C, S 159th doubt 8]: an owner worded differently can be missed; say so. If the verdict or a ticket differs from this brief, the ticket wins and you say where.

## THE WORK
**1. Census, paginated.** Count KS tickets by state with a paginated query (follow the page cursor to the end; state the page size, the number of pages and that the cursor ended). NEVER quote a capped first-N as a total. Cross-check the sum of states equals the total, and keep archived tickets out of the counts unless you say you included them. Save the raw result to a file.
**2. Four piles.** Take every In Progress ticket, every Todo ticket and the top of Backlog by priority (state the cut: priority and how many). CONTEXT GUARD (the coordinator's): the In Progress column held about 200 tickets on 27 Nov by the register's row; first pull id, title, state, priority, labels, updatedAt and relation counts for ALL of them by program into a file and sort from that; deep-read a ticket only when its pile is not clear from those fields, and say in the plan how many you deep-read and how many you sorted from the fields alone (those are marked UNREAD-IN-FULL). Where you deep-read, read the ticket's description, relations, comments, subscribers, assignee and its history for state moves. Sort into:
(a) FINISHED, CLOSABLE BY EVIDENCE: fix merged on develop and gated, nothing else open on the ticket. Per ticket: merge sha, the gate number, the line of the gate verdict, any other open item. PROPOSE the closure in the plan; do not do it.
(b) DUPLICATES: ticket pairs with the one that owns the item.
(c) WAITING on Stuart, Peter or Kam (or a card of Kam's): name the waiter and the line that says so.
(d) REAL WORK LEFT that an agent can build.
**3. Lane proposal from pile (d): 3 to 5 BUILD LANES, code-disjoint BY DIRECTORY.** Per lane: ticket id; the ticket's scope sentence quoted; the service directory or directories it will touch (the ticket and develop's tip by sha, read through the reader tool); the foreseeable overlap with EVERY other lane (pairwise, say 'none' where none); whether it needs a running stack or Docker (Wednesday opens Docker Desktop for a lane that needs it, see the register row 'WEDNESDAY: may open Docker Desktop', line 10 [R]; seats never start it); a tier guess for its QA gate; and anything that makes it NOT agent-actionable (needs Kam's decision, a secret, a human click, a box). Shared directories that every service touches (`packages/shared`, lockfiles, `.github`, root configs) count as overlap: name them.
**4. EXCLUDED from lanes; state each exclusion in the plan and name any ticket you drop for it:**
- Platform K payment/billing work (retired by Kam 2026-11-30 [C, the commission's date; register line 15 [R] says only 'Platform K payment is retired']).
- Anything that needs the Kintsugi box, demo, demo-pk or production: Seat D 98th (lane Secuura/Blockchain-D, a pane beside yours) holds the Kintsugi round k48 now: it is measuring, and it changes the box after the coordinator's GO. Nothing else touches a box, and you do not read, mail or tap that seat.
- Anything under `services/anchoring` or `services/security` while that round is open.
- KS-2396 [C]: open only for its deploy and a message that is Kam's.
- Tickets waiting on Stuart, Peter or Kam; KS-1148 and KS-1138 [C, S 158th/159th handovers: Wednesday routes those to Kam].
- Workflow edits under `.github/workflows` that a ticket marks as Kam's.
- KS-2404, KS-2405 [C]: filed today as Backlog by S 159th (gate 438 leftovers; Akto stale pin); judge them like any other ticket, but they touch CI and Akto files: say if either needs a box or a workflow edit.

## ORDER
Boot, ordinal, preflight; census; piles; code reads for the lanes; then ONE plan QUESTION mail to Wednesday: subject `[Secuura/Blockchain-S -> Wednesday] QUESTION: census and next lanes (Seat S 160th)`. Body sections: Context (1 to 3 lines and the file paths of your raw census files) / Census counts by state, with page size, pages and the cursor-ended statement / the four piles by ticket id (pile (a) with merge sha and gate number per ticket) / the lane proposal / Exclusions applied / Meanwhile (`waiting; no Linear write`) / Needed-by. State your context percent. Then WAIT: re-check the inbox every ~3 minutes, do not poll faster. If no licence after ~15 minutes, do nothing further: a Linear write is never done on silence. A licence mail names which closures or lane tickets are licensed; do exactly that, read back byte-equal, STATUS mail after. WRAP on Wednesday's word (history.md entry at the top, HANDOVER, DECLARED), listing every ticket changed, the census files and every doubt.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- Kam, live board 2026-12-07 17:48:29, verbatim: 'thanks.  Keep working through the secuura tickets'. Lands in: the plan mail (named as the reason for the lanes). Wednesday's reading: restates the standing board-clearing grant (register line 11), no new limit, no new date. Not yet in the register; Wednesday carries it.

## OUT OF SCOPE
Any code, test, fragment or PR edit; any PR comment; any deploy; any box, demo, demo-pk or production contact; setting priority, assignee, label or project; archiving; messages to people; the Kintsugi k48 round; Platform K payment; any ticket not found by your census.

PROVENANCE:
- row 'close, merge and archive, and clear the Secuura board, RENEWED' is at line 11, EXPIRES END OF SUNDAY 2026-12-13, scope cell quoted | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md line 11 (grep -n confirmed) | read 2026-12-07
- row 'CLOSE ON MERGE for 2 weeks (Secuura)' is at line 15, END OF MONDAY 2026-12-14, conditions listed | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md line 15 (grep -n confirmed) | read 2026-12-07
- Docker Desktop row at line 10, opened by Wednesday only | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md line 10 | read 2026-12-07
- ordinal counts 'seat s 160th' 0, 'seat s 159th' 1 | /usr/bin/grep -i -c over /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07
- S 159th filed KS-2404 and KS-2405, closed KS-2400, doubt 8 on substring searches, KS-1148 owns shell suites | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-159th/HANDOVER.md lines 1 to 29 | read 2026-12-07
- S 158th filed KS-2402 and KS-2403, KS-2393 closed, kit names | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-158th/HANDOVER.md lines 1 to 12 | read 2026-12-07
- reader tool: pinned ref via S159_REF, token from gh auth token under the project gh config, read only, verbs commit tree grep dockerfiles runs | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-159th/tools/gh_s159.py lines 1 to 25 | read 2026-12-07
- ghq tool offers commits PATH and pr_created N | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-159th/tools/ghq_s159.py lines 1 to 12 | read 2026-12-07
- Seat D 97th measured Kintsugi on 7 Dec, no box change, round not run | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md lines 1 to 3 | read 2026-12-07
- model brief form and the plan-QUESTION-then-wait pattern | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatS159_board_ks2400_close_followups.md | read 2026-12-07
- routing row C7 text (client-facing ticket comment: Sonnet drafts first) and the Sonnet model id | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/specs/model-routing.md line 97 and /Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/models_latest.json | read 2026-12-07
- Seat D 98th launched on the Kintsugi round, pane Secuura/Blockchain-D | the coordinator's own launch output and tmux read | read 2026-12-07
- ordinal re-run by the coordinator: 'seat s 160th' 0, control 'seat s 159th' 1 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-07

COORDINATOR'S STAMP: drafted by a Sonnet drafter; this brief and its DRAFTER-REPORT read WHOLE by the coordinator, who changed four places (line 1's routing words, the model section, the context guard in THE WORK 2, the k48 exclusion line) and added three provenance lines. NOT read by the coordinator: Seat S 159th's kit, its HANDOVER.md, the board. The 200 figure is the register's of 27 Nov, not a count of today.

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 18:12
