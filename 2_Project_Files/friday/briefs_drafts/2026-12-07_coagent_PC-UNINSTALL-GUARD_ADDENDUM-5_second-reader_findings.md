0 BLOCKERS, 5 FIXES

Second reader of `2026-12-07_coagent_PC-UNINSTALL-GUARD_ADDENDUM-5_landing-c2f59eb_DRAFT.md` (seat part = lines 1-35; `---` at line 36 by `grep -n -x -F`). Every OLD text below: `grep -c -F` = 1 in the whole file, on a line above 36.

## BLOCKERS
None. On (d): no sentence of the brief or ADDENDA 1-4 makes a Windows build of the landed head a condition of landing (grep of the five files for main/push/merge/land/fast-forward/force/BACKLOG/STATUS/last line, read). The only landing condition is ADD-4:34, "Friday checks the merged head in a clean clone, then sends a landing addendum" (a Mac clean-clone check). Brief:87 ("Clone your final head ... build `coagentd` release") is the PC appendix, which Friday sends; ADD-4:36 says "Nothing on Windows, no PC appendix step". ADD-2:3 states the intent that "the PC results already taken at `030241f` stay valid for the product code". See the risk note under CHECKED.

## FIXES
F1 (c, app check facts). OLD:
app check, folder `<APP CHECK FOLDER>`, its output ends `<APP CHECK OK LINE>` and `MERGE_CHECK_EXIT 0`
NEW:
app check, folder `/private/tmp/ac-ug1`, its output file ends with the two lines `APP CHECK OK pc-uninstall-guard fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` and `MERGE_CHECK_EXIT 0`

F2 (c, root check folder; `<ROOT CHECK LINE>` stays a slot until mc-ug1 ends; send only when it is green). OLD:
folder `<ROOT CHECK FOLDER>`
NEW:
folder `/private/tmp/mc-ug1`

