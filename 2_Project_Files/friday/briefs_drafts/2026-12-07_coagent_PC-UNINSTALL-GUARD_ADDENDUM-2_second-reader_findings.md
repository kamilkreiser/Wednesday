# Second reader: ADDENDUM-2 (tripwires) draft, PC-UNINSTALL-GUARD

Read whole: the draft (58 lines), the brief, ADDENDUM-1, the verdict, the lane STATUS (90 lines). At H = `030241f250db68050fb4b07cf606ac8e1ae12357` by `git show`: `pk_nsis_hooks.rs` (563 lines), `hooks.nsh` (204), `redirect_check.rs` (466), `datadir.rs` (1371, read 1040-1254), `main.rs` (300-391), `scripts/env.sh`, `crates/coagent-daemon/build.rs`, `.gitattributes`. Nothing compiled or run by me.

Totals: 1 BLOCKER, 5 FIX, 7 NOTE.

## BLOCKER

### B1. Item 3, the red proof cannot run as written: `tar -x -C` needs the folder made first
Words: "`git -C '<wt>' archive HEAD | tar -x -C 'B/mut'`".
Evidence: nothing in item 3 or item 8 makes `B/mut`; item 8 asks for "a fresh empty `B`", so `B/mut` does not exist. bsdtar's `-C` changes into an existing folder and does not create it (REASONED from tar's documented `-C` behaviour; not run here, my one attempt to run it was refused by a write-guard hook and I did not retry). The pipe would also hide the failure: `git archive` exits 0, tar exits non-zero, and zsh has no PIPESTATUS.
Replacement:
old: "`git -C '<wt>' archive HEAD | tar -x -C 'B/mut'`;"
new: "`mkdir 'B/mut'`, then `git -C '<wt>' archive HEAD | tar -x -C 'B/mut'`, then `ls 'B/mut/crates/coagent-daemon/src/datadir.rs'` must list the file (the pipe's exit code is tar's alone);"

## FIX

### F1. The order uses `pk:` and `rc:` cites, but only the drafter's notes (which will be cut) define them
Words: item 3 "(rc:104)"; item 4 "as G4 at pk:380-389", "The widened count at pk:280-291", "the rule at pk:305-311"; item 5 "the `$CoAgentOwner` rule at pk:350-360".
Evidence: the abbreviations are defined only at draft line 32 ("hk = hooks.nsh, pk = pk_nsis_hooks.rs, rc = redirect_check.rs ..."), which sits under "DRAFTER'S NOTES ... (cut before sending)". `grep -c -i -E '(pk|rc|hk) = '` on the brief: 0, and on the verdict: 0. Positive control: the same grep on the draft gives 1. Every cite is right at H; only the names are undefined.
Replacement (in item 1, the end of the first sentence):
old: "you edit ONLY `crates/coagent-daemon/tests/redirect_check.rs`, `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` and your STATUS."
new: "you edit ONLY `crates/coagent-daemon/tests/redirect_check.rs` (rc), `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs` (pk) and your STATUS. Cites `rc:<n>` and `pk:<n>` are lines of those files at `030241f`."

### F2. Item 3, the red proof's `B` is not defined, and the red proof gets no heavy_runs/df step
Words: item 3 "`B/mut`", "`CARGO_TARGET_DIR=B/tm`"; item 8 "heavy_runs 0-2 and the `df` floors before each; a fresh empty `B` ... per run".
Evidence: brief:78 defines B per run, and item 8's "before each" covers only item 8's runs. The red proof is a full cargo build of the daemon (a heavy run), it comes before item 8, and item 3 says it "SUPERSEDES R9's 'only the runs listed'" but does not keep R9's "heavy-runs, floors" (brief:100).
Replacement:
old: "Red proof (this run SUPERSEDES R9's \"only the runs listed\", for this one run): after the commit of item 7,"
new: "Red proof (this run SUPERSEDES R9's \"only the runs listed\", for this one run; R9's own targets, heavy-runs and floors still bind it): after the commit of item 7, run `heavy_runs.sh` (0-2) and the `df` floors, take its own fresh empty `B = /private/tmp/pcug-<6 hex>`, written in STATUS;"

