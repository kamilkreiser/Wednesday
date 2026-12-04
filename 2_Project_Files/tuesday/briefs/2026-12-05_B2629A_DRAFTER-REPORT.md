STARTABLE: yes — kit B2629A (seat R414) SUPERSEDES B2624A and records PRs 183 to 187, the 330 placement, Kam's two 12-05 rulings (C-281 font, C-282 tokens) and the B2630 sweep items; prototype selftest 56/56, check OK, build OK against live sources; stamp_check exit 0 (93/93).

# B2629A drafter report (commission B2629, lane A, OXPd records OR3: B2624A widened)

**SUPERSEDED: kit B2624A** (`2026-12-05_B2624A_SEAT-R413_...`, 71472 bytes) was not modified or deleted. Never launch both. B2629A's REFUSE 2 stops the seat if a `.tools/b2624a*` lane exists.

**Differences from the relayed scope (my reads at source win):**
- **Records pins did not move.** CLAR `953740fd`, BACK `a45980a8`, HIST `ab381370` equal B2624A's pins at 10:36:30, mtime 06:47 (R409's write). Nobody wrote them after R409.
- **The three landings are as relayed:** 185 = `bf950869`, 186 = `d515a971`, 187 = `bc60ff07` (= main). One difference: **187's merge tree `b64890bc` is NOT its head's tree `0dd04f7d`.** Its head was made on bf950869 and squashed onto d515a971. The tool checks this both ways, and C-L187 says it.
- **Lane G (186) closed no owed item.** Its FOR RECORDS line touches item 225 only ("still owed"), and FOR TUESDAY reads "Fixed: nothing outside this lane". So 225 gets a note and nothing is ticked.
- **Gate B2625 m2 was applied at the merge.** The squash subject reads "such as a trigger under on: above the jobs block, so that trigger's lines are never read as a guard". The PR title still has the old wording. The tool checks the subject.
- **B2630 sweep (Tuesday's mid-task addition).** I verified each item at bc60ff07 and my reads differ from the sweep:
  - 195 is a full TICK, not "in part": `Oxpd1Client.cs:343-345` and README `:155-157` meet both halves.
  - 224's second half (the logging rule's shapes) is now met at Server README `:548-553`, so 224 is TICKED.
  - 152 is NOT fixed for its own shape: a folder that is listed but not entered still reaches `LabFiles.cs:457-459` `continue`. It gets a note.
  - 85, 267, 277 and 290 get NO new record. The part the sweep names was already recorded by an earlier pass, and the rest of each is unmet.
- **Seat id R414 was free:** `grep -c R414` printed 0; the control R413 printed 2.

## BLUF
- **Kit:** 108923 bytes. Sidecar: 93 lines, `stamp_check.py` exit 0. The seat reads about 125 KB.
- **CLARIFICATIONS:** 8 entries, C-281 to C-288 (FONT, TOKEN, L183, DOC330, L184, L185, L186, L187).
- **BACKLOG:**
  - **13 ticks:** 11, 23, 195, 221, 224, 285, 317, 322, 325, 327, 328, 329, 330.
  - **10 notes:** 27, 152, 225, 270, 274, 295, 297, 302, 309, 311.
  - **8 new items, 331 to 338:**
    - N1 to N4 are B2624A's.
    - N5 is Kam's HP Forma action.
    - N6 = B2625 m1 + m3 + I2.
    - N7 = B2628 m1 + I1.
    - N8 = B2628 I5 + the X264 FOR RECORDS line on the Server README sentences.
- **Jira under WRITE:** 1 create assigned to Kam, plus 5 comments (OXPD2-6, 90, 93, 24, 25). J-24 now also carries 325's close and N6.
- **Card deliveries:** font card `datasec-oxpd-panel-font-1205` → **C-281**. Token card `datasec-oxpd-token-custody-1204` → **C-282**. The numbers are filled from n = 280; the check STOPs if n moves.
- **Combined tree (my read):** main bc60ff07, push run 47447549729, all jobs success. 4985 tests on each leg, 0 failed; rules 1125; unit 160/160. That is 4952 + 9 + 24 and 1122 + 1 + 2.

## Facts re-measured (instrument, control)
- **PRs** (gh GET, 10:36:40 to 10:44:47):
  - 185: `bf950869`, parent 4baca52d, head 638b1acb, 3 files, +61/-10, trees equal (ba8158bb).
  - 186: `d515a971`, parent bf950869, head f6f420c8, 3 files, +258/-13, trees equal (21ac6fde).
  - 187: `bc60ff07`, parent d515a971, head 9fb1394c (whose own parent is bf950869), 3 files, +913/-2, trees differ.
  - Each merge: 7 of 7 check-runs success. For bc60ff07 they were in progress at 10:36 and success at 10:44.
  - Each head: 12 of 12 runs, CodeQL "No new alerts".
  - Open PRs: 0. Pull 188: 404 (the control).
  - Open code-scanning alerts on main: 0.
