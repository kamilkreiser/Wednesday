STATE: IN PROGRESS 2026-12-12 19:21:47 AEDT

# DAEMON-LEFTOVERS ADDENDUM-8 (answer Q21): drafter notes

R = '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' (read verbs only). My helper folder: /private/tmp/claude-501/s/689213864191/scratchpad/dl8. No git write verb in R, no command in the seat's worktree, no cargo.

## Listing of B (19:21:47)
Lane files in B: the brief (plain, DRAFT, READ-ONCE), its second-reader findings, ADDENDUM-1 to ADDENDUM-7 (ADDENDUM-7 with its DRAFT, FINAL, drafter notes, second-reader findings, new-seat-paragraph DRAFT/FINAL/reader findings), QA-DAEMON-LEFTOVERS and QA-DAEMON-LEFTOVERS-2 papers. No ADDENDUM-8 before mine. Agrees with Friday's 19:21 listing.
The order the seat works: `2026-12-12_coagent_DAEMON-LEFTOVERS_ADDENDUM-7_fix-round-after-second-no-go.md`, 262 lines (`wc -l`), 55259 bytes, 17:44. Read whole.
Brief `2026-12-11_coagent_DAEMON-LEFTOVERS_brief.md`: 358 lines; read sections 4 (199-231), 6, 7, 8, 9 (199-284) whole.
STATUS: 671 lines (`wc -l`); read 580-671 whole (the whole ADDENDUM-7 part). Its last line `STOP Q21` (line 671).

## Facts, Friday's read beside mine
- F1 (Q21). Mine: STATUS 662-671. The seat's words match Friday's. One correction of Friday's F1 wording: the seat dates the fault to `7034b233` as main's head, and says the cause is lane SCANNER-WIRE's daemon Cargo.toml change (STATUS 659); APP-LOCK's BACKLOG text names commit `89d2e8b`. Both are consistent: `7034b233` is the main that carries it.
- F2. Mine (19:22): `git -C R diff --stat 7034b233… 4e6673a3…` = `BACKLOG.md | 5 +++++`, `apps/desktop/Cargo.lock | 5 +++++`, `2 files changed, 10 insertions(+)`. `log 7034b233..4e6673a3` = ONE commit, `4e6673a3e92e539b97cfbb142682ef680f11bb2f`, parent `7034b233cfd781eec5802c97550e67fd95d0bacb`. `merge-base --is-ancestor 7034b233 4e6673a3`: true. The lock hunks: ` "coagent-scanner",` after ` "coagent-roster",` in coagent-daemon's list (@@ -679,6 +679,7 @@), and `[[package]]` / `name = "coagent-scanner"` / `version = "0.0.1"` / blank (@@ -744,6 +745,10 @@). The BACKLOG hunk appends 5 lines at the end (@@ -2471,3 +2471,8 @@).
  - Comparison of the 5 lock lines BY PROGRAM (the seat's mended file is on disk where I may read it): `git hash-object /private/tmp/dl6-3019ce/r7/lk/X7/apps/desktop/Cargo.lock` = `c4836d6ee86799b99ddd78c1de4129980fa97393` = `git rev-parse 4e6673a3…:apps/desktop/Cargo.lock`. Byte-identical (135 883 bytes, `cat-file -s`). The seat's `lk/lock.before` hashes to `33ff7ae89e5f8dedcdc8dee918bce0ff87907555` = the app lock at `7034b233`, at `58ef160` and at `f12853dd` (all three `rev-parse`, 135 807 bytes).
  - APP-LOCK verdict line 1: `VERDICT: GO WITH NOTES — head 4e6673a3e92e539b97cfbb142682ef680f11bb2f`. Its landing order (47 lines): a fast-forward push of `4e6673a3…:refs/heads/main` (line 20), from main `7034b233` (line 10, 17). Friday's clean-clone check: not read by me (its result is a placeholder in the landing order, line 5).
- F3. Mine (19:22:05 to 19:22:08), `git -C R ls-remote origin refs/heads/main refs/heads/daemon-leftovers refs/heads/app-lock`: app-lock `4e6673a3e92e539b97cfbb142682ef680f11bb2f`, daemon-leftovers `58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3`, main `7034b233cfd781eec5802c97550e67fd95d0bacb`. Same as the seat's 19:19:59 and Friday's.
- X7 in R's object store: `git -C R cat-file -t f12853ddee7eae06b2c42203e751912b11eb3293` = `commit` (the worktree shares R's store). So X7, N1 and N0 are read by me, not taken from the seat: `log -1 --format='%H %P'`: X7 parents `d596751a…` then `7034b233…`; N1 `d596751a159d167ef24bdc684f4765ec544405cc` parent `1e563bb7…`; N0 `1e563bb773b9e3383be4d91225b94f780b474fca` parent `58ef160f…`. All as STATUS 594, 613. `cat-file -t` of 4e6673a3, 58ef160f, 7034b233: `commit` each.

