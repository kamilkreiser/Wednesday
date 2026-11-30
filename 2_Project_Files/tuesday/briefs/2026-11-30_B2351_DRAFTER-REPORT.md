STARTABLE: YES

# B2351 DRAFTER REPORT (lane N): NexusAI records kit for pull request 276 and the second RD-1041 ruling, seat R365

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2351_SEAT-R365_nexusai-records-pr-276-rd1041-ruling.md` (66032 bytes, 171 lines, ASCII). Sidecar: `.measured` beside it, 100 claims, 100 measured, `stamp_check.py` rc 0 (20:28:29). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2351/` (programs at its top level, outputs in `raw/` and `src/`).

## BLUF
- **Recorded through: pull request 275 / C-349 / section 121; board highest RD-1067** (no BACKLOG file; the board is Jira RD). I read this from the records heads, not from the commission's range. `CLARIFICATIONS.md` is 1092867 bytes, 3381 lines, sha256 `6e989c992d019592`, last `## 121.` at line 3372, last `**C-349.` at line 3380. `HISTORY.md` at main `23a84f9f` has 10639 lines, sha256 `5f184dd9282da9c5`, and its last heading is at line 10620 (274 and 275).
- **Unrecorded: pull request 276** (RD-1041, merge `94052d29`, merged 18:41:08 AEDT) **and the product owner's second ruling** (`datasec-nexusai-rd1041-unnamed-role-reading-1130`, option a "Keep fail closed", ruled 17:44:51, before the merge). **The first ruling** (`datasec-nexusai-rd1041-setup-status-roles-1130` a, 07:33:07) **is already C-349**, written by R360. The kit cites it and does not enter it again.
- **Pull request 277** (merge `23a84f9f`) is R360's history branch `records/b2332-history` (`328c1f5a`). It is HISTORY.md only, +66/-0, with three entries for 267 to 275 (C-339 to C-349). The kit says what it recorded in N-E1-3 and N-H-1 and never repeats it.
- **The kit writes:** 1 comment on RD-1041 (marker `LAND-276-1041-30NOV`) and 1 move to Testing (id 31, MOVE-276). It can create up to 2 Low tickets: NEW-ROLEALLOW (the review's Low-2, CREATE-276A) and NEW-SIBREADS (candidate 3, the four sibling reads, CREATE-276B). It appends section 122 (predicted) with C-350 (the landing) and C-351 (the 17:44 ruling, quoted). It writes 1 history entry on `records/b2351-history`.
- **Demo:** the Deploy demo run `46375635879` of `94052d29` concluded skipped. Both its jobs were skipped and it had 0 pending deployments; repo variables total_count is 0. `23a84f9f` started no Deploy demo run (`paths-ignore: '**.md'`, deploy-demo.yml lines 29-30). The kit claims no deploy.
- **Main build at 94052d29:** I re-read it and it reads PASS. The merge job `141702368028` log line 28321 and the PR job `141677401503` log line 28331 both read `VERDICT: PASS — 6798/6798 tests passed across 429 suites`. 8 check-runs: 6 success, 2 skipped.
- **One open condition:** the Build run `46381486273` of main `23a84f9f` (after 277) was still `in_progress` at 20:28:29, 64 minutes after it started at 08:24:57Z. The two Builds above took 43 and 61 minutes. The kit's REFUSE 5 makes the seat poll it by GET for up to 60 minutes. Any conclusion other than success stops the seat before any write.

## Facts re-measured (instrument; control)
- Pulls (`gh api -X GET pulls?state=closed&sort=updated&direction=desc&per_page=50`, 20:15:37): 277, 276, then 275 (control: merge `622a8a6f`); 0 open.
- 276 (`pulls/276`, `/files`, `/commits`, `git/commits/a755694e`): merge parents 622a8a6f + a755694e. The merge tree equals the head tree, `94e3d783`. Files: test +359/0, server.js +22/-1, counts +3/-3, sum 384/4. Both commits have author email equal to committer email.
- Pointers (`pointers2351.py`, raw contents at 94052d29; a planted literal printed `[]`): `function setupStatusForRole(` is at line 14627 and `res.json(setupStatusForRole(req, status));` at 14729. Lines 3648 and 3697 are as quoted. The counts file reads tests 6798 (line 4) and suites 429 (line 5). capabilities.js has `DESIGN ONLY` at line 6.
- Cells in the test file: 13 indented `test(` lines (0 at column 1), plus `test.each(EXCLUDED)` at line 170 (3 rows) and `test.each(ALLOWED_NON_ADMIN)` at line 176 (6 rows), for 22 in all. 6776 + 22 = 6798.
- Logs (`logs2351.py`, case-insensitive; a planted literal reads 0): `Z PASS __tests__/` reads 429 in each log. `EADDRINUSE` reads 1 in each, and the one hit is a branch name in the fetch output (line 356), not a test line. The worker-exit message appears once in the merge log and not in the PR log.
- Code scanning (paged, 20:17:01): 251 alerts, 22 open, 222 fixed, 7 dismissed. None were created or fixed after 2026-11-22 13:00Z; the control, fixed since 11-01, reads 97. server.js has 13 open alerts on 10 lines, none on the 22 added lines.
- Jira (`jr.py`, `q2351.py`, GET only, token never printed; `RD-99999999` answered 404):
  - RD-1041 is To Do with 0 comments, and transition 31 is In Review -> Testing.
  - 1063 issues; RD-1067 is the highest key.
  - `records-pass-1130` reads 11 and `-1201` reads 0.
  - The 3 new markers read 0; the 3 control markers read 1 each.

## Chain table (every step's inputs; each comes from an earlier step or exists at the base)
| Step | inputs | produced by |
|---|---|---|
| 0 | kit, scanner `.tools/b2131/scan1947.py` | base |
| 1 | kit TEXTS block, scanner copy | step 0 |
| 2 | repo config, deploy key | base |
| 3 | GitHub, Jira, CLARIFICATIONS, HISTORY at main | base / step 2 fetch |
| 4 | texts, step 3 facts | steps 1, 3 |
| 5 | step 4 payloads; create keys feed the comment | step 4, earlier writes in step 5 |
| 6 | step 5 read-backs (PER and NEW-LINE clauses) | step 5 |
| 7 | `entry-numbers.txt`, identity prefix | steps 6, 2 |

## D-decisions (the drafter's, each Tuesday's to reverse)
- D-1: **Candidate 1** (the unnamed-role reading) is ruled by the 17:44 card. It gets no ticket; it is recorded as C-351, and the comment states it as his.
- D-2: **Candidates 4 and 5** (the `DESIGN ONLY` header; enforced sign-in with no store) stay owed in N-E1-3 and are not ticketed. The review says to file 5 only if a reader shows it reachable.
- D-3: **Candidate 6** is a kit-form note for Tuesday and goes in no project text. Step 8's `checkout --detach` was refused because step 7's run had written the counts file. Future build kits should copy the file out first, then make a fresh worktree.
- D-4: The comment cites the rulings as "the product owner's ruling of 2026-11-30, option a" and "his second ruling of 2026-11-30", with no card ids. The two HELD NEWCLAUSE forms differ, so no parenthesis group can be doubled. This was R360's Deviation 4.
- D-5: The marker-index lag that R360 found (Deviation 2) is written into THE CLOSED LIST as a GET-only poll for up to 120 s, never a re-post.

## Q-questions for Tuesday (each with a default)
- Q-1: Is a Sonnet seat right (G3 records; the texts were drafted by Opus per C7)? Default: Sonnet.
- Q-2: Should MOVE-276 move RD-1041 to Testing (CLAUDE.md line 302, code change)? Default: MOVE.
- Q-3: Should CREATE-276A file the create-user role-list ticket (review Low-2)? Default: NEW.
- Q-4: Should CREATE-276B file the four-sibling-reads ticket? It records the open question and does not decide what each route returns. Default: NEW. Alternative: NONE, and card the product owner first.
- Q-5: Should RECORDS and HISTORY both read WRITE, with one branch `records/b2351-history` that Tuesday lands by merge commit? Default: WRITE / WRITE.
- Q-6: Hard stop? Default: the stamp clock + 3 h.

## UNMEASURED
- The configured user.email prefix `be76c2c1baf03ec1`: RELAYED from R360's READY line, because `git config` is not a drafter verb.
- The red/green and mutant sets: RELAYED from the review, which RELAYED them from the builder.
- The 23a84f9f Build conclusion: pending.
- Whether the four sibling reads send ids: a source reading in the review.
- Any jest run: none was made.

## Outside-the-fences disclosure
- I ran `kam_rulings_today.sh` and `decision_queue.sh show` for the two named ids, as the commission's item 5 asks. I never used `list`. Card output went to scratch.
- Jira reads were GET only, through `jr.py` and `q2351.py`. `jr.py` and `scan1947.py` were copied from Tuesday's earlier drafter scratch `fleet/state/s349/d2332/`; the scanner copy matches the project's by sha.
- GitHub calls were `gh api -X GET` only, under the project's GH_CONFIG_DIR, plus one `gh auth status`.
- I read the project's `CLAUDE.md`, `CLARIFICATIONS.md`, the B2332 STATUS and `shasum` of `.tools/b2131/scan1947.py`. I did `ls` of `.tools/b2332/` once, which listed another seat's tree. That was a read only, but the kit's own rule would forbid it to a seat.
- `tmux list-panes`; no `cd`, no project write, no git verb in any project checkout, no mail, no board post, no PR.
- My first log fetch without `--allow-escape-sequences` failed and wrote an empty file. It was re-read with the flag; the empty first files were overwritten in scratch, and nothing was deleted.
- I wrote only this report, the kit, its `.measured` and scratch files.
