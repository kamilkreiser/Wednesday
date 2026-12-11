From Friday, Sat 2026-12-12 04:54 AEDT. Seat LINK-UI only. ADDENDUM-5 to your brief `2026-12-11_coagent_LINK-UI_brief.md`: landing after GO WITH NOTES. READ WHOLE.

You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_LINK_UI.md`) under a new heading `## ADDENDUM-5 (main taken in, then landing)`, last line `IN PROGRESS: ADDENDUM-5 <step>` while you work. Record this file's `wc -l -c` in STATUS. ADDENDUM-1 to ADDENDUM-4 stand except where named below. Where this order is wrong about the code or git, git wins and you say so in STATUS. After a compaction, re-read this file and your STATUS whole before any act and say in STATUS that you did.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui'` (single-quoted, written out in full in every command; never `cd`). `B` = your scratch `/private/tmp/lk-3fb320`, written out in full in every command (this order writes `B/…` in prose only; a relative `B/…` in a command is wrong). `M` = `82617aeec08413eade5180d3596ca2eebd44e22b` (your base). `H` = `179f738ecedeea0a91f71d7fccd19ce4f01688bc` (your head, the one checked). `P` = `fc59c31c648cbfaf0d3c1846ca25af8904edc860` (main now: lane PAIR-HARDEN landed). `X` = the merge commit step 2 makes; `Y` = the commit step 3 makes (the head that lands). Write every SHA in full in commands; in zsh write `"${H}:BACKLOG.md"` with braces.
STOP labels: your STATUS has fired none; your brief and ADDENDUM-3 named Q1 to Q7, Q10 and Q-DISK. This order adds five and nothing else: **Q11** a read before the merge not as named; **Q12** the merge-in or a proof of it not as named; **Q13** a run on the final tree not green or not as counted; **Q14** the append or the scope proof not as named; **Q15** the landing not as named. Write the cause on the line above each STOP line. The same cause again after an answer: `STOP Q<n> AGAIN`. On any STOP: no push, no merge, no fetch, no reset, no abort, no force; wait for an order.
Tags: [G] = the drafter computed it from git objects with read verbs only (`cat-file`, `ls-tree`, `hash-object` without `-w`, Python over the blobs), with controls; no trial merge was made in the repository. [V:n] = line n of the verdict. [DR] = reasoning, unrun: confirm it. [SR-G] = the second reader recomputed it independently (shell heredoc in zsh and bash, `git hash-object` without `-w`, trees by `git mktree --missing` in its own scratch repository).

## 1. What this order overtakes
- Brief section 4 "Push only `link-ui`, never `main`" and ADDENDUM-3's Final "Push `link-ui` only": overtaken for the ONE push of `main` in step 6, and for nothing else. "No force" stands.
- ADDENDUM-2's "make no merge commit, run no `git merge`": that was for `M`. Brief section 5's merge-in form (`git merge <sha>`) is replaced by step 2's command. RULED A.10 "no fetch by you, ever" stands.
- RULED A.10's last line `READY FOR QA LINK-UI` is not written again: the check is done (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_LINK_UI_2_verdict.md`, 431 lines, line 1 `VERDICT: GO WITH NOTES — head 179f738ecedeea0a91f71d7fccd19ce4f01688bc`). This order ends in `MERGED LINK-UI`.
- Brief section 5's "whole suite again" after the merge-in runs once, in step 4, on `Y`'s tree (the tree that lands), not on `X`'s.
- Brief section 3's scope check and forbidden-set form (both read from `82617ae…...HEAD`) are not run after the merge: from `X` on they list main's 10 paths too. Step 5's comparisons replace them.
- Brief section 4's floor of 2 GiB on `/Volumes/Laptop-DEV` is raised to 6 GiB; the 8 GiB floor on `/private/tmp` stands. Every target, copy and scratch folder of this order is under `B` on the system disk.
- Brief section 5's R4/R5 rows, UNVERIFIED list and MERGE-IN NOTE: your lines at `179f738` stand; you do not write them again.
- The base of `BACKLOG.md`'s byte prefix is `X`'s file from step 2 on.
- You change no file but `BACKLOG.md` (step 2's resolution and step 3's append) and your STATUS. In `B` you add only the new folders and files this order names.

