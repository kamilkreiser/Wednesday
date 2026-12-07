GO WITH NOTES
head f7a9381fe2dd04451c3d476aaf9653a6baabd085

# QA-PACKAGING-2B: check of PART 2b of lane PACKAGING-2
Seat QA-PACKAGING-2B (Opus, new, no memory), 2026-12-07 12:51-13:07. BASE = main f3900ec28af9ea481ef8123a842ca453dc4878d8. Evidence: `gate_packaging_2b_tests/` (MANIFEST.sha256 last). Check folder Q = `/private/tmp/qa-2b-3a0440`. STATUS: `coagent/5_Project_History/STATUS_QA_PACKAGING_2B.md`.

## BLUF
1. All five items are done as ordered. The head's seven named tests are green, and so are fmt and clippy. Every new red control fires on its own assertion: 17, 18, 19 in `pk_scripts` and 9-11 in `pk_nsis_hooks`. Mutants K-11, K-12 and a fourth `$CoAgentOwner` form are each red on their item's own assertion. `Q/r0` is red on item 2's rule.
2. Each of the eleven case-table rows ran in its own stand-in world, at the head and at BASE, with the target folder `tar get`. Each prints exactly what the PART 2b brief orders. The head differs from BASE only in rows g, g0 and f, by the new line. No run detached a before-record image or one outside the target, and no real `hdiutil` verb other than `info` ran.
3. Scope: only the three files changed, with no merge. `hooks.nsh`, `package-windows.ps1`, README and BACKLOG are untouched.
4. The notes:
   - Two of my six mutants survive with every test green and the product broken. k1 cuts the image path at its first space, around item 1's window. k6 (`set -eu`) silences item 2's line. Both sit outside what the order asked to pin, so they are filed against the coordinator.
   - One comment says more than its rule (`pk_nsis_hooks.rs:13-16`).
   - The lane's STATUS gives two line numbers off by one.

## Facts (section 0) [facts_0.txt, hdiutil_0.txt]
- `ls-remote origin packaging-2b main`: main is f3900ec (= BASE, not moved); packaging-2b is f7a9381.
- `merge-base --is-ancestor BASE head`: exit 0. No merges.
- Log: `f7a9381 de0ac01 PACKAGING-2b item 2 code: …` and `de0ac01 f3900ec PACKAGING-2b items 1-4 tests: …`.
- Numstat: package-mac.sh 12/5, pk_nsis_hooks.rs 38/0, pk_scripts.rs 111/5.
- The lane STATUS's last two non-empty lines are the head and `READY FOR QA PACKAGING-2B`.
- Real `hdiutil info` lists no image (`framework : 710`, `driver : 710`). It was the same before the runs, after the runs and at the end.

## BLIND LIST 2B (STATUS, section "BLIND LIST 2B")
- Times: blind reading began about 12:53. The list started at 12:56:11 and was done at 12:57:00. AFTER-BLIND was first opened at 12:57 (the time is written in STATUS on the line after the list).
- Coverage: the list holds (a) for items 1-5, (b) for all eleven rows with info-call counts, (c), and (d) with four attacks. No process finding against the check under FOR FRIDAY 6.
- Comparison with the lane's account: (a) and (b) agree with the lane row for row and placement for placement. (c) and (d) found two things the lane does not mention: item 2's line rests on the unpinned `set -o pipefail`, and the list and the loop are pinned apart.
- One blind prediction was wrong. I expected D1 (k5) to survive. It went red, but on control 18's own `assert_ne!` (its anchor stopped matching), not on a rule.
- AFTER-BLIND traps 1-3, 5 and 7: none bit.
- Trap 4: `new` is declared `local` (pm:167).

## S. Scope [S_scope.txt]: PASS
- Unfiltered `git -C '<repo>' diff --name-only BASE...head` lists the three paths (exit 0). The grep filter prints nothing.
- Control 1: a planted `hooks.nsh` path is printed.
- Control 2: over `71a85fc...BASE` the grep prints 4 names.
- No README, BACKLOG, `hooks.nsh` or `package-windows.ps1` change in BASE..head.

