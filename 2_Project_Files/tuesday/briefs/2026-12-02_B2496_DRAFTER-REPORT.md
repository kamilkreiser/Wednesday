STARTABLE: YES

# B2496 DRAFTER REPORT: kit for seat R390, the MPS records pass for 2026-12-02 after R385

Drafter: Agent sub-agent (Opus, as commissioned), read-only outside the kit, its sidecar, this report and the scratch folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2496/`. Clocks by `date`: first 21:17:44 AEDT, last source hash 21:30:55, sidecar facts 21:34:48.

- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2496_SEAT-R390_mps-records-late.md` (88186 bytes, 429 lines, ASCII, sha256 9283692c35801b7a753beb8859dce63cc9652db5e73dcc8e0a238c9557aabdc4; 11 underscore slot lines: ten Stamp slots and the last line)
- Sidecar: `...mps-records-late.md.measured` (17117 bytes, 71 lines; `stamp_check.py <kit>` exits 0: 71 claims, 71 measured; 29 of them are source measurements, 42 are classed as instruction text with their kit line count)

## BLUF
1. **Recorded through C-198 and PR #233.** Root main `8fa33c73` (B2464's commit), newest heading `### C-198` at line 3732 of 3739 (199 headings; control C-195 at 3696); newest history entry B2464's (~1600, line 3). The newest landing recorded is MPS #233 (C-195). MPS #234 is only cited: C-196 line 3717 says it does not record that landing, and history line 7 lists it as owed. **Nothing in the commission was already recorded** (C06: 12 phrases 0 in all four root files, controls C-196 and X-47 fire), so **nothing is dropped**. The commission said to read the records from origin/main by GitHub GET. The root records repository has no remote (`remote -v` 0 lines) and the code repository holds no CLARIFICATIONS.md or history.md (its tree listing has neither), so I read local root main. See D2.
2. **Items carried (all of them):** (a) the landing of MPS #234 with its review B2444 (entry E1, comment on MPSCALC-360, MOVE slot); (b) all seven MPS board rows, verbatim, each its own entry (E2 to E8): 13:51 supplier-models (note), 13:55 eight-proposals a, 13:57 care-packs a, 14:07 the reviewer's answer relayed, 15:45 approval-policy a, scale-plus-pool a and eight-open-questions a; (c) the tickets the rulings create: NEW 1 two-tier book model (from the scale-plus ruling), NEW 2 zero Care Pack price = missing (care-packs), NEW 3 supplier-books Epic (supplier-models); (d) the tickets they answer: comments on MPSCALC-82 (Q6) and MPSCALC-121 (Q8), with a MOVE slot for 82; (e) the M182 state as owed row [B2496-OWED-2] only; (f) Dependabot alert 12 as row [B2496-OWED-5] (no backlog row existed). **Items dropped:** none. **Deferred to an owed row rather than written** (D4): the reviewer's proposals on the six deferred question tickets and the approval-policy note on MPSCALC-76 ([B2496-OWED-3]).
3. **Kam's 13:51 "please draft something I can send Paul": MADE, handed to Kam, and (by his own 14:07 relay) sent by him.** Evidence:
   - Tuesday's daily note `0_Brain/daily_tuesday/2026-12-02.md` line 227 (13:53, s361) says the card was ruled a on his note, and that the draft was written from CP-002 to `fleet/state/s361/draft_to_paul_suppliers.txt` with five suggestions and the data asks. It says the draft was posted to Kam with the file as bf-42534dc8a126 (HTTP 201), and "Kam sends it himself".
   - The file exists: 1422 bytes, mtime 13:52, sha256 prefix fb3e33efa42c2e50, read whole by me.
   - The share receipt `fleet/state/s361/chat_paul_draft.txt` reads: shared into the drawer as tuesday/Datasec (file_id=f-a9def1590f), posted HTTP 201, id bf-42534dc8a126.
   - The card reads `ruled_ts=2026-12-02T13:52:20` (`decision_queue.sh show`).
   - Kam's 14:07 board row: "Pauls response to MPS - No, I don't have any of price books as yet, but Care Packs will be first and either Elite or KKTS. this means approved as suggested and I will provide as we get them". This uses the draft's own closing words ("reply 'approved as suggested'"). Daily note line 232 records that reading and receipt bf-31db9239a769.
   - **What no file shows:** Kam's own send to Paul. It is inferred only from Paul's reply, which Kam relayed. No seat sent anything to Paul.
   - **Still owed from that card's option a:** "Tuesday tickets the supplier books as an epic". No epic exists in Jira (Epic census since 2026-10-01: 0; Elite 0, Dynamic Supplies 0, CP-002 0). The kit files it as NEW 3.
