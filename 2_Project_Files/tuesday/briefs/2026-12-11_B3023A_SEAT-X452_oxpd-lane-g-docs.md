From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <q>`; for the product owner `NEEDS KAM: <one sentence>`. **Seat X452 (kit B3023A): Lane G, design document 02 only (owed items 459 and 476). Five lines of 02 changed, a two-line entry appended, Word and PDF made again.** No code, git verb, BACKLOG.md, Jira or printer.

## WHY (MEASURED by drafter B3023, 05:38-05:44 AEDT 2026-12-11; `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<D>` = `<project>/1_Project_Definition/Design`; `SV` = `src/Datasec.Suite.Server`)
- Items (`<project>/BACKLOG.md`, open): **459** (:3639, 02:502 run-on; row C3's note in the PDF's narrowest column) and **476** (:3781, 02:372 "not cookies", 02:1321 phone sign-in "not built", 02:757 SEC-02). Item 374 (Mailflow README): not in this kit, its sentence still true at BASE.
- Main by GET = `3eba0c4c7dbc17771b6566f575e94d888d457dd9`. Needles of the cites, at BASE: `SV/Panel/PanelSessions.cs` :16 "32 random bytes, base64url", :30 `TimeSpan.FromMinutes(3)`, :33 `"__Host-dspanel"`, :84 `Find(string? cookie)`, :94 `TryGetValue(cookie`; `SV/Panel/PanelRoutes.cs:59` "Secure; HttpOnly; SameSite=Strict"; `SV/Oxpd1/PhoneLink.cs` :13 "the phone is at Microsoft", :37 "spent ONCE", :42 "two distinct decoys", :52 `LinkBytes = 16`, :70 `TimeSpan.FromMinutes(5)`; `SV/README.md:33` "second home-screen button"; `SV/ServerHost.cs` :207 `PanelPhoneSignInRoutes.EntryPath`, :218 `PhoneLinkRoutes.Path`. A program: PASS 14 of 14; control 13 of 14.
- Live 02 (the last documents pass's "after"): 1543 lines, ends LF; sha256 `.md` 2a7cb403...67ec, `.docx` e603e0d2...9459, `.pdf` eba777d4...2c05 (141 pages). Each anchor below: `grep -c -F` 1. Row C3 (:366): 7 cells; its last, "Runs where", is about 24 pt wide in the PDF.
- Tools `<X>` = `<project>/.tools/b2947a-x412` (READ-ONLY; shas in S6).

## RULES (CLOSED; else a STOP question)
1. **Frozen texts** (below): copy byte for byte, each `<WRITE-DATE>` = `date +%Y-%m-%d`. A sentence you believe false at BASE: STOP question, never a rewording.
2. **Changed-line set = {366, 372, 502, 757, 1321}; no line added or removed above 1543; two lines appended (1544 empty, 1545 the entry); 1545 lines.** Lines 372, 502, 757, 1321: the old line with ONE inserted span. Line 366: the same bytes, its note span moved (below).
3. Added bytes ASCII 32-126 + LF; no seat, brief or person id or name.
4. Every other file untouched.

## PLACES AND PARTITION
**BASE** = S2's main. `<lane>` = `<project>/.tools/b3023a-x452`; `<B>` = `<project>/1_Project_Definition/Briefs`; STATUS `<B>/2026-12-11_B3023A_X452_STATUS.md`. Launch name `Datasec/OXPd2-X452`. `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`, `gh api -X GET` only. Quote paths; never `cd`.
**OWNED** (`<lane>/gate/owned_x452.txt`): `M` of `<D>/02_architecture.{md,docx,pdf}`; three new `<D>/02_architecture.pre-1211.{md,docx,pdf}`; `<lane>/**`; `<B>/2026-12-11_B3023A_X452_*`. Any other path (the Mailflow README included): STOP.
**Beside Lane G, disjoint:** X451 (Agents Action/Security src and tests), X450 (Panel READMEs, `PlaybookStyleTests.cs`), X449 (Server panel routes) if launched, records seat R454 (the ONLY BACKLOG.md writer). None owns a file in `<D>`; Lane G owns no repo file and never edits BACKLOG.md (ticks go to records).

## REFUSE AT ONCE (Step 0)
A Stamp slot unfilled; `<lane>` exists; a name with `B3023` or `X452` in `<B>`; any `.pre-1211` file in `<D>`; a live 02 sha256 not S2's; S6 sha256 differs; a pane S3 refuses; past S7's latest start.

## THE WORK
0. STATUS first line `PROGRESS B3023A-X452: PENDING` within 5 minutes; REFUSE AT ONCE; `cp -n` this kit to `<B>/2026-12-11_B3023A_X452_BRIEF.md`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`).
1. **Lane.** `umask 077`; `<lane>/{gate,logs,facts,before,work,render,tmp,_quarantine}`; owned list; `cp -n` `docx02.py`, `style_r379.html`, `render_x412.py` from `<X>`, sha256 = S6; `cp -n` live 02 `.md/.docx/.pdf` into `before/`, sha256 = S2.
2. **Measure.** BASE by GET (moved: Q2). GET WHY's five files into `facts/` at BASE (raw); each `git hash-object` = its tree blob sha (round trip); re-run the 14 needles by program, with a planted control. A failing needle: STOP question.
3. **Build on a copy** `work/02_architecture.md` from `before/` by `<lane>/build_x452.py`: (a) 366: cut the span from `. **Superseded 2026-12-09 (owed item 453):**` (right after `| Server`) to `(section 12.6; line 1541).`, leaving ` Server |`; insert it right after `Scan notifications`. (b) 502: insert `.` after `section 12 of this document`. (c) 372: insert T372 after `not cookies [C2 §5.1 item 6]`. (d) 757: insert T757 after `device-bound QR transactions: not yet designed`. (e) 1321: insert T1321 before the line's final ` |`. (f) Append TLOG (its first line is empty). Each anchor once on its line.
4. **Check by program** (`<lane>/check_x452.py`, output in STATUS): Rule 2 (changed set; each span = its frozen text, date filled; 366 = old with the span moved; 1545 lines); Rule 3; at date 2026-12-11 the new `.md` is 423065 B, sha256 `f9397a8fb52cbad5e89238f45da69a9276c45ebac73b1ad314514c2295649fb9` (drafter's prototype). **Planted controls, each FAILS:** a byte cut from line 15; a non-ASCII byte, a seat id, in the entry.
5. **Render** into `render/`: `<lane>/render_x452.py` = `render_x412.py` with ONLY docx02.py's last argument changed to `'the documents pass of %s (owed items 459 and 476)' % WD` (print the `diff`). Run `python3 -I -B <lane>/render_x452.py <lane> <WRITE-DATE>`. Pages >= 141. Text proof: 3 alnum probes (start, middle, end) of each span (366, 372, 757, 1321) and the entry, in `pdftotext -layout` and `word/document.xml` text, negative control; 502: probe `documentreadwithsection126`. 366's probes in whole-page layout (missed before the move): Q3.
6. **Write** (live sha256 = `before/`'s first, else STOP): `cp -n` the three to `<D>/02_architecture.pre-1211.*`, `cmp` with `before/`; then `.md`, `.docx`, `.pdf`, each `<target>.x452.tmp` + `os.replace` + sha256 = `work/`/`render/`'s. A STOP after a write: write nothing more; HANDOVER line.
7. **CONTEXT:** ~70% no new step; ~75% `<B>/2026-12-11_B3023A_X452_HANDOVER.md`, last line `HANDOVER B3023A-X452: next <n> | done <ns>`.
8. **STATUS**: `## MEASURE`, `## CHECK`, `## RENDER`, `## WRITES` (3 + 3 sha256), `## FOR RECORDS` (459, 476 to tick; OXPD2-55 attach not done; 374 untouched), `## LIMITS`. **LAST LINE:** `READY B3023A-X452: 02 1545 lines (5 lines + entry) | word pdf 02 rendered | main <BASE8> | jira none` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | the HANDOVER line.

## FROZEN TEXTS (fence lines not included)
T372 (starts with one space):
```
 **Superseded <WRITE-DATE> (owed item 476):** "not cookies" is out of date: as on main `3eba0c4c` the panel session's id (32 random bytes, base64url) travels in the host-only cookie `__Host-dspanel`, set with Secure, HttpOnly and SameSite=Strict (`src/Datasec.Suite.Server/Panel/PanelSessions.cs:15-16`, `:33`; `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:59`); the session itself is held in the server's memory and dropped after three idle minutes (`src/Datasec.Suite.Server/Panel/PanelSessions.cs:30`).
```
T757 (starts with one space):
```
 **Superseded <WRITE-DATE> (owed item 476):** as on main `3eba0c4c` the phone sign-in's link is single-use and short-lived: 16 random bytes, live 5 minutes from its start and spent once, by the phone's Sign in (`src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs:36-38`, `:52`, `:70`). The panel session a sign-in ends in is not bound to the device: it is found by its cookie value alone (`src/Datasec.Suite.Server/Panel/PanelSessions.cs:84-100`), so a copy of that cookie works from any client that reaches the host while the session lives (owed item 474).
```
T1321 (starts with one space):
```
 **Superseded <WRITE-DATE> (owed item 476):** "not built" is out of date: as on main `3eba0c4c` the phone sign-in is built. A second home-screen button starts it by a one-time link that the phone opens; the phone signs in at Microsoft, and the printer's user then picks the phone's number from three (`src/Datasec.Suite.Server/README.md:33`; `src/Datasec.Suite.Server/Oxpd1/PhoneLink.cs:13`, `:36-44`; routes at `src/Datasec.Suite.Server/ServerHost.cs:207`, `:211-218`). Its device tests on the M577 began on 2026-12-10 and are not closed (owed item 482).
```
TLOG (two lines; the first is empty):
```

**Documents pass of <WRITE-DATE> (owed items 459 and 476).** Line 502 gains a full stop before " Read with section 12.6". Row C3's note of 2026-12-09 (line 366) moves, word for word, from the row's narrowest cell ("Runs where") to the end of its "Responsibility" cell, after the sentence it supersedes. Lines 372 (the panel cookie), 757 (the phone link and the panel session) and 1321 (the phone sign-in) each gain a superseding note, as on main `3eba0c4c`. No line above this entry was added or removed, so every `02:n` citation still points at the same line.
```

## READ LIST, HOLDS
READ LIST: `<project>/CLAUDE.md` whole and this kit. By line only: 02 (366, 372, 493-533, 757, 1321, 1529-1543). No build, printer, Azure, Jira, mail or board; never delete (quarantine); **no history.md entry**; no git verb.

## Questions with defaults
Q1 Line 502's stop: (a) `.`; (b) `,`. Never `;`. Q2 main moves before Step 6: (a) if the 14 needles hold at the new main, keep S2's BASE in the text and name the landing in FOR RECORDS, else STOP; (b) STOP. Q3 366's probes miss in whole-page layout: (a) LIMITS, write anyway; (b) STOP.

## Stamp
- (S1) STAMP (time, what Tuesday read whole, corrections that win): 05:48 by Tuesday s541. Read whole by the Read tool: this kit and the B3023 report. Source lines behind T372, T757 and T1321 were printed by Tuesday at 3eba0c4c from the drafter's GET tarball: PanelSessions.cs 15-16, 30, 32-33, 84-100 (Find compares no device: TryGetValue on the cookie alone); PanelRoutes.cs 59; PhoneLink.cs 13, 36-44, 52, 70; Server README.md 33; ServerHost.cs 207-218. All match. 'works from any client' is attributed to item 474, as written. No correction wins over the kit.
- (S2) BASE (main sha40 by GET) and the three live 02 sha256 in full: main 3eba0c4c7dbc17771b6566f575e94d888d457dd9 (gh api -X GET by Tuesday, s541); live 02 sha256 md 2a7cb403a32f36a1fc115ee308cb79068b1afc88946e23b39696a913bcdb67ec, docx e603e0d206f3cd151c6110732bf8a95165624a6f77739d59313fc5103c1d9459, pdf eba777d44bde20f27ac25d6612019ad74cd073e1869144c038678c10050f2c05 (shasum by Tuesday; 0 .pre-1211 files in Design).
- (S3) PANES (refuse any seat owning a file in `<D>`): fleet:0.0 %0 Tuesday; fleet:0.1 %2209 Datasec/OXPd2-X451 (Lane A: Agents Action/Security src and tests, owns nothing in <D>). No pane owns a file in <D>. The X450 drafter is not a pane.
- (S4) Q-ANSWERS (Q1-Q3 and the drafter's questions): Q1 (a) '.'; Q2 (a); Q3 (a). Drafter Q-A: yes, item 374 is out of this kit and stays open for records (approved by Tuesday). Q-B: yes, a move inside line 366, no style change. Q-C: accept.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json levels.opus), level opus; docs lane, no heavy slot.
- (S6) TOOLS-SHA (`<X>` docx02.py, style_r379.html, render_x412.py): docx02.py 3dca2b4ef597129c3c7aa0ffe01bb81aa46cbcfc8faa418174230ac42f1a9cdf; style_r379.html 22aac034f84aa50dba4aefe83d6e3f8fd2a7d5505f0ac30345de931190f6c8e8; render_x412.py f10bb5588fe64b93263066b5e79fa8851d6523cf6de0a453fe6516ef52c3dc3a (shasum by Tuesday).
- (S7) LATEST START AND HARD STOP: LATEST START 2026-12-11 08:00 AEDT; HARD STOP 2026-12-11 10:00 AEDT.

READ-WHOLE-BY-TUESDAY: Tuesday s541 05:48