### F3. Item 3, the D-1 test does not say to restore BEFORE any assertion; the skip path does not remove its scratch folder
Words: "Expect `says_error(&s, \"unreadable\")` AND stdout exactly ... Snapshot the root BEFORE the chmod, run `coagentd(...)` directly, restore `0o700`, snapshot again, assert equal." and "If `symlink_metadata(sub/link)` succeeds after the chmod (root), restore, print `SKIPPED D-1: running as root`, return."
Evidence: in the red proof the D-1 test is MEANT to fail. If an assert on `s` runs before the restore, it panics and leaves `sub` at 0o400 under `B/tm/tmp/rc/...`. On macOS a later `rm -rf` of that tree cannot unlink `sub/link` or `sub/own.txt`, because that needs w+x on `sub` (REASONED). The existing pattern restores first: rc:340-342 (row 11) and rc:308-310. The root skip at rc:334-338 calls `remove_scratch` before `continue`; the order's skip path omits it.
Replacement:
old: "restore, print `SKIPPED D-1: running as root`, return."
new: "restore `0o700`, `remove_scratch`, print `SKIPPED D-1: running as root`, return."
old: "run `coagentd(...)` directly, restore `0o700`, snapshot again, assert equal."
new: "run `coagentd(...)` directly, restore `0o700` at once (BEFORE any assertion, as rc:340-342), snapshot again, then assert: the snapshots equal, the exit and stdout as above; `remove_scratch` last."

### F4. Item 6, the quoted STATUS text is not byte-for-byte: the STATUS has backticks
Words: "line 71 `now :195-198` reads `now :196-199`; line 72 `(:163 /r, :197, :198, :200)` reads `(:164 /r, :198, :199, :201)`."
Evidence: in STATUS, `grep -c -F` on the backticked form "now `:195-198`" gives 1 and on "now :195-198" (case-insensitive) gives 0. For line 72, "(`:163` `/r`, `:197`, `:198`, `:200`)" gives 1 and "(:163 /r, :197, :198, :200)" gives 0. A seat that searches for the quoted words finds nothing. The corrected NUMBERS are right at H: hk:164 `RMDir /r`, 196-197 `Delete`, 198-199 `RMDir`, 201 `RMDir` (read).
Replacement:
old: "line 71 `now :195-198` reads `now :196-199`; line 72 `(:163 /r, :197, :198, :200)` reads `(:164 /r, :198, :199, :201)`."
new: "on line 71 the cite `:195-198` (after \"now\") becomes `:196-199`; on line 72 the four cites `:163`, `:197`, `:198`, `:200` become `:164`, `:198`, `:199`, `:201` (the line's backticks and `/r` stay). Nothing else on either line changes."

### F5. Item 3, "stdout exactly" leaves out the newline the program prints
Words: "stdout exactly `error: unreadable: <data>/sub/link`".
Evidence: mn:334-336 is `println!("error: {e}")`, so stdout ends in `\n`. says_link (rc:163-168) compares against `format!("{}\n", ...)`. A literal "exactly" without the `\n` would fail on a correct program. Stdout, not stderr, is right.
Replacement:
old: "stdout exactly `error: unreadable: <data>/sub/link`."
new: "stdout exactly `format!(\"error: unreadable: {}\\n\", w.data.join(\"sub/link\").display())` (one line and its newline, on stdout: main.rs `println!`)."

## NOTE

