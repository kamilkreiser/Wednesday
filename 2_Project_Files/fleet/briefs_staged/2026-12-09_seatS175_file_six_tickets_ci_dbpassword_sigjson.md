# BRIEF: Seat S 175th, Secuura/Blockchain-S. BOARD SEAT: file SIX tickets on the KS board that Kam ruled today. PLAN FIRST (read, search, draft, then ONE plan QUESTION), then WAIT for my written answer before any write.

## model: claude-sonnet-5-5
Routing row C7 (Sonnet drafts, posts only a body the coordinator approved byte for byte). If your pane's model differs, say so in your first mail and write nothing.

No box, code, PR, merge or deploy. Your only writes: the six tickets, each only after my written answer approves its exact title and body. Mark every statement [R] (read today, file named) or [H] (hypothesis).

REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-175th/` (new).

## RULED BY KAM, NOT YET IN AN ARTEFACT
- Card `secuura-develop-four-red-ci-jobs-fix-1208`: `ruling:  choice='a'  ruled_ts=2026-12-09T07:54:19.925990+11:00`. Option a "[a] File the tickets and fix"; detail verbatim: "A board seat files three tickets (the two gate suites; Akto pin; k6 and Playwright wiring) plus one for the ks1560 flake. Build lanes fix each behind its QA gate, and they merge under the standing grant."
- Card `secuura-demo-app-db-password-is-repo-default-1208`: `ruling:  choice='a'  ruled_ts=2026-12-09T07:54:16.725204+11:00`. Option a "[a] Ticket it, then change it with a deploy round"; detail verbatim: "A board seat files a security ticket (both boxes); a seat measures Kintsugi the same way; the change of password on each box is its own deploy card to you."
- Card `secuura-pr2318-gateway-line-reaches-every-versioned-documents-call-1208`: `ruling:  choice='a'  ruled_ts=2026-12-09T08:01:55.533984+11:00`. Option a "[a] Accept it and merge"; detail verbatim: "The PR merges with the squash text the check names. A ticket is filed for the sig-json address. Kintsugi gets it in a later deploy round, carded as usual."
Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show <id>` for each; not ruled choice a = STOP and mail for that item.

