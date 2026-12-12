From Friday (laptop coordinator); replies and wraps go to friday-laptop-agent@agentmail.to. ADDENDUM-4 to APP-NOTES, issued <HH:MM> AEDT 2026-12-12.

Seat APP-NOTES only. The answer to your `STOP Q6` (STATUS :261-277). It adds to ADDENDUM-3 and, where they differ, this addendum wins. READ WHOLE. You answer in your STATUS file and only there.

## Plainly
- **The order was at fault, not you and not the code.** ADDENDUM-3 builds and runs the tests in `clean` (Item 2 (r) and the `clean` run, ADDENDUM-3:185-186, :211) and then lays `clean` against each mutant copy (:210), so the comparer could never print one path alone [READ ADDENDUM-3:185-186, :210-211]. Your stop was right.
- The order did not say that the before-print is read before the helper runs (:210 says only "Run the comparer once BEFORE the helper too: it must print no path") [READ ADDENDUM-3:210]; this addendum says it (step 3).
- `T` = `9127ca523dd259b33b5f838b632767626ca7de88` stays as committed. Nothing is pushed until ADDENDUM-3's Final.
- The `clean` run stands as recorded (STATUS :257); it is not run again.
- After this addendum you go on with Item 2 from the mutants (`bm1b`, then `bm3`), then Item 3, Item 4, (p0-after), Scope, Closing and Final, as ADDENDUM-3 orders them.

## Tags
[READ file:line] = read by the drafter. [RAN clock: command -> output] = run by the drafter in its own scratch `/private/tmp/a4d-7e31`, with your helpers read from `<an3>` and nothing written there; the clock is the `date` the same command printed. [DR] = reasoning, unrun. `<an3>` = `/private/tmp/an3-92c065`, `<wt>` and `T` as in ADDENDUM-3.

## What the drafter found [all in /private/tmp/a4d-7e31; three fresh archives of `T` there: ref, ref2, ref3]
- The six paths are build output: `apps/desktop/src-tauri/.gitignore` line 1 is `/gen/`, and `T` holds 0 paths under `apps/desktop/src-tauri/gen` (control: 10 under `src/service`) [RAN, the command printed no clock: `git show T:…/.gitignore | head -3`, `git ls-tree -r --name-only T …/gen | wc -l`, the same for `…/src/service` -> `/gen/` first; 0; 10].
- Comparer `ref` against your `clean` [RAN 14:59:21: `trees.py ref <an3>/mut/clean` -> six `differs:` lines, `apps/desktop/src-tauri/gen`, `…/gen/schemas`, `…/schemas/acl-manifests.json`, `capabilities.json`, `desktop-schema.json`, `macOS-schema.json`; `paths 1868 1874 differing 6 links compared equal 3`].
- Comparer `ref` against your `bm1` (mutated, never built) [RAN 14:59:21: -> `differs: apps/desktop/src-tauri/src/service/workfolder.rs`; `paths 1868 1868 differing 1 links compared equal 3`].
- Comparer `ref` against `ref2` [RAN 14:59:21: -> no `differs:` line; `differing 0 links compared equal 3`].
- Your helper with the copy as its second argument [RAN 14:59:32: `mutant.py bm1 /private/tmp/a4d-7e31/ref2` -> `old before 1 new before 0`, `at line 172`, `new after 1 old after 0`; then `trees.py ref ref2` -> `differs: …/service/workfolder.rs`, `differing 1 links compared equal 3`].
- The same for `bm3` [RAN 14:59:37-14:59:39: `trees.py ref ref3` -> `differing 0`; `mutant.py bm3 …/ref3` -> `1 0`, `at line 1505`, `1 0`; `trees.py ref ref3` -> `differs: …/service/mod.rs`, `differing 1 links compared equal 3`].
- Your helper takes the mutant's name as its first argument and the copy as an optional second (`mutant.py:3-4`); the name `bm1b` alone is refused [READ `<an3>/helpers/mutant.py:3-4`; RAN 14:59:32: `mutant.py bm1b` -> `KeyError: 'bm1b'`, nothing written].
So the ruling below can be met: nobody has yet built or tested `bm1b` or `bm3` [DR].

