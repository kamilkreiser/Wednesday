SECOND READER's findings on `B/2026-12-11_coagent_APP-NOTES_ADDENDUM-1_launch-file-three-changes_DRAFT.md` (37617 bytes as read), for the coordinator (Friday), 2026-12-11.

**Base:** `git -C '<repo>' ls-remote origin main` printed `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c`. Product code read with `git show <sha>:<path>` and `git grep` only. Every `path:line` is at that SHA unless named. [RAN] = the second reader ran it: throwaway `/usr/bin/env -i … /bin/sh -c '<text>'` probes (also `/bin/dash` and `/bin/zsh --emulate sh`), `printf | sed`, `/bin/realpath`, `stat`, `getconf`, `locale -a`, `diskutil info`. No file was written but this one, and nothing of the repository was run. A probe of `cd -P --` was REFUSED by the workspace hook (it refuses the word `cd`); that refusal is taken as the answer and not worked round.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. `B/`, `V/` as in the draft. "A/" below = the addendum draft; "brief" = `B/2026-12-11_coagent_APP-NOTES_brief.md` (63084 bytes).

## Findings, in order of weight

1. **NO GO class: B1 as written would stop every start on the PC.** A/:104 puts the canonical-path compare into `work_folder_part_of` with no system limit. That function runs on both systems: `gather` calls `work_folder_part` for every check and every start (`launch/mod.rs:466-468`, `:489-490`). On Windows `fs::canonicalize` returns the `\\?\C:\…` form, whose bytes never equal a saved `C:\…` path, so the PC's Start Claude would be Blocked for every folder. Nothing would catch it before the owner: the PC is on the UNVERIFIED list (brief :239), and the Mac tests cannot reach the PC arm. The launch-folder checks are already gated the way B1 must be, by `Os::HOST == Os::Mac` (`launch/mod.rs:434`). B1 must be Mac-only and must sit in a pure function that takes the system as an argument, so a Mac row can show that `Os::Windows` gives no refusal. `work_folder_part_of`'s signature must NOT change, because WIZARD's `tests/wz_folders.rs:92` (at `00e5f63`) calls it as `launch::work_folder_part_of(Ok(Some(got)))`. REPLACE 7.

2. **Silent failure to remove, held up only by the byte pin: the locale.** Each `tr` and `sed` stage of `MAC_REMOVE` carries `LC_ALL=C` (`plan.rs:213`), and A/:164,168 keep it. That prefix carries the whole property, and no test can see it go:
   - [RAN] With every `LC_ALL=C ` dropped from the loop and `LANG=en_US.UTF-8` or `LC_ALL=en_US.UTF-8` in the parent, one KEPT variable whose VALUE holds byte 0xFF made `/usr/bin/tr` print `tr: Illegal byte sequence` and stop. `anthropic_x` AND the capital `ANTHROPIC_UP` then reached the child, with exit 0. With the prefixes kept, both were removed and the 0xFF value arrived.
   - [RAN] macOS `sed` under a UTF-8 locale prints `sed: RE error: illegal byte sequence` (exit 1) on a line that holds such a byte anywhere, even in an unrelated variable's value, and stops there. In a pipe under `sh` that exit status is lost.
   - Every row in `ln_mac_script.rs` runs with `env_clear()` and only `PATH` and `HOME` (`ln_mac_script.rs:125-129`), so it runs in the C locale. There, dropping the prefix changes nothing. A real Terminal window normally runs in a UTF-8 locale.
   - The addendum's text is correct. What is missing is a row and a source-scan line that go red when the prefix is lost. Added as N9 and the scan line in REPLACE 13 and 15, and the check's list in REPLACE 17.
