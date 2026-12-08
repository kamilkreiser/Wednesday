# BRIEF: Seat K 113th, Secuura/Blockchain-K. MERGE seat (Sonnet, routing row C5). PR 2318 (KS-2049 part 1; tier 1; OFF the tip by one commit): ONE plan QUESTION, WAIT, a READY, ONE squash merge on Wednesday's head-pinned GO, the after-merge reads, one STATUS. NO code change, NO body edit, NO push to the PR branch, NO ticket write, nothing deploys.

## RULES THAT GOVERN EVERYTHING (read first)
1. THE HEAD MUST NOT MOVE (gate 450 passed head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a). You fix and push nothing; pr_k112 refuses a body PATCH: keep that.
2. KS-2049 STAYS OPEN (parts 2 and 3 are unbuilt). The squash subject (the PR title, unedited) and message carry no closing word next to the ticket id. You do NOT move the ticket and post NOTHING on Linear; report its state as read. C 73rd's HANDOVER line 35: the message must not carry the sentence "the inheritance attack on KS-2049 is not closed here (KS-2049 PR 2)" from commit 7fe89c8f956b: a reading, not a tested fact that it is no closing keyword.
3. ANY GITHUB REFUSAL of the merge is a halt: ONE QUESTION, refusal text VERBATIM; no retry, no other route, no token change.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Card secuura-pr2318-ownership-check-through-gateway-two-effects-1208, ruled a. Ruling line, verbatim: `ruling:  choice='a'  ruled_ts=2026-12-08T14:14:28.880228+11:00`. Option a label, verbatim: "Accept both, ticket the budget". Detail, verbatim: "The fix merges with both effects once its check says yes. A follow-up ticket gives the ownership check its own budget at the gateway. The PR text states both effects." Nothing else Kam-ruled lands. At boot run decision_queue.sh show on that id; if it is not ruled a, STOP and QUESTION.

## WEDNESDAY'S RULING (coordinator's, NOT Kam's)
The Medium G450-2318-1 and the Lows G450-2318-2 and G450-2318-3 do NOT hold this merge; they go to a follow-up ticket Wednesday routes. You fix none.

## THE GATE
Gate 450, tier 1: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate450-ks2049-pr1-regate-delta/verdict.md` (130 lines). Line 1, verbatim: `PR 2318: GO WITH NOTES (at head 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a; tier 1)`. The READY quotes line 1 with its line count and sha256 (measured). Its scope line leaves the two disclosed effects to Kam's card above.
By the verdict's ids, none a merge condition:
- G450-2318-1 Medium (l.24-28): both docs fragments still call the e2e fixture "written"; tests/api/transfer.api.spec.ts is not in the 17 files. Follow-up ticket.
- G450-2318-2 Low (l.30-33): surviving mutants MD409, MD410, MD451 in the owner read's status split. Follow-up ticket.
- G450-2318-3 Low (l.35-38): surviving mutant MT, timeout 5000 to 600000 ms. Follow-up ticket.
- Notes 1 to 5 (l.40-47), nothing to do: door mutants; tenant needs GATEWAY_VOUCH_SECRET at both ends; mock-endpoints interceptor; test-token path; MEN and M4a equivalent.
- NOT TESTED (l.112-116): bicep compile, ruff, Node 24, the empty SECUURA_API_URL cell, a live stack, Azure ingress, the limiter in process. NOT RUN (l.98-102): the four platform suites live, the Python fixture, a live non-default tenant, hook legs 3, 4, 8 (13 of 16, not a pass). You run no suite.
- Merge-tree (l.93): `merge-tree --write-tree origin/develop head` rc 0, tree 1e468c6f; refs/pull/2318/merge (4bc41657), same tree. You measure all 40 hex.
- Body pin: 8688 bytes, sha256 62f2549e033e88c3c6e57fb31c87cd7bb66dcfcfc4c1b02167066bac898aca19 (verdict l.7). The live body must have it and be `cmp` equal to C 73rd's `pr_body_readback.md`; a difference is a QUESTION.
- Checks (l.105-110): 22 rows, 4 red (Akto, k6, Playwright, Code Security Gates), each also red on develop. State the rows YOU see; no waiting, re-run or ticking.

## THE ROW (Wednesday read each today; you re-read on GitHub, read-only; any difference is a STOP and a QUESTION)
PR 2318 (Secuura/Distributed_Secuura): open, not merged, not draft, mergeable true, unstable; head as above; base develop; 12 commits, 17 files; develop tip 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3 (K 112th's squash of PR 2316; its one parent 4525dd2183c57d02892ce1d4d1175eee15f997c1 is the PR's merge base). Title (the squash subject, unedited): `Refs KS-2049: only the owner on the document's record may open a simple, sale or corporate transfer`. OFF the tip by one commit: the expected squash tree is your merge-tree result, not the head's tree.

