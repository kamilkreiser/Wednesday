---
type: seat-state
seat: wednesday
written: 2026-12-09 04:29:03 AEDT
block_bytes: 3735
block_sha256: 40343e2ce851758c3098a3963c2c63490948ba87dea805b21caea948f18c6468
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM: no messages on 9 Dec (kam_rulings_today.sh 04:04:56; newest live row 8 Dec 16:29:33). His last words (8 Dec evening): Opus not Fable; carry on with Alpine; Friday off; keep working through the Secuura tickets.
- MODEL: Opus. Friday off.
- demo-pk: batches 1-6 SWAPPED. Batch 7 (security): D 123rd's swap FAILED KS-535 sec AFTER on REDIS_URL alone and ROLLED BACK (verified at source, note 04:28): security healthy on 53c0d65623ff; new image 0a1816d88d1e UNTAGGED on disk. CAUSE: D 77th rotated demo's Redis password 20 Nov; its history entry lists 14 containers left holding the OLD REDIS_URL; security was one; any recreate gives the current value (0e2aea4d17c21f84).
- D 124th RE-RUN launched 04:27 (pane %597, Opus): one retag of 0a1816d88d1e by full id, Redis cross-check (security, api-gateway, kyc, transfer sha16 equal), same kit re-keyed. Brief: fleet/briefs_staged/2026-12-09_seatD124_demo_pk_batch7_swap_rerun.md.
- FOR BATCH 8 ON: any container still among D 77th's 14 will change REDIS_URL on recreate. A swap brief asks which of its services started before 2026-11-20 and expects that change (ks535_read checks only mnemonic and Blockfrost; any equality check of the whole env must not).
- Tools: brief_and_launch.sh and send_brief.sh in fleet/ (--to --subject --body-file; answers --kind answer); safe_push.sh in tools/ takes a commit message then paths; pane_close.sh, wake_ack.sh in fleet/cockpit/; mail bodies: inbox_digest.sh full <inbox> <id>. Never cd.
- git: stash@{0} holds launcher boot digests + rules card stamps (kept). Digests to regenerate at wrap (ledger edited by this seat; lessons untouched).
- NEXT ORDINALS: K 115th, C 76th, U 42nd, S 175th, D 125th; gate 453.
- USAGE: weekly 86%. Wake watch alive. Note 2026-12-09.md.

## FIRST WORK
- kam_rulings_today.sh; inbox_digest.sh --inbound; tmux panes.
- D 124th: its QUESTION -> read whole, recompute kit sha256s, check the Redis cross-check (four equal) and the retag line -> ANSWER yes or no; STATUS -> verify at source; wrap; pane_close.sh.
- Then batch 8 vc-issuer + kyc BUILD brief (form: D 122nd's build brief; KS-1882 caller checks; users see KYC refusals: card or not, decide then; carry the Redis line above).
- Morning (Kam up): fleet-activity card (counts per project awaiting him) and a panel line on the stale Redis credential in demo containers (a fact, not an ask); stale_card_escalate.sh --send (04:07 run: 0 over 48 h).

## OWED
- Cards OPEN with Kam: secuura-pr2318-gateway-line-reaches-every-versioned-documents-call-1208 (rec a -> K 115th merge brief); secuura-develop-four-red-ci-jobs-fix-1208 (rec a -> S 175th); secuura-demo-app-db-password-is-repo-default-1208 (rec b); secuura-demo-pk-ks1695-counts-before-originate-1208 (gates batch 11).
- KS-843 ruled a: rides the next Kintsugi round, own deploy card.
- Scoreboard rows (D 109th-124th, U 41st, older); G451-2317 follow-up ticket; sig-json ticket.
- Not done: 8 Dec retro block; weekly consolidation + audit note; INDEX.md + history skim; 9 Dec retro. Ledger rows for this seat: the check-design row IS written (top of _ledger.md).

## OPEN CARDS
- OPEN: PR 2318 gateway line, CI, DB password, counts.
- Ruled, NOT YET DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-pr2318-ownership-check-through-gateway-two-effects-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every deploy is carded first. demo-pk: each later batch on my licence (card secuura-demo-pk-full-round-plan-report-1208 = a). A comment or ticket that reaches Stuart or Peter is Kam's.
