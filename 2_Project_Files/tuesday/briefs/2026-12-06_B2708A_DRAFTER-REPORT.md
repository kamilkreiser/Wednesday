STARTABLE: YES - kit B2708A (seat R428) writes C-324 to C-327 (documents pass on 378; his answers of 09:14:39, 10:21:20, 10:21), ticks 378 and 137 254 263 305 (each only where its text holds at main), notes under 382 383 384, new owed 385, one history entry, then OXPD2-55 4 uploads + 1 comment (slot JIRA WRITE); selftest 154/0 in 3 prototype lanes; stamp_check 120/120, rc 0.
SEAT READ LIST: 94340 bytes in all = `<project>/CLAUDE.md` 12166 + the kit 82174 (`wc -c`). Nothing else is read whole. Optional: C-323 by range (7 lines). A STOP can send the seat to a source; THE SOURCES gives each file's bytes and the line range to read.

# B2708A DRAFTER REPORT (commission B2708, Tuesday s448; re-commissioned by s449)

Drafted on 2026-12-06 from 10:58:25 to about 11:23 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s448/d2708a/` (`<d>`). Started fresh: the first drafter's scratch (gen, proto lanes, seat tool, saved reads, all dated 10:39 to 10:56) was moved unread as input into `<d>_dead_s448/`; its partial kit and `.measured` sit in Tuesday's `_quarantine/2026-12-06_s449/` and were not opened.

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2708A_SEAT-R428_oxpd2-records-378-rulings-fixed-rows.md`, 82174 bytes, 382 line feeds, sha256 `3e49bca518b8ed10b2e7a5f4cfdebee9fefd626de4de9560b78b2f2a8c94991f`. Last line `READ-WHOLE-BY-TUESDAY: ____`; `grep -c -E '_{4}'` = 10 (nine slots and the READ-WHOLE line). Sidecar `<kit>.measured` beside it (120 lines, 0 TODO).
- Tool: `<d>seat-tools/b2708a.py`, 1902 lines, sha256 `258e012427c6da3b6a15af2f6f5e82e2d76a37cc20ed65d817ab30360d801604`, 0 bytes above 126. Built from the **B2694A** tool's generator parts (records half, documents-pass reads, Jira fence/step/fake issue; copied into `<d>ref2694/`, originals untouched), in the form of kit B2700A. **For the Jira half I used R426's pass (kit B2694A, STATUS `2026-12-06_B2694A_R426_STATUS.md`, its JIRA OK line 100: attachments 24004 to 24007, comment 41772), the pass that attached the 12-06 07:52 renders.** New in this tool: the four fixed rows as data (FIXED) read at 5ba45756 (STOP if a literal is not at its line) and, when main moved, at main now (a row whose literal is on no line there becomes a NOTE via text NF-FIXED, not a tick; computed fills TICKED, NOTED, FIX-AT, FIX-RESULT); DOC_COUNTS; the card reads hashed as sources.
- Order: CLAR (4 entries), BACK (ticks 137 254 263 305 378 with Closed lines, notes 382 383 384, new 385), HIST (one entry, 9 lines), JIRA (slot WRITE only).
- **Size: one seat, no split** (R426 ran the same shape including its Jira step in about 2 minutes of tool commands; my prototype write sequence ran in about 15 seconds).
- **Main moved during drafting:** 5ba45756 at 11:00:19; at 11:16:53 main = `2bc821b23c50b9626e1bebd1024cf7188bb8a387` (PR 212, X298, on `5383cd63` = PR 211, X301, on 5ba45756). Neither touches the four fixed rows' files; the tool read all four at both mains and they hold. The kit's CHECK/BUILD lines are from a prototype with slot BASE = 2bc821b2; if main moves again before R428 runs, the main in the CHECK line, the H-FIXED fill and the history probe hash will differ (the kit says so).

