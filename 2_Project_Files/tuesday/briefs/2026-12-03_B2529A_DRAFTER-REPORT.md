STARTABLE: YES (records kit R393, Jira comments plus records only; stamp_check rc 0 with 73 of 73 claims measured; 15 of 15 frozen texts scan 0 with the project's own scanner copy; safe defaults: JIRA DRY, COMMENT/MOVE NONE, WORDPACK NO, RECORDS/REC-MERGE HOLD)

# B2529A DRAFTER REPORT: MPS records and lifecycle wording (lane A of commission B2529)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2529A_SEAT-R393_mps-records-and-lifecycle-wording.md` (350 lines, 73562 bytes, ASCII only) + sidecar `.measured` beside it. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2529A/`. Drafter clocks: first `date` Thu 3 Dec 2026 10:16:04 AEDT, last read 10:29:51 AEDT.
**Form taken from:** `2026-12-02_B2496_SEAT-R390_mps-records-late.md`. It is the newest landed MPS **records** kit by `ls -t`: root main `0ea6ebac` is its commit. The newer MPS kits are build kits (B2506 M184, B2460 M183) or a landing folder (B2517L). Seat letter R follows that form.

## BLUF
1. **Shape: a records kit only.** Its writes are 6 Jira comments, up to 3 moves, 4 CLARIFICATIONS entries (C-207 to C-210 by program) and the BACKLOG, JIRA.md and history appends. The two code follow-ups are **not** in it.
   - Both are code-repository byte changes, but they are **comment-only**: `Lifecycle.tsx:19` and `QuoteEndpoints.cs:1345` at main `beef60e8` are the opening lines of the two `WORDS-PENDING B2435` blocks.
   - No test reads either line. `B2435` shows up in tests only as the describe name in `Lifecycle.b2435.test.tsx:18`, and the only marker-reading test, `WordsBlock.b456.test.ts`, reads the B445 markers.
   - A records seat never writes the code repository, and a build kit "with cells" for a comment edit has no red-first cell to give.
   - So they become owed row [B2529A-OWED-1]. My proposed texts are in Q6 below, for a small G3 build kit. That kit waits on your WORDPACK answer, because line 1345's truth depends on it.
2. **The entries:**
   - E1: MPS #235 landed (squash `7df6352c`, tree equal to the reviewed head's). Alert 12 is FIXED and alert 11 is withdrawn (HTTP 410).
   - E2: MPS #236 landed (squash `beef60e8`). The squash tree differs from the head tree by design: the head sat on `10b7bbdc`. The 21 squash paths equal the PR's 21, and the 28-path compare is the 21 plus #234's 5 plus #235's 2.
   - E3: the names ruling, quoted. The store reads option a, "Approve all as proposed", `ruled_ts` 2026-12-03T08:29:35.789335+11:00.
   - E4: a correction of C-199's phrase "counts any device line". It should read: any device line that is not optional and not a credit, usage-only lines included.
3. **NEW, not in the handover: MPS Dependabot alert 13 is OPEN and CRITICAL.**
   - Package and advisory: cross-spawn, GHSA-ghv9-86vm-4v8m (CVE-2026-137199). Development, transitive via eslint `^7.0.6`; the lock holds 7.0.6; patched in 7.1.0.
   - It was created 2026-12-02T20:35:51Z, the same second alert 12 went fixed.
   - It is the same advisory as Composer (lane B) and NexusAI 151.
   - No MPSCALC ticket exists for it (searches for cross-spawn and GHSA-ghv9 both return 0). The kit records it in E1 and in row [B2529A-OWED-2]; the fix needs a lane of its own (Q5).
4. **Jira before:** 441 issues, 269 Done, 172 not Done. Nothing updated since 2026-12-02 22:00 (0 keys). All six markers search to 0.

## Facts re-measured (instrument; control)
- **Root records:** `git rev-parse main` prints `0ea6ebac676ffac8d0378ca0cebc5aa9a0c7ea07`. Newest heading C-206 at line 3801 of 3806 (control: C-199 at 3741). CLARIFICATIONS working tree equals `main:` by `cmp`. Only BACKLOG, JIRA.md and history are modified (B2496's appends). There is no remote, and the email is `kamil.kreiser@datasec.com.au`.
- **Code main:** `gh api -X GET commits/main` prints `beef60e86bb9d1edee0bc73f9d0c10772d57147e`, parent `7df6352c`.
- **PR 235:** merged at `7df6352c` on 2026-12-02T19:24:44Z (06:24:44 AEDT). Head `3c1cb86b`; trees 62fd8adf and 62fd8adf, equal; 2 files +6 -6. Checks: head 9/9 success, squash 8/8.
- **PR 236:** merged at `beef60e8` on 2026-12-02T21:55:59Z (08:55:59 AEDT). Head `9af7263f`, tree 51cb342a; squash tree c029651a; 21 files +873 -66.
  - The pulls/236/files list and the squash commit's files list are EQUAL by `cmp` (21 each).
  - compare 9af7263f...beef60e8 lists 28 files.
  - Checks: head 9/9, squash 8/8. A non-existent sha answers 422.
- **Dependabot:** 12 fixed (fixed_at 20:35:51Z); 11 answers 410 "Alert number 11 has been withdrawn"; 10 fixed. The open list is ONE alert, 13 (fields as above). state=fixed lists 10.
  - `dependabot/alerts/99999` answers a SCOPE error (admin:repo_hook), not a 404. So the kit does NOT state a 404 control for alerts.
- **Code scanning:** open 0, fixed 0, dismissed 0. Control: 3 analyses on main at beef60e8, results 0. Open PRs: 0.
- **Lock at beef60e8 (parsed):** minimatch 3.1.5, 5.1.9 and 11.0.8 (`web/package.json:50` pins `"minimatch": "11.0.8"`); cross-spawn 7.0.6.
- **Pointers P01 to P08:** each is on its stated line only, and a last-character mutant reads 0 (`pointers.txt`).
- **Jira:**
  - MPSCALC-237, 274, 275 and 421: Backlog, 0 comments. MPSCALC-236: Backlog, 5 comments. MPSCALC-360: Done, 1 comment holding `counts any device line` (1 hit).
  - The transitions on 421 print `41` = Done. MPSCALC-442 answers 404.
  - 421's acceptance sentence is quoted verbatim (grep -c 1).
- **Card** (`decision_queue.sh show datasec-mps-names-card-1202` into scratch; id filter count 1): ruled, a, 08:29:35. Delivered note: "C-entry + WORDS-PENDING comment follow-up owed to the next MPS records pass".
- **Scanner:** `.tools/b2496/scan.py` copied with `cat` into scratch (sha256 `d21a053d...2514`, equal). Its 14 controls fire. The wrapper's 4 controls fire. 15 texts, 0 hits (`scan_report.txt`, program `build.py`).
- **Panes:** `tmux list-panes`: 0 panes named `Datasec/MPS` (control: tuesday 1). `df -g`: 709 GiB free.

## D-decisions (drafter's)
- **D1 Records only.** The code comment fix is kept out (BLUF 1).
- **D2 No create.** Alert 13 gets a BACKLOG row, not a ticket: the commission's scope names no create. If you want a ticket, it is a slot to add.
- **D3 COM-360.** One correction comment on MPSCALC-360 (marker `REC-CORR-360-03DEC`), because the wrong phrase is also in its comment 41658. No comment is edited.
- **D4 Moves allowed only on 421, 237 and 274;** never on 275 (its e2e clause is not run) or 236 (the issued event and the old/new values are open).
- **D5 E3 lists names and words RELAYED from the B2495 draft's tables.** The store holds only the option text, so E3 says "relayed from the card's draft".
- **D6 Alert 12 had no ticket** (B2496-OWED-5 said so), so it is records-only in E1.
- **D7 B2496-OWED-1 to OWED-5 are never edited.** Their state goes into a new row, [B2529A-OWED-5]:
  - OWED-2 is answered by E2 and OWED-5 by E1.
  - OWED-1 item (3) is corrected by E4; items (1) and (2) stay open.
  - OWED-3 and OWED-4 stay open.

## Q-questions for Tuesday (each with a default)
- **Q1 WORDPACK slot.** Does the names ruling count as C-45's word pack for the seven words?
  - The posted card's option a detail says "The 8 built names and 7 words and messages" are approved.
  - C-45 (CLARIFICATIONS.md:660) says every new customer-facing word "still comes to you as a word pack before it ships".
  - The B2495 draft's note 2 left this to you. Whether its tables (with the words verbatim) reached the board with the card is **UNMEASURED** by me.
  - **Default NO** (the word pack is still owed before a hosted release). YES only if you confirm the words were shown to him on the card.
- **Q2 MOVE slot.** **Default NONE.**
  - Recommend `421`: its own acceptance says "or its ticket is closed with the date and the reason", the same as the MPSCALC-384 precedent.
  - Optional `274`: its 3 clauses are met by the Api cells.
  - Not `237`: the changed-quote refusal has no cell (review B2452 F6).
- **Q3 Seat name.** Lane C is also a records kit, and NexusAI records seats use R (R386). **Default: A takes R393** and lane C takes the next one. Check at the stamp that the two do not collide.
- **Q4 BOARD-ROW slot.**
  - The commission says 08:28; DELTA 1875 says 08:28:30; the store's `ruled_ts` is 08:29:35.
  - E3 states the store time and says the board time is relayed.
  - **Default:** you re-print the board row in the new BOARD-ROW slot. E3's text does not change.
- **Q5 Alert 13 (critical).**
  - **Default:** a small MPS lock build kit in the form of NexusAI N215 (B2509C) and Composer lane B.
  - Its subject is lifting cross-spawn to 7.1.0 or later under eslint. Is that possible with an exact override like #235's, or a lockfile-only change? UNMEASURED.
  - It goes after lane B's drafter reports the patched-version facts.
- **Q6 The comment fix.** **Default:** a G3 build kit (Sonnet, no gate per model-routing line 110) on a branch after the stamp, landing squash pinned. Proposed opening lines (DERIVED, not compiled or tested; the END lines unchanged):
  - **WORDPACK=NO:**
    - `Lifecycle.tsx:19`: `// WORDS-PENDING B2435: words approved by the product owner on 2026-12-03 (CLARIFICATIONS C-209); the word pack (C-45) still follows before any hosted deploy.`
    - `QuoteEndpoints.cs:1345`: `// WORDS-PENDING B2435: new error words (MPSCALC-237, MPSCALC-274), approved by the product owner on 2026-12-03 (CLARIFICATIONS C-209); the word pack (C-45) still follows before any hosted deploy.`
  - **WORDPACK=YES:** both read `// WORDS B2435: ... approved by the product owner on 2026-12-03 (CLARIFICATIONS C-209), the word pack of C-45 for them.` The END lines are renamed to `// END WORDS B2435`.
  - C-209 is a PREDICTED number (E3 = highest + 3 if no other pass lands first): fill it from the landed entry.

## Chain inputs (each produced by an earlier step or existing at BASE)
| Step | Inputs | Source |
|---|---|---|
| 0 | the kit, the sidecar, root files, `.tools/b2496/scan.py` | BASE |
| 1 | the Step-0 copy; B2496 helpers (shape only) | Step 0, BASE |
| 2 | sources, GitHub, Jira, the live root files | BASE |
| 3 | frozen texts from the Step-0 copy; the scanner copy from Step 1; the pointers re-read in Step 2 | Steps 0 to 2 |
| 4 | the payloads checked in Step 3; `snap_before` from Step 2 | Steps 2 and 3 |
| 5 | the comment ids and move read-backs from Step 4 (the PER fills); root main | Step 4, BASE |
| 6 | the commit from Step 5; the before-copies from Step 0 | Steps 0 and 5 |

## UNMEASURED
- Whether the B2495 tables (names and words) were shown to the product owner with the card.
- The board time of his tap.
- Whether the hosted site runs main.
- How many stored hosted quotes turn Issued on a release.
- Whether cross-spawn 7.1.0 is reachable under eslint without a major bump.
- The frozen texts were not posted, and nothing was compiled: the kit has no code text.
- Which Done-rule reading (d) of C-79 applies to 274: left to you.

## Outside-the-fences disclosure
- **Written (all mine):** the kit, its sidecar, this report, and scratch under `fleet/state/s368/d2529A/`. The scratch holds `jget.py` (a Jira GET-only reader, .env by name in-process, no token printed), `build.py`, the card show output, the Jira reads, the GitHub reads, and the beef60e8 tarball unpacked in its own `tar/` folder. Nothing was written in any project, tracker, board, card or mail.
- **Read in Tuesday's tree beyond the commission's list:**
  - `0_Brain/daily_tuesday/2026-12-02.md` and `2026-12-03.md`, by grep lines only, for the C-199 correction source and alert context.
  - The handover lines 75 to 95, read whole via a saved tool output.
  - None of the forbidden files (ledger, scoreboard, briefs_staged, WEDNESDAY or FRIDAY trees).
- **Hooks:** four of my commands were refused by hooks (two `=====` separators, one `$VAR/..` redirect, one unquoted `$J`) and re-run in the allowed form. No write followed any refusal.
- **GitHub:** `gh api` GET only, under the MPS `GH_CONFIG_DIR`. One GET (`dependabot/alerts/99999`) answered a scope error.
- **Not used:** no git write verb, no `cd`, no Azure, no browser, no device.
