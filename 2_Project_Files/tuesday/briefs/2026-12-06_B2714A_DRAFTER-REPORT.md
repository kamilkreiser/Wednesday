STARTABLE: YES - kit B2714A (seat R429) writes C-328 to C-330 (pull requests 211, 212, 213), ticks 377 380 381 363 365 371 (each only where its text holds at main), a note under 364, new owed 386 387 388, one history entry; no Jira; selftest 135/0 in 2 prototype lanes; stamp_check 84/84, rc 0.
SEAT READ LIST: 84946 bytes in all = `<project>/CLAUDE.md` 12166 + the kit 72780 (`wc -c`). Nothing else is read whole. Optional: C-327 by range (13 lines). A STOP can send the seat to a source; THE SOURCES gives each file's bytes and the line range to read.

# B2714A DRAFTER REPORT (commission B2714, lane A, Tuesday s451)

Drafted on 2026-12-06 from 12:39:05 to about 13:01 AEDT by an in-session read-only drafter (Opus). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s451/d2714a/` (`<d>`).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2714A_SEAT-R429_oxpd2-records-prs-211-212-213-gate-findings.md`, 72780 bytes, 341 lines, sha256 `e30a15a7e50a2944af346cdcc93ebda1962be67a953c980af55260efbef7c10e`. Its last line is `READ-WHOLE-BY-TUESDAY: ____`. `grep -c -E '_{4}'` gives 9: the eight Stamp slots (STAMP, RULINGS-NEW, QUESTIONS, RECORDS, BASE, MODEL-AND-LEVEL, HARD-STOP, PANES; there is no JIRA slot) plus the READ-WHOLE line. The sidecar `<kit>.measured` sits beside it: 84 lines, 0 TODO.
- Tool: `<d>seat-tools/b2714a.py`, 1460 lines, sha256 `28f43138e8d3735eeb6a83b9061f00d8abdb2a4e7239809a43ee2d2265697aae`, 0 bytes above 126. It is built from the **B2708A tool**, which was the commission's FORM: its records half, the fixed rows read at main and at main now, the state, the order, the proofs and the scanner. To that I added the **landing reads of the B2700A tool** (R427's `pr_facts` and fake runner): merge, head, clock, the squash's parent and tree, 7 check-runs, and the push run. I also added the head's parent and the file and line counts. **The Jira half is removed entirely**, along with the documents pass and the card reads. Two things are new: `moved_paths`, which runs when main moved and names the paths changed since d1092ee0, the ones this tool reads and the sign-in lane's; and a computed `NOTES-AS` fill. The originals under `s448/d2708a/` were read and copied from, never edited.
- Order: CLAR (3 entries), BACK (6 ticks with Closed lines, a note under 364, new items 386 to 388 after 385), HIST (one entry, 10 lines). No JIRA step.
- **Jira: none.** R428's form has no per-landing Jira comment rule. Its one Jira write was OXPD2-55's attachments under C-82, which applies to new Word and PDF files, and none of the three landings made one. R427's landing pass had no Jira write either (Q9).
- **Size: one seat, no split.** R428 ran the same shape plus a Jira step in 2 minutes of tool commands. My prototype write sequence ran in about 30 seconds.

## Facts re-measured (instrument, at the time)
- **Main** `d1092ee0e869ce6820fd746536c2cf9b2f173810` at 12:39:17 and again at 12:59:54 (`gh api -X GET .../commits/main`). Open PRs: 0 both times. This equals the commission's fact.
- **PRs** (GET 12:39:17 to 12:41:27). All three show `merged true`:
  - 211 = `5383cd63` (11:06:59 AEDT), from head `7635661b`.
  - 212 = `2bc821b2` (11:15:27), from head `2ad986ee`.
  - 213 = `d1092ee0` (12:08:34), from head `1e4e87cd`.
  - The squash parents chain 5ba45756 -> 5383cd63 -> 2bc821b2.
  - Trees: 211's equals its head's, 212's does not (head made on 5ba45756), 213's does (head rebased onto 2bc821b2).
  - Each squash has 7 check-runs, all `completed success`, three of them CodeQL analyses. Push runs 47586017374, 47586782149 and 47591518309 are all `completed success`.
  - Files: 211 has 1 (+6 -2), 212 has 10 (+514 -27), 213 has 3 (+160 -2).