## CONTEXT RULES
- Read K 112th's HANDOVER.md WHOLE (57 lines) and DECLARED.md, then C 73rd's HANDOVER.md (45 lines).
- NO `cd`; zsh rules (`GID` is reserved); never `rm` (`mv -n`); keys only inside python. Launcher warnings F-02 (no SSH identity) and KS-907 are known: pass the deploy key per command, no git in the shared checkout, any launcher warning verbatim in the plan mail. Reuse clone `worktrees/s-k108-base`; builders' clones untouched. No `POST /api/seen`.
- BUDGET (K 112th: 46 at plan, 56 after READY, 62 after MERGED): PLAN by 40 percent. At 70 percent on the pane statusline: stop, HANDOVER.md, ONE STATUS, WAIT.

## IDENTITY
Seat K 113th; REC `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatK-113th/`. `/usr/bin/grep -i -c` over the project's history.md: 'seat k 113th' must be 0, control 'seat k 112th' at least 1 (drafter read 0 and 1). Own entry guard: heading BEGINNING `## <date> - Seat K 113th`. Mail (Wednesday only, no at-sign): `[Secuura/Blockchain-K -> Wednesday] <KIND> ... (Seat K 113th)`, body line 1 exactly `Seat K 113th`. Kinds: QUESTION, READY, MERGED, STATUS, WRAP; K 112th's mail tool may refuse STATUS: grep it, say what it accepts in the plan.

