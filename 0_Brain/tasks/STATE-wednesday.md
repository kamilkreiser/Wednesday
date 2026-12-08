---
type: seat-state
seat: wednesday
written: 2026-12-09 07:54:53 AEDT
block_bytes: 3876
block_sha256: 30d548d894bbfe6dfaca71f94a146d9470d3ac137d991c0cff9190a6fc3e1d09
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM 07:53-07:54 on the board (kam_rulings_today.sh): "please action" on Stuart's forwarded KS-2425 (read-confirm verb: originate/src/lifecycleActions.ts LIFECYCLE_EVENT_ACTIONS + anchoring/src/anchorSchema.ts ACCEPTED_LIFECYCLE_VERBS, OpenAPI regen, VOCABULARY.md; then Kintsugi and demo-pk). Six cards ruled a, all in the store now: anchoring in-flight (stored password, read only), morning plan, demo DB password (ticket, then change with a deploy round), four red CI jobs (file tickets and fix), KS-1695 counts (proceed). His 8 Dec words stand: Opus not Fable; Alpine; Friday off.
- MODEL: Opus. EVERY brief_and_launch.sh call carries SEAT_MODEL_ENV=claude-opus-5-5 (the Blockchain launcher falls back to claude-opus-5 at line 711). Verify argv --model after launch. send_brief.sh ANSWER needs --kind answer.
- demo-pk: batches 1-8 SWAPPED GREEN. Batch 9 (anchoring) BUILT (latest 3592328f2d2aab47..., rollback = running 0f2b322518fe, StartedAt 2026-11-16T23:55:34.67427735Z), NOT SWAPPED (D 128th: DB via pgbouncer; D 129th: postgres wants a password, no SQL ran). Kit in REC129 (seven sha256s; my yes 2026-12-09_seatD129_ANSWER_batch9_swap_yes.md).
- No seats on the floor. Floor idle since 07:52; start work at once.
- Tools: brief_and_launch.sh, send_brief.sh, inbox_digest.sh in fleet/; safe_push.sh "<msg>" [paths], decision_queue.sh (add --override-prior-rulings bare flag, reason in BLUF; --delivered ID ARTEFACT), note_entry.sh in tools/; pane_close.sh (--live-ok), wake_ack.sh in fleet/cockpit/. Never cd. No unquoted equals separators.
- git: stash@{0} holds launcher boot digests + rules card stamps (kept).
- NEXT ORDINALS: K 115th, C 76th, U 42nd, S 175th, D 130th; gate 453.
- USAGE: weekly 89%. Note 2026-12-09.md.

## FIRST WORK
- D 130th: batch 9 SWAP on MODE P2 (Kam's card = a). Brief on 2026-12-09_seatD129_demo_pk_batch9_swap.md's form: re-key REC129's kit; inflight P2 = psql inside secuura-postgres with sh -c 'PGPASSWORD="$POSTGRES_PASSWORD" exec psql -w ...' (the container's own env; never printed, never on a Mac or box command line, never in a file); same four SQL lines, IF_TOTAL control; Mac controls that the P2 command carries no value and fails closed; a STOP if the variable is unset or auth fails. Licence line names the card. Then mark the card delivered.
- Then: the auth build (draft 2026-12-09_seatD130_demo_pk_batch10_build.md, renumber to the next D ordinal, re-stamp from date, add Kam's card to RULED BY KAM).
- KS-2425 "please action": a build lane (K or C) on originate + anchoring; ask what it means for batch 9 (anchoring image built without the verb) and batch 11 (originate): card Kam if it changes the round.

## OWED
- Deliver the five ruled cards: anchoring P2 (D 130th brief); morning plan (the day's work); DB password (file the ticket, a deploy round card); CI four red jobs (S 175th: file tickets, fix lane); KS-1695 counts (batch 11 gate).
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-pr2318-ownership-check-through-gateway-two-effects-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a. OPEN with Kam: secuura-pr2318-gateway-line-reaches-every-versioned-documents-call-1208 (rec a -> K 115th merge brief).
- TICKET: kyc holds about 61 .env.local names its source does not read. Scoreboard rows (D 109th-129th). 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c).

## OPEN CARDS
- OPEN: PR 2318 gateway line.
- Ruled today, NOT YET DELIVERED: the five above.

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every deploy is carded first. demo-pk: each later batch on my licence (card secuura-demo-pk-full-round-plan-report-1208 = a). A comment or ticket that reaches Stuart or Peter is Kam's.
