SEND WITH THESE CHANGES (36)

Second reader's findings on the QA-ROSTER-NOTES check pair (2026-12-12). For Friday. Reads 04:26 to about 04:50 AEDT: git read verbs on the project repo (`ls-remote`, `cat-file`, `merge-base`, `rev-list`, `rev-parse`, `diff`, `show`, `ls-tree`, `grep`); `ls`, `stat`, `df`, `sysctl`; Python over blobs extracted with `git show`. Nothing built, run or timed. Writes only in `/private/tmp/claude-501/s/564014962067/scratchpad/ro/` (the three files, and `work/` holding the extracted blobs and the two scripts that applied the edits: `make_brief.py`, `make_ab.py`).

What the first reader left: `RO_check_brief_FINAL.md` changed 36 lines of the candidate, all above the RULED section (that section was byte-equal to the candidate, every "[drafter's, for the coordinator's ruling]" tag still in place). `RO_after_blind_FINAL.md` was byte-identical to its candidate (`diff` silent). It marked its own additions `[second reader's: …]` and left its other changes unmarked. No ruling of the nine was applied in either FINAL, so no FINAL wording disagreed with the nine-line list. Each ruling below is applied from that list.

Files: `RO_check_brief_FINAL.md` (save as `<bd>/2026-12-12_coagent_QA-ROSTER-NOTES_check_brief.md`) and `RO_after_blind_FINAL.md` (save as `<bd>/2026-12-12_coagent_QA-ROSTER-NOTES_AFTER-BLIND.md`). SENT-TIME stands twice in each. Each `[SR]` mark is for your confirmation. Strip the marks when you send, or keep them as the RELAY-NOTES-2 pair kept its `[second reader's: …]` marks. The brief's Marks paragraph explains them.

## The [SR] changes (brief = check brief FINAL; AB = AFTER-BLIND FINAL; candidate line numbers unless named)