## STEPS
1. BOOT: preflight verbatim; ordinal; identity (gh config and ghx both kksecura); ls-remote equal to the pins; card check; live PR and body pin. SCANS with positive controls, hits with line numbers: (a) closing word (fix, fixes, fixed, close, closes, closed, resolve, resolves, resolved) followed directly, after only colon or spaces, by KS-digits or hash-digits: over live title and body 0, control `Fixes KS-1 and closes #2` reads 2. (b) who-decided scan (Kam, ruling, ruled): a decision of Wednesday's attributed to Kam is a QUESTION. Read KS-2049 read-only via ks_states (ticket 2049), else say not read.
2. RE-KEY K 112th's kit (its `tools/` and `evidence/`, the K 112th form, which is off-tip) by COUNTED derive (112 to 113; PR 2316 to 2318; KS-1148 to KS-2049; gate 446 to 450; folder `gate450-ks2049-pr1-regate-delta`; paths 3 to 17; pins), pre-edit copies, ast checks. DROP the body tool, dryrun and body_edit json. Report each break; keep its whole-output merge change. Merge file: the squash line after the last line beginning `if PIN == "` (find it with a control): `QA gate 450 GO WITH NOTES (tier 1, head 82a2f2c0a24c); merge GO pinned to 82a2f2c0a24c.` (87 bytes; sha256 begins 1b1652ecfeb8 by the drafter's printf; count yours). Say whether the real call can fire twice.
3. OFF-TIP PROOF (before the plan): (a) API list of commits between merge base and develop: exactly ONE, 2ce4a5aa; its paths against the PR's 17; a shared path is a QUESTION. (b) `merge-tree --write-tree` in BOTH orders on live develop and head: rc and tree; EQUAL to each other and to GitHub's merge ref tree (gate: 1e468c6f), NOT the head's tree. Any inequality is a QUESTION.
4. PLAN: ONE QUESTION, topic `plan confirmation`: preflight; re-key breaks; real call once; squash line bytes and sha256; the squash message whole, closing-word proof (control caught); body pin; scan hits; red checks; off-tip findings. WAIT.
5. READY: pins; FULL expected tree; squash subject and line; body bytes and sha256; the GO form re-keyed (TIER 1, gate 450, NO waiver, KS-2049) whole; verdict line 1, line count, sha256; KS-2049's state; live check rows. WAIT for Wednesday's GO, which must quote the verdict's line 1 and name the 40-hex head and develop. Check its `Squash subject:` and `Squash line:` by program before `run`.
6. MERGE ONCE via after_go (go gate, re-pin, tree check, mergeable poll, dry, real), only if at your own read just before it the head is 82a2f2c0a24c654ee1fa1411fd2c0b62fac30f7a, develop is the GO's pin, PR open and mergeable, body at the pinned sha256. Else STOP, ONE QUESTION. Delete no branch. Verify: ONE parent equal to the develop pin; squash tree equals the merge-tree result and merge ref tree (say how compared); 17 files, blobs equal to the head's. MERGED mail: squash sha (40 hex), merged true, tree compare, KS-2049 as you read it (a move is the FIRST line), whether the head branch still exists. Never run after_go a second time.
7. AFTER-MERGE READS, GET only, new `develop_runs_k113.py` (prove by grep with a control it has no write verb): develop's new tip, its check runs and conclusions against the gate's reds; poll about every five minutes for a bounded forty minutes. An unpredicted red is REPORTED, not acted on. ONE STATUS with the readings, then WAIT. WRAP only on Wednesday's word: HANDOVER.md (FINAL BLOCK first, TRAPS MET AT 113), DECLARED.md, history.md entry at the TOP (guards 0 to 1, pre-edit copy), wrap mail, KS-2049 read once more. No vault commit.

## TRAPS (K 112th HANDOVER)
l.24 gh output cut to 200 characters (keep the whole-output change). l.25 derives missed lower-case ids and old PR numbers: read derived files. l.26 merged's template was wrong for this row: read each mail text. l.27 readings went as a QUESTION for lack of a kind: use STATUS. l.28 verify_merged's "body recorded at boot" label: pin unchanged here. l.29 context ran 46 at the plan. Re-read develop at READY and before the merge.

## AUTHORITY
Kam's open-ended rule: we approve and merge our own TESTED Platform K work after the QA gate at head (renewed to the end of Sunday 2026-12-13), plus the card above. NOT covered: any deploy (each Kintsugi deploy is its own card), demo, production, message to a person, Linear write, waiver, CI re-run.

I did not read: EXPIRING-GRANTS.md, the board, GitHub, the PR diff, job logs, KS-2049, K 112th's DECLARED.md and tools.

PROVENANCE:
- K 112th's brief, the form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatK112_merge_pr2316.md | read 2026-12-08
- K 112th's GO form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatK112_GO_pr2316.md | read 2026-12-08
- K 112th's record | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatK-112th/HANDOVER.md | read 2026-12-08
- gate 450 verdict, whole | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate450-ks2049-pr1-regate-delta/verdict.md | read 2026-12-08
- Kam's card, ruled a | /private/tmp/claude-501/s/397672131680/scratchpad/card_secuura-pr2318-ownership-check-through-gateway-two-effects-1208.txt | read 2026-12-08
- C 73rd's record | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-73rd/HANDOVER.md | read 2026-12-08
- PR body, 8688 bytes | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatC-73rd/pr_body_readback.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | SELFCHECKSTAMP
