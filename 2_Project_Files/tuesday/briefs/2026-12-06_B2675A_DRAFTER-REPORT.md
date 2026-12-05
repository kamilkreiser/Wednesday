STARTABLE: YES — kit B2675A (seat R423) writes C-307 to C-310, ticks 301 340 341 342 345 346 355, notes 347, files owed items 361 to 367, writes one history entry and, under JIRA WRITE, adds ONE comment to OXPD2-92 (no transition); selftest 136/0 in 5 prototype lanes; stamp_check 88/88, rc 0.
SEAT READ LIST: 91681 bytes in all = `<project>/CLAUDE.md` 12166 + the kit 79515 (`wc -c`). Nothing else is read whole. Optional: C-306 by range (9 lines). A STOP can send the seat to a source, and THE SOURCES gives the line range to read for each.

# B2675A DRAFTER REPORT (commission B2675, Tuesday s435)

Drafted on 2026-12-06 from 03:15:37 to about 03:40 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s435/d2675a/` (`<d>`).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2675A_SEAT-R423_oxpd2-records-prs-198-201.md`. 79515 bytes, 420 lines, sha256 `adcc7efc51b40bfb751e53301bec0ddc079fe001bfac6e6352638693852f3627`. Last line `READ-WHOLE-BY-TUESDAY: ____`. `grep -c -E '_{4}'` = 10 (nine slots and the READ-WHOLE line). The sidecar `<kit>.measured` sits beside the kit (88 lines).
- Tool: `<d>seat-tools/b2675a.py`, 1583 lines, sha256 `61a34f13b1aa73e43e4057438e90f32619f8101d99589d33e17d2ad2bb93ec2b`. Built from R421's b2665a.py with these changes:
  - The documents, rulings and cards checks are dropped.
  - New checks: 24 README, host and release-core line facts plus 3 counts, read at main dea675b3 by `gh api -X GET` raw.
  - The PR checks now also cover the squash's one parent and its tree against the head's.
  - The Jira fence is narrowed to ONE comment on OXPD2-92. Uploads and transitions are refused by code.
  - The comment also passes the project's `scan_jira`.
- Order: CLAR (C-307 PR 198, C-308 PR 199, C-309 PR 200, C-310 PR 201), then BACK (7 ticks with Closed lines; note 347; new 361 to 367), then HIST (one entry), then JIRA (one comment, JIRA WRITE only).
- Size: one seat (no split proposed). R421 ran the same shape in about 2 minutes of tool time, and the drafter's full prototype sequence took about 1 minute.

## Facts re-measured (instrument, at the time)
- **Records pins** (`shasum -a 256` at 03:15:59): CLAR `91a8f978...`, BACKLOG `5cbe02f2...`, history `2c8f4229...`. Each equals R421's after-hash (its STATUS Manifest). Saved 00:10:58, 00:11:01 and 00:11:04. n 306, m 360, X 162 (the tool).
- **PR 198** (GET 03:17): merged 2026-12-06 00:48:41 AEDT as `43bbc0bd`. Head `94985c93`. One parent `1dd593c6`. Tree `0390dbc6` = head tree. 5 READMEs, +17 -13. 7/7 check-runs success. **No gate:** `ls tuesday/briefs | grep -i -E 'X282|B2666'` lists only the commission, the kit, the sidecar and the drafter report. X282's STATUS says `QA (Q-X4, no gate)`. Census: stale 8 before, 0 after.
- **PR 199**: merged 01:55:24 as `62c801ef`. Head `2f17e6ea`. Parent `43bbc0bd`. Tree = head. 5 files, +145 -36. 7/7 success. B2671: GO WITH FINDINGS (Minor 1 M-1, Info 5 I-1 to I-5).
- **PR 200**: merged 02:52:06 as `a094dc12`. Head `18d80b4c`. Parent `62c801ef`. Tree = head. 7 files, +1212 -14. 7/7 success.
  - B2673: GO WITH FINDINGS (Minor 1 M1, a limit; Info 5 I1 to I5).
  - X283 ran across kits B2667A, B2667B (two HANDOVERs) and B2667C.
  - The B2667C STATUS first line still reads `PROGRESS B2667C-X283: READY FOR QA`. Its last line is READY 18d80b4c.
- **PR 201**: merged 03:04:17 as `dea675b3`. Head `b2ef5f8d`, made on 62c801ef. Parent `a094dc12`. Squash tree `ffe21b33` ≠ head tree `2403f0ab` (main moved, on disjoint paths). 8 files, +134 -19. 7/7 success.
  - B2674: GO WITH FINDINGS, Info 6. They are numbered **F1 to F6**, not "I1-I6" as the commission says.
  - main = `dea675b3` (03:17:29).
