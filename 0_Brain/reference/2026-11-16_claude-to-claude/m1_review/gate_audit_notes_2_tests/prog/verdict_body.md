
Two seats made this check: the first ran sections 0, (D), (X), (S), the mutants, (RD), the probes and the first timing pair (14:32 to 16:44 AEDT, 2026-12-12, when its terminal session ended); the second, under ADDENDUM-1, took over at (T) step 1's "T run 2", proved every tree again against fresh archives, judged every earlier log again with new programs, and made the rest (from 17:32).
Checker: seat QA-AUDIT-NOTES-2 (Opus). `N` = 77bac8fe342578f5c97a4aa2c2ad16d639d9a031 (the lane's head), `H` = 190b740a… (the head first checked), `B` = 82617aee…, `M` = 1d4f136d… (the `main` the lane took in), `X` = 7cacbcfd… (the merge-in), `T` = 94035dd5… (tests), `F` = 40d99968… (fix). Names `<proj>`, `<lb>`, `<a5>`, `<ls>`, `<v1>` as the check brief keys them. Running record: `<proj>/5_Project_History/STATUS_QA_AUDIT_NOTES_2.md`. Evidence: `gate_audit_notes_2_tests/` beside this file. `<x>` stands for a planted sample password. Every figure is from a run of this check unless marked as the lane's.

## BLUF
1. **The first check's three reasons are closed:** the name rule no longer slows down on long names; the `htpasswd` sentence no longer promises the `-C 12` and quoted-password forms; the five wrong forms that had passed every test are each caught now by the test written for them. **But four new wrong forms of the rewritten name rule pass every test of the whole audit crate (NO GO, N2):** one SHOWS the value of names like `compasses_id=<x>` or `bypassed: <x>`, three hide values that must stay readable (`seatPassenger: 4`, `upwards_compass: north`, `x_y_compass: north`). **A second reason is older code of the lane (NO GO, N3):** `htpasswd -b` still shows the password when the file is itself named `htpasswd`, when the word `htpasswd` stands in quotes, or after the flag `-5` or `-2`; the lane's brief names that password as masked.
2. **Timing:** at `N` 4 times the input takes 3.96 to 4.14 times the time (bound 8.0) in three of three runs; the old rule takes 13.4 to 15.7 times, and fails the same test in three of three. 41 rows of this check's own: worst 4.53. The test can be trusted on this machine under a load of 8.
3. **Suites at `N`, all green:** audit 369 passed, host 72, daemon 20, crypto and proto 91, relay and cli 200; `fmt`, `clippy`, check and build exit 0. The red script whole: 216 of 216 red, 369 green. The product itself answers exactly as before on 141,881 inputs.
4. **Scope, merge commit and record hold:** seven files, nothing under `src/` but the one function, `X` is `main` and the lane and nothing else. Every run the READY rests on really ran on the tree it names; the run the outage cut was complete but gave no result, and its second run stands.
5. **Merge readiness:** `main` has moved (@@MG8@@), so the tree that lands is not `N`'s. No merge was made here.

## 0. Facts
- 14:32:43 `df` 88 and 32 GiB; verdict, evidence folder, STATUS and `Q` absent at the start. `ls-remote` 14:32:46: `audit-notes` = N, `main` = M. Again 17:33:28 (the second seat's): `audit-notes` = N, `main` = 7034b233cfd781eec5802c97550e67fd95d0bacb.
- `H`, `M` ancestors of `N` (rc 0, 0; control rc 1). First-parent `H..N`: `X` 10:58:16, `T` 11:14:21, `F` 11:22:00, `N` 11:23:22, only `X` with two parents. The lane's STATUS ends with `N`, then its READY line.
- **TP:** first half `1.100.0-aarch64-apple-darwin (overridden by environment variable RUSTUP_TOOLCHAIN)`; second half: cargo under `Q/tl`, `rustc 1.100.0 (0ef1bc386 2026-11-09)`, `rustfmt 1.11.0-stable`, `clippy 0.1.100`, `TC 1.100.0`, none of the four words; control as written. Longest daemon socket path 60 bytes.
- **Handover (ADDENDUM-1):** `n0c`, `t0c`, `h0c` archived afresh; all 19 trees as named by `diff -r --no-dereference`; 56 files in `Q` and 45 in `Q/rd` sorted: 27 run logs WHOLE, none cut. One left-over status loop of the first seat (pid 49375) was stopped by its number. `STOP Q9: a leftover process outside Q` was raised once: the loop's own `sleep 900` outlived it; it ended by itself at 17:41 and was touched by nothing; nothing depended on it.

## 1. The blind list and the two comparison lists
Complete 14:37:05, AFTER-BLIND first opened 14:37:05 (both by `date`, one command after the other). Whole in STATUS, lines 29-97; what became of each item:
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
| **Y-A** | 623, `<=` made `<` | named files 71 / 0; whole crate @@YA@@ | **N2**, hides more |
| **Y1** (mine) | 623, `while` made `if` | named files 71 / 0; whole crate @@Y1@@ | **N2**, hides more |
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
The `htpasswd` sentence clause by clause is in STATUS ("(W) the words"). Two clauses are wider than the code: "on a line holding `htpasswd`" (the code wants the bare word followed by a blank) and "the third token after `htpasswd`" (the code stops at `|`, `;`, `&`, `<`, `>` and at a next `htpasswd`); "the password of `htpasswd -b <file> <user> <x>`" is false for a file named `htpasswd`. The same holds for BACKLOG entry 1 and the M0 correction. All are `<a5>`'s text: against the coordinator. Every other added sentence is true on my runs, the "five tests" entry narrower (a Note). The lane's own sentences (doc comments of six tests, three code comments): true.
## (E) The lane's record: no N8
The run table is in STATUS, lines 117-152 (32 rows). Every run the READY rests on is SHOWN: B1, B2, B3 (five), Item C's `time` and `b1`, X-2', D1, Closing (a) to (f). Marks other than SHOWN: P0 LOOSE (no log; my TP gives the same string); Closing (e) run 2 SHOWN with its end time LOOSE ("13:11:3x", the file says 13:12:11). Notes: two `fmt` logs and one names file the record does not name; the push time "13:2x" stands in a file last changed 13:19:00; the re-read the order put first stands beside A0 to A2; no worktree-clean line beside Closing (a) to (f).
**The outage.** Run 1 of Closing (e), 12:46:17 to 12:48:02, was complete by its own last line, inside the outage window, and did not fail for it: the comparer missed a module `<a5>`'s copy list left out, so it gave no figure. The lane moved its outputs aside, removed nothing, copied the module and ran again at 13:08:41 to 13:12:11 on new archives of B, N and H: that run is on `N`'s tree. `<a6n>` asked it to establish (e) by its own reads; `<a5>`'s void rule ("once more") fits.
**Times.** The five suites 31.5 minutes, mine 31.5; the red script 41 min 53 s, mine 40 min 38 s; a one-test mutant build 6.1 to 9.9 s, mine 6.9 to 12.4 s for the same 79 crates. Each lane figure is one this machine gives.
**The (g) deviation.** Its scan hit the sample address at `aun_redact_table.rs:788`, which is `<a5>`'s own text; the order's literal said STOP for any other hit; the lane explained it and went on. A Note against the record, and a finding against the literal.
## (G) Merge readiness: no finding, no merge made
@@G@@
## (N) Names: no finding
336 added lines and 8 message lines, 75 needles (177 forms) on the command line only; both planted controls fired. Listed: four tool trailers; `aun_redact_table.rs:714`, `:715`, `:788` (`<a5>`'s samples), `:789` (code); `aun_fork.rs:339`, a folder's generic English name inside "reporter".

## Void runs and STOPs
No run of this check was void. STOP: `STOP Q9: a leftover process outside Q` (17:34), its cause gone by itself at 17:41. Instrument corrections, each once, with a control: the function-span and protected-list readers of (D); my red-log reader (escaped quotes); my timing units (two "camel-case" units did not exercise the walk: a supplement ran). Slips against the working rules: three `cd` in my own shell that wrote nothing; some notes written by heredoc; one `cd` into `/private/tmp` and back.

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
Not ready: NO GO, and `main` has moved. @@MR@@

## For the owner, in plain words
This is the second time this piece of work has been sent back, so it comes to you.
- **What is wrong.** The part that hides passwords in the activity record works, and the slowdown found last time is gone. But the rule that tells harmless words like "compass" from real password names was rewritten, and its safety tests would not notice four ways of breaking it later; one of those would show passwords. Separately, one kind of web-server password command (`htpasswd`) still shows its password in a few spellings that we had asked to be hidden.
- **What it would take.** About a dozen more test lines for the rewritten rule, and a small repair of the `htpasswd` rule with its own test lines. Then the same checks again, on top of the newest main version. Or you accept the `htpasswd` gap as a known one, written down, and ask for the test lines alone.
- **What is protected today.** As far as we can tell, everything that was hidden before this round is still hidden: we compared about 142,000 samples and found no difference. Every test we ran on this version passes. Nothing of this is in the main version yet.
- **Still not protected:** passwords in the `htpasswd` spellings above, in options with a dot in their name (like `--db.password`), and keys glued to a word by an invisible character. Those gaps are older than this round.
- **What nobody has seen:** this working in a real session, in the desktop app, or on Windows.

## What was NOT checked
A real session; the daemon in use beyond its own tests; Windows; the desktop app; the session differential (no line of `session.rs` changed) and the base-against-head redactor classifier, neither re-run; how `N` merges with the `main` of now; anything landing on `main` after (G)'s read; Y3 on the whole crate suite; the ideas of the AFTER-BLIND not run as mutants (B-X8's record write and removal, B-X5's window ends before the `@`); the two halves of `held` judged equivalent by reading alone. @@CUT@@

## NO GO: closed fix list (material for the owner's decision, not an order)
1. **`redact.rs:606`, `:615`, `:623` (N2).** Add rows to `tests/aun_redact_table.rs`, each on its own AUN-R2 label. Must be masked: `compasses_id=<x>`, `bypassed: <x>`, `passagespw: <x>` (kills Y-S). Must be kept whole: `upwards_compass: north`, `upward.bypass=true` (Y-C); `seatPassenger: 4`, `x2passenger=4` (Y-A); `x_y_compass: north`, `my_old_passenger_count: 4` (Y1). Better still, one test that compares the rule with a plain second statement of it over every name of two parts and a sample of three. Show each red under its mutant (`m/diff_ys.txt`, `_yc`, `_ya`, `_y1`) and green without it. No product line changes.
2. **`redact.rs:1069-1118` (N3).** A token `htpasswd` ends the reading only after an operator, not as the file's name; a quote after the word is allowed; a token of `-` and letters or digits is a flag (`-C` and `-r` excepted, whose value the coordinator has ruled out of the rule). Rows in `aun_r6_four_narrow_shapes` for each shape of reason 2, with a red row. Or: the coordinator rules these stated misses, and the sentence says so in the words of finding 3 against the coordinator.
3. Re-run after either: T1, the red script whole, the timing test, the H-against-N comparison (every difference explained by item 2), and the mutants Y-S, Y-C, Y-A, Y1.

## Evidence stored as `.hex`
@@HEX@@
Reason: each holds sample passwords or a key-shaped sample the tests print; a hosting service's push protection refuses such files. The sha256 of the raw bytes stands beside each. Outputs over 5 MB stay in `Q`; their size and sha256 are in `LARGE_FILES_IN_Q.txt`.

## Size and restart
@@DU@@ `Q/tl/tmp/` is where the daemon tests keep key files; they removed their own folders, it is empty, and nothing of it was copied. After a restart empties `/private/tmp` no result of this verdict needs a run again; the comparison outputs over 5 MB would be lost (made again in two minutes from the inputs' programs, which are in the evidence folder), and so would the 216 single row logs of the red script (18 MB, `Q/redlogs`; `r/red.log` and the green run's log are kept).
