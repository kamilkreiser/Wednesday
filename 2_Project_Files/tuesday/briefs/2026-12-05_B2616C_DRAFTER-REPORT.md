STARTABLE: yes — kit B2616C (seat R411, Composer records, C-166) is measured at source: Composer PR 137 merged as squash 132e461f, alert 30 fixed, 29 of 29 evidence rows PASS with the planted row DIFF, 0 scanner hits in 6 texts both ways, prototype numstat 17 0 / 2 1 / 1 0 / 8 0, stamp_check rc 0; zero Jira writes; slot defaults are HOLD / HOLD

**DIFFERENCES FROM THE RELAYED SCOPE (my own reads at source win):**
1. **The relayed scope says "C-166 on the root records + its history line".** The project's own form for a landing record is wider. C-164 (PR 136) and C-148 (PR 128) each added a new landing row (#498, #482) and a JIRA.md bullet, and C-164 appended a sentence on the row it closed. So the kit writes five things: C-166, a new row #499 (in the form of row #498), a sentence on row #498 (which says alert 30 is open, as written on 12-03), a JIRA.md bullet (no write, in the form of B1552's bullet for PR 128) and the history entry. See Q-1.
2. **The gate and the landing are already done; only the records are owed.** PR 137 was Part B of B2529B (seat C118). Its G1 review is B2541 (`GATE B2541: GO WITH FINDINGS @ adc0fd8`, F-1 Minor, F-2 to F-5 Notes), and Tuesday s370 landed it on 2026-12-03 at 13:39. The records part of B2529B ran first, so its history entry still says `Part B has not run yet` (history line 15). C-166 answers that line without editing it.
3. **The squash message on main is only the subject and the attribution line.** The 12-line body is in the head commit adc0fd88 only (MEASURED by `git/commits` GET). C-166 (2) states this as a fact. It does not change the landing.
4. **No Jira ticket of its own exists.** PCOMP-131 (the alert 29 ticket) is the only `cross-spawn` hit, and its description names alert 30 as not addressed. `plan-comp-499` returns 0. The lane names no Jira write, so the kit makes none (Q-2).
5. Root main is now `1ae911c7` (R408's merge), not R408's base `364a8981`. C-165 and row #498 are where R408 left them. PCOMP census is 61 Done and 70 not Done (after R408's move of PCOMP-91).

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2616C_SEAT-R411_composer-pr137-alert30-c166-records.md`
- 45011 bytes, 156 lines, sha256 prefix `007f82c886420fd2`.
- Sidecar `.measured`: 67 claims, 0 TODO. `stamp_check.py <kit>` returns rc 0 (re-run after the last edit).
- The `_{4}` count is 8: 7 slots and the last line.
- **Reading total:** about 115 kB:
  - the kit, 45.0
  - the FORM helper `records_b2606c.py`, 20.1
  - CLARIFICATIONS 3060-3090 and 2789, 12.9
  - the B2529B STATUS 100-152, 11.0
  - Jira and GitHub reads, about 10
  - the B2541 VERDICT, 9.2
  - JIRA.md lines, 4.9
  - history 1-16, 4.2
  - BACKLOG rows, 3.1
- It fits one Opus window, and the kit carries the context band.

## BLUF
- **No Jira writes.** Jira and GitHub are read by GET only. The seat's Jira helper must refuse POST and PUT in its selftest.
- **One records commit** on `records/b2616c` (worktree `.tools/wt-b2616c-rec`), then **one `--no-ff` merge** into Composer root main. The commit holds:
  - C-166, 16 lines: the landing fact, the verdict, what is not a ruling, the Jira line and the rows;
  - row #499, with Item and State cells as two frozen texts;
  - the ROW-498 sentence;
  - CJIRA;
  - CHIST, 7 lines.
- **Frozen texts.** Every sha, count and date in the texts is frozen. The only run-time fill is `@@HHMM@@` in CHIST.
- **Prototype run.** The drafter ran the whole build on `cat` copies of the four root files:
  - numstat CL `17 0`, BL `2 1`, JI `1 0`, HI `8 0`;
  - the CL and JI prefixes are equal (a mutant is unequal);
  - rows 3, 494 and 495 have 5 fields each (a planted extra pipe gives 6);
  - the rest of BACKLOG is equal;
  - history minus the 8 inserted lines is equal;
  - `### C-166` appears once and `### C-167` 0 times.

## Facts re-measured (instrument; control)
- **GitHub** (`gh api -X GET`, Composer GH_CONFIG_DIR, `gh/`, 06:16:45):
  - **main and the PR:** main is 132e461f (parent 4f1c302d). `compare 132e461f...main` reads identical. PR 137 is closed and merged at 02:39:04Z, with merge_commit_sha 132e461f, head adc0fd88 and base 4f1c302d.
  - **The squash:** squash tree = head tree = 98f85fda. The compare shows one file, +3 -3.
  - **Check runs:** 2 of 2 on 132e461f and 3 of 3 on the head, all success.
  - **Alert 30:** fixed at 02:50:16Z. The open list has 0 rows, fixed has 30 and all states has 30. (The alerts/99999 GET answered a scope error, not 404, so I used the fixed list as the control instead.)
  - **CONTENT_HASH:** both blobs are equal at 132e461f and 58ccf134. Control: an all-zero ref gives 404.
  - **Other controls:** pulls/99999 gives 404, and there are 0 open PRs.
- **Jira** (`jr.py`, GET only, 06:17:37):
  - PCOMP-131 is Done with 0 comments, label plan-comp-498.
  - PCOMP-91 is Done with 2 comments.
  - PCOMP-99999 gives 404.
  - JQL: `text ~ "cross-spawn"` returns 1, `text ~ "dependabot"` 1, `labels = "plan-comp-499"` 0. Control: `plan-comp-498` returns 1.
  - Census: 61 Done / 70 not Done. `updated >= "2026-12-05"` returns 1 (PCOMP-91).
- **Root repo:**
  - main = HEAD = 1ae911c7.
  - Remotes 0. No MERGE_HEAD, no index.lock, 0 staged paths.
  - The four record files are clean.
  - The 6 newest commits all show `%ae | %ce` = the configured email.
  - `.tools/b2616c`, the worktree, the branch and the STATUS are all absent. Controls: b2606c's branch exists, and its worktree is present.
- **Prior work** (four root files):
  - `C-166`, `B2616`, `adc0fd88`, `B2541` and `| 499 |` each read 0 0 0 0.
  - Controls: `C-165` reads 2 2 1 2, and `C-164` reads 5 3 1 2.
  - `132e461f` reads 2 0 0 1 and `pull request 137` reads 1 0 0 1. All of these hits sit inside C-165 and its history entry, which name PR 137 as on no record.
- **Evidence:** `evid.py` returns 29 PASS. The planted row (E16 moved to line 82) gives DIFF 1. Every pointer line number was found by `mkptr.py`, which requires exactly one matching line each.
- **Scanner:** the copy matches sha256 `2015cfcf...`, which is also the hash of the Composer `.tools/b2606c/` copy. `self_test` prints CONTROLS OK. 9 of 9 wrapper controls fire. The 6 texts read 0 hits in both forms and have 0 bytes above 126.
- **Panes:** `tmux list-panes` shows `%0 tuesday` plus 2 unnamed panes. No Composer pane. (R406's %1445 is not in the list.)

## D-decisions (mine)
- **D-1.** Records only, in the B2606C records-file shape. There is no Jira section: the CHECK replaces the J1 check, and the Done-when drops the Jira clauses.
- **D-2.** Row #499 is written as two frozen cells, Item and State. The seat assembles `| 499 | ITEM | STATE |`, so no text carries a pipe and the wrapper's pipe check still applies.
- **D-3.** I used the Composer records form, which carries B-numbers and seat ids, in the closing line and the history heading. I matched C-164 and C-165.
- **D-4.** "The landing by the coordinator" follows C-164's own Authority wording. The source is the gate verdict and Tuesday s370's 13:39 daily line. No project text cites the daily note.
- **D-5.** The texts avoid the word `production`, because the wrapper bans it. "Without the development dependencies ... that tree is unchanged" stands for the verdict's "Production tree unchanged".

## Q-questions for Tuesday (each with a default)
- **Q-1. Scope wider than "C-166 + history".** Default: write all five (C-166, row #499, the row #498 sentence, the JIRA.md bullet, the history entry), because that is the project's landing-record form. If you want only C-166 and history, the kit needs a re-draft: C-166 (5) and Supersedes name the rows.
- **Q-2. A Jira ticket for this landing**, as C-164 created PCOMP-131. Default: none. The lane names no Jira write, and C-148 (PR 128) recorded a landing with no ticket. CJIRA and C-166 (4) say no ticket of its own exists.
- **Q-3. RECORDS / REC-MERGE.** Default HOLD / HOLD. I recommend WRITE / MERGE, as R408 and B2529B ran.
- **Q-4. Gate.** Default: none (records only, no client-board write). I found no reason for one.
- **Q-5. Hard stop.** Default: the stamp clock plus 75 minutes.

## Chain inputs (each produced by an earlier step or present at BASE)
| step | inputs | from |
|---|---|---|
| 0 | the stamped kit; the scanner file and `names.json`; the four root files; the root refs; the drafter's `pointers.tsv`, `pointers_planted.tsv`, `evid.py`, `jr.py` | BASE (Tuesday's briefs; Composer `.tools/b2606c`, `.tools/b2120`; root repo; drafter scratch s398/d2616c) |
| 1 | Step-0 copies of the pointers and evid; ST29 and V41 files; Jira; GitHub | Step 0, BASE |
| 2 | Step-0 `before/` copies and the scanner copy; Step-1 PASS table and CHECK | Steps 0, 1 |
| 3 | the Step-2 helper and dry build; `before/` | Steps 0, 2 |
| 4 | the `records/b2616c` commit | Step 3 |

## UNMEASURED
- The demo itself. Nothing was probed. The fact that its images carry 7.0.6 is RELAYED from the builder's STATUS and the review's F-5.
- What the `names.json` tokens are. The scanner loads them and they are not printed.
- The seat's `worktree add`, commit and merge. I ran no git write. The prototype used `git diff --no-index` on scratch copies.
- Whether the history entry line 15 pointer still holds at the seat's run, if another Composer records pass lands first. The evid DIFF would catch that.

## Outside the fences (disclosure)
- I wrote only the kit, its sidecar and this report, plus scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s398/d2616c/` (created there).
- I wrote nothing in any project, Jira, GitHub, mail or the board.
- Two hooks refused commands before they ran: a `cd` and an unquoted `=====` separator. I re-issued both without them.
- Jira: GETs only, through `jr.py` copied with `cat` from s394/d2606c. The Composer `.env` was read by name in-process.
- I read no decision card and ran no `decision_queue.sh`. Nothing touched HPSM.
- Partition: lanes A (OXPd_2), B (MPS root) and D (NexusAI) are other repositories. This kit writes only the Composer root, and no file is shared.

LAST READ: Sat  5 Dec 2026 06:24:59 AEDT
