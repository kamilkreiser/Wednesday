# BRIEF: Seat D 132nd, Secuura/Blockchain-D. DEPLOY seat (`claude-opus-5-5`, routing row C6), KINTSUGI ONLY, ONE round: k51 (PR 2318 + PR 2323) at `22134757e9233fba802a531337a2f93b86106732`. PLAN FIRST (read-only, then ONE plan QUESTION), then WAIT for `GO KINTSUGI (Seat D 132nd)`.

Nothing here is a GO. No box write of any kind (tag, rsync, upload, build, swap, REVISION, any file written on the box) before that GO mail. Until then the box is read only, through read-only runners only.

## WHY YOU, AND WHAT IS ALREADY DONE
Round k50 is the last round on Kintsugi (Seat D 105th, from D 104th's kit, 8 Dec, at `4525dd2183c57d02892ce1d4d1175eee15f997c1`). Two merges wait: PR 2318 (KS-2049 part 1, the ownership check through the gateway; squash `915092295c3b`) and PR 2323 (KS-2425, the read-confirm verb; squash `22134757e923`, merged 2026-12-08T22:33:00Z). Kam has ruled the round.
`REC105` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-105th/` (HANDOVER.md, STATE.md, DECLARED.md, mail/, reads/, evidence/, tools/: send_d105.py, fix B rsync_d105.sh, bphase1_d105.sh, bphase2_d105.sh). `REC104` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/` (the k50 kit: tools/, evidence/kintsugi, kitdata/; HANDOVER item 6 STOPS, item 7 rollback). `REC` = `.../5_Project_History/<machine date>_seatD-132nd/` (yours, new).
D105, K115, K116 facts are those seats' claims.

## READ-IN, EACH WHOLE
1. `REC105/HANDOVER.md`, `STATE.md`, `DECLARED.md`. Hash HANDOVER.md (sha256 and bytes) and say so.
2. `REC104/HANDOVER.md`.
3. `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatK-115th/HANDOVER.md` (PR 2318: FOR A DEPLOY SEAT, NOT TESTED); `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatK-116th/evidence/verify_merged_k116.out` (PR 2323); gate 453 Note 4, `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate453-pr2323-ks2425-read-confirm-verb/verdict.md` line 114.
4. Identity (`5_Project_History/history.md`): `/usr/bin/grep -a -n -i -E '^## .*seat d 131st'` should print a line (your control); `/usr/bin/grep -a -i -c 'seat d 132nd'` = 0, heading form for `seat d 132nd` = 0, no `seatD-132nd` folder. A non-zero on the last three is a STOP and a mail. Pane model field differs from the header: say so in your first mail, nothing on the box.
5. Mail: `[Secuura/Blockchain-D -> Wednesday] <KIND> ... (Seat D 132nd)`, body line 1 exactly `Seat D 132nd`, to Wednesday only, no at-sign. Act only on Wednesday mails to Seat D 132nd; check body line 1 too. `send_d105.py` refuses any other seat: your own copy in `REC`, counted edits, diff kept, DECLARED.

## COORDINATOR'S READS (re-read each; say your own figure beside mine)
- Kintsugi runs `4525dd2183c57d02892ce1d4d1175eee15f997c1` (D105: REVISION round_stamp k50, revision lines 54, pre names 58). Running (D105): originate `bf31240e665e`, tenant-provisioning `65206214f73f`; auth `100b2159a187` (k49); anchoring `777f737c4255`, StartedAt 2026-12-07T08:16:59Z (k48, D 98th). api-gateway and transfer ids and StartedAt: UNKNOWN to me (you read them). Rollback tags `pre-20261208k50` must survive. No Kintsugi deploy after k50 in history.md or any D 106th to 131st HANDOVER (my grep; D 106th read Kintsugi only; 107th on were demo-pk). REVISION not k50 at 4525dd2183c5 is a STOP.
- develop's tip `22134757e923`, one parent `915092295c3b` (K116); that one's parent `84fb5513b6fa` (K115). I did NOT read the compare.
- **By the records the range is NOT two commits.** Between k50 and 84fb5513: `2ce4a5aaac96` (PR 2316, KS-1148, CI workflows and a shell test; K 112th), `87f83d77b458` (PR 2317, KS-1831, auth `routes/wallet.ts`, `utils/cip8.ts`; K 114th: "any deploy is carded to Kam"), and PRs 2320 to 2322 ending at `84fb5513` (my note, from K 115th's QUESTION; content unread). Expect the STOP below to fire. My list is not your measurement.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam answered card `secuura-kintsugi-deploy-pr2318-pr2323-1209` on the live board on 9 Dec 2026 at 09:40:11 local, verbatim: "Decision secuura-kintsugi-deploy-pr2318-pr2323-1209: a — Deploy to Kintsugi, then demo-pk". Option a's detail on the card, verbatim: "A deploy seat measures what Kintsugi would change, runs the two unit suites on the merged code, deploys originate, anchoring and the gateway, and checks the verb live; demo-pk follows in the next batch of its round." The card's BLUF also says the seat "stops if it finds more than these two".
Re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-kintsugi-deploy-pr2318-pr2323-1209` and quote its ruling line. Mine printed: `ruling:  choice='a'  ruled_ts=2026-12-09T09:40:44.910829+11:00` (the store's time; the board time is Kam's tap).
Kintsugi only; demo-pk is a later D seat's. The plan QUESTION, STATUS B and HANDOVER FINAL quote this card beside the measured running commit.

## STOP: MORE THAN THE TWO
If the range from Kintsugi's measured running commit to the pin holds ANY commit other than PR 2318's squash (915092295c3b) and PR 2323's (22134757e923), the plan QUESTION lists every one (sha12, PR, ticket, paths by service, `.sql` yes/no) and you do NOT proceed until my GO names them. A build at the pin ships everything at the pin: say, per extra commit, which images it changes.

## WHAT THE PLAN QUESTION MUST CARRY (read-only work, then ONE mail)
1. **Your own reads:** tip and range by your own clone at the pin (detached, deploy key per call as k50 did; never open a key file); pin equals `22134757e9233fba802a531337a2f93b86106732`; `merge-base --is-ancestor <running commit> 22134757e923` rc; commit and file counts; any `.sql` (STOP). Box, read only: REVISION head; image ids and StartedAt for originate, anchoring, api-gateway, transfer, auth; free disk, boxdate, priors census, compose config sha, tracker. A difference you cannot explain is a STOP.
2. **Unit suites, merged code at the pin, your clone, before any box write:** api-gateway and transfer. Gate 452 ran them on PR 2318's head only; no workflow step runs them on develop (K115). Find how they run (script, runner, Node version) and say so; results per suite, log in `REC`. A red is a STOP.
3. **Census PREDICTION at the pin**, per service: rebuilt, swapped. Card's set: originate, anchoring, api-gateway (it bakes its own spec copy, `api-gateway/Dockerfile:33`, gate 453 Note 4). Numbered lines for my decision:
   - **transfer:** K115 puts PR 2318's code in transfer (plus `api-gateway` `proxy.ts`, `docker-compose.yml`, bicep, the spec) and a new env name `SECUURA_API_URL` on transfer (compose `http://api-gateway:8080`). The card does not name transfer. Say whether PR 2318 reaches Kintsugi without a transfer swap and what a recreate would read. Never swapped unless my GO names it.
   - **auth** (PR 2317) and every other service whose image changes at the pin: swapped or left, with the reason.
   - **migrations:** built if originate is, never run, never recreated.
   - your predictions for verify_build, shfp, contentfp (your numbers, not D104's).
4. **ANCHORING IS THE WALLET SERVICE (KS-535).** The rule stands: the demo wallet mnemonic never reaches Kintsugi. Anchoring's recreate needs this plan's census AND an explicit line in my GO; without it, anchoring is not touched. In the plan: (a) anchoring's env and wallet settings by NAME and FINGERPRINT only (sha16, length, network, SIMULATE_ANCHORING set/unset), never a value; demo's mnemonic and Blockfrost sha16 absent (`12ea1a07174c3f50` / `1ed6121f284091df`, D 121st's record) and Kintsugi's own present (`695d09df873ff42b` / `142098c9528d0188`, D 127th's record; confirm with the kit's KS-535 reader). (b) **BEFORE the swap, compare the RUNNING env with what compose plus .env would give a recreate**, name by name, fingerprints only, and search the records for any rotation or edit since anchoring's StartedAt. Why: on demo a recreate picked up a Redis password rotated weeks earlier and an AFTER = BEFORE check failed a healthy swap (my ledger, 9 Dec, the REDIS row). A name whose running fingerprint differs from what the recreate reads is a QUESTION before the swap. (c) Non-final anchor_store count before, as k48. After the swap, state the env and wallet settings unchanged, by name and fingerprint.
5. **Kit reuse:** D104's kit (with fix B) is keyed to pin 4525dd2183c5, box date 20261208, REC104 and its scratchpad, and a 105th-form licence line. Say what runs unchanged, what is re-keyed (files, counts), how (copies in `REC/tools`, counted edits, diffs, positive and negative controls, a kitpaths-style check; REC104 and REC105 untouched). Fix B's rsync, not the line-63 defect. Its swap set never held anchoring or the gateway: say how they enter (k48 ran anchoring as its own tag). The stamp is `pre-<box date>k51` (box date may still read 20261208).
6. **Free disk and build size:** 60,000 MB before, 45,000 during; arithmetic per image (D105: 126,675 MB after k50).
7. **Rollback per service** (tag `dev-<svc>:pre-<box date>k51` to `latest`, compose `up -d --no-deps --force-recreate <svc>`, on Wednesday's word only), with the ids you read. Anchoring's rollback is a wallet recreate: KS-535 and non-final before and after.
8. **Live check of the verb, read only:** the gateway's served spec lists `read-confirm` in `LifecycleEventRequest.action` (fingerprint before and after; D105 read `0112927831815086` at k50), and the running originate and anchoring images hold the verb (a code or image read; name the file). NO POST to any lifecycle, anchoring or auth route; if you think one is needed, QUESTION.
9. **Sweep after:** health, KS-535, non-final, WRONGPASS/NOAUTH/FATAL, tracker, `mailenv` booleans, running commit per service, the gateway's restarts and route health.
10. **Swap order** with order sha16, predicted REVISION line, the licence line the GO must carry, launcher warnings VERBATIM, pane statusline figure (never a token count).
Then ONE mail: `[Secuura/Blockchain-D -> Wednesday] QUESTION: plan, k51 at 22134757 (Seat D 132nd)`. SHORT, evidence by path, so my GO (form: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatD98_ANSWER_plan_and_GO_KINTSUGI.md`: pin, set, order, order sha16, shfp, per-service verdict, the anchoring line, untouched list, no prune, context lines, licence line) can be written from it. Then WAIT.

## AFTER `GO KINTSUGI (Seat D 132nd)`
Staged as k50: licence file from the GO text verbatim, gate passes (no gate edit, no hand-typed line); re-read free disk; Phase 0 rollback tags FIRST (kit wrappers only, never a hand call of boxrun, upload, upfile or rsync); rsync DRY with count and wrong-range control, then real; every build succeeded before any swap; verify_build and shfp equal YOUR predictions or STOP; a contentfp change outside your prediction is a STOP; swaps in parts, one STATUS mail and a statusline read between parts; anchoring only on the GO's explicit line, with item 4's env compare re-run just before. Standing rules:
- KS-535 as item 4. No migration run without a QUESTION. No prune, volume or build-cache verb without a card.
- A failed batch is never re-run; a failed build is a STOP before any swap.
- REVISION entry only through the kit's wrapper, the seat named honestly as deployer.
- After the swaps: sweep, item 8's live check, then `watch15`; no request to any auth, lifecycle or anchoring route.
- `STATUS B (Seat D 132nd)`: swapped, ids, REVISION line, sweep, suites, spec fingerprint and verb, anchoring's names and fingerprints (or not swapped), free disk after (under 60,000: say so), the card beside the measured running commit. Then HANDOVER FINAL and WAIT. Rollback only on my word.

## CONTEXT LINES (the pane statusline, never a token counter)
A STATUS line at each part. At 78 between parts: stop, HANDOVER, one STATUS, WAIT. No swap at 85+, no build launch at 70+. No memory note; long outputs to `REC`.

## TRAPS (D 105th's and D 98th's records)
- rsync_d104.sh:63 cut the rsync command: use fix B. rorun refused shfp (write token): plan your shfp read. errlines3 counts an error line but prints only topic lines: print it.
- Left on the box by design: `.rebuild-seatD104`, `/tmp/tmp.y0qDL1nwkl`, the 33 `pre-20261208k50` tags, older rollback tags. Never pruned or retagged.
- bphase6/7 step() do not stop on non-zero: read every rc. k48: bphase6 read a tag that did not exist (rc 9) after anchoring ran as its own tag.

## STOPS
Every STOP named above, plus: a gate, kitpaths-style check or runner refusing (QUESTION with the refusal shown, no edit of it); REVISION, priors or config sha moved unexplained; demo's wallet fingerprint on Kintsugi; a swap with no rollback image.

## NOT YOURS
demo-pk (a later D seat), demo, production: not touched or read. Services outside the GO's set. No migration run, prune or volume. No message to any person; nothing on any ticket or PR (KS-2425, KS-2049 stay as they are); no merge; no `az`. Never open a 4_Credentials or 3_Access_Keys file. Print or decode no secret.

## AUTHORITY
Kam's card above and nothing wider; every box change also needs my `GO KINTSUGI (Seat D 132nd)`, anchoring's recreate an explicit line in it. NOT covered: all of NOT YOURS, money, any destructive step, commits beyond the two unless my GO names them.

I did not read: the GitHub compare, PRs 2320-2322, the kit tools, k50's box evidence, the suites' set-up.

PROVENANCE:
- k50, D 105th, 4525dd2183c5, ids, rollback tags, traps, anchoring StartedAt, spec fp | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-105th/HANDOVER.md | read 2026-12-09 (Read, whole)
- k50 entry, no round after it, D 106th reads, D 131st heading, K 112th and K 114th squashes | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-09 (grep -a -n -i; sed 1-27, 301-384)
- no Kintsugi round in D 106th to 131st | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-0[89]_seatD-1[0-3][0-9]*/HANDOVER.md | read 2026-12-09 (grep -c, grep -n 'kintsugi')
- PR 2318 squash, parent, deploy scope, SECUURA_API_URL, suites not run | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatK-115th/HANDOVER.md | read 2026-12-09 (sed 1-40)
- PR 2323 squash, parent, merged_at | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatK-116th/evidence/verify_merged_k116.out | read 2026-12-09 (head -40)
- PR 2317 squash, auth files, deploy carded | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatK-114th/HANDOVER.md | read 2026-12-09 (head -25)
- 84fb5513 = PR 2322, PRs 2320-2322, board time 09:40:11 | /Volumes/DevMASTER/WEDNESDAY/0_Brain/daily/2026-12-09.md | read 2026-12-09 (sed lines 91, 92, 111)
- card BLUF, option a, ruling line | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show secuura-kintsugi-deploy-pr2318-pr2323-1209)
- gateway bakes its spec copy | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate453-pr2323-ks2425-read-confirm-verb/verdict.md | read 2026-12-09 (grep, line 114)
- k48 anchoring, split launcher, anchoring rollback a wallet recreate | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-98th/HANDOVER.md | read 2026-12-09 (grep)
- demo wallet sha16s | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-121st/HANDOVER.md | read 2026-12-09 (grep, line 19)
- Kintsugi wallet sha16s | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-127th/HANDOVER.md | read 2026-12-09 (grep, line 31)
- REDIS rotation lesson | /Volumes/DevMASTER/WEDNESDAY/0_Brain/learnings/_ledger.md | read 2026-12-09 (grep, line 32)
- form, header, standing rules | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD104_kintsugi_k50_at_4525dd21.md | read 2026-12-09 (Read, whole)

COORDINATOR'S STAMP.
