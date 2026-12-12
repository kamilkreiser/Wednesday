VERDICT: NO GO — head 77bac8fe342578f5c97a4aa2c2ad16d639d9a031
`main` was not `M`: origin's `main` read 7034b233cfd781eec5802c97550e67fd95d0bacb at both of this seat's reads (17:33 and the last read, section (G)); every result below is of `N` itself, and no merge was made.
Two seats made this check: the first ran sections 0, (D), (X), (S), the mutants, (RD), the probes and the first timing pair (14:32 to 16:44 AEDT, 2026-12-12, when its terminal session ended); the second, under ADDENDUM-1, took over at (T) step 1's "T run 2", proved every tree again against fresh archives, judged every earlier log again with new programs, and made the rest (from 17:32).
Checker: seat QA-AUDIT-NOTES-2 (Opus). `N` = 77bac8fe342578f5c97a4aa2c2ad16d639d9a031 (the lane's head), `H` = 190b740a… (the head first checked), `B` = 82617aee…, `M` = 1d4f136d… (the `main` the lane took in), `X` = 7cacbcfd… (the merge-in), `T` = 94035dd5… (tests), `F` = 40d99968… (fix). Names `<proj>`, `<lb>`, `<a5>`, `<ls>`, `<v1>` as the check brief keys them. Running record: `<proj>/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md`. Evidence: `gate_audit_notes_2_tests/` beside this file. `<x>` stands for a planted sample password. Every figure is from a run of this check unless marked as the lane's.

## BLUF
1. **The first check's three reasons are closed:** the name rule no longer slows down on long names; the `htpasswd` sentence no longer promises the `-C 12` and quoted-password forms; the five wrong forms that had passed every test are each caught now by the test written for them. **But four new wrong forms of the rewritten name rule pass every test of the whole audit crate (NO GO, N2):** one SHOWS the value of names like `compasses_id=<x>` or `bypassed: <x>`, three hide values that must stay readable (`seatPassenger: 4`, `upwards_compass: north`, `x_y_compass: north`). **A second reason is older code of the lane (NO GO, N3):** `htpasswd -b` still shows the password when the file is itself named `htpasswd`, when the word `htpasswd` stands in quotes, or after the flag `-5` or `-2`; the lane's brief names that password as masked.
2. **Timing:** at `N` 4 times the input takes 3.96 to 4.14 times the time (bound 8.0) in three of three runs; the old rule takes 13.4 to 15.7 times, and fails the same test in three of three. 41 rows of this check's own: worst 4.53. The test can be trusted on this machine under a load of 8.
3. **Suites at `N`, all green:** audit 369 passed, host 72, daemon 20, crypto and proto 91, relay and cli 200; `fmt`, `clippy`, check and build exit 0. The red script whole: 216 of 216 red, 369 green. The product itself answers exactly as before on 141,881 inputs.
4. **Scope, merge commit and record hold:** seven files, nothing under `src/` but the one function, `X` is `main` and the lane and nothing else. Every run the READY rests on really ran on the tree it names; the run the outage cut was complete but gave no result, and its second run stands.
5. **Merge readiness:** `main` has moved (`7034b233`), so the tree that lands is not `N`'s. No merge was made here.

## 0. Facts
- 14:32:43 `df` 88 and 32 GiB; verdict, evidence folder, STATUS and `Q` absent at the start. `ls-remote` 14:32:46: `audit-notes` = N, `main` = M. Again 17:33:28 (the second seat's): `audit-notes` = N, `main` = 7034b233cfd781eec5802c97550e67fd95d0bacb.
- `H`, `M` ancestors of `N` (rc 0, 0; control rc 1). First-parent `H..N`: `X` 10:58:16, `T` 11:14:21, `F` 11:22:00, `N` 11:23:22, only `X` with two parents. The lane's STATUS ends with `N`, then its READY line.
- **TP:** first half `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)`; second half: cargo under `Q/tl`, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, `rustfmt 1.11.0-stable`, `clippy 0.1.100`, `TC 1.100.0`, none of the four words; control as written. Longest daemon socket path 60 bytes.
- **Handover (ADDENDUM-1):** `n0c`, `t0c`, `h0c` archived afresh; all 19 trees as named by `diff -r --no-dereference`; 56 files in `Q` and 45 in `Q/rd` sorted: 27 run logs WHOLE, none cut. One left-over status loop of the first seat (pid 49375) was stopped by its number. `STOP Q9: a leftover process outside Q` was raised once: the loop's own `sleep 900` outlived it; it ended by itself at 17:41 and was touched by nothing; nothing depended on it.

## 1. The blind list and the two comparison lists
Complete 14:37:05, AFTER-BLIND first opened 14:37:05 (both by `date`, one command after the other). The list whole is Appendix B; what became of each item:
| item | claim | result |
|---|---|---|
| BL-1 | what the six added tests do not hold | confirmed: Y-C, Y-A, Y-S, Y1, Y3 survive |
| BL-2 | ten wrong forms of the name rule; N's own answer equal to H's | four run and survive; equality shown on 141,881 inputs |
| BL-3 | linear by reading; the test holds one caller, lower-case units | confirmed by 41 rows |
| BL-4 | Y1, Y2 (= Y-S), Y3 | all three survive, as expected |
| BL-5 | the `htpasswd` sentence is wider than the code in two clauses | confirmed, 60 command lines |
| BL-6 | the added words | true but for that sentence and its two copies |
| BL-7 | `X` is `main` and the lane | confirmed by my own tree hash |
| BL-8 | 214 + 2 rows; none names a new test; the red pair under `name_pass_substring` | confirmed |
**In the AFTER-BLIND, not in the blind list:** B-X8 never fails the record's own write or a removal; an all-upper-case name before `=` does not reach the rule; Y-Q; the old sentences left as written; the two ADDENDUM-6 files; PL-1 needs no new anchor; the address pattern's second hit. **In the blind list, not there:** Y1; Y3; a file named `htpasswd`; `-nb` followed by a redirect, a `;` or a JSON field; a redirect before the words; `htpasswd.exe`; B-X1 looks at no text around the mask; B-X5 looks for the user name, not the password; the "five tests" entry leaves out the sixth. **In both:** Y-C, Y-A, Y-S, the two equivalent halves of `held`.

## (D) Scope: no finding
Seven paths of `X..N`, exactly `<a5>`'s Scope, split 3 / 1 / 3. Three test files, `BACKLOG.md` and `docs/M0-OUTCOMES.md` append-only; `docs/AUDIT.md` = X's with D2's old text replaced once. 33 changed lines under `src/`, all inside `fn sensitive` (control: 707 outside for `B..H`); the `cfg!` line equal. 8 named blobs equal at X and N, 8 trees at M and N. `M..N` = `B..H` (21 paths); the 14 the round did not name are blob-equal at H and N. 23 protected files: N = H (two, `gate_r3.rs` and `gate_r5.rs`, differ from `<lb>`'s table by the lane's one ruled hunk each; five table values have the known wrong tails). No `pub`, `unsafe`, `use` or dependency line. Every control fired.
## (X) The merge commit: no finding
Parents H, M. Path lists 21 and 40 as they must be; every lane blob H's, every main blob M's. `BACKLOG.md`: three line subsequences, no line of neither side, 2,477 lines, the formula's blob `a0dfcd4e…`, no marker. Tree `d9444f0e…` derived by a hashing of my own that also gives H's and M's trees. Message: the order's line and the tool's trailer.
## (S) T1 at N: no finding (14:41:18 to 15:13:17, 1,919 s)
| step | exit | results | passed / failed / ignored | seconds |
|---|---|---|---|---|
| fmt; clippy audit; clippy workspace; check; bins | 0 each | | | 2; 5; 6; 5; 1 |
| audit | 0 | 54 | 369 / 0 / 20 | 1,075 |
| audit-host | 0 | 11 | 72 / 0 / 0 | 631 |
| daemon, 13 files | 0 | 13 | 20 / 0 / 0 | 97 |
| crypto, proto | 0 | 8 | 91 / 0 / 0 | 14 |
| relay, cli | 0 | 26 | 200 / 0 / 5 | 72 |
Counted twice (the `test result:` lines, and the per-test lines): equal. No panic, no `SKIPPED` line (output captured). One warning, `unused workspace dependency rand_core`, main's root `Cargo.toml`. Test list: H 455, N 461: none removed, the six added. The five new tests pass; the timing test is ignored here and run in (T).
## (M) Mutants: NO GO N2
| mutant | edit at N (`redact.rs` unless named) | result | grade |
|---|---|---|---|
| X-1 | 172 | killed by its own test alone, `aun_redact_table.rs:726:5`, AUN-R1 | closed |
| X-2' | 626-627 | killed by its own test alone, `:755:5`, AUN-R2 | closed |
| X-4 | 750 | killed by its own test alone, `:773:5`, AUN-R5 | closed |
| X-5 | 258 | killed by its own test alone, `:823:5`, AUN-R7 | closed |
| X-8 | `session.rs:2075` | killed by its own test alone, `aun_fork.rs:417:5`, AUN-F3 | closed |
| **Y-S** (= my Y2) | 606, "is" made "starts with" | passes the nine named files (71 / 0) and the whole crate (371 / 0 / 20) | **N2, shows secrets** |
| **Y-C** | 615, one walk shared by `pass` and `pw` | the same, whole crate 371 / 0 / 20 | **N2**, hides more |
| **Y-A** | 623, `<=` made `<` | named files 71 / 0; whole crate 371 / 0 / 20 (18:55:45-19:14:26) | **N2**, hides more |
| **Y1** (mine) | 623, `while` made `if` | named files 71 / 0; whole crate 371 / 0 / 20 (19:14:46-19:32:59) | **N2**, hides more |
| Y3 (mine) | 703, older code | named files 71 / 0; whole crate not run | Note |
| Y-Q | 623, the walk restarts | killed by the timing test, three of three | closed |
Each in its own archive copy and empty target (79 crates compiled, about 55 s a run). 371 = 369 and the two tests of my harness file. **Probes, each against N over 141,881 inputs (items 115, test literals 3,084, name grid 127,472, corpus 11,210):**
| mutant | differing inputs | moving inputs (N → mutant) |
|---|---|---|
| Y-S | 8 + 1 + 16,115 + 532 | `compasses_id=<x>`, `bypassed: <x>`, `passagespw: <x>`: masked → **shown** |
| Y-C | 4 + 0 + 9,656 + 0 | `upwards_compass: north`, `upward.bypass=true`: shown → masked |
| Y-A | 4 + 0 + 4,065 + 0 | `seatPassenger: 4`, `x2passenger=4`: shown → masked |
| Y1 | 6 + 0 + 8,781 + 15 | `x_y_compass: north`, `my_old_passenger_count: 4`: shown → masked |
| Y3 | 3 + 0 + 0 + 0 | a name with `=` and a blank inside an `=/` value: masked → shown |
| Y-Q | 0 | none |
The lines 606, 615 and 623 are added lines of `git diff -U0 X N` (found by program): RULED 3 (e). `N` itself is right on every one of these inputs; what is missing is a test that would notice if it stopped being so.
## (T) Timing: no finding
| run | loads before, after | `compass_` | `bypass-` | `compass_pw_` | |
|---|---|---|---|---|---|
| N 1, 2, 3 | 7.59, 7.31; 5.60, 5.60; 6.39, 6.36 | 4.14, 3.99, 4.06 | 4.00, 4.06, 3.96 | 3.99, 4.11, 4.05 | ok three times |
| T 1, 2, 3 | 3.00, 8.14; 4.40, 5.03; 7.63, 7.90 | 13.45, 13.69, 13.58 | 15.65, 14.44, 14.31 | 13.44, 13.99, 13.72 | FAILED `:89:5` three times |
| Y-Q 1, 2, 3 | 6.16, 7.08; 7.37, 6.90; 6.33, 5.83 | 13.43, 13.24, 13.35 | 13.52, 13.78, 13.84 | 14.75, 13.32, 13.34 | FAILED `:89:5` three times |
512 KiB: 102 to 105 ms at N, 1.85 to 2.69 s at T. My probe, 41 rows (the round's three units, 16 other units, all callers, lines of many names; 64 to 512 KiB): N worst 4.53, T up to 15.4. The assertion (`aun_redact_time.rs:83`, `:89`) fails on a linear rule only if all three 512 KiB reads are slowed about twofold and the 128 KiB ones not, and passes the old rule only if all three 128 KiB reads are slowed about 1.7 times and the 512 KiB ones not; its best-of-3 figures moved by under 6 percent. Runs: T 2 17:36:22-:54, N 2 17:37:14-:16, N 3 17:37:36-:38, T 3 17:37:58-17:38:24, probe N 17:44:51-17:45:12, probe T 17:50:32-17:53:04, Y-Q 17:58:59-18:00:42, supplement 18:53:36-18:55:25.
## (RD) H against N: no finding
16:07:50 to 16:09:25, release. 141,881 inputs (the first check's corpus, seed 101, 11,210 of them, 260 over the window; its test literals; a name grid, seed 20261212: every name of one and two parts and 21,000 of three, in four contexts; 115 shapes by hand), and 37 more by the second seat: **0 differ.** A flipped character reported in every file; PL-1 gives 79 differing. My own statement of R2, written from the lane's brief, agrees with N on every grid name before `:`; before `=` and as a flag the differences are two other rules (upper-case names, runs of 20 characters) and dotted flags (a Major below).
## (R) Red rows: no finding
By hand (18:12:06-:13): `name_pass_substring` red on `aun_r2_pass_and_pw_outside_ordinary_words`, `aun_redact_table.rs:28:5`, its own label; `aun_t9_gate_over_masking_samples_as_built` red beside it; the new tests green, as expected. WHOLE (18:12:33-18:53:11, 2,438 s): 214 + 2 rows, 216 RED, 0 NOT-RED, `GREEN: 369 tests ok`, exit 0; my own reading of the 216 row logs agrees; the green run's counts equal (S)'s; `Cargo.lock` unchanged.
## (W) Words: no N5
The `htpasswd` sentence clause by clause is Appendix C. Two clauses are wider than the code: "on a line holding `htpasswd`" (the code wants the bare word followed by a blank) and "the third token after `htpasswd`" (the code stops at `|`, `;`, `&`, `<`, `>` and at a next `htpasswd`); "the password of `htpasswd -b <file> <user> <x>`" is false for a file named `htpasswd`. The same holds for BACKLOG entry 1 and the M0 correction. All are `<a5>`'s text: against the coordinator. Every other added sentence is true on my runs, the "five tests" entry narrower (a Note). The lane's own sentences (doc comments of six tests, three code comments): true.
## (E) The lane's record: no N8
The run table (32 rows) is Appendix A. Every run the READY rests on is SHOWN: B1, B2, B3 (five), Item C's `time` and `b1`, X-2', D1, Closing (a) to (f). Marks other than SHOWN: P0 LOOSE (no log; my TP gives the same string); Closing (e) run 2 SHOWN with its end time LOOSE ("13:11:3x", the file says 13:12:11). Notes: two `fmt` logs and one names file the record does not name; the push time "13:2x" stands in a file last changed 13:19:00; the re-read the order put first stands beside A0 to A2; no worktree-clean line beside Closing (a) to (f).
**The outage.** Run 1 of Closing (e), 12:46:17 to 12:48:02, was complete by its own last line, inside the outage window, and did not fail for it: the comparer missed a module `<a5>`'s copy list left out, so it gave no figure. The lane moved its outputs aside, removed nothing, copied the module and ran again at 13:08:41 to 13:12:11 on new archives of B, N and H: that run is on `N`'s tree. `<a6n>` asked it to establish (e) by its own reads; `<a5>`'s void rule ("once more") fits.
**Times.** The five suites 31.5 minutes, mine 31.5; the red script 41 min 53 s, mine 40 min 38 s; a one-test mutant build 6.1 to 9.9 s, mine 6.9 to 12.4 s for the same 79 crates. Each lane figure is one this machine gives.
**The (g) deviation.** Its scan hit the sample address at `aun_redact_table.rs:788`, which is `<a5>`'s own text; the order's literal said STOP for any other hit; the lane explained it and went on. A Note against the record, and a finding against the literal.
## (G) Merge readiness: no finding, no merge made
Read 19:33:06 to 19:33:09, rc 0: `audit-notes` = N, `main` = `MG` = 7034b233cfd781eec5802c97550e67fd95d0bacb (the same as at 17:33; `M` at 14:32). `cat-file -t MG`: `commit`. `N` is no ancestor of `MG` (rc 1: the lane has not landed), `M` is (rc 0: `main` was not rewritten).
| `M..MG`, 7 commits, 9 paths | beside the lane's 21 paths |
|---|---|
| `BACKLOG.md` (27 lines appended at the end) | the one path both changed: the lane adds 46 lines, 26 of them inside the file, 20 at its end |
| `Cargo.lock`; the daemon's `Cargo.toml`, `build.rs`, `src/gate.rs`, `tests/sw_scan.rs`; `docs/DAEMON.md`, `docs/SCANNER.md`, `scripts/red-controls-daemon.sh` | not touched by the lane |
By tree id: `coagent-daemon` CHANGED (the `aw_*` and `an_*` tests start it); `coagent-audit`, `coagent-audit-host`, `coagent-roster`, `coagent-crypto`, `coagent-proto`, `coagent-cli`, `coagent-relay` and `apps` equal at `M` and `MG`; no new crate.
## (N) Names: no finding
336 added lines and 8 message lines, 75 needles (177 forms) on the command line only; both planted controls fired. Listed: four tool trailers; `aun_redact_table.rs:714`, `:715`, `:788` (`<a5>`'s samples), `:789` (code); `aun_fork.rs:339`, a folder's generic English name inside "reporter".

## Void runs and STOPs
No run of this check was void. STOP: `STOP Q9: a leftover process outside Q` (17:34), its cause gone by itself at 17:41. Instrument corrections, each once, with a control: the function-span and protected-list readers of (D); my red-log reader (escaped quotes); my timing units (two "camel-case" units did not exercise the walk: a supplement ran). Slips against the working rules: four `cd` in the seats' own shells (two by each seat), none of which wrote anything; some notes written by heredoc, and some of the check's own notes changed by `sed -i`.

## `<a5>`'s items
| item | mark, by my runs |
|---|---|
| A (main in) | DONE: (X) |
| B-X1, B-X2, B-X4, B-X5, B-X8 | DONE: each kills its mutant alone |
| B-T | DONE: fails at T and under Y-Q, passes at N |
| C, with X-2' | DONE for speed and for the answer on 141,881 inputs; no test holds the walk itself (N2) |
| D1 | DONE: five shapes print as named |
| D2, D3, D4 | DONE, byte for byte; the text itself is wider than the code in two clauses |
| Scope | DONE: (D) |
| Closing (a), (b), (c), (d), (f) | DONE: the same counts in (S), (R), (T) |
| Closing (e) | DONE at its second run; (RD) agrees |
| Closing (g) | DONE, with the deviation above; the word review left no log |

## The first check's reasons and its fix list
| `<v1>` | asked | my runs | |
|---|---|---|---|
| 1, name rule quadratic | a forward walk, a timing unit | 4.1 against 13.4 to 15.7 | CLOSED |
| 2, `htpasswd` words | the sentence as built | the two forms it named are now stated; a third kind found (N3) | CLOSED as found |
| 3, X-2 unguarded | a test | X-2' killed at `:755:5` | CLOSED |
| X-1, X-4, X-5, X-8 | a test each | each killed by its own | CLOSED |
| red rows for them | a row each | none, by the coordinator's ruling | OUT OF THE ROUND |
| Minor, three shapes | BACKLOG entry | appended; each still shown as it says | CLOSED (words) |
| Notes | none | | OUT OF THE ROUND |

## The points the AFTER-BLIND asks to weigh
- **(a)** Above: three closed; a survivor would let `compasses_id=<x>` show (Y-S) or bring back the old over-hiding for names with the ordinary word in a later part (Y-C, Y-A, Y1).
- **(b) Item C's promise:** kept on every input tried, 0 of 141,881.
- **(c)** The sentence is better than the old one and still wider than the code in two places.
- **(d)** Scope, merge commit, suites and reds: clean.
- **(e)** The record is honest; its gaps are small and none carries weight.
- **(f)** `main` moved; nothing merged.
- **Its suspected weak points:** 1, 2 confirmed (N2); 3 confirmed (one caller, lower case), without harm at N; 4, 5 confirmed by reading, not run as mutants; 6 confirmed, and wider than suspected (N3); 7 as marked in (E).

## Findings against the lane
**NO GO reasons**
1. **N2 (M): the walk the round wrote is held by no test.** `crates/coagent-audit/src/redact.rs:606`, `:615`, `:623`. Y-S, Y-C, Y-A, Y1 pass. Reproduce (each): in a copy of `N`, make the one edit of `m/diff_ys.txt` (or `_yc`, `_ya`, `_y1`), then `cargo test -p coagent-audit --no-fail-fast`: all green. Fix: rows in the redaction table, below.
2. **N3 (RULED 5 (a)): `htpasswd -b` shows a password `<lb>`:133 names as masked.** `redact.rs:1069-1118`, above all `:1071-1077` and `:1090`. `<lb>`: "on a line holding the word `htpasswd` and a flag cluster containing a LOWER-CASE `b` … the third non-flag token". Shown: `htpasswd -b htpasswd bob <x>` (also after `cd … &&`, and with `-cb`); `"htpasswd" -b f bob <x>` (either quote); `htpasswd -b -5 f bob <x>` (the user is masked instead; `-2` and `-5` are flags without a value in this machine's manual page). Reproduce: `QAN_RD_IN=items2.hex QAN_RD_OUT=o.tsv cargo test -p coagent-audit --release --test qan_rd -- --exact qan_rd_run` with the first check's harness in a copy of `N`; lines 1-5 and 8. **To weigh:** the base showed these too, `H` and `N` answer alike, the round did not touch the function, and the lane had written the next-command stop down as a seat choice (`<ls>`:611). The verdict stands on reason 1 without this one.
**Majors, against older code, not the round (RULED 5 (d), (e); H and N alike)**
3. Other `htpasswd` forms the orders do not name: after `htpasswd -nb bob <x>` any further text (`2>&1`, `; ls`, `# note`, a later JSON field) takes the mask and the password shows (and a harmless word is hidden); `-b > out file user <x>`; a line continued with `\`; `htpasswd.exe`; `-b5`, `-nb5`. BACKLOG entry, in words: "htpasswd in batch mode: the password is shown when text follows an `-nb` pair, when a redirect stands before the file, on a continued line, for `htpasswd.exe`, and with a digit in the flag cluster; the rule counts tokens to the line's end; it should stop at the closing quote or the operator and take the token before it."
4. A dotted flag before a blank: `--db.password <x>`, `--spring.datasource.password <x>` show the value (`redact.rs:786-800`: a flag's name ends at the `.`); with `=` or `:` it is masked. BACKLOG entry, in words: "a flag whose name holds a dot is not read as a name when its value follows after a blank."
5. A key glued to a word by a zero-width space or joiner is shown: both passes remove those characters first, and the docs' stated miss ("a token glued to other letters") then applies, though the reader of the original sees two tokens. BACKLOG entry, in words: "match the known key prefixes on the unstripped text as well."
**Notes**
6. Y3: no test holds a name with `=` and a blank inside an `=/` value (older code, `redact.rs:703`).
7. The "five tests" BACKLOG entry leaves out the sixth, the timing test, which has no red row either.
8. Tests narrower than their comments: B-X2 looks at one of three values; B-X1 at no text around the mask; B-X5 for the user name only, at window ends after the `@`; B-X8 never fails the record's own write nor a removal.
9. The record's small gaps named in (E), and the (g) deviation.

## Findings against the coordinator
1. `<a5>` B-X2 sketched three names and one asserted value: Y-S passes it.
2. `<a5>` Items B and C asked no test of the walk: no name with two ordinary parts, no case or digit split, though Item C rewrote exactly that.
3. `<a5>` D2, D3, D4: the two clauses wider than the code. Words I would sign: "after the bare word `htpasswd` followed by a blank, up to the line's end, a token starting with `|`, `;`, `&`, `<` or `>`, or a next bare `htpasswd` (so a file of that name ends the reading and the password is shown)".
4. `<a5>` B-T: one caller, lower-case units; B-X8: failures at the evidence writes alone.
5. `<a5>` (g): its STOP could not hold for its own sample. `<a5>` (e): a module left out of the copy list. `<a5>` A0: no pinned toolchain (repaired by `<a6>`). `<a5>` FOR THE RE-CHECK (2): PL-1 needs no new anchor, confirmed. Two files numbered ADDENDUM-6.
6. `<lb>` R6 (d) leaves open where a command's tokens end; `<lb>`:80 has five wrong tails.
7. The check brief: (S)'s clippy-audit step prints `Compiling`, never `Checking` (the crate has a build script); RULED 5's head words "readable" wider than `<lb>`:125 (`COMPASS=north` is masked by the older upper-case rule, `docs/AUDIT.md`:706). ADDENDUM-1's `STOP Q9` for a left-over without a `Q` path fires on the `sleep` of the very loop it orders stopped; `Q/tl/tmp/m1-daemon` was empty, so it held no key files.

## Merge readiness
Not ready: NO GO, and `main` has moved. A merge-in after this check must run again, on the tree it makes: T1 as (S) runs it (the daemon's `aw_*` and `an_*` tests above all, because `main` changed the daemon crate and `Cargo.lock`), the red script whole, the daemon's own red script, which `main` changed, and the proofs of the one shared file: `BACKLOG.md` resolved with no line of either side lost (both sides append at its end; the lane also inserts inside it). `docs/M0-OUTCOMES.md` is changed by the lane alone. No crate that `coagent-audit` or its host tests build on has moved. The landing round must add the tests of the fix list below and settle the `htpasswd` forms.

## For the owner, in plain words
This is the second time this piece of work has been sent back, so it comes to you.
- **What is wrong.** The part that hides passwords in the activity record works, and the slowdown found last time is gone. But the rule that tells harmless words like "compass" from real password names was rewritten, and its safety tests would not notice four ways of breaking it later; one of those would show passwords. Separately, one kind of web-server password command (`htpasswd`) still shows its password in a few spellings that we had asked to be hidden.
- **What it would take.** About a dozen more test lines for the rewritten rule, and a small repair of the `htpasswd` rule with its own test lines. Then the same checks again, on top of the newest main version. Or you accept the `htpasswd` gap as a known one, written down, and ask for the test lines alone.
- **What is protected today.** As far as we can tell, everything that was hidden before this round is still hidden: we compared about 142,000 samples and found no difference. Every test we ran on this version passes. Nothing of this is in the main version yet.
- **Still not protected:** passwords in the `htpasswd` spellings above, in options with a dot in their name (like `--db.password`), and keys glued to a word by an invisible character. Those gaps are older than this round.
- **What nobody has seen:** this working in a real session, in the desktop app, or on Windows.

## What was NOT checked
A real session; the daemon in use beyond its own tests; Windows; the desktop app; the session differential (no line of `session.rs` changed) and the base-against-head redactor classifier, neither re-run; how `N` merges with the `main` of now; anything landing on `main` after (G)'s read; Y3 on the whole crate suite; the ideas of the AFTER-BLIND not run as mutants (B-X8's record write and removal, B-X5's window ends before the `@`); the two halves of `held` judged equivalent by reading alone. Nothing that RULED 1 forbids to cut was cut; of what it allows, the whole-crate run of Y3 was not made.

## NO GO: closed fix list (material for the owner's decision, not an order)
1. **`redact.rs:606`, `:615`, `:623` (N2).** Add rows to `tests/aun_redact_table.rs`, each on its own AUN-R2 label. Must be masked: `compasses_id=<x>`, `bypassed: <x>`, `passagespw: <x>` (kills Y-S). Must be kept whole: `upwards_compass: north`, `upward.bypass=true` (Y-C); `seatPassenger: 4`, `x2passenger=4` (Y-A); `x_y_compass: north`, `my_old_passenger_count: 4` (Y1). Better still, one test that compares the rule with a plain second statement of it over every name of two parts and a sample of three. Show each red under its mutant (`m/diff_ys.txt`, `_yc`, `_ya`, `_y1`) and green without it. No product line changes.
2. **`redact.rs:1069-1118` (N3).** A token `htpasswd` ends the reading only after an operator, not as the file's name; a quote after the word is allowed; a token of `-` and letters or digits is a flag (`-C` and `-r` excepted, whose value the coordinator has ruled out of the rule). Rows in `aun_r6_four_narrow_shapes` for each shape of reason 2, with a red row. Or: the coordinator rules these stated misses, and the sentence says so in the words of finding 3 against the coordinator.
3. Re-run after either: T1, the red script whole, the timing test, the H-against-N comparison (every difference explained by item 2), and the mutants Y-S, Y-C, Y-A, Y1.

## Evidence stored as `.hex`
- `m/`: `an_mut.txt`, `mut_x1.log`, `mut_x2p.log`, `mut_x4.log`, `mut_x5.log`, `mut_x8.log`, `mut_y1.log`, `mut_y3.log`, `mut_ya.log`, `mut_yc.log`, `mut_ys.log`
- `prog/`: `dx.py`, `ev.py`, `gen.py`, `inputs.py`, `names.py`, `stepd.out`, `stepd.py`, `supp.py`, `times.py`
- `r/`: `red.log`
- `rd/`: `cmp_all.txt`, `items`, `items2`, `lits`
- `t/`: `t_pt.log`, `t_ptt.log`, `t_yqp.log`, `times`, `times4`
Reason: each holds sample passwords or a key-shaped sample the tests print; a hosting service's push protection refuses such files. The sha256 of the raw bytes stands beside each. Outputs over 5 MB stay in `Q`; their size and sha256 are in `LARGE_FILES_IN_Q.txt`.

## Size and restart
`Q` holds 7.3G. `Q/tl/tmp/` is where the daemon tests keep key files; they removed their own folders, it is empty, and nothing of it was copied. After a restart empties `/private/tmp` no result of this verdict needs a run again; the comparison outputs over 5 MB would be lost (made again in two minutes from the inputs' programs, which are in the evidence folder), and so would the 216 single row logs of the red script (18 MB, `Q/redlogs`; `r/red.log` and the green run's log are kept).

## Appendix A: the run table of (E), as written 14:38 to 14:41 (`wt` = the lane's worktree)
Times are `stat` birth-change of the log. `wt` = the lane's worktree, `L` = `<lsw>/logs`. "bins" = births of the test binaries the log names, against the log's window. Every wrapper log: `red variables set: 0`, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, `== end`. Wrapper = `<a5>`'s bytes (4104, `508a6867…`, READ).
What shows the worktree at the named commit, for every `wt` row: the porcelain is quoted only at A1 and after X; later rows rest on the commit order, the READ equality of trees (three test files equal T/N; `redact.rs` equal F/N) and my own (D). No porcelain line stands beside Closing (a) to (f): a gap in the record, the same for all.

| # | run (`<ls>` line) | claimed | log, stat | compile of its tree; target; Finished | bins | output against the commit | mark |
|---|---|---|---|---|---|---|---|
| 1 | A0 `v` (691) | 10:57 | v.log 10:57:45-:47 | none needed | - | version, 0 red | SHOWN |
| 2 | A2-A4 merge (696-701) | 10:58-11:00 | no log; `merge/` files 10:58; X 10:58:16 | - | - | my (X) gives the same blob and tree | SHOWN by (X) |
| 3 | `fmt` (705) | 11:0x | fmt_b1.log 11:00:22-:23 | - | - | void by `<a6>` | void, said |
| 4 | P0 (715) | - | no log | - | - | same string as my TP | LOOSE (no log) |
| 5 | P1, P2 (716-717) | - | v_tc.log 11:08:06; fmt_b2.log 11:08:06-:07 | - | - | `fmt-audit exit=0` | SHOWN |
| 6 | lint before T (721) | 11:13:57-11:14:15 | lint_b1.log the same | empty `target` (born 11:14:04); 29 Compiling, coagent-audit of wt; 11.45 s | - | fmt 0, clippy 0; before T (11:14:21) on the tree T recorded | SHOWN |
| 7 | B1 at T (723) | 11:14:48 | b1_T.log 11:14:48-:53 | 67 Compiling, wt; 4.09 s | reborn 11:21:01 by row 18 | 3 + 14 passed, T's names | SHOWN |
| 8 | B2 at T (724) | 11:15:20-:57 | b2_T.log the same | empty `target-rel` (11:15:20); 79 Compiling, wt; 11.88 s | reborn 11:20:31 by row 17 | fails at `:89:5`, the six-name file of T | SHOWN |
| 9 | B3 x1 (728) | 11:16-11:19 | mut_x1.log 11:16:57-11:17:07 | empty `mut/tx1`; 79, mut/x1; 9.91 s | inside | `:726:5` | SHOWN |
| 10 | B3 x2 (729) | same | mut_x2.log 11:17:33-:39 | empty; 79, mut/x2; 6.12 s | inside | `:755:5` | SHOWN |
| 11 | B3 x4 (730) | same | mut_x4.log 11:17:59-11:18:07 | empty; 79, mut/x4; 7.79 s | inside | `:773:5` | SHOWN |
| 12 | B3 x5 (731) | same | mut_x5.log 11:18:27-:34 | empty; 79, mut/x5; 6.20 s | inside | `:823:5` | SHOWN |
| 13 | B3 x8 (732) | same | mut_x8.log 11:18:54-11:19:02 | empty; 79, mut/x8; 6.89 s | inside | `aun_fork.rs:417:5` | SHOWN |
| 14 | counts at T (733) | - | one_T_x8counts 11:19:08-:09, one_T_x5counts 11:19:09 | 0 Compiling; row 7's compile, same target, after T | reborn by row 18 | 1 passed each | SHOWN |
| 15 | (not in `<ls>`) fmt | - | fmt_c1.log 11:19:54-:55 | - | - | exit 0 | unnamed log |
| 16 | (not in `<ls>`) fmt | - | fmt_c2.log 11:20:04 | - | - | exit 0 | unnamed log |
| 17 | Item C `time` (735) | - | c_time_F.log 11:20:27-:32 | coagent-audit of wt alone; `target-rel`; 3.38 s | inside (11:20:31) | passes, ratios 4.11/4.01/4.01; before F, on the tree F recorded (its `write-tree` = F's tree) | SHOWN |
| 18 | Item C `b1` (736) | - | b1_F.log 11:20:59-11:21:02 | coagent-audit of wt; 1.93 s | inside (11:21:01) | 3 + 14 passed | SHOWN |
| 19 | X-2' (739) | - | mut_x2p.log 11:21:38-:45 | empty `mut/tx2p`; 79, mut/x2p; 6.69 s | inside | `:755:5` | SHOWN |
| 20 | D1 (742) | 11:22 | harness_d1.log 11:22:33-:44 | empty `d1t`; 69, d1; 10.79 s | out.json 11:22:51 | five lines | SHOWN |
| 21 | D2-D4 (743-745) | - | no log; helper files 11:22-11:23 | - | - | my (D): the bytes are `<a5>`'s | SHOWN by (D) |
| 22 | Scope (747) | 11:2x | scope.txt 11:23:55-:57 | - | - | after N (11:23:22) | SHOWN |
| 23 | Closing (a) (748) | 11:24:29-11:25:03 | t1_N.log the same | `Checking coagent-audit` (wt); 2.24 / 15.51 / 2.61 / 6.54 s | - | five exits 0 | SHOWN |
| 24 | Closing (b) (749) | 11:25:28-:51 | list.log the same; list_n.txt | coagent-audit; 5.66 s | 2 before (row 18), 50 inside | 389 | SHOWN |
| 25 | (not in `<ls>`) | - | names_n.txt 11:25:51 | - | - | names of row 24 | unnamed file |
| 26 | Closing (c) (752) | 11:26:19-11:57:49 | suites_N.log the same | 19 Compiling, wt | 52 before (rows 18, 24; same target, after N's source), 47 inside | 112 results, 752/0/25 = 369+72+20+91+200 passed, 20+5 ignored | SHOWN |
| 27 | Closing (d) (758) | 12:03:46-12:45:39 | red_N.log the same; `red-target` born 12:03:46, `-mut` 12:26:38; 217 row and green logs 12:0x-12:45:39 | script's own | script's own | 216 rows, GREEN 369 | SHOWN |
| 28 | Closing (e) run 1 (762) | 12:46:17-12:48:02 | quarantined diffs_an5.log 12:46:16-12:48:02 and 8 build logs 12:46:17-12:47:55 | 8 x 69 Compiling, each its own tree; 9.6 to 12.3 s | - | every comparison `ModuleNotFoundError: rtable`: no figure | ran whole, NO RESULT (as `<ls>` says) |
| 29 | Closing (e) run 2 (765-768) | 13:08:44-"13:11:3x" | diffs_an5.log 13:08:41-13:12:11 and 8 build logs 13:08:44-13:11:28 | 8 x 69, trees born 13:08:41-:43; 9.8 to 11.5 s | out files 13:09:15-13:12:11 | B-N pass, PL1-4 fail, PL-1 on H 69/57, H-N 0/0 | SHOWN (end time LOOSE) |
| 30 | Closing (f) (871) | 13:18:03-:08 | timing_N.log the same | gate (release) built here: coagent-audit, 2.08 s; `aun_redact_time` reused from row 17 (0.39 s), `redact.rs` and the test equal F/N | 1 before, 1 inside (13:18:07) | 3 passed | SHOWN |
| 31 | Closing (g) scan, absolute words (872-873) | - | scan/scan.txt 11:27 | - | - | my (N), (W) | SHOWN / no log for the word review |
| 32 | push (874) | "13:2x" | no log; `<ls>` last changed 13:19:00 | - | - | `ls-remote` gives N | done; time a pattern the file's own time contradicts (it was before 13:19:00) |

Overlaps: none by the windows but row 31's scan (11:27, light) inside row 26. 

**The run the outage cut.** Run 1's log is complete: its last line is the script's last command, 12:48:02, inside the outage window (about 12:46-12:55); the network was not used by it. It did not fail for the outage but for a module `<a5>`'s copy list left out. The lane moved its outputs aside (nothing removed), copied `rtable.py` (13:08:15), left the script unchanged, and ran again under the slot rule. `<a6n>` asked it to establish (e)'s result by its own reads; `<a5>` names no rule for a run with no result but the void rule ("once more"), which fits. Run 2's trees are new archives of B, N, H (born 13:08:41-:43), head printed = N.
**Times.** The lane's re-read "first" stands beside A0-A2 (10:57), by its own figures. `<a6>`'s file now bears 11:11:29, after the lane read it (11:08:01); `<a6n>`'s 13:18:45, after its reading (13:07:36): the coordinator's files were saved again later; the lane's `wc` values are compared below.
My own seconds for each step are laid beside these in the verdict as the runs come.

## Appendix B: the BLIND LIST, as written before 14:37:05
**Files of `git diff X N --name-only` (7), numstat, owner clause (`<lb>` section 2):**
| file | + | - | commit | mark |
|---|---|---|---|---|
| BACKLOG.md | 15 | 0 | F N | OWNED (append only, `<lb>`:74) |
| crates/coagent-audit/src/redact.rs | 24 | 9 | T F | OWNED (`<lb>`:74, private helpers) |
| crates/coagent-audit/tests/aun_fork.rs | 130 | 0 | X T | OWNED (`aun_*.rs`, `<lb>`:74) |
| crates/coagent-audit/tests/aun_redact_table.rs | 122 | 0 | X T | OWNED (same) |
| crates/coagent-audit/tests/aun_redact_time.rs | 36 | 0 | X T | OWNED (same) |
| docs/AUDIT.md | 7 | 2 | F N | OWNED (`<lb>`:74) |
| docs/M0-OUTCOMES.md | 2 | 0 | F N | OWNED (append only) |
OUTSIDE: none.

**BL-1 (brief item 1: the six tests added, counted by program over `diff -U0 X N -- crates`: 6 `#[test]`, 1 `#[ignore]`; control B..H: 20 and 1).**
- `aun_r1_one_mask_across_a_split_the_narrow_pass_sees` (redact_table:711). Property: ranges of the two passes separated only by removed characters are ONE mask. Inputs: two, both U+2066 and an AKIA sample. One assertion, at the end, nothing before it. Passes while broken: if the join held for U+2066 only; if text outside the mask changed (the visible `xBearer `/`abc` is not compared). NOT held: the other joining characters (FE0F, 034F, E0020, 3164, E0100), a kept character between two masks, three masks, a non-AKIA secret.
- `aun_r2_an_ordinary_word_does_not_hide_another_secret_part` (:736). Property: an ordinary word in one part does not excuse a match in another. Four inputs; asserts only that the named secret is ABSENT: in case 1 only `8080:80` is looked at, the values of `pass_id` and `compasses_id` are not. One assertion, at the end. Passes while broken: every OVER-mask passes; `compasses_id` shown passes. NOT held: any name whose ordinary word is in the SECOND or later part and that must stay readable (no test in the crate holds one: my scan over every name in the test files finds readable only `compass`, `bypass`, `passenger_count`, all first-part); a case or digit split; a word that only BEGINS with an ordinary word; 8 of the 14 words are in no redactor test at all.
- `aun_r5_a_name_inside_an_eq_slash_value_is_still_read` (:764). One input, the inner name followed by `:`. NOT held: the inner name followed by `=` and a blank, a quoted inner value, two inner names.
- `aun_r7_a_window_end_inside_link_user_info_shows_none_of_it` (:785). One link, window ends from after `@` to the host's end; two `setup:` assertions per step and one after (`masked_in_window > 0`). Passes while broken: at ends where the window's own redaction shows the user-info it checks nothing (by design); only the string `bob` is looked for, not the password. NOT held: window ends BEFORE the `@`; other rules whose match ends after the cut (PEM block, quoted value, netrc).
- `aun_evidence_write_failing_once_keeps_the_evidence_written_before_it` (aun_fork:324). Fixture: two forked authors, one reporter. Many `unwrap`s and `setup: found >= 2` stand before the property. NOT held: the same cross-check record offered AGAIN with the store healed after a mid failure; two failures; the slot write failing after all evidence is written (older test holds it); evidence already stored.
- `aun_redaction_time_scales_linearly_on_long_names_of_ordinary_parts` (redact_time:66, ignored): see BL-3.
Shown by: (M), reading. Cell (M), (S).

**BL-2 (item 2: wrong forms of `sensitive`; "answer" against H's).**
| wrong form | name that moves | direction | a test at N holds it? |
|---|---|---|---|
| `while` advance made `if` (one part per match) | `x_y_compass` | hides more | no |
| `parts[i].1 <= at` made `<` | `2passage`, `idPassenger` (touching parts) | hides more | no |
| `i` declared once for all entries, not per entry | `upward_passage` | hides more | no |
| exact word made `starts_with` | `compasses`, `passagespw`, `passivepass` | SHOWS more | `compasses_id` is an input, its value is not asserted |
| `ordinary[i]` made `any` ordinary | `compass_pw` | SHOWS more | yes (the new R2 test) |
| `<= at` made `<= at + p.len()` | `compass` | hides more | yes (`compass: north`) |
| end test `at + len <= parts[i].1` dropped | none: no list word ends in `p`, `pa` or `pas` | none (equivalent) | n/a |
| `parts[i].0 <= at` dropped | none: a match never starts in a separator | none (equivalent) | n/a |
| word compared with `name` not `lower` | `Compass: x` | hides more | no |
| only the first match of an entry looked at | `compass_pass` | SHOWS more | `upwards-pw` (yes, same closure) |
By reading, N's rule itself gives H's answer: parts are disjoint and sorted, matches come in increasing `at`, so the walk stops at the one part that can hold `at`. Cells (M), (RD).

**BL-3 (item 3: linear time).** By reading, `sensitive` is linear: 14 length-first compares per part once, one windows pass per entry, one walk per `pass`/`pw`. Callers by `git grep -F 'sensitive('` at N: `assignments` (redact.rs:742, :745), `flags` (:798). `assignments`: a name ends at the previous `=`/`:`/blank, so each byte is in one name; `flags`: the scan resumes at the name's end. No input found on which either grows faster. The test: units `compass_`, `bypass-`, `compass_pw_`, sizes 128/256/512 KiB, `NAME=` only, best of 3 in us, ratio t(512)/t(128) < 8.0 (redact_time:83). It can pass on a quadratic rule if the quadratic part at 128 KiB is under half of the linear part, or if load slows all three 128 KiB runs by 2x or more; it can fail on a linear rule if load slows all three 512 KiB runs by 2x or more. Probe units: `idCompass`, `passage2`, `compass.`, `passage_upward_`, `pw_compass_`, `compass` (one part), plus the round's three; callers `NAME=`, `name:`, `"name":`, `--name `, many names each with `=` and with `:`. Cell (T).

**BL-4 (item 4: my mutants; anchors counted by `str.count` over `git show`: each 1, new text 0).**
- **Y1** redact.rs, `while i < parts.len() && parts[i].1 <= at {` -> `if …`. An ADDED line of X..N. Attacks "the walk finds the part that holds the match". Aimed at: ordinary word in a third or later part. Moving input `x_y_compass: north` (N keeps `north`, mutant masks it). Expected: SURVIVES (the crate's readable rows are all first-part).
- **Y2** redact.rs, `.any(|o| o.as_bytes() == &lower[s..e])` -> `.any(|o| lower[s..e].starts_with(o.as_bytes()))`. An ADDED line. Attacks "exactly a word of the list" and what the new R2 test assumes (its first case holds `compasses_id` but looks only at `8080:80`). Moving input `compasses: hunter-word` (N masks, mutant SHOWS). Expected: SURVIVES.
- **Y3** redact.rs `assignments`, `|| p < masked_to {` -> `|| p < masked_to || (c == b'=' && p < slash_to) {`. Older code. Attacks the new R5 test's one input (inner name with `:`). Moving input `API_KEY=/a:password= <x>` (N masks `<x>`, mutant shows). Expected: SURVIVES; a Note.

**BL-5 (item 5: the htpasswd sentence against `htpasswd_batch`, redact.rs at N, the fn under "R6 (d)").**
Clauses: (a) "on a line holding `htpasswd`": the code asks a command WORD (`is_cmd`: blank or end after it; not a letter, digit, `_`, `.`, `-` before it): the sentence is WIDER. (b) "lower-case `b` among its flag clusters (a `-` and letters)": as the code (`-b5`, `--` are not clusters). (c) "the third token after `htpasswd` that is not such a cluster": the code stops at a token starting `|;&<>` and at a next `htpasswd` word: WIDER. (d) "with an `n` and exactly two such tokens, the second": as the code. (e) a flag's value counts as a token: as the code. (f) quoted password with a blank: as the code.
| line (secret = `<x>`) | syntax kind | code expected | sentence says |
|---|---|---|---|
| `htpasswd -b htpasswd bob <x>` | file named as the command | nothing masked, SHOWN (the scan stops at the second `htpasswd`) | third token masked: sentence wider |
| `htpasswd -nb bob <x> 2>/dev/null` | redirect with a digit | `2>/dev/null` masked, SHOWN | same by its rule |
| `htpasswd -nb bob <x>; echo ok` | command list, glued `;` | `echo` masked, SHOWN | same by its rule |
| `{"command": "htpasswd -nb bob <x>", "cwd": "/x"}` | JSON log line | `"cwd":` masked, SHOWN | same by its rule |
| `htpasswd -b -- .htpasswd bob <x>` | end-of-options | `bob` masked, SHOWN | same by its rule |
| `htpasswd -nb bob <x> \| tee f` | pipe | masked | masked |
| `echo $(htpasswd -nb bob <x>)` | substitution | masked with `)` | masked |
| `htpasswd -b > out .htpasswd bob <x>` | redirect before the words | nothing masked, SHOWN | third token = `.htpasswd`: differs |
| `htpasswd.exe -b f bob <x>` | Windows name | nothing masked, SHOWN | line holds `htpasswd`: masked: wider |
| `htpasswd -b5 f bob <x>` | digit in the cluster | nothing masked, SHOWN | not a cluster: same |
| `htpasswd -b \`+newline+`f bob <x>` | continuation | SHOWN | "on a line": same |
Cell (W).

**BL-6 (item 6: words).** False if: the BACKLOG symptom lines do not print as written (run each); "measured on these shapes" holds only for shapes named; "masks the third token after `htpasswd`" (no mention of where the scan stops: wider, BL-5); "three shapes are still shown" (run the three); "five tests are held by mutants" "each was shown red … and green without it" (cell (M) re-makes the five); "no `cfg` variant and no row names them" (true by my count: 0 rows name any of the six tests; but the entry says five tests and the round added six: the timing test is also without a row). Doc comments: R1 "is one mask" (measured on two inputs); R7 "shows no byte of the user-info that the redaction of the whole window masks" (one link); time "in proportion to its length" (three units); F3 "nothing after it is written, the record is not kept" (one fixture). Code comments: "linear in the name, not matches times parts" ((T)); "the parts are disjoint and in order" (`name_parts`, read). Cell (W).

**BL-7 (item 7: the merge).** `git diff --name-only H X`: apps/desktop (21), coagent-cli (5), coagent-crypto (7), coagent-proto (1), coagent-relay (3), BACKLOG.md, docs/CRYPTO-GLUE.md, scripts/red-controls-pair.sh. coagent-audit and -host build on coagent-crypto, -proto, -roster: crypto and proto moved, roster did not. The daemon builds on those and coagent-relay, and starts coagentd and its bins. BACKLOG at X: the lane inserted 23 hunks inside the file and 5 lines at the end; main appended 167 lines at the same end: X = H's first part, with M's 167 lines and H's last 5 in one order or the other (2310+167 = 2477 lines, as X has). Proof: line-subsequence of each side, no line of neither, line count, byte equality with the built file. X = main and the lane only if each path's blob is H's (lane paths) or M's (main's paths), and the tree id equals one I derive from the two trees. Cell (X).

**BL-8 (item 8: red machinery).** By my program: 214 cfg rows + 2 source-mutant rows = 216 at N (control B: 198 + 2 = 200). One row tests R2: `name_pass_substring`, target aun_redact_table, test `aun_r2_pass_and_pw_outside_ordinary_words`, label `AUN-R2: ordinary text changed: compass`. No row names a test the round added. Green count = lines `^test .* ok$` of one `cargo test -p coagent-audit` (doc tests included, ignored not). A row's red is told apart by its own log file `<name>.<test>.log`, its `RED CONTROL BUILD` line and the label within 12 lines of the panic; under `name_pass_substring` I expect the older R2 test and the over-masking sample test red, the five new tests green (they assert secrets absent, and the variant masks more). Cell (R).

BLIND LIST complete: 2026-12-12 14:37:05 AEDT
AFTER-BLIND first opened: 2026-12-12 14:37:05 AEDT

## Appendix C: the `htpasswd` sentence clause by clause ([n] = line n of `rd/items.hex`)
**The htpasswd sentence** (`docs/AUDIT.md`, the hunk; the fix order's text word for word) against `htpasswd_batch` (`redact.rs:1063-1118`):
| clause | code line | my shapes | mark |
|---|---|---|---|
| "on a line holding `htpasswd`" | `is_cmd`: start of text or no letter, digit, `_`, `.`, `-` before it, AND a blank or the end after it | `htpasswd.exe` [90], the name in quotes [101], `x-htpasswd` [95], `xhtpasswd` [107]: password shown | **wider than the code** |
| "with a lower-case `b` among its flag clusters (a `-` and letters)" | `t[1..]` all ASCII letters | `-b5` [91], `-bC12` [104]: no cluster, shown; `-cb` [105]: masked; `-B` alone: kept | true |
| "the third token after `htpasswd` that is not such a cluster" | `words.get(2)`, but the scan ENDS at a token starting `\|` `;` `&` `<` `>` and at a next `htpasswd` word | `htpasswd -b htpasswd bob <x>` [82], `-b -- htpasswd` [102], `-b > out .htpasswd bob <x>` [89]: nothing masked, password shown | **wider than the code** |
| "with an `n` … and exactly two such tokens, the second" | `has_n && words.len() == 2` | [73] masked; a third token of any kind (`2>/dev/null` [83], `; echo` [84], the rest of a JSON line [85]) takes the mask, password shown | true |
| "the password of `htpasswd -b <file> <user> <x>`" | as above | [72], [93], [94], [98]-[100], [106] masked; **[82] shown: its `<file>` is named `htpasswd`** | **false for that file name** |
| "and `htpasswd -nb <user> <x>`" | as above | [73], [87], [88] masked; [83], [84] shown (text after it) | narrower cases shown |
| "a flag's value counts as a token … shows the password" | as above | [74], [78], [112] as said | true |
| "of a quoted password holding a space the part after the space is shown" | split at blanks | [75] as said | true |
| "`password reset link sent` and `htpasswd -B -c …` are kept" | - | [76], [77] kept | true |
The sentence is the coordinator's text: a finding against the coordinator (RULED 6), not N5.