## T. Tests [T_h.log, T_r0.log, T_k1..k6.log, K_diffs.txt, trun.sh, tall.sh]
- **Head** (`Q/h`, empty target, default profile; `Compiling coagent-app v0.0.1 (/private/tmp/qa-2b-3a0440/h/apps/desktop/src-tauri)`):
  - fetch 0, fmt 0, clippy `-D warnings` 0, and all seven tests ok.
  - The new lines, quoted:
    - `red control 17 fired: package-mac.sh: the image file is not captured whole before it is recorded (the path capture)`
    - `red control 18 fired: package-mac.sh: a failed hdiutil info when the images to detach are listed is not said (no detach was tried)`
    - `red control 19 edits package-windows.ps1:103 only`
    - `red control 19 fired: package-windows.ps1: the pin's refusal is not tied to the pin's own exit code (the PC guard)`
    - `pk_nsis_hooks` 9/10/11 `fired: $CoAgentOwner is named in other code lines than its two writes and its one read: [… "StrCpy \"$CoAgentOwner\" 1"]` / `[… "!insertmacro Extra2 $CoAgentOwner"]` / `[… "$CoAgentOwner 1"]`
  - The older controls keep their reasons: 8 is "set outside CoAgentOwnerRun", 10 "leave alone", 13 and 16 "bundler pin", 14 "device AND file".
