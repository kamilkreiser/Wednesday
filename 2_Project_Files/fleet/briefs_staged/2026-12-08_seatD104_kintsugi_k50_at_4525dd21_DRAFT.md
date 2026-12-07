# BRIEF: Seat D 104th, Secuura/Blockchain-D. DEPLOY seat (`claude-opus-5-5`, routing row C6), KINTSUGI ONLY, ONE round: k50 at `4525dd2183c57d02892ce1d4d1175eee15f997c1`. PLAN FIRST (read-only, then ONE plan QUESTION), then WAIT for `GO KINTSUGI (Seat D 104th)`.

Nothing here is a GO. No box write of any kind (tag, rsync, upload, build, swap, REVISION, any file written on the box) before that GO mail. Until then the box is read only, through read-only runners only.

## WHY YOU, AND WHAT IS ALREADY DONE
Round k49 is done on Kintsugi (Seat D 103rd, from D 102nd's kit). Kam has now ruled the next round (section RULED BY KAM). You plan it, then run it after my GO.
`REC103` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-103rd/` (HANDOVER.md, STATE.md, DECLARED.md, mail/, reads/, tools/send_d103.py). `REC102` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/` (the k49 kit: tools/, evidence/kit, evidence/kintsugi, evidence/swapset, mail/go_kintsugi.licence). `REC` = `.../5_Project_History/<machine date>_seatD-104th/` (yours, new).
Facts marked COORDINATOR are my reads: re-read each yourself before acting and say where it differs. Facts marked D103 are D 103rd's claims in its HANDOVER: cite them as its, do not re-derive what you need not.

## READ-IN, EACH WHOLE
1. `REC103/HANDOVER.md`, `REC103/STATE.md`, `REC103/DECLARED.md`. Hash HANDOVER.md (sha256 and bytes) and say so.
2. `REC102/HANDOVER.md` (the kit, its traps), and `REC102/evidence/kit/F2_summary.txt` for what the gates are keyed to.
3. Identity (my read of `5_Project_History/history.md`): D 103rd wrote its entry, so the heading form `/usr/bin/grep -a -n -i -E '^## .*seat d 103rd'` should print a line (that is your control), and `/usr/bin/grep -a -i -c 'seat d 104th'` = 0, heading form for `seat d 104th` = 0, no `seatD-104th` folder. Re-run all; a non-zero on the last three is a STOP and a mail. Model field on your pane: if it differs from the header, say so in your first mail and do nothing on the box.
4. Mail: `[Secuura/Blockchain-D -> Wednesday] <KIND> ... (Seat D 104th)`, body line 1 exactly `Seat D 104th`, to Wednesday only, no at-sign. Act only on Wednesday mails addressed to Seat D 104th; D 103rd saw her leave `(Seat D NNN)` out of a subject once, so check body line 1 too. The kit's `send_d102.py` and D 103rd's `send_d103.py` each refuse any other seat: make your own copy in `REC`, counted edits, diff kept, DECLARED.

## COORDINATOR'S READS (re-read each yourself; say your own figure beside mine)
- Kintsugi runs commit `a884cf7f3765ab0c7f8b65b558c19591844a1e52` (round k49). Running: originate `b38d209ad544`, kyc `93ba1c42a785`, auth `100b2159a187`. Rollback tags `pre-20261207k49` (D103 lists the ids in its HANDOVER; they must survive this round).
- develop's tip is `4525dd2183c57d02892ce1d4d1175eee15f997c1` (GitHub, read as kksecura on Mon 7 Dec 2026, late evening UTC). The compare `a884cf7f3765...develop` holds five commits, oldest first: `9e21b3b3c20d` (PR 2311, KS-2017, services/originate), `c629ea9d694f` (PR 2313, KS-1536, services/originate), `2345bb97c72f` (PR 2314, KS-1831, services/originate), `45e0ad4bbd5d` (PR 2312, KS-1890, services/tenant-provisioning), `4525dd2183c5` (PR 2315, KS-1831, services/originate plus packages/shared and package-lock.json). By their file lists no migration is among them. That is not a file-by-file read: YOU verify, and any `.sql` in the range is a STOP.
- Kintsugi runs a tenant-provisioning container today: image `6459dd5857c9`, started 2026-11-04.
- THE PIN for k50 is `4525dd2183c57d02892ce1d4d1175eee15f997c1` and nothing newer. If develop moves again, note it; the pin stays.
- D103 (its ls-remote, not mine): the same tip, five merges past a884cf7f3765. Its HANDOVER line "No deploy of them is licensed. Each Kintsugi round is carded to Kam first" is now met by the card below.

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam answered card `secuura-kintsugi-next-round-five-merges-1208` on the live board on 8 Dec 2026, verbatim: "Decision secuura-kintsugi-next-round-five-merges-1208: b — Deploy all five now". Option b's detail on the card, verbatim: "One round moves originate and tenant-provisioning. If either unmeasured point is missing, tenant creation from Platform S on Kintsugi is refused until a rollback or a fix."
Scope: Kintsugi only. Demo, demo-pk and production are not touched. This card is the round's authority; where it must land: the plan QUESTION, STATUS B and your HANDOVER FINAL quote it beside the measured running commit.

## WHAT THE PLAN QUESTION MUST CARRY (read-only work, then ONE mail)
1. **Your own reads:** develop's tip and the five-commit range by your own clone at the pin (your clone, detached, deploy key given per call, as the k49 clone script did; never open a key file); the pin equals `4525dd2183c57d02892ce1d4d1175eee15f997c1` exactly; `merge-base --is-ancestor a884cf7f3765 4525dd2183c5` rc; commit and file counts; any `.sql` (STOP). The box, read only: REVISION head, running image ids, free disk, boxdate, priors census, compose config sha, tracker (D103 says 59/058: say yours). A difference you cannot explain is a STOP.
2. **Census PREDICTION at the pin:** per service, which images rebuild and which containers are swapped. `packages/shared` changed in PR 2315, so say which OTHER services' images change because they copy it (auth and kyc at least; name every one), and for each: swapped, or left running its present image, with the reason. Every service you would leave on a changed image is a numbered line for my decision. Say what you predict for `verify_build` (rebuilt / unchanged / noimage), shfp, and the contentfp table; say whose number each is (yours, not D102's c2fd2fd88ea0cb3b, which belongs to k49).
   - **tenant-provisioning:** the box runs image `6459dd5857c9` from 2026-11-04. Say: is it in the compose file and in the kit's build, rsync and swap sets today; how its image is built; whether Phase 0 would tag it (rollback must exist before its swap: if Phase 0 does not cover it, say how you would make one, or QUESTION); its env_file and ports by reading the compose only (no value read); its health check.
   - **migrations:** shares originate's Dockerfile; built if originate is, never run, never recreated, as in k49. Say what rolls back its image.
   - **Anchoring and security:** not recreated unless the census says their image changed; if it does, that is a QUESTION first, never a swap (the wallet rule, KS-535).