### Made by the first reader, checked against source, kept (corrections noted)
1. **HIGH: leaked counts taken out of the blind brief.** Candidate `:37` "the twelve `rn_*` tests", `:38` "the eight rows", `:100`, `:112`, `:162`, `:164` gave the blind seat the counts it should find itself. The first reader replaced them with "the tests/rows the diff adds, counted by your program". It missed RULED 9 (`:200`, "one of the diff's twelve"), which I changed the same way. Kept.
2. **HIGH: (D) A5 compared the wrong body.** Candidate `:87` named "the admission rules of `SessionChain::apply_admission`". At `H` the rules sit in `SessionChain::check` (`deputy.rs:1399`, "The seven rules, in order"). `apply_admission` (`:1287`) holds no rule. By Python over the `D` and `H` blobs, the bodies of `check_proposal_shape`, `check` and `apply_admission` are byte-equal, and `keep_evidence` differs. So the candidate's check could not fail on a changed rule. The first reader's change is kept, with its parenthetical reworded ("holds no rule of its own: it calls `check`, then the evidence code"). N1 (`:159`) now names `check_proposal_shape` and `SessionChain::check`. Kept.
3. **HIGH: (D) `deputy_intake.rs` would have produced a false N1.** `git diff -U0 D 4d28f76` changes the `use` list at `:14-15`, dropping `MAX_DEPUTY_EVIDENCE` after the granted figure edits removed its every use. `<lb>` RULING 6 (`:239`) allows only the figures, and the candidate's grant had no place for that line. The first reader split the grant into two steps, D to K (figures) and K to H (`<a1>`'s eight lines: `:492-493`, `:502`, `:540`, `:581`, `:600`, `:629`, `:676`, my count), and graded the `use` line as a Note plus a finding against you, never N1. Kept. I restored "line count equal at `D`, `K` and `H`", which the first reader had dropped: every D-to-K hunk is line-for-line.
4. **HIGH: (P) the committed seeds as written would panic.** `tests/deputy_props.rs:71-74` writes `0xD3B0_7E5E_ED00_0001` and the others with `_`. `env_or` (`:1724`, the call at `:1729`) uses `u64::from_str_radix`, which refuses `_` ("hex seed" panic). Copied from source, a committed-seed run fails and reads as N6. The first reader gave the seeds without separators. Kept.
5. **MEDIUM: (D) `deputy_admission.rs` grant.** Candidate `:81` said "one added comment line only". `<lb>` section 4 (`:109`) grants "appended test and one comment line only, RULING 8". Kept the first reader's wording, which matches `<lb>`.
6. **MEDIUM: (D) `deputy_props.rs` grant** widened to the field, helper, initialisation, call site and list entry that serve invariant (e) and the reach class (54 added lines, 0 removed). The candidate's "only in invariant (e) and the reach class" could have graded helper lines as N1. Kept.
7. **LOW: (D) OWNED pattern** `src/.+\.rs$` widened to `src/.+$`. `<lb>` `:108` owns `crates/coagent-roster/src/**`. Kept.
8. **MEDIUM: (D) the `pub` item list.** The candidate's `git grep -E '^\s*pub (fn|…)'` misses `pub(crate)` items. The first reader replaced it with a Python `re` with controls. Kept.
9. **MEDIUM: overwritten red logs.** The script's log name is `$LOGDIR/<name>.<target>.log` (`scripts/red-controls-roster.sh:189` at `H`). By Python over the script, 7 row pairs share both name and target, two of them among the added rows (`:161`/`:162`, `:163`/`:164`). In the whole run the second row of each pair overwrites the first row's log. (R) and BL-(5) now say this. Kept.
10. **MEDIUM: the replayed-banner VOID rule is limited to runs by hand.** As the candidate stood, section 3 and section 4 result 1 voided a whole-run row whose log had a banner but no compile line, and RULED 4 graded the same row as a Note. Two outcomes for one result. Kept the first reader's scope sentence.
11. **MEDIUM: N6 at a seed of the seat's own.** A failure whose only failing assertion is the reach check (`reach: these were never reached`, `deputy_props.rs:1830`) is graded Major, not N6. A random seed missing a class is a generator gap, not a product fault. Kept.
12. **MEDIUM: (F) harness missing or not building.** In that case no N3 is graded, the lane's evidence gets a Major and (F) goes in What was NOT checked. Without it the cell had no outcome. Kept.
13. **MEDIUM: (G) `add -A -f`.** `spikes/.gitignore` holds `raw/latest`, and `spikes/U6-configchange-block/raw/latest` is a tracked symlink (`ls-tree` and `spikes/.gitignore` at `D`, `H`, `M` and `AN`, read by me). Without `-f` the tree proof fails and (G) stops on `STOP Q1`. Kept.
14. **LOW: (W2) test targets** `qa_r2` and `qa_gate` (`crates/coagent-roster/tests/qa_r2.rs` and `qa_gate.rs` at `H`). The `D`-side probe now has its own copy and target (`Q/w2d`, `Q/tw2d`). Kept.
15. **LOW: section 0 STOP Q1 cases.** Verdict or evidence folder present, `mkdir` failing, `roster-notes` absent, `K` resolution and `K` an ancestor of `H` (`4d28f76e4b9ea4559ae12b954fe2c4362d13b093`, rc 0, my read), `merge-base D H` not `D`, and STATUS already present (one appended STOP line). Kept.
16. **LOW: (G) edge cases.** Branches are all made from `base`. `audit-notes` absent means no tree B. `main` absent means no tree A. Tree A unresolved means no tree B (I extended this to "no tree A"). A byte proof failing on the real result means unresolved, never a dropped line. Kept.
17. **LOW: T2.** A red that repeats alone is run alone at `D` (one test, never the suites). Kept.
18. **LOW: (N).** Author and committer fields are listed, not graded. Kept.
19. **LOW: evidence folder.** No differential output is copied, at any size. Kept.
20. **LOW: the first reader's reads at 04:12 and 04:17 were replaced by mine.** `ls-remote` 04:26:26 to 04:26:30: `H`, `M`, `AN` unchanged and `pair-harden` = `M`. 04:28:24: `qro` 0 under `/private/tmp` (81 names) and `<proj>/tools/tmp` (300 names), controls `rln`/`qr2n` 1 each. Verdict, evidence folder and STATUS absent (control: 135 `verdict` names in `<rev>`). `df -g` 180 GiB on `/private/tmp`, 14 GiB on Laptop-DEV. Load 5.92. 0 `QA-ROSTER-NOTES` files in `<bd>` (control `QA-RELAY-NOTES` 5).

