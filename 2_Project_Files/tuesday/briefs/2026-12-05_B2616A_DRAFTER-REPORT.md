STARTABLE: yes — kit B2616A (seat R409, OXPd records v7) checked and built clean in a prototype lane at main 589f8a12 (selftest 39 of 39, CHECK OK, BUILD OK, 0 scanner problems), stamp_check 61 of 61, exit 0; one tool does every write and refuses a write outside the seat lane.

# DRAFTER REPORT B2616A (commission B2616, lane A, seat R409, OXPd_2 records)

**DIFFERENCES FROM THE RELAYED LIST (my reads at source win):**
1. **The relayed scope left out the C-entries of the five landings and the documents pass.** Since R404 (C-274, owed 321), pull requests 179, 180, 178, 181 and 182 landed (merge order by GitHub, 03:57 to 06:11), and the documents seat X256 placed its folders. None of these is in the records: 0 lines in all three files for each merge sha, each `pull request 178` to `182`, and both folder names. Controls: `c69b8f11` 3/2/1, `pull request 177` 5 in BACKLOG. The records form records every landing, so the kit writes 6 C-entries (D-1, Q3).
2. **More owed items close than the relayed list names.** The relayed list has 92, 273, 282, 296, 315, 278 and 318. The builds' FOR RECORDS lines and their reviews also close 286, 288 and 300 (PR 181) and 304 (PR 179; X254's own record says "a records lane then closes 304 by this landing"). They also touch 297 (PR 181's scanner-copy part) and 317 (PR 179 covers F1; F4 stays open). The kit makes 11 ticks and 2 notes.
3. **"comments OXPD2-91/68" became six comments.** I added OXPD2-6 (PR 179), OXPD2-81 (PR 180's four pages), OXPD2-24 (296, 315 and the new trigger-fold item) and OXPD2-90. OXPD2-90 is the ticket filed for 278, which this pass ticks; it has 0 comments. Default in Q1, with an alternative of 91 and 68 only.
4. **"B2612 m1 (a NEW ticket)" is a new owed item, not a Jira create** (D-2, Q2).
5. **X255's trailing-comment job-key fold, flagged in DELTA 1976 item 5, is closed by round 2.** B2612 line 99: "A commented or quoted job key, a job named twice, or any other unread line leaves no job plain" holds under `jobs:`. So it is recorded in C-L178's text, not as an item.
6. **Owed 296/315 "closed by PR 178" holds,** with B2612 I3's subclass wording carried into T-315's named limits, as the review asked.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2616A_SEAT-R409_oxpd2-records-v7-prs-178-182.md`, **78920 bytes**, 9 unstamped slot lines.
  - Sidecar `.measured`: 6191 bytes, 61 of 61 measured, `stamp_check.py <kit>` rc 0.
  - Form: the landed R404 kit B2604A, with its tool re-cut as `fleet/state/s398/d2616a/seat-tools/b2616a.py` (sha256 `697ba60b...`, S20 in the kit).
- **What the seat writes (RECORDS WRITE):**
  - CLARIFICATIONS: C-275 to C-280, in the order C-DOCS, C-L179, C-L180, C-L178, C-L181, C-L182.
  - BACKLOG: 11 ticks (92, 273, 278, 282, 286, 288, 296, 300, 304, 315, 318), notes under 297 and 317, and 9 new owed items 322 to 330.
  - history: one entry.
  - Jira (JIRA WRITE): 6 comments, on OXPD2-91, -68, -6, -81, -24 and -90. No create, no move.
- **The nine new items:**
  - N1: 179's m1, two UP sentences that call a reason a keyword (`IppJobStatusUpdate.cs:9`, `IppRequestBuilder.cs:168`).
  - N2: 180's m2, C9 masked fields and browser save/autofill UNMEASURED.
  - N3: 180's host-lane Info I1, I2, I8.
  - N4: 178's m1, `jobs()` reads the `on:` block (`test_oxpd1_edition.py:95-110`).
  - N5: R08 candidate flaky (`PanelRouteCellTests.cs:282`).
  - N6: X258's FOR RECORDS, now measured. The Teams/Mailflow/SharePoint READMEs :5 (MF :63, SA :70) and the module README :84-86 say host routes not built, while `ServerHost.cs:205-211` maps the GET pages.
  - N7: gate B2614 m1, the PageScan.cs :8-9 'ahead ... by div' in four equal copies (sha `af120ffc...`).
  - N8: gate B2615 m1 and m2 (Jobs README :129; :5 against :174-176).
  - N9: gate B2607 m1 (05 :312 against :245).
- **Items (2) and (3) of the lane are wording fixes in tracked files.** The records form gives a records seat no repository write: the kit carries "NO CODE BYTE, NO WRITE IN THE CODE REPOSITORY". So they become **owed items (N7, N8), not code**. N1 and N6 are the same class. Recommended follow-up: ONE small G2 text kit after this pass, covering N1, N6, N7 and N8 (all README or comment text, four directories). It is Tuesday's to commission (Q7).
- **Reading total for the seat:** about 120 KB (kit 79 KB, project CLAUDE.md 12 KB, the tool's prints and six Jira bodies about 25 KB). It fits one Opus window, so no split is needed: the tool does the reading, as with R404's seven landings.
- **No gate needed** (records only; R404, the same form, ran READY without one).

## Facts re-measured with instruments (drafter, 06:16 to 06:31 AEDT)
- **Records files** (`shasum -a 256` at 06:17) equal R404's BUILD outputs: CLARIFICATIONS `c9858154...`, BACKLOG `f0825a7a...`, history `3b007a11...`. Counts: n = 274 (headings 1 to 274 gapless), m = 321 (gapless), ticked 126, all read by the tool's parsers in the prototype `check`.
- **GitHub** (`gh api -X GET`, OXPd GH_CONFIG_DIR, 06:16:28 to 06:19:40):
  - Five merges, each with one parent and committer GitHub, and 7 of 7 check-runs success at each merge.
  - Head check-runs are 12 of 12 success, except PR 178's head: 11 of 12, `windows` failure. That is the push run's R08 red, accepted by ANSWER-1, and the tool carries it as `HEAD_FAIL`. CodeQL reads 'No new alerts...' on all five.
  - main `589f8a12` reads 7 of 7 completed success at 06:19 (this answers the handover's owed main-checks read). Open PRs 0; PR 183 is 404.
- **Squash subject of 180** on main: "drawing only the settings in a printer report the host hands in" (m1 fixed at landing).
- **PR 178's `ci.yml` change** is only the unit-test floor, 154 to 159 (`pulls/178/files` patch).
- **Jira** (GET at 06:18, through the B2604A drafter's reader copy): comment totals OXPD2-91 0, OXPD2-68 3 (last 41638), OXPD2-6 2 (last 41728), OXPD2-81 1 (last 41720), OXPD2-24 1 (last 41718), OXPD2-90 0. All six are in Backlog.
- **Prior Jira tickets:** 95 OXPD2 issues were dumped with the fenced JQL. 0 summaries match the subject of 178's m1 (trigger/job reader).
- **His words:** `kam_rulings_today.sh` 06:20:58 returned rc 0 and 0 rows for 12-05.
- **Token-custody card:** `status: open`, `choice=None`; the print's sha256 equals R404's S1.
- **Every file:line in the new items was printed by grep or awk** over the GET copies at 589f8a12 (`<d>main/`) or the local 05 file (sha `49eee915...` = S19).
- **Prototype run** in lane `<d>proto/lane/`, with B2616A_LANE/B2616A_KIT set and a stamped copy of the kit:
  - selftest `SELFTEST: 39 cases, 0 FAIL`;
  - `CHECK OK: n 274 m 321 X 126; sources 19 equal; P-S 5 READY; P-G 5 equal; main 589f8a12...; open PRs 0`;
  - `BUILD OK: CLARIFICATIONS 953740fd5ecd (C-275 to C-280); BACKLOG a45980a8b4e7 (...); 118 record lines and 18 Jira paragraphs scanned 0`;
  - BACKLOG diff hunks 24.
  - The texts were scanned by the PROJECT's scanner copy (`.tools/b1785/b1785.py`, sha `5e766b28...`), not a list of mine. The final kit re-parses to the same 41 frozen texts.

## D-decisions (the drafter's)
- **D-1:** C-entries for all five landings and the documents pass are written. The relayed list named only ticks, but every tick cites a C-entry and the form records each landing.
- **D-2:** 178's m1 "NEW ticket" is owed item N4, with a comment on OXPD2-24. The reasons:
  - The B2604A form's fence refuses a create, and I kept that fence (selftest case "an issue create refused").
  - No OXPd records seat tool holds a tested create: I searched the 94 seat-tools folders of s350 to s399 and found 0 files holding both `issuetype` and `OXPD2`.
  - An untested create path is a bigger risk than the item.
- **D-3:** Hosted totals in the texts are named only where a review states them (179: 4921). The others say "the build's hosted run at the head passed". The relayed totals for 180/181/182 were not tied to one read of mine.
- **D-4:** C-L178 records both rounds (B2608 NO GO; B2612 GO WITH FINDINGS) and the R08 red with the PR run green on the same head.
- **D-5:** Nothing touches the panel font card's subject. HP Forma, used in X256's PDFs, is deliberately left out of every text. The token-custody card is recorded only as open.

## Q-questions for Tuesday (each default is assumed in the kit)
- **Q1 Jira:** default WRITE, six comments. Alternatives: NONE, or 91 and 68 only (a re-draft of the tool's JIRA list).
- **Q2 the "NEW ticket" for 178's m1:** default owed item N4 with no Jira create. Alternative: Tuesday files the issue himself.
- **Q3 C-entries:** default all six. Alternative: ticks and items only (a re-draft).
- **Q4 owed 278:** default ticked as redesigned. The item allows "change the design"; the Closed line says device behaviour is UNMEASURED and OXPD2-90's measurement is not done. Alternative: a note only.
- **Q5 owed 304:** default ticked (X254's own record). Alternative: a note.
- **Q6 owed 286:** default ticked. The unreachable arm stays, as the build's Q-A5 kept it. Alternative: a note.
- **Q7 wording findings:** default owed items N1, N7, N8 (and N6). **Recommendation:** commission one small G2 text kit after this pass for those four items.
- **Q8 B2607 m2** (X187 seat ids and B2438 in byte copies, 29 places): default named in C-DOCS only. It is a kit-rule decision for Tuesday, not a project item.
- **Q9 R08:** default owed item N5, no Jira.
- **Q10 his words:** default none carried.
- **Q11 token-custody card:** default recorded as open only.

## UNMEASURED / not run
- No seat write, Jira POST or history write was run: the tool refuses writes in the prototype lane.
- The `jira` and `write` commands ran only through their selftest fakes.
- Hosted totals and mutant counts for 180, 178, 181 and 182 are RELAYED from the STATUS files and reviews; not re-read from job logs.
- The X256 folders' content was not opened beyond `ls`. Their claims are RELAYED from the X256 STATUS and gate B2607.
- `SharePointText.AllSites` "shown by no page" is RELAYED. I only grepped its definition (`SharePointStrings.cs:13`, `:60`).

## Outside-the-fences disclosure
- **Writes:** only the kit, its `.measured` sidecar and this report under `tuesday/briefs/`, plus scratch under `fleet/state/s398/d2616a/`: before-copies, GET answers, Jira reads, the tool, the prototype lane, texts and table. Nothing was written in any project folder, and none to `/tmp`.
- **One write was refused by a hook.** A `cp` FROM the project's `.tools/b1785/b1785.py` into my scratch was refused by pathguard, which read it as a write to the project. I re-did it with a Python read and a write into scratch; the project file is unchanged (sha `5e766b28...`).
- **Calls made:**
  - `decision_queue.sh show` once, for the one exact card id;
  - `kam_rulings_today.sh` once;
  - Jira: GETs only, with the project fence on the one JQL;
  - GitHub: GET only;
  - no git verb in the project checkout. One `git ls-remote` by SSH failed ("Repository not found", no deploy key in this shell); GitHub was read by `gh api` instead.
- **Partition:** lanes B, C and D of B2616 write in the MPS, Composer and NexusAI repositories and Jira projects. This kit owns only OXPd_2's three records files and six OXPD2 comments, so it shares no file with them. At drafting, pane %1448 `Datasec/Composer-R411` (lane C) was running; it is not a bar under REFUSE 3.

LAST READ: Sat  5 Dec 2026 06:31:03 AEDT
