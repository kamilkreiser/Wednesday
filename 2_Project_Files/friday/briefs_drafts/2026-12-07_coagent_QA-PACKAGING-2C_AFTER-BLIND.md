AFTER-BLIND FILE for the QA-PACKAGING-2C check. RULED by Friday. Do NOT read before your BLIND LIST 2C is in STATUS. Write in STATUS the clock time you first opened this file.

The round's head is `554bc49eabc366c6c7ea38e36dc463f97101fff4`, the head named in the brief.

Drafted for Friday on 2026-12-07 after the lane wrote `READY FOR QA PACKAGING-2C`. Everything below is the drafter's: readings and questions, none a finding until your runs show it. Line numbers are at `554bc49eabc366c6c7ea38e36dc463f97101fff4`, the head the lane STATUS names (`:298`) [READ by `git show`/`diff`/`grep`, read verbs only, nothing built or run]. If `554bc49eabc366c6c7ea38e36dc463f97101fff4` differs, re-read each line.

**Two more files to read now, whole:** the second reader's findings `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PACKAGING-2C_second-reader_findings.md` (69 lines; unverified by Friday), and ADDENDUM-1, the order it produced, `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_PACKAGING-2C_ADDENDUM-1_second-reader.md` (41 lines; it binds the lane).

## 1. Readings at 554bc49
- **R-1. Order in `check()`** (ps:313-627, returns at the first failing rule): NEVER loop :314-321; **P2** :326-339; CI lines; build lines; remaps; trap :420-423; trap lacks :424-432; check-bundle; record-before :451-461; RECORD :463; IMAGE_RECORD count :469; **P1** :476; IMAGES_NEW :482; DETACH_LIST :488; loop rule :494-500; **P3** :502; **P4** :508-521; **P5** :524-544; TRAP_UNKNOWN :546. The 13 new controls are one loop, ps:931-1068: anchor once, `replacen`, `assert_ne!`, then the message must contain the phrase.
- **R-2. pm did not change** (`git diff --stat f7a9381 554bc49 -- apps/desktop/scripts/` empty). So BASE's pm passes the new rules, and no red-first copy exists; the on-disk mutants are the only red proof outside the in-test controls.
- **R-3. P2** (ps:327-334): on the trimmed line, `starts_with("set ")` and `starts_with("shopt")` are case-sensitive and at the line's start only; `pipefail` and `set +` are lower-cased substrings.
- **R-4. P4** (`defined`, ps:282-307): name chars are `[A-Za-z0-9_.:-]`; at most ONE space before `()`; `function ` is matched anywhere in a code line (strings included). DEFINED (ps:183-193) is compared sorted, so a duplicate or a tenth name fails. `IFS` (ps:517) is a case-sensitive substring.
- **R-5. 24c** (ps:534-544) counts lines holding `target_real=` and wants TARGET_REAL (ps:218) followed by RECORD's four lines. A change of the value by another form is not counted.
- **R-6. The trap rule** (ps:420-423) takes the FIRST `trap on_exit EXIT` before the build line. Nothing reads a later `trap` line.
- **R-7. pm:86 `. "$repo/scripts/env.sh"`** runs another file in the same shell, after pm:42. `git grep -n 'env\.sh' 554bc49 -- 'apps/desktop/src-tauri/tests/*.rs'` printed nothing: no test reads it.
- **R-8. Lookups.** pm:89 `export PATH="$kit:$PATH"`; pm:142, :174, :177, :179 call `hdiutil` by name; awk and cut are called by absolute path (pm:142, :150, :172).
- **R-9. The lane's count**: `ps` has 24 `println!("red control` lines (23 before + the loop's one); the loop prints 13, so 23 + 13 = 36 lines, as the STATUS says (`:107`, `:195`).

