Second reader's findings: the QA-RELAY-NOTES-2 pair (2026-12-12). Read from 03:28:55 AEDT (the `date` of my first command) to 03:43:22 AEDT (`date` before writing this file). Git read verbs only (`ls-remote`, `cat-file`, `merge-base`, `log`, `diff`, `show`, `rev-parse`, `rev-list`, `ls-tree`, `cat-file --batch`); no build, no test, no project script; I ran nothing that compiles. Writes only in `/private/tmp/claude-501/s/906025201351/scratchpad/rn2/` (the three files, and `sr/` with extracted blobs and my programs `cnt.py`, `o1.py`).

Files: `RN2_check_brief_FINAL.md` (save as `<bd>/2026-12-12_coagent_QA-RELAY-NOTES-2_check_brief.md`), `RN2_after_blind_FINAL.md` (save as `<bd>/2026-12-12_coagent_QA-RELAY-NOTES-2_AFTER-BLIND.md`). SENT-TIME stands 2 times in each (brief: line 3 and the RULED header; AFTER-BLIND: line 1 and the RULED header). No `[OPEN`, no `[DRAFT`, no `</content>` and no `</invoke>` is left in either (counted by program). Additions of mine that the coordinator did not rule are marked `[second reader's: …]` or `[Second reader's]` in the files.

