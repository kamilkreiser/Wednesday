# BRIEF: Seat S 159th, Secuura/Blockchain-S. BOARD seat (Sonnet). One round of Linear filings and reads on the KS board after gate 438 and the merge of PR 2308 (KS-2400). Tickets only: no code, git, PR, merge or deploy.

Your kit is Seat S 158th's: `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-158th/tools/` and its HANDOVER.md. Re-key by counted derive, pre-edit copies kept, ast check, allow-lists re-aimed, expected mention count 0.

## CONTEXT RULES
- Open NO memory note. Read this brief once, then the gate 438 verdict (lines 26 to 135) and `body_reread.md` in `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate438-ks2400-apk-pg-client-guard/`. Nothing else whole.
- Long outputs to files; read back counts, rc and needed lines only. S 158th reached 55 percent context before its writes: state yours in the plan mail.
- NO `cd`; zsh rules; never `rm` (`mv -n`); keys only inside python; no git in the shared checkout; no clock typed by hand.

## IDENTITY
Seat S 159th; record folder `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-159th/`. Ordinal [W: /usr/bin/grep -i -c over history.md]: 'seat s 159th' 0, control 'seat s 158th' 1; re-run it. Mail to Wednesday only: `[Secuura/Blockchain-S -> Wednesday] <KIND> ... (Seat S 159th)`, body line 1 `Seat S 159th`. No at-sign anywhere in any text you write.

## RULES (all of them)
Tickets only. No message to any person (Stuart, Peter). No change to a ticket that waits on Stuart, Peter or Kam, except the KS-2400 case in item 3. Search the board for an existing ticket before each new filing, each search with a positive control for every zero; if a live ticket owns the item, propose a comment there (or nothing) and file nothing. Each write (filing, comment, state change) is plan-first: mail ONE plan QUESTION with the search results and controls, each full text with byte count and sha256, the dry runs; WAIT for Wednesday's licence naming the sha256 values; then one real write, read back byte-equal. If a person other than the board account is subscriber, assignee or mention target on a ticket you would comment on, STOP and QUESTION (item 3 says how that applies to KS-2400). On new tickets leave priority, assignee, label, project and relation empty unless the licence names one, except the link in item 1. The verdict wins over this brief; say where they differ.

## THE WORK

