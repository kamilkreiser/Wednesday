STARTABLE: YES

# DRAFTER REPORT B2501 (Tuesday s365, 2026-12-03): kit for seat R391, the OXPd records pass of the night of 2026-12-02/03 (everything after R389)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2501_SEAT-R391_oxpd2-records-night.md` (394 lines, 96462 bytes, sha256 `6239ba1e976be14ed95f821b08141772dcc39a0494e67e3fdc5fd383daeec4d7` at 01:57). Sidecar: `...night.md.measured` (`stamp_check.py <kit>` rc 0: 88 claims, 88 measured). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2501/` (`build.py`, `build_out2.txt`, `frozen_table.txt`, `jget.py`, `jsearch.py`, `scan_copy_b1785.py`, every GitHub and Jira answer, the board prints, the card prints). Drafting clock: first `date` 01:43:29 AEDT, last 01:57:28 before this report.

## BLUF
- **Recorded through C-221 and PR 137.** CLARIFICATIONS headings 1 to 221 with no gap (last at line 2920); history line 3 is R389's entry (PRs 133 to 137), with nothing above it; BACKLOG owed items 1 to 290, `[x]` 107. Every file equals R389's manifest `aaf24735...` (8 of 8 lines).
- **Dropped because already recorded:** his 18:27 messages (C-213 lines 2846/2848/2850), the five cards as open (C-213 line 2852, C-195), the filing of OXPD2-93/-94 (BACKLOG 2165, 2193), and the R07/W11 kit "being drafted" (note under 267, line 2040).
- **What the kit writes:**
  - 5 C-entries: C-222 (no new word of his, the new permissions card open, the five earlier cards open), C-223/224/225 (PRs 138/139/140), C-226 (Tuesday's choice to draw a record that names no profile at Standard, named as the coordinator's choice).
  - 3 notes, under 267, 285 and 289. No tick.
  - 4 new owed items: 291 (PR 138 M-2, M-1, I-4), 292 (PR 139 F1, F2), 293 (PR 140 m-1, I-1, I-2, I-3), 294 (Lab P06).
  - 1 history entry.
  - Jira: 1 create (P06; expected key OXPD2-95) and 6 comments (OXPD2-70, -93, -92, -89, -94, -1).
  - 1 quarantine move of the stray `__pycache__` folder (PART 5, with a conditional fill `<<STRAY>>`).
- **Landings, read by GET:**
  - 138: `db4f369b`, 23:28:27 AEDT on 12-02, 6 files, +376 -9.
  - 139: `626a0a7a`, 01:19:25, 2 files, +46 -20.
  - 140: `8221dd32`, 01:35:43, 8 files, +526 -26.
  - Each has 1 parent, committer GitHub, and check-runs 7 of 7 completed success. Main is `8221dd32`, with 0 open PRs.

## Facts re-measured (instrument; each saved in the scratch)
- **GitHub** (`gh api -X GET`, OXPd `GH_CONFIG_DIR`, 01:44):
  - PR head shas: fa3886ae, def643ae, 0f329d44.
  - Trees: 138 e7a7ed36 = head; 139 93d7eefa = head; 140 merge ab4196b2, head e7d6366e (it sits on db4f369b).
  - No paths are shared between any two of the PRs.
  - 139's title ends "each within its own cell bound" (True).
  - Main files at 8221dd32: `PanelShell.cs:7` still says "No landed page uses it yet". `States/README.md:15` still says "The other ten". So owed item 290 stays open. The Server README line 36 guard row says "an empty segment", and the OneDrive README lines 9 to 11 still say "not served".
- **Jira** (GET; `jget.py` reads `.env` in-process by key name):
  - OXPD2-1 has 30 comments, the last 41657. OXPD2-70 has 1 (41652), OXPD2-89 has 1 (41656). OXPD2-92, -93 and -94 have 0. All are Backlog. OXPD2-99999 answers 404. The newest key is OXPD2-94.
  - Searches: ProbeTests 0, P06 0, StubDevice 0, OperationCanceledException 0, flaky 0. Controls: R07 3, CompositionCellTests 2, OXPdLib 2, nonce 0.
  - Done-when texts: OXPD2-70 needs the AI01-09 mapping, which is not built, so it stays open (Q1). OXPD2-93's Done-when is met by PR 138 (Q2). OXPD2-89 needs the stub's own signal or "recorded as known", and OXPD2-94 needs "passes under the same local load", so both stay open (Q3).
- **Board** (`kam_rulings_today.sh`, 01:44:45/54): nothing on 2026-12-03 (`Showing 0 of 0`). The newest live row is 18:27:46. TAPPED-BUT-OPEN: none.
- **Cards** (`decision_queue.sh show <exact id>` x6, id filter 1 line each): all `open`, `choice=None`.
  - `datasec-oxpd-graph-scopes-sharepoint-teams-mail-1202` is new: recommended a, and its default is that nothing changes.
  - The five R389 cards print byte-equal to B2491's prints.
- **Scanner** (`scan_copy_b1785.py`, `cmp`-equal to `.tools/b1785/b1785.py` `5e766b28...`, loaded under `python3 -I -B`): 0 hits over 72 record lines and 30 Jira lines, all 26 texts filled. All ten rule controls fired. No `__pycache__` was written in the scratch (`find -maxdepth 2`: 0).
- **The stray file:** `.tools/b2482-r388/__pycache__/proj_b1785_copy.cpython-314.pyc`, 99358 bytes, sha256 `37bfea63...e205`, dated 2 Dec 21:21. It is the only entry in its folder. Its timestamp falls inside the B2491 drafting window (21:15 to 21:28); R388's run ended at 18:36.
- **Panes** at 01:46 and 01:56: no OXPd pane. `R391` and `b2501` are free in briefs/ and .tools/ (control r389 1).