3. **Possible lockout, NOT ESTABLISHED: the system's other spelling of the same folder.**
   - [RAN] `stat -f '%d %i'` gives the same device and inode for `/private/tmp` and `/System/Volumes/Data/private/tmp`. `/bin/realpath` (the same libc `realpath(3)` that `fs::canonicalize` calls) keeps EITHER spelling as given: `/System/Volumes/Data/private/tmp` and `/System/Volumes/Data/Users/Shared` come back unchanged.
   - So a folder saved as `/System/Volumes/Data/…` passes B1. Whether `/bin/pwd -P` after `cd -P` returns that spelling or `/private/tmp/…` was not established (the probe needs `cd`, which the hook refuses). If it returns the other spelling, the file refuses at every start and Check stays OK: a lockout in which the only thing the owner sees is the file's line in Terminal.
   - Added as row M5. If M5 shows the two disagree, B1 also refuses a saved folder whose text begins `/System/Volumes/` (REPLACE 13).
   - [RAN] Letter case: `/bin/realpath /volumes/laptop-dev` gives `/Volumes/Laptop-DEV`, and `/users` gives `/Users`. So `realpath(3)` returns the disk's letter case, B1 catches a case-only difference, and M4 should not be SKIPPED on that ground. Unicode form: NOT ESTABLISHED (no NFD-named folder could be made without a write). M4 gains an NFC/NFD case (REPLACE 13).
   - [RAN] A doubled `//`, a `/./` part and a trailing `/` are all rewritten by `realpath`. So B1's byte compare catches each of them even where `settings::check` does not.
4. **B1's order and its failure arm are not specified (A/:104).**
   - If B1 runs before L8's causes, a last-part link (today's `ln_check_states.rs:116-121` row) gets B1's sentence instead of L8's "is a link".
   - A relative path would be canonicalized against the app's own working folder.
   - If `fs::canonicalize` fails, the draft does not say what happens.
   - REPLACE 7 makes B1 run after L8's four causes and W1's classes, with a canonicalize error Blocked (fail closed).
5. **B1's sentence may send the owner round in a loop.** A/:104 says "choose it again on screen 3". If the picker returns the same spelling, which is NOT ESTABLISHED for `/tmp` or the system's other spelling, the owner chooses it again and is refused again. The sentence should name the real path, so the owner can choose or type that one. The real path comes from the disk and may hold a control character, so it is shown the way L8 shows one (REPLACE 7).
6. **Table row 4 would leave a false clause in the README sentence (A/:27).** Its quoted OLD text starts at "…refuses to start when such a name…", but its NEW text starts earlier, at "the launch file removes…". The brief's clause "every variable whose name begins `ANTHROPIC_` in upper case (`plan.rs:213`)," (brief :135) lies between the two, so a seat applying the row literally keeps "in upper case". REPLACE 3 quotes the whole span and writes A1 in.
7. **Low weight, existing at the base, and the new compare widens its reach: bash imports shell functions from the environment.**
   - [RAN] Under this Mac's `/bin/sh` (bash 3.2), a variable `BASH_FUNC_[%%=() { return 1; }` replaced the `[` builtin: `if [ -n x ]` took the else arm. So did `BASH_FUNC_test%%` and `BASH_FUNC_echo%%`. `V/gate_LAUNCH_3_verdict.md:39` (row e1f) already records that bash rewrites `BASH_FUNC_qa%%`.
   - Such an environment silently disables both the newline/byte-1 refusal (base) and the new L-m3 compare. The removal loop uses no `[`, so the capital and small-letter names are still removed.
   - An imported `cd` that does nothing fails closed (the compare refuses).
   - The window's environment is the owner's by design (ADDENDUM-1 B1), and macOS's default login shell (zsh) cannot export such functions. So this is not a new trust breach.
   - FOR THE COORDINATOR (C-1 below): optionally write both tests as `case` (a reserved word, which no function can replace). This addendum's byte change costs no extra sitting.