**1. One follow-up ticket related to KS-2400: gate 438's leftovers plus the base-image-watch finding.**
Source: verdict.md, G438-2308-2 to -6 (lines 35 to 97). For each quote id, severity, file and line, and the gate's smallest change:
- G438-2308-2 (Medium, suite misses mutants): six of 16 mutants survive all 18 cells (G1, G2, G7, G8, G9, G16 in the verdict's table). Smallest change: cells for client 17; server 16; `--repository=` after add; the `--mount=...apk` form; a substring-only list line; docker run rc 125.
- G438-2308-3 (Medium, latent false passes, none in the tree today): option arguments before `add` (P21 to P23) and files outside the find at lines 151 and 152 (F3 to F6). Smallest change: let the option words before add consume the next word, and widen the find to `-iname '*dockerfile*' -o -name Containerfile`.
- G438-2308-4 (Medium, restore rule keyed to a path): `RESTORE_DOCKERFILE` is a literal (line 42); probes R4 and R2 pass. Smallest change: fail if any source other than demo-service calls `pg_restore`.
- G438-2308-5 (Low, `--live` passes on an empty rc-0 answer). Smallest change: the probe prints `RESOLVED` and the guard requires that line.
- G438-2308-6 (Low, "may not read" understates): pg_restore 16.16 refuses an 18.7 archive, rc 1. Smallest change: "may not read" to "cannot read (archive 1.16)" (body and fragment; the PR is merged, so say the fragment is the live text).
ADD to the SAME ticket the base-image-watch finding (U 31st's figures, unchecked): `scripts/base-image-watch.sh --self-test` rc 12 (case 7) on `mongo:7.0.48` (`systemTest/akto/docker-compose.yml` line 272, KS-2266) and `aktosecurity/akto-puppeteer-replay:1.51.3_latest` (same file line 364, KS-1609); no hook leg runs the self-test. Confirm file and line yourself by the GitHub contents API, read only, at develop's tip, and say what you confirmed. G438-2308-1 saw the same rc 12 (verdict line 30); it is CLOSED (body_reread.md line 6) and not filed.
Owner search first (`apk-packages`, `check-apk-packages`, `base-image-watch`, `self-test`, `pg_restore`, `Containerfile`, with controls). An item with a live owner drops out of the body and is named in the plan. Relate the ticket to KS-2400 (the relation only).
The gate's Notes (-7 to -10) are NOT filed. Read them only to check none is an open defect, and say so in the plan. (-10 names one: stale list lines go unnoticed, no reverse check; judge it and say.)

**2. CI suites red on PR 2308's head and on develop.** All figures are "reported, unverified by Wednesday at the log" unless stated.
(a) Performance suite (k6 smoke) never starts: the two seeded logins answer 401, seed variables unset in CI (KS-955 precondition; body_reread.md lines 10 to 16, job log 146427333514).
(b) Akto suite refuses to start: `config.aktoImageVersion 2.46.5 is behind the latest Akto pair 2.50.3 (KS-2266, mandatory)` (body_reread.md line 17, job log 146427333605).
(c) Playwright suite fails: oxlint not installed (G438-2308-9). 'Playwright suite' is also completed failure on develop's squash.
(d) Code Security Gates: 6 of 135 shell suites fail on the head (K 104th; a subset of develop's seven).
NOT in this item: Dependency Audit (owned by KS-1148 item (a), Seat S 158th's finding).
For each of (a) to (d): search the board for an owner with controls; read the failing job's log once (read only, as kksecura; the logs endpoint needs `--allow-escape-sequences`) on the develop squash's run where one exists, else on PR 2308's head; state what was measured and what was not. Then propose in the plan: nothing where a live ticket owns it (or a comment there, subject to the person-subscriber STOP rule), and ONE new ticket for the unowned ones together. So at most two tickets this round.

**3. Close KS-2400 on its merge (own licence, last).** Authority: register row 'WEDNESDAY: CLOSE ON MERGE for 2 weeks (Secuura)' in `/Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`, to the END OF MONDAY 2026-12-14. Read KS-2400 live first (state, priority, subscribers, relations, comments) and report any change from: In Progress, not archived, one comment, PR 2308 attached (K 104th, read only, 06:18:22Z). Set no priority, assignee or label; do not archive.
You may close ONLY if ALL hold, each verified by you at the time:
- PR 2308 is merged on develop: squash `efe2a42553e30b419ce16526cafbe67345c92254`, tree `8ae625dd8bdda9da70b037db10196a98064148a8`, one parent `43507b009dfcaa3e92f97ca76760feff470f8c6a`.
- The gate passed at the merged head: verdict.md line 1 is NO GO at head `61f82b55836bd02fb321a944234981f3a4fc561b` for ONE body sentence; body_reread.md line 1 is `PR 2308: GO WITH NOTES (at head 61f82b55836bd02fb321a944234981f3a4fc561b; tier 1)` after it was fixed. Compare the PR's head at merge and the squash tree with these. On any difference: no close, QUESTION.
- Nothing else is open on the ticket: item 1's ticket, filed and read back first, carries the leftovers.
- The ticket's own text names no live run on a box as its acceptance. If it does, it stays open: QUESTION.
- No wait on Peter, Stuart or Kam.
Evidence: develop's check run 146439620046 'build / Build + push platform images (fresh)' on the squash is completed success (the same check on the parent `43507b009dfc`, run 146392907875, is completed failure) and its job log shows the pk-ci-originate image pushed at the squash's tag. Re-read both yourself. NOT deployed anywhere: say so, and that the Kintsugi deploy follows as a round.
STUART: Stuart is a SUBSCRIBER on KS-2400 and wrote its one comment (2026-12-07T03:45:01Z: a slot with no platform-k images cannot come up). This is known, so you do NOT stop on that subscriber for KS-2400 alone. Write the closing comment for him as reader, in the form `## BLUF`, `## Recommendation` (or 'No action needed'), `## Detail`; facts only, no question to him, no promise of a date, no at-sign. Propose the full text with byte count and sha256 in the plan. Wednesday licenses it byte for byte, or holds it for Kam; do what the licence says (the state change may be licensed without a comment). Seat U 31st's earlier draft (`.../2026-12-07_seatU-31st/mail/ticket_comment_draft.md`, 898 bytes) is STALE (pre-merge): do not post it; mine it for facts only.

## ORDER
Boot, reads and searches first; ONE plan QUESTION covering every proposed write; licences; then item 1's ticket, item 2's ticket (if any), then the KS-2400 close (own licence). STATUS mail after the writes. WRAP on Wednesday's word (history.md entry at the top, HANDOVER, DECLARED), listing every ticket filed or changed and every doubt.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- None for this round's writes. The authority is in the register: the CLOSE ON MERGE row (item 3) and the row 'WEDNESDAY: close, merge and archive, and clear the Secuura board, RENEWED' (his tap b on card secuura-grants-reask-after-stop-1206, live board 2026-12-07 09:50:55), both in EXPIRING-GRANTS.md.

## OUT OF SCOPE
Any fix of code, tests, fragments or PR bodies; any PR comment; the Kintsugi deploy; setting priority, assignee, label or project; archiving; messages to people; any reply to Stuart beyond the licensed comment; KS-2396; KS-1148 and KS-1138 (Wednesday routes those to Kam); Dependency Audit; any ticket not named here or found by your owner searches.

PROVENANCE:
- gate 438 findings and line 1 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate438-ks2400-apk-pg-client-guard/verdict.md lines 1 to 12 and 26 to 135 | read 2026-12-07
- body re-read GO WITH NOTES, k6 and Akto causes | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate438-ks2400-apk-pg-client-guard/body_reread.md lines 1 to 20 | read 2026-12-07
- merge facts, CI reds | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatK-104th/mail/wrap_k104.txt lines 1 to 21 and HANDOVER.md (final block) | read 2026-12-07
- base-image-watch self-test finding and Seat U 30th's search | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-31st/mail/06_ready.md line 20 | read 2026-12-07
- Stuart as subscriber and his comment; KS-1148 and KS-1138 own other items | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatS-158th/HANDOVER.md lines 1 to 35 | read 2026-12-07
- stale comment draft | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatU-31st/mail/ticket_comment_draft.md | read 2026-12-07
- CLOSE ON MERGE row, valid to END OF MONDAY 2026-12-14 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md line 14 (start of row only; the RENEWED row and tap b carried from the commission, not re-read) | read 2026-12-07
- PR 2308 merged, squash efe2a42553e3, tree 8ae625dd8bdd, one parent 43507b009dfc | Wednesday's read on the GitHub API as kksecura, 2026-12-07 06:17:22 UTC (carried from the commission, not re-read; K 104th's HANDOVER agrees) | read 2026-12-07
- develop checks: run 146439620046 success on the squash, run 146392907875 failure on the parent, pk-ci-originate pushed at the squash tag; 'Playwright suite' completed failure on the squash | Wednesday's read on the GitHub API as kksecura, 2026-12-07 06:22:37 UTC (carried from the commission, not re-read) | read 2026-12-07
- ordinal counts 'seat s 159th' 0, 'seat s 158th' 1 | Wednesday's /usr/bin/grep -i -c over history.md (carried from the commission, not re-run) | read 2026-12-07
- drafter was a Sonnet in-session agent; report beside this file, suffix _DRAFTER-REPORT.md | both read whole by Wednesday, who checked by grep -n that the tokens of items 1 and 2 stand at verdict.md lines 44 to 133, body_reread.md lines 6 to 17 and K 104th's HANDOVER.md line 48 | read 2026-12-07
- 'a subset of develop's seven' (item 2 d) | verdict.md line 117, read by Wednesday | read 2026-12-07

SELF-CHECK: re-read end-to-end for contradictions | 2026-12-07 17:29