## 1. What I verified (by my own reads)
- Refs at 03:29:03 to 03:29:05 AEDT: `relay-notes` = `ec3e8ac…` (`H`), `main` = `82617ae…` (`M`, not moved), `pair-harden` = `fc59c31…` (`P`). `cat-file -t`: commit for `H`, `H0`, `D`, `M`, `P`. `H0..H` = 2 commits, one parent each (`f7a8e93` 02:52:38 +1100, `ec3e8ac` 02:53:02 +1100); `merge-base D H` = `D`; `merge-base M H` = `D`; `D..H` 5, `D..M` 5, `M..P` 8; `M` in `P` rc 0, `P` in `M` rc 1.
- Every keyed path exists (`ls -d`, 28 paths). Absent, each with a control from the same listing: `gate_RELAY_NOTES_2_verdict.md`, `gate_relay_notes_2_tests`, `STATUS_QA_RELAY_NOTES_2.md`, any `QA-RELAY-NOTES-2` file in `<bd>`.
- `diff --numstat H0 H`: the 8 Scope paths, 193 insertions and 23 deletions; the `D..H0` control prints `rn_identity_blob.rs` only.
- **Anchors by program** (Python `str.count` over blobs from `git show`, exact text with line breaks, as `run.py:327` counts): X-2, X-3, X-6 each 1 at `H` and at `H0`, at `:388`, `:393`, `:344`. `run.py`'s `M` read by `ast` (module string constants resolved): 115 rows at `H`, 112 at `H0`, 107 at `D`, no duplicate id; 27 rows name `identity_file.rs` at `H`, 24 at `H0`, every anchor 1. M127/M128/M129 anchors 1; each filter matches exactly one `fn` of `rn_identity_notes.rs`; M128's edit gives a file equal to X-2's, M129's equal to X-6's, M127's equal to neither. `fs::symlink_metadata(path)` without the comma: 2.
- Lines quoted: `rn_identity_notes.rs:370-377`, `:438-445` (SKIPPED), `:414` and `:467` (the named assertions), `:477-492`; `identity_cli.rs:769` at `H0` (old pinned string); `rn_slow_reader.rs` `-U0` diff (the places `:14-15`, `:63`, `:183` at `H0`, plus the helper's own `///` line at `+74`); `args.rs:22-24`; CLI README `:40-42`, `:48`, `:51-52`, `:96-97`; `lib.rs:5` (`#![forbid(unsafe_code)]`); `env.sh` whole; `rust-toolchain.toml` (`1.100.0`); `run.py:12`, `:363-364` (`--only`).
- The `.await` table of AFTER-BLIND section 4 matches the file at `H` line for line; 11 `make_channel(`/`attach(` calls, each inside `bounded_setup(` on its own line.
- O-1 counts over all 1,581 blobs, whitespace folded: the new form 0 at `H0`, 4 at `H` (one each in `BACKLOG.md`, CLI README, `args.rs`, `identity_cli.rs`); `BACKLOG.md` lines `:2273` (an `H0` line) and `:2300` (added) hold `then shows \`+\` or \`@\``.
- 16 protected sha256 of `<lb>` `:186-201`: 16 EQUAL at `H`. Tree ids of `crates/coagent-relay/src`, `apps`, `scripts`, `crates/coagent-daemon` equal at `D`, `H0`, `H`; control `crates/coagent-cli/src` differs.
- `BACKLOG.md` byte prefixes `D`⊂`H0`⊂`H`, `D`⊂`M`⊂`P`; `D..M` 27 paths, `M..P` 11; shared with `D..H`: `BACKLOG.md` only.
- `<e1>/list_h.txt` sha256 equals `MANIFEST.sha256` line 28. Line 1 of `gate_GATE_BIND_verdict.md` holds the three-byte dash (`od -c`).
- `<lb>` `:203` (blob-equal list, "and `identity_file.rs` unless R-4 is (a)"), `:264` (second build); `<v1>` `:1`, `:106-115`, `:133`, `:239-242`, `:272-283`; `<ls>` `:335`, `:336`, `:338`, `:362-364`, `:372`, `:374`, `:386`, `:403-405`, `:419`, `:421`, `:433` and its last two lines: each says what the files claim.
- Disk and load at 03:30:54: `/private/tmp` 192 GiB free, Laptop-DEV 14 GiB free; 12 CPUs; load `8.71 7.61 7.10`. `/private/tmp`: 81 names, `qr2n` 0, `rln` 1, `ql2` 1, `qan` 1. `<proj>/tools/tmp`: 299 names, `qr2n` 0, `rln` 1, `qrn-cs` 1. Laptop-DEV is case-sensitive (`ls -d '/Volumes/Laptop-DEV/!coding'` fails; control `/PRIVATE/TMP` resolves) and is mounted `noowners` (`mount`).
- The 11 owner lines quoted in AFTER-BLIND section 7 equal the blobs at `H` (by program).

## 2. Every edit I made (numbered; HIGH / MEDIUM / LOW)
**Brief (`RN2_check_brief_FINAL.md`)**
1. **HIGH. Stray tool markup removed.** Lines 144-145 of the candidate were `</content>` and `</invoke>`, inside the RULED section, with RULED point 9 after them: a seat could read the section as ended there.
2. **HIGH. Section 4 "Results that are not grades", applied first in every cell** (void; tool missing; moved `HOME`/`TMPDIR`; an edit that does not apply or compile; an instrument miss; floor and load; timing re-run; a moved ref). The candidate had no such list: a compile error, a missing tool or a void run had no sentence in most cells, and (X)'s compile error and the instrument miss shared one `STOP Q4`.
3. **HIGH. `STOP Q5` for an instrument that misses**, its own paragraph in section 7, in "How often" and in "Not stop reasons" (coordinator point e). The merge resolver's byte proof now goes there too (it was `STOP Q4`).
4. **HIGH. Section 0 gaps closed.** `ls-remote` failing (once more, then `STOP Q1`); `pair-harden` absent (written, not a STOP); `P` not held (written, to (G)); `<ls>` lines wrong (`STOP Q1`, now said). The candidate's "one differs: STOP Q1" would also have stopped on a moved `pair-harden`.
5. **HIGH. (G) rewritten.** A second `ls-remote` at (G)'s own hour (coordinator point d: "main as the seat's ls-remote reads it at that hour"; the candidate used section 0's read, made before the 90 minutes). Trees A and B decided by program; `M` is not an ancestor of `H`, so tree A is a real merge even if main has not moved. BACKLOG resolution written for both trees with four `cmp` proofs; tree B's common start is `M`'s file, so an `MG` that moved past `M` keeps its own entries (the candidate's "other side, then `H`'s bytes after `D`'s" would drop them in tree B). Trees exported to `Q/ga`, `Q/gb`; names in section 3 updated. Dropped the candidate's fallback of merging an unheld `P2`'s stale `P`: no tree B, What was NOT checked (the model's form).
6. **HIGH. (G) grades made the coordinator's** (RULED 5): the candidate graded a lane test red in the merged tree as N6 (NO GO) and every non-BACKLOG conflict as a Note. Now: red only in tree A: Major for the merge-in, not NO GO; red in tree B only: Note; red that tree A also shows: graded once in tree A; red that `H` shows: graded once in (S); other conflict: Minor tree A, Note tree B. N6's merge clause deleted; "(G), always" not a stop reason.
7. **HIGH. A row's opposite inside its own test** (`M127`'s hard-link phase, `M129`'s first assert): a red there was both N4 ("red at an assertion other than the one named") and RULED 2's Minor ("opposite red"). Now N4, once; the Minor is for a separate opposite test (`M128`'s) only.
8. **MEDIUM. RULED 2 gap:** the other test in a row's failing set, green when run alone, had no grade. Now a Note with both runs [mine].
9. **MEDIUM. (D) `rn_slow_reader.rs`:** the helper's own `///` line (`<a2>` item 4 gives it) is a fourth comment place; the candidate's rule ("comment lines only at the three places") would report it as outside the grant (N1). Now named as part of the grant.
10. **MEDIUM. (D) blob-equal list:** `<lb>` `:203` keeps `identity_file.rs` out only "unless R-4 is (a)"; the brief now says R-4 was ruled (a) (`<a2>` `:12`, Closing (a)), so no false N1.
11. **MEDIUM. N1 gains `unsafe` in an added line** [mine]: (D) checked it and nothing graded it.
12. **MEDIUM. O-4 written out:** if (D) shows a product code line changed outside the two granted changes, the frozen-interface run is owed, as the first check brief's (I) `:118`, with `Q/d`/`Q/td`, as one more heavy run. My reading of "outside doc lines" is marked for confirmation (finding 3 below).
13. **MEDIUM. Slot rule:** start and end time by `date` of every heavy run in STATUS; the load figure named as the FIRST of `vm.loadavg`.
14. **MEDIUM. (W) and RULED 9 grades completed:** coordinator's words narrower: a finding against the coordinator [mine]; a `BACKLOG.md` line the round appended that quotes the old sentence as replaced: no finding [mine]; lane's own added sentence: false and not protection: Minor; narrower: Note; true: none [mine]; a repeating `warning:` line (graded with clippy) and a meant or unmeant `panicked at` in a passing test [mine]; items 1 and 2 SKIPPED on `Q/tmpd`: no finding (`<a2>` R4). RULED 9 narrowed to lines added in this round, so it no longer overlaps AFTER-BLIND RULED 3 (the owner's README lines). RULED 9's first sentence now excludes (T1b) (it overlapped RULED 4's Major).
15. **MEDIUM. N4 gains a test's kind line that names the other kind than the seat's probe** [mine], graded once (it had no grade when the test then passed).
16. **MEDIUM. N6 loses "for a reason in the lane's code"** (a red repeating alone that the seat judged outside the lane's code had no grade); section 4's results 1 and 2 apply first; one reason per failing test.
17. **MEDIUM. Blindness:** the drafter's row counts (115/112/107, 27 each 1) moved from (D) to the AFTER-BLIND; N2's "code (D) shows unchanged" now "code that (D) must show unchanged".
18. **MEDIUM. `CS` absent:** `ls -d '<proj>/tools/tmp'` first; absent or `mkdir` failing: `STOP Q1`; never a disk image or a mount. Where it is: beside the first check's `qrn-cs-82c0fc5` (exists).
19. **MEDIUM. (X)/(Z) "survives" defined** (not void, and no failing assertion checks the clause); a compile error or an edit that does not apply is never a survivor. A row's own anchor not counting 1, or not compiling, is the lane's (N4), not a STOP.
20. **LOW. (S)'s `CS` run** given its whole command. (C) form (iii) refused by the tools: UNRUN, said. `--only` cited at `run.py:12`, `:363-364`. (Z) clause lines named (`:343-345`, `:385-399`, `:349-360`). (O) gives `args.rs:22-24` and README `:51-52` and says both README ranges are in the CLI README.
21. **LOW. Prefix self-control** after `mkdir` (= 1); my read of `/private/tmp` (81 names) added; the TWO blind-list times by `date`; "Marks" names the second reader; "Sections copied" records what came from the QA-LINK-UI-2 brief.
22. **LOW. RULED section:** header with SENT-TIME; time ruled as "90 minutes of work, waits not counted", the cut order marked as the drafter's; RULED 10 lists O-1 to O-7 as ruled; every inline `[OPEN O-n]` replaced by "RULED 10, O-n".

**AFTER-BLIND (`RN2_after_blind_FINAL.md`)**
23. **HIGH. Stray `</content>` and `</invoke>`** (candidate lines 79-80) removed.
24. **MEDIUM. `README.md:48`, `:96-97`, `:40-42` → `crates/coagent-cli/README.md:…`.** The file says "all path:line below are at H"; the root `README.md` has 33 lines, so `README.md:48` pointed at nothing.
25. **MEDIUM. Section 0 item 2:** O-1 ruled (`Q/tmpd`), so `M127` and `M128` STILL GREEN there [REASONED], recorded not graded.
26. **MEDIUM. Section 0 item 4 [mine]:** Laptop-DEV is mounted `noowners`; owner checks on `CS` cannot see another user's file. For What was NOT checked.
27. **MEDIUM. Section 5 items 10 to 12 [mine]:** the coordinator's "tree A is the head itself" does not fit this lane; the one-folder rule against the case-sensitive folder; my reading of O-4.
28. **LOW. Section 7 "For the owner"**, 11 lines verbatim with file:line at `H` (point h), checked by program. Counts moved from the brief; BACKLOG line counts; `--only` no longer open; my read window on line 3; RULED header with SENT-TIME, DRAFT struck, RULED 5 split (cause vs claim), RULED 6 points to the brief's RULED 10.

The drafter's RULED point 9: kept, with these changes: its first sentence excludes (T1b) (overlap with RULED 4); its "sentence the lane wrote itself" limited to added lines (overlap with AFTER-BLIND RULED 3); additions marked as mine. Its other four sentences are as drafted.

## 3. The outcome table (every cell, every reachable result, the one sentence)
"S4.n" = the brief's section 4 result n, applied first in every cell. "R n" = brief RULED point n.
| cell | result | the one sentence |
|---|---|---|
| any | toolchain line, tool missing, no `Compiling` naming the tree, build outside its target, copy not `H` + one hunk | S4.1 VOID; once more; again `STOP Q4` |
| any build | fails only for moved `HOME`/`TMPDIR` | S4.2 `STOP Q4` |
| X, Z, R by hand | edit does not apply / does not compile | S4.3: X → `STOP Q4`; Z → dropped, no grade; a row's own text → N4 |
| D, S lists, W counts, N, G resolver | instrument misses its control | S4.4 VOID, `STOP Q5` |
| any | floor / load ≥ 8 | S4.5 `STOP Q-DISK` / wait |
| any red | could be timing or port | S4.6 run alone; the second graded |
| 0 | `ls-remote` fails twice; `relay-notes` ≠ `H`; `H`/`H0`/`D`/`M` missing; `<ls>` lines wrong; prefix used; `<proj>/tools/tmp` absent or `mkdir` fails; probe wrong | `STOP Q1` |
| 0 | `main` moved; `pair-harden` moved or absent; `P` not held | S4.7 written; to (G) |
| 0 | a merge commit in `H0..H` | written; a finding, not a STOP |
| D | path outside Scope; byte outside grant; protected hash/blob/tree changed; `pub` changed; `unsafe` added | N1 |
| D | all within grant | none; frozen run not owed |
| D | product code changed outside the two grants | N1; frozen run owed (its difference adds no reason) |
| S | fmt/clippy/suite step or new test red at `H`, repeats alone | N6 (one per test or step) |
| S | red/step failure outside T1b, not repeating alone | Note (R9) |
| S | repeating `warning:` | none if clippy 0, else with clippy (N6) |
| S | `panicked at` in a passing test | none if meant / Note |
| S | items 1, 2 SKIPPED on `Q/tmpd` | none (R9) |
| S | SKIPPED on `CS`, or a kind line naming the wrong kind | N4, once |
| S | `H0` name missing at `H` | N3 |
| S | `H` minus `H0` name not in `<a2>` | Major (R9) |
| T1b | red repeats alone / does not | N4 / Major (R4) |
| T1b | green, cut time several times earlier figures | Note (R4) |
| T1b | 20/20 green | none |
| X | killed on a `TMPDIR` | none (R3) |
| X | survives (not void, no assertion on the clause) | N2 |
| R | named test red on its assertion, alone | none (R2) |
| R | named test green, red elsewhere, or red at an in-test opposite | N4, once |
| R | other test also red: red alone again / green alone | Note / Note with both runs (R2) |
| R | separate opposite green / red | none / Minor (R2) |
| R | WHOLE: M01-M126 or M129 not RED, RED alone | Note (R9) |
| R | WHOLE: M01-M126 not RED twice | N3 |
| R | WHOLE: M129 not RED twice, by-hand red | N4 |
| R | WHOLE: M127, M128 on `Q/tmpd` | recorded, not graded (R2, O-1) |
| R | sources not restored / lock hash differs | Note; `Q/c` no more (R9) |
| C | cause established or not | Note (R8) |
| C | form (iii) refused | UNRUN, said; no grade |
| C | lane's claim of what ran shown false | R7 (own finding) |
| W | coordinator's words false, wider or narrower, code as ordered | finding against the coordinator (R6) |
| W | coordinator's words false because the lane's code differs | Minor (R6) |
| W | old O-1 words in `USAGE`/CLI README/pinned test | Major (R6) |
| W | old words in an `H0` BACKLOG line / in the appended correction line | none / none (R6) |
| W | lane's added sentence: more protection / wider or false, not protection / narrower / true | N5 / Minor / Note / none |
| W | README `:40-42`, `:48`, `:96-97` | against the coordinator, owner item, no grade (AB R3) |
| Z | killed / survives, not equivalent / EQUIVALENT | none / Major / Note (R3) |
| G | refs read fails twice | nothing more; NOT checked |
| G | `MG` not held or not containing `M` | no tree A; NOT checked + against the coordinator |
| G | `PG` landed / not held | no tree B, said / no tree B; NOT checked |
| G | tree proof differs | `STOP Q1` for (G) alone |
| G | BACKLOG-only conflict, proofs hold | Note; tree goes on (R5) |
| G | other conflict, or a side not append-only | Minor tree A / Note tree B; no tests (R5) |
| G | red `H` also shows | graded once in (S) (R5) |
| G | red in tree A only | Major for the merge-in, not NO GO (R5) |
| G | red in tree B only / also in tree A | Note / graded in tree A (R5) |
| G | all green | none (R5) |
| G | main moves after (G)'s read | NOT checked |
| O | any | no grade |
| N | hit on an added line or message | N7 |
| N | hit on an `H0` line; a full SHA | listed, not graded |
| lane evidence | UNSHOWN/LOOSE confirmed / not; SHOWN not confirmed | Note / Major; Major (R7) |

## 4. NOT ESTABLISHED (by me)
- That any edit, mutant or row compiles or runs; every expected red or survivor; that X-3 and X-2 are killed on `CS` only; that items 1 and 2 SKIP on `Q/tmpd`.
- That cargo, `rustup`, `RUSTUP_TOOLCHAIN=1.100.0` and the `Q/tools` links work with `HOME` and `TMPDIR` moved; the `v0.0.1` in the `Compiling` lines.
- That `noowners` changes what the owner checks see on `CS` (REASONED from how macOS treats such volumes; not probed).
- The cause of M129's recompilation; whether form (iii) of (C) is accepted.
- That the trial merges conflict only in `BACKLOG.md`; that the lane's tests pass on `P`.
- `<a2r>` beyond the AFTER-BLIND's summary of it; `<a2>` read whole, `<lb>` only at `:184-203` and `:264`; `<v1>` at the cited lines; the first check brief at `:118` and its `frozen` lines; `<ls>` at the cited lines. I did not compare the drafter's AFTER-BLIND section 3 [ST] times with `stat`.
- Whether 90 minutes holds (X, R by hand, run.py WHOLE, Z, T1b and up to two merged trees).

## 5. Findings against the coordinator
1. **Point d's "if main has not moved, tree A is the head itself"** does not fit this lane: `M` is not an ancestor of `H` (`merge-base M H` = `D`). The brief decides it by program; please confirm.
2. **Point f against point g:** "every … TMPDIR … under the check's ONE folder directly under /private/tmp" cannot hold for the case-sensitive runs: `/private/tmp` is case-insensitive. The brief keeps `CS` on the project drive (as the first check did), probe files and test scratch only, 50 MB cap. Please confirm the exception.
3. **O-4 "outside doc lines":** the round's granted product changes include the `USAGE` string (code, not a doc line). I read the ruling as "outside the `//!` lines and the `USAGE` text"; please confirm.
4. **Point h's wording** ("README lines 96 to 97, the CLI README lines 40 to 42"): both ranges are in `crates/coagent-cli/README.md`; the root `README.md` has 33 lines. `:48` reads the other way too and `<a2>` did not name it; I added it to the owner section.
5. **The drafter's RULED point 9** (kept): I changed two of its sentences for overlaps (edit 14).
6. **My additions awaiting your confirmation** (each marked in the files): RULED 2 (other test green alone: Note); RULED 6 (narrower coordinator words; the appended BACKLOG correction line); RULED 9 (warnings, panics; lane sentence false/narrower/true); N1 (`unsafe`); N4 (wrong kind line); O-4's reading; AFTER-BLIND section 0 item 4 (`noowners`) and section 5 items 10 to 12.

## 6. Rules I broke
- Two phrase searches were case-sensitive: the `mkmut.sh` line grep (`'^\$P x(3|2|6) |^P='`) and the anchor-line grep on `identity_file.rs` (`-F`); both returned the lines sought, so no zero rests on them.
- Several greps were piped into `cut -c` for display; each returned the line it sought (presence only); no absence rests on a cut view.
- Two commands used `head -0`, which this `head` refuses ("illegal line count"); nothing depended on them.
- My first count program failed (`ast.literal_eval` refused `C+"…"`); I repaired it and re-ran it; nothing rests on the failed run.
- I used `sed -n`, `awk`, `cat` and `cut` on `git show` output and on files under `rn2/` for reading, and `cat > file` heredocs to write my programs inside `rn2/sr/`.
