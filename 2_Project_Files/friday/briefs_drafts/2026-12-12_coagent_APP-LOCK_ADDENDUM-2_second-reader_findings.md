STATE: DONE 18:18:03 AEDT

# Second reader: APP-LOCK ADDENDUM-2 (landing step)

Opened 18:16:40 AEDT. Read whole: the DRAFT (46 lines, 7362 bytes), the drafter's notes, the model `2026-12-12_coagent_SCANNER-WIRE_ADDENDUM-4_landing-step.md` (46 lines, 6980 bytes). Read by grep/sed: the brief, ADDENDUM-1, the verdict lines cited, STATUS_APP_LOCK.md tail, the grants row. FINAL: `2026-12-12_coagent_APP-LOCK_ADDENDUM-2_landing-step_FINAL.md`, 47 lines, 8386 bytes. The DRAFT was not edited. Nothing run in R or the worktree but read verbs; no push, no fetch.

Counts: Blockers 0, Majors 2, Minors 3.

## Findings

### Major 1. The overtakes list misses brief line 29
- Where: DRAFT line 8 ("What this order overtakes") and line 3 (the re-read list).
- What: brief line 29 reads "Other lanes take this fix through their own merge-in of main after it lands; you touch no branch, worktree or STATUS but your own." A push to `main` touches a branch not the seat's own. A careful seat could read it as forbidding step 2 and stop, or worse read the order as self-contradictory.
- Read: `/usr/bin/grep -n -i -E 'push|main|never|only' <brief>`, hit 29 (quoted above). Every other hit read: 3, 9, 12, 23, 33, 41, 42 ("Never use the local branch main": agrees with "not through a local main"), 56, 57, 68, 77, 82, 92, 94, 95, 98, 108, 109, 125, 126 ("never force": agrees), 134 ("On any STOP: no push": agrees), 137, 139, 142 (file-name rule: the order writes no file), 143, 144, 146, 152, 154, 157, 160, 161, 163, 167: none else forbids a push or a write of main. ADDENDUM-1's hits (7, 8, 12, 13, 14, 17, 21, 25, 26, 30, 35, 36, 37, 38, 50, 51, 54, 55, 56, 68, 70, 73): only 17 bears on the push; none holds the word push.
- Repair: FINAL line 8 adds `line 29 "you touch no branch ... but your own"`; FINAL line 3 adds line 29 to the re-read list and "on branches" to its gloss.

### Major 2. The Authority placeholder did not say what Friday's check is (F7)
- Where: DRAFT line 5, `<FILLED AT ISSUE: the head.txt line and time>`.
- What: it would let the issuing hand write a bare "GREEN" that reads as if Friday checked the app's locked build. Friday's check is `coagent_merge_check.sh` on branch app-lock at the head, `scripts/check.sh` (the root workspace) in a fresh clone; the app's locked build rests on the verdict's point 3 (lines 35 to 49, read by sed: 3a build exit 0, 3b clippy, 3c root build, 3d tests 164 passed, 3e pin, 3f deny).
- Repair: FINAL line 5 names the check's script, branch, full head and "the root workspace" inside the one placeholder, and puts the app's locked build on the independent check's point 3 in the sentence before it. One `FILLED AT ISSUE`, one `<HH:MM>` (counts below).

### Minor 1. Non-ASCII ellipses
- Where: DRAFT lines 5 and 8 and 38 (`…`); the model has two.
- Read: `LC_ALL=C /usr/bin/grep -n -c '[^ -~<TAB>]'` printed DRAFT 3, model 2 (positive control), FINAL 0.
- Repair: `...` in the FINAL.

### Minor 2. The order did not name its own issued file (F3)
- Where: DRAFT line 3 "first re-read whole this file".
- What: a new seat after a compaction may not hold the name; ADDENDUM-1 line 14 tells it `_DRAFT`/`_FINAL` files are not instructions.
- Repair: FINAL line 3 names `2026-12-12_coagent_APP-LOCK_ADDENDUM-2_landing-step.md` in Friday's briefs_drafts.