- **OXPD2-92** (GET 03:18:34): Backlog 10052, comments 41663 and 41715. Its Done-when ties "serves each app's pages" to "once that app's pages are restyled into the v2 frame". At dea675b3 the SharePoint app README lines 72 to 75 still list the column chooser, the file-name field and the scan page preview as not built. **Not every half is built**, so: comment only, no transition (Q4). Transitions offered: 11, 21, 31, 41. Control: OXPD2-99999 answered 404.
- **The README sentences at dea675b3** (gh raw):
  - Server README: lines 11-13, 37-39 (no `sharepoint/scan` row: 0 lines; control `teams/scan` 3), 301 (`MyDriveFiles.UploadAsync`: B2671 M-1), 373, 462-464 and 564-565.
  - Panel module README: 8 and 95-96. Owed item 347 already holds these, so they get a note rather than a new item.
  - SharePoint app README: 7 and 71. Line 61 (owed item 331's sentence) now reads true.
  - Release README: 20-23 and 50. JobMap.cs: 9, 89, 110 and 130.
- **BACKLOG searches** (case-blind, control OXPd 716):
  - These read 0: `sharepoint/scan`, `scan page (S6)`, `significant digit`, `rounded`, `1900`, `new handle`, `null-list`, `sweeps first`, `RS04`, `host half`.
  - `MyDriveFiles` 3: items 168, 169 and 268, other subjects.
  - `Apps/SharePoint/README.md` 3: items 327, 331 and 355, other sentences.
  - `on a timer` 1: item 301 itself.
  - So none of the seven new items is held.

## What I ran
- Prototype lanes, each with `B2675A_PROTO` set and run against copies of the live records:
  - **proto0** (WRITE/WRITE): the full sequence: selftest, check, jira-check (real GETs), build, write CLAR / check / build, write BACK / check / build, write HIST / check / build, then jira (refused by code), then manifest. The prefix cmp and both probe cmps all returned rc 0.
  - **proto-none** (WRITE/NONE): CJ-NONE appears once in C-309 and H-JIRA-NONE once in history. `jira` printed `STOP: jira refused: slot JIRA is NONE`.
  - **proto-hold** (HOLD/WRITE): every write was refused with `slot RECORDS is HOLD`.
  - **proto-final**: the same sequence as proto0. Its CLAR and BACK results are cmp-equal to proto0's.
  - **proto-final2** (the placed kit): selftest, check, jira-check and build, each rc 0.
  - Every lane printed `SELFTEST: 136 cases, 0 FAIL`.
- Build results:
  - CLAR probe `7792d2bdd135` (`b4f9b835783b` under NONE). BACK `c0f31beedd72`. History `bf53c7ffd669` (`1b0b5e40b570` under NONE). 100 record lines scanned, 0 problems.
  - BACKLOG hunks: `2341c2341 2347a2348 2645c2646 2652c2653,2654 2659c2661,2662 2665a2669 2682c2686 2689c2693,2694 2695a2701 2702a2709 2753c2760 2759a2767 2794a2803,2851`.
  - Headings C-307 to C-310 at lines 3770, 3778, 3788 and 3798.
- STOP-severity checks were fired on prototype output in the selftest:
  - frozen table, sources, README line and count plants;
  - wrong parent, tree, head and run count (fake gh);
  - misplaced Closed lines and the misplaced note; 347 ticked; items not named ticked (289, 331, 360); new items ticked; already ticked;
  - each LAST_LINE; the BACKLOG search plants; PRIOR plants;
  - card id, IPv4, coordinator path, name;
  - the Jira-rule words (gate, seat, lane, brief, Tuesday, B-number, backtick, double quote);
  - state and order;
  - the fence (methods, other issue, transition, upload, second comment, dry);
  - jira-check (missing comment, extra comment, moved status);
  - the full fake Jira step (400, read-back not EQUAL, re-run SKIP);
  - `<lane>/jira` untouched.
- `stamp_check.py --init`, then I filled the sidecar, then `stamp_check.py <kit>`: **88 claims, 88 measured, rc 0**.
- Reads, in bounded form:
  - The commission, B2665, B2656 and DRAFTER_RULES whole.
  - The model kit B2665A whole (82441 bytes, required as THE FORM), its drafter report and R421's STATUS.
  - The four build STATUS files and handovers by section ranges (X282: 1-4 and 56-137; X284: 1-14, 37-47, 131-138 and 165-210; B2667C: 1-4 and 201-272; B2667B: 88-99; handovers: their decisions; X285: 1-3, 20-23, 124-137 and 155-208).
  - Kit B2667A lines 186-196 only.
  - The three verdicts by heading greps, then their Findings ranges.
  - The tool b2665a.py whole (to adapt it).

## What I did NOT run
- No Jira POST. `cmd_jira` was never run against Jira (the kit marks it UNMEASURED). No az, no build, no test of OXPd code.
- No write in the project, GitHub or Jira. No `decision_queue.sh` and no `kam_rulings_today.sh` (none needed: no ruling is recorded by this pass; RULINGS-NEW is a stamp slot).
- No lane opened under `<project>/.tools/` except one `shasum` of `b1785/b1785.py`, which the seat copies. No tmux seat command.

## D-decisions
- D1: one C-entry per landing (C-307 to C-310), the house form (C-305, C-306).
- D2: findings promoted to owed items only where they need a change: B2673 M1, I1 and I2; B2674 F1 and F2 together; B2671 M-1 folded into the Server README item. The rest are notes in each C-entry, and two are LIMIT words in Closed lines (B2671 I-2 in 340; B2674 F3 in 301 and 367).
- D3: one item per README file: Server README 361, SharePoint app README 362, and the panel module README via a note under 347, which already holds those sentences.
- D4: OXPD2-92 gets a comment and no transition, by its own Done-when.
- D5: the tool's selftest reads my saved raw reads in `<d>gh/raw/` (sha-checked), while `check` re-reads the same files by GET. This is the model's practice with `<d>cards/`.

## Q-questions for Tuesday (each default assumed in the kit; the kit's Q1 to Q7)
- Q1: history. The commission says "one history entry per PR". Default: ONE entry (house form) with one bullet per PR, each giving squash, parent and head. Alternative: four entries (needs a re-draft).
- Q2: 301. Default: TICK for the release core's half; the host half goes into new item 367.
- Q3: 345. Default: TICK on MC08's form (the item's own mutant cannot exist; B2673 Q6 calls MC08 a true proof).
- **Q4 STOP-CLASS:** the JIRA slot. Default: WRITE, one comment on OXPD2-92, NO transition.
- Q5: other keys. Default: no comment on OXPD2-6 or any other key.
- Q6: 342 ticked, with B2671 M-1 carried into 361. Alternative: leave 342 open.
- Q7: which Info rows become notes and which become items. Default as D2.