4. **Commission facts that have moved:**
   - M182 is no longer at a2cb2fd3 / gate B2452. Seat M183 (kit B2460, round 2) fast-forwarded `b2435/m182-mps-lane4-issued-acceptance` to `9af7263f6fcda8ec7b388cc258fe9a545f61c663` (GET branches: that sha). Gate B2462 closes `GATE B2462: GO @ 9af7263`.
   - The landing is still held on the names card (B2452 `landing.txt`). Open PRs: 0. Code main: still `52121bed`.
   - The kit's owed row states this state without shas, and REFUSE 6 tells the seat not to record that landing if it happens mid-run. Q6 below.
5. **Jira at drafting:** 438 issues, 268 Done, 170 not Done; MPSCALC-439 answers 404. `updated >= "2026-12-02 16:05"` reads 0 keys (control from 15:00: the five B2464 creates), so no ticket was created, commented or moved after B2464. None of today's rulings has a ticket yet.

## Facts re-measured (instrument; control)
- MPS #234 (`gh api -X GET`, project GH_CONFIG_DIR, account kamilDatasec):
  - merged true at 2026-12-02T01:16:30Z; merge commit 52121bed16c65a65c9d221b480b50d93260bf4d1, one parent 10b7bbdc.
  - Tree 265a4b39 equals the head 2ce031e5's tree. Compare 10b7bbdc...52121bed: ahead 1, 5 files, +2/-1, +30/-7, +4/-1, +3/-2, +116/-1.
  - Check runs: head 9 of 9 success, squash 8 of 8 success. Open code-scanning alerts 0 (all-states listing also 0: the frame is the API default page; not cross-checked against analyses).
  - pulls/99999 answers 404.
