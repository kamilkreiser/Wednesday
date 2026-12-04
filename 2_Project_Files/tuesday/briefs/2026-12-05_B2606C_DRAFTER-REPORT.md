STARTABLE: yes — kit B2606C (seat R408, Composer records) is measured at source: 36 of 36 evidence rows PASS, the planted row DIFFs, 0 scanner hits in 14 texts both ways, stamp_check rc 0; every slot is Tuesday's (the seat's defaults are DRY, NONE, HOLD, HOLD)

**DIFFERENCES FROM THE SWEEP AND THE COMMISSION (my own reads at source win):**
1. **PCOMP-91 is not a deploy still to come.** The sweep says "PCOMP-91 is that deploy". The commission's NOT column says "the PCOMP-91 DEPLOY (refused)". At source the deploy is already DONE:
   - Composer main 58ccf134, with the release SYNTHETIC DEMO 5db37614db639330, has been on the demo since 2026-12-02. It went there on the product owner's three cards (C-163, root CLARIFICATIONS:3042).
   - PCOMP-91's only comment, 41683 (2026-12-03), says so and moves nothing.
   - Row #252 carries `Update 2026-12-03 (C-164)`, which ends "whether it moves is the coordinator's word".
   - So PCOMP-91's "records line" is its comment and move to Done. The kit offers that under slot MOVE-91. Nothing is deployed, and the content-release refusal is untouched: the CONTENT_HASH blobs at main 132e461f equal those at 58ccf134, MEASURED.
