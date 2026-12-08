# DRAFTER REPORT: gate 452 (PR 2318, production-mode gateway delta), 2026-12-08

## What I read (whole unless said)
- Gate 450 COMMISSION.md, verdict.md, STATUS.md; the listing of its `_work/` (names only).
- Gate 451 COMMISSION.md (newest form).
- READY mail of Seat C 75th, `/private/tmp/wed_newmail/batch_20261208T054417Z.txt`.
- Seat C 74th `HANDOVER.md` and `q_body.md` (folder `2026-12-08_seatC-74th`); the folder listing.
- Card by `decision_queue.sh show` to `/private/tmp/claude-501/s/478026292838/scratchpad/card_pr2318_1208.txt`.
- GitHub GET as kksecura (login printed `kksecura`), 05:45:04 to 05:45:28 UTC: PR object, raw body, compare 82a2f2c0...e4229f29 (commits, files, the proxy.ts and documentOwner.ts patches), develop's tip, check-run tally, proxy.ts whole at e4229f29 (lines 640 to 672 read). Copies: `g452d_body.txt`, `g452d_proxy.ts`, `g452d_msgs.txt` in the scratchpad.
- Today's daily note, lines 231 to 243 (by grep), to learn how gate 450 was launched.

## Pins confirmed (my read)
- PR 2318 open, not merged, not draft, mergeable true, unstable; head `e4229f29d792868e7619e7b82722d0bb34be7728`; 14 commits, 19 files, +918 -50; base develop, develop tip `87f83d77b458e7b1f43615f1217e5acb2f931c05`. All equal to the READY mail.
- Body 10445 bytes, sha256 `4d9ee10d0911070bd6c38459d9329878316e95aa75ae3c772c465ebdd7255f62` (jq newline stripped): equal to the brief and the mail. 62 lines.
- Compare: 2 commits (`1678ae715403`, `e4229f29d792`), 6 files with the +/- the brief gives.
- proxy.ts at head: line 653 `router.get('/api/documents/:id/sig-json',`, line 654 its key `'^/api/documents'` (unchanged); line 657 `router.use('/api/documents',`, line 661 `proxy('originate', { '^/api/(v1/)?documents': '/api/documents' })`. Equal to the brief.
- Check rows: 22; 14 success, 4 skipped, 4 failure (k6, Akto, Playwright, Code Security Gates). Equal to the mail.
- Closing-word scan (body and the 2 delta commit messages): 0 hits of a closing word next to a ticket id; planted control caught (1). At-signs in body: 0. Commit messages carry only `Refs KS-2049`.

## Inconsistencies and things to know
1. Card ruling time: the brief says "14:13". The store's `ruled_ts` is 2026-12-08T14:14:28+11:00; the daily note (line 236) gives Kam's taps as 14:13:55 to 14:14:16. The commission gives both.
2. The card's text does NOT cover the gateway line. Its option a says "merges ... once its check says yes". The commission says the merge is ALSO held until Kam rules the new effect. That hold is Wednesday's (the READY mail says the line goes to Kam on a card before any merge, citing your 05:30Z answer). I did not read that answer: confirm before the stamp.
3. The card's effect (ii) says the compose default budget is 2000 a minute. Gate 450 Note/section says non-production 10000. The difference is not this gate's to settle, so it is not in the commission. Wednesday may want it on the budget ticket.
4. C 74th's HANDOVER section 3 expected 4/4 and 2554 in 188. The body and the mail give 5/5 and 2555. A 5th cell was added (probably the dev unversioned control); I did not read the test file. The gate's P7 covers it.
5. The body still says "ruff-checked" (line 4). Gate 450 marked ruff NOT TESTED. Named in P9.
6. The body says originate "does not route" `/api/v1/documents` (line 26, "read in its code, not run"). This decides whether the new effect fixed or changed anything for other callers. P4(b) makes the gate check it.
7. Develop moved (2ce4a5aa to 87f83d77). The re-pin rule is softened: a develop move is recorded, not a STOP; only a head move stops. That differs from gate 450's rule (STOP on either). This is my decision: develop is expected to move.
8. Size: the commission is 22,002 bytes, against gate 450's 16,331. It is larger because of the new-effect census and the method matrix. Trim P4(e) or P4(f) if it must be shorter.
9. Gate 450's `_work/` holds `g450-clone`, worktrees and `g450_home`. The recipe copies from them, so a cp of a large tree is expected.
10. Gate 451's form says the coordinator makes `_work/`. I created only the lane folder (no `_work/`), so Wednesday makes `_work/` before launch. Otherwise the commission tells the gate to write nothing.

## Sentences I am unsure of
- P10's addition of "complete, completes, completed" to the keyword list (Linear also honours these; GitHub does not). It is wider than gate 450's list; keep or drop.
- P4(c) asks for cells for POST and PUT/PATCH/DELETE on the mount. These depend on the gateway's body and CSRF middleware letting a synthetic request through in production mode. The gate may hit NOT TESTED there.
- P4(b) asks the gate to run originate's app in-process "if reachable". That may cost a lot of context. READ ONLY is allowed as a fallback.
- The 14 KB verdict cap is kept from gate 450 although the checks are broader.

## How gate 450 was launched (so 452 can be launched the same way)
Neither its STATUS.md nor its COMMISSION.md names the launcher. The daily note `0_Brain/daily/2026-12-08.md` line 235 does: "Launch line: model claude-opus-5-5 (models_latest.json) -- G1. cockpit add printed pane 516". Earlier gates name the form in full, for example: `cockpit.sh add QA/gate445` with `wed_build_seat.sh`, model claude-opus-5-5 (models_latest.json), row G1. The tools are `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/cockpit/cockpit.sh` (`add <name> <command>`, line 225) and `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/wed_build_seat.sh`. Before the launch, in the same call: usage gate OK, `uptime` load1, and the head and develop re-read on GitHub. Afterwards, `gate_stray_check.sh` (`fleet/`) was run on the lane.

## Not done
No commit, push, mail, tmux, board or GitHub write. The only writes are the lane folder, these two files and the scratchpad copies.
