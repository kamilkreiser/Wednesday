# DRAFTER REPORT — Seat S 146th board-close round 2 brief
Drafted 2026-11-30 (clock from `date`: 06:19Z / 17:19 AEDT). Drafter has NO Linear/GitHub access; every ticket/PR fact below is READ FROM FILES on disk (S 145th's records), not from the board. The brief commissions a seat to verify them at source.

## FACTS OF THIS COMMISSION I MEASURE DIFFERENTLY (named first, per the ledger)
1. **"The S 136th lesson" — I could not locate it.** The commission cites it as the read-budget rule (whole-ticket reads above ~10, or code reading, are their own round). I grepped `0_Brain/learnings/` and found no file named for S 136; the batching lesson I found is `2026-09-18_minimise-gate-duplication-batch-them.md`, which is about gate duplication, not read budget. I **carried the bound unread** and anchored it instead to what IS on disk: `P145/HANDOVER.md` left 115 Pile-4b tickets explicitly unread-whole as a later round (lines 24, 268-269). The bound stands either way; the seat need not resolve the citation. Marked CARRIED-UNREAD in the brief's PROVENANCE.
2. **The commission's "~77 + 11".** VERIFIED exact, not approximate: `P145/HANDOVER.md` point 4 (first) lists **77** KS numbers (newest-phrase-routed) and point 4 (second, a duplicated heading number) lists **11** (older-phrase-routed). The "~12 named close-calls" = 6 live-check/deploy + 4 gate-note + 2 leftovers-ticketed = **12 exactly** (point 3), with **KS-2075 held out** (Peter). So the batch I propose is 12, not "~12".
3. **The commission says "183-in-187".** VERIFIED: `P145/HANDOVER.md` line 10 — In Progress 187 before S 145th's four closes, 183 after. I carried 183 as the post-S145 figure and told the seat to measure its own (STEP 1).
4. Everything else in the commission that I could check against disk (the Done id, the HOLD on KS-2272, the v3 comment text, the mover's comment+move-only nature, the four completed-type states) matched what I read. No other divergence found.

## THE ORDINAL
**S 146th, confirmed free.** Folder test: `2026-11-30_seatS-145th` and `_seatS-144th` exist under `BCH/5_Project_History`; **no `seatS-146th`**. history.md `/usr/bin/grep -i -c`: 'seat s 146th' **0**, 'seat s 145th' **1**, 'seat s 144th' **1**, impossible-needle 'seat s zzz9th' **0** (positive controls hit). The brief tells the seat to re-run both.

## THE BATCH I PROPOSE, AND WHY
**12 named close-calls, read WHOLE + verified at source, as the entire round** (STAMP Q4 default). Rationale: (a) they are S 145th's own curated, highest-signal set — the only Pile-4b tickets it flagged with a specific reason rather than a bare phrase; (b) 12 whole Linear reads + 12 GitHub PR verifies, no code reading, sits at the read-budget boundary the commission names, so it is one honest round and explicitly excludes the 77+11 phrase sweep and the Pile-4a build list (those are later rounds); (c) they split by closability — 4 gate-note-only (the KS-1927/1970 shape S 145th already closed, strongest), 2 leftovers-appear-ticketed (the KS-2287 shape; KS-2316's PRs 2288/2290 were never verified), and 6 live-check/deploy-only (weakest — a deploy owed is arguably "open", so these likely STAY Pile 4). Not all 12 will close; the plan QUESTION reports which pass and which stay. Wednesday can trim to the 6 surest or to 10; a widen past ~12 is a second round.
**Budget figures stated in the brief:** plan QUESTION by context ~40 percent (read-heavy, front-loaded), HANDOVER at ~65 percent, with a hard STOP if whole-reads near the context budget (remainder → round 3).

## THE OPEN STAMP CHOICES (defaults set; Wednesday's to confirm)
- **Q1 Model** — default claude-sonnet-5-5, row C7, set at launch.
- **Q2 Close comment text** — default the S 145th v3 BLUF verbatim ("Moved to Done on 30 Nov 2026 under the product owner's standing direction to close merged and gated work by evidence…"), per-ticket PR n + squash sha filled, each frozen by its own sha256.
- **Q3 Authority for the closes** — default: ride the standing grant (line 17 "close… by evidence"); LICENCE is the gate, no per-batch Kam nod.
- **Q4 The batch** — default the 12 named close-calls; 77+11 and Pile-4a are later rounds.
- **Q5 KS-2272 orphan filing** — default: filed THIS round (one issueCreate on the LICENCE); KS-2272's own close is NEXT round. This is the main structural choice: the orphan-filing is in-round, the KS-2272 close is not.
- **Q6 New ticket state + shape** — default: a non-started triage state read live (Backlog/Todo, never In Progress/completed); plain factual title, no client human, no at-sign; body = BLUF + the leftover's exact source wording + PR 2266 sha + KS-2294/KS-2267 ruled out; no relation mutation (KS-2272 link noted in body text only) unless the LICENCE names one.
- **Q7 State-uniqueness drift** — default STOP + one QUESTION if Done matches more than once or no clean non-started state exists.

## KEY DERIVED-WORK CALL FLAGGED TO WEDNESDAY
`move_s145.py` has only two mutation constants (commentCreate, issueUpdate) and **refuses any other mutation document** (lines 27, 29, 59-60) — it **cannot create a ticket**. So the orphan filing needs a NEW tool the seat derives, `filetk_s146.py` (one issueCreate, team id from .env, title+body+stateId from the LICENCE, idempotency guard, read-back, at-sign/person-name refusal), read whole and sha256-pinned in the LICENCE like the mover. The brief specifies it (STEP 2 item 9, STEP 3 W3). Also flagged: a board CREATE is not literally "close/merge/archive", so the create rests on Wednesday's explicit filing ruling (`2026-11-30_S145_answer_plan.md` line 9) + the LICENCE, not the grant wording alone.

## RULED BY KAM, NOT YET IN AN ARTEFACT (quoted)
The standing board grant is Kam's, from `0_Brain/tasks/EXPIRING-GRANTS.md`: line 17 *"Please close and merge and archive what you can. That looks like great progress."* (RENEWED 2026-11-29, "Renew both to Sun 6 Dec", "only merged and gated work, closing by evidence"; ENDS Sun 2026-12-06) and line 48 *"Start with the in review and in progress. complete, merge, archive"* + *"for the next 1-2 weeks… until the board is clear"* (RENEWED 2026-11-27, "Renew to Fri 4 Dec, old In Progress column first"; OUTER READ Fri 2026-12-04). Live today (2026-11-30). The KS-2272 filing is Wednesday's direction under that grant.

## PROVENANCE (every relative path says whose tree; all absolute paths below ls-confirmed to exist)
- The two grant rows (verbatim, renew dates, "closing by evidence") | /Volumes/DevMASTER/WEDNESDAY/0_Brain/tasks/EXPIRING-GRANTS.md lines 17, 48 | read 2026-11-30 (sed -n; grep -i + positive control) — quoted
- HOLD on KS-2272 + Wednesday's filing ruling | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_S145_answer_plan.md lines 9-10 | read whole 2026-11-30 — quoted
- v3 close comment BLUF + Done id 759719c0-… | .../2026-11-30_S145_answer_v3.md line 6; .../2026-11-30_S145_licence.md lines 7-12 | read whole 2026-11-30 — quoted
- 12 close-calls, sub-classes, KS-2075 held, 77+11 deferral, Pile-4a list, 4 completed-type states, In Progress 183/187, KS-2272 orphan | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-11-30_seatS-145th/HANDOVER.md lines 10,13,35,261,265-269,272 (this is S 145th's tree) | read whole 2026-11-30 — read by drafter
- move_s145.py sha256 e1d0f6ade3898a55ecca4a1e335af169c718cc8df812d0879acbc23995aad0a3; two mutation constants + refuse gate (lines 27,29,59-60); DONE_ID (25); completed-type note (109) | .../2026-11-30_seatS-145th/tools/move_s145.py (S 145th's tree) | grep + shasum -a 256 2026-11-30 — read by drafter
- run_s145.py sha256 a30c20a0fc9b2ec2a8e442921a7ba63de888fd6fa6a102fad437b6154da3779c; lin_s145.py sha256 e45f6470cd18d9714063da0f1909cc3319ce16d270205f66828ae15d93637549 | same tools/ folder | grep + shasum 2026-11-30 — read by drafter
- Model routing row C7 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/specs/model-routing.md line 97 | read 2026-11-30 — quoted
- Payment lesson (exclude word list) | /Volumes/DevMASTER/WEDNESDAY/0_Brain/learnings/2026-11-30_platform-k-payment-work-is-retired-payments-go-through-platform-s.md | ls-confirmed, not re-read whole (carried from S 145th brief's quoting) — carried-unread
- Ordinal | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/ + history.md | grep -i -c, ls 2026-11-30 — measured by drafter
- S 145th brief (structure modelled on) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatS145_board_sort_and_close.md | read whole 2026-11-30 — read by drafter
- CARRIED-UNREAD: "the S 136th lesson" — no learnings file found for S 136 (see divergence 1)

## SELF-CHECK
Re-read the brief end-to-end | 2026-11-30 | the drafter. Resolved: (1) "close by evidence" vs the 6 live-check/deploy close-calls — brief states a deploy owed is OPEN unless not a precondition of the ticket's Done, so those likely stay Pile 4; (2) a board CREATE vs a grant worded "close/merge/archive" — create rests on Wednesday's named ruling + LICENCE, flagged; (3) KS-2272 held vs scope — this round files the orphan only, KS-2272's close is next round; (4) batch vs read-budget — bounded to 12, 77+11 and 4a explicitly out, hard STOP on context; (5) move_s145 cannot create — new filetk_s146 specified. The brief is 30,690 bytes (29.97 KB, under 30 KB). Nothing else found.

## STAMP BLOCK (defaults as set in the brief)
Model claude-sonnet-5-5 row C7 · batch = the 12 named close-calls · Done target id 759719c0-11e9-4f6e-b643-54eadcd91018 (and no other state) · KS-2272 orphan FILING is IN this round (its close is NOT) · close comment = the S 145th v3 BLUF verbatim, per-ticket PR+sha filled. Wednesday's STAMP wins over every line.