8. **The shell. Nothing in the file depends on bash, but the tests do.** `/bin/sh` here is a small dispatcher that runs what `/private/var/select/sh` points to: `/bin/bash` (3.2.57) on this Mac [RAN `ls -l`], and it can be changed to `/bin/dash` or `/bin/zsh`. [RAN] With the A1 text under all three (bash, `dash`, `zsh --emulate sh`), each in the C locale, `LANG=en_US.UTF-8` and `LC_ALL=en_US.UTF-8`:
   - every capital, small-letter, mixed and bare-prefix name and the three fixed names in other cases were removed;
   - `ANTHROPICS`, `ANTHROPIC`, `anthropic`, `MY_ANTHROPIC_KEY`, `XANTHROPIC_A`, `CLAUDE_CONFIG_DIRX` and `MY_CLAUDECODE` were kept;
   - a value `a<LF>Anthropic_Fake=1<LF>anthropic_y=2` in a kept variable arrived whole, while the real `anthropic_x` beside it was removed;
   - `V=x=anthropic_q=1` was kept.

   Under bash, `anthropic_nl<LF>x` and `Anthropic_a<0x01>b` were refused (exit 1). Under dash and zsh the shell itself drops every name that is not an identifier (newline, byte 1, space, tab, `*`, `-`), so they are removed with no refusal, which is safe. The consequences:
   - N3's probe guards N3, but N4, N5 and the existing newline row (`ln_mac_script.rs:255-271`) go red on a Mac whose `/bin/sh` is dash or zsh. That fails loudly, not silently, but it should be named (REPLACE 12).
   - `cd -P --` under bash's sh mode, dash and zsh: NOT ESTABLISHED (hook).
9. **The `-lead` row does not test a leading dash (A/:100, :276, :311).** `<ws>` is absolute, so it begins with `/`. What the rows do prove is that `cd -P --` parses at all, because every row of `names()` runs the file through it. Wording only (REPLACE 8, 18, 22).
10. **Size limits.** `getconf ARG_MAX` = 1048576.
    - [RAN] A 100 KiB small-letter name and 5 000 small-letter names were each removed, exit 0.
    - [RAN] 3 000 names of 161 bytes gave `/usr/bin/env: Argument list too long`, exit non-zero, nothing started. That fails closed with the shell's own words, which L1's sentence does not name. It exists at the base and is barely widened. No change proposed.
11. **A pipe's exit status is lost (both pipelines).** This is already so at the base, and the bracket form does not widen it. With `LC_ALL=C` and these expressions the reader found no way for `sed` or `tr` to fail short of the system itself failing. Finding 2 is the one real way.
12. **The owner's sitting, item 3 (A/:250), names no method.** A method that prints no value, with a positive control, is in REPLACE 19.
13. **Table row 10 (A/:33)** cites brief line 258 for text that is only at line 284. Line 258 holds R11's options and can stay as the record (REPLACE 4).
14. **The coordinator's rulings A1 (yes), A2 (the drafter's words) and A3 (a)** are written in by REPLACE 2, 5, 6, 9, 10, 11, 14, 16, 20 and 21.

**Checked and found sound (no block):**
- **(4) Byte-equality.** The `TRUST_TEXT` quoted at A/:223 is byte-equal to `launch/words.rs:24`. `NO_WORK_FOLDER_TEXT` (`words.rs:15`) and `ADDON_ABSENT_TEXT` (`words.rs:17-18`) are untouched, because the addendum edits no `words.rs` line (A/:271), and B1's sentence lives in `mod.rs`. `service/mod.rs:8` and `:1397` are not touched. `ln_mac_start_standin.rs:47` is kept. The owner's sentence is true letter for letter after A1 = (a).
- **Existing red controls with the new file.** Red control 3 finds `if [ -n ` (`ln_mac_script.rs:306`). The new compare begins `if [ "$(`, so the control still cuts the refusal block. The quote control (`:276-278`) replaces the quoted work folder in BOTH places (`cd` and compare), and it still fires. M2's control ("trailing `/` on the compare literal") fires whichever of the two literals it reaches.
- **(3) The 12 rows.**
  - N1, N3, N4, N5, N6, N7, N8, M1, M2 and M3 each go red when their property breaks. N4's control is sound: `env -u` of a name holding byte 1 is a no-op with exit 0 [DR, from the probe in which `anthropic_ok=a<0x01>b` passed].
  - Every row uses `env_clear`, `HOME=/nonexistent-home`, the stand-in `claude` and `ln_support::fresh` scratch (`ln_mac_script.rs:122-143`, `ln_support/mod.rs:18-69`).
  - What the rows depend on: `/bin/sh` being bash (finding 8), and the C locale only (finding 2).
  - N2 gains a small-letter smuggled value line (REPLACE 12).
  - The stand-in records `/bin/pwd -P` (`ln_support/mod.rs:63`), so M2 already proves physical-path equality.
