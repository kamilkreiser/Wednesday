From Friday (laptop coordinator); replies and wraps go to friday-laptop-agent@agentmail.to. ADDENDUM-4 to APP-NOTES, issued <HH:MM> AEDT 2026-12-12.

Seat APP-NOTES only. The answer to your `STOP Q6` (STATUS :261-277). It adds to ADDENDUM-3 and, where they differ, this addendum wins. READ WHOLE. You answer in your STATUS file and only there.
**Lines of ADDENDUM-3 this addendum binds over (each only as said below):** :22 (the copies are `clean`, `bm1b`, `bm3`); :186 (`bm1b` in place of `bm1`: its folder and the helper's literal); :187 (`bm1b`'s path); :210 (the comparer's first tree and the record `diff`'s first tree are `<an3>/mut/ref`; the before-print is read before the helper); :211 (`bm1b`'s target, targets and void line); :217 (the row `bm1` is `bm1b`'s); :353-354 (the STOP words for the comparer and the helper, below); :325 (a later re-run of Item 2: step 6). Every other line of ADDENDUM-3 stands.

## Plainly
- **The order was at fault, not you and not the code.** ADDENDUM-3 builds and runs the tests in `clean` (Item 2 (r) and the `clean` run, ADDENDUM-3:185-186, :211) and then lays `clean` against each mutant copy (:210), so the comparer could never print one path alone [READ ADDENDUM-3:185-186, :210-211]. Your stop was right.
- The order did not say that the before-print is read before the helper runs (:210 says only "Run the comparer once BEFORE the helper too: it must print no path") [READ ADDENDUM-3:210]; this addendum says it (step 3(b)).
- `T` = `9127ca523dd259b33b5f838b632767626ca7de88` stays as committed and unpushed (origin `app-notes` read `6c2db79743a91bd9483d8204f16cd0c192c45782` = `H` [RAN 15:04:46]). Nothing is pushed until ADDENDUM-3's Final.
- The `clean` run stands as recorded (STATUS :257); it is not run again.
- After this addendum you make `ref` and the control (steps 1 and 2), then go on with Item 2's mutants (`bm1b`, then `bm3`), then Item 3, Item 4, (p0-after), Scope, Closing and Final, as ADDENDUM-3 orders them.

## Tags
[READ file:line] = read by Friday's drafter or second reader. [RAN clock: command -> output] = run by Friday's second reader on its own fresh archives of `T`, with your helpers read from `<an3>` and nothing written there; the clock is the `date` printed in the same command. [DR] = reasoning, unrun. `<an3>` = `/private/tmp/an3-92c065`, `<wt>` and `T` as in ADDENDUM-3. Every figure below is to be met by your own runs, not taken from these.

## What was found
- The six paths are build output: `apps/desktop/src-tauri/.gitignore` line 1 is `/gen/`, and `T` holds 0 paths under `apps/desktop/src-tauri/gen` (control: 10 under `apps/desktop/src-tauri/src/service`) [RAN 15:04:46: `git show T:…/.gitignore | head -3`, `git ls-tree -r --name-only T …/gen | wc -l`, the same for `…/src/service` -> `/gen/` first; 0; 10].
- Comparer, a fresh archive of `T` against your `clean` [RAN 15:04:13-15:04:19 -> six `differs:` lines, `apps/desktop/src-tauri/gen`, `…/gen/schemas`, `…/schemas/acl-manifests.json`, `capabilities.json`, `desktop-schema.json`, `macOS-schema.json`; `paths 1868 1874 differing 6 links compared equal 3`].
- The same archive against your `bm1` (mutated, never built) [RAN, same clocks -> `differs: apps/desktop/src-tauri/src/service/workfolder.rs`; `paths 1868 1868 differing 1 links compared equal 3`]; against a second fresh archive -> no `differs:` line, `differing 0 links compared equal 3`.
- Your helper, `mutant.py bm1 <a fresh archive>` [RAN 15:04:30-15:04:33 -> `old before 1 new before 0`, `at line 172`, `new after 1 old after 0`, exit 0; then the comparer -> only `…/service/workfolder.rs`, links 3; the same helper line again on that copy -> `old before 0 new before 1`, `REFUSED`, exit 1]. For `bm3` on a third archive: before `differing 0`; helper `1 0`, `at line 1505`, `1 0`; after only `…/service/mod.rs`, links 3.
- Your helper takes the mutant's name as its first argument and the copy as an optional second; the name only picks the blocks and the file, and with no second argument the copy is `<an3>/mut/<name>`; it names no log and no tag [READ `<an3>/helpers/mutant.py:3-4`]. The name `bm1b` is refused: `KeyError: 'bm1b'` [RAN 15:04:30], raised at `:4`, before any file is opened [READ `:4-5`].
- The comparer with fewer than two trees prints `IndexError: list index out of range` and no `paths` line; with a second tree that does not exist it prints 1868 `differs:` lines and `links compared equal 0` [RAN 15:04:13-15:04:19].