## 2. Take main in (one merge commit; no product change)
A git command of this step that fails in a way not named here: quote its lines whole, `STOP Q12`.
- 2a. Reads, each quoted:
  - `git -C '<wt>' ls-remote origin main link-ui`: main `P`, link-ui `H`. Main not `P`: `STOP Q11: main is <sha>, not fc59c31; take in which?`. link-ui not `H`: `STOP Q11: origin's link-ui is <sha>, not 179f738; what now?`.
  - `git -C '<wt>' rev-parse HEAD` prints `H` and `git -C '<wt>' rev-parse --abbrev-ref HEAD` prints `link-ui`; otherwise `STOP Q11` naming what it printed (a commit of yours since READY included).
  - `git --no-optional-locks -C '<wt>' status --porcelain` prints no line; a line: quote every line, `STOP Q11`.
  - `git -C '<wt>' cat-file -t fc59c31c648cbfaf0d3c1846ca25af8904edc860` prints `commit` (the drafter read it so in the repository [G]); otherwise `STOP Q11` (no fetch).
  - `git -C '<wt>' merge-base 179f738ecedeea0a91f71d7fccd19ce4f01688bc fc59c31c648cbfaf0d3c1846ca25af8904edc860` prints `M` [G]; otherwise `STOP Q11`.
  - `ls -d /private/tmp/lk-3fb320/merge5 /private/tmp/lk-3fb320/copies/y5 /private/tmp/lk-3fb320/copies/p5 /private/tmp/lk-3fb320/root-y5 /private/tmp/lk-3fb320/t-y5 /private/tmp/lk-3fb320/ity5 /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh` prints `No such file or directory` for each of the seven (none of them existed at the second reader's read); one exists: `STOP Q11` naming it.
  - `df -g /private/tmp /Volumes/Laptop-DEV`: at least 8 GiB available on `/private/tmp` and at least 6 GiB on `/Volumes/Laptop-DEV` (the second reader read 177 and 13); below a floor: `STOP Q-DISK`.
  Every one as named: 2b.
- 2b. `mkdir /private/tmp/lk-3fb320/merge5` (no `-p`). Then exactly `git -C '<wt>' merge --no-ff --no-edit fc59c31c648cbfaf0d3c1846ca25af8904edc860`. Expected [G; the check's tree B, [V:287]]: one conflict, `BACKLOG.md`. Both sides appended after `M`'s last line: `M`'s file (428 997 B) is a byte prefix of `H`'s (437 516 B, +55 lines) and of `P`'s (431 842 B, +9 lines); `M..P` has 11 paths, `M..H` 22, and they share only `BACKLOG.md` [G] [SR-G].
  - `git -C '<wt>' diff --name-only --diff-filter=U` prints exactly `BACKLOG.md`: 2c.
  - It prints any other path: `STOP Q12: conflict in <each path>; resolve how?`; do not resolve, abort or commit.
  - Git reports no conflict and makes the commit itself: go to 2e; its figures decide.
- 2c. Before any rewrite, each output quoted (the three commands for the copies first, then the cut, then the count):
  ```
  cp '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui/BACKLOG.md' /private/tmp/lk-3fb320/merge5/BACKLOG.conflicted
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' cat-file blob "fc59c31c648cbfaf0d3c1846ca25af8904edc860:BACKLOG.md" > /private/tmp/lk-3fb320/merge5/P_BACKLOG.md
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' cat-file blob "179f738ecedeea0a91f71d7fccd19ce4f01688bc:BACKLOG.md" > /private/tmp/lk-3fb320/merge5/H_BACKLOG.md
  tail -c +428998 /private/tmp/lk-3fb320/merge5/H_BACKLOG.md > /private/tmp/lk-3fb320/merge5/H_block.bin
  wc -c /private/tmp/lk-3fb320/merge5/P_BACKLOG.md /private/tmp/lk-3fb320/merge5/H_BACKLOG.md /private/tmp/lk-3fb320/merge5/H_block.bin
  /usr/bin/grep -c -E '^(<<<<<<<|=======$|>>>>>>>)' /private/tmp/lk-3fb320/merge5/BACKLOG.conflicted
  ```
  `wc -c` prints 431842, 437516 and 8519 [SR-G]; the marker count prints 3 [DR] (the control for the scan in 2d). Either not so: `STOP Q12`.
- 2d. **The resolution (append-only, both sides kept, by program, no byte by hand): main's file whole, then the bytes your branch added after `M`'s file:**
  ```
  cat /private/tmp/lk-3fb320/merge5/P_BACKLOG.md /private/tmp/lk-3fb320/merge5/H_block.bin > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui/BACKLOG.md'
  ```
  Proofs before staging, each output quoted (**every figure is COMPUTED by the drafter from the three blobs, not taken from a merge** [G]: `P`'s blob + `H`'s bytes after 428 997, built in Python, hashed with `git hash-object` without `-w`; controls: the same hash function gives `rev-parse` of `M:`, `H:` and `P:BACKLOG.md` exactly. The second reader built the same file with `tail -c` and `cat` and got the same blob [SR-G]; the check's own scratch merge commit `737a19a` holds the same blob):
  - `wc -c '<wt>/BACKLOG.md'` prints 440361 (431 842 + 8 519; 2 343 lines).
  - `head -c 431842 '<wt>/BACKLOG.md' > /private/tmp/lk-3fb320/merge5/R_head.bin`, then `cmp /private/tmp/lk-3fb320/merge5/R_head.bin /private/tmp/lk-3fb320/merge5/P_BACKLOG.md` prints nothing (main's file is a byte prefix).
  - `tail -c +431843 '<wt>/BACKLOG.md' > /private/tmp/lk-3fb320/merge5/R_tail.bin`, then `cmp /private/tmp/lk-3fb320/merge5/R_tail.bin /private/tmp/lk-3fb320/merge5/H_block.bin` prints nothing (your block is the byte suffix, 8 519 B).
  - Use these forms, never `cmp -n`: on this machine `cmp -n <N>` of two files of different lengths prints `EOF on <the shorter>` and exits 1 although the bytes are equal, even when `<N>` is smaller than the shorter file (the drafter's run and the second reader's).
  - `git -C '<wt>' hash-object BACKLOG.md` (no `-w`) prints `ff1f9a4f89b3f28bc9856eabc37724ee29182dd2`.
  - The marker scan of 2c over `'<wt>/BACKLOG.md'` prints 0.
  Any proof unlike these: quote it, `STOP Q12`, do not stage. All as named: `git -C '<wt>' add BACKLOG.md`, then `git -C '<wt>' commit --no-edit`. Its message is git's `Merge commit 'fc59c31c648cbfaf0d3c1846ca25af8904edc860' into link-ui` with the lines `# Conflicts:` and `#	BACKLOG.md` [DR, the form of the check's `737a19a`]: expected. Another message: quote it; it is not a STOP (2e's figures decide).
- 2e. Proofs at `X`, each quoted [G: the merged tree rebuilt in Python from `H`'s tree with `P`'s 10 other changed entries and the resolved blob; controls: the same builder gives `H`'s tree `2254c685…`, `P`'s `73cbfea1…` and `M`'s `cd704273…` exactly. Verified by the second reader: the check's scratch merge `737a19a4e55049265906ac59cc9b4e7db1170483` (in `/private/tmp/ql2-179f738/mg`) has tree `9f2b353b…`, and every one of its 1 604 entries is byte-equal to the files of the check's export `/private/tmp/ql2-179f738/gb`, which the check built and ran green on five files [V:292-296]]:
  - `git -C '<wt>' log -1 --format='%H %P %T'`: parents `H` then `P`; tree `9f2b353b96c42f45f270f7a9d7e22244ae4b9225`.
  - `git -C '<wt>' rev-parse HEAD:BACKLOG.md` prints `ff1f9a4f89b3f28bc9856eabc37724ee29182dd2`.
  - `git --no-optional-locks -C '<wt>' status --porcelain` prints no line.
  Any figure unlike these: both values in STATUS, `STOP Q12`. All as named: step 3. Write `X` in full in STATUS.

## 3. The verdict's open findings: ONE appended block in BACKLOG.md (its own commit; nothing built)
The coordinator rules: the check's two Majors L-M1 and L-M2, four Minors L-m1 to L-m4 and Notes L-n1 to L-n6 [V:331-376], and the coordinator's own C-1 and C-2 [V:379-383] (owner-facing) are recorded as OPEN entries, each as the check measured it (a hole in a test; the product clean at `179f738`), none as fixed. Your brief's OWNED list holds `BACKLOG.md` (append only). Nothing else of this step is yours to word: write the block byte for byte by the command below.
- 3a. `git -C '<wt>' cat-file blob "<X>:BACKLOG.md" > /private/tmp/lk-3fb320/merge5/X_BACKLOG.md`. Then run, as ONE command, every line between the two `~~~` lines below, copied byte for byte with no line added, indented or changed: its first line opens a quoted heredoc (so `$`, `` ` `` and `\` stay as written), its last line is the delimiter alone at the start of the line, and the 45 lines between them are the block, its last line ending in a newline. A hook refusing the command: quote the refusal, `STOP Q14`; do not write the block another way.
~~~
cat >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui/BACKLOG.md' <<'LINKUI_BLOCK_END'
- [ ] app (LINK-UI, second check Major L-M1, `gate_LINK_UI_2_verdict.md:332-337`): the page's routes rule does not see the Mac's code shown through a template string
  - Where: `apps/desktop/src-tauri/tests/as_short_code_is_inert.rs` (`positive_rule` reads `split_js`'s `bare` view, in which the inside of a template string, `${…}` included, is blanked; `route_needles` has no needle for it); no `lk_page` case asserts that only `code-show` holds the code
  - Symptom: a hole in the tests, not a leak: with `` say("code-result", `${v.code}`); `` added to `ui/link.js` in a copy, the tests the check ran on it stayed green (`(A) on link.js: []`, `(B) on link.js: []`; `lk_page`, `as_web_view_rules`, `lk_words` ok) while the page showed the code in `code-result`; at `179f738` no run of the check found the code in a second page element
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fix in words: let (A) read names inside `${…}`, or refuse template strings in `link.js` with a red control; and an `lk_page` assertion that after the Mac's press no element but `code-show` holds the code
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, second check Major L-M2, `gate_LINK_UI_2_verdict.md:339-344`): the join outcomes' output scan can be ignored without any test noticing
  - Where: `apps/desktop/src-tauri/tests/as_join_blob_not_logged.rs` (the outcomes closure's `output_clean` call; `OUTPUT_CHECKS` counts calls, not results that were used)
  - Symptom: a hole in the tests, not a leak: with that call's result thrown away (`let _ = output_clean(what, &o, secrets);`) in a copy, `as_join_blob_not_logged` stayed green (10 result lines ok, "output checks 11"), so a code printed by a JOIN child in outcomes (v) to (viii) would pass; at `179f738` no run of the check found the code in any child's output
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fix in words: count failures as well as calls and assert that the only failures were the controls', or give the outcomes closure a planted control (a JOIN child with `AS_CODE_CHILD_PLANT`) that must fail
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, second check Minor L-m1, `gate_LINK_UI_2_verdict.md:347-353`): `disabled/` on a field or button is unseen, and the test fails by a crash, not by its check
  - Where: `apps/desktop/src-tauri/tests/as_short_code_is_inert.rs` (`has_attr`; red control 9's anchor is the whole tag text)
  - Symptom: a hole in the tests: with the `code-entry` tag ending `disabled/>` in a copy of `ui/index.html`, `check` passed, and the test went red only because red control 9's anchor no longer matched (a panic in `as_scan`); at `179f738` the test is green on the page as it is
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fix in words: strip a trailing `/` from each attribute word before comparing, anchor the controls on the element's `id`, and add a `disabled/` control
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, second check Minor L-m2, `gate_LINK_UI_2_verdict.md:355-358`): the status read due at 0 s is pinned only for lives of an even number of seconds
  - Where: `apps/desktop/ui/link.js` (`due = true` at 0 s); every `lk_page` case uses a life of 600 s or 6 s
  - Symptom: a hole in the tests: with `due = true;` changed to `due = due;` in a copy, `lk_page` stayed green, and for a life of 7 s the read at 0 s moved from 7 s to 8 s; the daemon at the lane's base answers 600 s for every code
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fix in words: an `lk_page` case with `expires_in_s` 7 asserting a status read at 7 s
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, second check Minor L-m3, `gate_LINK_UI_2_verdict.md:360-363`): the failed-read rule's branch for "no status read yet" is unpinned
  - Where: `apps/desktop/ui/link.js` (the failed-read rule, with `linkLast` still null)
  - Symptom: a hole in the tests: with the rule narrowed to `linkExpired && linkLast === "waiting"` in a copy, `lk_page` stayed green, and a page whose every status read fails from the press kept its error line for ever and never ended the code (at `179f738` it ends the code at 0 s)
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fix in words: an `lk_page` case in which every status read fails from the press, asserting the failure line and `code-new` shown at 0 s
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, second check Minor L-m4, `gate_LINK_UI_2_verdict.md:365-368`): the module doc of `as_short_code_is_inert.rs` claims more than its check (A) reads
  - Where: `apps/desktop/src-tauri/tests/as_short_code_is_inert.rs` (module doc, the sentence on what (A) reads)
  - Symptom: the doc says a copy made by a route that names neither `code` nor `v` is outside (A); a route that does name `v.code`, inside a template string's `${…}`, is outside (A) too (L-M1)
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fix in words: say that template-string interiors are outside (A), or close L-M1
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, second check Notes L-n1 to L-n6, `gate_LINK_UI_2_verdict.md:370-376`): six notes on the tests and the page
  - Where: `apps/desktop/src-tauri/tests/as_join_blob_not_logged.rs`, `apps/desktop/ui/link.js`, `apps/desktop/src-tauri/tests/lk_support/page.js`
  - Symptom: (L-n1) scan (iii)'s output check, given an empty output in a copy, stays green (disclosed by the lane); (L-n2) a test run leaves four files beside its run folder in the test scratch (`jc0-code`, `jc0-code.dir`, `jc0-planted`, `jc0-planted-word`); (L-n3) the `link.js` comment "A link the PC finishes in the code's last seconds therefore still reads as finishing, then answered." holds only when the status reads at and after 0 s succeed; (L-n4) a failed status read's line stays beside the live code through later "waiting" reads, because nothing clears `code-result` on a waiting read; (L-n5) the harness's `hiddens` history records only values the page sets, so a `code-new` visible from the start is unseen; (L-n6) two `link.js` hunks of the fix round are comment only
  - Why deferred: recorded at landing by the coordinator's ruling, not built; the check's fixes in words: (L-n1) as L-M2, a check that the scanned output is the child's; (L-n2) put the files inside the run folder or quarantine them at the end; (L-n4) clear the line on the next successful read, with the owner's wording unchanged
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, the coordinator's finding C-1 on its own fix order, `gate_LINK_UI_2_verdict.md:379-382`; for the owner): a status read that fails at or after the code's 0 s, while the last status said waiting, ends the code on the Mac
  - Where: `apps/desktop/ui/link.js` (the failed-read rule, as the fix order asked for it)
  - Symptom: if a status read of the Mac fails at or after the code's 0 s while the last status said waiting, the Mac shows "The link did not complete. Make a new code." even if the PC joined in the code's last seconds; whether such a read can fail then on a real daemon is NOT ESTABLISHED
  - Why deferred: the fix order chose this behaviour; whether to keep it is the owner's choice
  - Discovered: 2026-12-12 during the second LINK-UI check
- [ ] app (LINK-UI, the coordinator's finding C-2 on its own fix order, `gate_LINK_UI_2_verdict.md:383`; for the owner): a state the owner sees with no sentence
  - Where: `apps/desktop/ui/link.js` (after 0 s while the status still says waiting)
  - Symptom: after the Mac sleeps, the status can still say waiting past the page's 0 s; the Mac then shows no code, no countdown, no line and no button, and keeps reading until the program decides
  - Why deferred: whether a sentence is shown for this state, and its words, is the owner's choice
  - Discovered: 2026-12-12 during the second LINK-UI check
LINKUI_BLOCK_END
~~~
- 3b. Proofs before staging, each quoted [SR-G: `X`'s file + the block above, written by this very command in zsh and in bash, hashed without `-w`; the trees by `git mktree --missing`; COMPUTED, not run in the repository]:
  - `wc -c '<wt>/BACKLOG.md'` prints 448548 (440 361 + 8 187; 2 388 lines; 9 entries).
  - `head -c 440361 '<wt>/BACKLOG.md' > /private/tmp/lk-3fb320/merge5/Y_head.bin`, then `cmp /private/tmp/lk-3fb320/merge5/Y_head.bin /private/tmp/lk-3fb320/merge5/X_BACKLOG.md` prints nothing.
  - `git -C '<wt>' hash-object BACKLOG.md` (no `-w`) prints `d0d53b3ac853fdbdfa18f44ef44e18e1f381ef40`.
  - `git -C '<wt>' diff --name-only` prints `BACKLOG.md` only.
  - Your Names byte scan (brief section 4) over the block's lines (`tail -c +440362 '<wt>/BACKLOG.md'`, 8 187 bytes), with its planted control, finds nothing (the second reader's scan for the bounded code shape: 0; its control fired).
  Any proof unlike these, the first time: do not stage; put the file back with `git -C '<wt>' cat-file blob "<X>:BACKLOG.md" > '<wt>/BACKLOG.md'`, quote its `hash-object` (`ff1f9a4f89b3f28bc9856eabc37724ee29182dd2`), and run 3a's command once more. Any proof unlike these the second time: `STOP Q14`.
- 3c. `git -C '<wt>' add BACKLOG.md`, then `git -C '<wt>' commit -m 'BACKLOG: open entries from the second LINK-UI check (GO WITH NOTES at 179f738) and two owner-facing items'`.
- 3d. Proofs at `Y`, each quoted [SR-G]: `git -C '<wt>' log -1 --format='%H %P %T'`: one parent, `X`; tree `9ffc6f4cf291399421c605f1a745a063c4a02f85`. `git -C '<wt>' rev-parse HEAD:BACKLOG.md` prints `d0d53b3ac853fdbdfa18f44ef44e18e1f381ef40`. `git -C '<wt>' diff --name-only <X> HEAD` prints `BACKLOG.md` only. `git --no-optional-locks -C '<wt>' status --porcelain` prints no line. Your Names byte scan over the two commit messages from `X` (with its planted control) finds nothing. Any unlike: `STOP Q14`. All as named: write `Y` in full in STATUS, then step 4.

## 4. Prove the final tree (no edit)
`P` changed `coagent-crypto` and `coagent-proto`, which the daemon and the app build on. The check ran the four real-daemon files on tree B [V:297]; your brief section 5 orders the whole app suite after a merge-in. **Run the whole app suite** (your 179f738 run took 4 min 8 s, 02:40:23–02:44:31; the check's tree-B run of five files took 107 s from empty targets [V:292]). It runs on `Y`'s tree, the tree that lands; `Y` differs from `X` in `BACKLOG.md` only (3d).
- 4a. **The daemon under test is built from this tree, never `B/root`.** `B/root` was built from `M` (`B/build_root.sh`, copy `base`) and your `B/red-controls-link-ui.sh` names `B/root/debug` and `B/it`; `B/mkcopy.sh` copies that wrapper into every copy. So you do NOT use `mkcopy.sh`. Write a new wrapper with this ONE command (every line between the two `~~~` lines, byte for byte):
~~~
cat > /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh <<'LINKUI_WRAPPER_END'
#!/bin/bash
# LINK-UI seat's heavy run in a throwaway copy (the working directory): cargo for apps/desktop.
# usage: red-controls-link-ui.sh <target name> root|check|test [cargo test args...]
# ADDENDUM-5: root builds coagentd and coagent from THIS copy into $B/root-y5; test runs against them.
set -u
B=/private/tmp/lk-3fb320
C=$(pwd -P)
tgt=$1; mode=$2; shift 2
export COAGENT_TOOLS='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools'
. "$C/scripts/env.sh"
export RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR=$B/t-$tgt
M="$C/apps/desktop/Cargo.toml"
echo "== copy $C target $CARGO_TARGET_DIR mode $mode at $(date +%T)"
if [ "$mode" = root ]; then
  CARGO_TARGET_DIR=$B/root-y5 cargo build --manifest-path "$C/Cargo.toml" --locked -p coagent-daemon -p coagent-cli --bins; echo "root exit=$?"
elif [ "$mode" = check ]; then
  cargo fmt --manifest-path "$M" --all --check; echo "fmt exit=$?"
  cargo clippy --manifest-path "$M" --all-targets --locked -- -D warnings; echo "clippy exit=$?"
else
  [ -x "$B/root-y5/debug/coagentd" ] || { echo "test exit=NO-DAEMON in $B/root-y5/debug"; exit 9; }
  echo "== bin $B/root-y5/debug scratch $B/ity5"
  COAGENT_TEST_BIN_DIR=$B/root-y5/debug COAGENT_TEST_SCRATCH=$B/ity5 cargo test --manifest-path "$M" --locked "$@"; echo "test exit=$?"
fi
echo "== end $(date +%T)"
LINKUI_WRAPPER_END
~~~
  Proofs, each quoted [SR-G]: `wc -c /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh` prints 1313; `git -C '<wt>' hash-object --no-filters /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh` prints `8084bc35c825ca1d452f1d5603026bdf157daff0`; `diff /private/tmp/lk-3fb320/red-controls-link-ui.sh /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh` prints three hunks (`3c3,4`, `13c14,16`, `17c20,22`) and nothing else. Unlike these: write it once more; unlike a second time: `STOP Q13`.
- 4b. The copy and scratch, each output quoted:
  ```
  mkdir /private/tmp/lk-3fb320/copies/y5
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' archive <Y> | tar -x -C /private/tmp/lk-3fb320/copies/y5
  find /private/tmp/lk-3fb320/copies/y5 -type f -o -type l | wc -l
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' ls-tree -r <Y> | wc -l
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' hash-object --no-filters /private/tmp/lk-3fb320/copies/y5/BACKLOG.md
  cp /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh /private/tmp/lk-3fb320/copies/y5/scripts/red-controls-link-ui.sh
  cmp /private/tmp/lk-3fb320/red-controls-link-ui-y5.sh /private/tmp/lk-3fb320/copies/y5/scripts/red-controls-link-ui.sh
  mkdir /private/tmp/lk-3fb320/ity5
  ```
  Expected: both counts 1604 [SR-G: `737a19a`'s tree, whose paths `Y`'s tree shares]; the blob `d0d53b3ac853fdbdfa18f44ef44e18e1f381ef40`; `cmp` prints nothing. Unlike: `STOP Q13`. (`Y`'s tree holds no `scripts/red-controls-link-ui.sh` [SR-G]; the copy is named in `lk_heavy.py`'s form so `heavy_runs.sh` counts the run. `B/ity5` is 27 bytes, within the README's 32.)
- 4c. Each heavy run (R1, R2, R3, and a re-run of T7): ADDENDUM-4's gate first (`bash /private/tmp/lk-3fb320/gate.sh`: two `uptime` reads 20 s apart, both 1-minute loads below 8; at 8 or above it waits 5 min and reads again; quote every read), then `df -g /private/tmp /Volumes/Laptop-DEV` against the floors of 2a, quoted; one heavy run of yours at a time; start and end times from the log's `==` lines. Each run is started exactly so (the exit you read is the log's `exit=` line: `lk_heavy.py`'s own exit is the wrapper's last `echo`):
  ```
  python3 /private/tmp/lk-3fb320/lk_heavy.py /private/tmp/lk-3fb320/copies/y5 /private/tmp/lk-3fb320/merge5/r1_root.log y5 root
  python3 /private/tmp/lk-3fb320/lk_heavy.py /private/tmp/lk-3fb320/copies/y5 /private/tmp/lk-3fb320/merge5/r2_check.log y5 check
  python3 /private/tmp/lk-3fb320/lk_heavy.py /private/tmp/lk-3fb320/copies/y5 /private/tmp/lk-3fb320/merge5/r3_test.log y5 test --no-fail-fast -- --test-threads=1 --nocapture
  ```
  - R1 (root, target `B/root-y5`): its log holds `root exit=0`, `Compiling coagent-crypto v0.0.1 (/private/tmp/lk-3fb320/copies/y5/crates/coagent-crypto)` and `Compiling coagent-daemon v0.0.1 (/private/tmp/lk-3fb320/copies/y5/crates/coagent-daemon)`; then `ls -l /private/tmp/lk-3fb320/root-y5/debug/coagentd /private/tmp/lk-3fb320/root-y5/debug/coagent` lists both, quoted. This is the proof that the daemon under test is built from the tree that lands.
  - R2 (check, target `B/t-y5`): its log holds `fmt exit=0` and `clippy exit=0`.
  - R3 (test, target `B/t-y5`): its log holds `== bin /private/tmp/lk-3fb320/root-y5/debug scratch /private/tmp/lk-3fb320/ity5`, `Compiling coagent-app v0.0.1 (/private/tmp/lk-3fb320/copies/y5/apps/desktop/src-tauri)` and `test exit=0`.
  - In each of the three logs, `/usr/bin/grep -c 'Compiling coagent-' <log>` equals `/usr/bin/grep -c 'Compiling coagent-[a-z-]* v[0-9.]* (/private/tmp/lk-3fb320/copies/y5/' <log>` (every crate of the project compiled from this copy), each pair quoted.
  - R3's counts by program, your ADDENDUM-3 rules, expected equal to your `179f738` run [DR: `P` changes no path under `apps/`; confirmed: `M..P`'s 11 paths hold none under `apps/` [SR-G]]: `test result: ok` 77, passed 173 (0 failed, 0 ignored), Rule A 134, Rule B 235, `did not fire` 0, `Running tests/` 65; and per file as tree B [V:295]: `as_ipc_against_a_real_daemon` 1, `as_join_blob_not_logged` 13 (10 result lines), `lk_invite_view` 6, `lk_join_words` 5.
- 4d. What each result of step 4 means. After each run, read T1 to T10 in order: the FIRST that applies decides; none applies: that run passed, go to the next run; R3 passed: T0.
  - T1. A floor of 2a not met before a run: `STOP Q-DISK`, the run not started.
  - T2. R1's log without `root exit=0`, or R3's log holding `NO-DAEMON`: `STOP Q13` with the log's first error.
  - T3. A required `Compiling` line of 4c missing, or a `Compiling coagent-` line from another folder: `STOP Q13` (the run did not build the final tree).
  - T4. R2's log with `clippy exit=` not 0: `STOP Q13` with the log's first error.
  - T5. R2's log with `fmt exit=` not 0 and a `Diff in` line naming a path under `apps/`: `STOP Q13`.
  - T6. R2's log with `fmt exit=` not 0 and every `Diff in` line naming a path under `crates/` (main's, through the app's path dependencies): make `B/copies/p5` (`mkdir /private/tmp/lk-3fb320/copies/p5`, then `git -C '<wt>' archive fc59c31c648cbfaf0d3c1846ca25af8904edc860 | tar -x -C /private/tmp/lk-3fb320/copies/p5`; not heavy) and run `bash -c 'export COAGENT_TOOLS="/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools"; . /private/tmp/lk-3fb320/copies/p5/scripts/env.sh; export RUSTUP_TOOLCHAIN=1.100.0; cargo fmt --manifest-path /private/tmp/lk-3fb320/copies/p5/apps/desktop/Cargo.toml --all --check' > /private/tmp/lk-3fb320/merge5/p5_fmt.log 2>&1`. Compare the two sets of `Diff in` lines with `copies/p5/` read as `copies/y5/`: the same set: a Note in STATUS, R2 counts as passed for fmt (its clippy is still read by T4); a different set: `STOP Q13`.
  - T7. R3's log with `test exit=` not 0 and a red that could be timing or a free port, the first time: run the WHOLE of R3 once more (gate and `df` first) into `/private/tmp/lk-3fb320/merge5/r3b_test.log`, both results in STATUS; that re-run is then read by this table in place of R3, and T7 does not apply to it.
  - T8. Any other red in R3, or a red in R3's re-run: `STOP Q13` with the test's name and the log.
  - T9. R3 (or its re-run) with `test exit=0` but a count differing from 4c's figures: `STOP Q13` naming each figure, both values.
  - T10. Anything else not named here (a log without its `exit=` line, an error of the wrapper, a run that does not start): `STOP Q13` with the log's lines.
  - T0. R1, R2 and R3 (or its re-run) each passed: step 5.

## 5. Scope, by program (each list written to a file under `B/merge5/` and compared with `diff`; quote both outputs)
- `git -C '<wt>' diff --name-only fc59c31c648cbfaf0d3c1846ca25af8904edc860 HEAD > /private/tmp/lk-3fb320/merge5/s_PY.txt` and `git -C '<wt>' diff --name-only 82617aeec08413eade5180d3596ca2eebd44e22b 179f738ecedeea0a91f71d7fccd19ce4f01688bc > /private/tmp/lk-3fb320/merge5/s_MH.txt`; `diff /private/tmp/lk-3fb320/merge5/s_PY.txt /private/tmp/lk-3fb320/merge5/s_MH.txt` prints nothing and `wc -l < /private/tmp/lk-3fb320/merge5/s_MH.txt` prints 22 (your lane, `M..H` [G] [SR-G]).
- `git -C '<wt>' diff --name-only 179f738ecedeea0a91f71d7fccd19ce4f01688bc HEAD > /private/tmp/lk-3fb320/merge5/s_HY.txt` and `git -C '<wt>' diff --name-only 82617aeec08413eade5180d3596ca2eebd44e22b fc59c31c648cbfaf0d3c1846ca25af8904edc860 > /private/tmp/lk-3fb320/merge5/s_MP.txt`; `diff /private/tmp/lk-3fb320/merge5/s_HY.txt /private/tmp/lk-3fb320/merge5/s_MP.txt` prints nothing and `wc -l < /private/tmp/lk-3fb320/merge5/s_MP.txt` prints 11 (main's side, `M..P` [G] [SR-G]).
- `git -C '<wt>' merge-base --is-ancestor fc59c31c648cbfaf0d3c1846ca25af8904edc860 HEAD` exits 0, and `git -C '<wt>' rev-list --count fc59c31c648cbfaf0d3c1846ca25af8904edc860..HEAD` prints 12 (your 10 [G], `X`, `Y`).
Both comparisons and all four figures as named: step 6. Any `diff` line, or another figure: `STOP Q14` naming each.

## 6. The landing (you push; the PAIR-HARDEN form)
`main` moves by a FAST-FORWARD from `P` to `Y` (`Y` descends from `P` through `X`), as WIZARD's landing moved it to its own merge-in head (`2026-12-11_coagent_WIZARD_ADDENDUM-5_landing-82617ae.md` line 8); you make no other merge commit, rebase or squash; never force; not via a local `main`. Every proof of steps 2 to 5 is done before the first push of this step.
0. `git -C '<wt>' log -1 --format='%H %P %T' <Y>`, quoted: `Y`, `X`, `9ffc6f4cf291399421c605f1a745a063c4a02f85`; and `git -C '<wt>' rev-parse HEAD` prints `Y`. Otherwise `STOP Q15` naming what it printed (no push).
1. `git -C '<wt>' ls-remote origin main link-ui`, quoted: main `P`, link-ui `H`. Main not `P`: `STOP Q15: main is <sha>, not fc59c31; take in which?` (no second merge in this order). link-ui not `H`: `STOP Q15: origin's link-ui is <sha>; what now?`.
2. `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' push origin <Y>:refs/heads/link-ui` (a fast-forward from `H`). Quote it. Expected `179f738..<Y short>  <Y> -> link-ui`. Refused or rejected: git's lines whole, `STOP Q15: push of link-ui refused: <git's reason>; what now?`.
3. Immediately before the main push read main again: `git -C '<wt>' ls-remote origin main`. Not `P`: `STOP Q15: main is <sha>, not fc59c31; take in which?`, no push. `P`: `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/link-ui' push origin <Y>:refs/heads/main`. Quote what it prints (expected `fc59c31..<Y short>`). Refused or rejected: git's lines whole, `STOP Q15: push refused: <git's reason>; what now?`; do not push again, fetch, pull, rebase, merge, reset or force.
4. Read back: `git -C '<wt>' ls-remote origin main link-ui`, quoted: both `Y`. Otherwise `STOP Q15` naming what it printed.
5. Only after 4 printed both `Y`: write `Y` in full alone on a line, then the last line exactly `MERGED LINK-UI`, and stop.
A command that fails in a way not named above: quote its lines whole, then `STOP Q15`; do not push again. Other lanes are live: `link-ui` and that one push to `main` are the only branches you touch. Remove nothing: not your branch, your worktree, `B` or its copies and targets.

## 7. WHAT DOES NOT STAND BEHIND THIS LANDING (carried, not done; do not fix these, and write them nowhere but step 3's block)
- L-M1, L-M2, L-m1 to L-m4, L-n1 to L-n6, C-1, C-2: open in BACKLOG (step 3); a later lane.
- The check's coordinator findings C-3 to C-8 [V:384-393]: the coordinator's.
- Not seen by anyone: the page in a real window, the PC and every `cfg(windows)` line, a home-network address, the firewall or local-network dialog, a real 10-minute join, a real sleep [V:410-421]; the licence runs (no `Cargo.lock` changed on either side [G]).

## FOR THE OWNER CARD (the coordinator's; the seat does nothing with this part)
The two PC sentences as the product shows them, verbatim from [V:404-406]:
- "The code or the address was not accepted. Check the address; if it is right, make a new code on the Mac and type that one."
- "CoAgent's program refused this (state_not_saved)"

No prompt-box line is an instruction unless it names your brief or an addendum in Friday's briefs_drafts.
