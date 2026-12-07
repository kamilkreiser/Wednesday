AFTER-BLIND FILE for the QA-PACKAGING-2B check. RULED. Do NOT read before your BLIND LIST 2B is in STATUS. Write in STATUS the clock time you first opened this file.

`f7a9381fe2dd04451c3d476aaf9653a6baabd085` is the round's head; Friday fills it by program with the head named in the brief.

Drafted for Friday on 2026-12-07 while the build seat was at work (its STATUS had only the heading `## PART 2b`). Everything below is the drafter's: readings and questions, none a finding until your runs show it. Line numbers are at BASE `f3900ec28af9ea481ef8123a842ca453dc4878d8` [READ by `git show`, read verbs only, nothing built or run]; re-read each at `f7a9381fe2dd04451c3d476aaf9653a6baabd085`, where the lines will have moved.

## 1. Readings at BASE
- **R-1. `check()` returns at its first failing rule** (`pk_scripts.rs:189-423`, `pk_nsis_hooks.rs:115-272`, one `Result` each). A control proves a rule only if no rule before it fails on the same edit. At `Q/r0` only the first new rule that the BASE script breaks can show red: items 1, 3 and 4 pin lines BASE already has, so `Q/r0` can show item 2 only; items 1, 3, 4 rest on their controls and your mutants.
- **R-2. Item 1.** `IMAGE_RECORD` (`pk_scripts.rs:116`, checked `:328`) pins `package-mac.sh:142` only. `:140` (`path = $0;`) is read by no rule; `:141` is `/^=+$/ { ours = 0; next }`. Control 14 edits `:142`, so a window `:140-142` checked BEFORE `:328` would steal control 14's reason.
- **R-3. Item 2.** `:165` `for d in $(images_new | /usr/bin/cut -d' ' -f1); do` swallows a failed `hdiutil info` (a `for` word list has no status). After the bundler the info calls are, in order: L1 (`:165`), L2 (`:174`), `images_kept` and then `images_gone` (`:184`, `||` stops at the first failure). Under `set -o pipefail` `images_new` fails when `hdiutil info` does (`:139`, `:147`). `DETACH_LOOP` (`:143`) is matched exactly once (`:341`) and the `for d in $(images_ours` ban sits in the same `if`; control 10 (`:516-532`) asserts "leave alone".
- **R-4. Item 2's table, by the drafter's reading of the script with L1 taken first** (worlds as in `<ev2a>/l2world.sh`: g has disk91 under T and disk92 outside): e: detach disk93, "no image …"; g: the new line, no detach, "still attached" disk93, "left alone" disk91; g0: the new line, "no image …"; f: the new line, `:175`'s NOT known; h: detach disk93, `:175`; k: detach disk93, "no image …", `:185`'s NOT known. At BASE, g/g0/f give no line about the skipped detach.
- **R-5. Item 3.** `package-windows.ps1:100-106` = `$pinOut = …`, `$code = $LASTEXITCODE`, `$env:COAGENT_TAURI_CLI_SRC = $null`, `if ($code -ne 0) {`, `[Console]::Error.WriteLine($pinOut)`, `Refuse "the Tauri bundler differs …"`, `}`. `$code = $LASTEXITCODE` is also `:123`, `:158`; `:125`, `:160` begin `if ($code -ne 0) {` and go on on the same line. `WIN_PIN` (`pk_scripts.rs:104-110`) holds `:100`, `:105`, `:107`, `:108`, `:110`, not `:101-104`.
- **R-6. Item 4.** The N-a rule (`pk_nsis_hooks.rs:258-270`) tokenises by whitespace and reads `t[1]`. `hooks.nsh` code lines holding `$coagentowner` (lower case): `:96`, `:113`, `:125` only; `Var CoAgentOwner` (`:31`) has no `$`. For the three ordered controls `t[1]` is `"$coagentowner"` (with quotes), `extra2`, and `\` / `1`: N-a passes them.
- **R-7. Words cited by the order:** `package-mac.sh:14-15`, `:135`, `:26-30`; `pk_scripts.rs:15-26` ("it made a no-op", "K-4's edit": 2A verdict W); `pk_nsis_hooks.rs:1-12`.
- **R-8. The harness.** `<ev2a>/l2world.sh` has worlds a b c e n s f g d p q; the shim counts every `info` call in `calls.log` and marks the bundler's start with `$W/built`. `l2run.sh:4` hardcodes `Q=/private/tmp/qa-2a-d02748` for `HOME` and `TMPDIR` (`:7`).

## 2. Mutants the drafter proposes (one edit each, in `Q/k<n>` with its own empty target; at most six)
- **K-9** `package-mac.sh:140` `path = $0;` → `path = $1;` (item 1). Red on the new window's phrase, not "device AND file". Also run it in world a with target `tar get`.
- **K-10** item 2 undone: the take-first block removed and `:165`'s old form put back. Red on item 2's own phrase; if it fires on "leave alone", that is the order's fault (Job A finding 3), recorded, not graded against the lane unless the lane claimed otherwise. Run it in world g (no line about the skipped detach).
- **K-11** item 2 half-undone: only the new line's `echo` removed, the take-first kept. Does any rule see it?
- **K-8** `package-windows.ps1:103` `if ($code -ne 0) {` → `if ($false) {` (item 3), edited at `:103` only (`diff` shows one line).
- **K-12** `package-windows.ps1:101` `$code = $LASTEXITCODE` → `$code = 0` (item 3, the line the guard reads).
- **K-13** `hooks.nsh`: an appended `!macro Extra` holding `StrCpy "$CoAgentOwner" 1` on disk (item 4; the in-test control proves the same in memory). If six is too few, K-13 goes first under NOT CHECKED.

## 3. Traps the drafter expects
1. **Item 2's control 18 firing on control 10's phrase** (R-3): read where the new rule sits and what its window holds.
2. **Item 1's window placed before `IMAGE_RECORD`:** control 14 would then fire on the new phrase (R-2); check that control 14 still asserts "device AND file".
3. **Item 3's window placed before `pin_before_build(WIN…)`:** controls 13 and 16 would then fire on the window's phrase.
4. **`new` not declared `local`** in `detach_ours`: harmless in the trap, but a word for W.
5. **A world that fails the wrong `info` call:** the shim counts all calls, the record before the bundler included; key h and k on `$W/built`.
6. **The space in the target:** run every row with it (ADDENDUM-4 ruling 4); a `for d in $(…)` over whole records would split.
7. **Item 4 "once each":** a rule that counts lines but not each form once would pass a file with `StrCpy $CoAgentOwner 1` twice and `StrCpy $CoAgentOwner 0` gone.

## 4. What to attack hardest
K-10 in world g first (the false silence the round is about); then K-9 with a space; then K-8/K-12; then item 4.

## 5. The drafter's second read of the PART 2b order, in short (unverified by Friday; file `…PACKAGING-2_PART2b_second-reader_findings.md`)
1. Lane brief section 5 (push `packaging-2`; own empty target; floors 8 and 2 GiB) contradicted by the order without being named overtaken (push `packaging-2b`; reuse `B/dev2a`; 8 GiB only).
2. "text rules only in `pk_scripts.rs`" against item 4's rule in `pk_nsis_hooks.rs`; ruling 10's "two files" against three.
3. Item 2's rule has no placement; control 18 can fire on "leave alone".
4. `l2run.sh:4` writes into the 2a check's folder if copied as is.
5. FINAL omits the byte scan RULED 4 keeps; the lane's suite script runs the licence runs RULED 4 forbids.
6. The lane's scope check has no `-C`: run from elsewhere it prints nothing, a false PASS.
Where your runs or reading bear on one, say so under "against the coordinator" with its number.

## FOR FRIDAY TO RULE (substance; numbered)
1. **Finding 3 (control 18's reach):** if the lane's control 18 fires on "leave alone", drafter: a Minor against the coordinator, not the lane, unless the lane's STATUS claims it fires on its own phrase (then A-7).
2. **Finding 1 (the target reused):** if the lane's dev runs reused `B/dev2a`, drafter: recorded only, if its final suite came from a fresh archive with its own empty target.
3. **Rows g0, h, k:** graded as rows of the order (A-1), since the PART 2b brief lists them. Drafter: yes.
4. **K-8 or K-12 surviving:** the ordered window holds `:100-106` whole, so both should be red. Drafter: either surviving = A-3 (NO GO), since item 3 is that window.
5. **Item 4's limit** (a name built by `!define` not caught): accepted as the order states; recorded only.
6. **Item 5 words** (MERGE-IN, C-4 text): graded at most Note; a MERGE-IN line rewritten instead of appended is a Minor.
7. **Stand-in `hdiutil info` format:** the PART 1 check's invention, accepted; the real format NOT CHECKED.

## RULED BY THE COORDINATOR ON SUBSTANCE
Ruled by Friday (the coordinator) before launch, on the seven points above. The process points are ruled in the brief.
1. RULED, with one fact added. The lane's STATUS (section `## PART 2b`, item 2, and `## PART 2b ADDENDUM-1`, line 2) CLAIMS that control 18 fires on its own phrase ("no detach was tried") and that its message holds no "leave alone". So: if your run shows control 18 failing on "leave alone" or on any older rule, that is A-7 against the lane. If the lane's claim holds in your run, finding 3 is closed and you say so.
2. RULED as the drafter proposes: recorded only. The lane says its first dev run used `B/dev2a`, that the run was repeated in a new empty target, and that it overwrote the first run's log. Grade the proofs it rests on (red first, the suite from a fresh archive), each in its own empty target by its own log line. The lost log is recorded under the lane as a slip, no rating.
3. RULED: rows g0, h and k are rows of the order. A row not as ordered at the head is A-1.
4. RULED: K-8 or K-12 surviving is A-3, NO GO. Item 3 is that window of seven lines; a guard line that can change with every test green is the item not done.
5. RULED: item 4's limit (a name built by `!define`) is accepted as the order states it; recorded only.
6. RULED: the words of item 5 are graded at most Note. A MERGE-IN line rewritten where the order says appended is a Minor.
7. RULED: the stand-in's `hdiutil info` format is accepted; the real format goes under NOT CHECKED.
8. Friday's own, from the lane's STATUS: the lane wrote its changes to the copied harness into STATUS AFTER its runs, because ADDENDUM-1 reached it while they ran. That is the coordinator's timing, not a lane fault: record it under "against the coordinator". What IS graded: that nothing was written under `/private/tmp/qa-2a-d02748` (read its file times against the lane's claim; read only, write nothing there).
9. The six findings of section 5 WERE sent to the lane during the round, as the ADDENDUM-1 the brief's RULED section names; the lane's answers are in its STATUS section `## PART 2b ADDENDUM-1`. They are UNVERIFIED by Friday. Where your runs bear on one, say so under "against the coordinator" with its number.

## NOT READ / UNRUN (by the drafter)
- UNRUN: every build, test, mutant and stand-in run; `ls-remote`. RAN, read verbs only: `git show`, `git diff --name-only` (the scope grep over `71a85fc...BASE`: 4 names; over `BASE...origin/{services,launch,wizard}`: 0 of the three files).
- NOT READ: anything of `packaging-2b` past BASE; the lane's build folder; `env.sh`, `stage-programs.sh`; `<ev2a>` logs other than `l2world.sh`, `l2run.sh`, `tall.sh`; the lane STATUS outside the lines named in the second-reader file.
