RULED by the coordinator (Friday), 2026-12-11: A1 (a), A2 (a), A3 (a); drafted the same day by an in-session drafter, a second reader's corrections applied. When ruled, it is handed to the APP-NOTES seat TOGETHER WITH `B/2026-12-11_coagent_APP-NOTES_brief.md` at launch. Where this addendum and the brief differ, this addendum wins. The brief's foot sections (RULED BY THE COORDINATOR, PARALLEL SEATS, RULED AFTER THE SECOND READ) still bind everything this addendum does not replace.

# APP-NOTES ADDENDUM-1: the three launch-file changes come into the lane (L10 is no longer held)

**Base read by the drafter:** `git -C '<repo>' ls-remote origin main` printed `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` on 2026-12-11 (the brief's base). Every `path:line` below is at that SHA unless named. Product code was read with `git show` and `git grep` only. [RAN] = the drafter ran it (read verbs, or a throwaway `env -i … /bin/sh -c` probe with no file written and nothing of the repository run). [DR] = the drafter's reasoning, not run: the seat confirms it. "<source> says" = from a verdict or brief, not re-checked at main.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. `B/` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/`. `V/` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/`.

## 0. Why this addendum exists
The brief's R11 held all three changes to the bytes of the Mac launch file, because the owner had not answered N3-3. The owner has now answered, on the live board at 2026-12-11 14:37:47, choosing option (a) of the card on lower-case `anthropic_` names: "Remove them in any letter case". The option's own text on the card: "The Mac behaves as the PC does and your sentence is true letter for letter; one real launch with you at the Mac after it lands."

Each change to the launch file's bytes costs the owner one sitting at the Mac (the last real launch stands for a head only while `plan.rs` is byte-equal: `V/gate_LAUNCH_4_verdict.md:5`, G-a at `:34`). So all three changes are built in this lane, together:
- **L10 (a):** the refusal line is made exact for a name that holds byte 1;
- **L10 (b):** L-m3, the work-folder compare inside the file;
- **L10 (c):** N3-3, names beginning `ANTHROPIC_` are removed in any letter case.

The owner then makes one real launch at the Mac, after the independent check. Arranging that sitting is the coordinator's act, never the seat's.

## 1. Sentences of the brief that this addendum replaces
Brief line numbers are those of `B/2026-12-11_coagent_APP-NOTES_brief.md` as issued (63084 bytes).

| # | Brief line | The held sentence (quoted) | Replacement |
|---|---|---|---|
| 1 | 19 (section 1, "It is NOT") | "…; any byte of the Mac launch file (`launch/plan.rs` `mac_script` and `MAC_REMOVE`: L10 is HELD whole, R11)." | "…; any byte of the Mac launch file beyond the three changes of ADDENDUM-1 (L10 a, b, c)." |
| 2 | 13-17 (section 1, the promise) | (no line on the launch file) | Add a bullet: "The Mac launch file removes every variable whose name begins `ANTHROPIC_` in any letter case and the three fixed names `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in any letter case. It refuses, with an exact line, a name it cannot remove (a line break or byte 1 in the name). It refuses to start Claude Code when the folder it entered is not, by its real path, the work folder CoAgent checked (L-m3)." |
| 3 | 121 (L10) | "**L10. Launch-file bytes: HELD WHOLE this round** (R11: …). Build NONE of (a), (b), (c) below. … STATUS lists L10 as HELD (R11). For the record only: …" | The whole bullet is replaced by section 2 of this addendum. L10 is BUILT. STATUS records L10 (a), (b), (c) each as DONE with its commit. |
| 4 | 135 (L13 b) | From "the launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE`, `CLAUDE_CODE_ENTRYPOINT` and every variable whose name begins `ANTHROPIC_` in upper case (`plan.rs:213`)," to the end of the bullet, "…lets a lower-case `anthropic_` name through." (the whole span, so "in upper case" goes) | "the launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in any letter case, and every variable whose name begins `ANTHROPIC_` in any letter case. It refuses to start when such a name holds a line break or byte 1. It also refuses when the folder it entered is not, by its real path, the work folder CoAgent checked." |
| 5 | 157 (W1, what remains) | "What remains, written in the module doc and the README: a folder swapped between this check and the daemon's start, or between LAUNCH's check and Terminal's `cd`, is not caught (L-m3 is held, R11)." | "What remains, written in the module doc and the README: a folder swapped between this check and the daemon's start is not caught. A swap between LAUNCH's check and Terminal's `cd` is caught by the launch file (L10 b), which refuses. A swap after the file's compare and before Claude Code starts is not caught: Claude Code keeps the folder it was started in." |
| 6 | 189 (4.5, order of work) | "…L1, L9 last. L10 is HELD (R11): not built." | "…L1, L9, then L10 (a, b, c) LAST, after L1 and L13 (L1's sentence names the refusal prefix that L10 keeps). L10 (b)'s check-side part (section 2.2, B1) comes before L10 (b)'s file part." |
| 7 | 199 (section 5, pinned files) | "Pinned or protected files: NONE of `as_*`, `pr_*`, `wz_*` is edited. Of `pk_*`, only the one line `pk_nsis_hooks.rs:63` is edited (R9)." | Keep it, and add: "`tests/ln_mac_script.rs` pins the launch file's bytes in its own copy (`REMOVE`, `:53-66`; `expected()`, `:28-50`; `NL_REFUSAL`, `:69`). That copy is edited ONLY to the bytes ADDENDUM-1 section 2 specifies, in the same commit as `plan.rs`." |
| 8 | 239 (F1, the UNVERIFIED list) | "an UNVERIFIED list (the window; the tray; …)" | Add "the launch file in a real Terminal window (the owner's one real launch, after the check: section 5 of ADDENDUM-1)" to the list. |
| 9 | 244 (section 7, ACTS) | "- L10 is HELD (R11), so the Mac launch file stays byte-equal to the base, and the last real launch (`gate_LAUNCH_4_verdict.md:5`) still stands for the head. No real launch is asked of the owner this round. The check confirms the byte-equality: …" | "- L10 changes the launch file's bytes, so the last real launch (`gate_LAUNCH_4_verdict.md:5`) no longer stands for the head. After the independent check, the owner makes ONE real launch at the Mac, told first on the board that day (`B/2026-12-08_coagent_QA-LAUNCH-2_second-reader_findings.md:10`). The coordinator arranges it; the seat never starts a real launch. The check confirms that `plan.rs` changed only inside `mac_script`, `MAC_REMOVE`, their doc lines and the module doc (plus L11 N-3's lines in `pc_plan`)." |
| 10 | 284 (RULED, R11; line 258 holds only R11's options and stays as the record) | "**R11: the owner has NOT answered N3-3.** So all three changes to the launch file's bytes are HELD for a later round: … Build none of them. The README sentence of L13 (b) says that lower-case `anthropic_` names pass. The N3-3 question goes to the owner on a card; …" | "**R11 (a), after the owner's answer of 2026-12-11 14:37:47:** all three changes to the launch file's bytes are built in this lane, as ADDENDUM-1 section 2 specifies. Followed by ONE real launch with the owner at the Mac after the check." |
| 11 | 265 (OWNER items, N3-3) and 289 ("OWNER items: N3-3, by card. Nothing is built behind it this round.") | (the question and its default) | "**N3-3: ANSWERED by the owner, option (a), 'Remove them in any letter case'.** Built as ADDENDUM-1 section 2.3. No owner item is open for this lane." |

The other uses of "held" in the brief (lines 52, 57, 67, 68, 71, 74, 80, 87, 109, 174, 248, 260) are about a held daemon or relay, U1, or WIZARD R5. They are not about the launch file, and they are unchanged.

## 2. The three changes, exactly

### 2.0 What the file does at the base (read at `d3f9f3f`)
- `mac_script` (`launch/plan.rs:237-269`) writes: `#!/bin/sh`, one comment line, then `cd -- '<ws>' || exit 1` (`:258-260`). Next comes `MAC_REMOVE` (`:261`, its text at `:213`), then the quoted `claude` and its arguments.
- `MAC_REMOVE` (`plan.rs:213`), as the shell reads it:
```sh
# Claude Code gets this shell's variables except CLAUDE_CONFIG_DIR, CLAUDECODE,
# CLAUDE_CODE_ENTRYPOINT and every ANTHROPIC_* variable. No name or value is run.
set -f
IFS='
'
set --
if [ -n "$(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\n\0' '\001\n' | LC_ALL=C /usr/bin/sed -n 's/^\(ANTHROPIC_[^=]*\)=.*/\1/p' | LC_ALL=C /usr/bin/tr -dc '\001' | LC_ALL=C /usr/bin/tr '\001' x)" ]; then
  echo 'CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove.' >&2
  exit 1
fi
for n in $(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\n\0' '\001\n' | LC_ALL=C /usr/bin/sed -n 's/^\(ANTHROPIC_[^=]*\)=.*/\1/p'); do
  set -- "$@" -u "$n"
done
exec /usr/bin/env -u CLAUDE_CONFIG_DIR -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT "$@" 
```
- **How names are listed (the method to extend).**
  - `env -0` prints NUL-ended records. `tr` turns each newline into byte 1 and each NUL into a newline, so every record is one line and no value can start a line.
  - `sed -n 's/^\(PREFIX[^=]*\)=.*/\1/p'` prints the text before the first `=` of each record that begins with the prefix, and nothing else.
  - The `for` loop splits on newlines only (`IFS` is a newline, `set -f` turns globbing off). Each name becomes ONE `-u` argument of `/usr/bin/env`.
  - Nothing is evaluated: no `eval`, no `unset`, and no name is ever text the shell parses.
  - The refusal block runs first. Its first three stages are byte-equal to the loop's. It keeps only the byte-1 characters of the listed names, so it fires when a name held a newline (now byte 1) or a real byte 1.
- **Capitals only today.** The prefix in the BRE is the literal `ANTHROPIC_`, so `anthropic_x` and `Anthropic_Api_Key` reach the window (`V/gate_LAUNCH_3_verdict.md:47-48`, rows lc1 and lc2). The three fixed names are removed by exact `-u NAME` only (`plan.rs:213`, last line).
- **The PC folds case.** `never_passed` (`plan.rs:113-117`) upper-cases the name with `to_ascii_uppercase`. It refuses an equal one of `NEVER_PASS` (`:109`) and a name that starts with `NEVER_PASS_PREFIX` = `ANTHROPIC_` (`:111`). `ln_pc_plan.rs:136-140` seeds `Claude_Config_Dir`, `claude_code_entrypoint` and `anthropic_base_url` and asserts that none of them passes (`:73-78`).
- **The shell.** `/bin/sh` on the drafter's Mac is `GNU bash, version 3.2.57(1)-release` [RAN `/bin/sh --version`]. It passes names that are not identifiers into a child's environment: `ANTHROPIC_star*`, `anthropic_sp ace`, `anthropic_<0xff>` and `ANTHROPIC-X` all reached `/usr/bin/env` [RAN, an `env -i` probe]. QA-LAUNCH-3 says the same for a newline name (`V/gate_LAUNCH_3_verdict.md:123`).

### 2.1 L10 (a): the refusal line, exact for byte 1
- **Source:** `V/gate_LAUNCH_3_verdict.md:41` (row x3, `ANTHROPIC_A<0x01>B` refused with "the same line", graded "'line break' inexact: known") and `:100`. The doc already says it (`plan.rs:209-212`).
- **Before (`plan.rs:213`):** `echo 'CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove.' >&2`. The line says the variable holds a line break, not its name, and it says nothing of byte 1.
- **After:** `echo 'CoAgent did not start Claude Code: the name of a variable that begins ANTHROPIC_, in any letter case, holds a line break or byte 1, which CoAgent cannot remove.' >&2`. The drafter's wording, ruled (A2 a). Binding on any wording:
  - it begins with exactly `CoAgent did not start Claude Code: ` (L1's sentence names that prefix: brief line 112);
  - it is plain ASCII;
  - it holds no `'` (it sits inside single quotes);
  - it is one line.
- **The refusal is not weakened:**
  - it stays the FIRST thing after `set --` and before the loop;
  - it still keeps only byte-1 characters of the listed names (`tr -dc '\001'`, then `tr '\001' x`);
  - it still `exit 1`s before `exec`;
  - its first three stages stay byte-equal to the loop's (section 2.3 changes both the same way).
- **Docs:** `plan.rs:209-212` gets the new line's sense ("in any letter case"). Test constant: `NL_REFUSAL` (`ln_mac_script.rs:69`) becomes the new line, under a new name such as `NAME_REFUSAL`, because it now covers byte 1 too.

### 2.2 L10 (b): L-m3, the work folder compared inside the file
- **Source:** `V/gate_LAUNCH_verdict.md:349-351` (attack SX at `:112`; `:310`): "the work folder swapped for a link between the start's check and the window's `cd` (SX): the window's real folder is not the gate's `--workspace`. Fix: in the file, `cd -P` and compare `pwd -P` with the literal before `exec`; refuse on a difference."
- **Before (`plan.rs:258-260`):** `cd -- '<ws>' || exit 1`, where `<ws>` = `sh_quote(work_dir)` (`:215-228`). A link made after the check is followed.
- **After:** `mac_script` writes, in place of that one line:
```sh
cd -P -- '<ws>' || exit 1
if [ "$(/bin/pwd -P)" != '<ws>' ]; then
  echo 'CoAgent did not start Claude Code: the work folder is no longer the folder CoAgent checked (it was replaced by a link or moved). Press Check again.' >&2
  exit 1
fi
```
  - Both `'<ws>'` are the same `sh_quote` word.
  - `$(…)` would strip a trailing newline. No path holds one, because `mac_script` refuses any control character (`plan.rs:243-245`).
  - `<ws>` is absolute (`:246-248`), so it begins with `/`, and `[` never reads it as an option.
  - If `/bin/pwd` fails, the comparison is with the empty string and the file refuses: it fails closed.
  - The refusal line is the drafter's wording, ruled (A2 a). It has the same binding as 2.1: the prefix, ASCII, no `'`, one line. Put it in one `pub const` beside `MAC_REMOVE` (for example `MAC_MOVED_LINE`); the test keeps its own copy.
  - `cd -P --` under bash 3.2's `sh` mode, and under dash or zsh if `/private/var/select/sh` points there, is NOT ESTABLISHED (neither the drafter nor the second reader could run it). Every row of `names()` (`ln_mac_script.rs:96-120`) runs the file through it. The `-lead` row does not test a leading dash, because `<ws>` is absolute and begins with `/`. If the rows fail at the `cd` line, `STOP Q<n>`.
- **B1. The check refuses first what the file would refuse (binding; ruled A3 a).**
  - The file compares the PHYSICAL path with the saved literal.
  - Today the check refuses only a LAST part that is a link (`launch/mod.rs:340-353`, `symlink_metadata`). A saved folder with a link in a FOLDER part (for example `/tmp/x`, where `/tmp` is a link to `/private/tmp` [RAN `realpath /tmp`]) passes the check. So would a saved spelling that differs from the disk's in letter case or Unicode form. The new file would then refuse at EVERY start, inside the window.
  - So, ON THE MAC ONLY, `work_folder_part_of` (`launch/mod.rs:325-358`, OWNED) refuses when `fs::canonicalize(w)`'s bytes differ from `w`'s bytes. Gate it as `plan_part` gates the launch folder (`Os::HOST == Os::Mac`, `launch/mod.rs:434`). Why only the Mac: `gather` runs this part on both systems (`launch/mod.rs:466-468`); on the PC there is no launch file and no compare, and `fs::canonicalize` returns a `\\?\` form whose bytes never equal the saved text, so B1 there would refuse every folder.
  - Put the compare in ONE pure function that takes the system as an argument (the name is the seat's, for example `real_path_refusal(os, saved, real) -> Option<String>`). A pure row shows `Os::Windows` gives no refusal. `work_folder_part_of`'s signature does NOT change: WIZARD's `tests/wz_folders.rs:92` (on `wizard` at `00e5f63`) calls it as it is.
  - Order (binding): B1 runs AFTER L8's four causes (not a full path, a control character, not a folder that exists, a link at the last part) and after W1's classes, so each of those keeps its own sentence. A last-part link still says "is a link", never B1's sentence. B1 never canonicalizes a relative path. If `fs::canonicalize` fails on a folder that passed those, the part is Blocked (fail closed) with B1's sentence, without a real path.
  - B1's sentence names both spellings, so the owner can choose or type the real one (whether the screen-3 picker returns the real spelling is NOT ESTABLISHED). For example: "The work folder <saved> is not written as its real path, <real> (a link or a different spelling on the way); choose it again on screen 3 by its real path." The saved path has no control character by then. The real path comes from the disk and may hold one: show it the way L8 shows such a path.
  - The service's start is NOT changed by B1 (A3 ruled (a); option b is for W1's next round, and the check notes it).
  - No product writes `settings.json` at the base (brief line 159), so no owner is locked out by B1.
- **What remains (doc lines in `plan.rs` and the README):**
  - A folder swapped AFTER the file's compare and before Claude Code starts is not caught. Claude Code keeps the folder it entered, whose path then may no longer be the gate's.
  - A swap to a different REAL folder at the same path passes. That is correct for the gate, which matches the literal path (`launch/mod.rs:341`).
- **Docs:** `plan.rs:4-11` (the module doc's Mac bullet: "changes to the work folder" becomes "changes to the work folder by its real path and refuses if that is not the checked path") and the `mac_script` doc (`:235-236`).

### 2.3 L10 (c): N3-3, names beginning `ANTHROPIC_` removed in any letter case
- **Source:** `V/gate_LAUNCH_3_verdict.md:127`, `:143`; `V/gate_LAUNCH_4_verdict.md:59`; the owner's answer (section 0).
- **The exact rule (binding):** a variable is removed when its name begins with the ten bytes `A N T H R O P I C _`, each of the nine letters in either ASCII case, followed by the underscore, then anything or nothing up to the first `=`.
  - Removed: `ANTHROPIC_X`, `anthropic_x`, `Anthropic_Api_Key`, `aNtHrOpIc_`, and the bare prefix in any case.
  - Kept: `ANTHROPICS`, `ANTHROPIC` and `anthropic` (no underscore), `MY_ANTHROPIC_KEY`, `NOT_ANTHROPIC_X`, `XANTHROPIC_A`, `ANTHROPIC-X` (a hyphen, not an underscore).
  - Only ASCII letters fold. A look-alike such as `ANTHROPİC_X` (U+0130) is NOT removed. That equals the PC's `to_ascii_uppercase` (`plan.rs:115`).
- **Method (binding):** extend the method the file already uses. In BOTH `sed` programs (the refusal's and the loop's), replace the literal `ANTHROPIC_` with the bracket form:
```
[Aa][Nn][Tt][Hh][Rr][Oo][Pp][Ii][Cc]_
```
  So each program reads `LC_ALL=C /usr/bin/sed -n 's/^\([Aa][Nn][Tt][Hh][Rr][Oo][Pp][Ii][Cc]_[^=]*\)=.*/\1/p'`.
  - Bracket expressions under `LC_ALL=C` match single bytes exactly and depend on no locale.
  - Do NOT use sed's `I` flag. The drafter's macOS `man sed` documents it (`:321` of the rendered page [RAN]), but it is not POSIX, its folding depends on the sed build and locale, and a check could not read the rule off the file's bytes.
  - No `eval`, no `unset "$n"`, no `case` on a name, and no shell lower-casing (`tr` over a name, `${n,,}`). Each name still reaches `env` only as one `-u` argument word.
- **What happens to names with odd bytes:**
  - A name holding a newline or byte 1 that begins the prefix in any case is refused by the block of 2.1, now case-blind as well.
  - Names holding a space, tab, `*`, `$(`…`)`, a quote or bytes 0x80-0xFF are removed. The loop splits on newline only and globbing is off. `sed`, under `LC_ALL=C`, treats those bytes as plain bytes.
  - The drafter's probe: under `/bin/sh` with the bracket form, `ANTHROPIC_star*`, `anthropic_sp ace`, `anthropic_<0xff>` and `anthropic_t<TAB>ab` were all absent from the child's environment, and `ANTHROPIC-X` was kept [RAN, `env -i`, no file].
  - `=` cannot be in a name. NUL cannot be in a record.
- **The comment lines written into the file** (`plan.rs:213`, the two `#` lines) end "every ANTHROPIC_* variable, in any letter case. No name or value is run."
- **Docs:**
  - `plan.rs:16-19` (module doc): "every `ANTHROPIC_*` name" becomes "every name beginning `ANTHROPIC_`, in any letter case, on both systems".
  - `plan.rs:107-108`: the doc of `NEVER_PASS` says the Mac file applies the same rule.
  - `plan.rs:202-212`: the `MAC_REMOVE` doc.
- **A1 (ruled a): the three fixed names in any letter case too.**
  - Today the Mac removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` by exact name only (`plan.rs:213`). The PC folds case for them (`plan.rs:116`, `ln_pc_plan.rs:136-138`). The card's option text says "The Mac behaves as the PC does".
  - Both `sed` calls take three more expressions, so the two pipelines stay byte-equal up to the `tr -dc`:
```
-e 's/^\([Cc][Ll][Aa][Uu][Dd][Ee]_[Cc][Oo][Nn][Ff][Ii][Gg]_[Dd][Ii][Rr]\)=.*/\1/p'
-e 's/^\([Cc][Ll][Aa][Uu][Dd][Ee][Cc][Oo][Dd][Ee]\)=.*/\1/p'
-e 's/^\([Cc][Ll][Aa][Uu][Dd][Ee]_[Cc][Oo][Dd][Ee]_[Ee][Nn][Tt][Rr][Yy][Pp][Oo][Ii][Nn][Tt]\)=.*/\1/p'
```
  - The existing prefix expression also becomes `-e '…'`.
  - These match the WHOLE name, anchored by `=`, so `CLAUDE_CONFIG_DIRX` and `MY_CLAUDECODE` are kept [RAN: a `printf | sed` probe printed exactly `claude_config_dir`, `ClaudeCode`, `claude_code_entrypoint`, `anthropic_a`].
  - After the first `s///p` the pattern space holds no `=`, so a second expression cannot match it again.
  - Keep the literal `-u CLAUDE_CONFIG_DIR -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT` on the `exec` line unchanged. A name named twice by `-u` is harmless [DR].
  - **Ruled (a).** It costs nothing in sittings (the same byte change), and the card promised PC behaviour.

### 2.4 The shell text after all three (with A1 = a), between the comment line and the `claude` word
```sh
cd -P -- '<ws>' || exit 1
if [ "$(/bin/pwd -P)" != '<ws>' ]; then
  echo '<MOVED line, 2.2>' >&2
  exit 1
fi
# Claude Code gets this shell's variables except CLAUDE_CONFIG_DIR, CLAUDECODE,
# CLAUDE_CODE_ENTRYPOINT and every ANTHROPIC_* variable, in any letter case. No name or value is run.
set -f
IFS='
'
set --
if [ -n "$(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\n\0' '\001\n' | LC_ALL=C /usr/bin/sed -n -e '<P>' -e '<C1>' -e '<C2>' -e '<C3>' | LC_ALL=C /usr/bin/tr -dc '\001' | LC_ALL=C /usr/bin/tr '\001' x)" ]; then
  echo '<NAME line, 2.1>' >&2
  exit 1
fi
for n in $(/usr/bin/env -0 | LC_ALL=C /usr/bin/tr '\n\0' '\001\n' | LC_ALL=C /usr/bin/sed -n -e '<P>' -e '<C1>' -e '<C2>' -e '<C3>'); do
  set -- "$@" -u "$n"
done
exec /usr/bin/env -u CLAUDE_CONFIG_DIR -u CLAUDECODE -u CLAUDE_CODE_ENTRYPOINT "$@" 
```
- `<P>` = `s/^\([Aa][Nn][Tt][Hh][Rr][Oo][Pp][Ii][Cc]_[^=]*\)=.*/\1/p`. `<C1>`-`<C3>` are 2.3's three (A1 ruled (a): they are in the file).
- The drafter ran the ANTHROPIC half of this text (without the C expressions and without the compare) under `/bin/sh` through `env -i` [RAN]:
  - mixed and lower-case names and the bare prefix were removed; `ANTHROPICS`, `MY_ANTHROPIC_KEY` and `anthropic` were kept (exit 0);
  - `anthropic_nl<LF>x` was refused (exit 1);
  - `Anthropic_a<0x01>b` was refused (exit 1);
  - a value `a<LF>anthropic_z=1` was kept whole.
- These probes are no substitute for the seat's tests.

## 3. Tests (all `ln_`, OWNED; throwaway scratch only)
**Where and how.**
- Every row runs `/bin/sh <file>` with `env_clear()`, `PATH=/usr/bin:/bin` and `HOME=/nonexistent-home`, against the stand-in `claude` (`ln_support::standin_claude`, `tests/ln_support/mod.rs:60-69`), in folders from `ln_support::fresh` under `COAGENT_TEST_SCRATCH`. This is the existing pattern (`ln_mac_script.rs:122-143`).
- No real `claude`, not even `--version`; no `open`; no Terminal; no process-wide variable; nothing under the real home.
- Each new row prints what `/bin/sh` is (where `/private/var/select/sh` points: bash, dash or zsh) and the locale it sets. Only bash passes a name that is not an identifier into the file. Under dash or zsh the shell itself drops a name holding a line break, byte 1, a space, a tab, `*` or `-`, so it is removed with no refusal (second reader [RAN] under all three). N3, N4, N5 and the existing newline row prove the refusal only where N3's probe shows the shell passes the name. Where the shell does not pass it, the row says "not passed by this shell" and asserts the name absent; it never reports a refusal it did not see.
- N2 also sets a KEPT variable `TRY_LC_LINE` whose value is `a<LF>anthropic_smuggled=1<LF>Anthropic_Fake=2`, and a real `anthropic_real` in the same run. `TRY_LC_LINE` arrives unchanged, `anthropic_real` is absent, and the exit is 0 (a value line is never taken for a name).
- Each new row is red before its code, OR it carries a red control inside, planted in a COPY of the file text (as `ln_mac_script.rs:273-314` do), whose firing is printed as `red control … fired`.

**Edits to existing tests.**
- `ln_mac_script.rs`:
  - `REMOVE` (`:53-66`) and `expected()` (`:28-50`, the `cd` line and the new compare block) become the new bytes. `assert_eq!(MAC_REMOVE, REMOVE)` (`:216`) and the per-row byte compare (`:224-229`) stay.
  - `env_ok`'s rule (`:178`) becomes case-blind: `k.to_ascii_uppercase().starts_with("ANTHROPIC_")`. If A1 = a, `REMOVED`'s check (`:173-176`) also compares the three names without case.
  - The doc header (`:1-13`) says what the file now does.
  - L2's change (clear `rec/env` before red control 3) still applies.
- `ln_mac_start_standin.rs:66-69`: the name check becomes case-blind. Note: that row's window gets only `MAC_PASS` names from the opener (`plan.rs:337`), so it cannot prove removal. The proof rows are in `ln_mac_script`.
- `ln_mac_start_standin.rs:47` (the owner's sentence) is NOT changed (section 4).

**New rows** (in `ln_mac_script.rs`, or a new `tests/ln_mac_names.rs`; the seat chooses and says which):

| Row | Property | Assertion | Red control (in a copy) |
|---|---|---|---|
| N1 | Lower and mixed case removed | The parent env holds `anthropic_x`, `Anthropic_Api_Key`, `aNtHrOpIc_` (bare prefix) and `ANTHROPIC_UP`. Exit 0. None is in the stand-in's `env -0` record (exact byte names, case-blind check too). | Both `sed` programs reverted to the literal `ANTHROPIC_`: `anthropic_x` arrives, and `env_ok` fires. |
| N2 | Unrelated names kept | The same run also holds `ANTHROPICS`, `ANTHROPIC`, `anthropic`, `MY_ANTHROPIC_KEY`, `XANTHROPIC_A`. Each arrives with its value unchanged. | The underscore dropped from the bracket form (`…[Cc][^=]*`): `ANTHROPICS` and `anthropic` are removed, and the kept check fires. (Do NOT use "the `^` dropped" as this control: without `^`, `MY_ANTHROPIC_KEY` yields `-u ANTHROPIC_KEY`, which still keeps `MY_ANTHROPIC_KEY`, so it would not fire [DR].) |
| N3 | Odd-byte names removed, nothing run | Names `ANTHROPIC_star*`, `anthropic_sp ace`, `anthropic_t<TAB>ab`, `anthropic_<0xff>` and `Anthropic_$(touch <planted>)` are all absent. `<planted>` does not exist. Before the row, a control probe runs `/bin/sh -c /usr/bin/env -0` with the same parent env and PRINTS which of those names the shell passes (the drafter saw all of them pass under bash 3.2). A name the shell drops is reported "not passed by this shell", never counted as proof. | As N1 (the capitals-only copy lets the lower-case ones through). |
| N4 | Lower-case newline name refused | `anthropic_nl<LF>x`: exit 1; stderr EXACTLY the NAME line plus `\n`; `rec/args` and `rec/env` (cleared first) absent; nothing planted. | Only the refusal block's `sed` reverted to capitals: exit 0 and the name reaches the window, so the exit-1 assertion fires. |
| N5 | Byte-1 name refused, exact words | `ANTHROPIC_A<0x01>B` and `anthropic_a<0x01>b`, each in its own run: exit 1, stderr EXACTLY the NAME line. | A copy with the base's old line: the stderr compare fires. |
| N6 | The newline refusal not weakened | The existing row `ANTHROPIC_NL<LF>X` (`:255-271`) stays, with the new line. Red control 3 (`:303-314`) stays. Plus a text assertion that the refusal pipeline and the loop pipeline are byte-equal from `/usr/bin/env -0` to the end of the `sed` call (extract both from `MAC_REMOVE`). | Red control 3 itself. For the text assertion, a copy with one pipeline's `sed` changed must fail it. |
| N7 | (if A1 = a) Fixed names in any case | `claude_config_dir`, `ClaudeCode`, `claude_code_entrypoint` absent; `CLAUDE_CONFIG_DIRX`, `MY_CLAUDECODE` kept. | A copy without `<C1>`-`<C3>`: `claude_config_dir` arrives. |
| N8 | Equal to the PC rule | One table of names (every name of N1-N3 and N7 that is an identifier, plus `ANTHROPİC_X`). For each name, the test's OWN rule function (written out in the test, ASCII fold, prefix plus the three whole names if A1 = a) equals `plan::never_passed(name)`, AND equals "absent after a file run". | The test's rule with case folding removed must DISAGREE with `never_passed` on `anthropic_x`, which proves the table discriminates. |
| M1 | L-m3: a swap is refused | Write the file for a real work folder `W`. Then rename `W` away and put a link at `W`'s path pointing to another real folder `W2` (the SX attack, `V/gate_LAUNCH_verdict.md:112`). Run: exit 1; stderr EXACTLY the MOVED line; the stand-in did not run; `W2` unchanged. | The compare block cut from a copy: exit 0, and the stand-in records `pwd` = `W2`'s real path, so the "did not run" assertion fires. |
| M2 | L-m3: no false refusal | Every existing row of `names()` (`ln_mac_script.rs:96-120`: quote, `$HOME`, backquote, `-lead`, NFC `café` and NFD `café`, emoji, 200 bytes) still runs to the stand-in with `pwd` byte-equal (`:239-241`). | A copy whose compare literal gets a trailing `/`: every row refuses, so the row fires. |
| M3 | B1: the check refuses a non-real path | A pure `ln_check_states` row. A work folder reached through a link in a FOLDER part (`<d>/lnk/w`, with `lnk` a link to a real folder): Blocked with B1's sentence. The same folder by its real path: OK. | B1's test removed in a copy of the function's logic, or the row's expected sentence swapped: the row fires. |
| M4 | B1: letter case and Unicode form | (i) A saved spelling differing only in case, where the scratch disk is case-insensitive: Blocked by B1. The row PRINTS whether the disk is case-insensitive, and is SKIPPED (said so) if not. (`realpath(3)` returned the disk's case for `/volumes/laptop-dev` and `/users` [second reader RAN].) (ii) A folder created with an NFD name and saved in NFC (and the reverse): Blocked by B1, or the panel and the file both run. In both cases, if `fs::canonicalize` returns the saved bytes (so B1 passes), run the file too. If the panel says OK while the file refuses: `STOP Q<n>`. | As M3. |
| M5 | B1 and the file agree on the system's other spelling | Save the scratch work folder as `/System/Volumes/Data` followed by its real path. `/private/tmp` and `/System/Volumes/Data/private/tmp` are one folder with the same device and inode, and `realpath` keeps either spelling as given [second reader RAN `stat`, `/bin/realpath`]. Print what the panel says and what the file does, run with the stand-in. Pass when the panel refuses, or both run. If the panel says OK and the file refuses (a lockout), B1 also refuses every saved folder whose text begins `/System/Volumes/`, with B1's sentence (inside OWNED, no STOP), and the row asserts that. | B1's `/System/Volumes/` refusal (if added) cut from a copy of the function: the row fires. |
| N9 | Removal holds in the owner's locale | The parent env also holds `LANG=en_US.UTF-8` and `LC_ALL=en_US.UTF-8`, and a KEPT variable whose value holds byte 0xFF, named to sort first (for example `AAA_COAGENT_BYTES`). A real Terminal window normally runs in a UTF-8 locale; every other row runs in the C locale, where dropping `LC_ALL=C` changes nothing. Assert: `anthropic_x` and `ANTHROPIC_UP` absent, the 0xFF value unchanged, exit 0. The row first checks that the locale exists (`locale -a`) and is SKIPPED, said so, if not. | A copy with every `LC_ALL=C ` dropped from `MAC_REMOVE`: `tr` stops at the byte ("Illegal byte sequence"), and `anthropic_x` and `ANTHROPIC_UP` arrive with exit 0. The second reader ran exactly this through `env -i`. |

**Scratch.** `ln_support::base()` (`ln_support/mod.rs:18-25`) gets one assertion with a clear message: the scratch folder's real path equals its spelling. That makes M2 and every launch row fail loudly, not silently, on a scratch with a link in it (for example `/tmp/...`). The README's test block already uses `/private/tmp/<folder>` (`README.md:104`, `:110`): add one sentence that `COAGENT_TEST_SCRATCH` must be a real path, with no link in it.

**Source scan (cheap):**
- `MAC_REMOVE` contains no `eval` and no `unset`;
- the bracket form, built in the test from `NEVER_PASS_PREFIX` letter by letter (`[Aa]…_`), occurs in `MAC_REMOVE` exactly twice;
- every `/usr/bin/tr` and `/usr/bin/sed` in `MAC_REMOVE` (four `tr` and two `sed`) is written right after `LC_ALL=C ` (finding 2 of the second read: without it, one byte above 0x7F in any value under a UTF-8 locale stops the pipe and nothing is removed);
- red control: a planted copy with one occurrence fails.

**The suite:** as the brief's section 5 (line 208), whole, at the head. Report the new rows' `red control … fired` lines by name.

## 4. The sentence on the Start Claude panel
- **Quoted from the code:** `launch/words.rs:24`, `TRUST_TEXT`: "CoAgent starts your own Claude Code with your own settings, from Claude Code's default settings folder, and with CoAgent's add-on; CoAgent leaves out CLAUDE_CONFIG_DIR and every ANTHROPIC_ variable. Claude Code itself may ask its own questions in the window (the first time, whether you trust this folder) and may update its own settings and files." It is pinned word for word at `ln_mac_start_standin.rs:47`.
- **After this addendum it is true letter for letter, and NO word changes:**
  - "every ANTHROPIC_ variable": every name beginning `ANTHROPIC_` in any letter case is removed on the Mac (2.3), as on the PC (`plan.rs:116`).
  - A name the file cannot remove makes it refuse, and then nothing starts. The brief's L1 adds a separate sentence after this one saying so (brief line 112). L10 (b)'s refusal begins with the same prefix, so L1's sentence covers it too.
  - "leaves out CLAUDE_CONFIG_DIR": true as written. On the Mac a name spelled in other letters is a different variable, and with A1 = a it is removed as well.
  - The owner's own reading on the card ("your sentence is true letter for letter") is met.
- `TRUST_TEXT` stays byte-equal, and so does the literal at `ln_mac_start_standin.rs:47`. A change to either is `STOP Q<n>`.
- Nothing here is FOR THE COORDINATOR.

## 5. What the independent check, and then the owner's one real launch, must look at
**For the later check brief (the check, in a throwaway home, before the owner's sitting):**
1. `git diff d3f9f3f…<head> -- apps/desktop/src-tauri/src/launch/plan.rs`: the changes are only in `mac_script`, `MAC_REMOVE`, their docs, the module doc, one new const for the MOVED line, and L11 N-3's lines in `pc_plan`. `never_passed`, `NEVER_PASS`, `PC_PASS`, `pc_env` and `pass_list` are byte-equal.
2. Re-run QA-LAUNCH-3's rows against the new file (`V/gate_LAUNCH_3_verdict.md:36-48`):
   - x2, x3, x5 and x8 refuse, with the NEW exact line;
   - x6 and x7 pass;
   - lc1 (`anthropic_nl<LF>x`) is now REFUSED;
   - lc2 (`anthropic_x`) is now REMOVED.
   Plus the kept names of N2 and an odd-byte name of N3. Plus the same rows with `LANG` and `LC_ALL` set to `en_US.UTF-8` and a 0xFF value (N9), and the planted copy without `LC_ALL=C`, which must let `anthropic_x` through (this proves the row discriminates). Record what `/bin/sh` is (`ls -l /private/var/select/sh`).
3. The SX attack (`V/gate_LAUNCH_verdict.md:112`) now gives exit 1, with the MOVED line, and no stand-in run.
4. A work folder with a link in a folder part, and (on a case-insensitive disk) a case-only difference: the panel refuses (B1), so the file never meets them.
5. The two `sed` pipelines are byte-equal; no `eval`; no `I` flag.
6. The panel sentence (`words.rs:24`) is byte-equal and true, clause by clause (as `V/gate_LAUNCH_4_verdict.md:59`).
7. The plain-words section for the owner says what changed in the window.

**For the owner's ONE real launch at the Mac (after the check; told first on the board that day):**
1. A Terminal window opens, and Claude Code starts in the work folder. The window shows NO line beginning "CoAgent did not start Claude Code". (The file now checks the folder's real path in a real Terminal shell for the first time. This is the step most at risk.)
2. Exactly one new Claude Code process. Its working folder is the plan's work folder.
3. Its environment holds none of `CLAUDE_CONFIG_DIR`, `CLAUDECODE` or `CLAUDE_CODE_ENTRYPOINT`, and no name beginning `ANTHROPIC_` in ANY letter case. Ordinary names (`PATH`, `HOME`, `TERM`) are present, and the count is close to the last launch's 27 names (`V/gate_LAUNCH_3_verdict.md:115`). Names only, never values.
   - The method (the check writes it out exactly; NOT ESTABLISHED on this macOS that `ps -E` shows another process's environment): `ps -wwE -o command= -p <pid>` piped at once into `/usr/bin/grep -o -E '(^| )[A-Za-z_][A-Za-z0-9_]*='`. Only names reach the screen, and the class lines are COUNTED (`/usr/bin/grep -c -i -E '^ ?(anthropic_|claude_config_dir=|claudecode=|claude_code_entrypoint=)'`), never printed raw.
   - Positive control: the same counts on the window's login shell (the Claude process's parent pid), which still holds the unremoved environment. A name present in both (`PATH`) is counted in both.
   - A value that itself holds ` X=` can add a false name. A non-zero count for Claude is looked at by name only, with the owner.
4. The launch file on disk is byte-equal to the plan.
5. The app's answer is the prefix, the owner's sentence, then L1's sentence.
6. The same before/after records of the owner's Claude Code folders as the last launch (`V/gate_LAUNCH_3_verdict.md:117`).
7. What the sitting CANNOT show: the owner's login shell holds no lower-case `anthropic_` variable, and nobody edits the owner's shell files to make one. That property rests on the tests and the check (N1, N4, N5), and the check's plain words should say so.

## 6. The PC half: what must stay equal
- The PC code is unchanged by this addendum: `never_passed` (`plan.rs:113-117`), `NEVER_PASS` / `NEVER_PASS_PREFIX` (`:107-111`), `pass_list` (`:147-172`), `pc_env` (`:175-177`), `pc_version_env` (`:198-200`). `ln_pc_plan.rs:68-82` and `:131-154` stay byte-equal.
- The Mac file's rule must equal `never_passed` for every name:
  - ASCII-only case folding;
  - the prefix `ANTHROPIC_` with its underscore;
  - the three names as whole names (if A1 = a; if A1 = b, the README says the Mac file folds case for the prefix only).
  N8 is the test that holds the two equal.
- The PC answer (`launch/mod.rs:769-773`) is unchanged.
- The Mac opener's and version run's environment (`pass_list(…, &MAC_PASS, false)`, `plan.rs:183`, `:337`) already filter through `never_passed` and are unchanged.

## 7. Files, STOP and order
- **Every change is inside the brief's OWNED list:**
  - `launch/plan.rs`, `launch/mod.rs` (B1 in `work_folder_part_of`);
  - `tests/ln_mac_script.rs`, `tests/ln_mac_start_standin.rs`, `tests/ln_check_states.rs`, `tests/ln_support/mod.rs`, and optionally a new `tests/ln_mac_names.rs`;
  - `apps/desktop/README.md` (L13 b's sentence, the scratch sentence, the "what remains" lines).
  - `launch/words.rs` is NOT edited for L10.
- **STOP (`STOP Q<n>`, as the brief's section 6):**
  - a change needed outside OWNED (for example `settings.rs`, or the service's start, for B1);
  - `TRUST_TEXT` or `ln_mac_start_standin.rs:47` needing a change;
  - WIZARD's pinned texts (`launch/words.rs` `NO_WORK_FOLDER_TEXT`, `ADDON_ABSENT_TEXT`) needing a change;
  - `cd -P --` failing on any row of `names()`;
  - M4's panel OK while the file refuses;
  - any existing `ln_` row turning red because of the compare, that a real-path scratch does not cure;
  - any real launch, real `claude`, Terminal or `open`.
- **MERGE-IN NOTE addition:** B1 makes `launch::work_folder_part_of` refuse a saved folder whose real path differs from its spelling. WIZARD's `tests/wz_folders.rs:92-93` (on `wizard` at `00e5f63`) calls it on a folder under `COAGENT_TEST_SCRATCH`, and stays green only on a real-path scratch.

## 8. RULED BY THE COORDINATOR (2026-12-11): A1 (a), A2 (a), A3 (a); the options below are kept as the record
- **A1. The three fixed names in any letter case on the Mac (2.3).**
  - Options: (a) yes, three more `sed` expressions; (b) no, exact case only, and the README says so.
  - **Drafter: (a).** The card's option says "The Mac behaves as the PC does". The PC folds case for them (`plan.rs:116`). It costs no extra sitting.
- **A2. The two window lines (2.1 NAME, 2.2 MOVED).** The base's line was ruled by the coordinator (LAUNCH ADDENDUM-5 R1, `B/2026-12-08_coagent_LAUNCH_ADDENDUM-5_verdict-fixes.md:8`, `:33`), not by the owner. Options: (a) the drafter's words as written; (b) other words with the same binding (the prefix, ASCII, no `'`, one line). **Drafter: (a).**
- **A3. B1, the check refusing a saved folder that is not written as its real path.**
  - Options:
    - (a) in LAUNCH's work-folder part only, as written;
    - (b) also in the service's start (a W1-style rule; widens W1);
    - (c) no B1: the file alone refuses, in the window, at every start with such a folder;
    - (d) the file compares with the app's canonical path, written as a second literal: no false refusal, but the window then runs in the physical folder while the gate's `--workspace` is the literal (how the gate treats that is NOT ESTABLISHED).
  - **Drafter: (a).** It is visible on the panel, inside OWNED, and locks no one out (no product writes settings at the base). (b) belongs with W1's next round, and the check should note it.

**OWNER items:** none open for this lane. N3-3 is answered (option a).

## 9. NOT READ / NOT ESTABLISHED
- **NOT READ:**
  - `launch/mod.rs` outside `:1-40`, `:300-520`;
  - `ln_check_states.rs` outside `:90-130`;
  - `ln_mac_start_standin.rs` after `:120`;
  - `ln_support/mod.rs` after `:150` beyond a grep;
  - `wz_folders.rs` outside `:1-20`, `:60-110`;
  - `V/gate_LAUNCH_verdict.md` outside the grep hits and `:340-356`;
  - `V/gate_LAUNCH_3_verdict.md` and `_4` outside the grep hits and the lines quoted;
  - the QA-LAUNCH-3 owner-at-the-Mac addendum;
  - LAUNCH ADDENDUM-5 beyond its grep hits;
  - the project's `CLAUDE.md` and `CLARIFICATIONS.md`;
  - the live board card itself (the owner's words and the option text are as the commission quotes them).
- **NOT ESTABLISHED:**
  - `cd -P --` under bash 3.2 in `sh` mode, dash and zsh (not run by the drafter or the second reader: the hook refuses that word; every row of `names()` decides it for this Mac's `/bin/sh`);
  - whether `/bin/pwd -P` after `cd -P` returns the `/System/Volumes/Data/…` spelling of a folder saved that way (row M5 decides);
  - whether macOS `fs::canonicalize` returns the disk's letter case for a differently-spelled path (M4 decides);
  - how the daemon's gate treats a `--workspace` whose folder part is a link (A3 d);
  - whether any test outside `ln_`/`wz_folders` reaches `work_folder_part_of` on a non-real path (a grep at `d3f9f3f` and `00e5f63` found callers only in `ln_check_states`, `ln_settings_view`, `ln_mac_start_standin` and `wz_folders` [RAN]);
  - every build and test (none run).

## RULED BY THE COORDINATOR AFTER THE SECOND READ (2026-12-11)
- C-1 YES: the launch file's two tests are written with `case`, not `[`, in this same change to the file's bytes, so that a function taken from the environment cannot switch them off. The rows that prove the newline and byte-1 refusal and the folder compare are run once with a planted environment function named for `[` and must still refuse; that row has its red control.
- C-2: item W1 of the BRIEF (the work-folder refusal rule) is ALSO Mac-only where it uses device and inode calls: the same shape as B1 here, a pure function that takes the system as an argument, so that the Windows build still compiles and the PC start is unchanged. This sentence amends the brief's W1; say so in STATUS.
- C-3: if `ps -E` does not show the window's environment on this macOS, item 3 of the owner's sitting rests on the tests and the check, and the sitting sheet says so plainly.
- Row N9 (the removal with one byte 0xFF in an unrelated value, in a UTF-8 locale) and its source-scan line are part of this change's main property: with the `LC_ALL=C` prefixes removed the names are NOT removed and the start goes on, so the row must be red against that red control.
- The first line of this file as drafted may still call it a draft: it is ISSUED with the brief `2026-12-11_coagent_APP-NOTES_brief.md` and binds with it.
