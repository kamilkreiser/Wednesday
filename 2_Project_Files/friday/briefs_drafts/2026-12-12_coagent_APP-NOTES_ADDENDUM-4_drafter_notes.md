# Drafter notes: APP-NOTES ADDENDUM-4 (answer to STOP Q6)

## DONE SO FAR
- Draft written: `2026-12-12_coagent_APP-NOTES_ADDENDUM-4_answer-Q6_DRAFT.md`, 65 lines, 10 989 bytes (`wc -l -c`); `<HH:MM>` count 1 (and `HH:MM` 1).
- These notes complete.

## STILL TO WRITE
- Nothing. Friday fills `<HH:MM>`; the second reader checks.

## What I read
- ADDENDUM-3 whole: :1-409 (STOP labels :25, record rules :37-44, Item 2 :184-234, table :327-389, row :354, For the next check :402-409).
- STATUS_APP_NOTES.md :225-277 (Q6 section :261-277; clean run :257, socket 95 bytes).
- Model: ROSTER-NOTES_ADDENDUM-1_answer-Q4.md whole.
- `<an3>` = /private/tmp/an3-92c065: helpers trees.py, copy.sh, mutant.py, step.sh, lib.py, crun.sh, after.sh; logs copy-clean, copy-bm1, trees-bm1-before, mutant-bm1, trees-bm1-after, diff-bm1, clean (grep for socket/Compiling/test result, head/tail). `ls <an3>/mut`: bm1, clean, t-clean (no t-bm1: nothing built in bm1).
- At T by `git show`/`git ls-tree` (read verbs only): src-tauri/.gitignore (line 1 `/gen/`), gen under T: 0 (control src/service 10), sv_support/mod.rs, the two test files (no MANIFEST_DIR / env!).

## What I ran (all writes in /private/tmp/a4d-7e31 only)
- 14:59:16-14:59:18: `mkdir a4d-7e31 a4d-7e31/ref a4d-7e31/ref2`; `git -C <wt> archive T | tar -x -C …/ref` and `…/ref2` -> 14 top entries.
- 14:59:21-14:59:25: `trees.py ref <an3>/mut/clean` -> 6 differs (gen, gen/schemas, 4 json), `paths 1868 1874 differing 6 links compared equal 3`; `trees.py ref <an3>/mut/bm1` -> only `…/service/workfolder.rs`, `differing 1`, links 3; `trees.py ref ref2` -> differing 0, links 3.
- 14:59:32: `mutant.py bm1 …/ref2` -> old before 1 new before 0, at line 172, new after 1 old after 0, exit 0; `trees.py ref ref2` -> only workfolder.rs, links 3; `mutant.py bm1b` -> `KeyError: 'bm1b'` (refused before touching any file: the dict lookup at mutant.py:4 precedes the open).
- 14:59:37-14:59:39: `mkdir ref3`, archive T; `trees.py ref ref3` -> 0; `mutant.py bm3 …/ref3` -> 1 0, at line 1505, 1 0; `trees.py ref ref3` -> only `…/service/mod.rs`, links 3.
- Not run: any build or test; anything in `<an3>`; any git write verb.
- Note: mutant.py exec's lib.py, which asserts ADDENDUM-3's sha256 (`dc34f2…`); it passed, so ADDENDUM-3 is unchanged since the seat began.

## Where I departed from Friday's intended ruling, and why
1. **Helper literal.** Friday's point 3 implies `mutant.py <m>` with `<m>` = `bm1b` (ADDENDUM-3:186's form). The seat's helper keys on the name (`bm1`/`bm3`) and refuses `bm1b` (KeyError, RAN). The addendum orders `mutant.py bm1 <an3>/mut/bm1b` (the helper's optional second argument, mutant.py:3). For symmetry `bm3` is `mutant.py bm3 <an3>/mut/bm3`, which equals the default.
2. **The record `diff -r`** (ADDENDUM-3:210) also takes `ref` as its first tree, not `clean`; src is identical in both (control print), so this only keeps one reference tree.
3. **Log names**: added rule 5, new names only; the seat's step.sh/crun.sh refuse an existing log name anyway, and ADDENDUM-3:25 forbids removing.
4. **Closing line "then Items 3, 4 and Closing"**: written as "Item 3, Item 4, (p0-after), Scope, Closing and Final", ADDENDUM-3:22's full order (Friday's list left out (p0-after), Scope and Final).
5. **STOP word for links fewer than three**: treated as the same cause (row :354 lists it in the same cell), so `STOP Q6 AGAIN`. A helper refusal or the name meeting something unlisted = a new `STOP Q6` (different Q6 cause of :25).
6. **"For the next check"**: second sentence also tells the check to compare its own N3 mutants against an unbuilt archive: ADDENDUM-3:404 has the check build mutants in archives of N3 and the same trap would meet it if it builds a clean copy first.
7. **"The order did not say the before-print is read before the helper"**: stated as the order's gap (ADDENDUM-3:210 only says "must print no path"); the seat's STATUS :266 took it on itself. Point 3(b) closes it.
- Points 1, 2, 4, 6 held as intended; control's required print verified by my own run.

## Open questions for Friday
- Q-A. The seat proposed (STATUS :270) comparing the existing `bm1` against `ref` "as it stands"; the ruling leaves `bm1` unused. My own run already shows `ref` vs `bm1` = only workfolder.rs, links 3. Do you want the seat to log that one compare too as a record (no grade), or leave `bm1` wholly untouched as drafted?
- Q-B. The table's run row defers to ADDENDUM-3:355-364 as one row; the brief asked for every reachable result with one sentence. Fine as a pointer, or should the mutant-run rows be copied in with `bm1b`?
- Q-C. `/private/tmp/a4d-7e31` (three archives of T, ~1868 paths each) is left in place; say if you want it named in the addendum as the drafter's evidence for the second reader.