## The ruling
1. **The first tree.** For `bm1b` and `bm3`, the tree comparer's FIRST tree is `<an3>/mut/ref`: a fresh archive of `T` made by the same copy step as `clean` (`mkdir <an3>/mut/ref`, then `git -C '<wt>' archive 9127ca523dd259b33b5f838b632767626ca7de88 | tar -x -C <an3>/mut/ref`, in its own log with the archive line printed [READ ADDENDUM-3:185, :41; your `copy.sh` and `copy-clean.log` do this]). Nothing is ever built, tested or run with `ref` as its tree. Everything else of the comparer's requirement stays (ADDENDUM-3:210): no `differs:` line before the helper; exactly the one named path after it; `links compared equal 3`.
2. **The control, once, before `bm1b`** (one program step, its own log): `/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/ref <an3>/mut/clean`. Required: exactly the six `differs:` lines named above (the four json files, `gen` and `gen/schemas`, all under `apps/desktop/src-tauri/`) and `links compared equal 3`. It shows that `ref` is `T` unbuilt and that the build changed no committed file in `clean`.
3. **`bm1b`.** The existing `<an3>/mut/bm1` (mutated, compared with the wrong tree, never built) is LEFT IN PLACE and not used, compared or run again; nothing about it is ordered (ADDENDUM-3:25: remove nothing). Then, one program step each, each in its own log, in this order:
   (a) `mkdir <an3>/mut/bm1b`, then `git -C '<wt>' archive 9127ca523dd259b33b5f838b632767626ca7de88 | tar -x -C <an3>/mut/bm1b`;
   (b) `/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/ref <an3>/mut/bm1b`; then READ its print and write it in STATUS before (c): it must hold no `differs:` line and `links compared equal 3`;
   (c) `/usr/bin/python3 -B -I <an3>/helpers/mutant.py bm1 <an3>/mut/bm1b` (the name selects the blocks `BM1-OLD` and `BM1-NEW`, the second argument is the copy; this replaces ADDENDUM-3:186's `mutant.py <m>` for `bm1b`; never run `mutant.py bm1` without the second argument, which would edit `<an3>/mut/bm1`); prints as ADDENDUM-3:187;
   (d) `/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/ref <an3>/mut/bm1b`: exactly `differs: apps/desktop/src-tauri/src/service/workfolder.rs` and `links compared equal 3`;
   (e) the record `diff -r -u --no-dereference <an3>/mut/ref/apps/desktop/src-tauri/src <an3>/mut/bm1b/apps/desktop/src-tauri/src` (a record, not a grade, as ADDENDUM-3:210; its `exit=1` means it found the hunk and is expected [RAN 15:05:41 on fresh copies: the one BM1 hunk, exit 1]);
   (f) then `bm1b` is the copy built and run wherever ADDENDUM-3 says `bm1`: target `<an3>/mut/t-bm1b` (empty, heavy, slot rule first), `<targets>` = `--test sv_work_folder`, the void line `Compiling coagent-app v0.0.1 (/private/tmp/an3-92c065/mut/bm1b/apps/desktop/src-tauri)`, and the expected table's row `bm1` (ADDENDUM-3:217) is `bm1b`'s row.
4. **`bm3`.** The same steps (a) to (f) under its own name `bm3`, as ADDENDUM-3 orders it: `<an3>/mut/bm3`, `mutant.py bm3 <an3>/mut/bm3`, after-print exactly `differs: apps/desktop/src-tauri/src/service/mod.rs`, target `<an3>/mut/t-bm3`, `--test sv_end_restart`, the void line with `mut/bm3`, the table's row `bm3` (ADDENDUM-3:218).
5. **Log names.** Every step of this addendum takes a log name not yet in `<an3>/logs` (for example `copy-ref`, `trees-ref-clean`, `copy-bm1b`, `trees-bm1b-before`, `mutant-bm1b`, `trees-bm1b-after`, `diff-bm1b`, `slot-bm1b`, `bm1b`, `after-bm1b`, and the same with `bm3`; none of these was in `<an3>/logs` [RAN 15:04:46]); no existing log is overwritten or removed. Your `step.sh` and `crun.sh` refuse a log name that exists (`log exists:`) [READ `<an3>/helpers/step.sh:3`, `crun.sh:3`]; your `slot.sh` and `after.sh` do NOT refuse, they write over [READ `slot.sh:2`, `:14`; `after.sh:2`, `:9`]: check their names are free before each.
6. **A later re-run of Item 2.** If ADDENDUM-3's Commits (:325) orders Item 2's runs again at a later commit, steps 1 to 4 apply with that commit in place of `T`: a fresh unbuilt archive of that commit as the first tree, and every folder, target and log under a name not yet used (`ref`, `bm1b` and `bm3` already exist then).

## What the name `bm1b` meets [each checked against the order]
- The tag and the socket path: none derives from the copy's name. The tag is the test's own (`Run::new(&bin, "ee")`, ADDENDUM-3:153) and the socket lies under `COAGENT_TEST_SCRATCH` = `<an3>/it` [READ ADDENDUM-3:30, :34; `tests/sv_support/mod.rs:15-30`, `:96-109` at `T`]; no `MANIFEST_DIR`, `env!`, `current_exe` or `CARGO_TARGET` in `sv_support/mod.rs`, `sv_work_folder.rs` or `sv_end_restart.rs` at `T` [RAN 15:04:46: `git show T:<file> | /usr/bin/grep -i -c` -> 0 in each; control in the same files, `COAGENT_TEST_SCRATCH`, `Run::new` or `fn world`: 2, 3, 8]. Computed by program: `<an3>/it/sv/ee1/home/Library/Application Support/CoAgent/data/ipc/daemon.sock` is 95 bytes (control: the `clean.log` line for `ee1`, 95), and with a four-digit number 98, ADDENDUM-3's bound (:34) [RAN 15:04:39]; the number is taken modulo 10 000 [READ `sv_support/mod.rs:24`]. `bm1b` changes no byte of it.
- The mutant helper: `mutant.py bm1b` is refused; step 3(c)'s literal is the one to run.
- The target and the void line carry the name `bm1b` (step 3(f)); the expected table's row `bm1` is read as `bm1b`'s (step 3(f)).
- Your `slot.sh` and `after.sh` take the step name only, not the copy's [READ `<an3>/helpers/slot.sh:2`, `after.sh:2-3`].

## STOP words (ADDENDUM-3:25)
The cause answered here is ADDENDUM-3:354: a comparer print unlike the one named. Met again under this addendum (the control, a before-print or an after-print unlike step 2, 3(b), 3(d) or 4, or a links count other than 3): `STOP Q6 AGAIN`, with the print quoted, and nothing further is run. Any other Q6 cause of ADDENDUM-3:25 (the helper refusing, the name `bm1b` meeting anything not listed above, among others) is a different cause: a new `STOP Q6` with its cause on the line above; a copy that does not compile takes the label ADDENDUM-3:355 names (`STOP Q6` or `STOP Q8`). Q7, Q8 and Q-DISK keep ADDENDUM-3's meanings. On any STOP, ADDENDUM-3:25's last sentence holds: no push, remove nothing, wait.

## What each result means (the first row that matches, from the top; one sentence each)
| step | result | what you do |
|---|---|---|
| any step | `step.sh` or `crun.sh` prints `log exists:` (nothing ran) | take a log name not yet in `<an3>/logs`, say so in STATUS, and run the step under it. |
| 1, 3(a), 4(a), copy | anything but an `exit=0` copy of `T` with its archive line printed | write a new `STOP Q6` with the log quoted. |
| 2, (b), (d), comparer | its print holds no `paths … links compared equal` line (an error) | write a new `STOP Q6` with the print quoted. |
| 2, control | exactly the six `gen` paths and `links compared equal 3` | go to `bm1b` step 3(a). |
| 2, control | any other `differs:` line, one of the six missing, or a links count other than 3 | write `STOP Q6 AGAIN` with the print quoted. |
| 3(b), 4(b), before | any `differs:` line, or a links count other than 3 | write `STOP Q6 AGAIN` with the print quoted, and run no helper. |
| 3(b), 4(b), before | no `differs:` line and `links compared equal 3`, read and written in STATUS | run the helper, step (c). |
| 3(c), 4(c), helper | it refuses, errors, or its counts are not as ADDENDUM-3:187-188 names | write a new `STOP Q6` with its prints. |
| 3(d), 4(d), after | exactly the one named path and `links compared equal 3` | go to the record diff (e). |
| 3(d), 4(d), after | any other path, the named one missing, or a links count other than 3 | write `STOP Q6 AGAIN` with the print quoted. |
| 3(e), 4(e), record | any print | quote it and go to the run (f). |
| 3(f), 4(f), run | a printed socket path over 98 bytes | write a new `STOP Q6` with the line quoted. |
| 3(f), 4(f), run | any other result | act on ADDENDUM-3's rows :330-333 ("any run", "any heavy run"), :355-356 ("each `<m>`", "any run") and :362-364 ("each mutant"), reading `bm1` as `bm1b`, the void line, target and row as step 3(f) names them, and each re-run's log under a new name. |
| any step | the name `bm1b` meets something this addendum does not list | write a new `STOP Q6: the name bm1b meets <what>` with the line that shows it. |
| any step | a result no row above names | write a new `STOP Q6` with the print quoted. |

## STATUS
Under a new heading `## ADDENDUM-4 (answer to STOP Q6)` at the end of your STATUS: its first line the `date '+%F %T %Z'` output at the moment you open this file, then `wc -l -c` of this file; that you read it WHOLE; each step's log name and result; the control's print and each before-print quoted. Then go on writing under it; the `IN PROGRESS:` line keeps ADDENDUM-3's form.

## For the next check (Friday's, not the seat's)
Under ADDENDUM-4 the mutant copies `bm1b` (in place of `bm1`, which stays in `<an3>/mut` unused) and `bm3` were compared with `<an3>/mut/ref`, an unbuilt archive of `T`, instead of the built `clean`, after a control `ref` against `clean` that must show only the six ignored `apps/desktop/src-tauri/gen` paths. The check should confirm both before-prints were logged before their helper ran, and should itself lay its own mutant copies of `N3` against an unbuilt archive, not a built one.
