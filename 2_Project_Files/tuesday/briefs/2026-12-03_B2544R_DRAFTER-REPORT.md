STARTABLE: YES WITH the seven open slots stamped (STAMP, QUESTIONS, JIRA, MODEL-AND-LEVEL, RECORDS, HARD-STOP, PANES), the three MEASURED slots re-read (PREDECESSOR, RULINGS-NEW, MAIN-AT-STAMP), and Q15 checked first: X220 and X221 were READY (not landed) at 15:58; if either lands before the stamp, a v3.1 is needed

# B2544 lane R: OXPd records kit R396 v3 (supersedes B2523B v1 and B2526 v2 of R392), drafter report

Drafter: read-only, Opus, commission B2544 lane R, for Tuesday s371. First `date` printed `Thu  3 Dec 2026 15:39:33 AEDT`. Last check: `stamp_check` at 16:00 (120 claims, 120 measured, rc 0).

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R1_SEAT-R396_oxpd2-records-v3.md`
  - 756 lines, 190163 bytes, 0 bytes above 126, sha256 `a85e1e63e423c5ee6749192f706488c6c1607e2380dd546b3fe0512009a190b5`.
  - Sidecar `.measured`: 120 lines (36 are named as fence/path literals with their kit count), sha256 `687e49dc...`.
  - `grep -c -E '_{4}'` prints 8 (seven slots and READ-WHOLE).
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2544R/` (board and rulings prints, seven card prints, coordinator rows and daily lines, GitHub JSON for PRs 149 to 154, the 7618be4a run and four job logs, main files under `main/`, Jira JSON, `kit_tpl.md`, `build3.py`, `sidecar3.py`, `frozen_table.txt`, `checks.json`, `stamp_check.out`).

## BLUF
- **The records have not moved since R391.** All 7 pins and history.md equal v2's values (15:40:00). Records stand at C-226 and items 1 to 294 (187 open, 107 ticked). No `.tools/*r39*` folder exists except `b2501-r391`. No R396, B2544, B2526 or B2523B file exists in the project's Briefs.
- **Main is `7618be4a`, 0 open PRs, 14 squash commits since `8221dd32`** (compare: ahead 14, behind 0). The six afternoon merges each read 7 of 7 success. The six heads each have CodeQL "No new alerts". Push run 47033184939 job logs: `total: 4639` on both legs, skipped 4 / 21, failed 0, GUARD 40 / 41 (38 / 39 oxpd1), `Ran 146 tests`, FLOOR 146, `RULES: clean (1081 files)`, CELL-WATCH 0.
- **The kit writes 19 C-entries (C-227 to C-245 expected):**
  - his words: C-GRAPH, C-UP, C-UP2, C-AUTH, C-DEV16, plus two new entries: C-DEVCODE (the 10:37:29 tap) and C-LATER (10:37:10 and 13:51:36, the MVP target);
  - the two M577 tests and security doc v0.2, by delivery only: C-PRINTURI (new);
  - one entry per landing: C-L141, C-REL, C-L143, C-APPS, C-L148, and new C-L149 to C-L154.
- **BACKLOG:** 4 ticks (84, 199, 272, 293, the same as v2), 5 notes (BL-NOTE-290 re-drafted), and 11 new items, 295 to 305:
  - N1: what the Server work left open after PRs 143 and 152;
  - N2: the release guard (v2's item);
  - N3: panel texts after PRs 141, 149 and 153;
  - N4: the Lab cells cancelled under load;
  - N5: architecture rows F43 and D19;
  - N6: Mailflow README line 63;
  - N7 to N10: PRs 150, 151, 153 and 154;
  - N11: the keychain diagnosis (B2536). It is a record only; the seat touches no keychain file.
- **Also:** the register's DEV-16 row and section (as v2), one history entry with marker `the landings of pull requests 141 to 154 recorded`, and six Jira comments behind the JIRA slot (v2's five, with J-1 and J-75 re-drafted, plus J-6 on OXPD2-6).
- **Checks the drafter ran:**
  - Project scanner (a cmp-equal copy): `scan_record` 0 problems on 292 record lines and `scan_jira` 0 on 21 Jira lines. All 10 controls fired and a clean line passed. No byte above 126 and no leftover fill.
  - His quotes: 18 of 18 EQUAL to the board. Control: one added character reads DIFF.
  - Coordinator quotes: 3 of 3 FOUND. Control: each reads 0 with one character changed.
  - Card literals: 20 of 20 found in a card print and in the kit's text.
  - REG-OLD equals register line 34.
  - PRIOR WORK: (a) 0 hits over 48 whole filled texts (control: REG-OLD found); (b) every literal reads 0, and its controls read 1 or more.
  - P-R: every literal counts 1 or more, and the nonce reads 0 in rows 1 to 26 and 31 to 43.

## Partition (STOP-class)
- My OWNED paths are the four records files, the lane folder `.tools/b2544r-r396/`, my STATUS and HANDOVER, and six Jira comments. Each live kit's OWNED list has 0 paths in common with mine:
  - X219: libraries and their tests;
  - X220: Panel README, SharePoint README and `BrowsePage.cs`;
  - X221: two build tests and the ci.yml FLOOR line.
- Each of the three says "No history.md entry, even at wrap: STATUS only" and rewrites no records file (read by grep).
- Lanes K and F of this commission are code kits under `src/**` and `tests/**`, so they are disjoint by folder.
- **Since drafting:** the X220 and X221 panes closed. Their STATUS files read READY `3a8f77a0` and `f4f6291d`, not landed (Q15).

