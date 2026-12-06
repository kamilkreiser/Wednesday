STARTABLE: YES - kit B2724D (seat R433, Composer records, PCOMP-129 only) is measured at source: 21 of 21 evidence rows PASS, the planted row DIFFs, 0 scanner hits in every text and form, stamp_check rc 0; every slot is Tuesday's (defaults DRY, NONE, HOLD, HOLD)
READ-LIST BYTES: 158630 (kit 53842 + CLARIFICATIONS spans 32070 + BACKLOG lines 2989 + JIRA.md 2726 + history 2094 + VERDICT 10363 + FOR-RECORDS 4041 + the two B2606C helpers 24832 + 20090 + the two ticket dumps 1930 + 3653; each by `wc -c` or by byte count of the named lines). Under the 220 KB target; the kit is 53.8 KB, over the 45 KB aim (the form kit B2606C is 53.1 KB with a larger scope; the texts are 13 KB, the pins and the THE CHAIN table 9 KB).

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2724D_SEAT-R433_composer-pcomp129-hint-records.md` (53842 bytes, 206 lines). Sidecar: `...hint-records.md.measured` (86 claims, 0 TODO, `stamp_check.py <kit>` rc 0, run at 06:47:22). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s458/d2724d/`.

## BLUF
- PCOMP-129 (row #489) is the hint under the justification box. PR 135 changed it (merge `58ccf134`, 2026-11-30 09:54:39 AEDT), after the review B2305 (GO WITH FINDINGS, none blocking), on the product owner's ruling of 2026-11-30 (option a, the suggested sentence). The words are on the demo since 2026-12-02 (C-163, row #497; RELAYED).
- The root records name the landing as unrecorded (CLARIFICATIONS lines 3030, 3034, 3051; history lines 27, 33, 36, 37, 41), row #489 still reads `OPEN, NOT RULED`, and the ticket has 0 comments. So the records line IS missing.
- The kit writes at most 2 Jira writes on PCOMP-129 (comment COM-129; move `41` only under slot MOVE-129 `MOVE` and a Done-when table D1 to D6 read MET by program), then ONE records commit (C-167, a sentence on row #489, a JIRA.md bullet, a history entry) and ONE `--no-ff` merge. Three variant sets: M (comment and move), C (comment only), O (no Jira write).
- Move in the project's flow: C-111 (3) as quoted at CLARIFICATIONS 2049 and 2029: slot reads MOVE, Done-when MET, no gate line contradicts; Done means merged to main, not deployed.

## Differences from the facts in the commission and the sweep (my own reads win)
1. Sweep "the ticket has no landed comment": confirmed, 0 comments (Jira GET 06:36:05).
2. Sweep "a grep for 'Required for a custom value' found 0 at main": confirmed, and the NEW sentence is on line 767 at both `132e461f` and `58ccf134` (43012 bytes each). The old line-767 position the ticket quotes now holds the new sentence.
3. Root main is `853ce2ff` (the sweep did not name it): two records passes landed since B2606C's base, B2606C itself (`366c330b` / merge `1ae911c7`) and B2616C (`0f16f17e` / merge `853ce2ff`, C-166). The next entry is C-167. PCOMP-91 is Done with comments `41683 41740`; census is Done 61, not Done 70.
4. The ticket's own Done-when carries the clause `NOT DEPLOYED`; it is out of date (the words are on the demo). The kit says so (DERIVED) and the review's FOR-RECORDS says its description sentence `Nothing in the code repo changed` is stale and must not be repeated: COM-129 does not repeat it.
5. The ruling card's `ruled_ts` is 2026-11-30T08:49:33+11:00; the review's text says Kam's tap read 08:48:50. No time is written in any text (the date only). Card client_project prints `Datasec/Security-Composer` (hyphen) while the lane is `Datasec/Security Composer`: same project, spelling differs (stamp checklist item 2: please eyeball).
6. Sweep says the tool read "tools that cut long descriptions": PCOMP-129's description is 1930 bytes read whole; its last line is `NOT DEPLOYED. Nothing in the code repo changed for this ticket.`

## D-decisions (mine)
- D-1: ONE kit, ONE seat, B2606C's shape cut to one key; the form helpers `.tools/b2606c/scripts/` are named FORM-only.
- D-2: model Sonnet (routing row C7 at `fleet/specs/model-routing.md` line 97 allows a Sonnet seat to post a body the coordinator approved byte for byte; `models_latest.json` line 23). B2606C used Opus; I judged every text frozen, so Sonnet first.
- D-3: variant C exists so a held move never leaves a record that says "moved".
- D-4: D2 (words approved by the project owner) cannot be read by the seat (it reads no card): it is MET only if the approved sentence is in the STAMP slot AND on line 767 at main. Tuesday must quote the sentence byte for byte in the STAMP slot, or D2 reads NOT MET and the move is held.
- D-5: `@@ID129@@` must be digits only (added after the stamp-checklist item 15 question "who can call this with a value they choose").
- D-6: no new BACKLOG row (the ticket exists); one sentence on row #489 only. Numstat 17 0 / 1 1 / 1 0 / 7 0, from a real prototype on copies (`proto.out`).

## Questions for Tuesday (each with a default)
- Q-1 move PCOMP-129 to Done? Recommend `MOVE`: the Done-when reads MET at source (review Ask 2 table, line 767, test file at main, 2 files, release files equal, GO WITH FINDINGS) and the project's rule gives the move to the coordinator's slot. Default `NONE`. Not STOP-class.
- Q-2 JIRA WRITE, RECORDS WRITE, REC-MERGE MERGE? Default as B2606C's stamp: yes to all three once COM-129 is read whole. Not STOP-class.
- Q-3 the review's notes F1 (Low: the local-value test never asserts the tick took effect), F2, F3, F6 stay notes, no ticket. Default: none filed (out of scope, not the lane's). A ticket for F1 is a later Tuesday call.
- Q-4 the date: texts freeze 2026-12-07 and REFUSE 1 stops on another day. Default: restamp if launched after midnight. Not STOP-class.
STOP-class questions: 0.

## WAIT LINES (fixed literals the seat writes where it hands back to Tuesday mid-run)
- After the dry run when JIRA reads `DRY`: `RECORDS DRY RUN ONLY: 13 payloads built, nothing posted` (13 = COM-129 + 4 filled record texts x 3 variants; counted by `build.py`: fill() returns 4 texts per variant).
- Any question: `STOPPED: NEEDS TUESDAY <one question>`.
- Safe-boundary stop at 75% context: `HANDOVER B2724D: next <step> <write> | done <steps>`.
- Finished: `READY B2724D: <sha40> | PCOMP-129 <moved, comment <id> | commented, comment <id> | not written: <why>> | variant <M, C or O> | DONE-WHEN <n> of 6 MET | evidence 21 PASS 0 DIFF | PRIOR WORK section present`.

## Stamp checklist items 11 and 13 to 16 (pairs or values checked)
- 11 outside the frame (the kit says "0 hits in every text"): the frame is the 14 labelled texts and COM-129. Outside it: (a) the commit and merge messages the seat writes: scanned by the project scanner, 0 hits (3 strings, a control `_by_Kam_` fires); (b) the branch and worktree names `records/b2724d`, `wt-b2724d-rec`: carry a brief number, form-allowed, not in any text; (c) the seat's own STATUS and HANDOVER text: NOT scanned, never copied into Jira or a record. Limit named, not covered.
- 13 frozen rules against each other: the pipe ban, the above-126 ban, the `production|live` and `product owner (chose|ruled|approved|decided)` bans, the no-name rule and the Jira `deploy`, `status`, bracket bans were run over all 14 texts in the three variants (`build.out`: TOTAL BAD 0, 13 of 13 controls fire). No D-line needs a banned shape. The numstat rule (17 0, 1 1, 1 0, 7 0) was run against the real files in all three variants (`proto.out`); the row stays 5 fields (planted extra pipe reads 7).
- 14 REFUSE as the seat acts, on a simulated stamped copy: REFUSE 1 (count of four-underscore lines NOT 0): unstamped 10, simulated stamped 0 (it does not fire on a correct stamp; the first draft of this wording was inverted as in B2606C and is corrected); REFUSE 2 (pane name Composer-R433, once): the name is absent today; REFUSE 3 pulls/99999 -> 404 as required; REFUSE 4 root main = `853ce2ff` today; REFUSE 5 PCOMP-129 Backlog with 0 comments and PCOMP-91 comments `41683 41740` today: none fires; REFUSE 6 panes holding Composer 0; REFUSE 7 df free well above 25 GiB.
- 15 the other live lane's paths: the other lanes (A, B on NexusAI; C on MPS) are in the commission table and no kit of theirs exists at my reads (`B2724*` files: the commission and mine only); Composer has 0 open PRs, 0 panes and no live lane, so there is no path set to compare. Security question: the only value the seat takes from outside is the Jira comment id (digits-only assertion, D-5) and the STAMP slot (Tuesday's own).
- 16 frozen texts against the moved main: main did not move past the drafting base (code `132e461f` at 06:36 and 06:45; root `853ce2ff` at 06:46:47). State words in the texts: `open` 2 (the review's notes left open: true), `owed` 1 (the CHIST heading "Not done / owed": true), `not deployed` 2 and `NOT DEPLOYED` 2 (quoting the Done rule and the ticket clause that the kit calls out of date), `not recorded` 2 (what C-162 and C-163 (6) said). `not landed`, `in build`, `in flight` 0. Each read against the landed state.

## Tool and file pins (all hashed by program in the last pass, 06:47:26: 11 pairs, 11 OK)
The scanner `textscan_b1808.py` (`2015cfcf...`, equal at .tools/b2529b, b2606c and b2616c), its `names.json`, `evid.py`, `pointers.tsv`, `pointers_planted.tsv`, the review's `VERDICT.md` and `FOR-RECORDS.md`, and the four BASE record files. Text hashes: 14 of 14 labels re-hashed from the written kit equal the table. The scanner used for the pre-stamp scan is the copy the seat will use (same hash, a copy; its name list is `names.json`, hash pinned).

## Chain inputs (step -> inputs -> source)
Step 0 -> the kit, the four BASE files -> exist at BASE. Step 1 -> THE CHAIN reads, `pointers*.tsv`, `evid.py` -> BASE (pinned). Step 2 -> helpers (written in Step 2), `.tools/b2606c/scripts` (FORM only, exist at BASE) -> Step 2 builds nothing a later step makes. Step 3 -> J1 body COM-129 (kit), Done-when table (Step 2). Step 4 -> filled texts (Step 2 and 3 ids), the `before/` copies (Step 0). Step 5 -> the Step 4 branch.

## UNMEASURED
- The demo itself (no host request by the rule): the words are on it by C-163 and row #497, RELAYED.
- The test counts of PR 135 (4 failed, 1 passed, then 5 passed) are RELAYED from its body and the review; not re-run.
- The review's `eight reachable shapes` is its reading; I re-read only line 767 at both refs.
- The card's text: read by me with `decision_queue.sh show` into scratch (`card.txt`) for the who-decided check; the kit tells the seat never to read a card.
- Whether Jira will accept a transition `41` from Backlog on this ticket: transitions list it (`41 Done`); the same move worked for PCOMP-91 (comment `41740`).

## Outside the fences (disclosure)
Read only: GitHub GETs under the Composer `GH_CONFIG_DIR`, Jira GETs by the copied `jr.py` (token read in-process, never printed), `git --no-optional-locks` read verbs on the Composer root, `tmux list-panes`, `decision_queue.sh show <exact id>` once, files under the project and the briefs folder. No write in any project, Jira, GitHub, mail, card or board. Wrote only the kit, its sidecar, this report and the scratch folder; scratch holds earlier draft versions (`kit_head.v1.md`, `texts.v1.txt`, `measured.v1.old`, `measured.v2.old`): nothing deleted. No HPSM or HPSM-POC file read.
