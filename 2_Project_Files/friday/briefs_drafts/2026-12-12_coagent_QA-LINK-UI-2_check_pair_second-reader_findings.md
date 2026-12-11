Second reader's findings: the QA-LINK-UI-2 pair (2026-12-12). Read from 03:05:10 AEDT (the `date` of my first `ls-remote`). Git read verbs only (`ls-remote`, `cat-file`, `merge-base`, `log`, `diff`, `show`, `rev-parse`, `rev-list`, `ls-tree`, `grep`); no build, no test, no project script; I ran nothing that compiles. Writes only in `/private/tmp/claude-501/s/906025201351/scratchpad/lk/`.

Files: `LK2_check_brief_FINAL.md` (save as `<bd>/2026-12-12_coagent_QA-LINK-UI-2_check_brief.md`), `LK2_after_blind_FINAL.md` (save as `<bd>/2026-12-12_coagent_QA-LINK-UI-2_AFTER-BLIND.md`). SENT-TIME stands 2 times in each (line 3 and the RULED header of the brief; line 1 and the RULED header of the AFTER-BLIND). No `<hh:mm>` and no `DRAFT` is left in either (counted by program).

## 1. What I verified (by my own reads)
- Refs at 03:05:10 AEDT: `link-ui` = `179f738…` (`H`), `main` = `82617ae…` (`M`, not moved), `pair-harden` = `fc59c31…` (`P`). All four SHAs are commits in the repo. `merge-base M H` = `M`; `H0` is an ancestor of `H`; `M` is an ancestor of `P`; `M..P` = 8 commits, 11 paths.
- `H0..H`: 4 commits, one parent each, 2026-12-11 22:35:36 to 2026-12-12 00:32:34 +1100. `git diff --stat H0 H`: 8 paths, +1040/−85. `c816a20..H`: one file, `as_short_code_is_inert.rs`, +8/−2.
- Blob-equal at `H0` and `H` (by program): `index.html`, `app.js`, `wz_words.rs`, `link.rs`, `client.rs`, `commands.rs`, `lib.rs`; `link.js` differs (control).
- `BACKLOG.md` append-only, by program: `H0..H` 0 removed / 20 added, prefix true; `M..P` 0 / 9, prefix true; `M..H` 0 / 55, prefix true. Shared path of `M..P` and `M..H`: `BACKLOG.md` only. `P` touches nothing under `apps/`.
- Every keyed path exists (`ls -d`), and `Q`, the verdict, its evidence folder and the new STATUS do not.
- Every mutant/plant anchor counted by program (Python `str.count` on the blob, as `run.py:302` counts; also with its line break): R-2b, R-3b/T-1/n1, R-11a/c, R-11b/d, R-10a, R-10b, R-9b, R-9c/S-1, F-1/F-2/F-4, F-3, D-1: **1 each**, and each at its stated line. **The S-1 edit text** (`spellcheck="false">` "becomes" …) **counts 3** (`index.html:85, :87, :104`): repaired (edit 17). `if has_attr(tag, "disabled") {` counts 2 (`:191`, `:217`); not used.
- Every cited line printed at `H` (or `H0` where named): `lk_page.rs:441, 491, 546, 562, 593`; `as_short_code_is_inert.rs:128-132, 191, 218, 333, 468, 704`; `as_join_blob_not_logged.rs:186, 190, 231, 248, 269, 278-279, 296, 299, 333, 337, 379, 405, 411, 418, 432, 439, 443-448, 456, 545`; `as_ipc_against_a_real_daemon.rs:35, 192, 196, 198`; `link.rs:84, 364, 380, 382`; `client.rs:224`; `link.js:33-36, 70, 90, 93, 96, 114, 127, 130, 132, 181`; `page.js:47-50, 73, 113-117, 132-135`; `index.html:85, 89, 110`; `app.js:46, 74, 87` at `H0`; `README.md:100`; `src-tauri/Cargo.toml:28`; daemon `Cargo.toml:23-24`. All match the text the files claim.
- By reading `lk_page.rs:400-600` and `link.js` whole: the expected reds of F-1 (`:562`), F-2 (`:593`), F-3 (`:593`), F-4 (`:546`) follow from the code as written [REASONED, unrun].
- `<e1>/m/x2b.diff` new line is byte-equal to R-2b's edit (once the Markdown `\|` is read as `|`); `x3b`, `x9b` as cited. `race_0s_timed.json` holds `name`, `scenario`, `exit`, `stderr`, `out`; its `["mark"]` step has no label; the harness takes it at `H` (`page.js:164`).
- `[S:n]` citations spot-checked (320-322, 324, 326, 340, 349, 352-357, 366, 370, 372-373, 378-380, 383, 387, 391-392, 403-404, 412-418, 427, 433, 474-478): each says what the file claims. `<ls>`'s last two non-empty lines: `H`, `READY FOR QA LINK-UI`. `[V:n]` 1, 156-166, 174, 180 as claimed; line 1 holds U+2014.
- `words.rs`: 1,298 quoted words, one of a-f only (`cafe`). `invite_ok(` in `lk_page.rs`: 600 eight times, 6 twice. `page.js` at `H`: `disabled` 0 hits, control `hidden` 11. `mod lk_support;` is held by `lk_page.rs` and `lk_words.rs` only. `.gitattributes` at `H`: `* text=auto eol=lf`, no `export-ignore` (so `git archive` drops nothing).
- Disk and load at 03:07:14: `/private/tmp` 196 GiB free, `/Volumes/Laptop-DEV` 14 GiB free; 12 CPUs; load 7.06 6.51 5.95. Prefix: `ls /private/tmp | grep -c '^ql2'` = 0, control `^lk-` = 1 (the lane's `B`); the first check's `qlk-113217d` still exists.

## 2. Every edit I made (numbered; HIGH / MEDIUM / LOW)
**Brief (`LK2_check_brief_FINAL.md`)**
1. **HIGH. (G) rewritten for a moving `main` and an unlanded PAIR-HARDEN.** The candidate's case (a) said "main is `M`: the merge is `H` itself; run nothing more", so with `P` unlanded (the state at both reads) no tree ever met `P`, against the coordinator's ruling 6 and your point d. Now: refs read at that hour (`main pair-harden` in one command); tree A = `H` merged with the main of the hour (or `H` itself); tree B = tree A merged with `pair-harden` while it has not landed; held/not-held and contains-`M` decided by program; both trees exported by `git archive` from `Q/mg` into their own folders with their own targets, scratch and homes; tree proof extended to `P`'s tree.
2. **HIGH. (G) grades: one per result** (step 7): BACKLOG-only conflict resolved with both `cmp` proofs: no finding; other conflict: tree A Minor / tree B Note (merge-in, not against the lane); green: none; red also red at `H` in (T): graded once in (T); red only in tree A: Major for the merge-in, not NO GO; red only in tree B: Note for the merge-in addendum; main moving after the read: NOT checked. The candidate's RULED 5 made a merged-tree lane red N6, which ruling 6 forbids: replaced.
3. **HIGH. Section 0: three results had no sentence or two.** `pair-harden` moved or absent (the "one differs: STOP Q1" sentence would have stopped the check): now written as `P2`/absent, not a STOP. `link-ui` not `H`: now explicitly `STOP Q1`. `ls-remote` failing: once more, then `STOP Q1` with the error.
4. **HIGH. Section 4 "Results that are not grades"** (void; `HOME`/`TMPDIR`-only build failure = `STOP Q4`; an edit that does not compile or an anchor not counting 1; an instrument miss; floor/load; timing re-run), applied FIRST in every cell. The candidate's (F) and AFTER-BLIND outcome (c) graded "a compile error after your one correction" and "a missing node" as a SURVIVOR, which for a secret re-attack is a NO GO (N2), and at the same time section 7 made the compile error `STOP Q2`: an overlap and a wrong grade. Now a tool missing or a compile failure is never a survivor.
5. **HIGH. A comparer that misses** (your point e): new `STOP Q5` rule in section 7; the cell is VOID and never graded against the lane. Added to the "How often" list.
6. **MEDIUM. (T)'s grades written out**: fmt/clippy/test STEP failures N6; red green-when-alone: Note with both runs; free-port race in the no-thread run: Minor; a self-skipping lane test: N6 unless the README allows it (the skip lines were dropped from `<qb>`'s report list: restored); `did not fire`: graded once in (N) as N4; unplaced figure/panic/warning: N6 if it repeats, Note if not.
7. **MEDIUM. `TMPDIR` moved into `Q/tmpd` for every run** (the DAEMON-LEFTOVERS model does this; the candidate left `TMPDIR` at its default, off `/private/tmp`). Added to the (T) block, the (G) git line, the home rule, `STOP Q4`.
8. **MEDIUM. Prefix check with a self-control** in section 0.3 (`grep -c '^ql2'` = 0 before `mkdir`, = 1 after).
9. **MEDIUM. Start and end time by `date` of every heavy run** in STATUS; the load figure named as the FIRST of `vm.loadavg`; leftover-process `pgrep` gets its control (from the DAEMON-LEFTOVERS model).
10. **MEDIUM. Git rules**: `fetch`, `status`, `stash`, `checkout`, `worktree`, `clone` named as never used in `<repo>`; trees by `archive` only, "the first check's form".
11. **MEDIUM. (W) now orders the two finding-9 sentences reported VERBATIM as the product shows them** (`PC_CODE_REFUSED` with its chooser line; the `state_not_saved` line followed through `join_words`, `Display`, `failed()` and `say`, every hop quoted). The candidate only pointed at the AFTER-BLIND. No sentence text is in the brief.
12. **MEDIUM. Blindness**: moved out of the brief "8 paths at the drafter's read", the blob-equal result "[READ rev-parse]" in the NOT re-opened list, and "the fix round changes no root crate [READ --stat]" (now an order to check it). The 8-path list sits in the AFTER-BLIND's head.
13. **MEDIUM. (D)**: a non-comment hunk that serves no clause and changes no behaviour had no grade: Note. The "lane as it will land" check had no grade for a failure: graded by the first point if in `H0..H`, else a Note.
14. **MEDIUM. (N8)**: grades for a code-shaped token (allowed: none; not allowed: Minor). (P): a scenario the harness refuses: once, then `STOP Q2`; rows marked producible by the daemon at `M` (form restored from `<qb>`).
15. **LOW. Full paths** in (D)'s blob-equal list (the candidate's `src/…`, `ui/…`, `tests/…` had two different roots). Disk figure updated to 14 GiB (my read). `cat-file -t` extended to `P`.
16. **LOW. The two times** at the blind list made explicit: blind list complete, and AFTER-BLIND first opened, each by `date`. Item (8) says the AFTER-BLIND adds up to four mutants to the 6.
17. **LOW. "Sections copied" records** the dropped LaunchAgents and real-CoAgent-folder records of `<qb>` and why (no run keeps the real `HOME`).
18. **RULED section** replaced with the coordinator's rulings: time (ruling text, with the drafter's cut order kept and marked), RULED 4 (ruling 4 verbatim, then the mechanics; "a stale file voids" that run and every result of that copy since its last clean `diff`), RULED 5 (ruling 6 verbatim), RULED 6 (ruling 5 verbatim), RULED 7 (leftover process: Minor, mine, marked for confirmation).

