# Second reader: APP-NOTES ADDENDUM-4 (answer to STOP Q6)

FINAL: `2026-12-12_coagent_APP-NOTES_ADDENDUM-4_answer-Q6_FINAL.md`, 70 lines, 13 728 bytes (`wc -l -c`, 15:06:53). `<HH:MM>` count 1, bare `HH:MM` count 1 (Python `str.count`; control: the DRAFT counts 1 and 1). `a4d-7e31` count 0 in the FINAL (control: 3 in the DRAFT). Line 1 is from Friday (laptop coordinator), replies and wraps to friday-laptop-agent@agentmail.to.
Scratch: `/private/tmp/a4r-5c1e` (`ls /private/tmp | grep -i -c '^a4r-'` printed 0 at 15:04:00; control `'^an3-'` 1). Three fresh archives of `T` there (`mut/ref`, `mut/bm1b`, `mut/bm3`). Nothing written in `<an3>`, the drafter's scratch, or under `!CODING`. No cargo, build or test.

## Friday's answers
- **Q-A: applied.** FINAL:27 ("LEFT IN PLACE and not used, compared or run again; nothing about it is ordered"); FINAL:30 adds that `mutant.py bm1` must never be run without its second argument, since that form edits `<an3>/mut/bm1` [READ `mutant.py:3`].
- **Q-B: applied, but the row had to change** (Blocker 1). I checked the rows. With `bm1b` in place of `bm1`, ADDENDUM-3:330-333, :355-356 and :362-364 read correctly: the void line is step 3(f)'s; `STOP Q7: <m> not killed` reads `bm1b`; :363 says "same copy and target", which gives `bm1b` and `t-bm1b`, and its re-run log takes a new name (rule 5); :364 says "next `<m>`", and after `bm1b` that is `bm3`; `<L_w>` = 106 (STATUS:254). Rows :353-354 are replaced by the addendum's own rows. Rows :357-361 are `clean` rows that can no longer be reached. The DRAFT pointed at ":355-364", which took in :357-361 and left out :330-333. No row needed restating.
- **Q-C: applied.** The drafter's scratch is no longer named (DRAFT:13, :15, :20 → FINAL:14-22). The findings now rest on my own runs, and FINAL:14 says the seat meets every figure by its own runs.