**7 Qs (1 STOP-class).** The closed list fits one seat (it is not too large), so no split Q.

## The closed list, verdicts
1. Ticks:
   - **355** TICK (PR 198).
   - **340, 341, 342** TICK (PR 199). 340 gets the I-2 LIMIT; 342 carries M-1 to 361.
   - **345** TICK on MC08's form and **346** TICK (PR 200).
   - **301** TICK for the core half, host half as **367** (PR 201).
   - **OXPD2-92**: comment, no transition. Its halves: routes served yes; v2 restyle no; profile per printer built for this round (C-225/C-226); cells yes.
2. History and C-entries: **one entry, four PR bullets** (Q1); **C-307 to C-310**.
3. Gate findings:
   - B2671: M-1 → 361; I-2 a LIMIT in 340; I-1, I-3, I-4, I-5 notes.
   - B2673: M1 → **363**, with its limit words also in C-309; I1 → **364**; I2 → **365**; I3, I4, I5 notes.
   - B2674: F1+F2 → **366**; F3 a LIMIT in 301 and 367; F4, F5, F6 notes.
4. READMEs: Server README **361**; SharePoint app README **362**; panel module README already held by **347** (note).
5. Jira: **OXPD2-92 only**.

## UNMEASURED
- `cmd_jira` against real Jira, and the seat's pane and `$TMUX_PANE`.
- Whether main moves before R423 runs. That gives a NOTE, not a STOP; the README facts are pinned to dea675b3 by ref.
- Whether a SharePoint date column refuses years before 1900: relayed from B2673, its own GENERAL KNOWLEDGE.

## Candidates (outside the closed list; not in the kit)
- Owed item **289** (W11): X284 ran it 19/19 at load end 13 to 16. X284 says it stays open unless a run at the sighted load is read.
- Owed item **331**: its SharePoint half (SharePoint README line 61) now reads true by PR 200. Its Jobs half is unchanged. This might be a partial close or a note.
- B2671 I-3 ("of any kind" covering eight kinds) and B2673 I5 could become text items if Tuesday wants them (Q7).
- X283's named limits: 02 F95's "the user chooses another" name not built (a design text vs code gap in 02), the time zone, and the 10-column cap. They are named in C-309 only; no 02 documents item was filed.
- X283's B2667C STATUS first line still reads `READY FOR QA`. It is pinned as it stands, and a rewrite is a STOP at check (ADDENDUM).

## Outside-the-fences disclosure
- I wrote the kit by `cp -n` (first) and then an `os.replace` of my own file from `<d>gen/kit_final.md` (cmp rc 0), not with the Write tool, because it is 79 KB. The second write corrected "six" to "seven" repository files on line 5. Before re-running `--init`, I moved the first `--init` sidecar into `<d>sidecar_init1.measured`; the ids were identical. I wrote the sidecar and this report with Write.
- The project `.env` was read only in-process by key name (`<d>jira_get.py`). No credential was printed.
- One extra raw GET (`SharePointRoutes.cs` at dea675b3) beyond the six the selftest reads, to check the lines B2673 cites. GitHub reads were `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`.
- Two Bash calls were refused by hooks before they ran: a `=====` separator, and a `..` redirect. Neither wrote anything. One zsh loop passed `write CLAR` as one argument, so the tool printed its usage (rc 2) and wrote nothing. I re-ran it correctly.