## Facts re-measured (instrument, at the time)
- **Pins** (`shasum -a 256` right after `date` 10:58:25): CLAR `81a514e6f80fa73e...`, BACKLOG `5b95ace560bec451...`, history `64912d9c6f2abea3...` = the commission's pins = R427 STATUS lines 73-75 after-hashes. C-1..C-323 gapless; owed 1..384, 190 ticked; next free C-324 and item 385 (the commission's guesses hold).
- **X302**: STATUS READY `89a0578d...` (last line); its 16 manifest files re-hashed by me: all equal; diffs of the 4 `.pre-1206b` Markdown copies = its STATUS; pdfinfo 136/82 pages; Word/PDF sha prefixes a0cefd0368ef, 2c57f37f80f0, e119521c831e, 416fc18a6bd5 = the commission's.
- **Gate B2707**: last line `GATE B2707-X302: GO WITH FINDINGS`; 0/0/0, Info I-1..I-6 as reported. I-1 re-measured: matrix `DEV-16` 1 line, `C-191` 1 line (both line 284), `section 6` 0 lines.
- **Owed 378's text holds**: line 613 names C-193's third point and quotes the whole earlier line; 03:247 names DEV-14 under C-191; DR-12 ruled, counts 13/1/9; DEV-15 cites `02:82`. Tick.
- **His words**: 09:14:39 note: **two spaces after each full stop in four files** (B2702 design note line 9, B2702 commission, daily note line 155, Tuesday's handover); **single spaces in commission B2708 only** (Q9). 10:21:20 words: commission line 16 and the handover agree (two spaces before `Definition`). 10:21 "Both": commission line 17; daily note line 169 names it 10:21:41 (record says 10:21).
- **Cards** (`decision_queue.sh show` into `<d>reads/`): sign-in path ruled b at 09:15:21.034309; five questions ruled a ("Take all five defaults") at 10:21:42.954370; app-or-printer ruled a ("Both") at 10:22:14.426900. No card holds his note text.
- **Panel time-out item** among 379-384 is **383** (C-323, his 08:34 words).
- **Fixed rows at 5ba45756** (`gh api -X GET` raw): 137 HostRig.cs:73 (120 s cell time-out), :143-154 bounded start, :247-259 bounded stop, :272 BoundedAsync; 254 Mailflow README:97-99 and MailComposer.cs:228; 263 README:88; 305 CompositionRig.cs:93. All hold; all hold again at 2bc821b2. Lane E's line numbers confirmed (its "HostRig :163 stop" is the disposal on a failed start; the stop proper is :247-259).
- **Jira** (GET 11:02:33): OXPD2-55 20 attachments (24004-24007 the 07:52 renders), 5 comments (last 41772) = the commission's report.
- **BACKLOG searches** (control OXPd 731): `row 97` 1 (353), `## 6. Amendments` 0, `section 6` 2 (29, 31), `auto release` 0, `sign in when you open` 0, `resetUIInactivityTimer` 0, `Workpath` 6.

## What I ran
- Prototype lanes (`B2708A_PROTO`), against copies of the live records: proto0 (two runs, quarantined to `<d>_quarantine/`), proto-w/-n/-h (drafts 2 and 3, quarantined), **proto-final** (WRITE/WRITE: selftest, check, jira-check with real GETs, build, write CLAR/BACK/HIST each followed by check and build "BUILD AGAIN: EQUAL", manifest, second `write HIST` -> `STOP: HIST already written`, `write JIRA` -> `STOP: the Jira write is the command jira`, `jira` -> `STOP: jira refused: a prototype run has no Jira write`; cmp of probes to records rc 0; CLAR prefix cmp rc 0), **proto-finalnone** (WRITE/NONE: selftest, check, jira-check, build), **proto-hold** (HOLD/NONE: selftest, check, build; `write CLAR` -> `STOP: write refused: slot RECORDS is HOLD`). Every selftest: `SELFTEST: 154 cases, 0 FAIL`. proto-final's CHECK OK, JIRA CHECK OK and BUILD OK lines and proto-finalnone's BUILD OK line each found in the kit by `grep -c -F -x` (1 each).
- STOP-class controls fired on prototype output in the selftest: frozen table, slot JIRA, sources (incl. a planted NO GO), **his two quotes byte-equal to their sources and the single-space 09:14:39 form NOT in the source**, each option quoted from the questions document, 4 diffs (a planted change fires), the Word pin, 6 fixed-row plants at 5ba45756 (STOP), **main moved with 137's literal gone (137 -> NOTE, ticks 254 263 305 378, probes proved, NF-137 text and history names it)**, a literal moved two lines (still holds), CLAR order/duplicate/byte, misplaced Closed lines and notes, ticks not made, notes ticked, items not named ticked (164 212 307), new 385 ticked, already ticked, 8 last lines, 3 search plants, 6 PRIOR plants and the control, scanner rules (name with underscores, card id, IPv4, coordinator path), state, order, atomic write, BASE, the date/lane/HOLD case, HOLD J fence (methods, JQL, other issue, other file, fifth upload, second comment, dry POST), jira-check on the in-memory issue (missing 23994 and 24005, extra file, stray, sixth comment), the full Jira step and its re-run SKIPs.
- Build: CLAR probe `b44dd19a18af` (C-324 at 3930 to C-327 at 3964; `eabfe3bcad7a` under JIRA NONE), BACK probe `f627ea7bec6e`, 68 record lines scanned 0 by the project's own scanner (`.tools/b1785/b1785.py` copy, sha 5e766b28) plus the card-id and IPv4 rules; J-55 scanned 0.
- `stamp_check.py --init` (120 TODO), `<d>gen/sidecar.py` (temp + `os.replace`), `stamp_check.py <kit>`: **120 claims, 120 measured, rc 0**.
- Kit scans: names underscore-aware (control `_by_kam_` fired) 0; card ids 0 (control fired); bytes above 126: 0.

## What I did NOT run
- No Jira POST, no az, build, test, git verb in a project repo, or write in the project, GitHub, Jira or the decision store. No `decision_queue.sh` verb but `show` (three exact ids into scratch). **Tuesday's board reader (`kam_rulings_today.sh`) NOT run**: its header says a full read advances a read marker in Tuesday's state; his words were re-read from Tuesday's files instead. No lane under `<project>/.tools/` opened.

## D-decisions
- D1: base tool B2694A (it has the documents-pass reads and the Jira half); form of B2700A for the kit text.
- D2: four C-entries: one for the documents pass, one per answer of his (the commission: "each a C-entry in his words"); the 10:21:20 entry quotes each chosen option from the questions document.
- D3: no C-entry for the fixed rows; each Closed line cites its own landing (PR 59/97 C-164, PR 118 C-186, PR 176 C-273, PR 159 C-253) and the sweep.
- D4: fixed rows: tick where the text holds, decided by the seat's own read at main now (a NOTE otherwise), per the commission.
- D5: I-1 -> new owed 385; I-2..I-5 notes in C-324; I-6 nothing.
- D6: the 383 note names his Q4 AND Q5 (Q5 answers 383's "some screens until the user presses").
- D7: the 382 note also names his 10:21 "Both" (C-327), one clause.

## Q-questions for Tuesday (each default assumed in the kit; the kit's Q1 to Q10)
- Q1 378 TICK (also under JIRA NONE). Q2 137 TICK (CAVEAT: three earlier records passes kept it open; the hang's evidence stays under 164). Q3 254 and 263 TICK (CAVEAT: earlier notes kept them open). Q4 305 TICK. Q5 I-1 -> 385 (alt: note only). Q6 I-2..I-5 notes, I-6 nothing; X302's SIBLINGS are candidates. Q7 C-325 + notes on 382/384. Q8 C-326 + note on 383 naming Q4 and Q5; no item for Q1-Q3. Q9 the two-space 09:14:39 bytes (alt: the commission's single spaces). **Q10 STOP-CLASS: slot JIRA (default WRITE).**
- **10 Qs, 1 STOP-class (Q10, the Jira slot).** No split Q.

## UNMEASURED
- The seat's pane; whether main moves past 2bc821b2 before R428 runs (handled: the tool re-reads the fixed rows at main now).
- The `JIRA OK` line form under a real Jira run of this tool (the code is R426's; only the in-memory issue was exercised).
- Whether a page can hold the printer's screen past its inactivity time-out (said in C-326 and 383's note).

## Candidates (outside the closed list; not in the kit)
- **PR 211 (X301, 5383cd63, K25 job-key row) and PR 212 (X298, 2bc821b2, UP pull dialog and "cells pinning the release kind and below-zero count guards") landed during drafting**: a later records pass; PR 212 likely bears on owed 380 (M1+M2 cells) and 381 (its files include `UniversalPrintPaths.cs` and the UP README), PR 211 on owed 377.
- X302's SIBLINGS: the register's other citations of 02 pin `.pre-1124` (with gate I-3); matrix line 273 names the program; 02 line 82; 03 line 342; 03:247's DEV-22..DEV-24; earlier review notes I-5..I-7.
- His Q1 to Q3 (auto release default On, admin three-mode setting at deployment, Workpath release screen): no owed item holds them (`auto release` 0 lines); a later build lane's.
- The B2702 design note's card 2 (screen time-outs, after a printer session) and the server's two 330 s session idles (B2706D) for 383's design.

## Outside-the-fences disclosure
- I moved the first drafter's scratch contents within `<d>` to `<d>_dead_s448/` and one leftover helper file to `<d>gen_parts_old/` (mv -n, nothing deleted); quarantined my own earlier prototype lanes to `<d>_quarantine/`.
- I placed the kit with `cp -n` from `<d>gen/kit_final.md` (cmp rc 0); the sidecar was written by stamp_check `--init` and then by my script via temp + `os.replace`.
- Reads outside the project: Tuesday's daily note `0_Brain/daily_tuesday/2026-12-06.md` and `0_Brain/tasks/NEXT-PICKUP-TUESDAY.md` (grep and one line only), the TUESDAY-tree briefs named by the commission; no WEDNESDAY/FRIDAY file, no ledger, no scoreboard, no `briefs_staged`.
- Hooks refused three Bash calls before they ran (a `cd`, an unquoted `====`, a `$VAR/..` move); none wrote anything. One zsh loop passed `write CLAR` as one word and the tool printed its usage (rc 2, nothing written).
- GitHub reads: `gh api -X GET` under OXPd's own `GH_CONFIG_DIR` (main, open/closed pulls, 3 commits, 4 raw files at 5ba45756, plus the tool's GETs in prototype checks). Jira reads: GETs of OXPD2-55 and its comments (drafter's helper and the tool's jira-check), login read in-process by key name.
