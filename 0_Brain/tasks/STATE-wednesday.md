---
type: seat-state
seat: wednesday
written: 2026-12-09 06:58:30 AEDT
block_bytes: 3600
block_sha256: b57cb2d38934e52eb27a957607b08864b7b6ae6a3b78e9dbeb8947043cd607aa
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM: no messages on 9 Dec (kam_rulings_today.sh at 06:01:05; newest live row 8 Dec 16:29:33). His last words (8 Dec evening): Opus not Fable; carry on with Alpine; Friday off; keep working through the Secuura tickets.
- MODEL: Opus. Friday off.
- demo-pk: batches 1-8 SWAPPED GREEN (batch 8 verified at source 06:44). Rollback tags pre-20261208d17 kept.
- D 127th (pane %606) has my YES (pushed 79c62826a8, sent 06:57): batch 9 BUILD, anchoring alone, tag d17b9, kit batch_build 3fc34d8f, buildlaunch ba424a51, b9 4aadfcee. Expect its STATUS: verify at source (b9_run BATCH_RUN_END failed=[], K.out stops=0, new latest != 0f2b322518fe, container still on 0f2b322518fe with StartedAt 2026-11-16T23:55:34Z). Then its wrap, pane_close, and the D 128th batch 9 SWAP brief.
- SWAP BRIEF (D 128th) must decide: (1) the in-flight read, a read-only DB query on demo (anchor_store, status pending/submitted/submitting, simulated false, want 0) at STEP 1, before swap_one and after the watch; PLAN line 135 requires in-flight 0 before the swap, so it rests on the round licence; database named first, URL never printed; (2) ks535_svc arm for anchoring: 18 names sha16 1099aeb269ac62f0, ONE change REDIS_URL 3a41b51dd4ec1615 -> 0e2aea4d17c21f84, chain sha16s unchanged, plus the existing ks535_read arm; (3) OTHERS excludes anchoring only, FP0 re-read; (4) Integration ready log count at least 1. Its proposal is in REC127/HANDOVER.md.
- Morning card wed-morning-plan-1209 posted (HTTP 201).
- Tools: brief_and_launch.sh, send_brief.sh, inbox_digest.sh in fleet/; safe_push.sh, decision_queue.sh, note_entry.sh in tools/; pane_close.sh, wake_ack.sh in fleet/cockpit/. Never cd. Never grep -r the fleet folder. Never sed hash output.
- git: stash@{0} holds launcher boot digests + rules card stamps (kept).
- NEXT ORDINALS: K 115th, C 76th, U 42nd, S 175th, D 128th; gate 453.
- USAGE: weekly 88%. Linear (05:03 read): started 6, unstarted 22, lesson 0 validated. Note 2026-12-09.md.

## FIRST WORK
- kam_rulings_today.sh; inbox_digest.sh --inbound; tmux panes (%606 D 127th building).
- D 127th STATUS and wrap; then the D 128th swap brief (form: 2026-12-09_seatD126_demo_pk_batch8_swaps.md).

## OWED
- Cards OPEN with Kam: secuura-pr2318-gateway-line-reaches-every-versioned-documents-call-1208 (rec a -> K 115th merge brief); secuura-develop-four-red-ci-jobs-fix-1208 (rec a -> S 175th); secuura-demo-app-db-password-is-repo-default-1208 (rec b); secuura-demo-pk-ks1695-counts-before-originate-1208 (gates batch 11); wed-morning-plan-1209.
- KS-843 ruled a: rides the next Kintsugi round, own deploy card.
- TICKET to file: kyc holds about 61 .env.local names its source does not read (STRIPE_SECRET_KEY, POSTGRES_PASSWORD, REDIS_PASSWORD among them).
- Scoreboard rows (D 109th-127th, U 41st, older); G451-2317 follow-up ticket; sig-json ticket.
- Not done: 8 Dec retro; weekly consolidation + audit note; INDEX.md + history skim; ledger archive (3c).

## OPEN CARDS
- OPEN: PR 2318 gateway line, CI, DB password, counts, morning plan.
- Ruled, NOT YET DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-pr2318-ownership-check-through-gateway-two-effects-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every deploy is carded first. demo-pk: each later batch on my licence (card secuura-demo-pk-full-round-plan-report-1208 = a). A comment or ticket that reaches Stuart or Peter is Kam's.