### Minor 3. The push line and table were exact to 7 characters (F2)
- Where: DRAFT lines 21 and 38.
- Repair: FINAL line 21 gives the prefix rule, two dots, full new SHA `-> main`, rc 0, 7-character example; table adds a row "a line with three dots between the SHAs, or a leading plus sign (a forced update)": lines whole, step 3 once, STOP Q8, no second push; the rc-0 row now says "the expected two-dot ... -> main line". `rev-parse --disambiguate` of both 7-character prefixes printed one SHA each in R (below).

## Attack list
1. Literals: 1a, 1b, 1c run in the worktree; outputs equal the order's (below). Push literal NOT run; read: left side full `4e6673a3e92e539b97cfbb142682ef680f11bb2f`, right `refs/heads/main`, no `+`, no `-f`/`--force`, path single-quoted in full, remote `origin` (`remote -v` prints `origin git@github.com:kamilkreiser/coagent.git` fetch and push). Found nothing.
2. SHAs: every command holds full SHAs; short forms appear only in STOP messages and the push-line example. Line numbers re-made: brief 7 (last-line forms), 28, 103, 140, 145, 148 (addendum file-name form), ADDENDUM-1 14, 17, 73, verdict 1, 35-49, 54, 100: each matches its quote. Missed sentence: brief 29 (Major 1).
3. Table: 11 rows, 2 cells each, none empty (13 table lines = header + rule + 11). Each outcome in the list has its row: reads not as named (1), main moved (2), app-lock moved (3), non-fast-forward (4), hook/host (5), network (6), three-dot or plus (7), rc 0 unexpected incl. `Everything up-to-date` (8), read-back differing (9), success (10), other (11). First-applies keeps it single: a forced line with rc 0 hits 7 before 8.
4. Chaining: the push is its own command; 1c and 3 each own; only 1b uses `; echo "rc=$?"` after an unpiped command. No `$?` after a pipe. Found nothing.
5. Q8: free. `grep -i -c 'Q8'` brief 0, ADDENDUM-1 0, STATUS 0; positive control `Q7` in ADDENDUM-1: 5.
6. Re-read: the first paragraph names this file, brief lines, ADDENDUM-1 lines, STATUS last 30 lines. `ls -d` of brief, ADDENDUM-1, STATUS_APP_LOCK.md, STATUS_SCANNER_WIRE.md, the verdict, `/private/tmp/apl-259b05`: all printed, rc 0.
7. NOT list: no commit, merge commit, rebase, squash, amend, file change, branch or worktree removal, scratch removal, build, test, deploy, tag, release; nothing for the owner; other lanes live. Complete.
8. Name `..._landing-step.md`: none of the nine words. ASCII after Minor 1. Length 47 lines / 8386 bytes vs the model 46 / 6980 (the longer push rule and one more row).

## Friday's rulings against the FINAL
| Ruling | FINAL | Where |
|---|---|---|
| F1 `MERGED APP-LOCK` fourth form kept in step 4, out of overtakes | applied | line 27; line 8 does not name it |
| F2 any abbreviation; two dots, no plus, full SHA `-> main`; 7-char example; table row for three dots / plus | applied | line 21; table row 7, row 8 |
| F3 issued name | applied | line 3 |
| F4 scratch folder | applied, no change needed: `/private/tmp/apl-259b05` | line 44 |
| F5 last 30 lines of STATUS kept | applied | line 3 |
| F6 ls-remote order and form | applied, the draft already matched; "git sorts them by name" added | lines 17, 24 |
| F7 one placeholder, one `<HH:MM>`, no over-claim | applied | lines 1, 5 |
| F8 main not N: STOP, no push, no merge-in | applied | line 17; table row 2 |
| F9 byte for byte; BACKLOG:2476 wording not made | applied | line 44 |

F4 evidence: STATUS line 3 "`<apl>` = `/private/tmp/apl-259b05`"; ADDENDUM-1 lines 7 and 12 the same; brief line 137 names the pattern `/private/tmp/apl-<6 hex>`; `ls -d '/private/tmp/apl-259b05'` printed the path.

Grants row (EXPIRING-GRANTS.md line 12): the order's quoted words "FRIDAY: start the wizard fix round, then do as much as possible of the remaining-work list" are the row's words (the row goes on "with as many agents in parallel ..."). Its reading covers "every build lane ... each behind its independent check and Friday's merge check"; NOT covered: section E owner decisions, signing, spend, deploy, publication, repository visibility, history rewrite, switching the gate on for real use, anything outside this project. A fast-forward of a checked head onto the project's own main is none of these: inside.

