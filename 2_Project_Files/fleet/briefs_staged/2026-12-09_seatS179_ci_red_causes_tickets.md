# BRIEF: Seat S 179th, Secuura/Blockchain-S. BOARD SEAT: search, then DRAFT up to FOUR tickets (one draft per ticket) for the causes that keep develop's CI red after PR 2324 and PR 2325; send me the drafts; FILE each ONLY after my approval of its exact hashes.

## model: claude-sonnet-5-5
Routing row C7 (Sonnet posts only a body the coordinator approved byte for byte). If your pane's model differs, say so in your first mail and write nothing.

No box, code, PR, merge, CI re-run or deploy. Your only writes: new tickets, as Backlog, no assignee, no label, no relation, after my approval. No comment on any existing ticket.

REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-179th/` (new).
Form and tools to reuse: Seat S 178th's record (`2026-12-09_seatS-178th/`: HANDOVER, drafts, filing and strict read-back tools); if it is missing, S 177th's. Re-key names and paths by counted edit; one draft and one filing call per ticket.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- secuura-develop-four-red-ci-jobs-fix-1208: "a — File the tickets and fix" -> must land in each filed ticket (one line naming the card id and that Kam ruled it on 2026-12-09)
  The live board prints it as: `07:53 [live] | Decision secuura-develop-four-red-ci-jobs-fix-1208: a — File the tickets and fix`. Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-develop-four-red-ci-jobs-fix-1208`; if it does not read choice 'a', STOP and mail me.

## WHERE DEVELOP STANDS (facts for every ticket; [R] read by me or the named seat, [H] hypothesis)
- develop = S2 `8442581e69de45b1968aaf9a06cff3dfed122bd2` (PR 2325's squash on S1 `040e68e3872bf4aa0f0995e210d80bbdf903d653`, PR 2324's squash). [R, my GitHub read after 01:11Z]
- Checks at S2, from Seat K 118th's STATUS (01:11Z): Code Security Gates red on two shell suites; k6 smoke red at "Upload performance reports" only ("Enforce Performance result" now passes); Playwright red at the unit suite, 4 of 455 failing; Akto red (not in this brief); Schemathesis, image build, Migration green. [R by K 118th; you re-read the S2 run's jobs by GET and name the run ids]

## THE FOUR CAUSES (one ticket each, unless your search finds an open ticket that already covers it: then NO draft, name that ticket in your mail)
1. k6 report upload EACCES. Gate 454 C5a: k6 writes its log from the container through `--log-output=file=` into the bind mount (`k6_docker.ts:260,362,388`); the workflow comment gives the container uid as 12345; upload-artifact cannot open `smoke-k6.log`. File owner and mode NOT TESTED. Latent: reached only now that k6 runs. [R gate 454; re-read the S2 job log for the EACCES line and give its line number]
2. Playwright unit `slot-required.test.ts:51` fails on CI, passes on a Mac. Gate 454 C5(b), cause from code: the first `it` runs before `afterEach` (line 42) deletes `CI`; `assertSlotNamedForLocalTarget` returns when `isCi(process.env.CI)` (`slotRequired.ts:86-87`); runners set `CI=true`, so slot 1 never throws on CI. Smallest fix named by the gate: clear `CI` before the first cell (`beforeEach`). Not run. [R gate 454; you confirm the two failing slot-required cells in the S2 log]
3. Shell suite `ks1560_private_path_suites_link_jq` flaky (14 passed, 1 failed at S1; red again at S2). Gate 454 note G454-2324-3, hypothesis NOT TESTED: `links_jq` pipes into `grep -q` under `set -o pipefail` (ks1560 lines 17, 45-48); an early grep exit can SIGPIPE `sed`, failing a file that really links; fits the offender set changing between runs. The gate marks it "for KS-2405". KS-2405 is the package_format_gate failure [H: read KS-2405 first]. If KS-2405's own text already covers ks1560, NO draft; else a new ticket that names KS-2405 in its text. [R gate 454; S1 log read by me, FAIL line and "14 passed, 1 failed"]
4. Two rate-limiter catalogue cells in the Playwright unit suite. Gate 454 C5(b): inputs `proxy.ts:680` (`rateLimit({`) and `limiter-catalogue.ts:92,105` (`sourceLine: 575`) are the same on develop as on the PR; develop's CI never reached test:unit before. K 118th calls them "KS-983 rate-limiter catalogue cells" [H: read KS-983 and say whether it is open and covers a stale sourceLine]. If an open ticket covers it, NO draft.