- **Pins** (`shasum -a 256` right after `date` 12:39:23): CLAR `b44dd19a18af1692`, BACKLOG `f627ea7bec6e65a2`, history `63e355b0284dd3ec`. These equal the commission's pins and R428's after-hashes (its STATUS `## Records`, lines 50 to 52). Re-read at 12:59:54: unchanged. C-1..C-327 are gapless. Owed items 1..385 are gapless, with 195 ticked. **Next C-328 and owed 386** (the commission's guess holds).
- **R428's after-hashes vs R428's report:** its READY `05111729...` and its manifest lines are equal to the pins.
- **Builds' STATUS last lines:** `READY B2706A-X301: 7635661b...`, `READY B2701A-X298: 2ad986ee...`, `READY B2706C-X303: 1e4e87cd...`. Each FOR RECORDS was read; THE ITEMS and the C texts follow them.
- **Gates:**
  - B2709: `GO WITH FINDINGS`, Minor F1 and F2, Info I3 and I4.
  - B2710: `GO WITH FINDINGS`, Minor F1, Info F2 to F4.
  - B2713: `GO WITH FINDINGS`, Info I-1 to I-5.
  - Each verdict's last line, findings headings and counts are SOURCE_HOLDS that the tool checks.
- **Owed items at main d1092ee0.** I read the raw GETs, saved as 13 files under `<d>gh/raw/`, and every line pointer was printed by `grep -n` or `sed -n`:
  - 377: the docstring at 22-26 and the row at 588. The file's sha256 `e069c286` equals X301's prediction.
  - 380: UP12 at 360 and UP13 at 383.
  - 381: PanelRoutes 125-126, UniversalPrintPaths 7-8, UP README 46-49.
  - 363: SharePointRoutes 458-462. The file's sha256 `31f5143c` equals X303's AFTER.
  - 365: SP09/10/11 at 364/399/419.
  - 371: SP14 at 295.
  - 364: the first half is at 34-35; the second half, ScanRoutes.cs:627, is unchanged (not in PR 213's files).
  - All hold, so the defaults are to tick 6 and note 364.
- **Sweep row:** sweep B2705 has no R429 row. Its "To R428" list names "the records lines of each lane above when it lands" and the X298 and X299 new owed lines. Those landings (SP3 = PR 213, OXR5 = PR 211, X298 = PR 212) are this pass. The sweep's MEASURED lines for 363/364/365/371 (SharePointRoutes :34-35, :457, :529, :303, :312-316, cells :248) were at 5ba45756 and have since moved. I re-read every line at d1092ee0 (above) and did not rely on the sweep's marks.
- **BACKLOG searches for the new items** (`count_ci` on the pin; control `OXPd` 732):
  - `windows":` 0, `double quote` 1 (item 22), `JOB_KEY` 1 (377).
  - `listed twice`, `repeated id` and `asked twice` 0 each.
  - `significant digit` 2 (363), `SharePoint app README` 5 (items 362 and 370, both ticked).
- **SharePoint app README at d1092ee0:** `significant` 0 lines, `1900` 0 lines, with control `limits` 1. So I-3 holds: the README does not name T02's cases.
- **Panes** at 12:52:58: `%0 tuesday`, `%1659 Datasec/OXPd2-X304`, and unnamed `%1519 %1520 %1660 %1661`. At 12:59:54 they also included **`%1662 Datasec/OXPd2-X306`** (lane C's seat id) and unnamed `%1663 %1664`. No OXPd2-R pane either time.
- **X304** STATUS last line at 12:59:54: `WORKING: Step 9: pushed 464b1315; hosted run waiting`. It has not landed.

## What I ran
- **Prototype lanes** (`B2714A_PROTO`), against copies of the live records:
  - `proto/final` (RECORDS WRITE) ran selftest, check, build, write CLAR / BACK / HIST (each followed by check and build, printing "BUILD AGAIN: EQUAL") and manifest. It then confirmed the refusals: a second `write HIST` gave `STOP: HIST already written`, and `write JIRA` gave `STOP: write what? CLAR, BACK or HIST`.
  - On `proto/final`, three `cmp` checks each gave rc 0: the CLAR prefix, probe vs CLAR, and probe vs BACK.
  - `proto/hold` (RECORDS HOLD) ran selftest, check and build. `write CLAR` gave `STOP: write refused: slot RECORDS is HOLD`.
  - An early stub lane `proto/_quarantine/p0` was moved aside, not deleted.
  - Every selftest printed `SELFTEST: 135 cases, 0 FAIL`.
  - Using `grep -c -F -x` with the backticks, the kit's CHECK OK line and BUILD OK line each match the prototype's lines once.
- **STOP-class controls fired on prototype output (selftest):**
  - The frozen table, and every source line, plus a planted NO GO.
  - The verdict lines quoted in the three C texts.
  - The PR reads on a fake runner, with each of these refused or WAITing:
    - another squash parent or head parent;
    - a tree equal or unequal against the draft;
    - another file count or head;
    - a check-run in progress (WAIT), a failure, or 6 check-runs;
    - a push run in progress (WAIT) or failed.
  - 9 line plants at d1092ee0 (STOP).
  - A SharePoint README already naming the limits (STOP).
  - **Main moved with 381's literal gone**: 381 becomes NOTE NF-381 and the history names it; the other five are ticked; the probes are proved.
  - **381's lines moved 40 lower** (as X304's EntryAsync change above them would): still holds, read at line 165.
  - `moved_paths` on a fake compare (PanelRoutes.cs is read and is the sign-in lane's), and a non-descendant main refused.
  - CLAR order, duplicate and byte proofs.
  - Misplaced Closed lines and notes, ticks not made, the note ticked, and items not named ticked (314 324 367 379).
  - The [x] count, new items 386/387/388 ticked, and their order after 385.
  - Already ticked items, 8 last lines, 3 search plants, 6 PRIOR plants and the control.
  - Scanner rules: an underscore name, a card id, IPv4, a coordinator path, and a person's name in history.
  - State, order (including JIRA refused), atomic write, BASE, and the date/lane/HOLD case.
  - "the tool holds no Jira code".
- **Build output:**
  - CLAR probe `7550d4701f81`: C-328 at 3978, C-329 at 3988, C-330 at 3998.
  - BACK probe `813db185c7d1`; history probe `23f20bcddc7c`.
  - 65 record lines scanned with 0 problems by the project's own scanner (`.tools/b1785/b1785.py` copy, sha `5e766b28`) plus the card-id and IPv4 rules.
- **Disjointness:** `<d>gen/disjoint2714a.py` (output `<d>gen/disjoint.out`).
  - X304's 6 paths are its round-1 branch `b2702a/x300-signin-on-app-open-rb1` by compare GET, plus `PanelDevices.cs` from its kit.
  - Against R429's 3 owned records paths: 0 shared.
  - Against the 13 files the tool reads: 2 shared, `PanelRoutes.cs` and the Server README. The Server README is read at d1092ee0 only.
  - Controls: a planted `BACKLOG.md` fired, and a planted `SharePointRoutes.cs` fired.
  - Note: the rb2 branch does not exist on origin yet (GET 404). X304 pushed `464b1315` to its own branch; its kit's Step 7 names the same five `M` paths plus the round-1 files.
- **stamp_check and the sidecar:** `stamp_check.py --init` gave 84 TODO. `<d>gen/sidecar.py` filled them (temp file + `os.replace`). `stamp_check.py <kit>` then reported **84 claims, 84 measured, rc 0**.
- **Kit scans:**
  - Names, by the project scanner's NAMES list (9 names) and underscore-aware: 0 hits. The `_by_<name>_` control fired.
  - Card ids: 0 (control fired).
  - Bytes above 126: 0 (control 2).

## What I did NOT run
- No Jira request.
- No `decision_queue.sh`.
- No board reader.
- No az, build or test.
- No git verb in a project repo. GitHub was read only by `gh api -X GET`.
- No write in the project, GitHub or Jira.
- The `NOTE MAIN moved` print was never produced by a run, because main did not move. Its form is quoted from the code, and the kit says so.

## D-decisions
- **D1: the base tool.** I used B2708A (the FORM) plus B2700A's `pr_facts`, because the landing reads the C texts cite are R427's, and R428's tool has none.
- **D2: one C-entry per landing**, each in the house form of C-316, C-317 and C-319/320: the landing, then the review, then its findings, then Tuesday's reading.
- **D3: tick each row where its text holds**, decided by the seat's own read at d1092ee0 and at main now. A NOTE is written otherwise.
- **D4: owed 364 is a fixed NOTE.** Its first half landed; the second half, `ScanTarget.ListId`, sits in ScanRoutes.cs, which was a STOP path for X303.
- **D5: finding calls.**
  - B2709 F1+F2 go into one new item, 386.
  - B2710 F1 becomes new item 387.
  - B2713 I-3 becomes new item 388.
  - B2713 I-4 is a note in C-330 only. It concerns a kit's line citations, not the project.
  - The remaining findings (B2709 I3 and I4, B2710 F2 to F4, B2713 I-1, I-2 and I-5) are notes.
- **D6: X298's own new owed line** (no sign-in leads to the dialog; more than 1024 jobs release nothing) is carried as one sentence in C-329 and not filed. It is outside the closed list (Q8).
- **D7: the X304 landing is expected.** The tool re-reads the six rows at main now. Owed 381's PanelRoutes lines may move down, and the any-line read makes that not a note. The move is never a STOP by itself.

## Q-questions for Tuesday (each default is assumed in the kit; they are the kit's Q1 to Q9)
- **Q1:** 377 TICK.
- **Q2:** 380 and 381 TICK.
- **Q3:** 363 TICK on its second option (code summary). The alternative is to hold the tick until the README names the limits.
- **Q4:** 365 and 371 TICK; 364 NOTE.
- **Q5:** B2709 F1+F2 become one new item, 386. Alternatives: two items, or notes only.
- **Q6:** B2710 F1 becomes new item 387. The alternative is a note.
- **Q7:** B2713 I-3 becomes new item 388; I-4 is a note; I-1, I-2 and I-5 are notes.
- **Q8:** X298's own new owed line is not filed; it is one sentence in C-329. The alternative is a new item 389 for the 1024 bound.
- **Q9:** Jira NONE (there is no per-landing rule in R428's or R427's form).
- **9 Qs, 0 STOP-class. No split Q.**

## Stamp checklist items checked by the drafter
- **Item 11 (security surface: who else can call this with a value they choose?)** This is a records lane; no code is changed and there is no new input surface. The tool's inputs are:
  - the kit slots RECORDS and BASE (Tuesday's), each refused unless HOLD/WRITE or 40 hex;
  - GitHub GET answers, each checked against drafted values (STOP or WAIT otherwise);
  - the records files, which must equal their pins or this pass's own after-hashes, so another writer gives a STOP.
  - Outside the frame: another writer between build and write is covered by `atomic_write`'s re-hash; a moved source gives a STOP at check; a main that is not a descendant of d1092ee0 gives a STOP in `moved_paths`.
- **Item 13 (frozen rules against each other). Pairs checked:**
  1. **PRIOR's literals vs the texts that contain them** (`pull request 211`, `5383cd63`, `windows":`). PRIOR reads only the before-copies, so `check` re-run after each write passed (proto/final check rc 0 after CLAR, BACK and HIST).
  2. **BACKLOG_SEARCH vs the new items' own words.** Same reason; proven the same way.
  3. **The project scanner's S-COORDPATH (`/fleet/`, `tuesday/briefs`) and S-NAME vs every text:** 65 lines, 0.
  4. **"No other item touched" vs `prove_back`:** 4 plants were refused.
  5. **REFUSE 2's `B2714A` Briefs name vs Step 0's kit copy:** REFUSE 2 runs before step 5's copy. This is written into REFUSE 2 and checked against the order of Step 0.
  6. **"history entry at line 3" vs R428's entry, now at line 3:** the probe puts R429's above it and the proof removes it again.
  7. **REPO_COUNTS' SharePoint README `significant`=0 vs new item 388's premise:** a plant refused.
  8. **The tool's `order` (CLAR, BACK, HIST) vs the kit's text** that says no JIRA step: `write JIRA` is refused.
  9. **The commission's "landing names an expected MAIN MOVED" rule vs a records seat that has no rebase:** written as the read at main now plus a NOTE, with the disjoint result. There is no STOP, because X304 writes no records file.
  - No exemption was needed.
- **Item 14 (each REFUSE read as the seat will act on it, against a correctly stamped copy):**
  - REFUSE 1: a stamped kit prints `_{4}` 0 and passes. The kit says this explicitly; the B2712A inversion is avoided.
  - REFUSE 2: Briefs `B2714A|R429` 0 (control B2708A 2) and `.tools` 0 (control 1), so it does not fire on the good state, because it runs before the copy.
  - REFUSE 3: no OXPd2-R pane now, and build panes (X304, X306) are allowed.
  - REFUSE 6: env 0, so it passes.
  - REFUSE 7: the live files equal their pins now, so it passes.
  - None of them fires on the measured state.
- **Item 15 (the other live lane's paths, by program):** done, see the disjointness line under What I ran. X304's paths came from compare GET, not by hand, with planted controls.

## UNMEASURED
- Whether X304 (or lane B/C) lands before R429 runs. This is handled: rows are read at main now, with a NOTE and no STOP.
- The CHECK line's form with a moved main. It comes from the code, not from a run.
- Whether the Universal Print service ever lists a job twice. This is stated in item 387.

## Candidates (outside the closed list; not in the kit)
- X303's FOR RECORDS observation: two page mutants also turn landed SharePoint cells red. It is not recorded.
- The two 404 compares saved under `<d>gh/` (names `cmp_b2702a_x300-signin-on-app-open*.json`) are error answers for branch names that do not exist. They are not inputs to anything.
- Pane `%1662 Datasec/OXPd2-X306` appeared during drafting (lane C's seat id). It is not a bar for R429, but if lane C's kit is still unstamped, Tuesday may want to look at who launched it.

## Outside-the-fences disclosure
- I wrote outside my two files only in `<d>` (scratch) and the kit's `.measured` sidecar, which `stamp_check --init` creates and my script then filled.
- I placed the kit with `cp -n` from `<d>gen/kit_final.md` (`cmp` rc 0), after checking that the target was absent.
- I moved one early prototype lane within `<d>proto/` to `<d>proto/_quarantine/` (`mv -n`; nothing deleted).
- Reads outside the project (all named by the commission): DRAFTER_RULES, sweep B2705, commissions B2706 and B2687, kit B2708A and its report, the three VERDICTs, kit B2712A (owned paths, partition and STOP lines by grep), the stamp-checklist lesson, `model-routing.md:18` and `models_latest.json`. I read no ledger, scoreboard, `briefs_staged`, WEDNESDAY/FRIDAY tree, HPSM, NexusAI, MPS or Composer.
- One `gh api` call early on used `{owner}/{repo}` with no repo context; it resolved to another repository's main and printed one sha. Nothing was written, and I discarded it and used `repos/datasecau/OXPd_2` explicitly from then on.
- Hooks refused one Bash call before it ran: an unquoted `====`. It wrote nothing.