## D-decisions (the drafter's; each is defaulted in the kit's Q list)
- **D1:** One owed item per PR's findings (291 to 293), plus P06 as its own item and ticket (294). B2499 F1 and F2 go into one item, 292, that names both cells.
- **D2:** No tick. 285 gets a note (PR 138 is in substance its close, but the rows are in K01, not Y05). 267 and 289 get notes (PR 139 is not the close their texts name). OXPD2-93 gets a comment only.
- **D3:** C-entry order: board/cards first (C-Q), then the landings, then the design choice (C-DES), so C-P3 can cite C-DES.
- **D4:** W11's 22:43 sighting in X201's `s4-whole` (load 51.12; before PR 139 landed) goes into the note under 289 and J-94. The commission did not name it (Q7).
- **D5:** ANSWER-2's attribution of P06's load to X199's load proof is NOT carried (Q5; see the finding below).
- **D6:** PRIOR WORK literal `Sites.ReadWrite.All` replaced by `seven more Microsoft 365 permissions`. The first already reads 1 in CLARIFICATIONS line 1024 (HP's permission list, C-entry of an earlier pass), so it would have stopped the seat.

## Findings for Tuesday
- **ANSWER-2's load attribution does not match X199's own record.** ANSWER-2 says P06's load "came from lane X199's deliberate load proof". X199's STATUS has LP-R07 ending at 23:09:50 and LP-W11 at 23:24:06, with workers gone at 23:24:16. P06 went red in X201's `s5r-whole`, which ended at 00:54:59 (790 s run). The kit says the load source is unmeasured (Q5).
- **X199's FOR RECORDS proposes closing 267 and OXPD2-89** "on the form recorded as known, and green under load", and ticking a W11 item. B2499 F1 says the load proof does not show that. The kit defaults to keeping them open (Q3).

## Q-questions for Tuesday (defaults in the kit)
- Q1: OXPD2-70 kept open, comment only.
- Q2: OXPD2-93 not moved and 285 not ticked; note and comment only.
- Q3: 267, 289, OXPD2-89 and OXPD2-94 get a comment and stay open (B2499 F1).
- Q4: P06 gets its own item and ticket.
- Q5: ANSWER-2's attribution is not carried.
- Q6: Kit deviations go one line each in the landing's own entry.
- Q7: The W11 22:43 sighting is carried.
- Q8: P06 label `no-hardware`.
- Q9: The stray folder is moved to the lane's `_quarantine/`; if a guard refuses, it is recorded as owed.
- Slots (11 lines with `____`): STAMP, PREDECESSOR, RULINGS-NEW (his rows after 18:27:46 and the six cards), QUESTIONS, JIRA, MAIN-AT-STAMP, MODEL-AND-LEVEL, RECORDS, HARD-STOP, PANES, READ-WHOLE.

## Chain step inputs (MEASURED LITERALS rule 4)
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | kit, project files | BASE |
| 1 | helper, scanner copy, scratch copies | step 0 |
| 2 | SOURCES 1-26, pins, GitHub, Jira | BASE (scratch rows written by the drafter) |
| 3 | fills.json, frozen texts | step 2, kit |
| 4a | TK body | step 3 |
| 4b/4c | filled record texts with the real key | step 4a |
| 4e | comment bodies with the real key | step 4a |
| 4g | stray folder, lane `_quarantine/` | BASE, step 0 |
| 4f | HHMM, comment ids, STRAY | 4e, 4g, `date` |
| 5 | every sha256, ids | 4a-4g |

## UNMEASURED
- The key Jira will assign (expected OXPD2-95) and the comment ids.
- Line pointers relayed from the reviews and STATUS files: K03:89, PageScan.cs:37, PrintTests 122-128, ProbeTests:13, ProbeTests 111/118, StubDevice:126, README:71. They are not re-read in code at main, except Server README:36, OneDrive README 9-11, PanelShell:7 and States README:15, which were read by GET at 8221dd32.
- Whether the stray move passes the seat's hooks (hence the conditional fill).
- What made the load at P06's red.
- Any board row or card change after 01:45.

## Outside-the-fences disclosure
- Read the live board through `kam_rulings_today.sh`. Read six cards by `decision_queue.sh show <id>` only, never `list`.
- Read OXPd's `4_Credentials/.env` in-process by key name through `jget.py` (copied from the B2491 drafter's scratch). Nothing printed. `GH_CONFIG_DIR` named by path.
- Listed `.tools/` names. Listed `.tools/b2482-r388/` (top level) and its `__pycache__`, and hashed the stray `.pyc`; the commission's item 7 needs the file identified. Listed `.tools/b2491-r389/` top level and `_quarantine/`. Hashed R389's manifest and `b1785.py`. No other lane was entered.
- Read the X199, X200 and X201 STATUS files by section/grep, and the X201 kit by grep plus lines 11, 247 and 262.
- No write outside the kit, its sidecar, this report and the scratch. No Chrome, device, Azure, mail, or Jira/GitHub write.
- Two Bash calls were refused by hooks before running: an unquoted `======` separator, and an unscoped `find` over `fleet/state`. Each was re-run scoped.