- **Main's push run job logs** (`<d>gh/logs/`): linux and windows each read `total: 4985` x2 and `failed: 0`. `CELL-WATCH` and `GUARD: G` read 0 in all four logs. The control `GUARD: clean` fired twice per leg.
- **Main d515a971** (run 47446180282): 4961 tests, rules 1123.
- **LINE_FACTS:** 84 lines at bc60ff07. B2624A's 31 lines all still hold (they moved from 4baca52d; only ci.yml changed, at line 253). 20 are for PRs 185 to 187 and 33 for the sweep, including all 8 PageScan copies. The tool's prototype check printed `lines 84 hold`.
- **His words:** `kam_rulings_today.sh 2026-12-05` at 10:39:31 printed the same 4 rows, none after 07:31:01. B2624A's saved reads S1 to S4 (`<d0>`) still hash equal and are used in place.
- **Jira** (GET, 10:39): the comment totals on all 5 issues are unchanged (OXPD2-6 3/41751, 90 1/41754, 93 1/41662, 24 2/41753, 25 2/41719). The label holds 10 issues. `text ~ "Forma"` finds 5 issues, none of them an action ticket.
- **Panes** (10:39:35): `%0 tuesday`, `%1481 Datasec/MPS-M190` and 4 unnamed. No OXPd pane, so no OXPd build seat is live.
- **Scanner:** the tool's build scanned 154 record lines and 18 Jira paragraphs, 0 problems. It uses a copy of the project's own `.tools/b1785/b1785.py` (S21 `5e766b28`).
- **Prototype runs** (B2629A_LANE and B2629A_KIT set, so no write is possible):
  - selftest: `SELFTEST: 56 cases, 0 FAIL`
  - check: `CHECK OK: n 280 m 330 X 137; sources 19 equal; rulings 10 verbatim; P-S 5 READY; P-G 5 equal; lines 84 hold; ...`
  - build: `BUILD OK: CLARIFICATIONS 057202dbb55e (C-281 to C-288); BACKLOG probe 8797c480fd5f ...`
  - The BACKLOG diff count is 33.
- **The tool** (S20): `b9e6a50e30d72828...`. It is a copy of b2624a.py, widened:
  - 5 PRs, each with a tree check, plus a check on 185's squash subject.
  - 19 sources, 84 LINE_FACTS, 13 ticks, 10 notes, 8 new items.
  - 7 new selftest cases (PRIOR on the new literals, the tree check and the m2 check, each with a control that fires).

## Chain step inputs
The same as B2624A. The table is in the kit (### Chain step inputs). Every input exists at BASE or is made by an earlier step.

## D-decisions
- **D-1, 317 against R409 (commission item 10):** TICKED (Q3). R409 kept 317 open for F4 (`BACKLOG.md:2442`). The item's own text puts F4 only in its Symptom, as information on landed behaviour (`:2437`). Its Why deferred names F1's remedies and "this item stays open until one lands" (`:2438`). PR 179 landed both remedies (R409's note; `CloudDeviceTokenHolder.cs:314-316`).
- **D-2, the 186 m1 correction:** a line in C-L186 and in the note under 225. X265's STATUS is never edited, and no new item is made (the gate asks for no code change).
- **D-3, the held tenant-write kit:** written as "the held work that makes the Microsoft sign-in live by a write to the tenant stays held". No seat id goes into the records.
- **D-4, 221:** ticked, with a caveat. The item's Why deferred says "a dot only in an asset's file name", but the landed rule allows a dot inside any segment (the same as the states' rule, C-223). Every shape the item names is refused by a named row. The Closed line says this.
- **D-5, Jira:** no new issue is commented. Items 225 and 270 name no Jira issue. The Jira tickets of the sweep items (OXPD2-71, 73, 89) are left to a later pass.
- **D-6, the cited sha:** every "at main" in the texts moved from 4baca52d to bc60ff07. The tool shows each cited line holds there.

## Q-questions for Tuesday (defaults assumed in the kit)
The kit has Q1 to Q17. The ones that matter most:
- **Q3:** tick 317.
- **Q12:** tick 325.
- **Q17:** the sweep, especially the caveated tick of 221 and full ticks of 195 and 224.
- **Q14:** the 186 m1 placement.
- **Q1:** JIRA WRITE.

Leaving 221, 317 or 325 open means re-drafting that T-text as a note. That is a re-draft, not a slot change.

## UNMEASURED
- Totals and mutant counts of the landings in the C-entries are RELAYED from the gates. The combined 4985 is my own read. The tool does not re-read job logs.
- Whether a run folder of mode 0400 lists but cannot be entered under .NET on macOS (item 152): read from the code only.
- The parts the sweep left unread for 297 (the OneDrive switch-off sentences) and 311 (the hub README H3/H7 wording, H07, the unused helper): the notes say "not read by this pass".
- Jira's create answer and its read-back: tested with a fake transport only, as in B2624A.

## Outside the fences (disclosure)
- **Placement:** the kit was placed with `cp -n` from my assembled scratch file, not with the Write tool (as B2624A did); the content is my own. The sidecar was filled by my script with `os.replace` beside it.
- **Reused files:** I ran the B2624A drafter's `mktable.py` read-only, and copied it and its `jq.py`/`jget.py` into `<d>tools/`.
- **No card read:** no `decision_queue.sh` call; the card prints are B2624A's.
- **Writes:** nothing was written in the project, Jira or GitHub.
- **Read-only calls:** `gh run list` (named by the commission) and the job-log GETs (`gh api -X GET .../actions/jobs/<id>/logs`).
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s406/d2629a/`.
- **Refused:** one Bash call, by the zsh `=word` hook, before it ran; I re-ran it with another separator.

LAST READ: Sat  5 Dec 2026 10:53:26 AEDT