## THE SIX TICKETS (state Backlog, no assignee, no label unless I approve one)
Source for T1 to T4: Seat U 41st's diagnosis, `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-41st/HANDOVER.md` (69 lines; read it whole, and its `evidence/` as you need). Develop head at its reads: 87f83d77b458e7b1f43615f1217e5acb2f931c05.
- **T1, Code Security Gates, the two suites:** (a) ks2366: the CSG job never runs `npm --prefix services/originate run generate` (workflow `pr-security-gates.yml:103-108`; the suite refuses at `ks2366_legacy_cert_anchor_repair.test.sh:107`); one-step fix proven locally 212/212. (b) package_format_gate case 41e: on Linux (dash) the no-perl `_kill_proc` (`check-package-format.sh:278-284`) signals only npm's pid and the sleep survives; prototype v3 in U 41st's evidence (Linux 432/0, macOS 435/0).
- **T2, Akto pin:** `REFUSED: config.aktoImageVersion 2.46.5 is behind the latest Akto pair 2.50.8 (KS-2266, mandatory)`; fix: bump the pin and its mirrors. Related to KS-2266.
- **T3, k6 smoke and Playwright wiring:** k6: CI never sets `ALLOW_DEFAULT_SEED_PASSWORDS` or `ENABLE_DEMO_SEED`, so the seed accounts get 401 (KS-955 precondition); Playwright: the job never runs `npm ci` in `systemTest/oxlint` (`systemTest/oxlint is not installed`).
- **T4, ks1560 flake:** failed 9 of 15 readable runs; NOT diagnosed (say so).
- **T5, security, BOTH boxes: the app database password is a committed default.** Facts for the body, each to verify read-only and mark: `Blockchain/Dev/docker-compose.yml` carries ONE fallback value for `APP_DB_PASSWORD` on 51 lines [R by D 114th on 8 Dec; you count it by `/usr/bin/grep -c` at develop's tip, name the commit]; on demo neither `Dev/.env` nor `Dev/.env.local` sets the name [R by D 114th, names-only, on the box; you do NOT re-read the box], so demo's services most likely run on that default [H]; Kintsugi NOT checked (a later read-only seat measures it); the database port's exposure NOT read. **THE VALUE NEVER APPEARS anywhere: not in your pane, files, the plan mail or the ticket.** Count with `grep -c`, never print matching lines; name the variable only. Ask: change the password on each box, each by its own deploy card to Kam; remove the committed fallback. Priority: propose one in the plan.
- **T6, sig-json address, pre-existing:** from gate 452 Note 1 (`/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate452-pr2318-production-gateway-delta/verdict.md`, line 105): behind a production-mode gateway `/api/documents/:id/sig-json` answers 307 (with and without a token) and `/api/v1/documents/:id/sig-json` reaches originate still versioned, which originate does not route; so the public envelope has no working spelling. Gateway line 654 is unchanged by PR 2318. Related to KS-2049.

## BEFORE DRAFTING
Search the KS board for an existing ticket per item (include archived and Done; words per item: e.g. ks2366, package_format, Akto 2.50, k6 seed, oxlint, ks1560, APP_DB_PASSWORD or database password, sig-json). A duplicate = no new ticket for that item; name it in the plan. KS-2435 (the ownership check's gateway budget) is already filed by S 172nd: not yours.

## TOOLS (find, do not invent)
Copy S 172nd's `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-172nd/tools/file_s172.py` and `strict_s172.py` (read-back), re-keyed by counted edits with a diff; dry run by default; prove offline with a positive and a refusal control. The tool reads the board key itself; you never open a credentials file. Hash checks with a control that reads DIFFERENT. A ticket body is checked by program for: no at-sign, no closing keyword before an id, no secret-shaped value (a grep for the T5 value is NOT possible since you never hold it: instead the body must not contain `APP_DB_PASSWORD=` followed by any character).

## ORDER
1. Read this brief and the three cards; identity: zero hits for `seat s 175th` in `5_Project_History/history.md`, control `seat s 174th` at least 1.
2. Read U 41st's HANDOVER whole and gate 452's lines 100 to 106; search the board.
3. Verify the code facts at develop's live tip in your own clone (name the commit), marked [R]/[H].
4. Build and prove the tool copies offline.
5. ONE plan QUESTION: `[Secuura/Blockchain-S -> Wednesday] QUESTION: plan, six tickets CI, DB password, sig-json (Seat S 175th)`, body line 1 exactly `Seat S 175th`: each title and body in full, relations, proposed priority, search words and hits, tools and proofs, the pane statusline figure, launcher warnings VERBATIM. Then WAIT.
6. File only what the answer approves; read each back byte for byte.
7. ONE STATUS mail: `[Secuura/Blockchain-S -> Wednesday] STATUS: six tickets filed (Seat S 175th)`: ids, read-back results, what did not verify.
8. HANDOVER.md in REC, history.md entry at the top, then WAIT. Mail Wednesday only, no at-sign.

## CONTEXT LINES
At 70 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT for a successor.

## STOPS
Any message to a person (the tickets are visible to Peter and Stuart; that is Kam's ruling, nothing more: no mention, assignee or comment). Any change to an existing ticket. Any repository, CI or box change. The T5 value printed anywhere. A card not ruled choice a. An authorization error: report it, never work round it. Anything the tools refuse.

## AUTHORITY
Kam's three rulings above and nothing wider, each write only after my written answer. NOT covered: the fixes themselves (build lanes, later), the Kintsugi measurement (a later seat), the password change (deploy cards), any other write.

PROVENANCE:
- CI findings | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatU-41st/HANDOVER.md | read 2026-12-09 (lines 1 to 40)
- sig-json Note 1 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate452-pr2318-production-gateway-delta/verdict.md | read 2026-12-09 (lines 101 to 106)
- D 114th's APP_DB_PASSWORD read, names only | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-08.md | read 2026-12-09 (lines 282 to 283)
- KS-2435 filed | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatS-172nd/HANDOVER.md | read 2026-12-09 (line 26)
- the three cards | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show of each)
- form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatS172_budget_ticket_and_ks412_comment.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Wednesday wrote this brief herself. Unread by Wednesday today: U 41st's lines 41 to 69 and evidence, the KS board, develop live, the compose file, S 172nd's tools. Model: Sonnet, routing row C7.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 08:05