3. **Kit reuse, decided in the plan:** D 102nd's kit is keyed to pin a884cf7f3765, to box date 20261207, to its own REC and scratchpad, and its licence gate wants the 102nd-form line and the k49 order sha16. D103: "a new round needs its own kit and gate." Say: what runs in place unchanged, what must be re-keyed (list files and counts), and how (a copy under your `REC/tools`, counted edits, diff kept, positive and negative controls, a new kitpaths-style check, the old tools left untouched because k49's evidence rests on them), what the box date does to Phase 0 (box date now is a new UTC day: the stamp becomes `pre-<box date>k50`; k49's tags stay), and how the REVISION wrapper and its stale `want` line are handled. Is `SP102` (`/private/tmp/claude-501/s/019081066966/scratchpad`) still present? Do not rebuild it silently: say.
4. **TWO READ-ONLY MEASUREMENTS** for Kam before the swap. They are a REPORT, not a new hold: Kam has ruled the deploy. For each, say what you read, where, and the answer, or UNMEASURED with the reason:
   (a) Does a real provisioning key's JWT on Kintsugi carry the scopes that PR 2312's new platform-administrator rule asks for? (Name the rule and its scope strings from the code at the pin; name where the key's scopes are configured on Kintsugi.)
   (b) Does Platform S send `tenantSlug` in the form the new code expects? (Name the field's expected form from the code at the pin, and where Platform S's caller builds it, wherever that is readable to you within your folder rules.)
   If measuring either would need a secret printed or decoded, any write, or a request to a live route, you do NOT do it: say so and mark UNMEASURED.
5. **Free disk and build size,** the 60,000 MB line before and 45,000 during the build; arithmetic against free for every image you would build.
6. **Rollback path per service** (form: tag `dev-<svc>:pre-<box date>k50` back to `latest`, then compose `up -d --no-deps --force-recreate <svc>`, on Wednesday's word only), with the image ids you read for each service you would swap.
7. **The sweep after:** health, KS-535, non-final, WRONGPASS/NOAUTH/FATAL, tracker, `mailenv` booleans unchanged, running commit per service, plus a tenant-provisioning check you name; the gateway's served spec reported as CHANGED or UNCHANGED (D103 read it unchanged at k49: say your own reading).
8. **Swap order** proposed with its order sha16, the REVISION line predicted, the licence line the GO must carry, launcher warnings VERBATIM, pane statusline figure read from the pane (never a token count).
Then mail ONE: `[Secuura/Blockchain-D -> Wednesday] QUESTION: plan, k50 at 4525dd21 (Seat D 104th)`. SHORT, evidence by path, built so that my GO (form: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatD98_ANSWER_plan_and_GO_KINTSUGI.md`: pin, set, order, order sha16, shfp, per-service verdict, untouched list, no prune, context lines, licence line) can be written from it. Then WAIT.

## AFTER `GO KINTSUGI (Seat D 104th)`
Staged as k49: licence file from the GO text verbatim, gate must pass (no gate edit, no hand-typed line); re-read free disk and uptime; Phase 0 rollback tags BEFORE anything else changes (through the kit's wrappers only, never a hand call of boxrun, upload, upfile or rsync); rsync DRY first with its count and a wrong-range control, then real; build (originate and migrations first, every build succeeded before any swap); verify_build and shfp against YOUR predictions, equal or STOP; contentfp table, a changed file outside your prediction is a STOP; swaps in parts, one STATUS mail and a statusline read between parts, each part proven before the next; originate and tenant-provisioning move in this one round as the card says. Standing rules carried unchanged:
- The KS-535 wallet rule: the demo wallet mnemonic never reaches Kintsugi; anchoring and security are not recreated unless the census says their image changed, and then a QUESTION comes first.
- No migration run without a QUESTION. No image prune, volume verb or build-cache verb without a card.
- A failed batch is never re-run; a failed build is a STOP before any swap.
- REVISION entry only through the kit's wrapper, the seat named honestly as deployer (D103's answer allowed the deployed_by edit and the sweep before the REVISION write; cite it, ask again if your wrapper differs).
- After the swaps: the sweep, then a 15-minute watch (`watch15`), no request to any auth or anchoring route.
- `STATUS B (Seat D 104th)`: services swapped, image ids, the REVISION line, sweep results, the two measurements restated, gateway spec CHANGED or UNCHANGED, free disk after (under 60,000: say so; the prune card is mine), the card id beside the measured running commit. Then HANDOVER FINAL and WAIT. Rollback only on my word.

## CONTEXT LINES (the pane statusline, never a token counter)
A STATUS line at each part. At 78 percent between parts: stop, write HANDOVER, one STATUS mail, WAIT for a successor (this replaces D 103rd's 82). Never start a swap at 85 or more. Never launch the build at 70 or more (carried from D 103rd's brief). Open no memory note; long outputs go to files in `REC`.

## TRAPS (quoted from D 103rd's HANDOVER)
- "revrun_d102 (via brev) leaves its tamper copy on the box under /tmp (this round: /tmp/tmp.CWmFyr9gNA). Leave it; Wednesday routes it."
- "i0db_d102's REVISION line prints a stale 'want' (4764b2cfbc28, 314632, 2d9392e0ba29935f). The measured head is what counts; Wednesday routes the kit fix."
- "send_d102.py refuses any seat but 102nd (copy it, three counted edits), and refuses a body holding the placeholder form, so a diff of the draft must show it as [X] in the mail."
- "The kit's read-only runners refuse postswap (psql), fatal and healthwin (docker exec). postswap runs through rodb_d102; fatal and healthwin do not run outside a wrapper."
- "The coordinator may leave '(Seat D NNN)' out of a subject. Watch for any Wednesday mail addressed to Blockchain-D, and check body line 1."
- Also D103: the kit's own leftovers on the box (.rebuild-seatD102), the old `dev-migrations:latest` `5c9f2e27d989` still on the box, and the 33 k49 rollback images (map `phase0.pre-20261207k49.map`) must not be pruned or retagged.
- D102 HANDOVER: boxrun, upload, upfile and rsync are ungated by hand; phase2_d102.sh is broken and unused; the REVISION entry ends with ONE newline; watch15 writes `evidence/kintsugi/E14_watch15.txt`, not stdout.

## STOPS
Pin mismatch; a `.sql` in the range; a census that implies a wallet recreate (anchoring or security); kit gate, kitpaths-style check or runner refusing (QUESTION with the refusal shown, no edit of the refusal); REVISION, priors or config sha moved without explanation; a build failure; verify_build or shfp unequal to your prediction; free under 60,000 before or 45,000 during the build; a failed batch; a tenant-provisioning swap with no rollback image.

## NOT YOURS
Demo, demo-pk and production: not touched or read. Anchoring, security, api-gateway (unless your census names it, then a numbered line for me), nft-certificate, wallet-connector, demo-service, demo-overlay, pgbouncer, nginx-gateway untouched. No message to any person; nothing posted or moved on any ticket or PR; no merge. No `az`. Never open any 4_Credentials or 3_Access_Keys file. Read, decode or print no secret, token or key value.

## AUTHORITY
Kam's card above and nothing wider, with every box change also needing my `GO KINTSUGI (Seat D 104th)`. NOT covered, the owner's: demo, demo-pk, production, money, messages to people, any prune, any volume, the build cache, any migration run, any destructive step, PRs after the pin.

I did not read: the kit tools themselves, any box evidence file, REC103's mail or reads, the GitHub compare.

PROVENANCE:
- k49 done, running ids, rollback tags, traps, develop past pin, kit keyed to REC102 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-103rd/HANDOVER.md | read 2026-12-08
- k49 sequence, tracker 59/058, kit run order | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-103rd/STATE.md | read 2026-12-08
- send copy, kit in place, evidence location | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-103rd/DECLARED.md | read 2026-12-08
- kit keyed to pin, box date, scratchpad, kitpaths, rollback ids | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/HANDOVER.md | read 2026-12-08
- form, header, staged shape, plan items, NOT YOURS | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD103_kintsugi_k49_run_from_d102_kit.md | read 2026-12-08
- plan items asked of a full plan | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD102_kintsugi_k49_at_a884cf7f.md | read 2026-12-08
- last round's gaps (gate and sender hard-coded to the seat, box-date tie) | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD103_DRAFTER-REPORT.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | __TIME__
