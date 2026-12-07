GO WITH NOTES
head 554bc49eabc366c6c7ea38e36dc463f97101fff4

# QA-PACKAGING-2C: check of round PACKAGING-2c
Seat QA-PACKAGING-2C (Opus, new, no memory), 2026-12-07 13:52-14:23 AEDT. BASE = main f7a9381fe2dd04451c3d476aaf9653a6baabd085. Q = `/private/tmp/qa-2c-d72ac8`. Evidence: `gate_packaging_2c_tests/` (MANIFEST.sha256 last). STATUS: `coagent/5_Project_History/STATUS_QA_PACKAGING_2C.md`.

## BLUF
1. The five pins hold against the mutants they were built for. On disk, k1 is red on P1 ("the path capture"), k5 on P3 ("the list and the loop") and k6 on P2 ("the shell options"). At BASE, k1 and k6 survive and k5 is caught only by control 18's `assert_ne!`. Controls 20, 21, 21d, 22, 23c, 24 and 24c were also run on disk as their own mutants, and each was red on its own message.
2. The suite at the head is green: fmt, clippy `-D warnings`, 27 `test result: ok`, `SUITE fail=0`. My count is 101 `fired` lines (88 + 13), with 36 in pk_scripts. My 36 pk_scripts lines are byte-identical to the lane's quoted list. Scope: only `pk_scripts.rs` changed, `package-mac.sh` is the same blob at BASE and head, and there is no merge.
3. All 11 blind predictions were right: 5 red, 6 survive. Together with part A, nine one-line edits of `package-mac.sh` break the product and leave every test green. Five are inside the lane's stated limits or the owner's environment. Three honest-edit gaps are against the coordinator, each Minor: `trap - EXIT` after the trap, a second assignment of `target_real` by `printf -v`, and anything in the sourced `scripts/env.sh`.
4. There is no finding against the lane above Note. Five comments or messages say more than their rule (e.g. "no other code line sets options", "set once", "kept whole"). Every lane RAN claim I re-ran held.

## Facts (section 0)
- `ls-remote origin packaging-2c main`: main f7a9381 (= BASE, not moved), packaging-2c 554bc49 (= head).
- `merge-base --is-ancestor BASE head` exit 0; `log --merges BASE..head` empty.
- Log: `554bc49 4af3930 PACKAGING-2c ADDENDUM-1: nine-function set, tighter shell options, P5 pins, words per ruling 5` and `4af3930 f7a9381 PACKAGING-2c items 1-4: pk_scripts pins images_ours whole, the shell options, list+loop, one definition each`.
- Numstat: `302	5	apps/desktop/src-tauri/tests/pk_scripts.rs`.
- The lane STATUS's last two non-empty lines are `554bc49eabc366c6c7ea38e36dc463f97101fff4` and `READY FOR QA PACKAGING-2C`.

## BLIND LIST 2C (STATUS section 1)
- **Times:** started 13:56:24; closed 14:06:38 (10 min 14 s); AFTER-BLIND first opened 14:06:38. I read only pm:42, :140-146, :166-172 and ps:47-627, located with the quoted grep (`47:use`, `48:use`, `313:fn check`, `630:fn pk_scripts`).
- **Process floor:** all 18 cells were named, with 11 mutants, and the list was not closed early. No finding.
- **Grid** (mutant, predicted, run):

| row | line before | line after | setting above | function redefined | IFS | PATH |
|---|---|---|---|---|---|---|
| pm:42 | B1 P2 / P2 | B2 survives / survives | B3 P2 / P2 | B1 P2 / P2 | B3 P2 / P2 (no IFS value changes :42 itself) | B3 P2 / P2 (`set` is a builtin) |
| pm:140-146 | B4 survives / survives | B5 survives / survives | B6 survives / survives | B5 survives / survives | B7 IFS rule / IFS rule (no unquoted expansion inside) | B8 survives / survives |
| pm:166-172 | B9 P4 / P4 | B10 P5 body / P5 body | B6 survives / survives | B9 P4 / P4 | B11 survives / survives | B8 survives / survives |