Each ticket text: what fails (job, step, the log line at S2 with run id), the cause as the gate states it with its marks, what is NOT TESTED, the smallest fix where the gate names one (as a proposal, not an instruction), and Kam's card line. No at-sign anywhere, nothing addressed to or naming Stuart or Peter, no key or token. Propose a priority for each (the job stays red until it is fixed).

## ORDER
1. The card check above. Read S 178th's HANDOVER and tools.
2. Read KS-2405 and KS-983 (state, title, description). Search the KS board for each cause (words per cause, e.g. EACCES, smoke-k6, k6 upload; slot-required; ks1560, link_jq; limiter catalogue, sourceLine), including Done and archived, with a control that finds a known ticket. A duplicate = no draft for that cause, named in your mail.
3. Read the S2 runs' job logs (by GET) for the lines each ticket cites; name run and job ids and line numbers.
4. Draft each ticket's title and body into REC/drafts/. ONE QUESTION mail, topic `approve ticket drafts, CI red causes`: each draft whole, sha256 of title then body per draft, the search results, the logs read, the proposed priorities.
5. On my GO naming each draft's two hashes: file those drafts only, read each back with the strict tool (title=True body=True), ONE STATUS mail with the KS ids. Then HANDOVER, history.md entry, wrap mail, WAIT.

## CONTEXT LINES
At 70 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT for a successor. If the four drafts will not fit, send the ones done and say which are left.

## STOPS
Any message to a person. Any change to an existing ticket (no comments, no state, no relation). Any repository, CI or box change; no ssh. A key or token value printed anywhere. A hash that differs from my GO. The card not ruled choice a. An authorization error: report it, never work round it. Anything the tools refuse.

## AUTHORITY
Kam's ruling above and my approval of each draft, nothing wider. NOT covered: the fixes themselves (build lanes, later, each behind its QA gate); Akto; closing or editing KS-2449, KS-2451, KS-2405 or KS-983.

PROVENANCE:
- card fix-1208 printed as ruled a at 07:53 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/kam_rulings_today.sh | read 2026-12-09 (whole output at 11:29:58)
- develop S2, its parent S1 and tree | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-09.md | read 2026-12-09 (my gh api read, the 12:12 entry)
- checks at S2, step names, 4 of 455 | /private/tmp/claude-501/s/183379360072/scratchpad/k118_status.txt | read 2026-12-09 (whole, K 118th STATUS 01:11:44Z)
- C5a EACCES cause, C5(b) slot-required and limiter causes, notes G454-2324-3, G454-2325-1, G454-2325-2 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate454-pr2324-pr2325-ci-lanes/verdict.md | read 2026-12-09 (lines 123-138 whole, note lines 192-199 by grep)
- ks1560 at S1: FAIL line and 14 passed, 1 failed | /private/tmp/claude-501/s/183379360072/scratchpad/csg_147936651198.log.clean | read 2026-12-09 (lines 1644, 1659, 4585-4589)
- form, tools, model row C7 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatS178_blockfrost_shutdown_ticket.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. Written by Wednesday herself, no drafter. Unread by Wednesday: KS-2405, KS-983, the KS board, the S2 job logs, S 178th's tools, the code lines the gate cites. Model: Sonnet, routing row C7.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 12:14