**AFTER-BLIND (`LK2_after_blind_FINAL.md`)**
19. **HIGH. Outcome sentences rewritten as "the first that applies"** after the brief's six results. The candidate's (a) and (c) overlapped (a red on the expected line in one named test and a crash in another: closed and surviving at once); (c) graded void runs as survivors (edit 4).
20. **HIGH. R-race-2 and R-3b** each carry a second, separate check: one of R-race-2's two tests staying green: N4; one of R-3b's `(A)`/`(B)` lines empty: N4. The candidate's "AND" / "BOTH" had no grade when only one held.
21. **HIGH. Ruling overlap repaired: R-11d** is both "the seat's own mutant on the secret's tests while the product is clean" (ruling 3: Major) and "R-11d: a Note" (ruling 7). Named rows now apply first.
22. **MEDIUM. Rulings placed** (verbatim): ruling 1 → RULED 6; 2 → RULED 4; 3 → RULED 1 header and RULED 3; 7 → RULED 1 last row and RULED 3; 8 → RULED 2; 9 → RULED 3 (S-1). The candidate's RULED 3 Major row was narrower than ruling 3 ("the hole lies in a rule the fix order wrote", and "or the screen's"): replaced by the ruling's words.
23. **MEDIUM. Ruling 2 extended** to a failed read after 0 s while the last status said waiting (same clause of `<a3>` item 4; ruling 2 names 0 s only); marked for your confirmation.
24. **MEDIUM. (P) table grades** (RULED 5, new, marked): as ordered: none; the order's race: RULED 4; false screen for a producible status: N3; for a status the daemon cannot produce: Note; other difference: Minor.
25. **MEDIUM. (N) grades**: a control running another function: Minor unless a run on that check survives; n1's outcomes (`(B)` empty: N4; `(A)` non-empty: Note); the `hiddens` gap by reading: Note; (W) false sentence: Major (the candidate had no grade for "false").
26. **MEDIUM. The four section-6 mutants are now RUN** (the candidate's "if your blind list did not already hold them" let a seat skip T-1 or S-1); the race scenario does not count toward the 6.
27. **MEDIUM. Weak place 2 corrected**: `split_js` keeps strings in its `code` view; only the `bare` view blanks them, and (A) reads `bare` while (B) reads `code` (read at `as_short_code_is_inert.rs:464-515, 553-650, 681-692`). The candidate said `split_js` blanks all three string kinds, without the two views.
28. **LOW. S-1 written as a whole-anchor replacement** (the short form counts 3). The `\|` Markdown escape explained. `index.html` indentation noted.
29. **LOW. Line 1 carries the sent time** (the DAEMON-LEFTOVERS model's form) and "by `date`". The 8-path fact and `c816a20..H` moved here. Finding 9's chain now cites `app.js:9` and `link.js:178`. Section 7 says what trees A and B are when nothing has moved; the lane's BACKLOG append at `M..H` is 55 lines.
30. **LOW. NOT READ / NOT ESTABLISHED** updated (the regions I read; the backtick search's reach; that no edit is known to compile).

## 3. The outcome table (every cell, every reachable result, the one sentence)
"S4.n" = the brief's section 4 result n, applied first in every cell.
| cell | result | the one sentence |
|---|---|---|
| any | toolchain line, node missing, tool missing, no `Compiling coagent-app`, stale copy | S4.1 void; once more; again `STOP Q2` |
| any build | fails only for `HOME`/`TMPDIR` | S4.2 `STOP Q4` |
| F, N, M | edit does not compile / anchor ≠ 1 | S4.3: AFTER-BLIND's → `STOP Q2`; seat's → UNRUN, replace |
| D, N, N8, G, P | own instrument misses its control | S4.4 / section 7: VOID, `STOP Q5` |
| any | floor / load ≥ 8 | S4.5 `STOP Q-DISK` / wait |
| any red | could be timing or a free port | S4.6 run alone; second run graded |
| 0 | `link-ui` ≠ `H`, `H`/`H0`/`M` missing, not ancestor, `<ls>` lines wrong, `Q` exists, prefix in use, socket path > 103 | `STOP Q1` |
| 0 | `main` ≠ `M` / `pair-harden` moved, absent, or `P` not held | written; to (G) |
| 0 | `ls-remote` fails twice | `STOP Q1` |
| 0 | a merge commit in `H0..H` | written; finding, not STOP |
| D | path outside Scope; byte in a blob-equal file; behaviour hunk unasked; BACKLOG not append-only | N1 |
| D | hunk serving no clause, no behaviour change | Note |
| D | M..H check prints a path in `H0..H` / only in `M..H0` | first point's grade / Note |
| T | STEP fails (product or lane test) | N6 |
| T | red repeats alone / green alone | N6 / Note |
| T | no-thread red: free-port race / other | Minor / as the line above |
| T | lane test skipped itself | N6 unless README allows |
| T | `did not fire` | N4 (in N), once |
| T | unplaced figure, panic, warning: repeats / does not / placed | N6 / Note / none |
| T, all | leftover process of a lane test | Minor (brief RULED 7) |
| F | (a) / (b) / (d) | closed / closed + Note / RULED 1 row |
| F | R-race-2 one test green; R-3b one print empty | plus N4 |
| F | R-race-1 all points hold / one fails / harness refuses | (a) / (d) / S4.3 then `STOP Q2` |
| N | F-1..F-4 killed / F-2,F-3 survive / F-1,F-4 survive | none / N3 / Minor |
| N | n1: (B) non-empty and red / (B) empty or no red / (A) non-empty | none / N4 / Note |
| N | control runs another function | Minor unless a run on it survives |
| N | `hiddens` gap (reading) | Note |
| P | as ordered / order's race (0 s and after-0 s failed read) / false line, producible / false line, not producible / other difference | none / Minor vs coordinator / N3 / Note / Minor |
| P | harness refuses scenario | once, then `STOP Q2` |
| M | R-11d survives | Note |
| M | S-1 survives / killed | Minor + next round's controls / none |
| M | killed / equivalent / code or false line in product at `H` / own mutant on secret's tests, product clean / any other survivor | none / Note / N2-N3 / Major + vs coordinator / Minor |
| W | true / wider / false / wording / owner's sentence | none / Minor / Major (N3 if a screen N3 line) / Note / not graded |
| G | per step 7 (seven rows) | as listed there |
| G | `MG` not held or not containing `M`; `PG` not held | NOT checked (+ vs coordinator for `MG`) |
| N8 | needle hit / code token not allowed / allowed | N8 / Minor / none |
| 4 (verify-start) | not built | no finding (ruling 1) |

## 4. NOT ESTABLISHED (by me)
- That any edit, mutant or plant compiles or runs; every expected red; that T-1, S-1, R-11d survive; that D-1 is equivalent.
- That cargo, a build or the tests work with `HOME` and `TMPDIR` moved (no earlier check moved them for a build).
- Whether any test file other than `as_web_view_rules.rs` bans backticks or `${` in `ui/` files.
- That the merges with `P` conflict only in `BACKLOG.md`; that the lane's tests pass on `P`'s crypto.
- Whether a Mac `cmd_status` can fail at 0 s.
- That the eleven test files are exactly `<lb>`'s Item 1 and Item 3 set: I confirmed each name appears in `<lb>`, not the item lists themselves.
- `<lb>`, `<a1>`, `<a2>`, `<a4>` and `<v1>` beyond the cited lines; the AFTER-BLIND models beyond their heads and headings; the DAEMON-LEFTOVERS check brief beyond lines 1-72, 130-134, 148-153 (by grep and print).
- The time budget: whether 90 minutes holds (F), (N), (M), (P) and up to two merged trees with four builds more.

## 5. Findings against the coordinator
1. Ruling 3 and ruling 7 both fit R-11d (Major vs Note). Repaired by "named rows first"; please confirm.
2. Ruling 6 says a merged-tree red "is graded" but gives no grade. I wrote (G) step 7 (tree A: Major; tree B: Note; other conflicts Minor/Note). Please confirm or change.
3. Ruling 2 names a failed read at 0 s only; the same `<a3>` item 4 clause ends a link on a failed read after 0 s while the last status said waiting. I extended the ruling (marked).
4. Unruled points I kept and marked: the time-cut order (brief RULED 1), leftover scratch files Note (AFTER RULED 7), leftover processes Minor (brief RULED 7), the (P) table grades (AFTER RULED 5).
5. `<a3>`'s own seeded points stand as the drafter wrote them (AFTER-BLIND section 8); the last is now a Note against the coordinator.
6. "STATUS line forms READY/STOPPED" in your list: neither model brief has a READY or STOPPED last-line form for the check seat (searched both, any case; `READY FOR QA …` appears only as the LANE's line). Both finals keep the models' three forms `IN PROGRESS: ` / `STOP Q<n>` / `VERDICT WRITTEN: `.

## 6. Rules I broke
- One phrase search was case-sensitive (`/usr/bin/grep -n -F '## ADDENDUM-3 (the fix round after the NO GO)'` on `<ls>`); it found the line (`:298`), so no zero rests on it. Two more exact-identifier searches without `-i` (`git grep -c -F 'mod lk_support;'`, test names in `<lb>`) all returned hits.
- One command was refused by a hook before it ran (an unquoted `======` separator); I re-ran it with `----`.
- I used `sed -n`, `cat -n` and `head` on `git show` output for reading; no write, no removal word, no `$?` after a pipe.