- Review B2444 (read whole across three reads: lines 1-12, 8-58, 59-96): `GATE B2444: GO WITH FINDINGS @ 2ce031e`. F1 Minor (X-38 at docs/ENGINE.md:165 not amended); F2 to F5 Info. ENGINE.md at main still has the X-38 parenthetical (:165), with X-47 at :174: F1 is open.
- MPSCALC-360's description (GET, flattened) has four acceptance clauses. Each maps to a source (kit PART 2 note).
- Pointers P01 to P16: each fragment found on exactly its stated line in the 52121bed tarball, each last-character mutant 0. P06 and P15 first matched twice (PriceBookImporter.cs :323 and :737; QuoteEndpoints.cs :1647 and :1651) and were narrowed until each matched once.
- Alert 12 (`dependabot/alerts?state=open`): the only open alert. It is high, development, transitive, GHSA-cf2h-pxjq-68xw, range from 11.0.0 to 11.0.6, patched in 11.0.7. Alert 10 (minimatch) is fixed (control).
- Lock at main, parsed: minimatch 3.1.5, 5.1.9, and 11.0.1 (under typescript-estree, dev). web/package.json:50 pins `"minimatch": "11.0.1"`: **MPS #190's override pins the vulnerable version** (existing row [B1544-OWED-9] at BACKLOG:5517). GHSA-cf2h reads 0 in all four root files, so no backlog row existed.
- Board (`kam_rulings_today.sh`, `KAM_READ_MARKER` pointed at my scratch so Tuesday's read marker did not move): 58 rows shown, 0 withheld, newest 18:27:46. The seven MPS rows are printed byte-exact in my scratch file `kam_rulings_today.txt`. The other 13:51 row ("fantastic... please deploy") is Composer per daily note line 226, not MPS.
- Cards (`decision_queue.sh show <exact id>`, show only, six files in scratch): every card reads ruled a, with ruled_ts 13:52:20 (supplier), 13:56:17 (eight-proposals), 13:58:03 (care-packs), 15:45:21 (approval), 15:45:25 (scale-plus) and 15:45:40 (eight-questions).
- Jira searches: logs in scratch `jira-searches-1.txt` and `jira-facts-2.txt`.
  - Markers 0 each (control REC-LAND-233-26NOV finds MPSCALC-233). The three NEW summaries as phrase searches read 0 (control: MPSCALC-252's own summary finds MPSCALC-252).
  - Epic issuetype id 10000 (MPSCALC-1); Task 10030 (MPSCALC-252). Transition Done id 41 on 360, 82 and 121.
- Root: status exactly three ` M` lines; user.email kamil.kreiser@datasec.com.au; refs holding b2496 0; `.tools/b2496`, `.tools/wt-b2496-records` and `.tools/.git-lock` absent; df 717 GiB available; tmux panes naming Datasec/MPS 0 (control tuesday 1).
- Frozen texts: 20 (3 summaries, 3 descriptions, 3 comments, 8 entries, the BACKLOG rows, the JIRA section and the history entry).
  - Each was hashed by program and re-extracted from the written kit by its BEGIN/END lines. All 20 hashes, character counts and line counts match; a one-character mutant hashes differently.
  - All 20 were scanned with a `cat` copy of the project's `.tools/b2464/scan.py` (sha256 d21a053d...2514; its 14 controls fire), filled with sample values and with the exempt strings removed: 0 hits. The wrapper's 4 controls fire.
  - Every `<<fill>>` used inside a block is defined outside the blocks. `<<E6>>` is covered only by the general "E1 to E8 = highest plus 1 to 8" rule in Step 3 and PART 3.

## Chain inputs (rule 4: each step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | kit + sidecar, the slots, root files | BASE (Tuesday's stamp) |
| 1 | B2464 helpers as shape, scan.py | BASE (`.tools/b2464/`, 18 entries) |
| 2 | sources, Jira, GitHub, C01-C09 | BASE; helpers from Step 1 |
| 3 | frozen texts from the Step-0 copy, the code main read in Step 2 | Step 0, Step 2 |
| 4 | bodies from Step 3, the slots, snap_before from Step 2 | Steps 2, 3 |
| 5 | entry numbers from Step 2, PER fills from Step 4's logs | Steps 2, 4 |
| 6 | the commit from Step 5, PART 4 fills from Step 4 | Steps 4, 5 |

## D-decisions (mine)
- **D1 Scope.**
  - Writes: three creates, three comments and two moves, all under slots defaulting to NONE.
  - Records: eight entries, five backlog rows, one JIRA.md section and one history entry.
  - Commission item 2 asks for tickets a ruling "creates or closes". I read MPSCALC-82 as closed by the Q6 answer and MPSCALC-121 as answered (left open for its build), so both get comments. The six proposal comments are "carries" rather than creates or closes, so they go to an owed row.
- **D2 Where the records are read.** I read local root main, not origin/main (no remote; see BLUF 1).
- **D3 Names in verbatim quotes.** I quote verbatim with square-bracket substitutions: Paul becomes [the reviewer], Tuesday becomes [the coordinator], "gate" becomes [review] and "live" becomes [into use]. The scanner bans those words, and rule 7 bars person names. Each entry's Source line says so.
- **D4** The reviewer's CP-001 proposals are not written into Jira or records. Only Q6's and Q8's approved proposals appear, plus the supplier names already in the card. The analysis is marked commercially sensitive and internal.
- **D5** One entry per board row (seven), plus the landing: E1 to E8, expected C-199 to C-206.
- **D6 NEW 2 carries the analysis's counts** (352/309/250), marked as the coordinator's analysis. I did not re-read the price book; the analysis says it reads `fleet/state/kam_attachments_1202/1316/` and I did not open that.
- **D7** Label `records-pass-1202b` (0 keys) keeps this pass's creates apart from B2464's `records-pass-1202`.

## Q-questions for Tuesday (each with a default)
- **Q1 Slots.** Kit defaults: JIRA DRY, CREATE NONE, COMMENT NONE, MOVE NONE, RECORDS HOLD, REC-MERGE HOLD. **Recommended: JIRA WRITE, CREATE ALL, COMMENT ALL, MOVE 360, RECORDS WRITE, REC-MERGE FF.**
- **Q2 MOVE 82?** Default: **no (MOVE 360 only)**. The reviewer's condition on Q6 ("Confirm privacy/legal periods before production") is still open, and the Done rule is written for merged work. Add 82 if you read Kam's "keep everything (no build)" as closing the question.
- **Q3 File the supplier-books Epic now?** Default: **yes (NEW 3)**. Card option a says "Tuesday tickets the supplier books as an epic". Your 13:53 note said the epic was owed "when Paul's rate cards arrive"; the kit files the epic now and each book's ticket when its rate card arrives. Set CREATE 1,2 if you prefer to wait.
- **Q4 Bracket substitution in verbatim quotes (D3).** Default: **accept**. The alternative is to paraphrase his words, which loses verbatim.
- **Q5 The six deferred proposals and the MPSCALC-76 note:** owed row [B2496-OWED-3]. Default: **owed, not written by R390**.
- **Q6 Commission correction:** M182 is now at 9af7263f (M183 round 2), gate B2462 GO, and B2495's names card should cite that head, not a2cb2fd3. Default: **the kit's owed row has no sha, so nothing in the kit changes; tell B2495**.
- **Q7 Launch window and hard stop:** yours to set (no value written).

## UNMEASURED
- Kam's own send of the draft to Paul (inferred from his 14:07 relay only).
- Paul's own reply text, and the CP-001/CP-002 documents (relayed via ANALYSIS.md; not opened).
- The Q1 27 book counts (352/309/250), which are the analysis's.
- MPSCALC-360's MOVE reading (the coordinator's, under Done rule reading (d)): drafted, not ruled.
- I did not run the Done transition's read-back, any write path or any helper selftest (the seat's).
- Code-scanning alert listing frame (see facts).
- The frozen texts were not posted to a fake transport. Only the scanner and the hashes ran.

## Outside the fences (disclosure)
- **Reads outside the project:**
  - Tuesday's daily note 2026-12-02, lines 214-232 and 312 only, by grep/awk.
  - `fleet/state/s361/` (4 small files).
  - `0_Brain/dashboard/data/` listing.
  - `grep -l` of the card id over `decisions.json`: it printed only the filename, and I did not read the file further. That bypasses the "show only" route in spirit; I disclose it.
- **A recursive grep over the whole briefs folder** went into the large `*_verify` scratch trees and timed out after 120 s. I stopped it with TaskStop; it read only.
- **`kam_rulings_today.sh`** was run with `KAM_READ_MARKER` set to my scratch path, so it wrote only `d2496/kam_read_marker_d2496` (Tuesday's `kam_read_tuesday` was not touched).
- **Network:** GitHub GETs and Jira GETs only, through my own GET-only reader (`d2496/jget.py`, credentials read by name in-process and never printed). The code tarball and the package-lock were fetched into my scratch folder.
- No write anywhere but the kit, its sidecar, this report and the d2496 scratch.