- N1 (item 4, data_lines reuse). The reuse list leaves out two consts that already hold two of the 14 lines: `GUARD_CHECK[2]` (`${AndIf} $CoAgentData != ""`, hk:107) and `QUESTION_HEAD[2]` (hk:161). Suggest: old "`QUESTION_BOX`, `THE_ONE_RECURSIVE`." -> new "`QUESTION_BOX`, `THE_ONE_RECURSIVE`, `GUARD_CHECK[2]`, `QUESTION_HEAD[2]`; spell only hk:45, :57, :76, :82."
- N2 (item 4, widened rows). `let lines = code(s)` is at pk:296, after the count loop at pk:280-291. The widened rows need `code(s)` computed at the loop, or `lines` moved above it. This is wording only; the seat will see it.
- N3 (items 4 and 5, a control that fires on another rule). Brief:73 has "Older rule first: re-form twice at most, then `STOP Q<n>`". The order covers this only through the general "cannot be met" STOP. Suggest adding to item 4: "If 22, 23 or 24 fails on another rule's message: re-form at most twice (brief:73), then `STOP Q<n>` with the message."
- N4 (item 5, control 24 anchor). The order gives no byte anchor. `StrCmp $CoAgentGuard "0" 0 coagent_data_kept` occurs once in hk (SIMULATED), so `s.replacen(&format!("    {}\n", GUARD_LINES[2]), &format!("    ; x \\\n    {}\n", GUARD_LINES[2]), 1)` works, in the form of control 16 (pk:517).
- N5 (item 9 and STATUS). PC appendix step 1 (STATUS:85) names the head `030241f…` for cloning. After R2 the branch head moves, and the order forbids touching the appendix. The test-only change leaves PC results valid, but Friday must name the clone sha when it sends the PC work.
- N6 (items 2 and 10). The old line `READY FOR QA PC-UNINSTALL-GUARD` (STATUS:90) stays and is a prefix of the new line. A reader who greps for the old line will match both. Harmless if readers use "last two lines".
- N7 (`<wt>`). The brief never writes `<wt> =`. It is implied by brief:11 (`'<coagent>/worktrees/pc-uninstall-guard'`), and `<coagent>` is itself defined only through `<repo>`. The seat has used it through two runs, so it is understood.

