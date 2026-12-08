---
type: seat-state
seat: wednesday
written: 2026-12-09 10:02:25 AEDT
block_bytes: 5076
block_sha256: 92d629c3448b71994663c0df97772fb9f2bf172626c29924e3ca90d500c799a7
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM today: last kam_msgs.sh read 10:00:24 (his tap on the correction card). Usage 92 percent, renews in about 4 d; a guide, hard stop 100. Re-run kam_rulings_today.sh at boot.
- PR 2323 (KS-2425) MERGED 22:33Z: squash 22134757e9233fba802a531337a2f93b86106732 (parent 915092295c3b = PR 2318). Develop's runs: the same four red job names as before. KS-2425 stays In Progress until Kintsugi and demo-pk run it; a comment reaching Stuart is Kam's.
- KS-2454 FILED (S 177th): auth logs full one-time links outside production when no mail is sent (also on a failed send). Card secuura-demo-pk-auth-swap-invite-mail-1209 DELIVERED.
- SEAT UP: D 132nd %648 (Opus 5.5, row C6): Kintsugi round k51 at 22134757, PLAN FIRST, then ONE QUESTION `plan, k51 at 22134757 (Seat D 132nd)`. Brief 2_Project_Files/fleet/briefs_staged/2026-12-09_seatD132_kintsugi_k51_at_22134757.md (launched 10:01). AUTHORITY: Kam's correction card secuura-kintsugi-deploy-corrected-set-1209 = a (10:00:24, "Ship the two, auth stays"): set = originate, anchoring, api-gateway, transfer (with SECUURA_API_URL from the compose); AUTH NOT SWAPPED (PR 2317 wallet key proof waits for its own card). The earlier card secuura-kintsugi-deploy-pr2318-pr2323-1209 = a rested on a wrong set (my fault, ledger row 9 Dec). Kintsugi runs k50 at 4525dd21 (D 105th). My GitHub compare 4525dd21...22134757: 17 commits; the other 14 are CI/systemTest by per-service count. GO form: 2026-12-07_seatD98_ANSWER_plan_and_GO_KINTSUGI.md. Anchoring = wallet (KS-535): its recreate only on an explicit GO line, after the running-env vs compose compare.
- demo-pk: batches 1-9 swapped; batch 10 (auth) BUILT, NOT swapped (dev-auth:latest 9931d82327fb; rollback c78828c6584d running), HELD until demo has mail. Check what commit b10 built from against PR 2317 (auth) before any swap.
- DEMO MAIL: Kam ruled a on secuura-demo-pk-mail-setup-1209 (demo's own Azure email). Pattern: ACS_CONNECTION_STRING + ACS_SENDER_ADDRESS in .env.local, resources in secuura-mail-rg, scoped login of 1 Dec (D 95th record 2026-12-01_seatD-95th, tools/mailset_d95.sh). Demo auth has no ACS name (D 131st evidence/X1.out). A D seat AFTER D 132nd (one D seat at a time); a test send through auth.
- TOOLS: decision_queue.sh, note_entry.sh, chat_reply.sh in 2_Project_Files/tools/; send_brief.sh, brief_and_launch.sh, inbox_digest.sh, cockpit/ (pane_close.sh, cockpit.sh status) in 2_Project_Files/fleet/. GitHub reads: GH_CONFIG_DIR=/Volumes/DevMASTER/!CODING/Secuura/Blockchain/4_Credentials/.gh-config (kksecura), read only; PROVENANCE cites the https://api.github.com URL. Taps: cockpit.sh say <pane> '<pointer>' --mail '<subject substring>'. Never grep -r a qa-checks lane folder.
- NEXT ORDINALS: K 117th, C 78th, U 42nd, S 178th, D 133rd; next gate 454.

## FIRST WORK
- D 132nd's plan QUESTION: read whole; check its range and set against the brief; write the GO in the D 98th form (licence line, order sha16, per-service verdict, anchoring line explicit or absent, auth untouched). Then STATUS parts and STATUS B; tell Kam when Kintsugi runs the verb.
- Then: brief the demo mail D seat (D 133rd), then the batch 10 swap, then demo-pk's batch with PR 2318 + PR 2323 (transfer included, auth per the mail ruling).

## OWED
- Tell Kam C 77th's point (Linear moved KS-2425 by itself): read C 77th's wrap mail first.
- Build lanes for KS-2449, KS-2450, KS-2451 (Kam's CI card a): reds on develop 22134757: Code Security Gates (ks2366_legacy_cert_anchor_repair, package_format_gate), k6 smoke enforce, Akto, Playwright static gate. Usage 92: weigh first.
- Package-format gate defect ticket (U 41st; KS-2405 holds it as cause not established).
- Kintsugi DB-password measurement seat (DB card a; KS-2452), then a password-change deploy card per box.
- worktrees/s-c77-mrg: quarantine. KS-1695 counts card = a: into the batch 11 brief.
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.
- Scoreboard rows; 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c); ledger rows: the seat booted 08:55 (card-45f454ce named as KS-2425's authority, unread) and this seat's small faults (a fleet listing printed whole; decision_queue looked for in fleet/; a grep -r over a gate lane hung; PR 2318 called yesterday's; a watch filter that fired on an old mail; a panel absence reason written before its read; a typed SELF-CHECK clock caught before the send).

## OPEN CARDS
- None open. Ruled, not delivered: secuura-kintsugi-deploy-corrected-set-1209 = a (D 132nd running); secuura-demo-pk-mail-setup-1209 = a; secuura-kintsugi-deploy-pr2318-pr2323-1209 = a (in effect replaced by the correction card).

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every Kintsugi deploy is carded first (k51 is: the correction card). demo-pk: each later batch on my licence. A ticket or comment that reaches Stuart or Peter is Kam's.
