STARTABLE: YES

# B2465 drafter report: seat R386 (NexusAI records pass for the landing of pull request 290, and one new RD ticket for gate B2455's F-1)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2465_SEAT-R386_nexusai-records-pr290.md` (183 lines by `wc -l`, 72216 bytes, ASCII only, 14 lines with the four-underscore pattern: 13 slots and the last line), with its `.measured` sidecar (`stamp_check.py` rc 0: 133 claims, 133 measured; the skeleton was regenerated three times as the kit changed, the old skeletons are in the scratch folder as `measured.skeleton*.bak`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2465/`. Clocks from `date`: first 15:11:56 AEDT, last before this report 15:37:16 AEDT.

## BLUF
- **One create, four comments, two optional moves, each behind its own slot; Jira only** (R380's form: no `CLARIFICATIONS.md`, no `HISTORY.md`, no git write).
  - NEW-F1 (Bug): the gate's F-1. A NEW symbolic link made at a kept link's name after the old one was unlinked reuses the inode on ext4 (20 of 20 in the review's probe) and the next run certifies the name purged. **No RD ticket holds it** (32 JQL rows, controls fired). Default priority High (Q-2).
  - Comments on RD-1072, RD-1073, RD-845, and (my addition, Q-4) RD-1076, whose text still says its change is "not yet on main".
  - Moves to Testing: slot MOVE-1072 (I propose MOVE) and MOVE-1073 (I propose NONE); RD-845 has no move slot.
- **Each ticket against its own acceptance text (the coordinator's reading):**
  - **RD-1072 MET.** Its D1, D2, D3 are cells G1 (store removed), G2 (a link renamed over it) and G5 (a folder) at test lines 142, 160, 223; each reads status not purged, one entry with `refusedInode`, and reads the outside copy back (lines 157, 174, 236). The hosted Build passes the file.
  - **RD-1073 MET as written, family NOT closed.** Its acceptance is "a cell in which a kept link is removed between two runs reads a failure at the second run, the outside target intact and named": L1 (test lines 133 to 147). But F-1, RD-1076 and the uncarried kept links in a directory store or at a sibling stay open; the gate said "RD-1073 should not be recorded as closed while (i) has no ticket". **I did not propose a move**; once NEW-F1 exists the gate's literal condition is met, so Tuesday can set MOVE-1073 (Q-3).
  - **RD-845 NOT MET.** The change covers two carriers of a kept link (`unverifiedTarget` and the quoted earlier text) only. The ticket's five cells read 0 in both test files that name the route, and its fix shape ("every string field at any depth") is not done: server.js line 19377 still skips non-strings. Comment only, no move.
- **The wording trap:** the gate's proposed landing title said "a vanished or replaced kept link (Linux inode reuse included)"; the pull request as merged says "a vanished kept link, or a non-link file at a kept link's name". No text says a replaced kept link is never certified purged; the kit names that claim as banned.
- **The merge Build is still running** (run 46808001542, in progress at 15:37). The PR's own Build took 64 min 43 s, so the merge run is PREDICTED to end near 16:15 AEDT. The kit has a FULL and a PENDING form for the hosted clause and a wait (Step 3b); a PENDING clause HOLDS both moves. Code scanning on main is already read: 22 open, 223 fixed, 7 dismissed (unchanged); the merge commit's analyses 29 / 0 / 0; 0 open alerts on an added line.
- **A finding about R380's kit:** its marker "prefixes OR-ed 0" row could never fire. `text ~ "DSKEPTSWAP"` reads 0 although `DSKEPTSWAP-1073-02DEC` sits on RD-1076; only full markers are found. This kit says so and searches full markers only.

## Facts re-measured (instruments; all in the scratch folder)
- **GitHub (`gh api -X GET`, NexusAI `GH_CONFIG_DIR`):** pull request 290 merged true at `2026-12-02T04:10:54Z` (15:10:54 AEDT), merge `15e5c1c0cb186f50ce38d21776fbe97ea6c0033c`, parents `f2981bd1` and `bb875114`, tree `1ca4e1b4`, 6 commits, 7 paths, 1129 additions, 12 deletions. Pull request 289 merged true at `04:10:56Z`, its head `4180a03c` contained in main (`compare` ahead 9, behind 0). Main is still `15e5c1c0`; no open pull request.
- **Counts:** `verify-expected-counts.json` at the merge commit 6901 / 446 = 6876 + 15 + 6 + 4 and 442 + 2 + 1 + 1; indented-`test(` cells 8, 7, 4, 6 (column-1 0 each).
- **Hosted Build of the pull request** (job 143183221780): `VERDICT: PASS`, 6901/6901 across 446 suites, 446 `Z PASS `, 0 `Z FAIL `, each of the four new files has its `PASS` line. **Build of pull request 289** (job 143119307288): `Tests: 1 failed, 6896 passed, 6897 total`, cell L3 at test line 172 (this is why round 2 exists).
- **Pointers:** `evid.py` printed 76 rows (`awk`-style, the substring checked) at 15e5c1c0: 76 PASS, 0 DIFF; a planted wrong line read DIFF. `diff` of `dataErasure.js` at 9fc6b39f against main prints `576c576,579` only; `diff` of `server.js` at f2981bd1 against main prints two changes only (19362 to 19373). All other line pointers of the first change moved by exactly 3 (571 stays).
- **Quotes:** 13 review and log quotes, 13 FOUND by program (backticks removed on both sides); a planted quote read MISSING.
- **Board (`search.py`, 32 JQL rows, every `project = RD AND ( ... )`):** F-1's shape is on no ticket. RD-1076 names "inode reuse at a kept-link name" only as NOT MEASURED, twice. Controls fired: `inode` 15, `"kept link"` 5, `_snapshotKeptLinks` 1, the three full markers 1 each, `docker` 69, absent key 0. Highest key RD-1078; `key > RD-1078` 0.
- **Scanner** (`.tools/b2131/scan1947.py` copy, sha256 prefix `3707dc37c4795fbf`, the project's file, which is what the seat will run): 16 texts in 25 fill-in forms (each fill-in in each form), 0 hits; 12 controls each fire; `--selftest` 67 `ok`, 0 `FAIL`, `_by_Kam_` fires. Traps found and routed around: the reviewed head `bb875114` and any prefix past `bb87` hits the B-number pattern; `purged_incomplete` holds `complet`; `liveness` holds `live`; blob `f4b372a4` hits; `secret` in the probe's path; an Ubuntu image version with one dot.
- **Prototype checks (rule 100):** `proto_checks.py` ran the comment check (i) to (vi) and the DONE-WHEN READ clauses over the same reads: 25 lines, 25 PASS, the planted wrong expectation read FALSE (`proto_checks.out`). It is a prototype, not the helper the seat will write.
- **Transitions:** GET for RD-1072, RD-1073, RD-845, RD-1076: ten rows each, exactly one named `In Review`, `('31', 'In Review', 'Testing')`. Priorities: Highest, High, Medium, Low, Lowest.
- **Panes** (`tmux list-panes -a`, 15:28:53 and again at 15:37): none names NexusAI (`tuesday`, `Datasec/OXPd2-X190`, `Datasec/OXPd2-X186`, `Datasec/OXPd2-X184` and unnamed panes). Seat id `R386`: 0 hits in `tuesday/briefs` before the kit (15:19:41). `.tools/b2465/` and the STATUS absent. 722 GiB free; no port is used by the kit (a baseline `lsof` listing of 18 lines, no listener to start).

## D-decisions
- **D-1 Jira only.** The last NexusAI records kit (R380) wrote no records file, and the commission names R380's form. `HISTORY.md` and `CLARIFICATIONS.md` have no entry for pull requests 286 to 290 (their last sections are for 283 to 285, `C-356`); that is one later pass (Q-6).
- **D-2 Four comment texts, three of them from the commission.** C72, C73, C845 each carry BLUF / Recommendation / Detail; C73 and C845 name what stays open. C76 (RD-1076) is mine.
- **D-3 Moves are gated like R374's** (slot AND the comment check AND the DONE-WHEN READ AND a FULL hosted clause, and for RD-1073 the NEW-F1 key read back). Default NONE everywhere.
- **D-4 `<<HOSTED>>` has two forms** because the merge Build ends after the drafting window; no text claims a Build result the drafter did not read. A merge Build that ends in a conclusion other than success is a STOP before any comment.
- **D-5 Every claim of what code does carries a line pointer at 15e5c1c0** and every claim of what a review measured quotes the review or says "by reading". Where the review's finding rests on reading (the store loop recording the name purged), NEW-F1's Detail says so.
- **D-6 No link, no label edit** (R380's closed list). NEW-F1's text names RD-1073, RD-1076, RD-1072 and RD-744 as related.
- **D-7 Markers:** `DSSYMREUSE-1073-02DEC`, `LAND-290-1072-02DEC`, `LAND-290-1073-02DEC`, `LAND-290-845-02DEC`, `LAND-290-1076-02DEC`; each searched by its full string.
- **D-8 The STATUS rewrite rule** (DRAFTER_RULES line 92) is carried in HOLDS, since a STATUS is a records file rewritten after every step; R380's kit did not carry it.

## Questions for Tuesday (each with my default)
- **Q-1 Model.** Sonnet (`claude-sonnet-5-5`, `models_latest.json` line 23); routing row C7 (`model-routing.md` line 97): the seat posts only bodies you read byte for byte. Default Sonnet.
- **Q-2 NEW-F1's priority.** The review calls it Major; I map it to Jira High. R380 filed its Medium finding as Medium. Default High; the alternative is Medium (RD-1076's precedent).
- **Q-3 Moves.** Commission default is no move. I propose MOVE-1072 = MOVE (acceptance met, project rule `CLAUDE.md` line 302 sends a code change to Testing, named limits stated) and MOVE-1073 = NONE (acceptance met as written but the family is open; flip it only if you read the gate's condition as satisfied by NEW-F1's existence). Default: both NONE.
- **Q-4 COMMENT-1076.** Outside the three keys named, but its Summary, BLUF and one Detail sentence ("main certifies this shape the same way today") are now wrong and its line numbers moved by 3; the board is client-read. Proposed text corrects only that (C76), and notes cell K2 of rd1073-b now drives the clear its Low gap named (by reading, not a mutant run). Default NONE; I propose POST.
- **Q-5 A Relates link NEW-F1 to RD-1073.** The kit forbids links (as R380). Default none; a later pass can add it.
- **Q-6 Records files.** `CLARIFICATIONS.md` (C-357 onward) and a `HISTORY.md` entry for pull requests 286 to 290 (286 history, 287 and 288 audit fixes, 289 and 290) are owed and not in this kit. Default: one later records pass, with its own kit.
- **Q-7 Launch time.** The merge Build is PREDICTED to finish near 16:15. Launching now means the seat posts NEW-F1 first and then waits up to T0 plus 90 minutes; launching after 16:15 avoids the PENDING form. Default launch now.

## Inputs by step (DRAFTER_RULES, MEASURED LITERALS rule 4)
| step | inputs | each produced earlier, or exists at BASE |
|---|---|---|
| 0 | the kit; `.tools/b2131/scan1947.py`; `gh` auth; the Jira `.env` | at BASE (scanner file hashed `3707dc37c4795fbf`) |
| 1 | GitHub objects of 15e5c1c0, the raw files, the two Build jobs, code scanning, the verdicts | at BASE |
| 2 | `terms.txt` rows, Jira | at BASE |
| 3 | the 16 texts (the Step-0 copy), the scanner copy (Step 0), the expected fill-in values (Step 1), the HELD forms | Steps 0 and 1 |
| 3b | merge Build run 46808001542 | at BASE, in progress |
| 4 | payloads (Step 3), the comment check (Steps 1 and 3b), transitions GET (made in Step 4), NEW-F1's key (the create, before the comments) | Steps 1 to 3b, and the create is first in Step 4 |
| 5 | the two JQL snapshots (before the first write: Step 4's start; after the last write) | Step 4 |

## UNMEASURED
- The merge Build run's outcome; the key NEW-F1 will take (PREDICTED RD-1079); that Jira accepts priority High on this project's create screen (R380's four creates used Low, Medium, Low and High; High was accepted for RD-1078).
- The helper code the seat writes (prototype only); a whole purge run of F-1's shape; real Linux on x86_64, musl, a network share; the hosted runner's filesystem; the claim in C76-REC that a deleted line 592 turns K2 red (a reading, labelled so in the text).
- The five sidecar lines I suggest Tuesday spot-measures: `0fc6091b` (the prefix row), `84352188` (cell counts 8 7 4 6), `7710e66e` and `fdcf2e3e` (the two server.js diff lines), `2eebc6eb` (`Z FAIL` 0 and 2), `c64f446c` (the mutant names).

## Outside-the-fences disclosure
- Jira: GET only, through a copy of R380's drafter reader (`jq.py`, `search.py`, `meta.py`, `full.py`, copied from the s359 scratch to mine; it reads the NexusAI `.env` in-process, no token printed). These are the drafter's own readers, not a project script. GitHub: `gh api -X GET` only, under the NexusAI `GH_CONFIG_DIR`. No az, ssh, docker, no request to any app host. No `decision_queue.sh`, no card read, no `briefs_staged`, `scoreboard.md`, `_ledger.md`, WEDNESDAY, FRIDAY or non-Datasec tree read.
- Read-only reads outside my two files: the NexusAI `CLAUDE.md`, `CLARIFICATIONS.md` (line 2067 and lines 3405 to 3413, by `awk`), `.tools/b2433/` and `.tools/b2411/` files (helpers and payload shapes), `.tools/b2131/scan1947.py`, the three verdicts, kits B2433, B2411, B2426, B2449 and their statuses, `model-routing.md`, `models_latest.json`, `tmux list-panes`, `lsof` (a listing count), `df`. `git` in the project repo: `rev-parse` and `config --get user.email` with `--no-optional-locks`, and `git hash-object` on scratch files only.
- Writes: only the kit, its `.measured` sidecar, this report, and the scratch folder (including a `sed -i.bak` on my own prototype script and three `mv` of my own earlier sidecar skeletons into the scratch). The `stamp_check.py --init` ran four times (once per kit revision). Nothing else was written.
- Hooks: one command was refused for an unquoted `=========` separator (no effect), and `export -n` printed an error (no effect). A few `grep | cut` views appeared; no absence claim rests on one (every zero here is a `grep -c` or a JQL total with a control).
