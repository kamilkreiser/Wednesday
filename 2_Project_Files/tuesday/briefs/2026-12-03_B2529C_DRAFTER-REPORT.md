STARTABLE: YES (records kit `2026-12-03_B2529C_SEAT-R395_nexusai-records-rd1077.md`: no create, 2 comments (RD-1077, RD-1076), at most 1 move (RD-1077 to Testing); stamp_check exit 0, 84 of 84 literals measured; scanner 0 hits over 6 texts in 7 forms; evidence 23 PASS 0 DIFF; quotes 3 FOUND)

## BLUF
- **PR 291 is on main and the alert is closed.** Main is `b16d08e00fce2dc8d1b6e55dc8b9d6796f9e43b4`, PR 291's merge commit (`merged_at` 2026-12-02T20:51:43Z, parents 15e5c1c0 and 097b2de5, one file `package-lock.json` +3 -3). **Dependabot alert 151 reads `fixed` at 2026-12-02T21:14:04Z.** The repo has 0 open Dependabot alerts and 122 fixed. All 8 check-runs on the merge commit read as expected: 6 success, and Deploy demo build and deploy skipped. The Build log reads `VERDICT: PASS` 6901/6901 across 446 suites. The Deploy demo run 46968024070 is skipped with 0 pending deployments.
- **Code-scanning alert 151 is a different alert,** and the kit says so in its header and in the RD-1077 text. It is `js/file-access-to-http`, medium, at `tests/uat-run.js:43`, open since 2026-09-28T19:01:08Z, and the landing did not touch it.
- **RD-1077 meets its own done-when.** The full audit reads 0 on the changed lock. That reading is relayed from N215's `aud-head.out`, which I read whole and which gate (e) checked. The production audit is unchanged, and hosted `audit-production-deps` reads success. The drafter proposes MOVE to Testing (NexusAI `CLAUDE.md:302`).
- **The RD-1076 nit is a records fix, carried as COMMENT-1076.** It corrects what made B2465's C76 note stamp NONE:
  - The stale words are now placed right: "not yet on main" is in the BLUF only, and "same way today" is in the Detail.
  - It names the unclosed parenthesis in RD-1076's Detail (7 open, 5 close).
  - It gives the line numbers at main (+3 except 571).
  - It corrects B2465's sentence "carries a failure when a kept link is removed or replaced", which RD-1079 makes false for a new symlink.
- **RD-1076's own finding is a CODE change** (a swap inside a run). It stays owed to a build lane (NL2) and is not in this kit's writes.
- **Gate B2512 findings F1 to F5 (all Info) each have a destination:**
  - F3 and F4 are stated in the RD-1077 texts.
  - F5 is already on RD-1004 (comment 41625, read whole), so it is only named as Related.
  - F1 and F2 go into no text.

## Template
The form is **kit B2465** (`2026-12-02_B2465_SEAT-R386_nexusai-records-pr290.md`). It is the newest landed NexusAI records kit by `ls -t`; R386 reached READY. I read it whole (184 lines, two pages), including its Stamp, where Tuesday set COMMENT-1076 to NONE and said why.