### Made by me
21. **HIGH: RULED section of the brief applied.** All drafter tags are removed, and the nine rulings are placed as follows.
    - O-1 is point 1.
    - Ruling 3 changes the cut order. Tree B, whole, is now SECOND, after (P) at `D`. The candidate had "tree B narrowed to `-p coagent-audit`" fourth. Tree A stays never cut, and RULED 5 ends with the Notes-only sentence.
    - O-8 now says "plus two of the seat's own". The candidate said "at most two".
    - O-9 is new and points to AB RULED 7 without its content.
    - The bracket of lane run times in point 1 is removed: lane claims inside the blind brief.
    - RULED 9's "(`<ls>` says every base class keeps its count)" is removed: a lane claim about a result the seat measures blind.
22. **HIGH: the verdict rule let two verdicts apply.** "GO = no NO GO reason and no Major; GO WITH NOTES = no NO GO reason, with Majors, Minors or Notes": with Minors or Notes and no Major, both held. The RELAY-NOTES-2 brief issued today has the same words. I rewrote it so exactly one applies:
    - NO GO: a section 5 reason.
    - GO WITH NOTES: any Major, Minor or Note against the lane or for the merge-in.
    - GO: none of those.
    Findings against the coordinator never move the verdict. A never-cut cell other than (G) that ends VOID or not run means no verdict; the STOP stays.
23. **HIGH: AB stated no expected result for any red row** (task point B). I added a table for the eight added rows (`:161-168`) and rows `:57`, `:130`, `:131`, `:142`. Each line gives control, target and test, plus the assertion expected to fail with its file:line and message, every message read at `H` (REASONED as to which fires first). I also added the expected `A18` line (`A18 253 admissions=2 kept=1 unkept=4 evidence_len=1`, from the asserts at `deputy_intake.rs:575-586`) and the edge copy's expected green.
24. **MEDIUM: disk.** Section 0 now opens with `df -g /private/tmp /Volumes/Laptop-DEV`, says every tree, target and log goes in `Q` on the system volume (180 GiB), and keeps Laptop-DEV (14 GiB) for STATUS, verdict and evidence only. Under the floors (8 / 2 GiB) the seat writes `STOP Q-DISK` and stops.
25. **MEDIUM: (G) builds its merge commits from fresh archives** `Q/gd` and `Q/gh`, made just before step 4, not from `Q/d` and `Q/h`. With `add -A -f`, any file a run left in those trees would enter the commit and fail the tree proof. They are added to section 3's tree list.
26. **MEDIUM: AB merge reading corrected and confirmed** (task C), all from git objects:
    - Merge-base of each pair of `H`, `M`, `AN` = `D`. `M` is not an ancestor of `H` (rc 1).
    - Paths changed: `D..H` 17, `D..M` 11, `D..AN` 21. Each pair shares `BACKLOG.md` only (control 17).
    - No merge commits (15 / 8 / 21).
    - BACKLOG at `D` is a byte prefix of `H` and `M`, not of `AN`.
    - `AN` inserts 31 lines in 24 hunks (the drafter said "about 20"), 0 removed, the last 5 after `D`'s line 2279. `H` adds 46 and `M` 9, both after line 2279.
    - So: an empty-base end conflict in tree A and tree B, with byte proofs in tree A only.
    The brief already checks the lane at `H` and has (G) for the landing, as the model pair does.