- **The mutants, as run** (one line each in `K_diffs.txt`):
  - B1: `set() { :; }` before :42.
  - B2: `builtin shopt -uo errexit` after :42.
  - B3: `PATH="/opt/homebrew/bin:$PATH" IFS=-` before :42.
  - B4: `: <<'P2C_SKIP'` before :140.
  - B5: `hdiutil ( ) { /usr/bin/true; }` after :146.
  - B6: `hash -p /usr/bin/true hdiutil` before :140.
  - B7: `IFS=/` before :140.
  - B8: `PATH="/opt/homebrew/bin:$PATH"` after :146.
  - B9: `images_new() { :; }` before :166.
  - B10: `continue` after :172.
  - B11: :167 becomes `  local d new left kept gone I\FS=/`.
- **Predictions against runs:** 11 of 11 right. No wrong prediction to record.
- **Product effect of each surviving mutant** (shown with `env -i /bin/bash` snippets, `GNU bash, version 3.2.57(1)-release (arm64-apple-darwin26)`):
  - B2: errexit is off, so a failed `check-bundle.sh` (pm:232) no longer stops the script. It then renames the image and exits 0 (REASONED from pm:232-245).
  - B4: nothing from :140 on runs, and the script exits 0 with no warning under bash 3.2.
  - B5, B6: every `hdiutil` is a no-op. Nothing is recorded or detached, and the trap reports nothing.
  - B8: `hdiutil` is looked up in /opt/homebrew/bin first.
  - B11: the loop detaches `""`, `dev` and `diskN`. The real image stays attached.

## S. Scope: PASS [S_scope.txt]
- `diff --name-only BASE...head` lists `apps/desktop/src-tauri/tests/pk_scripts.rs` only. The grep filter prints nothing (exit 1). `diff --stat BASE head -- apps/desktop/scripts/` prints nothing. The pm blob is `ee4db9f5…` at both BASE and head.
- Control 1: printf ps+pm prints the pm line.
- Control 2: `f3900ec...BASE` prints 2 names.

## T. Tests: PASS [T_h_suite.log]
- Run: `suite-nolic.sh` (sha256 94c9d924…be373, unchanged) on `Q/h`, with its own target `Q/hT`, `HOME=Q/home`, `TMPDIR=Q/tools/tmp`, and the four variables unset. One addition: `CARGO_NET_OFFLINE=true`, after the two allowed fetches.
- Build line: `Compiling coagent-app v0.0.1 (/private/tmp/qa-2c-d72ac8/h/apps/desktop/src-tauri)`. rustc 1.100.0.
- Results: 5 × `=== exit 0`, 27 ok, 0 FAILED, `SUITE fail=0`.
- **The count is mine:** 101 lines hold `fired`, per program 4/8/3/2/6/10/3/2/3/1/11/36/1/1/1/3/3/1/1/1 (STATUS T). That equals the lane's 101 and the lane's per-program list, and pk_scripts has 36.
- Line by line: the 36 pk_scripts lines are byte-identical and in the same order. Of the 101 lines, one differs: pr_refusals reports 249 vs 255 bytes. My scratch path is 3 bytes longer, and the path appears twice in that file.

