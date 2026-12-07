# BRIEF: Seat D 103rd, Secuura/Blockchain-D. DEPLOY seat (`claude-opus-5-5`, routing row C6), KINTSUGI ONLY, ONE round: k49 at `a884cf7f3765ab0c7f8b65b558c19591844a1e52`, RUN FROM D 102nd's KIT IN PLACE. READ-IN FIRST (read-only), then ONE QUESTION mail, then WAIT for `GO KINTSUGI (Seat D 103rd)`.

Nothing here is a GO. No box write of any kind (tag, rsync, upload, build, swap, REVISION, any file written on the box) before that GO mail. Until then the box is read only, through the kit's read-only runners only.

## WHY YOU, AND WHAT IS ALREADY DONE
Kam ruled card `secuura-kintsugi-clear-then-deploy-a884cf7f-1207` = a. The clear-out half is done (D 101st). D 102nd planned the deploy half read-only, built and control-tested the kit, and changed nothing on the box. Wednesday accepted its plan. D 102nd's context is full, so you run the round. The running commit is still `revision=43507b009dfc`, round_stamp k48.
`REC102` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/`. `REC` = `.../5_Project_History/<machine date>_seatD-103rd/` (yours, new). `SP102` = `/private/tmp/claude-501/s/019081066966/scratchpad`.
Facts below marked D102 are D 102nd's claims. Wednesday read its plan mail, derive summary and HANDOVER, not its kit, F2 or F3 files. Cite them as D 102nd's; do not re-derive.

## READ-IN, EACH WHOLE, THEN CHECK
1. `REC102/HANDOVER.md` and `REC102/mail/01_plan.txt`. Hash HANDOVER.md and say its sha256 and bytes (it grew after the plan; Wednesday's last read is in the QUESTION she answers).
2. FIRST COMMAND, read-only, can fail: `bash 'REC102/tools/kitpaths_d102.sh'` (full path). It must print `KITPATHS PASS`, rc 0. It proves the kit paths and SP102 exist. A reboot clears SP102: if SP102 or any kit path is missing, that is a STOP and a QUESTION, not a rebuild and not a re-key. Say the rc and the two control lines.
3. Gate check, read-only: run `REC102/tools/golic_d102.sh` with no licence file. Expect rc 4 and "no licence file" (D102 F2: the real run refuses with no GO; a planted licence via `GOLIC_FILE` always exits 5). If it passes before any GO exists, STOP. Never create `mail/go_kintsugi.licence` before the GO.
4. Identity (drafter's read of `5_Project_History/history.md`): `/usr/bin/grep -a -i -c 'seat d 103rd'` = 0; heading form `/usr/bin/grep -a -n -i -E '^## .*seat d 103rd'` = 0; no `seatD-103rd` folder. Control: the heading form for `seat d 101st` prints line 1. Re-run all; a non-zero on the first three is a STOP and a mail. Model field on your pane: if it differs from the header, say so in your first mail and do nothing on the box.
5. Box facts that can have moved since the plan, through `rorun_d102`, `rodb_d102` and `rocfg_d102` only (the runners the kit names). Say each figure next to D102's:
   - Box date by `boxdate_d102`. The kit's Phase 0 stamp `pre-20261207k49` is tied to box date 20261207 UTC (bphase2 STOPs on any other date). After 00:00Z the HANDOVER says: regenerate with `--boxdate 20261208`. Say which applies. Do NOT regenerate yet: it moves about 95 kit files (D102 F2 point 2) and breaks the kitpaths manifest. If 20261208 applies, your QUESTION asks Wednesday to rule on regeneration, naming the tool `rekey_b_d102.py`; do it only if her GO says so, exactly as the HANDOVER and F2 describe, and keep the diffs.
   - Free disk, D102 138,156 MB, against the 60,000 line.
   - REVISION head, D102 `revision=43507b009dfc`, k48 (326,278 B, sha16 `1acb009b289f05de`).
   - Priors census, D102 54 of 54 intact, moved 0.
   - Compose config render sha16 through `rocfg_d102`, D102 `f9e93282b86d298c`.
   - develop's tip against the pin (D102: tip `45e0ad4bbd5d92b739b74ff514c898815a56052b`, 4 past the pin). The pin is fixed; a moved develop is only noted.
   - A difference in REVISION head, priors or config sha is a STOP.
   - Read `uptime` (load1 of 24 or more on the Mac: wait and read again before any build). Say whether the kit's ssh lines carry `ServerAliveInterval=30` (D102: boxrun does). Do not edit the kit for it.
6. Two kit gaps to handle in the QUESTION (the kit may not be edited; D102 did not flag them):
   - `send_d102.py` refuses any mail whose body line 1 is not `Seat D 102nd` or whose subject does not end `(Seat D 102nd)`. You may NOT use it for your mail. Make a copy in `REC/` (not in `REC102/tools`), with the same three counted edits to `Seat D 103rd`, diff kept, and DECLARE it. Say so in the QUESTION.
   - `golic_d102.sh` greps the licence for the literal line `GO KINTSUGI (Seat D 102nd): pin a884cf7f3765ab0c7f8b65b558c19591844a1e52` and for `d48ab0b966fcd62b`. Wednesday's GO is headed `(Seat D 103rd)`. The GO is to carry the kit's literal 102nd-form line on its own line as the licence text, with the order sha16. Write the licence only from that mail, verbatim. If the verbatim file does not pass the gate, that is a STOP and a QUESTION: no edit of the gate, no hand-typed line.

## THE QUESTION MAIL
ONE, SHORT: `[Secuura/Blockchain-D -> Wednesday] QUESTION: ready for GO, k49 at a884cf7f (Seat D 103rd)`. Body line 1 exactly `Seat D 103rd`, to Wednesday only, no at-sign. It carries: the kitpaths result; the gate refusal; the HANDOVER sha256 and bytes; the item 5 figures with every difference named; the two gaps of item 6; launcher warnings VERBATIM (any F-xx, KS-907, missing key lines your launcher printed); pane statusline figure, read from the pane, never a token count. Then WAIT. Act only on her mails carrying `(Seat D 103rd)`.

## WEDNESDAY'S DECISIONS (binding)
1. The set stands: build originate and migrations, then auth and kyc. Swap originate, then kyc, then auth. migrations is built, never run, never recreated. Order file `originate\nkyc\nauth\n`, sha16 `d48ab0b966fcd62b`.
2. kyc carries five commits (KS-1882, KS-2341, KS-2280, KS-1081, KS-2032): accepted. Gates 413 and 406 touch only kyc's dropped tests (D102's read, accepted).
3. api-gateway is NOT in the round: no build, no sync of it or of docs/. The box keeps serving its present spec.
4. migrations rollback stays as the kit has it (no extra tag). Record `dev-migrations:latest` = `5c9f2e27d989` before the build in your handover lines, as the image a full restore would need. Phase 0 tags the exited container's image `5664ac431c70`.
5. demo-service: leave it alone.
6. A failed originate or migrations build is a STOP before any swap, then ask the owner (postgresql18-client resolves on the box's base only the build shows).
7. A failed batch is never re-run. The kit has zero re-runs and its driver refuses after a failed batch (D102 F2 ADDENDUM, 29 of 29 controls).
8. THE KIT RUNS IN PLACE, unchanged. You run D 102nd's tools from `REC102/tools` and `SP102`, and edit none of them. The tools write their evidence under `REC102/evidence/`: DECLARE that in your first mail and in DECLARED. If a tool must change to run at all, STOP and QUESTION. You keep your own `REC/` for mail, STATUS, STATE and HANDOVER.

## AFTER `GO KINTSUGI (Seat D 103rd)`
The GO is to name: pin, set, order, order sha16, shfp, KS-2400 verdict per service, untouched list, no prune, context lines, and the licence line of item 6. Then, as D102 plan items 3, 5, 6, 7, 11 and its HANDOVER items 1 to 6 give them (cite, do not re-derive):
1. Save the GO text verbatim to `REC102/mail/go_kintsugi.licence`; run the gate; it must pass.
2. Re-read `free_mb`: below 60,000 is a STOP. Read `uptime` again. Context under 70 on the pane at the build launch, or STOP and ask.
3. Phase 0 (`bphase1` and on, through the kit's wrappers only; never a hand call of boxrun, upload, upfile or rsync).
4. rsync: DRY run first with its count (D102: 25 paths) and the wrong-range control, then the real one.
5. Build: `buildlaunch` writes two batch lines, originate migrations first, then auth kyc.
6. `verify_build` equals D102's prediction REBUILT 4 / UNCHANGED 29 / NOIMAGE 3, or STOP. shfp equals `c2fd2fd88ea0cb3b` for all four, or STOP. The contentfp table: a changed file outside D102's prediction is a STOP.
7. Swaps through `bswap_d102.sh` in three parts: `k49o`, `k49k`, `k49a`. Between parts: one STATUS mail and a statusline read. Each part's own gate needs the previous part proven.
8. REVISION write through `brev` (head `revision=a884cf7f3765`, round_stamp k49, `REVISION.pre-a884cf7f3765-k49` preserved, ONE trailing newline; fill the 42 `__X__` of the draft from measured values only).
9. The sweep (D102 plan item 7), then `watch15` (writes `evidence/kintsugi/E14_watch15.txt`). No request to any auth or anchoring route.
10. `STATUS B (Seat D 103rd)`: services swapped, image ids, the REVISION line, sweep results, free disk after (under 60,000: say so; the prune card is Wednesday's), the card id beside the measured running commit. Then HANDOVER FINAL and WAIT. Rollback only on Wednesday's word (form in D102 plan item 6).

## CONTEXT LINES (the pane statusline, never a token counter)
A STATUS line at each part. At 82 or more between parts: stop, write HANDOVER, one STATUS mail, WAIT. Never start a swap at 85 or more. Never launch the build at 70 or more. Open no memory note; long outputs go to files in `REC`.

## STOPS
Everything above, plus: pin mismatch; kitpaths or gate failing; box date other than the kit's without Wednesday's word; REVISION, priors or config sha moved; a build failure; shfp or verify_build unequal; free under 60,000 before or 45,000 during the build; any runner refusal (QUESTION with the refusal shown, no edit of it); a failed batch.

## NOT YOURS
Demo, demo-pk and production: not touched or read. Anchoring, security, api-gateway, nft-certificate, wallet-connector, demo-service, demo-overlay, pgbouncer, nginx-gateway untouched. No image prune, no volume verb, no build-cache verb. No migration run. No message to any person; nothing posted or moved on any ticket or PR; no merge. No `az`. Never open any 4_Credentials or 3_Access_Keys file (the kit reads its own keys; you only check they exist).

RULED BY KAM, NOT YET IN AN ARTEFACT: card `secuura-kintsugi-clear-then-deploy-a884cf7f-1207` = a is the round's authority and is already in D 102nd's brief; none other lands here.

## AUTHORITY
The owner's card and nothing wider, with every box change also needing Wednesday's `GO KINTSUGI (Seat D 103rd)`. NOT covered, the owner's: demo, demo-pk, production, money, messages to people, any prune, any volume, the build cache, any migration run, any destructive step, PRs after the pin.

I did not read: the kit tools beyond golic, kitpaths, send, boxrun, bswap lines and the rekey usage; any box evidence file; REC98 or REC101; the other F-files.

STAMPED BY WEDNESDAY: the DRAFT and the drafter's report read whole by me. D 102nd has been told to wrap; its pane is closed before your launch, so SP102 rests on the measurement that a closed session's scratchpad stays (your first command proves it or fails). Where REC102/HANDOVER.md says D 102nd stays up, this brief wins. The licence line of item 6 will be in my GO on its own line, in the kit's 102nd form, by my decision. THE CLOCK: the box date rolls at 00:00Z and the kit is tied to 20261207; keep the read-in short and send the QUESTION as soon as items 1 to 6 are done; a roll before Phase 0 is done is the STOP of item 5, never a hurry.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-08 08:58

PROVENANCE:
- HANDOVER, kit-in-place ruling, kitpaths command, IF I DIE | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/HANDOVER.md | read 2026-12-08
- plan items, figures, rollback ids, order, predictions, context estimate | /private/tmp/wed_newmail/batch_20261207T215314Z.txt | read 2026-12-08
- Wednesday's decisions 1 to 8 | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD102_ANSWER_plan_accepted_fresh_seat_runs.md | read 2026-12-08
- form, header, NOT YOURS, after-GO, card | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD102_kintsugi_k49_at_a884cf7f.md | read 2026-12-08
- form of a GO | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-07_seatD98_ANSWER_plan_and_GO_KINTSUGI.md | read 2026-12-08
- kit facts, gate tests, box-date tie, regeneration, no-licence rc 4 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/evidence/kit/F2_summary.txt | read 2026-12-08
- box facts, priors, disk, rollback ids | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/evidence/kintsugi/F3_summary.txt | read 2026-12-08
- licence line hard-coded to the 102nd form | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/tools/golic_d102.sh | read 2026-12-08
- mail sender hard-coded to the 102nd form | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/tools/send_d102.py | read 2026-12-08
- kit paths check and its controls | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-102nd/tools/kitpaths_d102.sh | read 2026-12-08
- ordinal counts, 103rd absent, 101st control | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/history.md | read 2026-12-08