## The trees
- `git -C R diff --name-only 7034b233 f12853dd` = 14 paths: BACKLOG.md, crates/coagent-daemon/{build.rs, src/engine.rs, src/relay_child.rs, tests/dl_cert_line.rs, tests/dl_confirming.rs, tests/dl_end_status.rs, tests/dl_orphan.rs, tests/dl_reconnect.rs, tests/dl_saved_port.rs, tests/dn_cert.rs}, docs/DAEMON.md, docs/M0-OUTCOMES.md, scripts/red-controls-daemon.sh. No Cargo.toml, no Cargo.lock, nothing under apps/.
- `merge-base f12853dd 4e6673a3` = `7034b233cfd781eec5802c97550e67fd95d0bacb`.
- So the second take-in brings exactly F2's two files. `apps/desktop/Cargo.lock`: X7's blob = MG's (`33ff7ae8…`), so only main's side changed it: no conflict there. `BACKLOG.md`: both sides appended after MG's 468 523 bytes: conflict.
- BACKLOG three-way, my folder (`git merge-file -p lane base main`, no repository): rc 1, marker lines 3 (one conflict hunk). The conflicted copy then hex-encoded in place (`bl.conflicted.hex`), the plain one no longer kept.
- Sizes by program (`bl.py`, `python3 -B -I`): M 462 494, MG 468 523, AL (4e6673a3) 469 585, X7 493 722. M prefix of MG, MG prefix of AL, MG prefix of X7: all True. Lane's bytes after MG: 25 199 (142 lines). AL's after MG: 1 062 bytes, 5 lines.
- The ADDENDUM-7 B2 rule (line 179-181: main's file, then the bytes the lane added after the merge base) reused: result 494 784 bytes, 2 620 lines, blob `d36b7837cc07e56d008d4ea9f0df8a929398439c` (python sha1 and `git hash-object` agree). M, MG, AL each a byte prefix of it; X7's file is not.
- The order's shell literal RUN with the target changed to my folder and `HEAD` replaced by `f12853dd` (at the merge, HEAD is N7, whose BACKLOG is X7's: Item 7's commit touches one app test file only): `{ git show 4e6673a3:BACKLOG.md; git show f12853dd:BACKLOG.md | tail -c +468524; } > bl.shellresult`: blob `d36b7837…`, `wc -l -c` 2620 494784. `head -c 469585 | cmp - bl.main` silent; `tail -c +469586 | cmp - bl.lane_added` silent; `wc -c bl.lane_added` 25199; control `head -c 469585 | cmp - bl.lane`: `differ: char 468527, line 2474`; offset proof `head -c 468523 bl.lane | cmp - bl.base` silent.
- Trees: `rev-parse <c>:apps`: 4e6673a3 `53ec1ba1406a0f1f2645d9e9182afd4a2f03c619`; 7034b233 and f12853dd `c7c8b6013595923f470ffb450367357f408ccecb`. Blobs: X7:BACKLOG.md `ab34aaa364313a20915e32c870c74a08a0fbd8cb` (= STATUS 612); N1:BACKLOG.md `3603cb9b…`; X7's n-3 test file `3efa1b0b96327beaf147f7eeaec556669ea9d9c4` (= STATUS 653).

## Who reads the two files (for A5)
- Root workspace: `git show 4e6673a3:Cargo.toml | grep -n -i exclude` → line 20 `exclude = ["spikes", "apps/desktop"]`. App workspace: apps/desktop/Cargo.toml lines 1-6 (its own `[workspace]`, members `src-tauri`). So root-workspace cargo commands do not read apps/desktop/Cargo.lock.
- Red script at X7: line 14 `cd "$(dirname "$0")/.." || exit 99` (repo root); its cargo lines 358, 365, 379 (root workspace). `git grep -c -I -F 'apps/'` over crates/coagent-daemon, scripts/red-controls-daemon.sh, scripts/env.sh: no output (0); control `git grep -c -F 'coagent'` over env.sh 9, red script 255.
- `git grep -c -I -i -E 'apps/|BACKLOG|Cargo\.lock'` over red script, build.rs, tests/common/mod.rs at X7: no output (0); control: `COAGENT_RED` counts build.rs 100, red script 255 (mod.rs no control from this pattern; the `apps/` grep above with its control covers the crate).
- `git grep -n -I -F 'BACKLOG.md' f12853dd -- . ':(exclude)*.md'`: 7 hits, every one a comment, doc comment or a text cell: Cargo.toml:54 and :64 (`#`), crates/coagent-audit/tests/gate_r5_wrapper.rs:4 and qa_fix_wrapper.rs:4 (`//!`), crates/coagent-roster/src/deputy.rs:443 (`///`), spikes/W4-windows-paths/src/disk.rs:7 (`//!`), spikes/W4-windows-paths/table.tsv:39 (a data cell's words; spikes are not a workspace member). None opens or includes the file. Control: the same grep with `-c` over `'*.md'` gives BACKLOG.md 23, README.md 1, … (the grep finds the string).
- Disk (19:22): `df -g`: /Volumes/Laptop-DEV 31 available; /System/Volumes/Data (/private/tmp) 48 available. The seat's own slot logs: app_slot.log 19:19:07 Laptop-DEV 31, Data 31; red_slot.log 18:33:35 Data 33; suite_slot.log Data 42 and 40. So the /private/tmp volume moves both ways (31 at 19:19, 48 at 19:22); Laptop-DEV steady at 31. `du -sh /private/tmp/dl6-3019ce` 4.2G. The floor (ADDENDUM-6 line 23, slot.sh): /Volumes/Laptop-DEV Available 5 or less is a stop; /private/tmp has no floor.

## STOP labels
`grep -o -h -E 'Q2[0-9]|Q[3-9][0-9]|Q1[0-9]'` over STATUS, the brief and ADDENDA 1-7, `sort | uniq -c`: Q10 9, Q11 3, Q12 23, Q13 11, Q14 21, Q15 8, Q16 8, Q17 24, Q18 4, Q19 12, Q20 5, Q21 9; nothing above Q21 (Q22 absent; control Q21 9). Next free: Q22.

## A3 (order of Item 7's commit and the second take-in)
`man git-merge` (git 2.54.0), lines 42-52: "git merge --abort … if there were uncommitted changes when the merge started … will in some cases be unable to reconstruct the original (pre-merge) changes" and "Warning: Running git merge with non-trivial uncommitted changes is discouraged: while possible, it may leave you in a state that is hard to back out of in the case of a conflict." Lines 253-256: "It is therefore recommended to always commit or stash your changes before running git merge." Lines 288-292 (PRE-MERGE CHECKS): "you should get your own work in good shape and committed locally". Git would ALLOW this merge (the dirty file is not one the merge updates), but a conflict IS expected (BACKLOG). ADDENDUM-7's own take-in ran on a clean tree (Step 0 (2) line 47, B3's porcelain line 187). Chosen: commit Item 7's change first (D4's commit and its list proof, moved before the take-in), then take main in. Nothing is pushed before D3 passes (Final, ADDENDUM-7 line 249), so moving the commit earlier leaves no untested head on origin.