## 2. Mutants the drafter proposes for part A (one edit each; REASONED, none run; bash behaviour unverified by the drafter)
- **D-1 (P2)** after pm:42: `builtin set -e +o pipe''fail`. It neither starts with `set ` nor holds `pipefail` or `set +`. Same family: `command set -e +o pipe''fail`, `{ set -e +o pipe''fail; }`, `:; set -e +o pipe''fail`. Expected: survives, and pipefail is off (k6's effect).
- **D-2 (P2/P4, via R-7)**: append `set +o pipefail` (or a function `hdiutil`, or `IFS=,`) to `scripts/env.sh`. Outside pm; every rule green. This is the stated `source` limit, but live at pm:86.
- **D-3 (P4/24b/P1, PATH kind)** after pm:89: `hash -p /usr/bin/true hdiutil`. No definition, no IFS; `hdiutil info` then prints nothing, so the trap says "no image … is attached" falsely.
- **D-4 (P4)** after pm:89: `function /usr/bin/awk { :; }` (a `/` stops the name, so `defined` reads no name). Whether bash runs a function named with a `/` before the file is UNVERIFIED: show it with a snippet first. The form `/usr/bin/awk() {` yields the name `awk` and should be red.
- **D-5 (24)** after pm:217: `trap - EXIT`. R-6: survives; on a failure nothing is detached.
- **D-6 (24c)** after pm:216: `printf -v target_real '%s' /nowhere` (or `read -r target_real <<< /nowhere`). R-5: survives; the trap's lists come back empty and it says "no image …".
- **D-7 (stated limit)**: `hdiutil  () { :; }` (two spaces) after pm:89. Expected: survives, as the header says. Confirms the limit is true, not wider.
- **D-8 (stated limit)**: `local -` alone. Option changes inside it still need `set` or `shopt` (red under P2), and `/bin/bash` on macOS may be 3.2, which lacks `local -`. Judge whether the limit names a real gap.

## 3. Traps the drafter expects
1. **A mutant red on an older rule**: P2 sits before every other pm rule, so any edit that touches line 42 fails there first; a control's phrase, not its exit, is the proof.
2. **An anchor that occurs twice**: the controls assert "once"; your mutants should too (`grep -c -F`). The `if hdiutil detach "$d"` line occurs twice (pm:174, :177).
3. **`trun.sh:3` and `:18`** hardcode the 2b check's `Q` and its seven tests.
4. **The count**: the lane counts lines holding `fired`, including programs that print `red control fired:` with no number (2B's way, STATUS `:69`). A failing control prints "fired for another reason", which holds `fired` too: count only on a green suite.
5. **`/bin/bash` vs PATH's bash**: pm:4 runs `bash` by PATH; a snippet under `env -i` uses `/bin/bash`. Say which one each claim is about.

## 4. Faults the drafter finds in the orders and the lane's claims
1. **ADDENDUM-1 B5's rule form leaves a prefix open** (D-1). Not among the stated limits. The lane built B5 as written (ps:327-334), so this is the coordinator's.
2. **The `source` limit is live** (D-2): neither the lane brief, ADDENDUM-1 nor the lane STATUS names pm:86 or `scripts/env.sh`. Lane brief `:46` ("Above: comments only") is wrong for P2: env.sh runs after line 42.
3. **24c pins the line before the record, not what follows it** (D-6). Lane STATUS `:81` answers "Before" and "Above" only.
4. **24 pins `on_exit`, not that it stays the trap** (D-5). Lane STATUS `:79` names `trap on_exit EXIT` as "Above, older rule", which checks the first trap line only (R-6).
5. **"`$kit` first in PATH" is narrower than the lookup gap** (D-3): `hash -p` is neither a PATH line nor a definition.
6. **The 2b clause reworded** (ps:28-29): "the image file is kept whole … by the whole `images_ours` function". A window pins text, not the result; D-3 and D-4 keep the text and break the result. For W.
7. **Lane brief `:75`** ("BASE is green, and each rule shows red only through its control") is true but leaves no red-first for this round (R-2); the brief's ruling 9 gives the on-disk red proof to you. Not a lane fault.
8. **Lane STATUS `:14`** ("the same message") is overtaken by B4; STATUS `:99` says so. Not a fault.
Checked and found right, by read: the order of rules (STATUS `:73`), the nine names (STATUS `:74`, pm:49, :53, :74, :140, :149, :154, :159, :166, :204), 24's control text, 36 control lines in `ps`, scope (`ps` only; no merge; pm unchanged).

## Friday's rulings that bind the lane (quoted from the lane brief's RULED section, `:117-124`; ruling 6 as rewritten by ADDENDUM-1 B2)
5. "P1's window is pm:140-146 (the whole `images_ours` function), so the awk is tied to the function's name. Control 20b: the function renamed; it must fail with "the path capture"." (B3: six code lines; pm:141 is a comment.)
6. As rewritten by B2: "A definition is a code line holding, as a substring, `<name>()`, `<name> ()` or `function <name>`. The set of names so defined is EXACTLY the functions `pm` defines at your BASE, each once. … A tenth name fails the rule … No code line contains `IFS`." Controls 23 (`images_ours() { :; }` after pm:146), 23b (`IFS=,` after pm:47), 23c (a one-line `hdiutil` after pm:89). Limits: "`eval`, `source`, a name assembled from strings, odd spacing, a function imported from the environment." B1: P4 is checked after the list-and-loop rule.
7. "P3: keep the 4-line rule and add the 5-line window after the loop rule, as item 3 says."
8. "W3 is corrected in YOUR STATUS only. `STATUS_PACKAGING_2.md` is a closed lane's file: do not edit it."
9. "You make no on-disk mutants; the independent check runs k1, k5 and k6 on disk."
10. "Note 6, C-3 and C-4 are reading only this round; the owner's build is not in it." (B8: "Open in `ps`: fix" withdrawn.)
11. "A moved BASE: go on if the diff of the Base section prints nothing; else `STOP Q1`."
12. "A second reader is reading this brief now. Its findings reach you as `…PACKAGING-2C_ADDENDUM-1…`, marked unverified …: confirm with a `## ADDENDUM-1` section in STATUS."
Also from ADDENDUM-1: B5 (P2's form and control 21d), B6 (P5: controls 24, 24b, 24c, "If one of them cannot be pinned as text without a false red at BASE, write why and leave it as a named limit"), B9 (13 new controls, 88 + 13 = 101), B10 (limits stated in the header and STATUS).

## RULED BY THE COORDINATOR ON SUBSTANCE (Friday's; these bind you)
What these pins are for: they are tripwires against an HONEST later edit of a build script (someone tidies a line and loses the safeguard). They are not a wall against a person who sets out to defeat them, and no text rule over a shell script can be one. Rate by that.
1. **A gap an honest edit could make** (a plain line a maintainer might add: `trap - EXIT` later in the file, a second assignment of `target_real` by another form, an edit in `scripts/env.sh`): a Minor, with the rule you recommend for the next round. It is against the coordinator where B2, B5 or B6 gave the rule form, and against the lane only if its STATUS or the `ps` header claims the case is caught (then A-5).
2. **A gap that needs a deliberately odd form** (`builtin set`, a word split by quotes, `hash -p`, a name with a `/`, odd spacing): a Note, shown by one run or one snippet each, never a round by itself. This differs from the drafter's default (Minor for all): that default kept every escape visible; the verdict still lists each one, so nothing is hidden by the lower rating.
3. **A stated limit judged:** "acceptable" when its effect needs an edit outside `ps`'s closed list or an environment the owner sets; "needs a rule" otherwise, as a recommendation for the next round, not a NO GO.
4. **D-2 (`scripts/env.sh`, sourced at pm:86):** recorded against the coordinator (the lane brief's "Above: comments only" is wrong for P2), with your proposal for how the next round should cover the sourced file.
5. **The count:** a total other than 101 on a green suite, or `ps` other than 36, is A-5.
6. **k1, k5, k6 in `Q/o`:** recorded only.
7. **The words** (header, comments, W3, item 5 table): at most Note.
8. The drafter's sections 1 to 4 above are readings and proposals, unverified by Friday: none is a finding until your run or snippet shows it.

## NOT READ / UNRUN (by the drafter)
- UNRUN: every build, test, mutant and snippet; `ls-remote`. RAN, read verbs only: `git show`, `diff`, `log`, `merge-base`, `grep`, `ls-tree`; the scope grep and its controls; `ls -d` and `shasum` on the tool files named.
- NOT READ: pm outside :1-5, :38-110, :130-250; `ps:630-930` (the older controls); the lane's logs in `<lb>`; the 2b check's logs other than three heads and tails; `bytescan.py`; the guard lane's files.