F3 (b, refused push: the order says only STOP; it must forbid retry, rebase, merge, force, and give the STOP shape). OLD:
If refused, STOP and quote it.
NEW:
Quote what it prints. If refused (another lane may have landed in between): quote git's lines whole, then last line `STOP Q<n>: push refused: <git's reason>; what now?`. Do not push again, fetch, pull, rebase, merge, reset or force: wait for an order.

F4 (f and ADD-4:39 "last STATUS line `STOP Q<n>: <your question>?`"; the drafter's lay says "§3 uses it", but none of §3's three STOP shapes ends in a question). Three edits:
OLD:
last line `STOP Q<n>: main is <sha>, not c2f59eb` (or what differs)
NEW:
last line `STOP Q<n>: main is <sha>, not c2f59eb; merge which?` (or what differs, as a question)
OLD:
Not `M`: `STOP Q<n>`, no push.
NEW:
Not `M`: last line `STOP Q<n>: main is <sha>, not c2f59eb; merge which?`, no push.
OLD:
Main not `L`: `STOP Q<n>` with what it printed.
NEW:
Main not `L`: last line `STOP Q<n>: after the push main is <what it printed>, not fcfe303; what now?`.

F5 (f, §1 names only one possible last line). OLD:
the last line of STATUS after this order is `MERGED PC-UNINSTALL-GUARD`.
NEW:
the last line of STATUS after this order is `MERGED PC-UNINSTALL-GUARD`, or a `STOP Q<n>: …?` line from section 3.

## CHECKED AND FOUND RIGHT
- [git ls-remote, repo] `c2f59eb8d130cb592ea3a9e8f101737b1141abdb refs/heads/main`, `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 refs/heads/pc-uninstall-guard`, rc 0. Equal to Friday's figures.
- [git merge-base --is-ancestor c2f59eb… fcfe303…] rc 0: fast-forward holds. [git rev-list --count c2f59eb..fcfe303] 5 (c0836fa, 030241f, 6c81074, f576d97, fcfe303).
- [git log -1 --format='%H %P %s' fcfe303…] parents f576d97…, c2f59eb…; `Merge commit 'c2f59eb…' into pc-uninstall-guard`.
- (e) [git diff --name-only c2f59eb… fcfe303…], the paths that reach main, 7: `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`, `apps/desktop/src-tauri/windows/hooks.nsh`, `crates/coagent-daemon/src/datadir.rs`, `crates/coagent-daemon/src/main.rs`, `crates/coagent-daemon/tests/dn_help.rs`, `crates/coagent-daemon/tests/redirect_check.rs`, `crates/coagent-daemon/tests/win_redirect_check.rs`. All seven are in brief:76 Files (CLOSED); none outside it. No BACKLOG.md.
- [git diff --quiet f576d97… fcfe303… -- the 7] rc 0; [git diff --name-only f576d97… fcfe303… | wc -l] 17. §2 claims hold.
- [git show fcfe303…:hooks.nsh | grep -n] :156 `; AWAITING THE OWNER`, :168 KL box, :171 KE box; texts equal brief:65.
- (b) Push literal `git -C '<wt>' push origin fcfe303fbcd055cc61cbd1c64064beaeb5c362b3:refs/heads/main`: a full sha source, explicit `refs/heads/main` destination, no `+`, no `--force`; git refuses a non-fast-forward without them [REASONED]. Guard read of main immediately before (§3.2) and after (§3.3) present. [grep of 2_Project_Files/.git/config for push|mirror|force|follow] only a `win-followup` branch section; no `config.worktree` in `.git/` (ls) [READ].
- (b) Nothing between the checked head and the push changes the worktree or the sha: the only file written is STATUS at `coagent/5_Project_History/`, outside every git repo (ls -a of `coagent/`: no `.git`; the worktree's `.git` file points into `2_Project_Files/.git/worktrees/pc-uninstall-guard`). §1 and §4 forbid BACKLOG, hooks.nsh, any repo file. §3.1 checks HEAD = L and clean porcelain. Pushed sha is the literal fcfe303….
- (b) Other lanes: §3 says touch no other branch or worktree; delete nothing.
- (a) Every cited line number in §1 matches `cat -n` of the brief and addenda (R9:100, R8:99, ADD-2:5, ADD-3:14, ADD-4:15, :28, :34, :31, :13, :35-36, brief:12, :76, :83). The drafter's lay is right except ADD-4:39 (F4). Lines it did not list, read and found satisfied: ADD-4:27 "do not push" on a red run (runs green, STATUS ADDENDUM-4); ADD-3:3 "If you have not pushed yet, do these before the push" (done in R2).
- (f) §3.4 ends with L alone on a line, then `MERGED PC-UNINSTALL-GUARD`.
- STATUS [wc -l -c] 187 lines, 26943 bytes; `## ADDENDUM-4` at 149; last two lines `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3` / `READY FOR LANDING CHECK PC-UNINSTALL-GUARD`.
- Same shape as the 2C pattern order (read whole), with the added pre-push guard read.
- Risk note for Friday, not a text blocker [git diff --stat]: lane product code is byte-identical 030241f..fcfe303 (`datadir.rs`, `main.rs`, `hooks.nsh`, `win_redirect_check.rs`: empty, rc 0), so the PC results stand for the lane's own lines. But main brought 8 daemon-crate files into the same crate (`build.rs`, `src/{engine,invite,ipc,link}.rs`, tests; 1924+/36-). Landing puts a `coagentd` on main whose Windows compile of that combination nobody has seen [REASONED]. The order already lists this as "NOT behind it" and carried. Friday may want a card or an owner line on it.

## NOT CHECKED
- The root check's result (still running) and anything inside /private/tmp/ac-ug1 (I used the facts I was given, not the file). "each in a cargo home of its own" is not verified.
- The owner's ruling on the fuller sentences (§2), and the R2 verdict file.
- Whether `<wt>` is clean now, and the seat's pane state. I ran nothing in `<wt>`.
- No fetch; remote state is as of my one ls-remote. Main can move before the send.
