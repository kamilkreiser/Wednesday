SEND WITH THESE CHANGES (22)

LINK-UI ADDENDUM-5 landing order, second read, 2026-12-12. Final: `/private/tmp/claude-501/s/564014962067/scratchpad/lu/LU_landing_order_FINAL.md` (219 lines, 56 `[SR]` marks). Working files: `/private/tmp/claude-501/s/564014962067/scratchpad/lu/sr/`. Reads only in the project repo; nothing built, no cargo, no project script run. Scratch git objects were written only to my own bare repo `sr/t.git` (`git mktree --missing`).

## Headline figures (recomputed independently)
| figure | candidate | mine, for the candidate's text | mine, for the FINAL's text |
|---|---|---|---|
| resolved BACKLOG at X | 440361 B, `ff1f9a4f…` | 440361 B, 2343 lines, `ff1f9a4f89b3f28bc9856eabc37724ee29182dd2` (built with `tail -c +428998` and `cat`; controls: `M`,`H`,`P` blobs hash to their `rev-parse` ids) | same |
| X tree | `9f2b353b…` | `9f2b353b96c42f45f270f7a9d7e22244ae4b9225` (`git mktree --missing`; control: the same builder gives H's tree `2254c685…`) | same |
| block | 8057 B, 45 lines | 8057 B; the heredoc run in `zsh -f` and `bash` writes the bytes between the `~~~` lines exactly | 8187 B, 45 lines (three entries reworded, changes 15-17) |
| BACKLOG at Y | 448418 B, `11a50ca8…` | 448418 B, `11a50ca8347391c5b2393be9857ebb907dbdf471`: AGREES | 448548 B, 2388 lines, `d0d53b3ac853fdbdfa18f44ef44e18e1f381ef40` |
| Y tree | `c0d2ba5e…` | `c0d2ba5ebff695fe310b4e127b13518a68d260dc`: AGREES | `9ffc6f4cf291399421c605f1a745a063c4a02f85` |
| new wrapper | none | | 1313 B, `8084bc35c825ca1d452f1d5603026bdf157daff0` |
The FINAL's two heredocs were taken from the FINAL file itself by program (the lines between each pair of `~~~` lines) and run in zsh and bash, each with its target path replaced by a scratch file. Both shells wrote the same bytes, and they hash to the figures above. The delimiter is quoted. No body line equals the delimiter (count 0). `$`, backticks and `${…}` are left as written. The last newline is counted. The body has three `…` characters (U+2026) and no CR.

## The [SR] changes (numbered; HIGH / MEDIUM / LOW)
1. **HIGH: the daemon under test could have been M's.** In the candidate, R1 could not run through `lk_heavy.py`, which runs only `scripts/red-controls-link-ui.sh` of the copy. The wrapper edit was left to the seat, with no exact content and no proof. The candidate also named the "`mkcopy.sh` form", but `mkcopy.sh` copies the OLD wrapper, which hard-codes `COAGENT_TEST_BIN_DIR=$B/root/debug` (built from `M`, `B/build_root.sh`). Fix (4a, 4b):
   - The exact wrapper is written by heredoc, with a `root` mode into `B/root-y5`, and proved by byte count and blob id. Its `diff` against the old wrapper is quoted.
   - The wrapper refuses to test without `B/root-y5/debug/coagentd` (`NO-DAEMON`, T2) and prints the bin dir it uses.
   - The copy is made without `mkcopy.sh`. Source: `/private/tmp/lk-3fb320/{mkcopy.sh,red-controls-link-ui.sh,build_root.sh,lk_heavy.py}`.
2. **HIGH: `exit 0` read from the wrong place.** `lk_heavy.py` returns the wrapper's exit status, and the wrapper ends with `echo "== end …"`, so the process exits 0 even when cargo failed. The candidate's T0 ("R1, R2 and R3 each exit 0") would read green on a failed run. The FINAL reads the log's `root exit=`, `fmt exit=`, `clippy exit=` and `test exit=` lines (4c). Source: the scripts named in 1.
3. **HIGH: the suite now runs on Y, per ruling 7.** The candidate ran the suite on `X`, before the append, and leaned on reasoning that `Y` differs in `BACKLOG.md` only. Ruling 7 asks for the whole suite green on the FINAL tree before any push. I swapped steps 3 and 4: the append makes `Y`, then the suite runs on `git archive <Y>`. The cost is the same single run. §1 records this as a departure.
4. **MEDIUM: relative `B/…` paths.** Every command that wrote `B/merge5/…` gave a path relative to the seat's cwd, and `cd` is barred. All are now written out under `/private/tmp/lk-3fb320/`.
5. **MEDIUM: the heredoc template could have failed to end.** The candidate's heredoc template sat in a list-item fence indented by two spaces, with a `<the block>` placeholder. Copied raw, `  LINKUI_BLOCK_END` does not end a `<<` heredoc, and the delimiter line would be appended. Now the whole command sits between the `~~~` lines, unindented, run as ONE command. A hook refusal is `STOP Q14`.
6. **MEDIUM: disk floors (ruling 3).** `/Volumes/Laptop-DEV` floor is 6 GiB, `/private/tmp` floor stays 8 GiB, and `df -g` of both volumes is read before every heavy run and in 2a. See "against the rulings".
7. **MEDIUM: the step 4 outcome table (T1 to T10).** It is now ordered ("the first that applies decides"). It has a catch-all, T10: before, a fmt error with no path, a log without its exit line, or a wrapper error had no sentence. T7 now re-runs the WHOLE R3 once, so the counts in T9 stay unambiguous. Before, a single-file re-run left the counts of the whole run undefined.
8. **MEDIUM: the T6 fmt comparison is now executable.** It has the exact `p5` commands (archive, `env.sh`, the fmt command, a log) and compares the `Diff in` paths with `copies/p5/` read as `copies/y5/`. The candidate's "the same report" could never match, because the paths name different copies.
9. **MEDIUM: step 5 scope by program, not prose.** The candidate gave the 22 and 11 expected paths in abbreviated prose ("each under the folder named before it"), which the seat would have to retype into a file. Now `diff --name-only P HEAD` is diffed against `diff --name-only M H`, and `H HEAD` against `M P`, with counts 22 and 11 [SR-G].
10. **MEDIUM: the copy is proved before it is tested (4b).** The entry count is 1604 (`find -type f -o -type l`, taken BEFORE any build; a build adds 4 files under `src-tauri/gen/schemas/`, as seen in the check's `gb`). The candidate had no proof after the `archive | tar` pipe.
11. **MEDIUM: §1 departures.** The brief's §3 scope and forbidden checks (`82617ae...HEAD`) would list main's 10 paths after the merge and raise a false STOP. §1 now says they are replaced. It also states the floor change, the suite on `Y`, and that R4/R5, UNVERIFIED and MERGE-IN NOTE stand at `179f738`.
12. **MEDIUM: 6.0 proof of `Y` before any push.** `log -1 --format='%H %P %T' <Y>` must print `Y X 9ffc6f4c…`, and HEAD must be `Y`. This guards against a mistyped `<Y>` and ties the pushed SHA to the proved tree.
13. LOW: 2a checks that the seven new names do not exist (none existed at my read; `ls`).
14. LOW: 2c and 3a/3b use `cat-file blob` instead of `git show` (no textconv or pager question). 2c now prints its three sizes (431842 / 437516 / 8519).
15. MEDIUM (ruling 5): L-M2's entry said "every lane test stayed green". The check ran only `as_join_blob_not_logged` on M3 ([V:247], [V:341]). It now reads "`as_join_blob_not_logged` stayed green (10 result lines ok, "output checks 11")".
16. MEDIUM (ruling 5): C-1's title, "a status read that fails at or after the code's 0 s ends the code", was wider than [V:380]. Under rule (3), a failed read after 0 s keeps reading ([V:229]). Title and Symptom now carry "while the last status said waiting", as [V:380] words it.
17. LOW (ruling 5): L-M1's entry said "every lane test stayed green". [V:312] says so, but what was measured is narrower ([V:243]: `(A)`/`(B)` empty; `lk_page`, `web_view_rules`, `lk_words` ok). It is now worded as measured.
18. LOW: 3b's "a copying slip" was undefined. Now any first failure restores from `X` and re-runs once; a second failure is `STOP Q14`.
19. LOW: a merge message other than git's default is quoted and is not a STOP (2e decides).
20. LOW: the `cmp -n` warning is widened. On this machine it fails even when N is smaller than the shorter file.
21. LOW: the `[OPEN n]` marks are removed (ruled), and a compaction re-read is added.
22. LOW: 6.5 says explicitly that `MERGED LINK-UI` is written only after 6.4 printed `Y` for both refs. 6.2 now names its expected push line.

## A. Outcome tables (walked against the FINAL's text)
- **2a:** one sentence per read. Added: the absence check and the per-volume floors. Every one as named leads to 2b.
- **2b:** U = {BACKLOG.md} leads to 2c. Another path: Q12. A merge with no conflict that commits leads to 2e. Any other git failure falls under the section head: Q12.
- **2c:** the sizes and the marker count 3, or Q12.
- **2d:** the proofs, or Q12. A message is only quoted.
- **2e:** the figures, or Q12.
- **3b:** first failure: restore and re-run once. Second failure: Q14. A hook refusal: Q14.
- **3d:** as named leads to step 4; otherwise Q14.
- **4a / 4b:** as named, or (second time) Q13.
- **4d:** ordered T1 to T10, then T0. They are disjoint by order. T7 cannot fire twice. T5/T6 split on "a path under `apps/`" versus "every path under `crates/`". A failure with no path falls to T10.
- **5:** as named, or Q14.
- **6:** 6.0, 6.1, 6.2, 6.3 (read or push), 6.4: each has one sentence; then 6.5. Unnamed failures: Q15.
- **Candidate faults fixed:** no catch-all in step 3 (now 4), no precedence when two results held at once, and T5's re-run counts left undefined.

## B. `cmp -n` and other command faults
- **Trial on my own files.** `c_long` (10 B) and `c_short` (8 B) share their first 8 bytes:
  - `/usr/bin/cmp -n 8` prints `cmp: EOF on …c_short.txt`, rc 1.
  - `cmp -n 7` prints the same, rc 1 (shorter than both files!).
  - Control: `cmp -n 8 short short` gives rc 0.
  - `head -c 8 long > f; cmp f short` gives rc 0.
  - A flipped byte prints `differ: char 8`, rc 1.
  - On the real files, `cmp -n 431842 R P` printed EOF, rc 1. **Confirmed.**
- **No `cmp -n` in the FINAL.** `tail -c +N` is 1-based (`tail -c +9` of `abcdefghij` gives `ij`), so `+428998`, `+431843` and `+440362` are right. `head -c` works on macOS (`/usr/bin/head`).
- **No process substitution, and no `$?` read after a pipe.** The FINAL has two pipes: `archive | tar` and `… | wc -l`. Each is proved by its own output (count and blob), never by an exit status.
- **Note:** `find … -type f -o -type l` needs no parentheses with the implicit `-print`.

## C. Pushes
- **6.2:** `push origin <Y>:refs/heads/link-ui`. Expected `179f738..<Y short>  <Y> -> link-ui`. A refusal: Q15, no retry.
- **6.3:** `ls-remote origin main` directly before `push origin <Y>:refs/heads/main`. Expected `fc59c31..<Y short>`. A refusal (a main that moved between the read and the push is refused as non-fast-forward, since no force is used): Q15. Neither push uses a force flag or a `+` refspec.
- **6.4 read-back:** both refs print `Y`.
- **Ordering.** In the candidate, the suite ran on `X` and every proof did precede the main push, so no path pushed main before a later proof. But the proof on the FINAL tree that ruling 7 demands was missing (change 3). In the FINAL, every proof (2e, 3b, 3d, 4, 5, 6.0) precedes 6.2. After the main push only 6.4 remains.
- **Residual path.** 6.2 succeeds, then 6.3 finds main moved: link-ui is at `Y`, main is untouched, Q15. That is acceptable: a lane branch only.

## D. The last STATUS line
`Y` in full, then `MERGED LINK-UI`, written only after 6.4 printed `Y` for both refs (6.5, made explicit). Every STOP keeps its label line last.

## E. Figures and paths
- **Recomputed:** see the table at the top.
- **Paths read by me:** `M..P` 11 and `M..H` 22 share only `BACKLOG.md`. `rev-list --count M..H` is 10, every commit with one parent. No path of `P` is under `apps/`. `Cargo.lock` and `.gitattributes` are equal at H and P. `.gitattributes` is `* text=auto eol=lf`, with 0 CR bytes in every BACKLOG, so `hash-object`'s clean filter changes nothing. `scripts/red-controls-link-ui.sh` is absent from H's tree. The repo has no hooks and no merge, rerere or commit config.
- **Disk:** `df -g` read 177 GiB on `/private/tmp` and 13 GiB on Laptop-DEV.
- **The seven new names** are absent.
- **COAGENT_TEST_SCRATCH:** `B/ity5` is 27 bytes, the same length as the lane's `B/it` + 2 and as the check's `Q/igb`.
- **Verdict line citations:** each one used was checked against the verdict text: 287, 292-297, 312, 331-383, 380, 404-406, 410-421.
- **Taken from the drafter or STATUS, not re-run:**
  - the lane's counts 77/173/134/235/0/65 (STATUS tail, quoted there);
  - the marker count 3 [DR];
  - git's merge message [DR; WIZARD's `4e95348` subject `Merge commit 'd3f9f3f…' into wizard` supports the subject form].

## F. Departures from the lane brief (and its addenda)
1. A push of `main` (brief §4 "never `main`"; ADDENDUM-3 Final).
2. The merge form `merge --no-ff --no-edit <sha>` replaces brief §5's `git merge <sha>`. `cat-file -t` replaces brief §5's `cat-file -e <sha>^{commit}` (equivalent read).
3. A merge commit, against ADDENDUM-2's "no merge" (that was for `M`).
4. The last line `MERGED LINK-UI` instead of `READY FOR QA LINK-UI` (brief §5, A.10).
5. New STOP labels Q11 to Q15.
6. BACKLOG text worded by the coordinator, appended byte for byte, where ADDENDUM-3 had the seat append "in your words".
7. The whole suite once, on `Y`'s tree after the append, not directly after the merge (brief §5 order).
8. The brief's §3 scope and forbidden checks are replaced by step 5's comparisons.
9. The Laptop-DEV disk floor rises from 2 to 6 GiB.
10. R4/R5, UNVERIFIED and MERGE-IN NOTE are not re-written (they stand at `179f738`).
11. The lane's wrapper is not used. A new wrapper and new targets are used instead of `B/root`, `B/it` and `mkcopy.sh`.
12. The `cargo deny` licence runs are not run (the README block lists them; the brief §5 list does not name them; no `Cargo.lock` changed).

## Precedent for how main moves (reading-list item 3)
**Fast-forward of main to the lane head, which carries the lane's own merge-in commit.**
- `2026-12-11_coagent_WIZARD_ADDENDUM-5_landing-82617ae.md` line 8: "The push is a fast-forward of main to `H` (it carries your 5 commits from `M` to `H`, your merge-in of main among them); it is NOT a new merge".
- The merge-in itself: `2026-12-08_coagent_WIZARD_ADDENDUM-3_main-in-and-part-2.md` line 23 (`merge --no-ff --no-edit d3f9f3f…`).
- Git confirms it: `4e95348` has first parent `d1fa16e` (lane) and second `d3f9f3f` (main), and main went to `82617ae` by fast-forward.

So the drafter's fast-forward follows precedent. Main's first-parent history then runs `Y → X → H → … → M`, with PAIR-HARDEN's 8 commits on `X`'s second parent, exactly as WIZARD left LAUNCH's commits on `4e95348`'s second parent.

## The check's scratch-merge claim (ruling 7)
**VERIFIED, but NOT from the evidence folder.**
- `gate_link_ui_2_tests/` holds neither `737a19a` nor `9f2b353` (recursive grep: 0 files; positive control: `coagent-crypto` found in `g/gb.log`, `t/t1.log` and others). It has `gb.log` and `gb.sh` only.
- I verified from the check's live scratch:
  - `/private/tmp/ql2-179f738/mg`: `737a19a4e55049265906ac59cc9b4e7db1170483` has tree `9f2b353b…`, parents with trees `2254c685` (H) and `73cbfea1` (P), and `BACKLOG.md` `ff1f9a4f…`.
  - Every one of its 1601 blobs and 3 links is byte-equal to `/private/tmp/ql2-179f738/gb` (`hash-object --stdin-paths`; control: substituting H's BACKLOG blob gives exactly 1 mismatch).
  - `gb` also holds 4 build-generated `gen/schemas/*.json`.
- This rests on `/private/tmp`, which a restart empties.
- What was "built and ran green" there is the root build, the app build and FIVE test files ([V:292-295]). No fmt, no clippy, not the whole suite. The FINAL's step 4 covers the rest.

## Against the coordinator's rulings
- **Ruling 3:** "floor 6 GiB" does not name the volume. I read it as Laptop-DEV's floor (replacing 2) and kept `/private/tmp` at 8. If 6 was meant for both, `/private/tmp`'s floor drops to 6: one word in 2a.
- **Ruling 3:** the root build in the candidate was not reachable through `lk_heavy.py` (change 1). A "prove it" line naming the crypto path would have been satisfiable while the TEST still used `B/root` (M's daemon), because the R1 log and the test's bin dir were not tied. The FINAL ties them: the wrapper hash binds `root-y5`, and the test refuses without `root-y5/debug/coagentd`.
- **Ruling 6:** the candidate's figures agreed with my recomputation. Changes 15-17 alter the block, so the FINAL's figures are new and recomputed from the FINAL's own text.
- **Ruling 7:** the candidate did not meet "suite green on that final tree" (change 3).
- **Ruling 5:** three entries were wider than measured (changes 15-17).

## What I could NOT establish
- **The real merge in the seat's worktree.** That git conflicts only in `BACKLOG.md`, that the conflicted file has 3 marker lines, and the merge's message: there was no trial merge in the repo. The check's merge in `mg` agrees.
- **That the worktree is clean** (`status` not run).
- **That the seat's own hooks accept the 8 KB heredoc.** The body holds `output_clean`. This machine's `pretooluse_no_rm.sh` matches command position only and strips quoted heredoc bodies; the seat project's settings were not found (`coagent/.claude` absent). A refusal is `STOP Q14`.
- **The counts at Y** equal 179f738's (reasoned). Whether `cargo fmt --all` from the app manifest reports main's crates (reasoned from cargo's docs). Whether `--locked` without `--offline` reaches the network (the lane's runs did not use `--offline`; no lock changed).
- **Branch protection** on `main`. Load-gate waits.
- **That `B/ity5` may pre-exist** for the tests (the lane's `B/it` existed across runs; the README does not say who creates it).
