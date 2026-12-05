STARTABLE: YES - kit B2694A (seat R426) writes C-315 to C-318 (PRs 206, 207, 208 and the documents pass), ticks 351 353 354 368 370 373, notes under 152 226 275, new owed items 375 to 378, one history entry, then (JIRA WRITE) 4 uploads + 1 comment on OXPD2-55; selftest 165/0 in 4 prototype lanes; stamp_check 107/107, rc 0.
SEAT READ LIST: 102083 bytes in all = `<project>/CLAUDE.md` 12166 + the kit 89917 (`wc -c`). Nothing else is read whole. Optional: C-314 by range (9 lines). A STOP can send the seat to a source; THE SOURCES gives each file's bytes and the line range to read.

# B2694A DRAFTER REPORT (commission B2694, Tuesday s442)

Drafted on 2026-12-06 from 07:22:34 to about 07:44 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s442/d2694a/` (`<d>`).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2694A_SEAT-R426_oxpd2-records-prs-206-208-docsd.md`. 89917 bytes, 412 line feeds, sha256 `5d5868960a85ad7321ef8fef11fc8f7a17cf63da0effcdd1ce96a9c8f73b9fdb`. Last line `READ-WHOLE-BY-TUESDAY: ____`. `grep -c -E '_{4}'` = 10 (nine slots and the READ-WHOLE line). The sidecar `<kit>.measured` sits beside it (107 lines, 0 TODO).
- Tool: `<d>seat-tools/b2694a.py`, 1849 lines, sha256 `3bac3150b140d3373f9d09380dd2e125a7f2332047267cfcc87f012c04f1acc3`. Built from the B2683A tool's generator parts (copied into `<d>gen/`, the originals untouched) plus the Jira half of R421's b2665a.py (fence, in-memory issue, jira-check, jira). Changes:
  - New head: pins (R425's after-hashes), numbers (n 314, m 374, X 179), fills (C-315 to C-318, 375 to 378), 21 hashed sources (9 STATUS/VERDICT rows, the sweep, 11 document files), 35 source literals, last lines of 10 items, 17 BACKLOG searches.
  - Documents read locally: three `diff` hunk lists, 9 line facts (incl. the register's `02:81` at DEV-15 line 33), `pdfinfo` pages 136 and 82, four sizes.
  - Repository at 68bd66d0 by GET: 22 line facts and 13 counts over 8 files.
  - Three squashes: 7/7 check-runs completed success each; push runs 47561096444, 47562528201, 47563445276 completed success (WAIT rc 4 while unfinished, STOP on red).
  - Jira: the fence widened from two files to four (02 and 03, Word and PDF), a fifth upload refused; the comment J-55 fills two id pairs (`ATT-02`, `ATT-03`) and four file lines; the 16 attachments and 4 comments of the drafter's read must stand.
  - Temp suffix `.b2694a.tmp`; manifest names the four C-entries, the four documents and the Jira ids.
- Order: CLAR (4 entries), BACK (6 ticks with Closed lines, 3 notes, 4 new items), HIST (one entry: one bullet per PR and one for the documents pass, then Jira, notes, owed, not-done, full-record lines), then JIRA.
- Size: one seat (no split): R421 ran the same shape (four C-entries, seven items, two uploads) with its writes inside about one minute; the prototype write sequence here ran in under 30 seconds.

## Facts re-measured (instrument, at the time)
- **Pins** (`shasum -a 256` right after the 07:22:34 `date`): CLAR `a234ac542d08...`, BACKLOG `56e2747f39c9...`, history `59963d240264...`: **equal to the commission's pins and R425's STATUS lines 61-63.** CLARIFICATIONS 770774 bytes; headings C-1..C-314; owed 1..374, 179 ticked. `C-315`..`C-318`, `pull request 206/207/208`, each squash and head short sha, `documents pass of 2026-12-06`, `age restamp`: each 0 lines in all three files (case-blind; controls `C-314` 1, `pull request 205` 1/10/1).
- **PR 206** (GET 07:24:10): merged 19:42:01Z (06:42 AEDT) as `11a39c02`, head `68fd3ea6`, one parent `cdd36548`, tree `eb724743` = head tree, 6 files +268 -83. **PR 207**: 19:57:14Z (06:57) as `075adb60`, head `8cb7474e`, parent `11a39c02`, tree `11abec4c` != head `0342a080`, 3 READMEs +44 -8. **PR 208**: 20:06:35Z (07:06) as `68bd66d0`, head `4a2cfcac`, parent `075adb60`, tree `cf517108` != head `deaf416e`, 1 file +12 -6. Check-runs (07:24:32): 7/7 completed success on each squash; push runs `47561096444`, `47562528201`, `47563445276` completed success, attempt 1. main = `68bd66d0`, compare to main identical; open PRs 0. Matches Tuesday's MAIN GREEN reads.
- **Sources** (sha256 in the kit; every reported fact checked): X290 READY `68fd3ea6` (FOR RECORDS: 275 NOT closed, 373 ticked by the landing, 374 NOT ticked); X292 READY `8cb7474e` (FOR RECORDS: 368, 370, 351, 152's README half); X294 READY `4a2cfcac` (FOR RECORDS: 354, with the "no quoted-key spelling" sentence B2690 F1 corrects); X293 READY `769d0bac...` (FOR TUESDAY: tick 353, attach 02 and 03 to OXPD2-55, note on 226; siblings incl. DEV-15 `02:81`). V2688 GO WITH FINDINGS Minor 1 (m-1) **Info 4** (I-1..I-4: the commission named I-1..I-3; I-4, CodeQL unfinished at its read, is recorded as a note too). V2689 Minor F1, Info F2-F7. V2690 Minor F1-F3, Info I4-I5. V2692 0/0/0, Info I-1..I-7. Sweep section 3 lines 176-190 (280, OXPD2-93).
- **At 68bd66d0** (gh raw): Mailflow README :83-:85 "one unknown send may take more than one reconcile", :162 the caller sentence kept; `one reconcile after each send` and `reconciles once for each unknown send` 0 in README and composer (controls fire) -> **373 TICK, 374 untouched**. MailComposer :38 `MinimumReconcileAge = TimeSpan.FromMinutes(5)`, :363/:370 `MarkUnknownSend` (m-1's lines); ReconcileTests R10 :353, R11 :373. Hub README :6-:7 start route (368), SharePoint :61-:63 rule (370), Lab :3 Six verbs, :259 scan-profile, :205 and :346-:349 the Limits line (351 TICK, 152 note). test_release_followups.py :22-:23 docstring, :551 `pinned_by_r6`, :579 tab row, :593 K25 pin; `  windows':` 0 (gate F2's row not landed) -> **354 TICK**. Each README sha256 = X292's AFTER; the test file = X294's predicted.
- **Documents** (`shasum`, `diff`, `pdfinfo`): the seven placed files equal X293's after-hashes; hunks `82c82 613c613 1457a1458,1459`, `247c247 342c342 924a925,926`, `118c118 258c258`; 02 PDF 136 pages, 03 PDF 82; sizes 186662 / 2717050 / 118520 / 1617974 -> **353 TICK, 226 note**. Register line 33 DEV-15 cites `02:81` (row at 82).
- **Jira** (GET 07:25:07): OXPD2-55 summary as before, Backlog 10052, **16 attachments** (latest 24002/24003 of 02 at 00:11) and **4 comments** (41468, 41627, 41769, 41770). The precedent for the form is R421 (B2665A, `grep -l -i OXPD2-55` over Briefs STATUS files: the latest is R421's; R420 the earlier). OXPD2-93 Backlog 10052 (285 ticked 12-05). OXPD2-99999 404 (control).
- **BACKLOG searches** (control `OXPd` 723): restamp/MarkUnknownSend/mKeepFirstStamp 0, minimum age 2 (275); UnixFileMode/r without x/cannot be entered 0, search permission 3 (152); JOB_KEY/gK25qkey/spelling check/`windows':` 0, quoted-key 3 (354); DEV-15/DEV-14/02:81 0, DR-12 1 (353). **None of the four new items is held.**

## What I ran
- Four prototype lanes with `B2694A_PROTO`, each against copies of the live records:
  - **proto0** (WRITE/WRITE, draft kit): selftest; check (real GitHub GETs) rc 0; jira-check (real Jira GETs) rc 0; build; write CLAR, BACK, HIST, each followed by check and build again ("BUILD AGAIN: EQUAL"); prefix cmp and both probe cmps rc 0; `write HIST` again -> `STOP: HIST already written`; `write JIRA` -> `STOP: the Jira write is the command jira, not write JIRA`; `jira` -> `STOP: jira refused: a prototype run has no Jira write`; manifest.
  - **proto-none** (WRITE/NONE): selftest, check, build (CLAR probe `9c736205ea41`, history probe `f4a9f479951d`), write CLAR, `jira` -> `STOP: jira refused: slot JIRA is NONE`.
  - **proto-hold** (HOLD/WRITE): selftest, check, jira-check, build OK; `write CLAR` -> `STOP: write refused: slot RECORDS is HOLD`.
  - **proto-final2** (the placed kit, cmp-equal): selftest, check, jira-check, build, the three writes, manifest; its CHECK, JIRA CHECK and BUILD lines each equal the kit's (`grep -c -F -x` 1 each, with backticks); its CLARIFICATIONS and BACKLOG cmp-equal to proto0's.
- Every lane printed `SELFTEST: 165 cases, 0 FAIL`. The STOP-class controls fired on prototype output in the selftest (frozen table, JIRA slot, sources, the docs diff, a Word size, 10 repository plants and the K25 `windows':` row, parent/tree/head, WAIT on pending check-runs and push run, failure/cancel/6 runs, CLAR order and duplicates, every misplaced Closed line and note, every tick not made, notes ticked, items not named ticked, new items ticked, already ticked, 10 last lines, 3 search plants, 6 PRIOR plants and the control, scanner rules incl. a name in the comment, state, order, atomic write, BASE, date/lane/HOLD, the whole HOLD J fence incl. a fifth upload and a second comment, jira-check refusals, and the whole Jira step on the in-memory issue: 4 uploads + 1 comment read back EQUAL, 500 and 400 answers, a bad read-back, a re-run that SKIPs and POSTs nothing).
- Build: CLAR probe `5bc830de4431` (C-315 at line 3848 to C-318 at 3878), BACK probe `ec8960fc916b` (hunks `1168a1169 1749a1751 2130a2133 2743c2746 2749a2753 2757c2761 2764c2768,2769 2770a2776 2864c2870 2870a2877 2878c2885 2884a2892 2899c2907 2905a2914 2912a2922,2949`), history probe `5910946899dd`; 81 record lines and the comment scanned 0 by the project's own scanner (copy of `.tools/b1785/b1785.py`, sha 5e766b28) plus the card-id and IPv4 rules.
- `stamp_check.py --init` (107 TODO), `<d>gen/sidecar.py` (temp file + `os.replace`), `stamp_check.py <kit>`: **107 claims, 107 measured, rc 0**.
- Name scan of the kit (underscore-aware, control `_by_kam_` fired): 0 names; card ids 0 (control fired); bytes above 126: 0.
- Reads, bounded: the commission, B2683, B2679, B2675, B2665, B2656 and DRAFTER_RULES whole; the model kit B2683A whole (two parts) and its report; its tool's generator parts (head, core, selftest) whole; R421's tool Jira half (lines 655-1660 by range) and kit B2665A by grep and ranges; X290 STATUS 1-29 and 155-216; X292 1-13 and 42-113; X294 1-12 and 45-136; X293 1-8 and 116-260; V2688, V2689, V2690, V2692 whole; sweep section 3 and a grep; BACKLOG items by an item-range program (152, 226, 275, 280, 285, 351, 353, 354, 368, 370, 373, 374); R425 STATUS by grep and lines 99-108; the eight repository files by grep/sed. CLARIFICATIONS was never read beyond counts and the C-314 line count.

## What I did NOT run
- No Jira POST of any kind (the Jira step ran only against the in-memory issue); the tool's real `jira` success line is UNMEASURED (a form from `cmd_jira`). No az, no build, no test of OXPd code, no git verb in a project repository, no write in the project, GitHub or Jira. No `decision_queue.sh` and no `kam_rulings_today.sh` (RULINGS-NEW is a stamp slot). No lane under `<project>/.tools/` opened. No tmux seat command; I only listed panes.

## D-decisions
- D1: JIRA WRITE default with a NONE variant (CJ-/H-JIRA- variants, as R421), the ONE Jira write of the pass: 4 uploads + 1 comment, older attachments kept.
- D2: one C-entry per landing and one for the documents pass (C-315..C-318); one history entry, one bullet per PR or pass.
- D3: ticks follow each item's own text at 68bd66d0 or in the placed documents: 373, 368, 370, 351, 354, 353.
- D4: 275, 152 and 226 notes (Tuesday's calls in the commission; Q1 and Q4 say their own texts would allow a tick for 275 and 152).
- D5: four new items, one per distinct change and lane: 375 (m-1 cell, OXM), 376 (F1 with F2, OXL), 377 (F2 and F3, OXR), 378 (I-1..I-4 and DEV-15 `02:81`, next documents pass).
- D6: 280 and OXPD2-93 as one history line (H-NOTES): 280 already carries its 12-06 note, and a Jira transition is outside the pass.
- D7: B2690 F1's correction rides in 354's Closed line and C-317, not as a new item (the rows are right; only the relayed reason was wrong).

## Q-questions for Tuesday (each default assumed in the kit; the kit's Q1 to Q10)
- Q1: 275. Default NOTE, open (your call: window unmeasured). Note: its own text ("...or make the code enforce a minimum age or a second read before the second send; this item stays open until one lands") is met by PR 206. Alternative: TICK (re-draft).
- Q2: 373 TICK; 374 untouched (sentence kept at README :162). Alternative: a note under 374 naming the new line.
- Q3: 351, 368, 370 TICK each.
- Q4: 152. Default NOTE, open (B2689 F5: its text lets the README half close it; F1 makes 376). Alternative: TICK 152.
- Q5: 354 TICK with F1's correction in the Closed line.
- Q6: 353 TICK (also under JIRA NONE, where C-318 says the files are owed); 226 NOTE.
- Q7: the four new items, with the documents-pass findings as ONE item (378), the drafter's call. Alternative: 378 dropped, notes only.
- Q8: information rows as notes in their C-entries (incl. V2688 I-4, which the commission did not name; B2689 F6 a candidate, not filed).
- Q9: 280 and OXPD2-93 as notes in H-NOTES; no transition.
- **Q10 (STOP-CLASS): the slot JIRA.** Default WRITE.

**10 Qs (one STOP-class: Q10).** The closed list fits one seat inside about 45 minutes, so there is no split Q.

## The closed list, verdicts
- Ticks: **373** (PR 206), **368, 370, 351** (PR 207), **354** (PR 208), **353** (documents pass).
- Notes: **275** (window unmeasured), **152** (code half), **226** (02:613 done, 03 Word/PDF made again).
- 374: **stays open, untouched**.
- New owed: **375** m-1; **376** X292 F1 (+F2); **377** X294 K25 row + docstring (B2690 F2, F3); **378** B2692 I-1..I-4 + DEV-15 `02:81`.
- History: **one entry**; C-entries **C-315..C-318** (n = 314).
- Jira: **OXPD2-55: 4 uploads + 1 comment** (slot JIRA WRITE).
- Sweep: 280 and OXPD2-93 **notes**.

## UNMEASURED
- The seat's pane and `$TMUX_PANE`; the real Jira step's answers and ids.
- Whether main moves past 68bd66d0 before R426 runs (a NOTE, not a STOP; pane `%1623 Datasec/OXPd2-X295` was live at 07:36:22, a build lane this commission does not name). The repository lines are pinned to 68bd66d0 by ref.
- The FILE-LINES "last saved" times are the files' stat times at the seat's run (07:12 at drafting), not measured into the frozen text.

## Candidates (outside the closed list; not in the kit)
- B2689 F6: the lab README names no `echo` verb and gives `oxpd1 write` a narrower scope; the oxpd1 README's Limits :298 "Not run against a device" beside :52-:55 "MEASURED on one device" (a later README change).
- 374's sentence moved from README :150 to :162 (its Where line is now one place off).
- OXPD2-93 transition (item 285 ticked 2026-12-05; issue in Backlog): Tuesday's.
- X290's FOR TUESDAY observation (`UnknownSince` starts at 0, unreachable by R05): no finding, nothing filed.
- B2692 I-6 (the gate commission's CLARIFICATIONS path): Tuesday's own commission text.

## Outside-the-fences disclosure
- I placed the kit with `cp -n` from `<d>gen/kit_final.md` (cmp rc 0); after fixing three clock phrasings to "at drafting" I replaced my own placed kit with `cp` from the regenerated `kit_final.md` (cmp rc 0). The first sidecar (written by `--init` for the draft) was moved, not deleted, to `<d>_quarantine/sidecar.draft1`; a fresh `--init` and `<d>gen/sidecar.py` wrote the final one.
- I wrote this report with Write. The tool and generators live under `<d>`.
- The project `.env` was read only in-process by key name (`<d>jira_get.py`, copied from the s439 sibling, and the tool's `env_login` in jira-check). No credential was printed.
- A hook refused one Bash call before it ran (an unquoted `=====` separator); it wrote nothing.
- GitHub reads were `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`: PRs 206-208, 6 commits, 3 check-run sets, 3 run lists, 3 runs, main, open pulls, a compare, 8 raw files at 68bd66d0, plus the tool's own GETs in the prototype checks.