## Rulings not applied exactly as written (for Friday)
1. A5's proof form ("every path that differs between the tree the run was made on and the new joined tree is one of F2's two files") cannot hold for (p1)/(p2) (made at N0 and y1, before the first take-in: N0 vs X8 differs in main's 9 paths too) nor, strictly, for B4 (made at X7; X7 vs X8 also differs in Item 7's app test file, which ADDENDUM-7 itself ordered after B4 without a re-run). Written: (p1)/(p2) stand because their claim is about N0 and the mutant tree, which this addendum does not touch, and ADDENDUM-7 already carried Item 1's test onto the joined tree through B4's suite (that row stands by the tree proof); B4's proof names three paths (F2's two and Item 7's file, under apps/desktop, which the root workspace excludes). Question 1 in the reply.

2. A7: the floor Friday asked to restate exists only on /Volumes/Laptop-DEV (ADDENDUM-6 line 23); the seat's note is about /private/tmp's volume, which has no floor. Written: no new floor; a build that fails there for want of space is T3 with a new cause. Question 2.
3. A2 "any other main is a STOP with no further act": written for main only; the other E0 reads (HEAD, porcelain, the test file's blob) also stop at Q22, by the same sentence form.
4. A5 table: the D3 row's ADDENDUM-7 log path `<r7>/logs/app_n3.log` already holds the failed run; the order moves the new log to `<a8>/logs/app_n3.log` so the old one stays (otherwise D3 is as line 208).

## More reads made after the first version (19:27 to 19:29)
- `git show f12853dd:scripts/red-controls-daemon.sh | grep -n -F 'dirname'`: exactly `14:cd "$(dirname "$0")/.." || exit 99`.
- `git grep -c -F 'BACKLOG.md' f12853dd -- '*.md'`: BACKLOG.md 2, README.md 1, crates/coagent-cli/README.md 1, … (nonzero: P3's control).
- `git diff --name-only MG AL -- Cargo.toml Cargo.lock crates/coagent-daemon/Cargo.toml crates/coagent-daemon/src/gate.rs scripts crates/coagent-daemon/build.rs`: nothing; `-- apps`: `apps/desktop/Cargo.lock` only. So the three protected paths main changed in ADDENDUM-7's Final keep MG's blobs at AL.
- `rev-parse <c>:Cargo.toml` at MG, AL, X7: `874bdf7469718c4c15583ad7063370012ca358a0` each.
- Placeholder check on the draft: `<HH:MM>` count 1; `FILLED` count 0.
- Names the order has the seat create: `<a8>` = /private/tmp/dl6-3019ce/r7/a8, `<a8>/logs`, `BACKLOG.base`, `BACKLOG.conflicted.hex`, `BACKLOG.lane`, `BACKLOG.lane_added`, `BACKLOG.main`, `<a8>/logs/app_n3.log`. None holds merge, push, start, deploy, continue, resume, archive, begin, proceed. The file name `…ADDENDUM-8_answer-Q21…` holds none either.

## Literals in the addendum: run or not
RUN (read-only form, by the drafter): `ls-remote` (in R, not the worktree); `cat-file -t 4e6673a3…` (R); `diff --stat`/`--name-only 7034b233 4e6673a3` (R); the BACKLOG rebuild (output to my folder, `HEAD` read as `f12853dd`); its four `cmp` proofs, `wc`, `hash-object`; `show AL:Cargo.toml | grep -n -F exclude` (P2); P3 and P4 greps at X7; the red-script `dirname` grep.
READ, NOT RUN (writes in `<wt>`, or names `N7`/`X8`, which do not exist): E0's four worktree reads; E1 (add, commit, its proofs); E2 (fetch, the take-in, `--diff-filter=U`); E3's marker grep and `xxd` on the worktree file, the rebuild into `<wt>`, add, commit; E4 entire; P1; every cargo command (D2's app fmt, D3).

## Figures copied, not re-made
- `5db54b6e969bd338ba761426b40bc6164c4684a4` (the test file's blob after D2): STATUS line 654 [ST]. It does not exist in R's object store as a commit's blob I could read (the file is uncommitted).
- The D3 error text (STATUS 656) and the seat's disk figures 46/31 (STATUS 670): [ST]; 31 at 19:19:07 matches its own app_slot.log, which I read.
- "15 paths" at E4: [DR] (14 RM + 1).

## Questions for Friday
1. A5's proof form: accept "stands" for (p1)/(p2)/Scope/B1-B3 because they are about trees this order does not change, and the B4 proof naming three paths (F2's two + Item 7's file)? Options: (a) as written; (b) re-run the daemon suite on X8 anyway (heavy, about 35 minutes by STATUS 618); (c) re-run suite and red subset (about 80 minutes). Written: (a).
2. /private/tmp floor: (a) none, as ADDENDUM-6 (written); (b) add a floor there (say 10 GiB) before D3.

STATE: DONE 2026-12-12 19:29:46 AEDT
