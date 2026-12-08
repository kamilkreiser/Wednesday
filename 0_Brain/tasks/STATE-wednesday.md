---
type: seat-state
seat: wednesday
written: 2026-12-09 09:52:00 AEDT
block_bytes: 5474
block_sha256: 8ac50a5e3cc5cd8ff26ad0329fc6d750054facd8ea215cdf48b992a77e4ec094
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM today: kam_rulings_today.sh read at boot (to 09:22:40); kam_msgs.sh later showed his 09:40:11 and 09:40:14 taps. Usage 92 percent, renews in about 4 d; a guide, hard stop 100. Re-run kam_rulings_today.sh at boot.
- PR 2323 (KS-2425) MERGED: squash 22134757e9233fba802a531337a2f93b86106732, parent 915092295c3b (PR 2318), tree 524a4980 = expected. Develop's runs: the same four red job names as on 91509229. KS-2425 stays In Progress until Kintsugi and demo-pk run it; a comment reaching Stuart is Kam's. K 116th CLOSED (%642, clean).
- KINTSUGI DEPLOY: Kam ruled a on secuura-kintsugi-deploy-pr2318-pr2323-1209 at 09:40, BUT ITS PREMISE WAS WRONG (my fault; ledger row 9 Dec): GitHub compare 4525dd21 (Kintsugi k50, D 105th) ... 22134757 = 17 commits; PR 2318's fix is in TRANSFER (index.ts, documentOwner.ts) + gateway proxy.ts + docker-compose.yml (a new transfer setting) + bicep; PR 2323 = originate + anchoring + spec; PR 2317 (KS-1831, auth wallet key proof) sits between; the rest are systemTest/CI. CORRECTION CARD secuura-kintsugi-deploy-corrected-set-1209 OPEN (rec a: originate, anchoring, gateway, transfer; auth stays; b all of develop; c hold); told on the panel (bf-3cde4cfcb9a0). NO D seat launched (cockpit status).
- D 132nd DRAFT (unread by me except the drafter's summary): 2_Project_Files/fleet/briefs_staged/2026-12-09_seatD132_kintsugi_pr2318_pr2323_DRAFT.md + _DRAFTER-REPORT.md. Round k51; predecessor D 105th (k50 at 4525dd21), kit D 104th's + D 105th's rsync fix. It treats transfer as a question and has no kksecura reads (the drafter had no project gh login): re-key to Kam's answer on the correction card, then read WHOLE, SELF-CHECK from date, Opus (C6). Anchoring = wallet (KS-535): running env vs compose BEFORE the swap (the 9 Dec Redis row).
- SEATS: S 177th %645 (Sonnet 5.5) has my GO (sent 22:49Z) to FILE the link-logging ticket (title sha256 5ebe3a6c..., body c669a8fb...; priority 2, Backlog, no relation; KS-658 untouched). Its next mail: STATUS with the KS id, then wrap. Then mark secuura-demo-pk-auth-swap-invite-mail-1209 DELIVERED (the KS id) and pane_close.
- demo-pk: batches 1-9 swapped; batch 10 (auth) BUILT, NOT swapped (dev-auth:latest 9931d82327fb; rollback c78828c6584d running), HELD until demo has mail. NOTE: batch 10's auth image was built at develop before PR 2317? (unread: check what commit b10 built from before any swap; PR 2317 changes auth).
- DEMO MAIL: Kam ruled a on secuura-demo-pk-mail-setup-1209 (own Azure email for demo). Pattern: ACS_CONNECTION_STRING + ACS_SENDER_ADDRESS in .env.local, secuura-mail-rg (D 95th record, tools/mailset_d95.sh). Demo auth env has no ACS name (D 131st X1.out). A D seat after the Kintsugi round.
- TOOLS: decision_queue.sh, note_entry.sh, chat_reply.sh in 2_Project_Files/tools/; send_brief.sh, brief_and_launch.sh, inbox_digest.sh, cockpit/ (pane_close.sh, cockpit.sh status) in 2_Project_Files/fleet/. PROVENANCE: a GitHub read as its https://api.github.com URL. GitHub reads: GH_CONFIG_DIR=/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config (kksecura), read only.
- NEXT ORDINALS: K 117th, C 78th, U 42nd, S 178th, D 132nd; next gate 454.

## FIRST WORK
- Kam's answer on secuura-kintsugi-deploy-corrected-set-1209: rule it in the store, then re-key and launch D 132nd (load1 under 7; more than two minutes after the last Blockchain launch; SEAT_MODEL_ENV=claude-opus-5-5).
- S 177th's STATUS: KS id, then mark the card delivered; its wrap: pane_close.

## OWED
- Demo mail D seat (card a), then the batch 10 swap (check its build commit against PR 2317 first), then demo-pk's batch with PR 2318 + PR 2323 (transfer included).
- Tell Kam C 77th's point (Linear moved KS-2425 by itself): read C 77th's wrap mail first.
- Build lanes for KS-2449, KS-2450, KS-2451 (Kam's CI card a): reds on develop 22134757: Code Security Gates (ks2366_legacy_cert_anchor_repair, package_format_gate), k6 smoke enforce, Akto, Playwright static gate. Usage 92: weigh first.
- Package-format gate defect ticket (U 41st; KS-2405 holds it as cause not established).
- Kintsugi DB-password measurement seat (DB card a; KS-2452), then a password-change deploy card per box.
- worktrees/s-c77-mrg: quarantine. KS-1695 counts card = a: into the batch 11 brief.
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.
- Scoreboard rows; 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c); ledger rows: the seat booted 08:55 (card-45f454ce named as KS-2425's authority, unread) and this seat's small faults (a fleet listing printed whole; decision_queue looked for in fleet/; a grep -r over a gate lane hung; PR 2318 called yesterday's; a watch filter that fired on an old mail; a panel absence reason written before its read).

## OPEN CARDS
- secuura-kintsugi-deploy-corrected-set-1209 (open).
- Ruled, not delivered: secuura-kintsugi-deploy-pr2318-pr2323-1209 = a (superseded in effect by the correction card); secuura-demo-pk-mail-setup-1209 = a; secuura-demo-pk-auth-swap-invite-mail-1209 = a (card half done, ticket via S 177th).

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every Kintsugi deploy is carded first. demo-pk: each later batch on my licence. A ticket or comment that reaches Stuart or Peter is Kam's.