- **(5) The eleven sentences.**
  - Rows 1, 3, 5, 6, 7, 8 and 9 quote text found once in the brief (:19, :121, :157, :189, :199, :239, :244). Row 11's targets are :265 and :289. Row 4: see finding 6. Row 10: see finding 13.
  - Rows 1, 3, 4, 5, 6, 9, 10 and 11 cover every brief line that holds L10's three back: :19, :121, :135, :157, :189, :244, :265, :284 and :289 (control: the same search printed the twelve unrelated "held" lines A/:36 lists, :52 to :260). Line :239's "DONE / HELD / STOP" is generic.
  - Brief :112 (L1) still cites `cd -- '<ws>'`. L1's sentence ("or says it cannot enter the folder") stays true for `cd -P --`, and the new MOVED line begins with the prefix it names.

## Replace blocks

### REPLACE 1 (state the rulings at the head)
<<<OLD
DRAFT for the coordinator (Friday), 2026-12-11, by an in-session drafter. Not ruled.
OLD>>>
<<<NEW
RULED by the coordinator (Friday), 2026-12-11: A1 (a), A2 (a), A3 (a); drafted the same day by an in-session drafter, a second reader's corrections applied.
NEW>>>

### REPLACE 2 (A1 ruled: the promise bullet is definite)
<<<OLD
(and, if ruled A1, the three fixed names in any letter case)
OLD>>>
<<<NEW
and the three fixed names `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in any letter case
NEW>>>

### REPLACE 3 (row 4 quoted a span that left "in upper case" in place; A1 written in)
<<<OLD
| 4 | 135 (L13 b) | "…refuses to start when such a name holds a line break or byte 1, and (until the owner answers N3-3) lets a lower-case `anthropic_` name through." | "…the launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE`, `CLAUDE_CODE_ENTRYPOINT` [if A1 is ruled (a): "in any letter case"] and every variable whose name begins `ANTHROPIC_` in any letter case. It refuses to start when such a name holds a line break or byte 1. It also refuses when the folder it entered is not, by its real path, the work folder CoAgent checked." |
OLD>>>
<<<NEW
| 4 | 135 (L13 b) | From "the launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE`, `CLAUDE_CODE_ENTRYPOINT` and every variable whose name begins `ANTHROPIC_` in upper case (`plan.rs:213`)," to the end of the bullet, "…lets a lower-case `anthropic_` name through." (the whole span, so "in upper case" goes) | "the launch file removes `CLAUDE_CONFIG_DIR`, `CLAUDECODE` and `CLAUDE_CODE_ENTRYPOINT` in any letter case, and every variable whose name begins `ANTHROPIC_` in any letter case. It refuses to start when such a name holds a line break or byte 1. It also refuses when the folder it entered is not, by its real path, the work folder CoAgent checked." |
NEW>>>