## Facts re-measured (instrument; control)
| fact | instrument | control |
|---|---|---|
| main b16d08e0, parents | `gh api -X GET commits/main` 10:16:39 | PR 291 `merge_commit_sha` equal |
| PR 291: 1 commit, 1 file, +3 -3 | `pulls/291`, `compare 15e5c1c0...b16d08e0` | compare lists the same blob `bb714b05` the gate predicted |
| Dependabot 151 fixed; census 0 open / 122 fixed / 0 dismissed | `dependabot/alerts/151`; paged lists by state | `fixed` 122 fires on the same instrument (B2509C at 05:27 read 121 + 1 open) |
| code-scanning 151 open, different rule | `code-scanning/alerts/151` | — |
| code scanning on main 22 / 223 / 7; analyses 29/0/0 at b16d08e0 and 15e5c1c0 | paged lists, `code-scanning/analyses` | same as B2465's 15e5c1c0 figures |
| 8 check-runs; 5 runs; Deploy demo skipped, 0 pending; variables 0/0/0, org 403 | check-runs, `actions/runs?head_sha=`, `pending_deployments`, variables GETs | the org GET printed its 403 message |
| Build logs VERDICT PASS 6901/446, `Z PASS ` 446, `Z FAIL ` 0 (both) | job logs `--allow-escape-sequences`, ANSI stripped | the PASS count fires in the same file. **A false zero was caught:** my first PR-log read without the flag and with stderr discarded wrote 0 bytes and counted 0/0. The kit now says to print the byte count first |
| lock: one cross-spawn, 7.1.2 at :2953, dev; execa 5.1.1 `^7.0.3` at :3498; 617 entries; chain via jest-changed-files | raw at b16d08e0 plus a python parse | evid.py planted wrong line reads DIFF |
| RD-1077 / RD-1076 To Do, 0 comments, labels, no links; transitions 10 rows incl. 31 In Review to Testing | Jira GET (`full.py`, transitions) | RD-1073 reads 1 comment (non-zero path) |
| board: cross-spawn 3, GHSA 1, "pull request 291" 0, both markers 0, key > RD-1079 0 | `search.py`, 27 rows | docker 70; DSXSPAWN-287-02DEC 1; RD-99999999 0 |
| RD-1076 stale-word placement and parentheses | split by heading, `rd/RD-1076.json` | "not yet on main" Summary 0 vs BLUF 1 |
| B2455 / B2512 quotes | quotes.py (backticks stripped) | planted quote MISSING |
| scanner | the project's `scan1947.py` (sha `3707dc37c4795fbf`), mode jira | 9 controls each 1 hit |

## D-decisions (drafter's, Tuesday can overrule)
- **D1 Records-only shape.** No code is owed by this lane: RD-1077's fix is on main, and the RD-1076 nit is wording. RD-1076's real fix is code, so it is left out as an owed line.
- **D2 No create.** No new finding needs a ticket: F5 already sits on RD-1004, and F1 is a landing practice.
- **D3 No records file.** HISTORY and CLARIFICATIONS for PRs 286 to 291 are left to one later records-file pass. The newest HISTORY heading is the 2026-12-02 entry for 283 to 285. This follows B2465's Q-6.
- **D4 Single fill-in** (`<<STATE-1077>>`). Everything else is frozen, because the merge Build has already concluded. The seat's comment check re-proves every figure and refuses on any difference.

## Q-questions for Tuesday (each with a default)
- **Q-1 Model:** Sonnet (row C7, line 97; the texts are frozen). Default **Sonnet**.
- **Q-2 Seat id R395:** R393 and R394 are left to lanes A and B in commission order. At 10:26:23, `R39[3-9]` matched only this kit's own two files. Default **keep R395**. If lane A or B took R395, rename to R396.
- **Q-3 MOVE-1077:** the acceptance is met, and line 302 sends a code change to Testing. Default **MOVE**. The slot's own default is NONE until stamped.
- **Q-4 Gate F1** (main's ruleset requires no build check): a ticket of its own? Default **no** (Info; the landing practice reads every row).
- **Q-5 RD-1078 and RD-742:** the sweep folded RD-1078 into "the RD-1076 nit pass". RD-742's "31 high" is stale now that the full audit reads 0. Default: **a later records pass**, since this kit did not read PR 287.
- **Q-6 Records files for PRs 286 to 291:** default **one later records-file pass**.

## Unmeasured
- The full npm audit on any hosted runner. None runs it; the only `npm audit` line in the six workflows is `npm-audit.yml:44 --omit=dev`.
- A Windows run of a dev tool through cross-spawn 7.1.2.
- The 7.x tarball diff (the commit message's reading, relayed).
- The scanner's `--selftest` run by the drafter (I imported the file and fired 9 controls instead).
- The REFUSE 3 404 GETs.
- The organisation-level variables (403).

## Outside the fences (disclosure)
- I wrote only this report, the kit, its `.measured` sidecar, and scratch under `fleet/state/s368/d2529C/`.
- Reads only:
  - `gh api -X GET` under the NexusAI `GH_CONFIG_DIR`. One of these hit `orgs/datasecau/actions/variables`, which returned 403.
  - Jira GETs through the B2465 `jq.py` copy. The token was read in-process and never printed.
  - Read-only file reads of the N215 logs and STATUS, and of the B2465 and B2433 helpers and payload listing.
  - `tmux list-panes` once.
- No `decision_queue.sh` and no card read. No write in the project, on GitHub or on Jira. No `cd`.
- I read Tuesday's handover lines 75 to 95, today's and yesterday's daily notes (only the 1076 lines, by program), and the B2508 sweep (NexusAI lines).