## The ruling
1. **The first tree.** For `bm1b` and `bm3`, the tree comparer's FIRST tree is `<an3>/mut/ref`: a fresh archive of `T` made by the same copy step as `clean` (`mkdir <an3>/mut/ref`, then `git -C '<wt>' archive 9127ca523dd259b33b5f838b632767626ca7de88 | tar -x -C <an3>/mut/ref`, in its own log with the archive line printed [READ ADDENDUM-3:185, :41; your `copy.sh` and `copy-clean.log` do this]). Nothing is ever built, tested or run with `ref` as its tree. Everything else of the comparer's requirement stays (ADDENDUM-3:210): no `differs:` line before the helper; exactly the one named path after it; three links compared equal.
2. **The control, once, before `bm1b`** (one program step, its own log): `/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/ref <an3>/mut/clean`. Required: exactly the six `differs:` lines the drafter's run printed (the four json files, `gen` and `gen/schemas`, all under `apps/desktop/src-tauri/`) and `links compared equal 3`. It shows that `ref` is `T` unbuilt and that the build changed no committed file in `clean` [RAN 14:59:21, above].
3. **`bm1b`.** The existing `<an3>/mut/bm1` (mutated, compared with the wrong tree, never built) is LEFT IN PLACE and not used again (ADDENDUM-3:25: remove nothing). Then, one program step each, each in its own log, in this order:
   (a) `mkdir <an3>/mut/bm1b`, then `git -C '<wt>' archive 9127ca523dd259b33b5f838b632767626ca7de88 | tar -x -C <an3>/mut/bm1b`;
   (b) `/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/ref <an3>/mut/bm1b`; then READ its print and write it in STATUS before (c): it must hold no `differs:` line and `links compared equal 3`;
   (c) `/usr/bin/python3 -B -I <an3>/helpers/mutant.py bm1 <an3>/mut/bm1b` (the name selects the blocks `BM1-OLD` and `BM1-NEW`, the second argument is the copy; this replaces ADDENDUM-3:186's `mutant.py <m>` for `bm1b`); prints as ADDENDUM-3:187;
   (d) `/usr/bin/python3 -B -I <an3>/helpers/trees.py <an3>/mut/ref <an3>/mut/bm1b`: exactly `differs: apps/desktop/src-tauri/src/service/workfolder.rs` and `links compared equal 3`;
   (e) the record `diff -r -u --no-dereference <an3>/mut/ref/apps/desktop/src-tauri/src <an3>/mut/bm1b/apps/desktop/src-tauri/src` (a record, not a grade, as ADDENDUM-3:210);
   (f) then `bm1b` is the copy built and run wherever ADDENDUM-3 says `bm1`: target `<an3>/mut/t-bm1b` (empty, heavy, slot rule first), `<targets>` = `--test sv_work_folder`, the void line `Compiling coagent-app v0.0.1 (/private/tmp/an3-92c065/mut/bm1b/apps/desktop/src-tauri)`, and the expected table's row `bm1` (ADDENDUM-3:217) is `bm1b`'s row.
4. **`bm3`.** The same steps (a) to (f) under its own name `bm3`, as ADDENDUM-3 orders it: `<an3>/mut/bm3`, `mutant.py bm3 <an3>/mut/bm3`, after-print exactly `differs: apps/desktop/src-tauri/src/service/mod.rs`, target `<an3>/mut/t-bm3`, `--test sv_end_restart`, the table's row `bm3` (ADDENDUM-3:218).
5. **Log names.** Every step of this addendum takes a log name not yet in `<an3>/logs` (for example `copy-ref`, `trees-ref-clean`, `copy-bm1b`, `trees-bm1b-before`, `mutant-bm1b`, `trees-bm1b-after`, `diff-bm1b`, `slot-bm1b`, `bm1b`, `after-bm1b`); no existing log is overwritten or removed [READ `<an3>/helpers/step.sh:3` and `crun.sh:3`: each refuses a log name that exists].

## What the name `bm1b` meets [each checked against the order]
- The tag and the socket path: none derives from the copy's name. The tag is the test's own (`Run::new(&bin, "ee")`, ADDENDUM-3:153) and the socket lies under `COAGENT_TEST_SCRATCH` = `<an3>/it` [READ ADDENDUM-3:30, :34; `sv_support/mod.rs:15-17` at `T`]; no `CARGO_MANIFEST_DIR` or `env!(` in `sv_support/mod.rs`, `sv_work_folder.rs` or `sv_end_restart.rs` at `T` [RAN, no clock printed: `git show T:<file> | /usr/bin/grep -i -e MANIFEST_DIR -e 'env!'` -> no line in `sv_support` (control in the same grep: `fn new` at :96 and :369), count 0 in each test file (control in the same file: `Run::new` or `fn world` 3 and 8)]. The `clean` run's longest socket path was 95 bytes [READ STATUS:257; `clean.log:313-344`, copied, not re-made], under ADDENDUM-3's 98 (:34); `bm1b` changes no byte of it [DR].
- The mutant helper: `mutant.py bm1b` is refused; step 3(c)'s literal is the one to run [RAN 14:59:32, above].
- The target and the void line carry the name `bm1b` (step 3(f)); the expected table's row is read as `bm1` (step 3(f)).
- Your `slot.sh` and `after.sh` take the step name only, not the copy's [READ `<an3>/helpers/after.sh:2-3`].

## STOP words (ADDENDUM-3:25)
The cause answered here is ADDENDUM-3:354: a comparer print unlike the one named. Met again under this addendum (the control, a before-print or an after-print unlike step 2, 3(b), 3(d) or 4, or fewer than three links): `STOP Q6 AGAIN`, with the print quoted, and nothing further is run. Any other Q6 cause of ADDENDUM-3:25 (the helper refusing, a copy that does not compile, the name `bm1b` meeting anything not listed above, among others) is a different cause: a new `STOP Q6` with its cause on the line above. Q7, Q8 and Q-DISK keep ADDENDUM-3's meanings.

## What each result means (the first row that matches, from the top; one sentence each)
| step | result | what you do |
|---|---|---|
| 2, control | exactly the six `gen` paths and `links compared equal 3` | go to `bm1b` step 3(a). |
| 2, control | any other `differs:` line, one of the six missing, or fewer than three links | write `STOP Q6 AGAIN` with the print quoted. |
| 3(b), 4(b), before | any `differs:` line | write `STOP Q6 AGAIN` with the print quoted, and run no helper. |
| 3(b), 4(b), before | fewer than three links compared equal | write `STOP Q6 AGAIN` with the print quoted, and run no helper. |
| 3(b), 4(b), before | no `differs:` line and three links, read and written in STATUS | run the helper, step (c). |
| 3(c), 4(c), helper | it refuses, or its counts are not as ADDENDUM-3:187-188 names | write a new `STOP Q6` with its prints. |
| 3(d), 4(d), after | exactly the one named path and three links | go to the record diff (e) and then the run (f). |
| 3(d), 4(d), after | any other path, the named one missing, or fewer than three links | write `STOP Q6 AGAIN` with the print quoted. |
| any step | the name `bm1b` meets something this addendum does not list | write a new `STOP Q6: the name bm1b meets <what>` with the line that shows it. |
| 3(f), 4(f), run | any result | act on ADDENDUM-3's rows for "Item 2, each `<m>`", "each mutant" and "any run" (:355-364), reading `bm1` as `bm1b`. |

## STATUS
Under a new heading `## ADDENDUM-4 (answer to STOP Q6)` at the end of your STATUS: its first line the `date '+%F %T %Z'` output at the moment you open this file, then `wc -l -c` of this file; that you read it WHOLE; each step's log name and result; the control's print and each before-print quoted. Then go on writing under it; the `IN PROGRESS:` line keeps ADDENDUM-3's form.

## For the next check (Friday's, not the seat's)
Under ADDENDUM-4 the mutant copies `bm1b` (in place of `bm1`, which stays in `<an3>/mut` unused) and `bm3` were compared with `<an3>/mut/ref`, an unbuilt archive of `T`, instead of the built `clean`, after a control `ref` against `clean` that must show only the six ignored `apps/desktop/src-tauri/gen` paths. The check should confirm both before-prints were logged before their helper ran, and should itself lay its own mutant copies of `N3` against an unbuilt archive, not a built one.
