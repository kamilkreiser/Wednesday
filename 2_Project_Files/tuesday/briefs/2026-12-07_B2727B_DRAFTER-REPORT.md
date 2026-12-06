STARTABLE: YES - kit B2727B for seat R432 (MPS records, no gate) is whole, scanned, measured and stamp_check exits 0; Tuesday still reads THE TEXTS whole and re-reads the names card before the stamp.
READ-LIST: 134150 bytes by `readlist.py` (kit 68604 + sidecar 7380 + the named spans of the project CLAUDE.md, VERDICT B2632, CLARIFICATIONS, BACKLOG, JIRA.md, history, the PR body and B2606B), under 220 KB.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2727B_SEAT-R432_mps-mr3-pr242-records-names-ruling-and-followup-ticket.md` (68604 bytes, 0 bytes above 126, 9 four-underscore lines: 8 slots + last line). Sidecar `.measured` beside it (69 claims, 69 measured, `stamp_check.py` exit 0 run alone). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s459/d2727b/`.

Size: over the 40 KB aim. 24.4 KB of the 68.6 KB is the 75 frozen texts (the bodies Tuesday approves byte for byte); the other 44 KB is the B2724C form kept whole (chain, closed list, checks, REFUSE, hold). I did not cut the form: each part is a STOP or a check an earlier kit of this shape needed.

## BLUF
One create (MPSCALC-442, the names half), one comment on MPSCALC-439 (+ at most one move), then ONE root records commit: `C-218` (the names ruling, quoted) and `C-219` (PR 242 landing, gate B2632, the four Minors placed), five BACKLOG rows, a JIRA.md section, a history entry. Defaults: JIRA DRY, MOVE-439 STAY, RECORDS DRY. No STOP-class question.

## Facts re-read at source (07:29:32 to 07:37:03, all as the stopped drafter's 06:36 to 06:46 reads; instruments in the kit)
- MPS main `4494f2d9bbba40eff816731660e605a1e0e56b72` = BASE (GET 07:29:54 and again 07:36:45 by `--jq .sha`); 0 open PRs; PR 242 closed/merged, head `0d1d1038`, 1 commit, 15 files, +822 -70; trees equal `c98bbbbd`; check-runs 9/9 and 8/8; code-scanning 0, Dependabot 0; `pulls/99999` 404 (printed).
- Jira: 439 Backlog 0 comments; 440 (41700); 434 (41734, 41735); 435-438 (41736-41739); 121 Done 4; 441 Backlog 0; 99999 404; 442 404; census Done 273 / not Done 168 / `key > MPSCALC-441` 0 / `created >= 2026-12-05` 0. Controls for the marker searches fire (440 and 434 markers 1 each).
- Root repo: HEAD = main = `4bfef1d8`, status empty, 107 refs, no `records/b2727b`, no lock, `.tools/b2727b` absent, 4 root file lines/bytes/sha equal the chain.
- Evidence rows P01-P16 16 PASS 0 DIFF, planted control DIFF 1; `MPSCALC_439_` 11 and 8 (control `MPSCALC_999_` 0).
- Hashes by program in my last pass: 20 path+sha256 pairs all PASS (scanner source full sha256, four B2496 tool prefixes, B2606B kit prefix, four root files, ten BASE blobs), plus a wrong-prefix control that fires.
- Texts: 75 labels, 0 bracket mismatches (re-parsed from the kit itself), 0 hits in both forms, scanner 11/11 controls, wrapper 8/8, `x_by_Kam_y` fires, short closing line fires. The commit message (not a labelled text) also scanned: 0 hits; its trailer trips the scanner's version-number kind, so the kit exempts the trailer.
- Records assembly measured by `asm.py` over copies: added lines CLARIFICATIONS 19, BACKLOG 30, JIRA.md 8, history 7 (both slots), prefixes and history tail exact. This replaced the first drafter's unfinished "predicted ... 23" sentence.

## DIFFERENCES from the facts above and from the first drafter
1. The sweep's "landing notes for 439, 440 and 434-438": only 439 has none (as the first drafter found).
2. **Jira text search is fuzzy unquoted**: `Scale Plus` 2 (439, 361), `two-tier` 82, `MPS #242` 3. The first drafter's 1 / 2 / 0 are the PHRASE-QUOTED results (reproduced). The kit now says every text search is phrase-quoted.
3. First drafter's `### C-217` line 3898 is 3905; `BACKLOG.md` and `JIRA.md` are in the project ROOT, not `1_Project_Definition/`.
4. The first drafter said the ruling was "frozen from the decision record" without a read. I read the card with `decision_queue.sh show <exact id>` (scratch `card_names.txt`): ruled, choice a, `ruled_ts 2026-12-05T11:52:02.398510+11:00`, and option a detail equals C218-2 letter for letter. No card id is in the kit (0 by grep).
5. The first drafter's REFUSE 2 would fire on the seat's own `.tools/b2727b/` (Step 0 copied the kit there first). Fixed: REFUSE 2 is tested before anything is made.
6. Commission says the sweep names X-lanes; this lane has none. No MPS pane exists (tmux 07:32:50); no other staged kit names the MPS project (grep with a positive control on the Composer kit).
7. DRAFTER_RULES says the launch line is `cockpit.sh add ...`; the kit uses `launch_when_cool.sh`, as B2606B and today's B2724D do (their form). Rules win if Tuesday prefers: say so at the stamp.

