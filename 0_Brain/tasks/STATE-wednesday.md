---
type: seat-state
seat: wednesday
written: 2026-12-09 07:14:40 AEDT
block_bytes: 3592
block_sha256: 3314d9989d3158985eba9376edf86cb307a4d90e6cc2be8a19dd6f6ba3c66cea
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM: no messages on 9 Dec (kam_rulings_today.sh 06:59:50; newest live row 8 Dec 16:29:33). His last words (8 Dec evening): Opus not Fable; carry on with Alpine; Friday off; keep working through the Secuura tickets.
- MODEL: Opus. Friday off. This seat booted 06:59 on the pack (ctx 39 after the read).
- demo-pk: batches 1-8 SWAPPED GREEN. Rollback tags pre-20261208d17 kept.
- D 127th (pane %606): batch 9 BUILD done by its pane (rc 0, 19:58:38Z-20:05:21Z, new latest 3592328f2d2a, rollback 0f2b322518fe, container untouched, Alpine 3.24.4 -> 3.25.0, disk 1,946 MiB, load peak 4.56). NOT yet verified at source. Its STATUS waits on a settle read at 20:15:35Z; a background watch on REC127/mail for status.sent wakes me. Then verify (b9_run BATCH_RUN_END failed=[], K.out stops=0, latest != 0f2b322518fe, container StartedAt 2026-11-16T23:55:34Z), its wrap, pane_close, D 128th.
- D 128th SWAP BRIEF DRAFTED (not stamped, not committed): 2_Project_Files/fleet/briefs_staged/2026-12-09_seatD128_demo_pk_batch9_swap.md. Placeholders <NEWID> and <STAMP>; add REC127 HANDOVER and STATUS to PROVENANCE once read. It rules D 127th's four questions yes (in-flight read in-process DB name parse, no credential, three runs; ks535_svc arm; OTHERS anchoring only; Integration ready count >= 1).
- Morning card wed-morning-plan-1209 posted (HTTP 201). stale_card_escalate: 0 over 48 h.
- Tools: brief_and_launch.sh, send_brief.sh, inbox_digest.sh in fleet/; safe_push.sh, decision_queue.sh, note_entry.sh in tools/; pane_close.sh, wake_ack.sh in fleet/cockpit/. Never cd. Never grep -r the fleet folder. Never sed hash output. No unquoted equals separators.
- git: stash@{0} holds launcher boot digests + rules card stamps (kept).
- NEXT ORDINALS: K 115th, C 76th, U 42nd, S 175th, D 128th; gate 453.
- USAGE: weekly 88%. Linear (07:00 board_count): started 6, unstarted 22, backlog 109; lesson-label zero unvalidated. Note 2026-12-09.md.

## FIRST WORK
- kam_rulings_today.sh; inbox_digest.sh --inbound; tmux panes.
- D 127th STATUS verified at source, wrap, pane_close; then fill and stamp the D 128th brief and launch it.

## OWED
- Cards OPEN with Kam: secuura-pr2318-gateway-line-reaches-every-versioned-documents-call-1208 (rec a -> K 115th merge brief); secuura-develop-four-red-ci-jobs-fix-1208 (rec a -> S 175th); secuura-demo-app-db-password-is-repo-default-1208 (rec b); secuura-demo-pk-ks1695-counts-before-originate-1208 (gates batch 11); wed-morning-plan-1209.
- KS-843 ruled a: rides the next Kintsugi round, own deploy card.
- TICKET to file: kyc holds about 61 .env.local names its source does not read (STRIPE_SECRET_KEY, POSTGRES_PASSWORD, REDIS_PASSWORD among them).
- Scoreboard rows (D 109th-127th, U 41st, older); G451-2317 follow-up ticket; sig-json ticket.
- Not done: 8 Dec retro; weekly consolidation + audit note; INDEX.md + history skim; ledger archive (3c). D 127th pane azure field reads a tenant id, not looked into.

## OPEN CARDS
- OPEN: PR 2318 gateway line, CI, DB password, counts, morning plan.
- Ruled, NOT YET DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-pr2318-ownership-check-through-gateway-two-effects-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every deploy is carded first. demo-pk: each later batch on my licence (card secuura-demo-pk-full-round-plan-report-1208 = a). A comment or ticket that reaches Stuart or Peter is Kam's.
