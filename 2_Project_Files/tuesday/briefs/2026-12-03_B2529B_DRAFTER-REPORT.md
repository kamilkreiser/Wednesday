STARTABLE: YES (kit B2529B, seat C118, Opus; stamp_check exit 0, 206 of 206 claims measured; 17 slots to stamp, Q-1 to Q-3 STOP-class; the handover's "cross-spawn is not a Dependabot alert there yet" is SUPERSEDED: Dependabot alert 30 opened 2026-12-02T20:11:39Z)

# B2529B DRAFTER REPORT: Security Composer, cross-spawn lock change plus the #136 / alert 29 records

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2529B_SEAT-C118_composer-cross-spawn-and-records.md` (446 lines, 114443 bytes, sha256 `d296b97f8dd04f8bba30c7288eedf9310d16c66190e9d1b74e52ace9fc770e34`; 17 four-underscore slot lines; last line `READ-WHOLE-BY-TUESDAY: ____`). Sidecar `.measured` beside it (sha256 `b20a4409...`). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2529B/`. Drafter clocks by `date`: 10:18:20 first read, 10:36:05 last.

## BLUF
- **Cross-spawn is now Dependabot alert 30** in Composer (critical, GHSA-ghv9-86vm-4v8m, cross-spawn 7.0.6, development, transitive, vulnerable >= 7.0.0, < 7.1.0, first patched 7.1.0). It was opened at 2026-12-02T20:11:39Z, one second after alert 29 read fixed (20:11:38Z): the same rescan after #136 landed. The handover's line "not a Dependabot alert there yet" is out of date.
- **Part B, the fix, is the smallest npm writes:** `npm update cross-spawn --package-lock-only` moves the one entry from 7.0.6 to 7.1.2. That is one path (`package-lock.json`), 3 lines, and no manifest change, because eslint 10.16.0 already declares `^7.0.6`. It is the same shape as NexusAI PR 291. TRIAL on host copies of main `4f1c302d`:
  - the lock blob becomes `3f8abfa2...` and a second run leaves it unchanged (idempotent);
  - npm audit goes from 1 to 0, and the production tree is unchanged;
  - npm 10.9.8 accepts the new lock (`npm ci` rc 0);
  - the whole ci:node set equals base: 3345 tests, the same 2 citation rows red at both, and compare (0, 0, 0);
  - the content checks are unchanged (5db37614 / 5679855b);
  - an exercise runs `node -v` through cross-spawn 7.1.2.
- **Part R, the records owed** (it runs first and is light):
  - C-164 records the landing of #136 (squash `4f1c302d`, gate B2510 GO WITH FINDINGS), alert 29 fixed and alert 30 open.
  - New landing row #498, in the form of row #482.
  - Row #481: one sentence that closes items (4) and (5). For (5) it says "cause removed", as gate B2510 Info 3 asks.
  - Row #252 (PCOMP-91): one sentence saying its deploy is the one C-163 records.
  - A JIRA.md bullet and a history entry.
  - Jira, through ONE frozen program (dry run at drafting rc 0, 10 of 10 controls fired, POST 0): one new Task for alert 29 and #136 (label `plan-comp-<row>`), moved to Done under slot J3, and one facts-only comment on PCOMP-91 that moves nothing. **No write on PCOMP-8.**
- **Nothing deploys.** Composer has no deploy workflow: a merge runs only GitHub's dynamic CodeQL. The deploy is a manual `remote-update.sh` on the VM, which is not in the repo (`DEPLOY.md:31`). The kit names no deploy. A merge of Part B is Tuesday's landing (head-pinned squash, CodeQL).
- **Form used:**
  - Part B: kit B2509D (`2026-12-03_B2509D_SEAT-C117_composer-minimatch-alert29.md`, the newest landed Composer build kit, found by `ls -t` in `tuesday/briefs/`), with the B2509C/N215 kit (NexusAI 291) as PRIOR WORK.
  - Part R: kit B2459 (`2026-12-02_B2459_SEAT-R384_composer-records-c116-deploy.md`, the newest landed Composer records kit, root merge `7fe2206c`), with C-148 (the PR #128 landing) as the entry model.

## Facts re-measured (instrument; control)
- Code main `4f1c302d53391819637ce0c623586610cfa7cc6b`:
  - one parent `58ccf134`; its tree `3584da60` equals #136 head `67522b6e`'s tree (`gh api -X GET git/commits`);
  - compare `58ccf134...4f1c302d`: ahead 1, `package-lock.json +97 -125`, `package.json +0 -8`;
  - check runs 2 of 2 success; open PRs 0;
  - `matching-refs/heads/b2529` 0 rows (control `heads/b2509d` 1 row).
- Alerts: the all-states list (paged) holds 30 rows, 29 fixed and 1 open (control: alerts 28 and 29 read fixed). Advisory GET: two ranges, and the lock has no 6.x copy.
- Lock at main: one `node_modules/cross-spawn` 7.0.6 entry (`package-lock.json:2087`) and one consumer, eslint `^7.0.6` (`:2200`). No source file names cross-spawn (control: the eslint search finds `package.json` and `eslint.config.js`).
- Registry (10:19:05): `7x` = 7.1.2, `latest` = 8.0.0. 7.1.2 has the same three dependency ranges as 7.0.6 and engines `>= 8`.
- Root records at `7fe2206c`:
  - C-163 is the newest entry (next C-164); row 497 is the newest row (next 498);
  - rows #252 and #481 each split into 5 fields;
  - nothing of #136, alert 29, alert 30, cross-spawn or PCOMP-91 is on any record (`str.count` 0; controls C-163 2, 4, 1, 4).
- Jira (10:20:39, control PCOMP-9999 404):
  - counts 130 / 58 / 72;
  - minimatch, dependabot, cross-spawn and both GHSA ids return 0 (control deploy 88);
  - PCOMP-91: Backlog, labels composer-seed-1023, held, plan-comp-252, 0 comments, changelog 0;
  - PCOMP-8: Backlog, 2 comments (41599; 41637 by B2459), changelog 0.
- Panes (10:21:58): no Composer pane. Heavy lock, git lock and `.tools/b2529b` all absent.
- Host CI trial: load1 6.9 to 12.1; base 41 s, head 40 s.

## D-decisions (the drafter's)
- **D-1 One seat, two parts, records first.** Part R is light and needs no lock. Running it first puts the owed records and the ticket on file even if Part B stops on load or Docker.
- **D-2 The new Task carries alert 29 only** (the commission's scope). Alert 30's record and ticket belong to the records pass after Part B lands, because its fix is not on main yet.
- **D-3 PCOMP-91: comment only, no move.** Its whole content is the deploy that C-163 records (the same four read-only engagements; the migration was already in the ledger). Moving it, and moving PCOMP-8, is Tuesday's word. The frozen program cannot do either.
- **D-4 Row #481 (5) says "cause removed".** Gate B2510 Info 3: npm 10.9.8 exited 0 in the image, so the error was never reproduced there.
- **D-5 Shared scripts are copied, not refrozen.** heavy.sh is derived from C117's copy by a two-token replace (result sha256 `ecca0204...`, made the same way by the drafter). vcompare_c117.py is copied byte for byte. The scanner is the project's `textscan_b1808.py` from `.tools/b2459/scripts` (sha256 prefix `2015cfcf`).
- **D-6 Hidden characters.** The ZWSP plant in checks/scan was written as an ASCII escape, so the kit carries no hidden character. The only non-ASCII character in the kit is a `§` inside the verbatim quote of PCOMP-91's summary.

## Q-questions for Tuesday (each with its default; the defaults are written into the kit)
- **Q-1 (STOP-class) Shape:** npm update cross-spawn, lock only (default).
- **Q-2 (STOP-class) Registry moved past 7.1.2:** STOPPED: NEEDS TUESDAY (default).
- **Q-3 (STOP-class) Deploys:** none (default).
- **Q-4 Level:** opus (default); alternative: split into two Sonnet seats.
- **Q-5 Jira:** one Task moved to Done, one comment on PCOMP-91, nothing on PCOMP-8 (default). Alternative (d): no Task at all, per the C-148 "No ticket" precedent for landing rows #480 and #482. Note that the 12-03 sweep's Q5 default asked for one ticket.
- **Q-6 Gate:** G1 code-only on Part B (default).
- **Q-7 Order:** Part R first (default).
- **Card ids:** the kit names none and needs none. Part R cites C-163 for the deploy rulings, and the text scan asserts the card-id shape count is 0.

## UNMEASURED
- Everything in Docker: the in-image ci:node run, test-db, the web image, and the image's npm on the new lock (only `npx npm@10.9.8` on the host was run).
- The PR search `is:pr cross-spawn` (not run; the kit says so).
- The seat-only outputs: the clone's `status --porcelain`, `--apply` and its read-backs, the records commit and merge, identity prints, pane checks.
- Organisation-level Actions settings.
- Whether a new Task's workflow offers transition 41 = Done. The program checks this at apply before moving and STOPs if not; PCOMP-8 and PCOMP-91 both offer it.

## Chain-step inputs (MEASURED LITERALS 4)
| Step | Inputs | Produced by |
|---|---|---|
| R1 | gh GETs, builder STATUS, verdict, root `main` | exist at BASE |
| R2 | record files at root `main`, Step-0 date | BASE / Step 0 |
| R3 | spans (kit), scanner copy, names.json | kit / Step 0 copy / BASE |
| R4 | payloads.json, moves.json, frozen program, R2 fills | R2/R4 by program, Step 0 extract |
| R5 | R4 files and dry-run exit 0 | R4 |
| R6 | spans, R2 fills, `jira-apply-log.json` | kit, R2, R5 (or held variant) |
| B0 | `2_Project_Files`, deploy key, S9 | BASE / slot |
| B2 | clone at S2, heavy.sh, run_steps, ci_steps, exercise | B0 / Step 0 |
| B3 | 12 manifests and lock at S2, alert30.json | B0 / R1 |
| B4 | clone with the new lock | B3b |
| B5 | `base_whole.json`, `head_whole.json`, vcompare | B2, B4, Step 0 |
| B6 | the commit-msg body (kit) | kit |
| B7 | HEAD commit, B3c tools, scan_c118 | B6 / Step 0 |
| B8, B9 | pushed sha | B7 |

## Outside-the-fences disclosure
- `npm audit --package-lock-only` POSTed the lock's package names to the npm registry, twice.
- `npm ci` and `npx -y npm@10.9.8` downloaded packages into the scratch folder only.
- One `cd_none=1` variable was set by accident in one shell command. It was harmless: no `cd` ran.
- The Jira dry run sent 11 GETs and 0 POSTs.
- No write in any project. No git write verb in any project repo: one attempted `symbolic-ref` read was refused by the hook and replaced with `rev-parse --symbolic-full-name`. No docker, no az, no card or mail.
- `decision_queue.sh` was not run.
- `jira_lib` read the project `.env` in-process; no value was printed.