## D-decisions (drafter's)
- D1 Model Opus (row C7, line 97 of model-routing.md: a client-board write posts only an approved body; `claude-opus-5-5`, models_latest.json line 17; brief_seat.sh line 31). Same as B2606B.
- D2 One ticket only (442). The import ticket is NOT filed: its two findings (F-1, F-3) are BACKLOG rows 1 and 3, as the first drafter chose.
- D3 `REC-LAND-242-439-07DEC` and `REC-NEW-TWOTIERNAMES-07DEC` kept as the markers.

## Questions for Tuesday (5; none STOP-class; each default is in the kit)
- Q-1 Move MPSCALC-439 to Done? All four acceptance lines read met on the drafter's reading, with the real book's header texts unread (ticket calls that separate). Proposed MOVE; **default STAY** (slot MOVE-439).
- Q-2 Read the acceptance of 434-438 here? **Default no** (BACKLOG [B2616B-OWED-5], C-213 own it).
- Q-3 Move 440? **Default no** (its Q4_26 clause NOT MEASURED).
- Q-4 File the import ticket now? **Default no.**
- Q-5 Texts go to the client board (Jira write): **default** Tuesday reads THE TEXTS whole at the stamp; JIRA slot stays DRY until then.

## WAIT LINES (the seat's fixed STATUS last lines)
- `STOPPED: NEEDS TUESDAY <one question>`
- `STOPPED: NEEDS TUESDAY the create returned <key>, the texts name MPSCALC-442`
- `STOPPED: NEEDS TUESDAY MPSCALC-<k> has comment <id> from a human: <first 120 characters>`
- `RECORDS DRY RUN ONLY: <n> payloads built, nothing posted`
- `HANDOVER B2727B: next <step> <write> | done <steps>`
- `READY B2727B: Jira: created MPSCALC-442; commented <id>; moved <MPSCALC-439 or none> | records <commit sha or held and why> | held <writes and why, or none> | DONE-WHEN <n> of <n> MET | evidence 16 PASS 0 DIFF | duplicate guard as drafted | PRIOR WORK section present`

## Stamp checklist, items 11 and 13 to 16
- 11 (outside the frame of "every kind empty"): (a) the commit message: scanned by me, kit tells the seat to scan it; (b) the branch and worktree names: banned in texts by the wrapper, not tested elsewhere (a limit); (c) the seat's STATUS and HANDOVER files: not scanned, not copied into any project record (a limit).
- 13: rules against each other: wrapper bans MPSCALC-443+ and the texts name 442 only; "no history entry beyond the one in the texts" vs the one history entry (named in the HOLD); the scanner's version-number kind vs the texts (0 hits). 20 pairs hashed.
- 14: REFUSE 1 prints 0 on a correct stamped copy and fires nothing; REFUSE 2 corrected (above); REFUSE 6 exempts the seat's own pane; REFUSE 7 `07Dec` is today only by design: a launch after midnight needs a re-stamp.
- 15: no other staged kit writes MPSCALC or this root (program, positive control); no security surface, no code change.
- 16: main has not moved from BASE; every state word in the texts (open, owed, unmerged, pending) checked: 258 and 440 are Backlog (open), the rest is history. X309, X310, X313 and the N-lanes are other projects.

## UNMEASURED
Real Q1 27 header texts; the hosted state of anything; PR body counts and the six mutants are RELAYED (counts 755/767, 202/209, 3893 read from the PR body; 19 cells = 11 + 8 counted); the review was read, not re-run; the drafter ran no helper of the seat (the seat writes its own, nothing was compiled or posted); whether a records pass later in the day moves root HEAD (REFUSE 5 covers it).

## Outside the fences (disclosure)
Read: `decision_queue.sh show` on one exact id (rule allows); tmux pane list; the B2724D kit's launch section; the B2723 sweep's MPS lines; the stopped drafter's scratch (copied 8 files into mine). GitHub: GETs only, MPS config, including code-scanning and Dependabot alert lists. Wrote only the kit, sidecar, this report and my scratch. I overwrote my own earlier draft of the kit twice (the target did not exist at start) and renamed two superseded sidecars into scratch (`measured_v1.old`, `measured_v2.old`), deleting nothing. No Jira, GitHub, mail, board or card write; no az, no host HTTP.
