---
type: seat-state
seat: wednesday
written: 2026-12-09 11:11:37 AEDT
block_bytes: 4137
block_sha256: 8ae664efe6d4f1cd01341f0bced6800a5d281852ed7d8618feee217dbc8038d2
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM today: last read 10:40:16 (kam_rulings_today.sh); newest his 10:23:17, Blockfrost card = a (delivered: KS-2455). Usage 94 percent (gate pane read), renews about 4 d; a guide (his card wed-usage-94pct-renews-sunday-1110 = c), hard stop 100.
- D 132nd %648 (Opus 5.5, ctx 58, wake acked): k51 STOPPED, box untouched; waits on Kam's card secuura-kintsugi-k51-wider-set-1209 (a all four, b verb only, c hold). On his ruling, D 132nd re-keys the kit to a HANDOVER (stop 70) and a fresh D seat runs it on my GO; on c it wraps.
- GATE 454 DONE, read whole: line 1 PR 2324 GO WITH NOTES at 5e7b2ec2af2a45450dd8e35874ebd6d34bf221fd; line 2 PR 2325 GO WITH NOTES at 714add3f782b8faf5fb01c4760d3593ebcab4c0d; no Major or Medium; both merge to tree ec3175cc in either order. Squash messages in its B2 (Refs KS-2449 ... (#2324), Refs KS-2451 ... (#2325); body Refs only; no Co-Authored-By at-sign). Pane %660 closed.
- MERGE: an in-session drafter writes briefs_staged/2026-12-09_seatK117_merge_pr2324_pr2325.md from K 116th's form. Next: read it WHOLE, stamp (COORDINATOR'S STAMP + SELF-CHECK from date), launch K 117th by brief_and_launch.sh with SEAT_MODEL_ENV=claude-opus-5-5 (read models_latest.json), pane model field read after; then its plan/GO by the K 116th GO form. Ticket states KS-2449 and KS-2451 unchanged by the merge seat.
- BLOCKFROST: KS-2455 filed (Backlog p2); Kam told demo is on Preview too. Migration build is a later lane; provider choice is Kam's.
- demo-pk: batches 1-9 swapped; batch 10 (auth) BUILT, NOT swapped, HELD until demo has mail.
- TOOLS: decision_queue.sh, note_entry.sh, chat_reply.sh, safe_push.sh in tools/; send_brief.sh, brief_and_launch.sh, wed_build_seat.sh, inbox_digest.sh in fleet/; pane_close.sh, cockpit.sh, wake_ack.sh in fleet/cockpit/. Gate launch: cockpit.sh add "QA/gate<N>" "bash '<fleet>/wed_build_seat.sh' '<lane>' '<lane>/COMMISSION.md' <model id>". Paste every clock from date. Never cd.
- NEXT ORDINALS: K 117th, C 79th, U 43rd, S 179th, D 133rd; next gate 455.

## FIRST WORK
- K 117th merge brief: read whole, stamp, launch, GO; after both merges read develop and both squash commits at GitHub.
- kam_rulings_today.sh: his ruling on secuura-kintsugi-k51-wider-set-1209; mail D 132nd the ruling with its pane ctx figure.

## OWED
- New tickets to route (board seat S 179th, one draft per ticket, my GO by hashes): k6 report upload EACCES on smoke-k6.log (gate 454 C5a); slot-required.test.ts line 51 failing on CI (gate C5b: first cell runs with CI=true; fix clears CI in beforeEach); ks1560 flake (gate G454-2324-3 SIGPIPE hypothesis, for KS-2405); Prisma engine same-host fetch (G454-2324-1: PRISMA_SCHEMA_ENGINE_BINARY or a pinned sha256); plus undeclared test-only deps in gateway and transfer; k6 DEGRADED BOOTSTRAP_ADMIN_PASSWORD; Schemathesis informational 401.
- Ledger row: the 10:27 S 178th brief named the card as the source of dates it does not carry; this seat's two typed SELF-CHECK clocks; a cd at boot.
- Schemathesis: check the pinned version against 4.33.1 (unserved operations counted as passed); told Kam.
- Demo mail D seat (card secuura-demo-pk-mail-setup-1209 = a), after D 132nd; then batch 10 swap; then demo-pk's batch with PR 2318 + PR 2323.
- KS-2452 DB password seat; worktrees/s-c77-mrg quarantine; KS-1695 counts into batch 11 brief.
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.
- Scoreboard rows; 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c).

## OPEN CARDS
- secuura-kintsugi-k51-wider-set-1209 (open). Ruled, not delivered: secuura-kintsugi-deploy-corrected-set-1209 = a; secuura-demo-pk-mail-setup-1209 = a; secuura-develop-four-red-ci-jobs-fix-1208 = a (gate 454 GO WITH NOTES both; merges next).

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every Kintsugi deploy is carded first. demo-pk: each later batch on my licence. A ticket or comment that reaches Stuart or Peter is Kam's.
