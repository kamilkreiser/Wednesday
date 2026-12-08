---
type: seat-state
seat: wednesday
written: 2026-12-09 09:33:00 AEDT
block_bytes: 4367
block_sha256: 9ff5be7974cd4bdf256eb36ac23ba86eb910056100ef61cf4f4278acd151154a
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM today (kam_rulings_today.sh, 9 lines to 09:22:40, nothing newer at the 09:24:34 read). Usage 91 percent, renews in about 4 d; usage is a guide, hard stop 100. Re-run kam_rulings_today.sh at boot.
- SEATS: K 116th %642 Sonnet 5.5: MERGING PR 2323 (KS-2425, Stuart's read-confirm verb) on my GO (sent 22:32Z, note entry 09:32). Expected tree 524a49807002536099cefba06a91c058ca102d45 (checked on GitHub's merge ref f9f5c5f1e175 by me). Its next mail: READY with squash sha, develop tip, tree compare, yaml check; then wrap. Authority: Kam 07:53 "please action" + TESTED row + merge grant to 13 Dec. card-45f454ce is PR 2318's card, NOT this PR's.
- All other seats CLOSED. Load1 read 15 at 09:28 (launch line 7): launches wait.
- demo-pk: batches 1-9 swapped. Batch 10 (auth) BUILT GREEN, NOT swapped (dev-auth:latest 9931d82327fb unused; rollback c78828c6584d = running). SWAP HELD by Kam's card secuura-demo-pk-auth-swap-invite-mail-1209 = a. D 131st's swap check (91 names, sha16 set c50e0d7484f3bc15) goes into the swap brief.
- MAIL FOR DEMO: card secuura-demo-pk-mail-setup-1209 OPEN (posted 09:28, HTTP 201; rec a own Azure email for demo; b share Kintsugi's; c later). Kintsugi's pattern: ACS_CONNECTION_STRING + ACS_SENDER_ADDRESS in Dev/.env.local, resources in secuura-mail-rg (D 95th, 1 Dec). Demo auth env has no ACS name (D 131st X1.out). Whether auth sends through ACS is reported, not read: the set-up seat tests through auth.
- MODEL: SEAT_MODEL_ENV on every launch; read the pane model field after. SUBJECTS: send_brief.sh adds the routing prefix: pass the topic only. Taps: cockpit.sh say <pane> '<pointer>' --mail '<subject substring>'.
- TOOLS: decision_queue.sh, note_entry.sh, chat_reply.sh in 2_Project_Files/tools/; send_brief.sh, inbox_digest.sh, cockpit/ in 2_Project_Files/fleet/. Never grep -r a qa-checks lane folder (node caches; hung past 2 min).
- NEXT ORDINALS: K 117th, C 78th, U 42nd, S 177th, D 132nd; next gate 454.

## FIRST WORK
- K 116th READY: read whole, check squash tree = 524a4980 and develop tip = squash on GitHub (kksecura), then wrap answer and pane_close after its wrap.
- DELIVER the ticket half of Kam's a on secuura-demo-pk-auth-swap-invite-mail-1209: an S board seat (S 177th) files a ticket that one-time links (invite claim, password reset, email verify; auth.ts lines 205, 352, 911 at develop 91509229) are never logged in full. Launch only under load1 7. Then mark the card delivered (card half done: secuura-demo-pk-mail-setup-1209).

## OWED
- Tell Kam C 77th's point (Linear moved KS-2425 by itself): read C 77th's wrap mail first; not yet verified by me. Gate 453 Note 3 TOLD on the panel (bf-40e161615592).
- Build lanes for KS-2449, KS-2450, KS-2451 (Kam's CI card a), with the newer reds (Akto 'No stack slot named, and AKTO_DASHBOARD_URL is not set'; ks1560_private_path_suites_link_jq; ks2366 originate Prisma client not generated; package_format_gate). Usage 91: weigh first.
- A ticket for the package-format gate defect U 41st diagnosed (KS-2405 holds it as cause not established).
- Kintsugi DB-password measurement seat (DB card a; KS-2452), then a password-change deploy card per box.
- Kintsugi deploy card for PR 2318 + PR 2323 (originate, anchoring, gateway rebuilt; gate 452 ran the gateway and transfer suites on the head only).
- worktrees/s-c77-mrg (C 77th's throwaway merge copy): quarantine.
- KS-1695 counts card = a: lands in the batch 11 brief.
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.
- Scoreboard rows; 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c); ledger rows: the seat booted 08:55 (card-45f454ce named as KS-2425's authority, unread) and this seat's (a fleet listing printed whole with backups; decision_queue looked for in fleet/; a grep -r over a gate lane hung).

## OPEN CARDS
- secuura-demo-pk-mail-setup-1209 (open, posted 09:28).
- secuura-demo-pk-auth-swap-invite-mail-1209 RULED a, card half delivered, ticket half owed.

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every deploy is carded first. demo-pk: each later batch on my licence. A ticket or comment that reaches Stuart or Peter is Kam's.
