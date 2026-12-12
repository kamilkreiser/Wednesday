# APP-NOTES ADDENDUM-3: second reader's findings

Reader: the in-session second reader for Friday, 2026-12-12. FINAL written: `2026-12-12_coagent_APP-NOTES_ADDENDUM-3_fix-round-after-no-go_FINAL.md` (this folder). The DRAFT was not touched.

## What I read, and how I re-made the figures
- Read whole: the DRAFT (385 lines), the drafter's notes (65), the verdict (628), Friday's 14:02 rulings (note line 137) and 14:21 answers (note line 141), the lane brief (313), ADDENDUM-2 (69). ADDENDUM-1 read by grep only (pins, `/bin/sh`, section 5). The model FINAL and findings: headings only.
- Evidence read: `diag9.txt`, `mut_diffs.txt` whole; `m_pe.log` and `m_y3p.log` by grep (`^QA`, `test result`, `panicked`).
- Code at `6c2db797`, by `git show` into my scratch: `service/workfolder.rs` whole, `service/mod.rs` 570-695, 1490-1528, 1580-1632, `service/uninstall.rs` 1-100 and 160-255, `launch/plan.rs` 196-290, `plugin/checks.rs` 200-300, `client.rs` 305-340, `service/daemon.rs` 35-70, `tests/sv_work_folder.rs` whole (as edited), `tests/sv_end_restart.rs` 1-160 and 208-245, `tests/sv_support/mod.rs` 10-60, 86-125, 236-300, `tests/ln_mac_names.rs` 598-654, `tests/ln_no_skip_option.rs` 1-40, `tests/as_short_code_is_inert.rs` 228-270 and its consts, `tests/as_scan/mod.rs` 75-95, `sv_uninstall_data.rs` 220-230, 241, 279, `endpoint.rs` 126-134, `scripts/env.sh` by grep, README 77-92 and 112-131, BACKLOG's last 14 lines.
- Method: `an3_check.py`, `an3_newblocks.py`, `an3_fig.py`, `an3_make_final.py` in my scratch: the blocks taken by the order's own block rule, Python `str.count` with a doubled control, `difflib` with `splitlines(keepends=True)` and a planted control, git blob ids as `sha1("blob n\0"+bytes)` (control: all seven `H` ids re-made equal to `git rev-parse`). The FINAL's 22 blocks, taken by its block rule, equal the texts I measured. Nothing built or run.
- One slip: my first dump put `tests/sv_support/mod.rs` and `service/mod.rs` in one file name (`mod.rs`), so the first BM-3 count read 0. Both were dumped again under their own names; BM-3 then counted 1 at line 1505. No figure in either file rests on the first dump.

## Blockers
**B1. Friday's answer 3 was missing.** The DRAFT made any red of a new check at `T` a `STOP Q7` and had no narrowing rule; its new test's doc also said "that program is sent nothing but status requests", which would be false after a narrowing. **Changed:** departure (8); Q7's definition; the fix rule's exception; a new paragraph **(n) The one narrowing** in Item 2 with the blocks `NARROW-OLD` (the four-line assertion) and `NARROW-NEW` (`assert!(!later.is_empty(), "e: the restart did not reach the program not ours");`). Its figures: old 1 and new 0 at the edited file. The narrowed file is 461 lines, 18 703 bytes, `58c6fb02…`. `L_e` stays at 455. There is a commit `T2` with its message, and Item 2 starts again in `clean2`/`t-clean2`. Scope and the p0-after counts cover it. Three outcome rows were added: narrowing at `clean`, `STOP Q7` on a second red or a red of the narrowed assertion, and narrowing at Closing (a) with the layout re-proofs. The test's doc was reworded so it stays true either way ("the restart's look reaches that program; what it was sent after End is printed. No red control inside: the check's own mutant …"). The narrowed assertion keeps the non-empty half, which is the precondition of line 60's case. Without it the row could pass vacuously: if End returned before the restart arm, the not-ours line set by `move_owner_off` would still stand (my Q2).

## Majors
**M1. Friday's answer 7 differs.** The DRAFT read "(bash, the Mac's `/bin/sh`, takes functions from it)", which does not have the words "on this Mac". **Changed:** `RM87-NEW` now reads "(on this Mac `/bin/sh` is bash, which takes functions from it)". The w5 reason names the answer and V:14, V:289. README figures re-made.