## CHECKED AND HELD
- R-cites are right as used. R7: scope closed, controls from 12, rules after 2b's (brief:98). R8: no merge, base for the scope check (brief:99). R9: runs listed, own targets, heavy-runs, floors, push only `pc-uninstall-guard` (brief:100). R11: no new module, `lib.rs` untouched (brief:104). R12: KL/KE held once in hk, once as consts (brief:105). A1: build.sh withdrawn (ADDENDUM-1:5). Item 1 narrows R7/R11 without contradicting any ruling. B, heavy_runs, the df floors and the scope check "from BASE" are defined at brief:77-78. "The daemon literal" and "the pin literal" are not the brief's names, but item 8 describes each enough to find (brief:80-81).
- SIMULATED (a Python port of `check()` at pk:192-391 with G5/G6 added; the `OWNER_RUN` compare at pk:322-325 was left out of the port). At H with widened rows plus G5 and G6: passes. Controls 1-5 and 8-21 fail on the same message as without G5/G6 or the widening: 12 nsExec, 13 and 20 G1, 14 and 15 G2, 16-18 and 21 G3, 19 G4, 9-11 the owner-named rule. Controls 6 and 7 change only `CoAgentOwnerRun`, so they fail at pk:322-325 before G5 (REASONED, port gap). **22 -> `G5:`, 23 -> `G5:`, 24 -> `G6:`**, each passing every earlier rule.
- SIMULATED: code lines whose lower-case holds `$coagentdata` = **14**, at hk 45, 48, 57, 61, 68, 76, 82, 107, 109, 161, 162, 164, 168, 171, exactly as item 4 says. No comment line names it. Positive control: `$coagentguard` gives 105, 110, 163, 167.
- SIMULATED: anchor 22 `${If} $UpdateMode <> 1\n    !insertmacro CoAgentFolders\n` occurs 1 time; anchor 23 `      Abort\n    ${EndIf}\n  ${EndIf}\n!macroend` occurs 1 time; the bare `    !insertmacro CoAgentFolders\n` occurs 2 times.
- SIMULATED: count rows. Exact `StrCpy $CoAgentData ` stays 2 under control 23 (two spaces). Widened, it would be 3, so the count rule would catch 23 first. Keeping that row exact is right. The widened ReadEnvStr and `StrCpy $CoAgentHome` rows are 1 at H and under every control. No control asserts a count-row message.
- SIMULATED: hk lines ending in `\` after `trim_end`: 0. Positive control on a sample: 2 found. hk holds no CR, and `.gitattributes` forces `eol=lf`. Control 11 (pk:465) ends a line in `\` and fails on the owner-named rule (pk:350-360) first, so G6 last is right.
- READ: `datadir.rs:1235` is `unreadable.get_or_insert(p);` in the entry-level `Err(_)` arm (1230-1237). Names are sorted (1225), so `link` < `own.txt`. With `sub` at 0o400, `read_dir(sub)` (1209) succeeds and both lstats fail, so the first remembered entry is `<data>/sub/link`. `data` holds only `sub` (rc:66-67). REASONED on macOS search-bit semantics, and it agrees with the checker's w13 on disk (verdict:48, `unreadable: …/data/r/lnk`).
- READ: `snapshot()` unwraps `symlink_metadata` at rc:104, so routing the test through `check()` would panic. The helpers `says_error(&Said, &str)`, `coagentd(Option<&Path>, &[&OsStr]) -> Said`, `snapshot(&Path)`, `world(&str) -> World {root, home, data, elsewhere}` and `remove_scratch` exist in those shapes.
- READ: `scripts/env.sh` exists at H and honours a preset `COAGENT_TOOLS` and `CARGO_TARGET_DIR`. `<coagent>/tools/cargo/bin/cargo` exists. The checker's `run_mut.sh:9` used the same `COAGENT_TOOLS` method. The daemon `build.rs` (453 lines) calls no git (grep). `git archive` loses nothing: no gitlinks (0, positive control 1467 blobs) and no `export-ignore`. The quoting holds: `!` sits inside single quotes, and non-interactive bash does no history expansion.
- READ: redirect_check has 14 `#[test]` at H, which equals the verdict's "14 passed", so "15 passed" is right. pk has one `#[test]`, and controls 1-24 each print `fired`.
- READ: commit, red proof, runs, push (item 7) agrees with R9's push rule. The scope proof `030241f..HEAD` and the brief's `BASE...HEAD` check (brief:77) both hold for the two test files, which are on the allowed list.

## FOUND
1 BLOCKER (B1: no `mkdir` before `tar -C`); 5 FIX (F1: `pk:`/`rc:` undefined once the notes are cut; F2: the red proof's B and heavy-runs/df; F3: restore before asserts, and `remove_scratch` on the skip path; F4: the STATUS quotes lack backticks; F5: the trailing `\n`); 7 NOTE. The pin-rule design (G5 placement, the 23 clash, G6 last) holds under simulation.

## TESTED (and NOT tested)
TESTED: a Python port of the whole pin check over hk at H with all 24 controls; anchor counts; `$coagentdata` and trailing-`\` scans with positive controls; test counts; byte matches of the STATUS text; env.sh, build.rs, gitattributes and gitlinks.
NOT tested: nothing compiled or run (no cargo); the D-1 world's behaviour on disk (reasoned, and agrees with the checker's w13); bsdtar `-C` on a missing folder (reasoned; the run was refused by a hook); whether `--locked` in the copy needs network; the `OWNER_RUN` compare in the port (controls 6 and 7 reasoned).

## HOW
`git show H:<path>` into `/private/tmp/claude-501/s/256757966746/scratchpad/a2/`; `python3 -I` scripts `sim.py` and `port.py` in the scratchpad; `/usr/bin/grep -c -F/-i` with positive controls. Marks: SIMULATED = the port's output; READ = the file text; REASONED = not run.
