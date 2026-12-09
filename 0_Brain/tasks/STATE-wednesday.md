---
type: seat-state
seat: wednesday
written: 2026-12-09 11:28:47 AEDT
block_bytes: 4215
block_sha256: 0f4200299413fc5f1b285ef52bbd1b5388e8a678f0d171ff76d66dbab980eccf
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- KAM today: last read 11:15:29 (kam_rulings_today.sh); newest his 10:23:17, Blockfrost card = a (delivered: KS-2455). TAPPED-BUT-OPEN none. Usage 94 percent, renews about 4 d; a guide (his card wed-usage-94pct-renews-sunday-1110 = c), hard stop 100.
- D 132nd %648 (Opus 5.5, ctx 58, wake acked twice, STATUS 00:14Z holding): k51 STOPPED, box untouched; waits on Kam's card secuura-kintsugi-k51-wider-set-1209 (a all four, b verb only, c hold). On his ruling, D 132nd re-keys the kit to a HANDOVER (stop 70) and a fresh D seat runs it on my GO; on c it wraps.
- MERGES IN FLIGHT: K 117th %663 (Sonnet 5.5, row C5) has my GO (first sent 00:25Z, refused by its own gate on the row form; RESENT 00:26Z with the line choice='a' under Kam's row; briefs_staged/2026-12-09_seatK117_GO_merge_pr2324_pr2325.md) to squash PR 2324 at 5e7b2ec2 then PR 2325 at 714add3f on develop 22134757; expected trees T1 8cc471b5, T2 ec3175cc; gate 454 GO WITH NOTES both; Kam's fix-1208 row quoted; CARD ID IN BODIES ACCEPTED. It was at 58 before its plan: it may stop at 70 between the merges (then a K 118th finishes from its kit). Next: its STATUS (S1, S2): check at GitHub (develop tip, each squash's parent and tree) before writing merged anywhere; tickets KS-2449, KS-2451 untouched by it (closing is my later decision under CLOSE ON MERGE only if nothing else is open: the k6 and Playwright jobs still fail past the fix, so KS-2451 likely stays open).
- BLOCKFROST: KS-2455 filed (Backlog p2); Kam told demo is on Preview too. Migration build is a later lane; provider choice is Kam's.
- demo-pk: batches 1-9 swapped; batch 10 (auth) BUILT, NOT swapped, HELD until demo has mail.
- TOOLS: decision_queue.sh, note_entry.sh, chat_reply.sh, safe_push.sh in tools/; send_brief.sh, brief_and_launch.sh, wed_build_seat.sh, inbox_digest.sh in fleet/; pane_close.sh, cockpit.sh, wake_ack.sh in fleet/cockpit/. Gate launch: cockpit.sh add "QA/gate<N>" "bash '<fleet>/wed_build_seat.sh' '<lane>' '<lane>/COMMISSION.md' <model id>". Paste every clock from date. Never cd.
- NEXT ORDINALS: K 118th, C 79th, U 43rd, S 179th, D 133rd; next gate 455.

## FIRST WORK
- K 117th STATUS: verify both squashes at GitHub; then its wrap and pane close (pane_close.sh, one call, after a read).
- kam_rulings_today.sh: his ruling on secuura-kintsugi-k51-wider-set-1209; mail D 132nd the ruling with its pane ctx figure.

## OWED
- New tickets to route (board seat S 179th, one draft per ticket, my GO by hashes): k6 report upload EACCES on smoke-k6.log (gate 454 C5a); slot-required.test.ts line 51 failing on CI (gate C5b: first cell runs with CI=true; fix clears CI in beforeEach); ks1560 flake (G454-2324-3 SIGPIPE hypothesis, for KS-2405); Prisma engine same-host fetch (G454-2324-1); plus undeclared test-only deps in gateway and transfer; k6 DEGRADED BOOTSTRAP_ADMIN_PASSWORD; Schemathesis informational 401.
- Ledger row: the 10:27 S 178th brief named the card as the source of dates it does not carry; this seat's two typed SELF-CHECK clocks; a cd at boot; a fleet folder listed whole.
- Schemathesis: check the pinned version against 4.33.1 (unserved operations counted as passed); told Kam.
- Demo mail D seat (card secuura-demo-pk-mail-setup-1209 = a), after D 132nd; then batch 10 swap; then demo-pk's batch with PR 2318 + PR 2323.
- KS-2452 DB password seat; worktrees/s-c77-mrg quarantine; KS-1695 counts into batch 11 brief.
- Earlier ruled, NOT DELIVERED: secuura-ks843-both-boxes-no-erasure-calls-switch-on-1208 = a; secuura-wallet-fix-what-it-newly-refuses-1208 = a.
- Scoreboard rows; 8 Dec retro; weekly consolidation; INDEX.md + history skim; ledger archive (3c).

## OPEN CARDS
- secuura-kintsugi-k51-wider-set-1209 (open). Ruled, not delivered: secuura-kintsugi-deploy-corrected-set-1209 = a; secuura-demo-pk-mail-setup-1209 = a; secuura-develop-four-red-ci-jobs-fix-1208 = a (merges in flight; tickets still to file).

## GRANTS IN PLAY
- TESTED merge row, open-ended. Close, merge, archive and board clearing to END OF SUNDAY 2026-12-13. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Every Kintsugi deploy is carded first. demo-pk: each later batch on my licence. A ticket or comment that reaches Stuart or Peter is Kam's.
