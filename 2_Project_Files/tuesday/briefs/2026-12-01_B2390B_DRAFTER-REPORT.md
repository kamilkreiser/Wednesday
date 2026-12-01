STARTABLE: YES

# B2390 lane B drafter report: OXPd_2 Mailflow library hygiene, seat X167

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2390B_SEAT-X167_oxpd2-mailflow-hygiene.md` (659 lines, 82826 bytes, 9 `____` slots, last line `READ-WHOLE-BY-TUESDAY: ____`). Sidecar `...md.measured` (119 claims, 0 TODO; `stamp_check.py <kit>` exit 0, output in `<d>/stamp_check.out`). Drafter Sonnet 5.5, read-only. Clocks by `date`: first read 18:36:29, kit built 18:49 AEDT 2026-12-01. `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390B/`. Marks: MEASURED, DERIVED, RELAYED, UNMEASURED, PREDICTED as in the kit.

## BLUF
- STARTABLE YES, with one standing risk: the frozen C# (3 `M` files, 1 new test file) was NEVER COMPILED by anyone (no heavy build allowed to a drafter; four seats hold the two slots). The kit tells the seat to STOP with the compiler's exact text on a compile error and never edit a frozen file. Every project builds with `TreatWarningsAsErrors` (MEASURED `Directory.Build.props`), so a warning in a frozen file is also a STOP.
- The lane: owed item 210 fixed (constructor takes one copy of each list), item 211 fixed (lone surrogate refused), item 212 NOT changed (marked in a comment and the README, five more statuses pinned), answer 11 shown by a mutant, no code change.
- 4 frozen files, 7 mutants, 4 cells (21 test rows), one G2 gate, Opus seat, no port, no licence matter.

## Facts re-measured (instrument, and BASE-dependence)
| Fact | Instrument | BASE-dependent? |
|---|---|---|
| main = `21764321695af27d50539d0b32dceed20dce7e28`, open PRs 0, `matching-refs/heads/b2390` 0 rows (18:42:29) | `gh api -X GET` under the project `GH_CONFIG_DIR` | yes: S2 re-prints it |
| Last commit touching the Mailflow folders `3f9d411a`; Graph folder `33e3598a` | `gh api commits?path=` | yes |
| Mailflow folders 18 blobs (11 src, 7 tests); the 3 `M` blobs `d5b4704a...` (MailComposer.cs), `13de99d4...` (MailDraft.cs), `41a1f266...` (README.md) | `git ls-tree`, `git hash-object` on the depth-1 scratch clone of `21764321` (the plan B2388D's clone, read only) | yes: S2 and Step 1 |
| Mailflow test census: ComposeTests Fact 10, Theory 7, InlineData 44; MailTests 9, 7, 54; Skeleton 1, 0, 0; col-1 0 | indented `/usr/bin/grep -c -E` | yes |
| Mailflow `Total: 118` at BASE, `139` at head; hosted total 3788, rules 949 | DERIVED (10+9+1 facts, 44+54 rows; +1 Fact +20 InlineData), NEVER RUN | yes |
| No other project compiles against `MailDraft` (7 files name MailDraft/MailComposer/IsRefusal: 5 in the library, 1 Panel README, 2 in its own tests); 5 constructor sites, all `ComposeTests.cs` | `git grep -l`, `git grep -n` over `tests src build .github` | yes |
| `ci.yml` lines: restore 41/102, build 43/104, test 49/107, publish 79/110, guard 81/112, FLOOR 245, rules 252; hosted numbers of `21764321` | `grep -n`, `tail hosted3.out` | yes |
| Disjointness: `pairs 35; overlaps total: 0` over 9 lanes (five live seats, lane A Accessories, lane B folders and manifest, lane C Teams) and the shared set; 5 planted controls each 1 | `<d>/tools/disjoint.py` over `<d>/../s354/d2388D/tree.txt`, output `<d>/disjoint_out.txt` | the tree is main's at 18:11; S2/S3 re-compare |
| Deviation register draft holds NO row for the plain-text mail body and none for exit E3.4 (2 hits, both other matters; control `body` 4) | `/usr/bin/grep -n -i -E` | no |
| X167 free: 0 names in `.tools` (control 6), 0 briefs (control 12), no pane title naming it; no port | `ls | grep`, `tmux list-panes -a` | yes: S3 |
| `heavy-slots` = `2` + line feed; load at 18:47 was 20.31 15.46 11.43 | `od -c`, `uptime` | yes |

## Frozen sentences and their source lines
- The three item quotes and answer 11 are printed by a program from `BACKLOG.md:1575`, `:1582`, `:1589` and `CLARIFICATIONS.md:2022` (inside C-143, line 1986).
- README/comment sentences: "read once" = decision D1 (item 210's own "copy each list first, then check and count the copies and keep them"); "lone surrogate refused" = item 211's "refuse a surrogate that is not part of a pair, as a control character is refused"; "RFC 9110 section 15.6" and "ends with its draft deleted" = item 212's Symptom; "is not settled" = item 212's "this item stays open until the row is approved or the rule changes" with no person named; "which body form the shipped source app sends is UNMEASURED" = answer 11's "until the Workpath team says what the shipped app sends" with the third party left out of repository text.
- Pointers at BASE (`<d>/facts.out`): MailDraft.cs 45, 51, 74, 76, 114, 116; MailComposer.cs 94, 124, 125, 136; README.md 25, 67, 78, 116; items cite these "at main 07afc5fc" and all still hold.

## Landed cells that pin what the frozen code changes (grep over all 260 test files)
`MailDraft` is constructed in `ComposeTests.cs` only. C04 (21 shapes, exact type `ArgumentException`), C16 (null arguments), C02 (50-address bound, list order), C03 and C01 (`Text`, texts as written), C10 (500 deletes its draft), C13, C15. DERIVED by reading each shape against the new code: all keep their answers (a null entry is copied then refused by `IsMailAddress`; empty To refused after the copies). No test reads a README or a doc comment (0 hits in the Mailflow tests; control 4 files in `tests`). **C10's 500 row is why item 212's rule is not changed in this lane.**

## What I ran
- `<d>/make_frozen.py`: builds the 3 frozen `M` files from the BASE blobs, each OLD text required exactly once. Output `MAKE-FROZEN: 3 files written`.
- `<d>/port_check.py` (Python port of the surrogate rule over UTF-16 units): `PORT: 0 mismatches`; the 7 refused shapes refused, 6 accepted shapes (pair at start, pair at end, accents, CJK, line breaks, empty) accepted; control (a lone high is refused) FIRED. This is a second-language reading, not the C# compiler.
- `mailflow_lane.py` on the scratch rig `<d>/rig` (git repo, own identity, holding the 3 BASE blobs and the landed `ComposeTests.cs`): `--self` -> `SELF: 4 of 4 equal`; `check` before apply -> `CHECK mf: FAIL 4`; `apply --dry-run` -> `DRY-RUN mf: 1 would be added, 3 would be replaced`; `apply` -> `APPLIED mf: 1 added, 3 replaced, 4 in the manifest`; second `apply` -> `APPLY mf: REFUSED 5`; `check` -> `CHECK mf: PASS (4 files)`; `git diff --stat` -> 3 files, 55 insertions, 17 deletions; `check-range BASE BASE` -> `CHECK mf: FAIL 4`; one byte appended -> `CHECK mf: FAIL 1`.
- `mutants_c3.py rows_mailflow.json --list` -> last line `LIST: 7 mutants, 1 suites, 38 cells`; `apply` and `undo` of all 7 on the rig: `undone: ... equal True` x7, `check` PASS after.
- `words.py --control` -> `CONTROL FIRED: 13 of 13`; `words.py` over the 4 frozen files and the message -> `WORDS: clean (5 files)` (first run flagged 12 bytes outside printable ASCII in the test file: the editing tool had turned three pairs of adjacent surrogate escapes into the emoji character; I replaced them with escapes by program and re-hashed; the final file is ASCII, MEASURED 0).
- `stamp_check.py` init, fill, check: 119 of 119.
- Read-only: `gh api -X GET` (commit, pulls, matching-refs, commits by path, repo `.private` and `.permissions.push` both true), `git` read verbs on the scratch clone, `tmux list-panes`, `od`, `uptime`, `grep`, `sed`, `awk`.

## What I did NOT run (NEVER RUN)
- No `dotnet` of any kind: no restore, build, test or publish; so NO compile of the frozen C# and no green or red run of any cell or mutant. Every "red" in the mutant table is DERIVED. Expected `Total: 118` / `139`, whole solution, hosted 3788 / 949 are PREDICTED.
- `mutants_c3.py run`, `hosted3.py`, `clone.py`, `run_step.py`, `heavy.py`: never run by me (RELAYED from kit X163/B2374B).
- gitleaks and CodeQL local: not runnable on this machine (RELAYED).
- The STOP-severity checks of the kit (apply refuses, check fails on a changed byte, check-range fails, `--list` refuses a bad row) were each run once on the rig output with the control FIRED, as listed above; the checks that need a build (mutant reds, `Total:` lines) are marked in the kit as never run on a real output, so a failure traceable to the kit's own wording is `STOPPED: NEEDS TUESDAY`.

## Every exact command: run once, or the form a tool's header names
- `python3 -I <src>/mailflow_lane.py mf apply|check|check-range <clone> ...`: run on the rig (above). `--self`: run.
- `python3 -I <src>/mutants_c3.py <rows> <clone> <keep> run <lane> '<owner>'`: the form its header names; verbs `--list`, `apply`, `undo` run.
- `python3 -I <lane>/gate/heavy.py <lane> '<owner>' <label> <clone> [K=V] -- dotnet ...`: the form its header names (read `sed -n 1,40p`).
- `hosted3.py <sha40> <folder> --wait --total N --rules N ...`: the form its header names; numbers PREDICTED (`--total` S2+21, `--rules` S2+1).
- Test selectors: NONE in the kit, so there is no selector to match against names (the whole executable runs; `Total: 0` is a STOP).
- **Working-directory form:** every tool takes absolute paths; the relative paths `heavy.py` and `mutants_c3.py` hand to `dotnet` resolve against heavy.py's fourth argument, the working folder, which is `<clone>` for every job.

## Chain inputs (each step's inputs come from an earlier step or exist at BASE)
Printed in the kit's `## CHAIN INPUTS` table (Steps 0 to 7). I fixed one order fault before the stamp: Step 2 first said to count each mutant's OLD text "after Step 3's apply"; it now counts it in the frozen copy under `<lane>/gate/files/mf/` (Step 3 repeats it in the clone).

