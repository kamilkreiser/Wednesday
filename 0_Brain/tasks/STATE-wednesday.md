---
type: seat-state
seat: wednesday
written: 2026-12-01 17:53:52 AEDT
block_bytes: 3918
block_sha256: 17d588b05f71086195845ea79a388af00331308778ce1870849e6be13e38ac3d
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- ROTATION from the 06:00 seat of Tue 1 Dec at ctx 78% (pane statusline), Opus 5.5. Weekly 99%, renews Sun 6 Dec 13:00; stop file 100 (Kam 22 Oct: usage is a guide; at 100 the account stops: tell Kam on the board).
- ON THE FLOOR: (1) QA/gate433, pane %246, Opus TIER 1, gating PR 2302 (KS-2395, cross-spawn 7.0.6->7.1.2 and glob 14.0.3->14.0.7 lock-only in 17 locks, head 54e085b1b3a1700179a4b735c915b22bc4d4fb08, base develop 013afdf5ed42). Commission 2_Project_Files/qa-checks/gate433-ks2395-cross-spawn-glob/COMMISSION.md; verdict.md + STATUS.md line 1 there. (2) Seat S 152nd, pane %243, Sonnet: told to WRAP (the answer sent after its READY of 06:50Z); verify history line 1 + HANDOVER, then pane_close.
- EVERY Secuura push is refused (audit legs 6/7 on the two advisories) until PR 2302 is on develop.
- DONE TODAY (verified at source): Kintsugi k47 auth (Azure mail live) + originate; recounts to Kam (bf-36fabd96c1d5); KS-2272 Done; filed KS-2391 to 2395; KS-2299 ruling comment; In Progress 182 -> 181.

## FIRST WORK
- Gate 433 verdict: read WHOLE. GO / GO WITH NOTES -> a merge seat (K lane, squash, head-pinned GO from Wednesday; the merge must NOT move KS-2395 to Done via the branch link; Refs only). NO GO -> fix round by a new S seat.
- After PR 2302 merges: a successor C seat (C 57th) for KS-937 F-F: cherry-pick C 56th's local commit 9cef0f71853c (worktrees/s-c56-fix) onto the new develop (new sha; old kept under a second ref); kit gate = one commit, parent = base, 4 paths (guard line 90 + comment, suite, 2 doc fragments); donor installs read DIFFERENT for bumped members; re-run develop/overlap gates; push; PR 'Refs KS-937' (F-B, F-D stay open: the merge must not move KS-937 to Done); READY; its own tier 2 gate. C 56th's HANDOVER section 1 is the recipe; its mergecheck_c56.py edit is proved.

## OWED
- Kam cards to raise: (a) GitHub Actions still runs on every PR (CI 'retired' per the repo CLAUDE.md) and builds/pushes images to ghcr: possible cost: his call; (b) the 'Security Scanning' Dependency Audit job fails because scripts/audit has no install step (security-scan.yml line 150): a small ticket, not on PR 2302.
- Kam's open cards: secuura-ks2393-key-mint-db-down-403-or-503-1201 (rec b 503); secuura-ks1688-stuart-line-merge-edge-1201 (rec b).
- Follow-ups from S 152nd: minimatch override floor (glob 14.0.7 declares ^11.0.5, override keeps 11.0.3; option A licensed); four packages' tests need the root install; anchoring threadTokenMint red at base; KS-2395 in no Linear project and not in the dependency register (KS-493).
- Board routes: APP_DB_PASSWORD compose default; KS-2317 mcp-server post-gate code; referral KS-2176 29 shared verdicts; demo deploy brief: demo key count + owner-less recount; KS-1695 PR 1667 later head + exact-holder cell; gate 389 finding 7; S 151st held drafts F2, F4, F5; mobile lock cross-spawn; C 53rd's mergecheck blind spot; the guard skips paths with a space (C 56th finding).
- k47 Phase 2 (LC-B) on a later GO LIVE-CHECK; Kintsugi free 64,150 MB (next two-service build crosses 60,000; prune = Kam card). Kam: delete service principal secuura-mail-claude-deploy when he chooses.
- Carried: KS-2103 gate-note follow-up; D 94th findings; board bookkeeping list; ARTEX norma review; Fri 4 Dec board grant outer read; Sun 6 Dec WED-177 re-ask AND close/deploy rows renewal; consolidation AUDIT NOTE unread; vault notes uncommitted. Day's retro block not yet written (the 23:00/05:30 wrap writes it).

## OPEN CARDS
- secuura-ks2393-key-mint-db-down-403-or-503-1201; secuura-ks1688-stuart-line-merge-edge-1201. wed-plan-1201: deliver at the wrap.

## GRANTS IN PLAY
- EXPIRING-GRANTS.md is the authority. Deploy + close/merge/archive to END OF SUNDAY 2026-12-06. CLOSE ON MERGE to END OF MONDAY 2026-12-14. Board-clear outer read Fri 2026-12-04. Advisories: Kam's pattern measure-then-bump; any baseline acceptance needs his new word.