## Literals run, with output
1. 18:16 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' ls-remote origin refs/heads/main refs/heads/app-lock | od -c | head -12`: bytes show `4e6673a3e92e539b97cfbb142682ef680f11bb2f\trefs/heads/app-lock\n7034b233cfd781eec5802c97550e67fd95d0bacb\trefs/heads/main\n` (TAB, full refs, app-lock first).
2. 18:16 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' log -1 --format='%H %P %T' 4e6673a3e92e539b97cfbb142682ef680f11bb2f`: `4e6673a3e92e539b97cfbb142682ef680f11bb2f 7034b233cfd781eec5802c97550e67fd95d0bacb 5ad40fa53d6ee698d3cc67c7465591d89b70afa5`
3. 18:16 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' merge-base --is-ancestor 7034b233cfd781eec5802c97550e67fd95d0bacb 4e6673a3e92e539b97cfbb142682ef680f11bb2f; echo "rc=$?"`: `rc=0`
4. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' remote -v`: `origin	git@github.com:kamilkreiser/coagent.git (fetch)`, `(push)`.
5. 18:16:53 `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock' ls-remote origin refs/heads/main refs/heads/app-lock; echo "rc=$?"; date`: `4e6673a3e92e539b97cfbb142682ef680f11bb2f	refs/heads/app-lock`, `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main`, `rc=0`.
6. `/usr/bin/grep -n -i -E 'push|main|never|only' <brief>` and `... |_DRAFT|Q7|Q8|tmp' <ADDENDUM-1>`: hits as listed under Major 1.
7. `/usr/bin/grep -n -i -E 'Q8|apl-|tmp/' STATUS_APP_LOCK.md`: lines 3, 57, 172 (apl-259b05; no Q8). `grep -i -c 'Q8'` brief/ADDENDUM-1/STATUS: 0/0/0; `grep -i -c 'Q7'` ADDENDUM-1: 5.
8. `ls -d` of the six paths (attack 6): all printed, `rc=0`. `tail -n 3` STATUS: blank, `4e6673a3e92e539b97cfbb142682ef680f11bb2f`, `READY FOR QA APP-LOCK`.
9. `/usr/bin/grep -n -F 'FRIDAY: start the wizard fix round' EXPIRING-GRANTS.md`: line 12 (case-sensitive fixed string; it hit, so no false zero).
10. `sed -n '1p;35,49p;54p;100p'` verdict: line 1 `VERDICT: GO WITH NOTES — head 4e6673a3e92e539b97cfbb142682ef680f11bb2f`; 35 `## Point 3. The locked commands at HD: GO`; 54 `## Point 5. The join: GO`; 100 BACKLOG wording note. `sed -n '7p;148p'` brief: 7 holds `<B>`/`<wt>` names and (by `grep -n -o`) "last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA APP-LOCK`"; 148 the prompts rule.
11. `LC_ALL=C /usr/bin/grep -n -c '[^ -~<TAB>]'` DRAFT 3, model 2; `wc -l -c` DRAFT 46 7362, model 46 6980; `git -C R rev-parse --disambiguate=7034b23 --disambiguate=4e6673a`: one SHA each, the two full SHAs.
12. On the FINAL: `wc -l -c` 47 8386; `grep -c 'FILLED AT ISSUE'` 1; `grep -c '<HH:MM>'` 1; non-ASCII count 0 (rc 1; the same command found 3 in the DRAFT); table lines 13; SHA tokens: full `4e6673a3...` 12, full `7034b233...` 5, tree 1, short forms only in STOP text and the push example.

## Questions for Friday
1. The placeholder now reads `<FILLED AT ISSUE: coagent_merge_check.sh on branch app-lock at <full head>, scripts/check.sh (the root workspace) in a fresh clone, its head.txt line, exit and time>`. Fill it as one sentence in the model's form ("... which is GREEN: `scripts/check.sh` whole exit 0 at <time> in a fresh clone at `4e6673a3...`"), keeping "the root workspace"?
2. Brief line 29 is now in the overtakes list "for the ONE push of main". Keep it there? The alternative is to leave it out and accept that a careful seat may STOP on it.