- **Red-proof `Q/r0`** (BASE + the head's two test files): `pk_scripts.rs:474:15 … Err value: "package-mac.sh: a failed hdiutil info when the images to detach are listed is not said (no detach was tried)"`. `pk_nsis_hooks` is ok there, because items 1, 3 and 4 pin what BASE already has. This equals the lane's red-first.
- **Mutants** (one edit each; lean profile, offline; each log has its own `Compiling coagent-app` line; the other six tests are ok in every log):
  - k1, item 1, D3: an awk line `{ $0 = $1 " " $2 " " $3 }` before pm:143. **SURVIVES.**
  - k2, item 2, K-11: pm:169's echo removed. Red, item 2's own assertion.
  - k3, item 3, K-12: ps1:101 `$code = 0`. Red, `"…(the PC guard)"`. Under AFTER-BLIND ruling 4, K-8 and K-12 are both red.
  - k4, item 4: `Pop "$CoAgentOwner"` in POSTUNINSTALL. Red at `pk_nsis_hooks.rs:299` on `"…its two writes and its one read…"`.
  - k5, item 2 / L-2, D1: `new="$(images_ours)"` between pm:171 and pm:172. Red at `pk_scripts.rs:738`, control 18's `assert_ne!`, not on a rule.
  - k6, item 2, D2: pm:42 `set -eu`. **SURVIVES.**
- The lane's count: its log `/private/tmp/p2-b22025/suite-2b.log` (read only) has 88 `red control … fired` lines and `SUITE fail=0`, with `Compiling coagent-app v0.0.1 (/private/tmp/p2-b22025/fa2b/…)`. That is as claimed.

## R. Stand-in runs (no build) [R_standin.log, rall.sh, l2world.sh, l2run.sh]
- The harness was copied after recording sha256 0309ab7b… and 9df8f22c…. Changes were written in STATUS before any run:
  - Q moved to this check.
  - Worlds g0, h and k were added; they fail info call 1, 2 or 3 after the bundler.
- 25 runs, each in its own world with target `tar get`. All 25 passed the shim check under the run's own environment, with 0 NO RUN and 0 UNEXPECTED.

| row | head, after "failed (exit 1)…" | BASE | detach calls (both) | info calls |
|---|---|---|---|---|
| e | detaching disk93; "no image … is attached" | same | disk93 | 5 |
| g | NEW; "still attached" disk93; "left alone" disk91 | no NEW (the shim's own error is the only trace) | none | 5 |
| g0 | NEW; "no image … is attached" (true) | no NEW | none | 5 |
| f | NEW; NOT known (pm:182) | NOT known only | none | 3 |
| h | detaching disk93; NOT known (pm:182) | same | disk93 | 3 |
| k | detaching disk93; "no image …"; NOT known (pm:192) | same | disk93 | 4 |
| n | "no image …" | same | none | 5 |
| s | detaching; busy, again in 10 s; -force; "could not detach"; "still attached" disk93 | same | 3 × disk93 | 5 |
| a | detaching disk93; "no image …"; "left alone" disk91 | same | disk93 | 5 |
| b | detaching disk91 (the bundler's); "no image …"; "… not attached now" disk91-foreign | same | disk91 | 5 |
| c | "hdiutil info failed (exit 1) … the bundler was not started" | same | none | 1 |

- Exit is 1 in every run.
- The mutant worlds:
  - k1 in world e: no detach, and the false line "no image this build attached … is attached" while disk93 is still attached.
  - k5 in world a: disk91, the before-record's foreign image, is detached.
  - k6 in world g: the output is BASE's.
- Real `hdiutil info` after the last run is the same as `hdiutil_0.txt`.

## W. Words (STATUS section W)
- True:
  - `package-mac.sh` :14-16, :27-32 and :137-138.
  - `pk_scripts.rs` :21-31, :149, :162, :373 and :396.
  - `pk_nsis_hooks.rs` :80, :281 and :363.
  - The script's closing lines in every head row.
- Wider than the rule:
  - `pk_scripts.rs:156` and `:361` ("captured whole … a target with a space"), shown by k1.
  - `pk_nsis_hooks.rs:13` ("any form"). Its stated limit at :15-16 (`!define`) is narrower than the gap: a macro parameter (`!insertmacro M CoAgentOwner` with `StrCpy $${V} 1`) is not caught either. This is by reading only; makensis was not run, and no product effect was found.
- MERGE-IN 5b (two lines) and 5c (BACKLOG) are true against the head and appended under `## PART 2b`.
- The C-4 text (5d) still applies: README.md:108-112 at the head is unchanged. Its lines are at :296-300, where the brief cited them before the round.

## Findings against the lane
1. **Note: `pk_nsis_hooks.rs:13-16` says more than the rule does.**
   - The comment says "(any case, any form)", and its limit names only `!define`.
   - Reproduction: by reading. `!macro M V` / `StrCpy $${V} 1` / `!macroend` + `!insertmacro M CoAgentOwner` names no `$coagentowner`.
   - Fix: drop "any form", and say "a name assembled by `!define` or a macro parameter (`$${X}`)".
2. **Note: `pk_scripts.rs:156` and `:361` say "captured whole", but the rule pins three lines, not the program around them.**
   - Reproduction: k1.
   - Fix: change the words to "the three awk lines are pinned", or widen the window (see the coordinator's 1).
3. **Note: wrong line numbers in the lane STATUS :604.** "`package-mac.sh:136-137`" should be pm:137-138, and "`:28-31`" should be pm:31-32 for the changed lines.
4. **Recorded, no rating** (AFTER-BLIND ruling 2): the first dev run's log was overwritten. The proofs it would support rest on the red-first run and the archive suite, each in its own target, and both are confirmed above.

No lane RAN claim was contradicted by my runs. Reproduced:
- The red-first message.
- The control lines word for word.
- The eleven rows at the head and at BASE.
- The scope result.
- The count of 88 in the lane's log.
- Nothing written under `/private/tmp/qa-2a-d02748` (0 files newer than 12:00).
A-6: the lane STATUS states the shim check before each of its 22 runs.

## Against the coordinator (apart)
1. **Note: item 1's ordered window (pm:143-145 as one window) does not anchor to the start of the awk program.**
   - k1 puts back K-9's effect with every rule green and the product giving a false closing line.
   - Fix: start the window at pm:142 (`hdiutil info | /usr/bin/awk -v root="$target_real/" '`), so nothing can run before the image-path line.
2. **Note: the "hdiutil info failed" lines rest on `set -o pipefail` (pm:42), and no rule pins it.**
   - This covers item 2's new line and 2a's RECORD and NOT-known lines.
   - k6 makes item 2 dead with every test green.
   - Fix: pin `set -euo pipefail` as a code line, once, before the functions.
3. **Note: ADDENDUM-1 correction 2 put the take-first block "alone" in its window, so nothing in `check()` ties the block to the loop that follows.**
   - At BASE the loop line itself named `images_new`. At the head, the tie between list and loop is held only by control 18's replacen anchor (k5 is red at ps:738, not on a rule).
   - Fix: make DETACH_LIST and DETACH_LOOP one five-line window.
4. **AFTER-BLIND section 5:**
   - 1 (target and floors): the lane's answer is recorded; I did not open its targets.
   - 2 (text only): both test files are text-only; confirmed.
   - 3 (control 18's reach): closed by my run.
   - 4 (`l2run.sh:4`): the 2a folder is untouched.
   - 5 (byte scan and licences): NOT CHECKED.
   - 6 (scope `-C`): the lane's result equals mine.
5. **Ruling 8:** the lane wrote its harness changes after its runs because the addendum arrived mid-run. That was the coordinator's timing.
6. **My own harness slip, recorded:** the comment I added to the copy of `l2run.sh` says "line 4's Q", but the Q line is now at line 5.

## For the owner
The four test pins and the new warning line in the Mac packaging script do what was ordered, and nothing outside the three allowed files changed. In every simulated failure, the script now says when it could not list the images to detach, and it never touched an image that was not its own. Two weak spots remain in how the tests guard this code. They are listed for the next round; nothing is broken today.

## NOT CHECKED
- The real `hdiutil info` format; only the stand-in was used (ruling 7).
- makensis' reading of any `$CoAgentOwner` form.
- Attack D4, a redefined `Refuse` in `package-windows.ps1` (no mutant slot left; reading only).
- The lane's byte scan and licence-free suite script, beyond the count in its log.
- Whether the lane STATUS was edited above :296 (it is not under git).
- Any PC run.
- Any build of the app or of an image.