27. **MEDIUM: AB RULED.** Point 6 now covers O-1 to O-9 and names the cell where each acts. Point 7 is new and carries the drafter's three findings against you (ruling 9), each to be confirmed or rejected by the seat and never graded against the lane.
28. **LOW: zsh quoting.** `'4d28f76^{commit}'` and the `'…^{tree}'` revisions in (G) are single-quoted.
29. **LOW: (F) order made checkable** (ruling 6). The lane's comparer is not opened, copied or run until the seat's own comparer rules AND code (sha256) are in STATUS.
30. **LOW: (R).** A second row in the same target compiles nothing, so it is built in `Q/tr-<name>-2` from empty at once.
31. **LOW: AB section 5 item 3 made precise.** The row numbers `:131`/`:142` are named in `<lb>` Item C (`:85`), the item written for RULING 6. RULING 6 itself (`:239`) says "both existing rows unedited and red".
32. **LOW: AB section 5 item 4 re-read.** `<a1>` and its second reader's file were both born 03:45:05 and `p1_deputy_intake.log` was born 03:44:40 (`stat`). `d42aaff` 03:47:30 and `846fcbc` 03:47:48 (`log`). Caution added: a birth time can be a copy's or a sync's.
33. **LOW: AB readings added.** The A5 bodies are equal. The `use` line and the K-to-H eight lines are listed. So are the rows sharing name and target.
34. **LOW: AB NOT ESTABLISHED.** Added: that archive plus `add -A -f` round-trips every file under `* text=auto eol=lf` (the tree proof shows it), and the second reader's not-read list.
35. **LOW: brief Marks paragraph.** It now explains the `[SR]` marks. The drafter's tags on RULED points 2, 3, 4, 6, 7 and 8 were removed with no word of a ruling changed, and those points carry `[SR]` for your confirmation.
36. **LOW: AB header.** It now records the second reader's reads and their times.

## Walk of the verdict and outcome table (task E)
After change 22, each result the seat can reach maps to one verdict:
- Any N1 to N7 reason gives NO GO.
- Otherwise, any lane or merge-in finding gives GO WITH NOTES.
- Otherwise GO.
- A never-cut cell left VOID or not run gives no verdict, and the STOP stays open.

Each cell's results map to one grade, from the drafter's outcome table (notes `:28-101`) plus changes 3, 10, 11 and 12, which each removed a double or missing grade:
- the `use` line;
- whole-run banner rows;
- an own-seed reach miss;
- a harness that is absent.

Two cases were checked separately:
- **The edge copy red under the control:** DIFFERS under RULED 8, which matches its special sentence (Major by RULED 7 plus a finding against you). One grade.
- **No tree A:** now no tree B (change 16), so tree B has no undefined case.

## What I could NOT establish
- Which assertion fires FIRST for each row and mutant: the AB table and section 4 are REASONED from code at `H`; none was run.
- That the lane's harness builds outside `<lsw>`. I did not open it.
- That every tracked blob round-trips through `archive` and `add -A -f` under `.gitattributes` `* text=auto eol=lf`.
- When the lane first could read `<a1>`: file times show order on this disk only.
- The coordinator's full words for the nine rulings. I had only the one-line list, and the first reader's FINALs carried none of them, so no FINAL-versus-list disagreement could arise and none is reported.
- Whether ruling 4 ("dependants are checked at the head") lets T2 be cut. I kept T2 fifth in the cut order, as the drafter had it.
- Whether ruling 8's "plus two" means X-9/X-10 are never cut. I kept them third in the cut order.
- The first reader's own reads at 04:12 and 04:17: superseded by mine, not checked. Its `sr/` files were not used.
- `docs/ROSTER.md`'s and `BACKLOG.md`'s added lines; `crates/coagent-audit/src/header.rs`.

## Findings against the coordinator's rulings or brief
1. **Ruling 9 (c)** says RULING 6 missed row `:130`. The rows are named in `<lb>` Item C (`:85`), not in RULING 6's text (`:239`). The substance stands, and AB item 3 now says so.
2. **The verdict rule copied from QA-RELAY-NOTES-2** (issued today) lets GO and GO WITH NOTES both apply when there are Minors or Notes and no Major. That brief carries the same defect (change 22).
3. **`<lb>` RULING 6** ("Nothing else in `tests/deputy_intake.rs` … changes") could not be met together with `<lb>` Final (b)'s `clippy -D warnings`: the lane had to drop an unused import (`:14-15`). This is the first reader's finding, and the brief grades it as a Note plus a finding against you.
4. **`<lb>` section 4 (`:109`) and the candidate disagreed** on `deputy_admission.rs` ("appended test and one comment line" against "one added comment line only"). The brief now follows `<lb>`.
5. **Rulings 4 and 8 are silent on cutting**, so T2 and X-9/X-10 stay cuttable in the order shown. Rule otherwise if you meant them never cut.
