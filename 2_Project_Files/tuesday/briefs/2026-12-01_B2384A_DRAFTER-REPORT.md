STARTABLE: YES
# B2384A DRAFTER REPORT: lane L3, RD-1070, kit N203 (in-session drafter, Opus, read-only)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2384A_SEAT-N203_nexusai-rd1070-first-run-raw-writes.md` (174 lines; sha256 prefix `e123b44ca31c3ffa` at 05:20:39). Sidecar: `<kit>.measured` (111 claims, 111 measured; `stamp_check.py <kit>` exit 0; sidecar sha256 prefix `01c83d0ac60324ae`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2384A/` (`frozen/` the 12 files the kit pins, `gen/` the drafter's generators and prototype runner, `proto/` base and applied copies with `base.out`, `raw/`, `jira/RD-1070.txt`, `src/` the tarball unpacked, `standin/` a scratch git repository).

## BLUF
- RD-1070 is fully specified and wrap-only: **15 lines, 19 writes**, all in `static/js/first-run-setup.js`, and every line number the ticket gives (read at `e2079d5d`) is the same at `96636801` (PR 281 only rewrote lines in place). The kit covers every line the ticket names; nothing the ticket names is left out. The only thing left in RD-1070 is its own "Not measured" sentence.
- **One departure from the form (Q-2):** I froze the test file myself (11 cells: W01 to W08, one per ticket place; controls K1 and K2; source cell C1). I measured its red sets with a plain node prototype runner (not jest, no lock, using the expect, jest-mock and jsdom packages from seat N201's existing clone, read-only). Base: `FAILED W01,...,W08,C1`. Applied: `FAILED -`. Under the mutants: M1 `W01,C1`, M2 `W06,C1`, M3 `W07,C1`. I read each red's diff: an element or attribute was really added, not a lift error.
- The lane uses kit B2354C's frozen `lane2354.sh` unchanged, started with ADDENDUM-1's working-directory form, which is now written into Step 5. Seat N201 ran this runner for real (PR 281).
- Slots: `b2384a-nodot/lane` 17, `b2384a-nodot/whole` 16. **The L1 and L2 drafters should avoid 16 and 17** (Q-7).

## BASE-DEPENDENT FACTS (each re-checked by the seat at Step 1 or REFUSE 5)
| fact | value | instrument, at |
|---|---|---|
| origin main | `96636801d096601bfe665c1fb47db67c87ed9a0e`, open PRs 0 | `gh api -X GET .../git/ref/heads/main`, `pulls?state=open` length, 05:06:42 |
| script blob | `435a8f24fad5c203d7f7c35ee9fac5206b3ed3d4`, 5131 lines | contents `.sha` = `git hash-object` of the raw copy |
| applied blob | `db40c3c5e05c1d52a4c98ebd90a68ce84dbfbfe2` | `apply2384a.py apply` on a copy |
| new test path | absent (433 test files; control: rd1014-setup file present) | tarball of `96636801` |
| counts pair | 6822 / 431 -> PREDICTED 6833 / 432 after K | `scripts/verify-expected-counts.json` in the tarball |
| neighbours | 26, all present | `grep -l -F 'first-run-setup.js'` over 433 = 24, plus 2 all-scripts readers |
| refs `heads/b2384a` | 0 (control `heads/records` 62) | gh matching-refs, 05:15 |
| code-scanning open | 22, 0 in the script (control: server.js 13) | gh code-scanning alerts |
| lock | sha256 `46ee8841...`, 572 lines; `slots-jest` = `2\n`; queue-jest 0 | shasum, wc, od -c, ls |
| deploy | `deploy-demo.yml` runs on a push to main (paths-ignore `**.md`, `docs/**`, `tests/**`). Both jobs are gated on `vars.CI_DEPLOY_ENABLED == 'true'` and the repo has 0 variables, so it reads skipped (`Deploy demo 96636801 completed skipped`). `deploy.yml` runs on dispatch only. | workflow read in the tarball; gh actions/variables and runs |
| possible later main | R369's HISTORY.md-only PR (matched by `**.md` paths-ignore), which HOLD 20 allows; L1 and L2 backend landings, also allowed (they change the counts pair) | commission STATE; sweep 1.4 |

## FROZEN SENTENCES AND THEIR SOURCE LINES
- The RD-1070 scope sentence and its BLUF quote: `jira/RD-1070.txt`, Jira GET at 05:06:35 (status To Do; comments read 0 via the issue reader's last-3-comments call). The project's Jira key is read in process, never printed.
- "**Tuesday can authorise:** merges": NexusAI `CLAUDE.md` line 273. "Never squash, never rebase": `CLARIFICATIONS.md` line 2067 (grep -n).
- Model rows: `model-routing.md` line 93 (C3) and line 108 (G1); model id: `models_latest.json` line 17.
- The `escapeHtml` behaviour: `first-run-setup.js` lines 2946 to 2953 at `96636801` (awk).
- `collectArgs`: `static/js/csp-helpers.js` line 69, with line 74 building `'data-arg-' + i` and line 75 calling getAttribute. `removeTableFromDataSource`: line 2018.
- The lock caller rule: `nexusai-lock.sh` lines 3 to 4, and 130 to 170 read.
- "npm run verify -- --maxWorkers=2 --update-counts": the counts file's `_why`. `"verify": "./scripts/verify-suite.sh"`: `package.json` line 26.

## RAN (all read-only toward NexusAI; nothing in its checkout or repo written)
`gh api -X GET` for main, pulls, the raw script, the tarball, actions variables and runs, matching-refs and code-scanning alerts (under NexusAI's `GH_CONFIG_DIR`); a Jira GET of RD-1070 through a copy of the 11-30 `jq.py`; `grep`, `awk` and `find` over the tarball. Generators: `gen/mkapply.py` wrote `apply2384a.py`; `gen/gen.py` built the test file, reading the 15 new lines out of `apply2384a.py` with `ast`, so they are never retyped; `gen/mkstatic.py` derived `static2384a.py` from `static2354.py`; a here-script wrote `mut2384a.tsv` and `nb2384a.txt`. Then, all on copies in scratch: `apply2384a.py` check, apply, a second apply (REFUSED), check, revert and `cmp`; `node --check`; `git diff --no-index --numstat` read 15/15. The prototype runner `gen/shim.js` ran on base, applied and the three mutants; `mut2354.py` did and undid each mutant. `static2384a.py` ran A-A and A-K on a stand-in git repo (14 OK and 8 OK, PASS; a planted message fired 2 FAIL lines). `fillk2252.py` ran on the stand-in, and so did gitleaks (`no leaks found`). I also ran `names2252.py` (`names2252 count 4`, stdout discarded), the worktree slot computation and `lsof` on the two bands (0; control: 14 listeners), and `stamp_check.py --init`, filled the sidecar and re-ran it (exit 0). Load was 1.97 to 25 (OXPd seats); the prototype runs were seconds each.
**NEVER RUN:** jest in any form, npm, any lock acquisition, `judge2139.py` (my prototype prints its own CELL lines, not jest JSON; seat N201's real lane ran judge2139 on the same runner), `v2133.sh`, CodeQL, any git write in a project repo, and any Jira, board, mail or card call. `decision_queue.sh` was not run.

## CHAIN (inputs per step, each made by an earlier step or present at BASE)
This is the kit's chain table: Step 0 needs the frozen folder (it exists in scratch). Step 1 needs the checkout and origin. 1b needs LN and `apply2384a.py`. A0 needs WT, the frozen test file and apply. Step 5 needs A0's files, LN, `lane2354.sh`, `mut2354.py`, `mut2384a.tsv`, `nb2384a.txt`, `judge2139.py` and `reds.tsv` (A0). Step 6 needs Step 5 green, `static2384a.py`, `names2252.py` and `msg-A.txt`. Step 7 needs A, VF and `v2133.sh`. Step 8 needs Step 7's counts, `fillk2252.py` and `msg-A-K.txt`. Step 9 needs K. Step 10 needs BASE. The push needs 8, 9 and 10. No step needs a file that a later step makes.

## D-DECISIONS (the drafter's)
- D-1: The scope is the ticket's 15 lines exactly. The showValidationDetails summary values (3616 `healthPct`, 3621 `v.withData`, 3625 `v.missing`, 3629 `data.totalRecords || 0`) and validateDsData's `recordCount` (1915) are raw server numbers the ticket does not name. They are left under RD-1014, per the ticket's own sentence "The other writes of this script belong to RD-1014".
- D-2: The test file is frozen by the drafter. The seat copies it, and HOLD 70 allows ONE recorded correction if jest reads a cell differently from the prototype.
- D-3: I chose three mutants: 3656 (the attribute and text sample), 1965 (the attribute-only write) and 3271 (the counts). Each proves that a different kind of site is pinned by its own cell.
- D-4: The neighbours are the 24 test files that name the script plus primary-button-chrome and rd200-js-colour-corpus. The whole-suite runs at Steps 7 and 8 cover the rest.
- D-5: Each count goes through `escapeHtml`, as the ticket proposes. A count absent from an answer now writes nothing where it wrote `undefined`.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- Q-1 Opus builder (row C3, line 93) and a G1 gate, round 1 of 2. Default: yes (as kit B2354C).
- Q-2 Use the drafter-frozen test file, with one seat correction allowed under HOLD 70? Default: yes.
- Q-3 Keep the ticket's 15 lines only, and leave 3616, 3621, 3625, 3629 and 1915 under RD-1014? Default: yes. The alternative is to add them here as a 16th to 19th line, which needs a new frozen writer.
- Q-4 Accept that a missing count writes nothing instead of `undefined`? Default: yes; the page's default object already sets the fields.
- Q-5 jsdom cells and no real browser in this kit? Default: yes (as Q-5 of B2354C).
- Q-6 Should each lane branch (L1, L2, L3) commit its own K, with Tuesday regenerating K at the second and third landings? Default: yes (B2354B/C's Q-6; kit B2374D/N202 was that regeneration for PR 281).
- Q-7 Slots 17 (`lane`) and 16 (`whole`), and tell the B2384B and B2384C drafters to avoid them? Default: yes. For reference, the names `b2384b-nodot/run` and `b2384b-nodot/check` hash to 8 and 14, and `b2384c-nodot/run` and `b2384c-nodot/check` to 7 and 9: no clash with 16 and 17.

## UNMEASURED
- The jest readings of the 11 cells (only predicted from the prototype, though jsdom is the same 20.0.3).
- The 26 neighbours green after the change; the whole-suite pair; CodeQL on the diff.
- Real Linux and a real browser.
- Where each answer field comes from on a server.
- Whether L1 or L2 lands first, which moves the counts pair.
- The ages of the kits and panes at launch: I saw only R369 live at 05:08.

## OUTSIDE THE FENCES (disclosure)
- **Required node_modules from seat N201's clone.** The prototype runner loaded packages from `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/.tools/b2354c/clone/node_modules` (jsdom, expect, jest-mock) with plain node `require`. This only reads them; it is not jest, not npm and takes no lock. I disclose it because it executes code from a project folder.
- **Read seat N201's STATUS.** I read `1_Project_Definition/Briefs/2026-11-30_B2354C_STATUS.md` lines 1 to 75 and its gitleaks lines.
- **Read a scanner file.** `names2252.py` read `session-tools/b1375/scanlib1114.py` (its stdout was discarded).
- **Nothing forbidden read.** No `3_Access_Keys/` or `4_Credentials/` contents were read; the Jira key was read in process by `jq.py`. No `fleet/briefs_staged/`, `scoreboard.md`, `_ledger.md`, WEDNESDAY or FRIDAY tree was read.
- **Writes.** I wrote this report and the kit with its sidecar, plus files in my scratch folder only. That includes a stand-in git repository (`git init`/`commit` in scratch only).

Last drafter date: Tue  1 Dec 2026 05:21:30 AEDT