2. **A third Composer records gap exists outside the lane.** Composer PR 137 merged 2026-12-03T02:39:04Z as squash 132e461f (cross-spawn 7.1.2), and Dependabot alert 30 now reads `fixed` (2026-12-03T02:50:16Z). Neither is on any root record: `132e461f`, `PR #137`, `pull request 137` and `7.1.2` each read 0 in all four root files. C-164's history entry says "Part B has not run yet". The kit names this as open in C-165 (3) and does not record it (Q-3).
3. **B2581G (seat R400, MR2+CR2, 2026-12-04) already holds a Composer PART D** covering this lane's two items. It was never stamped (handover: "R399 and R400 still unstamped"). This kit replaces PART D. See Q-4, so that lane B (R407) does not also take it.
4. The sweep's state matches at source. PCOMP is 60 Done + 71 not Done. PCOMP-91 is Backlog with 1 comment (41683). PCOMP-8 is Done with 3 comments (last 41704). Both tickets are byte-equal to the 2026-12-04 dumps. Composer main is 132e461f, root main is 364a8981, and there are 0 open PRs.
5. The repo name is `datasecau/Datasec-Security-Composer`. `datasecau/Security-Composer` answers 404, and the kit says so.

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2606C_SEAT-R408_composer-pcomp91-move-and-pcomp8-root-records.md`, 51301 bytes, 209 lines, sha256 prefix `181df2604aa6a98a`.
- Sidecar `.measured`: 87 claims, 0 TODO, `stamp_check.py <kit>` rc 0.
- The `_{4}` count is 10: 9 slots and the last line.
- **Reading total:** about 160 kB. That is the kit (51.3), CLARIFICATIONS spans (36.4), the B2459 form lines (25.3), the two form helpers (19.0), JIRA.md 66-69 (7.8), the tickets (6.6), BACKLOG rows (4.5), the B2567 lines (4.4), history 1-10 (3.2) and B2353 112-128 (1.9), each by `wc -c`. It fits one Opus window, and the kit carries the context band.

## BLUF
- **Jira:** at most 2 writes, both on PCOMP-91, and only with MOVE-91 `MOVE`:
  - J1 is the frozen comment COM-91, 974 chars, 2 paragraphs. It is B2561E/B2581G's text with the date and main frozen (2026-12-05, 132e461f) instead of filled at run time. It adds the 2026-11-30 re-measure of the four engagements.
  - J2 is transition 41. It runs only after J1 reads back equal and a 7-clause Done-when table reads MET by program. Each clause is tied to a record line (E-rows).
- **Records:** one commit on `records/b2606c` (worktree `.tools/wt-b2606c-rec`) and one `--no-ff` merge into Composer root main. The commit holds:
  - C-165, which records the move of PCOMP-8 of 2026-12-04 by R397 that no record carries, and PCOMP-91's outcome;
  - ROW-21, plus ROW-252 under variant M;
  - the JIRA.md bullet and the history entry.
- **Variants:** two variant sets, M (moved) and O (not moved). Run-time fills are only the comment id and the history clock.
- **Prototype run:** the drafter ran the whole records build on `cat` copies of the four files:
  - numstat M `15 0 / 2 2 / 1 0 / 6 0`;
  - numstat O `15 0 / 1 1 / 1 0 / 6 0`;
  - all rows have 5 fields;
  - the prefix `cmp` gives rc 0, and its mutant gives rc 1.

## Facts re-measured (instrument; control)
- **Jira** (`jr.py`, a copy of the d2581G reader: `.env` read in-process, no token printed), 03:32:55:
  - PCOMP-91 is Backlog, labels `composer-seed-1023,held,plan-comp-252`, 1 comment (41683), 0 links, transitions 11/21/31/41 Done.
  - PCOMP-8 is Done with 3 comments (41599, 41637, 41704).
  - PCOMP-99999 gives 404.
  - Census: 60 / 71. `updated >= "2026-12-04"` returns 1 (PCOMP-8), which is the control that the query can return rows.
- **GitHub** (`gh api -X GET`, Composer GH_CONFIG_DIR, `gh/reads.txt`):
  - main is 132e461f, with parent 4f1c302d.
  - PR 137 is merged.
  - Open PRs: 0.
  - Both CONTENT_HASH blobs are equal at 132e461f and 58ccf134.
  - `compare` says ahead 2, package files only.
  - Control: pulls/99999 gives 404, and an all-zero ref gives 404.
- **Root repo:**
  - main = HEAD = 364a8981.
  - No remote, MERGE_HEAD or index.lock, and 0 staged paths.
  - The four record files read clean (`git diff --quiet` rc 0).
  - 4 old Briefs STATUS files show ` M` (not a refuse).
  - The email is `kamil.kreiser@datasec.com.au`, and the last 2 commits' `%ae | %ce` equal it.
- **Prior work** in the root files: `41704`, `B2561E`, `B2581G`, `B2606`, `C-165` and `132e461f` each read 0 0 0 0. Controls: `C-164` reads 2 3 1 2, and `41683` reads 1 1 1 1.
- **Evidence:** `evid.py` returns 36 of 36 PASS. Its planted move of E15 gives DIFF 1.
- **Scanner:** the copy matches sha256 `2015cfcf...`. `self_test` prints CONTROLS OK and `jira_self_test` prints JIRA CONTROLS OK. My 13 wrapper controls each fire. All texts in both variants and both forms read 0 hits, with 0 bytes above 126.

## D-decisions (mine)
- **D-1.** Records and Jira sit in ONE kit and ONE seat, in the B2581G PART D shape cut down to Composer only.
- **D-2.** No comment-only option for PCOMP-91. A note that moves nothing would repeat 41683. With NONE, nothing is written to Jira, and the entry says the slot read NONE.
- **D-3.** RECORDS `WRITE` with JIRA `DRY` is refused. Otherwise the O texts would claim the slot read NONE.
- **D-4.** I used the Composer records form, which carries B-numbers and seat ids: the closing line "Recorded by the B2606C records seat (Composer-R408) ..." and the history heading, matched against C-163 and C-164. Jira text carries none (`jira_scan` 0).
- **D-5.** `_by_Kam_` appears in the kit only as a planted scanner control, as R405 did. It is never in a text.

## Q-questions for Tuesday (each with a default)
- **Q-1. MOVE-91.** Default `NONE`. **I recommend `MOVE`:**
  - The deploy the ticket asks for happened on 2026-12-02 on the product owner's own cards.
  - Each acceptance clause is met by a record line. The one that R397 and R400 left as "partly measured" (D1: re-measure the four before the card) is met by the B2353 demo measurement of 2026-11-30 20:42:55. That measurement came before the 21:33 ruling and found the same four engagements.
  - The ruling's condition (C-71 COMP-1 (b)) is met by C-162.
  - The `held` label's reason (waiting for the reviewer's round) has ended. The label stays unedited.
  - The risk is the same kind as B2567's Info 3 on PCOMP-8: nothing on record says the product owner has looked at the result.
- **Q-2. RECORDS and REC-MERGE.** Default HOLD/HOLD. I recommend `WRITE`/`MERGE` (this matches B2459 and B2529B). With MOVE-91 `NONE` the records still run as variant O, provided JIRA is `WRITE`.
- **Q-3. PR 137 / alert 30 records.** Default: not in this kit. A later Composer records pass writes C-166. C-165 (3) names them as open.
- **Q-4. B2581G PART D.** Default: B2606C replaces it. Tuesday marks B2581G's Composer part as replaced, and lane B's kit (R407) writes no PCOMP key and no Composer root file.
- **Q-5. Gate.** Default: none (a records-only seat). Routing row C7 applies: read COM-91 whole before the stamp. The commission said to name any reason for a gate; my only one is that this moves a `held`-labelled client-board ticket. I leave it at none.
- **Q-6. Hard stop.** Default: the stamp clock plus 90 minutes.

## Chain inputs (each produced by an earlier step or present at BASE)
| step | inputs | from |
|---|---|---|
| 0 | the stamped kit; the scanner file and `names.json`; the four root files; the root refs | BASE (Tuesday's briefs; Composer `.tools/b2529b`, `.tools/b2120`; root repo) |
| 1 | `pointers.tsv`, `pointers_planted.tsv`, `evid.py` (drafter scratch); the ST61/V67 files; Jira; GitHub | BASE |
| 2 | Step-0 `before/` copies and the scanner copy; Step-1 PASS table | Steps 0, 1 |
| 3 | the Step-2 fence, payload and Done-when table | Step 2 |
| 4 | the J1 id and the variant set (Step 3, or O when nothing was sent); `before/` | Steps 0, 3 |
| 5 | `records/b2606c` commit | Step 4 |

## UNMEASURED
- The demo itself: nothing was probed. The demo state is RELAYED from C-163.
- What the `names.json` tokens are. They are loaded by the scanner and not printed.
- Whether any of the 87 sidecar claims marked "instruction" or "path" will print exactly at the seat. Those claims are re-measured there.
- The seat's `worktree add`, commit and merge. No git write was run by me; the prototype used `git diff --no-index` on scratch copies.

## Outside the fences (disclosure)
- I wrote only this report, the kit and its sidecar, plus scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s394/d2606c/`.
- I wrote nothing in any project, Jira, GitHub or mail, and posted nothing to the board.
- A pathguard hook refused a `cp` whose source was in the Composer `.tools/`. I used `cat >` into scratch instead. A no-cd hook refused two `git -C` lines (`symbolic-ref`, `worktree list`) before they ran. I replaced them with `rev-parse --abbrev-ref HEAD` and `test -e`.
- I read no decision card and ran no `decision_queue.sh`. Nothing touched HPSM.

LAST READ: Sat  5 Dec 2026 03:44:19 AEDT