**M2. `RM81-NEW` was false in a corner (check c).** "Apart from that rule by name, folders are compared by what they are on the disk" implies that the name rule is the only text compare. `checks::forbidden` also compares every spelling, letter case folded, with `~/.claude`, `~/.claude.json` and `CLAUDE_CONFIG_DIR` (`checks.rs:253-283`). So on a disk that tells letter cases apart, a different folder whose path differs from `CLAUDE_CONFIG_DIR`'s only in case is refused by text. "another spelling of a refused folder" also covered data-disk spellings of the system folders, which nobody measured. **Changed** to: "Folders are also compared by what they are on the disk, so the same folder written in another letter case, or reached through a link in a folder above it, is refused as well." It claims no exclusivity, and its two spellings are the check's measured rows (V:376-385). The w4 reason was rewritten to match.

**M3. `PL-NEW` (the check's own fix words) was false for three names.** `MAC_REMOVE`'s last line removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in capitals by a fixed `-u`, whatever the list holds (`plan.rs:222`; `NEVER_PASS` = those three, `plan.rs:111`). So "the names after it would not be removed" is false for them. diag9 measured `ANTHROPIC_` names only. **Changed** to three doc lines: "…would stop the list, and the names this shell lists after it would not be removed (the three of [`NEVER_PASS`] written in capitals excepted: the last line's own `-u` removes them)." The new `plan.rs` is 418 lines, 17 178 bytes, `2cb17fb6…`, with line 215 replaced by 215-217. The name whose own value holds the byte is not spoken of (unmeasured).

**M4. The `sv_work_folder_rule` sketch let two mutant kinds through (check d).** BM-1 is killed by both drafted rows. A mutant that looks only at the folders ABOVE the work folder (for example `forbidden(work.parent()…)`) would pass both rows, because `.claude` is above `w`. A mutant that looks only at the WRITTEN spelling with letter case folded would also pass both, yet the README's new sentence claims both cases. **Changed:** two rows added. `byname/.claude` is the folder itself. `bylink/w` has `bylink` as a link to `byname2/.CLAUDE`, made by one new `symlink(...)` line; `symlink` is already imported at `:12`. Each is `Claude` at `H` by its written or resolved spelling (`checks.rs:228-240`, `:274`) and accepted under BM-1 [DR]. Neither is a link at its last part (`workfolder.rs:137-142`). They come after the drafted two, so BM-1's first panic is unchanged (`/byname/.claude/w`). Re-made: `sv_work_folder.rs` 349 lines, 12 213 bytes, `6fc467f0…`, inserts 76-82 and 96-99, `L_w` 106 col 9, the Claude rows of the edited file at 91-94, `byname` 6, `bylink` 2. The suite count is unchanged, since the rows are inside one test. Variant d for the new test: an adoptable program (rows a, h kill), nothing at the name (c), silence (d), and a mutant that skips `found` (a kills). None passes the sketch, so no widening.

## Minors
- m1. Words review: the DRAFT said the added text holds none of never/every/only/always. Over the `+` lines of `git diff H N3` there are two hits, both `H`'s own words on the README lines rewritten whole: `only` on line 81 and `every` on line 87. The new words hold none. **Changed** Closing (c) to expect them; control: `only` appears 4 times in `H`'s last 3 000 BACKLOG bytes.
- m2. Outcome rows missing for reachable results: the upstream check not failing at A1 and at Final (now part of Q5 and the Final row); an fmt report on another line in Item 3 (`STOP Q8`); a `coagentd`/`coagent` pid still listed after `TERM` (`KILL` once, then `STOP Q8`). **Added**, one sentence each. Every cell of the FINAL's table was checked by program: one sentence each.
- m3. Item 2's re-run command (`-- --exact <name> …`) lacked `--test <its target>`. **Added.**
- m4. The socket bound was stated only for the scratch. **Added** the arithmetic: the longest daemon socket for the tag `ee` is 98 bytes under `<an3>/it` and 101 under `<an3>/n3/it`. Both are under 103 (`README.md:117`), and under 104 [DR from `sv_support` :15-30, :96-109 and `endpoint.rs:130-131`].
- m5. The same `echo` corner as Major 6 stands in `MAC_REMOVE`'s doc at `plan.rs:218-219` ("for either the file prints one line and exits 1 before `exec`"). It is not one of the four Majors, so not this round. **Added** to "For the next check" point 2 (my Q6).
- m6. `UN-NEW`: condition (i) also fails if a future caller passes a `home` other than the `HOME` the layout came from (`uninstall.rs:182`, `daemon.rs:42-51`, `client.rs:321-326`). No product caller exists. The words were not changed (Friday's answer 1).
- m7. Considered, not changed: `RM87-NEW` "Each refusal is one line in the window": with a function whose name holds a slash, bash prints its own import-error line BEFORE the refusal line (V:316-319). The refusal itself is still one line, so the sentence holds.
- m8. P0 gains `bylink` 0, and the tags line gains [2R].

## a. Rulings laid by number
| # | Ruling (14:02) | In the FINAL |
|---|---|---|
| R1 | the three reasons as the verdict words them, each test shown red under its mutant by hand | applied (Items 1-3; w1 the verdict's words verbatim; the two extra rows: my Q1) |
| R2 | the four Major sentences corrected as words, every quote of the old sentence named | applied; the drafter's grep re-made by me (`git grep -n -i -F` at `H`, 8 phrases), same hits: `uninstall.rs:86`, `README.md:81`, `:87`, `:91`, `plan.rs:215`, `docs/AUDIT.md:450`, `workfolder.rs:25`. Two NEW texts repaired (M2, M3) |
| R3 | no other product line | applied (Scope: 7 paths; `src/` only the four sentences) |
| R4 | a test may clear recordings under a folder it made; the three `remove_file` lines stand | applied (R3 (a)) |
| R5 | the other Minor and the Notes to BACKLOG | applied (one entry, ten points; Notes 25, 29, 39 mapped to (9), (4), (2)) |
| R6 | no merge-in | applied (departure 2) |
| R7 | the owner's one real launch stays a landing condition | applied (NOT-DO, Closing (d), next check 6) |
| R8 | outcome tables | applied; four rows added (m2) and three for (n) |
| R9 | literals run or marked | applied; re-made below; [2R] tags added |

| # | Answer (14:21) | In the FINAL |
|---|---|---|
| 1 | keep the second sentence | applied (`UN-NEW` byte-equal to the DRAFT) |
| 2 | a new test red at its own head after one re-run: STOP Q7 | applied, save answer 3's case |
| 3 | narrowing, not a STOP, outcome row | **missing in DRAFT: repaired (B1)** |
| 4 | root programs built once from the clean copy | applied (also reused after a narrowing) |
| 5 | departure 5 accepted | applied |
| 6 | one BACKLOG entry | applied |
| 7 | keep, with the words "on this Mac" | **differs in DRAFT: "(bash, the Mac's `/bin/sh`, takes functions from it)": repaired (M1)** |
| 8 | reason-1 words verbatim accepted | applied (`WF-NEW` byte-equal to the DRAFT) |
| 9 | keep Q8 | applied |

## b. Literals (re-made at `6c2db797` unless named; what was not re-made is marked in the FINAL)
| Literal | Order says | Re-made |
|---|---|---|
| `H` blobs: sv_work_folder, sv_end_restart, workfolder, service/mod, uninstall, plan, README, BACKLOG | as P0 | equal (rev-parse and sha1) |
| line/byte counts of the eight | 338/11493, 387/15282, 179/6421, 1916/80170, 255/9910, 416/17039, 165/15508, 2471/465569 | equal (`wc`) |
| anchors SW-A, SW-B, WF, UN, PL, RM81, RM87, BM1, BM3 | old 1, new 0, controls 2 | equal; BM1 at 172, BM3 at 1505; `if !self.found(st, s) {` alone 3 |
| `byname`, `bylink`, `fn front_then_stranger`, `fn sv_end_restart_over_a_program_not_ours`, `"ee"` at H | 0 | 0 each; `#[test]` 2 and 6 |
| edited sv_work_folder.rs | 349 / 12 213 / `6fc467f094d8c9c4d8db574cb312154ae63d4bfe`; inserts 76-82, 96-99 | mine (DRAFT's 345/11 924/1afdc26a re-made equal for its blocks, then changed by M4) |
| edited sv_end_restart.rs | 464 / 18 757 / `59f7988502f46eb0100c3d346486b2f1270f9d05`; appended 3 475; inserts 388-464 | mine (DRAFT's 463/18 688/5feb7455 re-made equal, then changed by B1's doc) |
| narrowed sv_end_restart.rs | 461 / 18 703 / `58c6fb02f641466512e50c83c645fb22cb820b0c`; NARROW-OLD at line 458 | mine |
| `L_w`, `L_e` before fmt | 106 col 9; 455 col 5 | mine (DRAFT 102, 454 re-made equal for its blocks) |
| workfolder.rs, uninstall.rs after words | 180/6 529/`39472302…`; 255/10 029/`d011ca7e…` | equal |
| plan.rs after words | 418/17 178/`2cb17fb6323f8c8e245c7159cb01b1476044ba7d`; 215 → 215-217 | mine (DRAFT 417/17 058/af94ed49 re-made equal, then M3) |
| README after words | 165/15 945/`e9355dddceac3cd8f02d83c2b2543e7153e48612` | mine (DRAFT 15 952/dfafc221 re-made equal, then M1, M2) |
| BM1-OLD after words | line 173 | equal |
| BACKLOG after append | 2 476 / 467 645 / `f0b17601…`; block 2 076 bytes, 5 lines, `c7477495…`; first line 0 at H | equal |
| Scope blob/tree ids (18) | as listed | equal, each by `git rev-parse` |
| committed links | 3, the three paths | equal (`ls-tree -r`, mode 120000) |
| `.gitattributes` | `* text=auto eol=lf`, no export-ignore | equal (read) |
| package name `coagent-app` (`src-tauri/Cargo.toml:2`) | | equal |
| STOP label counts | brief Q1 3, Q2 3, Q4 1, Q-DISK 1, Q<n> 6; A1 Q<n> 4; A2 Q1 3, Q<n> 4; STATUS Q1 2, Q2 1 | equal |
| STATUS | 239 lines, last two: `6c2db797…`, `READY FOR QA APP-NOTES`; F1 forms at :211-229 | equal (read) |
| `M` ancestor of `H` | | exit 0 |
| `an3-` in `/private/tmp` | 0 | 0 (control `^an` 3: `an-17c0bd`, `an5-a51b2c`, `an5-drafter`) |
| other lanes' scratch prefixes | | 87 files of the seven live lanes in B: `an3-` 0, control `an5-` 7 (AUDIT-NOTES uses `an5-`): no collision |
| four words over the FINAL's new blocks | 0 | `only` 1, `every` 1, both `H`'s words on whole-rewritten README lines (m1) |
| product scan needles over WF/UN/PL-NEW | 0 | 0 (control: `` `cd` `` in workfolder.rs) |
| added lines over 100 chars | none | max 100 (`WF-NEW`), 99 (`SW-A-NEW`, `ER-APPEND`), 98 (`PL-NEW`) |
| not re-made (marked in the FINAL) | compile, fmt layout, clippy, every run, panics, columns at run time, the `e` print, `heavy_runs.sh`, disk, load, `rustc -V` | expected, unmeasured |

## c. Sentences about code, by mode (the five words and reason 1's)
- w1 (`WF-NEW`, the verdict's words verbatim). This covers the launch file's `cd -P -- '<ws>' || exit 1` and its `case "$(/bin/pwd -P)" in '<ws>')` (`plan.rs:271-278`). A link in the folder's place gives a different real path, so it is refused (sx). A folder that is gone makes `cd` fail and exits 1. Another real folder passes (sx-real). A planted `cd` still ends in the MOVED refusal (V:320). No corner is left false.
- w2 (`UN-NEW`). The four refusals of `move_data` and the failed rename (`uninstall.rs:179-194`). In (i), the condition fails when `<CoAgent>` is the parent of `COAGENT_APP_DATA_DIR`'s folder (`daemon.rs:42-51`, `client.rs:321-322`), and the second sentence holds. In (ii), (iii) and a failed rename, (i) has passed, so the folder is the usual one and the first sentence holds. With the env var naming the usual place under another spelling, both sentences hold. Remaining corner: the `home` argument (m6).
- w3 (`PL-NEW`, repaired, M3). The modes are: a name listed before the byte (removed: diag9), a name listed after it (not removed: diag9 `ANTHROPIC_UP`), the three fixed names in capitals (removed by `-u`: `plan.rs:222`, read), and the name whose value holds the byte (not spoken of).
- w4 (`RM81-NEW`, repaired, M2). The name rule fires for any spelling with a part `.claude` after `to_lowercase` (`checks.rs:214`, `:274`), and earlier classes may answer first (still refused). The identity classes are at `workfolder.rs:143-177`. The extra text compares refuse more, which is fine because the new sentence is not exclusive.
- w5 (`RM87-NEW`). The NAME and MOVED refusals each print one line. `cd` failing prints the shell's own line. An `echo` function prints anything or nothing (V:321). A planted `cd` still prints MOVED (V:320). Import-error lines before the refusal: m7.

## d. Tests: mutants and variants
| Test | Mutant it must kill | Variant not in the DRAFT | Result |
|---|---|---|---|
| rows `byname/.claude/w`, `byname2/.CLAUDE/w` | BM-1 (y2) | the folder itself; the written spelling free of `.claude` (a link above) | the variants' mutants passed the DRAFT: widened (M4) |
| `sv_end_restart_over_a_program_not_ours` | BM-3 (y3), at `e: the line` (`left: SessionOff`) | adoptable stranger / nothing / silence / `found` skipped | killed by rows a, c, d, h of the file or by `later` non-empty; no widening |

## f. Scope
Touched, against the brief's OWNED list and ADDENDUM-2 R-3:
- `service/workfolder.rs`, `service/uninstall.rs`: OWNED (`service/**`).
- `launch/plan.rs`: OWNED (`launch/**`). This is a doc line only. `MAC_REMOVE`'s value and the (D) list stay byte-equal (Closing (b)), and ADDENDUM-1 section 5 lets their docs change.
- `README.md`: OWNED. WIZARD's lines `:44-45`, `:59-61`, `:119-120` are untouched.
- `BACKLOG.md`: append only, as the brief requires.
- `tests/sv_work_folder.rs`, `tests/sv_end_restart.rs`: OWNED (`tests/sv_*`).

Forbidden, and left untouched:
- `sv_support`, pinned by ADDENDUM-2 section 5.
- every `as_`, `pk_`, `pr_`, `wz_`, `lk_` test, `windows/**`, the Cargo files, `scripts/**`, `plugin/**`, `client.rs`, `setup/**`.

The brief's scope regex passes all seven paths. The R9 four-line check is unchanged.

## g. Machine
- The scratch folder `an3-` is unique among the live lanes' briefs and in `/private/tmp`.
- The process pattern `grep -F '<an3>/'` matches only this seat's programs: they run from `<an3>/root/debug`.
- The targets are under `<an3>`.
- The longest socket is 98 bytes, or 101 under Closing (a). The DRAFT's `COAGENT_TEST_SCRATCH` lengths (26, 29) and `<folder>` (13) are right.

## i. Tokens
- `<HH:MM>`: 1 in the DRAFT, 1 in the FINAL (line 1).
- `@@LSREMOTE-LINE@@`: 0 in both.
- Neither was filled.

## QUESTIONS FOR FRIDAY (each with my recommendation)
1. Two rows beyond the verdict's two (`byname/.claude`, `bylink/w`; M4): keep them in the round? **Recommend: keep.** They hold the README sentence this round writes, and they kill two mutant kinds the drafted rows let through. They cost one `symlink` line and no new test.
2. The narrowed assertion keeps `!later.is_empty()` (the restart reached the program not ours) rather than dropping the assertion. Does it fit "narrowed to what line 60 orders"? **Recommend: yes.** "Nothing started" is already the `coagentd.log` assertion. The non-empty half guards against a vacuous pass, where End returns before the restart arm and leaves `move_owner_off`'s not-ours line standing.
3. `PL-NEW` departs from the verdict's own fix words by adding the three names' exception (M3). **Recommend: accept.** The verdict's words are false for those three by `plan.rs:222`.
4. `RM81-NEW` uses "also" in place of "Apart from that rule by name" (M2), so it no longer "limits the sentence to the rest" as the verdict's fix put it. **Recommend: accept.** Any sentence that limits the text compares to the name rule is false by `checks.rs:253-283`.
5. "on this Mac" in a README that an owner reads on his own Mac: keep as answered? **Recommend: keep** (your answer 7). The alternative is "on the Mac CoAgent was checked on".
6. The same `echo` corner at `plan.rs:218-219` (m5): leave it to the next check as written in the FINAL, or add it now as point (11) of the BACKLOG entry? **Recommend: the next check only.** A BACKLOG change re-opens Item 4's figures, and this round is closed to the four Majors.

## Unmeasured (stays so in the FINAL)
- The new Rust: whether it compiles, its layout after `cargo fmt`, and clippy's view of it.
- Whether `e` is green at `T`, and what the program not ours is sent.
- The panic lines and columns under BM-1 and BM-3.
- `.CLAUDE` folding, and the two added rows' answers at `H` (read in `fold`/`spellings`, not run).
- The socket lengths (arithmetic only).
- Whether fmt touches any other file.
- The seat's settings checksums and its names scan.
- `main`'s movement.

## Counts
Blockers 1, Majors 4, Minors 8. FINAL: 409 lines, 79 899 bytes. This file: given in the reply to Friday.
