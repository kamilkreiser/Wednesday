---
type: seat-state
seat: wednesday
written: 2026-12-09 09:42:07 AEDT
block_bytes: 4804
block_sha256: 690d26574f52c5048b6f3fc0019430011c98412a3243d2759c11a9a24b4bccc5
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM today: kam_rulings_today.sh last read at boot (to 09:22:40); since then kam_msgs.sh showed his 09:40:11 and 09:40:14 taps (below). Usage 91 percent, renews in about 4 d; a guide, hard stop 100. Re-run kam_rulings_today.sh at boot.
- PR 2323 (KS-2425, Stuart's read-confirm verb) MERGED: squash 22134757e9233fba802a531337a2f93b86106732, one parent 915092295c3b (PR 2318's squash), tree 524a4980 = expected (my GitHub reads under kksecura). KS-2425 stays In Progress until Kintsugi and demo-pk run it; a comment reaching Stuart is Kam's.
- SEATS: K 116th %642 (Sonnet) finishing develop's check runs, then wrap: answer the wrap, then pane_close. S 177th %645 (Sonnet 5.5, routing C7) drafting ONE ticket (one-time links never logged in full); it mails QUESTION `approve ticket draft, link logging` with title and body sha256: approve by hash, then it files and wraps.
- KAM RULED a on secuura-kintsugi-deploy-pr2318-pr2323-1209 ("Deploy to Kintsugi, then demo-pk") and a on secuura-demo-pk-mail-setup-1209 ("Demo gets its own Azure email"), both ruled in the store 09:40, acknowledged on the panel (bf-4755de882b77). NOT DELIVERED yet.
- DRAFTER in flight (background agent): D 132nd brief at 2_Project_Files/fleet/briefs_staged/2026-12-09_seatD132_kintsugi_pr2318_pr2323_DRAFT.md + _DRAFTER-REPORT.md. Read both WHOLE; check every fact the report says came from a summary; add SELF-CHECK from date; Opus (C6). STOP rule in it: any commit in the range beyond PR 2318 and PR 2323. Anchoring = wallet service (KS-535); compare running env with what compose gives BEFORE the swap (the 9 Dec Redis row).
- demo-pk: batches 1-9 swapped. Batch 10 (auth) BUILT GREEN, NOT swapped (dev-auth:latest 9931d82327fb unused; rollback c78828c6584d running); HELD until demo has mail. Swap check: 91 names, sha16 set c50e0d7484f3bc15.
- DEMO MAIL: Kintsugi's pattern = ACS_CONNECTION_STRING + ACS_SENDER_ADDRESS in Dev/.env.local, resources in secuura-mail-rg (Seat D 95th's record 2026-12-01_seatD-95th, tools/mailset_d95.sh). Demo auth env has no ACS name (D 131st evidence/X1.out). Whether auth sends via ACS: reported only; the seat tests through auth.
- TOOLS: decision_queue.sh, note_entry.sh, chat_reply.sh in 2_Project_Files/tools/; send_brief.sh, brief_and_launch.sh, inbox_digest.sh, cockpit/ in 2_Project_Files/fleet/. PROVENANCE: a GitHub read as its https://api.github.com URL. Taps: cockpit.sh say <pane> '<pointer>' --mail '<subject substring>'. Never grep -r a qa-checks lane folder.
- NEXT ORDINALS: K 117th, C 78th, U 42nd, S 178th, D 132nd; next gate 454.

## FIRST WORK
- D 132nd: read the drafter's two files whole, stamp, brief_and_launch.sh --to "Secuura/Blockchain-D" with SEAT_MODEL_ENV=claude-opus-5-5 (load1 under 7; more than two minutes after the last Blockchain launch). Then its plan QUESTION and GO.
- S 177th's draft: approve by hash. K 116th's wrap: answer, close.
- After D 132nd: a D seat for demo's own Azure email (card a), then the batch 10 swap, then demo-pk's batch with PR 2318 + PR 2323.

## OWED
- Tell Kam C 77th's point (Linear moved KS-2425 by itself): read C 77th's wrap mail first.
- Build lanes for KS-2449, KS-2450, KS-2451 (Kam's CI card a) with the newer reds (Akto 'No stack slot named, and AKTO_DASHBOARD_URL is not set'; ks1560_private_path_suites_link_jq; ks2366 originate Prisma client not generated; package_format_gate). Usage 91: weigh first.
- A ticket for the package-format gate defect U 41st diagnosed (KS-2405 holds it as cause not established).
- Kintsugi DB-password measurement seat (DB card a; KS-2452), then a password-change deploy card per box.
- worktrees/s-c77-mrg: quarantine. KS-1695 counts card = a: into the batch 11 brief.
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.
- Scoreboard rows; 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c); ledger rows: the seat booted 08:55 (card-45f454ce named as KS-2425's authority, unread) and this seat's (a fleet listing printed whole; decision_queue looked for in fleet/; a grep -r over a gate lane hung; PR 2318 called yesterday's on the panel and a card title; a watch filter that fired on an old mail).

## OPEN CARDS
- None open. Ruled, not delivered: secuura-kintsugi-deploy-pr2318-pr2323-1209 = a; secuura-demo-pk-mail-setup-1209 = a; secuura-demo-pk-auth-swap-invite-mail-1209 = a (card half done, ticket via S 177th).

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every Kintsugi deploy is carded first (this one is: card a above). demo-pk: each later batch on my licence. A ticket or comment that reaches Stuart or Peter is Kam's.