## D-decisions (drafter's; each a default under a Question)
- **D1. v2's frozen texts.** 18 are carried byte for byte. 12 are carried with asserted one-hit edits, listed in `build3.py` MODS:
  - C-GRAPH: v0.2 delivered; the sign-in change built by PR 152.
  - C-UP2: X213's result points to C-PRINTURI; the NOT-settled sentence is re-drafted; "had not replied" becomes "no later word answers by name".
  - C-L143: M1, M2 and I2 are closed by PR 152.
  - C-APPS: the texts are corrected by PR 149.
  - C-L148: F1 is corrected by PR 149; owed item N7 becomes N6.
  - BL-TICK-84, -199 and -293: their pointers move to PRs 152 and 149.
  - BL-NOTE-291: line 76 of the README stands.
  - BL-I4: the base is now 7618be4a.
  - BL-I7 becomes BL-I6.
  - J-75: adds the no-store 500 from PR 152.
- **D2. v2's N6 (the sign-in .default) is dropped.** PR 152 built it: `LibraryWiring.cs:157` holds `ExtraScopes = [GraphDefaultScopeOf(options)]` at 7618be4a.
- **D3. Item 290 is not ticked** (Q2). PR 149 fixed `PanelShell.cs:7` and the Not built lines. The States README at 7618be4a still reads `The other ten carry the shell's own header` (line 15), and that is the item's third part.
- **D4. One owed item per landing** (Q11), not one per finding.
- **D5. OXPD2-6 gets the UP comment** (J-6). It is "[Phase 4] Universal Print: the work that needs no printer", Backlog, with 0 comments. No other UP ticket fits better: OXPD2-18, -48, -49, -81 and -85 were read by summary only.

## Q-questions for Tuesday (default first; all also in the kit)
- Q1: JIRA WRITE gives six comments, NONE gives none. The slot decides.
- Q2: tick 84, 199, 272 and 293.
- Q3: rows F43 and D19 are not edited.
- Q4: both double-tap rows are quoted.
- Q5: the two first names are quoted as typed (C-209 precedent).
- Q6: N4 is a class item.
- Q7: v2's N1 is re-drafted and its N6 dropped.
- Q8: the bounded 30-minute re-read of check-runs.
- Q9: 10:08:26 gets one unquoted sentence.
- Q10: C-PRINTURI is one entry.
- Q11: one item per landing.
- Q12: the afternoon rows that are not this project's get one sentence in C-LATER.
- Q13: N11 is filed now.
- Q14: 13:51:36 is read as a target, not a ruling.
- **Q15 (act first):** if X220 or X221 lands before the stamp, re-draft (v3.1) N2 and N3 and add the P-G rows.
- **For the stamp, not in the kit:**
  - After READY, `--delivered` is owed for:
    - the permissions card (C-227);
    - the client-CA and AuthSuite cards (C-231);
    - the DEV-16 card (C-232).
  - The UP and device-code cards already carry delivered marks.

## Chain inputs (each produced earlier or at BASE)
| step | inputs | produced by / exists at BASE |
|---|---|---|
| 0 | kit, project files | BASE |
| 1 | helper, scanner copy, scratch copies | step 0 |
| 2 | SOURCES 1-43, pins, GitHub, Jira | BASE (rows 33-35 and 43 are fixed extracts in drafter scratches; row 26 may still be appended to) |
| 3 | fills.json, frozen texts | step 2, kit |
| 4a | filled C texts | step 3 |
| 4b | filled BACKLOG texts | step 3 |
| 4c | REG-ROW and REG-SEC with `<<CL-DEV16>>` | step 4a |
| 4d | comment bodies | step 3 |
| 4e | HHMM, comment ids or the slot JIRA | step 4d, `date` |
| 5 | every sha256, ids | steps 4a-4e |

## UNMEASURED / NEVER RUN
- **Never run on a real output:**
  - the PART 1 to 3 proofs (splice, by-position revert, register proof);
  - the seat's helper `b2544r.py`, including its HOLD J and HOLD G refusals;
  - the history build.

  These are the mechanics of R391 and v2, unchanged except for the new counts (19 entries, 11 items, 6 comments). A failure the seat can trace to the kit's wording is a STOPPED question.
- **Relayed, not read at source by me:**
  - each review's own line numbers;
  - the 23327 keychain files and the crash details (from B2536). I did not touch the temp folder;
  - "re-run on the current main before merging" (from Tuesday's daily lines).
- **Not read:** the security document v0.2 body (only CHANGES.md is hashed) and the B2527 PLAN.
- **Not checked by the drafter:** whether the M577 results' wording matches the security doc.

## Outside-the-fences disclosure
- **How the kit was written:** by program, as v2 was. The template `kit_tpl.md` was written with the Write tool. `build3.py` then assembled it, filled the tables and placed the frozen table. Five small fixes went in by `os.replace` with one-hit asserts: 17 became 18, Q15, the QUESTIONS slot range, "Kam's" became "the product owner's", and a P-R literal was cut to `Security doc v0.2 to`.
- **How the sidecar was written:** `stamp_check --init`, then `sidecar3.py`, then two `printf` lines appended for the Q15 literals.
- **Files written outside the scratch:** only the kit, its sidecar and this report.
- **Reads:** GitHub `-X GET` and `gh run view --log` under OXPd's GH_CONFIG_DIR. Jira GETs through a copy of v2's `jget.py`, with the token kept in-process. `decision_queue.sh show` for seven ids. `kam_msgs.sh` and `kam_rulings_today.sh`. The `chat_tuesday.json` read only.
- **Hook:** one command was refused for an unquoted `=====` separator and was re-issued. No project write, git write, Jira/GitHub write, card change, mail, board post, device, Azure or browser action.

DONE B2544R: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544R1_SEAT-R396_oxpd2-records-v3.md