### REPLACE 4 (row 10: line 258 holds only R11's options)
<<<OLD
| 10 | 258 (section 8, R11) and 284 (RULED, R11) |
OLD>>>
<<<NEW
| 10 | 284 (RULED, R11; line 258 holds only R11's options and stays as the record) |
NEW>>>

### REPLACE 5 (A2 ruled: the NAME line)
<<<OLD
The drafter's wording; FOR THE COORDINATOR R-A2.
OLD>>>
<<<NEW
The drafter's wording, ruled (A2 a).
NEW>>>

### REPLACE 6 (A2 ruled: the MOVED line)
<<<OLD
  - The refusal line is the drafter's wording (FOR THE COORDINATOR R-A2).
OLD>>>
<<<NEW
  - The refusal line is the drafter's wording, ruled (A2 a).
NEW>>>

### REPLACE 7 (B1: Mac only, a pure function, its order, fail closed, a sentence that names the real path)
<<<OLD
  - So `work_folder_part_of` (`launch/mod.rs:325-358`, OWNED) refuses when `fs::canonicalize(w)`'s bytes differ from `w`'s bytes. It gives one sentence for that cause, alongside L8's per-cause sentences, for example "The work folder <shown> is not written as its real path (a link or a different spelling on the way); choose it again on screen 3."
  - Show the path the same way L8 shows a path holding a control character.
OLD>>>
<<<NEW
  - So, ON THE MAC ONLY, `work_folder_part_of` (`launch/mod.rs:325-358`, OWNED) refuses when `fs::canonicalize(w)`'s bytes differ from `w`'s bytes. Gate it as `plan_part` gates the launch folder (`Os::HOST == Os::Mac`, `launch/mod.rs:434`). Why only the Mac: `gather` runs this part on both systems (`launch/mod.rs:466-468`); on the PC there is no launch file and no compare, and `fs::canonicalize` returns a `\\?\` form whose bytes never equal the saved text, so B1 there would refuse every folder.
  - Put the compare in ONE pure function that takes the system as an argument (the name is the seat's, for example `real_path_refusal(os, saved, real) -> Option<String>`). A pure row shows `Os::Windows` gives no refusal. `work_folder_part_of`'s signature does NOT change: WIZARD's `tests/wz_folders.rs:92` (on `wizard` at `00e5f63`) calls it as it is.
  - Order (binding): B1 runs AFTER L8's four causes (not a full path, a control character, not a folder that exists, a link at the last part) and after W1's classes, so each of those keeps its own sentence. A last-part link still says "is a link", never B1's sentence. B1 never canonicalizes a relative path. If `fs::canonicalize` fails on a folder that passed those, the part is Blocked (fail closed) with B1's sentence, without a real path.
  - B1's sentence names both spellings, so the owner can choose or type the real one (whether the screen-3 picker returns the real spelling is NOT ESTABLISHED). For example: "The work folder <saved> is not written as its real path, <real> (a link or a different spelling on the way); choose it again on screen 3 by its real path." The saved path has no control character by then. The real path comes from the disk and may hold one: show it the way L8 shows such a path.
NEW>>>

### REPLACE 8 (the `-lead` row does not test a leading dash: every row is the test)
<<<OLD
  - `cd -P --` under bash 3.2's `sh` mode is [DR]. The existing `-lead` row (`ln_mac_script.rs:110`) runs every file through it; if that row fails, `STOP Q<n>`.
OLD>>>
<<<NEW
  - `cd -P --` under bash 3.2's `sh` mode, and under dash or zsh if `/private/var/select/sh` points there, is NOT ESTABLISHED (neither the drafter nor the second reader could run it). Every row of `names()` (`ln_mac_script.rs:96-120`) runs the file through it. The `-lead` row does not test a leading dash, because `<ws>` is absolute and begins with `/`. If the rows fail at the `cd` line, `STOP Q<n>`.
NEW>>>

### REPLACE 9 (A3 ruled)
<<<OLD
- **B1. The check refuses first what the file would refuse (binding; FOR THE COORDINATOR R-A3).**
OLD>>>
<<<NEW
- **B1. The check refuses first what the file would refuse (binding; ruled A3 a).**
NEW>>>

### REPLACE 10 (A3 ruled: the service's start)
<<<OLD
  - The service's start is NOT changed by B1 (FOR THE COORDINATOR R-A3, option b).
OLD>>>
<<<NEW
  - The service's start is NOT changed by B1 (A3 ruled (a); option b is for W1's next round, and the check notes it).
NEW>>>

### REPLACE 11 (A1 ruled: heading)
<<<OLD
- **A1 (FOR THE COORDINATOR): the three fixed names in any letter case too.**
OLD>>>
<<<NEW
- **A1 (ruled a): the three fixed names in any letter case too.**
NEW>>>

### REPLACE 12 (what the rows depend on; a small-letter smuggled value line in N2)
<<<OLD
- No real `claude`, not even `--version`; no `open`; no Terminal; no process-wide variable; nothing under the real home.
OLD>>>
<<<NEW
- No real `claude`, not even `--version`; no `open`; no Terminal; no process-wide variable; nothing under the real home.
- Each new row prints what `/bin/sh` is (where `/private/var/select/sh` points: bash, dash or zsh) and the locale it sets. Only bash passes a name that is not an identifier into the file. Under dash or zsh the shell itself drops a name holding a line break, byte 1, a space, a tab, `*` or `-`, so it is removed with no refusal (second reader [RAN] under all three). N3, N4, N5 and the existing newline row prove the refusal only where N3's probe shows the shell passes the name. Where the shell does not pass it, the row says "not passed by this shell" and asserts the name absent; it never reports a refusal it did not see.
- N2 also sets a KEPT variable `TRY_LC_LINE` whose value is `a<LF>anthropic_smuggled=1<LF>Anthropic_Fake=2`, and a real `anthropic_real` in the same run. `TRY_LC_LINE` arrives unchanged, `anthropic_real` is absent, and the exit is 0 (a value line is never taken for a name).
NEW>>>

### REPLACE 13 (new rows N9 locale, M5 the system's other spelling; M4 gains Unicode form)
<<<OLD
| M4 | B1: letter case | A saved spelling differing only in case, where the scratch disk is case-insensitive: Blocked by B1. The row PRINTS whether the disk is case-insensitive, and is SKIPPED (said so) if not. If `fs::canonicalize` returns the saved case (so B1 passes) while the file's `pwd -P` would differ, run the file too. If the panel says OK while the file refuses: `STOP Q<n>`. | As M3. |
OLD>>>
<<<NEW
| M4 | B1: letter case and Unicode form | (i) A saved spelling differing only in case, where the scratch disk is case-insensitive: Blocked by B1. The row PRINTS whether the disk is case-insensitive, and is SKIPPED (said so) if not. (`realpath(3)` returned the disk's case for `/volumes/laptop-dev` and `/users` [second reader RAN].) (ii) A folder created with an NFD name and saved in NFC (and the reverse): Blocked by B1, or the panel and the file both run. In both cases, if `fs::canonicalize` returns the saved bytes (so B1 passes), run the file too. If the panel says OK while the file refuses: `STOP Q<n>`. | As M3. |
| M5 | B1 and the file agree on the system's other spelling | Save the scratch work folder as `/System/Volumes/Data` followed by its real path. `/private/tmp` and `/System/Volumes/Data/private/tmp` are one folder with the same device and inode, and `realpath` keeps either spelling as given [second reader RAN `stat`, `/bin/realpath`]. Print what the panel says and what the file does, run with the stand-in. Pass when the panel refuses, or both run. If the panel says OK and the file refuses (a lockout), B1 also refuses every saved folder whose text begins `/System/Volumes/`, with B1's sentence (inside OWNED, no STOP), and the row asserts that. | B1's `/System/Volumes/` refusal (if added) cut from a copy of the function: the row fires. |
| N9 | Removal holds in the owner's locale | The parent env also holds `LANG=en_US.UTF-8` and `LC_ALL=en_US.UTF-8`, and a KEPT variable whose value holds byte 0xFF, named to sort first (for example `AAA_COAGENT_BYTES`). A real Terminal window normally runs in a UTF-8 locale; every other row runs in the C locale, where dropping `LC_ALL=C` changes nothing. Assert: `anthropic_x` and `ANTHROPIC_UP` absent, the 0xFF value unchanged, exit 0. The row first checks that the locale exists (`locale -a`) and is SKIPPED, said so, if not. | A copy with every `LC_ALL=C ` dropped from `MAC_REMOVE`: `tr` stops at the byte ("Illegal byte sequence"), and `anthropic_x` and `ANTHROPIC_UP` arrive with exit 0. The second reader ran exactly this through `env -i`. |
NEW>>>

### REPLACE 14 (A1 ruled: no condition)
<<<OLD
  - If ruled (a), both `sed` calls take three more expressions, so the two pipelines stay byte-equal up to the `tr -dc`:
OLD>>>
<<<NEW
  - Both `sed` calls take three more expressions, so the two pipelines stay byte-equal up to the `tr -dc`:
NEW>>>

### REPLACE 15 (the source scan pins the locale prefix)
<<<OLD
- the bracket form, built in the test from `NEVER_PASS_PREFIX` letter by letter (`[Aa]…_`), occurs in `MAC_REMOVE` exactly twice;
OLD>>>
<<<NEW
- the bracket form, built in the test from `NEVER_PASS_PREFIX` letter by letter (`[Aa]…_`), occurs in `MAC_REMOVE` exactly twice;
- every `/usr/bin/tr` and `/usr/bin/sed` in `MAC_REMOVE` (four `tr` and two `sed`) is written right after `LC_ALL=C ` (finding 2 of the second read: without it, one byte above 0x7F in any value under a UTF-8 locale stops the pipe and nothing is removed);
NEW>>>

### REPLACE 16 (A1 ruled: the drafter's recommendation becomes the ruling)
<<<OLD
  - **Drafter: (a).** It costs nothing in sittings (the same byte change), and the card promised PC behaviour. If ruled (b), the three stay exact-case, and the README sentence says so.
OLD>>>
<<<NEW
  - **Ruled (a).** It costs nothing in sittings (the same byte change), and the card promised PC behaviour.
NEW>>>

### REPLACE 17 (the check re-runs in the owner's locale and records the shell)
<<<OLD
   Plus the kept names of N2 and an odd-byte name of N3.
OLD>>>
<<<NEW
   Plus the kept names of N2 and an odd-byte name of N3. Plus the same rows with `LANG` and `LC_ALL` set to `en_US.UTF-8` and a 0xFF value (N9), and the planted copy without `LC_ALL=C`, which must let `anthropic_x` through (this proves the row discriminates). Record what `/bin/sh` is (`ls -l /private/var/select/sh`).
NEW>>>

### REPLACE 18 (STOP wording: every row runs `cd -P --`)
<<<OLD
  - `cd -P --` failing on the `-lead` row;
OLD>>>
<<<NEW
  - `cd -P --` failing on any row of `names()`;
NEW>>>

### REPLACE 19 (the owner's sitting, item 3: a method that prints no value, with a positive control)
<<<OLD
3. Its environment holds none of `CLAUDE_CONFIG_DIR`, `CLAUDECODE` or `CLAUDE_CODE_ENTRYPOINT`, and no name beginning `ANTHROPIC_` in ANY letter case. Ordinary names (`PATH`, `HOME`, `TERM`) are present, and the count is close to the last launch's 27 names (`V/gate_LAUNCH_3_verdict.md:115`). Names only, never values.
OLD>>>
<<<NEW
3. Its environment holds none of `CLAUDE_CONFIG_DIR`, `CLAUDECODE` or `CLAUDE_CODE_ENTRYPOINT`, and no name beginning `ANTHROPIC_` in ANY letter case. Ordinary names (`PATH`, `HOME`, `TERM`) are present, and the count is close to the last launch's 27 names (`V/gate_LAUNCH_3_verdict.md:115`). Names only, never values.
   - The method (the check writes it out exactly; NOT ESTABLISHED on this macOS that `ps -E` shows another process's environment): `ps -wwE -o command= -p <pid>` piped at once into `/usr/bin/grep -o -E '(^| )[A-Za-z_][A-Za-z0-9_]*='`. Only names reach the screen, and the class lines are COUNTED (`/usr/bin/grep -c -i -E '^ ?(anthropic_|claude_config_dir=|claudecode=|claude_code_entrypoint=)'`), never printed raw.
   - Positive control: the same counts on the window's login shell (the Claude process's parent pid), which still holds the unremoved environment. A name present in both (`PATH`) is counted in both.
   - A value that itself holds ` X=` can add a false name. A non-zero count for Claude is looked at by name only, with the owner.
NEW>>>

### REPLACE 20 (A1 ruled: the `<C1>`-`<C3>` note)
<<<OLD
(dropped if A1 = b; the prefix expression may then stay without `-e`)
OLD>>>
<<<NEW
(A1 ruled (a): they are in the file)
NEW>>>

### REPLACE 21 (section 8 heading: ruled)
<<<OLD
## 8. FOR THE COORDINATOR TO RULE
OLD>>>
<<<NEW
## 8. RULED BY THE COORDINATOR (2026-12-11): A1 (a), A2 (a), A3 (a); the options below are kept as the record
NEW>>>

### REPLACE 22 (NOT ESTABLISHED: the `-lead` row does not decide `cd -P --`)
<<<OLD
  - `cd -P --` under bash 3.2 in `sh` mode (not run: the drafter's shell refuses that word; the `-lead` row decides);
OLD>>>
<<<NEW
  - `cd -P --` under bash 3.2 in `sh` mode, dash and zsh (not run by the drafter or the second reader: the hook refuses that word; every row of `names()` decides it for this Mac's `/bin/sh`);
  - whether `/bin/pwd -P` after `cd -P` returns the `/System/Volumes/Data/…` spelling of a folder saved that way (row M5 decides);
NEW>>>

## FOR THE COORDINATOR TO RULE (from this read)
- **C-1. Write the two tests in the file with `case`, which no environment function can replace (finding 7).** For example, the compare as `case "$(/bin/pwd -P)" in '<ws>') ;; *) echo '…' >&2; exit 1;; esac`, and the refusal as `case "$(…)" in '') ;; *) echo '…' >&2; exit 1;; esac`. A quoted word in a `case` pattern is literal. Red control 3's anchor `if [ -n ` (`ln_mac_script.rs:306`) would move with it. **Recommendation: yes, in this same byte change**, because it costs no sitting. If the coordinator prefers the drafter's `[` form, the README should say that a `BASH_FUNC_[%%` in the owner's environment disables both refusals.
- **C-2. W1 in the brief (outside this addendum)** compares by device and inode with `std::os::unix::fs::MetadataExt` (brief :147), inside `work_folder_part_of`, which also runs on the PC. It needs the same Mac-only gate as B1, or it will not compile for Windows. Recommendation: one line in the next addendum.
- **C-3. The owner's sitting (REPLACE 19)** relies on `ps -E`. If the check finds that it does not show another process's environment on this macOS, item 3 stays as "rests on the tests and the check" (as item 7 already says).

## NOT READ / NOT ESTABLISHED
- **NOT READ:**
  - `launch/mod.rs` outside `:300-560` and `:700-790`;
  - `ln_check_states.rs` outside `:88-135`;
  - `ln_mac_start_standin.rs` outside `:40-75`;
  - `ln_support/mod.rs` after `:80`;
  - `wz_folders.rs` outside `:1-30` and `:80-100` (at `00e5f63`);
  - `settings::check`'s body (`settings.rs`), so its exact refusals for `//` and `/./` were not read: B1's byte compare covers them either way [RAN `realpath`];
  - the verdicts outside `V/gate_LAUNCH_3_verdict.md:36-48`, `:113-118`, `:123` and `V/gate_LAUNCH_4_verdict.md:5`, `:34-35`, `:59`;
  - `B/2026-12-08_coagent_QA-LAUNCH-2_second-reader_findings.md`;
  - LAUNCH ADDENDUM-5;
  - the project's `CLAUDE.md` and `CLARIFICATIONS.md`;
  - the live board card.
- **NOT ESTABLISHED:**
  - `cd -P --` under any shell (the hook refused the probe);
  - `getcwd` against `realpath(3)` for the `/System/Volumes/Data/…` spelling (M5);
  - `realpath(3)` and the NFC/NFD form (M4 ii);
  - what the screen-3 picker returns for a folder reached through `/tmp`;
  - whether `ps -E` shows the environment of the owner's own processes on macOS 27;
  - whether bash in sh mode imports a function named `cd` from the environment (not probed: the hook refuses the word; `[`, `test` and `echo` were imported [RAN]);
  - how the PC's `fs::canonicalize` output reads in detail (finding 1 rests on the documented `\\?\` form, not a run);
  - every build and test (none run).