## D-decisions (drafter's, in the kit as D1 to D8)
D1 one copy per list taken straight after the null checks; D2 surrogate rule per code unit, stateless; D3 item 212 marked and pinned, rule unchanged; D4 answer 11 no code; D5 new file and class `MailHygieneTests` plus helper `ChangingList`; D6 files frozen whole, applied only by the tool; D7 no new public member (`Snapshot`, `IsLoneSurrogate` private); D8 landed rig only.

## Q-questions for Tuesday (each with its default, assumed in the kit)
1. **Q2 (item 212), the decision that matters:** default = rule NOT changed (marked, pinned). The item itself puts the choice and the deviation row to the product owner before phase 3 exits, and landed C10's 500 row pins the current rule. Alternative: change `IsRefusal` so 500, 502 and 504 keep the draft (the item's own "alternative"); costs his word first, edits to C10 and H04, a second kit. Do not stamp the alternative without a card.
2. **Q4 (records):** the register draft holds no row for the plain-text body (answer 11 says it is "recorded as a deviation") nor for exit E3.4. Default = not this lane; send to the records seat or your own list.
3. Q1 Opus (default; `BRIEF_SEAT_LEVEL=opus` is in the launch line), Q3 one G2 gate (alternative G1), Q5 new file (alternative append to `ComposeTests.cs`), Q6 five statuses, no 3xx (the item names 307; the layer's 3xx handling is UNMEASURED), Q7 names and window (READY Step 0 + 210, push by + 180, hard stop + 240).

## UNMEASURED
Compile of every frozen file; green/red of every cell and mutant; Mailflow `Total`; the codegen of the collection-expression spread (why the old code fails H01 is DERIVED from "re-enumerates after the checks", whichever way the compiler reads `Count`); Graph's behaviour on a 5xx send; the layer's handling of a 307; hosted numbers; which of the five live seats hold a heavy slot; the register's state beyond the two greps.

## Outside-the-fences disclosure
- I wrote the kit and the sidecar with a Python build program (`<d>/tools/build_kit.py`, `fill_sidecar.py`) rather than the Write tool, because the kit embeds the frozen test file whole and a pair of surrogate escapes written through the Write tool had already been turned into a character once. The report is written with the Write tool. `<d>/kit_template.md` is the template.
- Writes outside the two named files: only under `<d>/` (frozen files, tools, rig git repo with its own identity, `keep/`, `base/`, notes); `git init`/`add`/`commit` ran only in `<d>/rig`. I moved two superseded sidecar skeletons into `<d>/measured.first-init` and `<d>/measured.second` (no deletes).
- Read: BACKLOG.md items 210 to 213, CLARIFICATIONS.md C-125, C-143, the deviation register draft (grep only), `GraphClient.cs`, the Mailflow library and tests in the depth-1 scratch clone of plan B2388D (not mine; read only), the three model/routing/commission files. Not read: `Source_Documents/`, `3_Access_Keys/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, any decision card, `briefs_staged`, scoreboard, ledger, WEDNESDAY/FRIDAY trees, Jira, Azure, mail, printer.
- Seat id X167 and port: none needed; the kit's REFUSE rules re-check the pane and `.tools` names at launch.
