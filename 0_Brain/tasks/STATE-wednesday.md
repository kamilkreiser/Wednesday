---
type: seat-state
seat: wednesday
written: 2026-12-09 07:52:45 AEDT
block_bytes: 4001
block_sha256: 50b9f0ee5deaaf36b16f8da2a1f31456e3e9c03a315ac157bb4feef4729b2c61
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM: no messages on 9 Dec (kam_rulings_today.sh 06:59:50; newest live row 8 Dec 16:29:33). His last words (8 Dec evening): Opus not Fable; carry on with Alpine; Friday off; keep working through the Secuura tickets.
- MODEL: Opus. Friday off. EVERY brief_and_launch.sh call carries SEAT_MODEL_ENV=claude-opus-5-5 (the Blockchain launcher falls back to claude-opus-5 at line 711; ledger row 9 Dec). Verify argv --model after launch. send_brief.sh for an ANSWER needs --kind answer.
- demo-pk: batches 1-8 SWAPPED GREEN. Batch 9 (anchoring) BUILT (D 127th, verified at source: latest 3592328f2d2aab47..., rollback = running 0f2b322518fe), NOT SWAPPED: D 128th stopped (DB via pgbouncer), D 129th stopped (postgres local socket wants a password; no SQL ran; IF1_step1.out read). Kit ready in REC129 (seven sha256s, my yes in 2026-12-09_seatD129_ANSWER_batch9_swap_yes.md); any route changes inflight and needs a new yes.
- CARD secuura-demo-pk-anchoring-inflight-read-needs-db-password-1209 (posted, HTTP 201; note entry 07:52): rec a (container's own stored password, read only, in-container), b swap without the check, default c (anchoring waits, batch 10 auth proceeds). On a: a fresh D seat re-keys REC129's kit with mode P2 (sh -c PGPASSWORD from the container's own env, never printed), a control that it fails closed, new QUESTION, yes.
- No seats on the floor (D 127th, 128th, 129th panes closed).
- Morning card wed-morning-plan-1209 posted. stale_card_escalate: 0 over 48 h.
- Tools: brief_and_launch.sh, send_brief.sh, inbox_digest.sh in fleet/; safe_push.sh "<msg>" [paths], decision_queue.sh (add --override-prior-rulings is a bare flag, reason in the BLUF), note_entry.sh in tools/; pane_close.sh (--live-ok), wake_ack.sh in fleet/cockpit/. Never cd. Never grep -r the fleet folder. No unquoted equals separators.
- git: stash@{0} holds launcher boot digests + rules card stamps (kept).
- NEXT ORDINALS: K 115th, C 76th, U 42nd, S 175th, D 130th; gate 453.
- USAGE: weekly 89%. Linear (07:00): started 6, unstarted 22, backlog 109; lesson-label zero unvalidated. Note 2026-12-09.md.

## FIRST WORK
- kam_rulings_today.sh (the anchoring card); inbox_digest.sh --inbound; tmux panes.
- D 130th: batch 10 (auth, alone) BUILD brief on 2026-12-09_seatD127_demo_pk_batch9_build.md's form (plan first, no swap). Read PLAN row 10 and section 2's auth KS keys, and history.md's top heading, first. Anchoring's latest stays unused; batch 10's build must not touch anchoring.

## OWED
- Cards OPEN with Kam: the anchoring in-flight card above; secuura-pr2318-gateway-line-reaches-every-versioned-documents-call-1208 (rec a -> K 115th merge brief); secuura-develop-four-red-ci-jobs-fix-1208 (rec a -> S 175th); secuura-demo-app-db-password-is-repo-default-1208 (rec b); secuura-demo-pk-ks1695-counts-before-originate-1208 (gates batch 11); wed-morning-plan-1209.
- KS-843 ruled a: rides the next Kintsugi round, own deploy card.
- TICKET to file: kyc holds about 61 .env.local names its source does not read.
- Scoreboard rows (D 109th-129th, U 41st, older); G451-2317 follow-up ticket; sig-json ticket.
- Not done: 8 Dec retro; weekly consolidation + audit note; INDEX.md + history skim; ledger archive (3c); rules index row for the 9 Dec model ledger row. Seat panes' azure field reads a tenant id, not looked into.

## OPEN CARDS
- OPEN: anchoring in-flight password, PR 2318 gateway line, CI, DB password, counts, morning plan.
- Ruled, NOT YET DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-pr2318-ownership-check-through-gateway-two-effects-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every deploy is carded first. demo-pk: each later batch on my licence (card secuura-demo-pk-full-round-plan-report-1208 = a). A comment or ticket that reaches Stuart or Peter is Kam's.