## M. Mutants on disk [M_*.log, M_summary.txt, K_diffs.txt]
- **Setup:** lean profile, `--offline`, `--test pk_scripts`, an empty target per copy, and a `Compiling coagent-app` line from the copy itself in every log. `trun.sh` (sha256 70f2caac…2226) was changed at `:3` (Q) and `:18` (pk_scripts only), written in STATUS before the first run.
- **k1** (`    { $0 = $1 " " $2 " " $3 }` after pm:142): red on `"package-mac.sh: the whole images_ours function, from its definition to its closing brace, is not one window (k1) (the path capture)"`. That is P1, its own rule. At BASE (o1) it survives.
- **k5** (`  new="$(images_ours)"` before pm:172): red on `"package-mac.sh: the detach loop does not follow the list taken first (the list and the loop)"`. That is P3. At BASE (o5) it is red only at `pk_scripts.rs:738:5`, `assertion left != right failed` (control 18's anchor).
- **k6** (pm:42 `set -eu`): red on `"package-mac.sh: the first code line is not \"set -euo pipefail\", or another code line sets shell options (the shell options)"`. That is P2. At BASE (o6) it survives.
- The blind mutants: as in the grid.

## A. P2, P4, P5 (8 runs, the cap)
- **Escapes, each green:**
  - ka1 `builtin set -e +o pipe''fail` after :42 (pipefail off: k6's effect again).
  - ka2 `function /usr/bin/awk { /usr/bin/true; }` after :89. /bin/bash 3.2 runs a function named `/usr/bin/awk` in place of the file, so the absolute paths at pm:142, :150 and :172 do not protect. `defined()` reads no name at a `/`.
  - ka3 `trap - EXIT` after :217 (the trap rule reads only the first trap line).
  - ka4 `printf -v target_real '%s' /nowhere` after :216.
- **Controls on disk, each red on its own message:** ka5 = 24 "(the trap's call)", ka6 = 24c "(the target's real path)", ka7 = 23c "(the definitions and IFS)", ka8 = 21d "(the shell options)".
- **Shown by blind runs:** P4 lookup without a definition (B6 `hash -p`), IFS without the three letters (B11), a definition form the text misses (B5).
- **Limits (ps:43-46):**
  - `eval`: stated honestly. Needs a rule; pm has none, so a ban costs nothing at BASE.
  - `source`: stated, but live at pm:86, and no test reads `scripts/env.sh` (grep). Acceptable as a limit of ps, but see coordinator 3.
  - A name assembled from strings: stated honestly (B11, ka1). Needs a rule: match on the line with quotes and backslashes removed.
  - Odd spacing: stated honestly (B5). Needs a rule: match `(\s*)` after collapsing blanks.
  - Imported function, SHELLOPTS, BASH_ENV, `CARGO_TARGET_DIR`, `CDPATH`: the owner's environment. Stated honestly and acceptable. CDPATH was shown: with a relative target, `target_real` becomes two lines.
  - `local -`: acceptable and over-cautious. /bin/bash 3.2 rejects it, and in newer bash an option change still needs `set`/`shopt`.
  - `$kit` first in PATH: acceptable, but narrower than the lookup gap. B6 and ka2 replace a command with no PATH line and no definition the rule sees, and neither form is stated.

## W. Words
- **True:**
  - Header ps:35-38, and the P5 list at ps:40-42.
  - Constant comments ps:171, :179-182, :194, :205, :217, :219-220.
  - Every control comment and control message. Each fired its own phrase.
  - Lane STATUS W3: the hunks `-15 +15,2`, `-30 +31,2`, `-135 +137,2`, `-164,2 +167,6` are right.
  - The item 5 table, rows 1-6, against BASE.
- **Wider than the rule:** see lane findings 1-5.

## Findings against the lane (all Note; ruling 7 caps words at Note)
1. **Note. ps:323-325, and the P2 message at ps:337, say "no other code line sets options" / "or another code line sets shell options". The rule does not check that.**
   - Reproduction: B2 (`builtin shopt -uo errexit`) and ka1 are green.
   - Fix: use the header's exact words, "no other code line starts with `set ` or `shopt`, or names `pipefail` or `set +`". Keep "(the shell options)".
2. **Note. ps:27-28 ("the image file is kept whole … by the whole images_ours function") and ps:34 ("so no awk line runs before the image-path line") describe the result, but the window pins only text.**
   - Reproduction: ka2, B5 and B6 are each green and change what runs.
   - Fix: "the text of `images_ours` is one window; what `hdiutil` and `/usr/bin/awk` resolve to is not pinned (limits)".
3. **Note. ps:39-40, "The functions defined are exactly the nine".**
   - Reproduction: ka2 defines a tenth function named with a `/`, and it is green. That form is not among the limits.
   - Fix: add "a name holding `/`" to the limits, or let `defined()` take `/`.
4. **Note. ps:42 ("set once"), ps:522-523 and the 24c message ("target_real is not set once").**
   - Reproduction: ka4 is green.
   - Fix: "exactly one code line holds `target_real=`".
5. **Note. The P4 comment at ps:507 says "no IFS at all".**
   - Reproduction: B11 (`I\FS=/`).
   - Fix: "no code line holds the letters `IFS`", which is what the header already says.
6. **Note. Lane STATUS :57 and its item 5 table say "README.md:108". The line is `apps/desktop/README.md:108`.** This is 2B's shorthand; the root README has 33 lines.

No lane RAN claim is contradicted. These were reproduced:
- the count (101, pk_scripts 36) and every pk_scripts control line;
- the scope;
- `rustc 1.100.0`;
- BASE green under the new rules: pm is unchanged and the suite is green.

## Against the coordinator (apart)
1. **Minor (honest edit; ruling 1). P5's 24 pins the body of `on_exit`, not that it stays the EXIT trap.**
   - Reproduction: ka3, `trap - EXIT` after pm:217. Every rule is green, and a failure after the bundler detaches nothing (snippet).
   - Lane STATUS :79 answers "Above" only. ADDENDUM-1 B6 gave the form.
   - Rule for the next round: exactly one code line starts with `trap`, and it is `trap on_exit EXIT` (pm has one).
2. **Minor (honest edit; ruling 1). 24c counts `target_real=` only.**
   - Reproduction: ka4 (`printf -v target_real …` after the record) is green. The trap's lists then come back empty, and it prints "no image … is attached" falsely.
   - Rule: no code line names `target_real` except as `$target_real`/`${target_real`, other than pm:212.
3. **Minor (ruling 4). `scripts/env.sh` runs in pm's shell at pm:86, after line 42, and no test reads it.**
   - D-2: any option, definition or IFS placed there passes every rule. The lane brief :46 ("Above: comments only") is wrong for P2.
   - Proposal: add `scripts/env.sh` to `scripts()`. Apply P2's "other lines" ban and P4's definition and IFS bans to it; at BASE it passes them (grep: no `set `/`shopt` first, no `()`, no `IFS`). Pin pm:86 as the only `.`/`source` line.
4. **Note (odd form; ruling 2). B5's rule form leaves a prefix open.**
   - Reproduction: `builtin`/`command` before `set`/`shopt`. B2 turns errexit off and ka1 turns pipefail off; both are green.
   - Rule: ban the words `builtin`, `command` and `enable`; pm has none.
5. **Note (odd forms). Command lookup is not pinned.**
   - Reproduction: `hash -p` (B6), a function named `/usr/bin/awk` (ka2), a PATH line (B8, which is inside the stated limit).
   - Rule: ban `hash` and `alias`; let `defined()` read any token before `(`…`)` or after `function`, `/` included.
6. **Note (odd form). The rules read text, not shell.**
   - Reproduction: an unterminated heredoc (B4) silences the rest of the script and exits 0, with every pin still present.
   - Rule: no `<<` in pm (none at BASE).
7. **Recorded (ruling 3).** The limits `eval`, an assembled name and odd spacing need cheap rules (above). The environment limits are acceptable.

## My own process slips (recorded)
- I ran two `cd`s against "Never cd": one into Q at the head of the first facts command, and one into the evidence folder at the head of the MANIFEST command (a leftover `cd "$EV" 2>/dev/null && false`). Every path in both commands was absolute, so nothing ran or was written relative to them.
- I `rm`'d one scratch symlink of my own (`Q/tools/cargo-bin-tmp`), seconds after making it. Nothing else was removed.
- zsh's `:a` modifier broke one brief literal (`git show $HD:apps/…`). I corrected it once with braces, and it happened again once on a command of my own.
- My first STATUS draft guessed three clock times. They were corrected from the logs' `date` lines.

## For the owner
This round's test changes do what was asked: the three weak spots found last time now make the tests fail, and nothing outside the one test file changed. The tests are tripwires for honest edits, not a wall against deliberate tricks, and I found three plain edits they still miss. Each is listed with a small rule for the next round, and nothing is broken today.

## NOT CHECKED
- Controls 20b, 21b, 23, 23b and 24b were not run on disk as their own mutants (the cap). Each fired its own phrase in the in-test run.
- No run with bash other than /bin/bash 3.2.57. pm:4's `bash` is found by PATH; under bash ≥4.4, `local -` and the `name ( )` form are REASONED to behave the same.
- The real `hdiutil` was not run, nor any stand-in world: the product effects are snippets or REASONED.
- The lane's byte scan; the lane's logs in `<lb>` (only `suite-nolic.sh` was copied).
- Whether the lane STATUS was edited after it was written (it is not under git).
