STARTABLE: YES (after Tuesday's stamp; launch only while no `OXPd2-R` pane runs and `main` is still d483f570)

# B2228 DRAFTER REPORT: OXPd records pass, seat R348 (supersedes the unlaunched R347, kit B2217)

I was the in-session, read-only drafter of section 4 of commission B2225-B2228, for Tuesday s339. `date` printed my first clock as `Sun 29 Nov 2026 11:50:41 AEDT` and my last check as `12:19:25`. No Stamp slot holds a typed clock.

**What the YES needs.** These held at my last reads (12:19:12 to 12:19:25):
- `main` was d483f570 (PR 72), with 0 open pull requests.
- The nine record and design files equalled B2140's manifest (`04f77946`, `74800003`, `85b66031`, `0f1fccc0`, ...), read at 11:55:39 and again at 12:10:43.
- His newest board row was still 2026-11-29T09:19:46 (the vault tap, C-115). His newest terminal word was the daily note's 12:02 line, "keep going with the plan" (now C-121).
- No pane name held `OXPd2-R`. The panes were `%0 tuesday` and two unnamed ones.
- No `.tools/b2228`, `.tools/b2217` or `.tools/b2201` folder existed.
- Gates B2223, B2224 and B2230 had no `VERDICT.md`.

**What moves it to a re-stamp or a re-freeze.** X108, X109 and X105 are READY and in gate. If one of them lands before the stamp, `main` moves. That move adds a PR to record, so the commission's freeze rule calls for a re-freeze, not a re-stamp.

## Files written
Nothing else was written outside my scratch.
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2228_SEAT-R348_oxpd2-records-r6.md`
  - sha256 `e7003af0...`, 501929 bytes, 1780 lines, 0 bytes above 126.
  - 11 underscore-slot lines; the last line is `READ-WHOLE-BY-TUESDAY: ____`.
- **Sidecar:** the same name plus `.measured`, sha256 `d6dcc315...`, 282 lines, 0 TODO.
  - `stamp_check.py <kit>` prints `282 claims, 282 measured, 0 not measured`, rc 0.
- **This report.**
- **Scratch:** only `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s339/d2228/`.
- **How the kit was built:** by program from R347's source `kit7.src.md` (a byte copy), with these steps, all run by `build4.sh`:
  - `mk_r348.py` writes the texts (the new ones are in `newtexts3.md`).
  - `mk_r348b.py` writes the prose. Both use asserted replacements.
  - Then `facts4.py`, `dry4.py`, `quotes4.py`, `fillkit4.py` and `side4.py` run.
- **Placement:** as R347's drafter did, I placed the kit and its sidecar with `cp` because of their size. `cmp` shows each equal to its scratch build.

## BLUF
**Kept from R347 byte for byte:** 75 of R347's 86 frozen texts. The other 11 changed, each only where a later fact makes a sentence false, a line it points at moved, or a landing met the item:
- BL-166: the vault was made.
- BL-168: X103's seat and gate B2222's F7 name the OneDrive `$` again; it is still `$` at ba673425.
- BL-175: filed already ticked by PR 71, with an 8th line `Closed:`; its pointer moved to `:386`.
- BL-176: its lines moved to `:405` and `:407`; it names the half that PR 71 met.
- BL-177: filed already ticked by PR 72. Its drive-dot half is the coordinator's named limit. Its pointers are re-frozen.
- H-HEAD, H-WORDS1129, H-JIRA, H-FULL, J-61 and J-1.

A program diff of the texts of R347 and R348 confirms exactly these 11. There are now 104 texts.

**Re-frozen to main d483f570.** I ran R347's own `facts2.py` over the d483f570 tarball: it printed `POINTERS 140 of 147`, control FIRED.
- The 7 that fail are exactly BL-175's 1, BL-176's 2 and BL-177's 4.
- `compare/e078e6f6...d483f570` (20 files) touches exactly 2 of the 38 files the kept pointers name: `Oxpd1AuthenticationAgent.cs` and `TeamsBrowser.cs`.
- `facts4.py` checks all 170 pointers, including the new ones: PASS 170 of 170, control FIRED.

**Added records:**
- **PRs 70, 71 and 72** (gates B2220, B2221 and B2222):
  - C-117 to C-119 are Tuesday's notes. C-119 also records ANSWER-1 as the coordinator's answer.
  - C-120 records Tuesday's stamp decision on X109: Q1 'a', the admin API project. Its reasons are pointered: the surface cell L03's ban list holds `"System.Net"` at `SurfaceTests.cs:234`, and the design gives the admin API the registration sign-in at `02_architecture.md:551` and `03_...:288`.
  - New owed items 184 to 190:
    - 184: 70's landing item.
    - 185: B2220 F1, F3 and F6, owed to Mailflow slice 2 (section 3).
    - 186: B2220 F8, the Graph layer's cancelled token, with B2209's note.
    - 187: 71's landing item and its limits.
    - 188: B2221's L3b items: the route, the 1 to 5 s bound, a repeated sign-out, every exception of the body stream answered, never a logged message (section 1).
    - 189: 72's landing item.
    - 190: B2222 F1 (two T04 rows) to the next Teams slice, and F3 (the stored answer's session host) to the channel-message slice.
  - B2222 F7 (OneDrive `IsItemId`) stays owed to the OneDrive lane in item 168. B2223 has no VERDICT, so nothing says X108 closed it.
- **His words since R347's base:**
  - No new board row (11:52:10, 1 row, 09:19:46).
  - One new terminal word, "keep going with the plan" (the daily note's line stamped 12:02), recorded as C-121 in C-114's form. No card was ruled on it.
- **The vault (X112, READY 09:39):** X112's FOR RECORDS asks for a later records pass. I recorded it in BL-166 and the new history line H-DEVAZ1129, relayed through a new check P-14. It is not a C-entry, because C-115 says the vault's making is recorded from its step's record.

**Totals:**
- 29 C-entries (C-93 to C-121).
- 6 ticks in place and 2 evidence lines, as R347.
- 30 new items (161 to 190), of which 175 and 177 are filed already ticked.
- One history entry of 31 texts.
- The same four Jira POSTs. Both comments now start `Records pass after pull requests 58 to 72`, and THE SKIP RULE adds that prefix and R347's `58 to 69`.

**Names:** seat R348, pane `Datasec/OXPd2-R348`, `.tools/b2228/`, STATUS `2026-11-29_B2228_STATUS.md`, HANDOVER `B2228`.
- REFUSE 4 also refuses `.tools/b2217` or a B2217 STATUS. REFUSE 5 bars a pane named R347, R345 or R343.
- Model: Opus (`CLAUDE.md:7`; `models_latest.json:17` `claude-opus-5-5`; `brief_seat.sh:31` defaults to opus; `BRIEF_SEAT_LEVEL=opus` stands inside the quotes on 1 line).

**PARTITION, from both sides:**
- In gate: X105 (gate B2230), X108 (B2223) and X109 (B2224, AdminApi).
- Waiting: X110.
- Siblings of wave 4: X113 (Server), X114 (Agents), X115 (Mailflow) and X116 (B2229, Teams).
- None of them writes a record file.

## Facts re-measured (instrument, clock)
- **GitHub (GET only; `gh auth status` showed `kamilDatasec`, 11:51:31):**
  - `ghreads4.py` at 11:54:26: main d483f570 (tree d8abba33, one parent ba673425). PRs 70, 71 and 72 are each merged with one-parent squashes, check-runs 7 of 7 success, push runs success. `pulls/73` and `pulls/74` answer 404. Code scanning: 30 rows, results 0. Open alerts 0.
  - `sqcmp4.py`: 3 of 3 True, control False.
  - `msg4.py`: each landed subject equals its gate's `squash-subject.txt` with its number (True; the next number False), and each body equals `squash-body.txt` (True).
  - R347's `ghreads3.py` re-run at 12:11:20: the lines for PRs 63 to 69 equal its print.
- **Hosted (byte copy of `hosted3.py`, sha 969fe376):** PASS at all three squashes, 11:55:06 to 11:55:24:
  - 43edfe24 at 2794/814.
  - ba673425 at 2801/814.
  - d483f570 at 2855/818, guards 28/29.
  - The control, d483f570 at `--total 2856`, printed `FAIL 4`.
  - Tuesday's `maind483/hosted.out` last line also reads `HOSTED d483f570...: PASS`.
- **P-8:** `p8d.py` over the three reviews, 47 of 47 (12:15:26).
- **P-1:** the READY lines of X103 (d03dad15), X106 (82658022) and X107 (06a2ee91) each equal the reviewed head.
- **P-14:** X112's STATUS (sha `d4edca15`, 91 lines): 11 literals at least 1 each, control 0.
- **Jira** (GET-only fence fired on POST, PUT, DELETE and PATCH; 12:05:34 to 12:05:47):
  - Census 63, unchanged.
  - OXPD2-1 has 19 comments, the newest 41547. OXPD2-61 has 0 comments.
  - All 19 new phrases find 0 issues; the controls hit.
- **P-3 (`probe4.py`):** every zero literal reads 0 and every control is at least 1.
  - One fix came from it: `body stream` stood once in BACKLOG, so BL-188's search phrase became `the request's body`.
- **Open items:** none of the 89 open items names any of PRs 70 to 72 in its closing condition. By program at 12:15:26, their Why-deferred lines name Mailflow, Teams, the agent host and the Graph layer 0 times each; the control `stays open` hits 20.
- **Dry build:**
  - CLARIFICATIONS: 1236 to 1728 line feeds.
  - BACKLOG: 1212 to 1432; 220 lines added, 6 changed; owed items 1 to 190 (111 open, 79 ticked).
  - history: 410 to 442.
  - `scan_record`: 0 problems. Doubled words and groups: 0, after one fix: "round 2 of 2 of" is reworded "the second of two rounds".
  - Jira codes are unchanged; J-1 has none.
- **P-W (`quotes4.py`):** `QUOTES 182 BAD 0`.

## Chain inputs (MEASURED LITERALS rule 4)
These are as R347's. The new inputs are SOURCES rows 175 to 212, all present at BASE: the gates' files, the STATUS files, ANSWER-1, the stamped kits, and my scratch prints and programs.

## D-decisions
- **D1:** I recorded only the gates whose `VERDICT.md` existed at my freeze (B2220 to B2222). B2223, B2224 and B2230 had none at 12:19:12.
- **D2:** I recorded Kam's 12:02 terminal word as C-121, although the commission lists `kam_rulings_today.sh` and cards. It is his OXPd word since R347's base. The RULINGS-NEW slot now also checks that the daily note holds no later word of his.
- **D3:** I filed items 175 and 177 already ticked, with an 8th `Closed: filed and ticked` line, rather than open with an evidence line. The landings met their own closing words.
- **D4:** I ran no `decision_queue.sh` (no new card to read). The board read used `KAM_READ_MARKER` in my scratch.
- **D5:** R347's 174 SOURCES rows are kept, with their numbers, and the new rows are appended as 175 to 212, so every row number cited in the prose still holds.

## Q-questions for Tuesday (each default is already assumed in the kit)
- **Q37:** C-117 to C-119 (one note per landing; ANSWER-1 inside C-119) and C-120 (the X109 stamp decision, not landed). Default: as written. Alternatives: ANSWER-1 as its own note; or no C-120.
- **Q38:** 175 and 177 filed already ticked; 177's drive half is a named limit (C-119, item 189). Default: as written. Alternative: 177 filed open.
- **Q39:** items 184 to 190 as listed. Default: as written. Alternative: one landing item per PR only.
- **Q40:** the vault recorded in BL-166 and H-DEVAZ1129, not as a C-entry. Default: as written. Alternative: a Tuesday's note.
- **Q41:** C-121 for his 12:02 words. Default: as written. Alternative: not recorded.
- **Q1 to Q36 and Q-RUNNER:** as R347. Default: as written.

## UNMEASURED / NEVER RUN
- As in R347: the seat's helper and selftest, HOLD R and R2 on live files, the four POSTs and their read-backs.
- The 8-line form of items 175 and 177 has never been written to a live BACKLOG. My dry build checks it (`dry4.py` asserts each and the proof by position holds), but no seat has run it. The seat's selftest must cover it: the kit's Step 1 names it.
- How Microsoft Graph or a device answers is unmeasured (relayed from the reviews).

## Outside the fences (disclosure)
- **Board reads** (read only, read marker in my scratch): `kam_rulings_today.sh 2026-11-29` and `kam_msgs.sh 3`.
- **Coordinator files:** I read the daily note of 2026-11-29 by program (counts and its lines stamped 09:21, 12:02 and others for the state of the seats), and the saved `maind483/hosted.out`.
- **Sibling kits:** I opened none. I read the stamp sections of the landed kits B2200, B2212 and B2213 and the stamped X109 kit, plus commissions B2229 and B2230 for the PARTITION.
- **Not touched:** no write to the project, GitHub, Jira, Azure, cards or mail; no lock; no dotnet; no az; no `cd`; nothing deleted.
- **One shell call was refused by a hook before it ran:** an unquoted `======` separator.
- **Rule check:** the R348 id appears in the commission B2229 (X116's PARTITION) and nowhere else new.