## Blockers
1. **The run's results had no sentence.** DRAFT:59 sent "3(f), any result" to ADDENDUM-3 :355-364 only. That left a void run (:330), a disk below its floor (:331), a load at 8.00 or above (:332) and a changed settings checksum (:333) without a sentence, and it pointed at five `clean` rows that cannot apply. Old: `act on ADDENDUM-3's rows for "Item 2, each <m>", "each mutant" and "any run" (:355-364), reading bm1 as bm1b.` → New (FINAL:62): `act on ADDENDUM-3's rows :330-333 ("any run", "any heavy run"), :355-356 ("each <m>", "any run") and :362-364 ("each mutant"), reading bm1 as bm1b, the void line, target and row as step 3(f) names them, and each re-run's log under a new name.`
2. **The DRAFT changed ADDENDUM-3 lines without naming them as amended.** It changed :22, :187, :210 (the first tree, and the record diff's first tree), :211, :217 and :353-354 (ADDENDUM-3 says `STOP Q6`; the DRAFT says `STOP Q6 AGAIN`). It named only :186. New FINAL:4 lists every line it binds over, plus :325 (step 6).
3. **Reachable results with no row** (DRAFT:47-59). These were: a log name already used (`log exists:` from `step.sh:3` / `crun.sh:3`); a failed copy; a comparer error with no `paths` line (RAN: `IndexError` with fewer than two trees); a links count above 3 (the DRAFT said "fewer than three"); the record diff's `exit=1` (RAN 15:05:41: exit 1 on a found hunk); a socket path over 98 bytes; and any other unnamed print. New rows are FINAL:50, :51, :52, :60, :61 and :64. FINAL:54, :55 and :59 now read "a links count other than 3".

## Majors
1. **A later re-run of Item 2 (ADDENDUM-3:325).** After a layout commit or a narrowing in Closing (a), ADDENDUM-3 re-runs Item 2 "reading `T` as it". The DRAFT fixed `ref` to an archive of `T`. With that, a mutant of the new commit would differ from `ref` in the test file, so a false `STOP Q6 AGAIN` would fire. The folders `ref`, `bm1b` and `bm3` would also already exist, so `mkdir` fails. New FINAL:36 (step 6): steps 1-4 with that commit in place of `T`, under unused names.
2. **Wrong STOP label for a failed compile.** DRAFT:45 said "a copy that does not compile" is a new `STOP Q6`. ADDENDUM-3:355 says Q6 or Q8. New FINAL:45: `a copy that does not compile takes the label ADDENDUM-3:355 names (STOP Q6 or STOP Q8)`. I also added ADDENDUM-3:25's last sentence (no push, remove nothing, wait).
3. **Log refusal overstated.** DRAFT:36 said the helpers refuse an existing log name. Only `step.sh` and `crun.sh` do. `slot.sh` and `after.sh` write over (`slot.sh:2`, `:14`; `after.sh:2`, `:9`, `> "$L"`). New FINAL:35 says so and orders a check that the name is free. All 18 example names were free [RAN 15:04:46].
4. **Q-C** (see above): the DRAFT named the drafter's scratch, and its clocks came from runs the seat cannot see.

## Minors
1. DRAFT:41 had the row backwards: "the expected table's row is read as `bm1`". FINAL:41 now reads "the expected table's row `bm1` is read as `bm1b`'s".
2. DRAFT:10 sent the seat on "from the mutants" and skipped `ref` and the control. FINAL:11 adds "you make `ref` and the control (steps 1 and 2), then …".
3. DRAFT:39: the socket "changes no byte" was [DR]. FINAL:39 computes it by program: 95 bytes for `ee1` (control: `clean.log` line, 95), 98 bytes with four digits; the number is taken modulo 10 000 (`sv_support/mod.rs:24`). The grep was widened to include `current_exe` and `CARGO_TARGET`, with controls.
4. DRAFT:42 cited `after.sh` only; FINAL:42 adds `slot.sh:2`.
5. DRAFT:33 did not say the diff's exit 1 is expected; FINAL:32 does.
6. DRAFT:8 did not show `T` is unpushed; FINAL:9 adds the ls-remote read (origin `app-notes` = `H`).
7. DRAFT:35 had no void line for `bm3`; FINAL:34 adds "the void line with `mut/bm3`".
8. DRAFT:22 cited `mutant.py:3-4` for the argument handling. FINAL:21 adds that the name picks only the blocks and the file, names no log or tag, and that the `KeyError` comes before any file is opened (`:4-5`).

## What I ran (all on my copies; clocks from `date` in the same command)
- 15:04:07: three archives of `T` (`git -C <wt> archive 9127ca5… | tar -x`), 14 top entries.
- 15:04:13-19, `trees.py` with no path → `IndexError: list index out of range`. With one path → the same. `ref clean` → 6 `differs:` (gen, gen/schemas, 4 json), `paths 1868 1874 differing 6 links compared equal 3`. `ref <an3>/mut/bm1` → only `…/service/workfolder.rs`, `differing 1`, links 3. `ref bm1b` (fresh) → `differing 0`, links 3. With a missing second tree → `paths 1868 0 differing 1868 links compared equal 0`.
- 15:04:30-33, `mutant.py bm1b <copy>` → `KeyError: 'bm1b'`. `mutant.py bm1 <my bm1b>` → `old before 1 new before 0` / `at line 172` / `new after 1 old after 0`, exit 0; the after-compare shows only workfolder.rs, links 3. The same again → `old before 0 new before 1` / `REFUSED`, exit 1. For `bm3`: before 0; helper 1 0 / 1505 / 1 0; after only `…/service/mod.rs`, links 3.
- 15:04:39: socket lengths by Python: scratch 26; `ee1` 95; `ee9999` 98; control `clean.log` `ee1` line 95. The void lines for bm1b and bm3 were printed.
- 15:04:46: in each of the three test files at `T`, the grep for `MANIFEST_DIR|env!|current_exe|CARGO_TARGET` printed 0 (controls 2, 3, 8). `.gitignore` line 1 is `/gen/`. Paths at `T` under `gen`: 0 (control `src/service`: 10). `ls-remote origin app-notes` → `6c2db797…` = `H`; `rev-parse HEAD` → `T`. The 18 log names and `mut/ref|bm1b|t-bm1b|bm3|t-bm3` were free; `copy-clean`, `mut/bm1` and `mut/clean` exist.
- 15:05:41: the record diff for bm1b → the one BM1 hunk, exit 1; for bm3 → the mod.rs hunk.

## Where build output could bite again (check 4)
- **`bm3` after `bm1b` is built:** safe. It is compared with `ref`, which no step builds (FINAL:25).
- **Item 3, Item 4 and the record rules in `<wt>`:** safe. `<wt>/apps/desktop/src-tauri/gen` exists (dated 11:39, before A1) and is ignored. A1's porcelain was empty with it there (STATUS:249), so the porcelain check does not see it.
- **(p0-after), Scope and Closing (b):** safe. All three read through `git show`, `git diff` and `rev-parse` (ADDENDUM-3:310, :313-316, :320).
- **Closing (a):** safe. It archives `N3` by `git archive` (no `gen`), then builds; no step compares that tree (:319).
- **Closing (c):** safe. It scans the 7 Scope paths only (:321).
- **Final:** safe. It pushes commits only.
- **The one remaining bite was the re-run at a later commit** (Major 1), now repaired.

## Outcome list (every result from reading the addendum to the end of Item 2; one FINAL row each, first match from the top)
| Result | FINAL row |
|---|---|
| Log name exists | :50 |
| A copy fails | :51 |
| A comparer error (no `paths` line) | :52 |
| Control as named | :53 |
| Control unlike (extra or missing path, links other than 3) | :54 → `STOP Q6 AGAIN` |
| Before-compare with a `differs:` line or links other than 3 | :55 → `STOP Q6 AGAIN` |
| Before-compare clean, read and logged | :56 |
| Helper refuses (`REFUSED` exit 1, `KeyError`, assertion), or counts unlike | :57 → new `STOP Q6` |
| After-compare as named | :58 |
| After-compare with another path, the path missing, or links other than 3 | :59 → `STOP Q6 AGAIN` |
| Record diff, any print | :60 |
| Socket path over 98 bytes | :61 → new `STOP Q6` |
| Run: void, disk, load, settings | :62 → ADDENDUM-3 :330-333 |
| Run: no compile | :62 → :355 (Q6 or Q8) |
| Run: a pid left | :62 → :356 |
| Run: mutant not killed, another line, or as named | :62 → :362-364 |
| The name meets something unlisted | :63 |
| Anything else | :64 |

The same cause again is `STOP Q6 AGAIN` (FINAL:45). A new cause is a new `STOP Q6` with its cause (FINAL:45).

## UNREAD
- The drafter's scratch `/private/tmp/a4d-7e31` was not opened, and nothing in the FINAL rests on it.
- The seat's brief, ADDENDUM-1, ADDENDUM-2 and the verdict were not read.
- `heavy_runs.sh`, `sums.sh` and `st.py` were not read.
- `clean.log` was read by grep only (lines 203, 299, 313-344, 377).
- [DR, unrun]: that a `bm1b` build writes nothing outside its own tree and target, and that its panic location carries no copy name. No build was run.

## Questions for Friday (my recommended answer is already applied)
- **Q-D.** Step 6 (FINAL:36), a re-run of Item 2 at a later commit, uses a fresh unbuilt archive of that commit and unused names. Recommend: keep.
- **Q-E.** A socket path over 98 bytes is a new `STOP Q6` (FINAL:61). ADDENDUM-3 has no row for it, and it cannot happen by `sv_support/mod.rs:24`. Recommend: keep.
- **Q-F.** A failed copy or a comparer error is a new `STOP Q6` (FINAL:51-52), not a retry. Recommend: keep.
