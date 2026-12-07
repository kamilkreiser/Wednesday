Second reader's findings on PACKAGING-2 ADDENDUM-3; unverified by the coordinator.
One finding is BLOCKING (the BACKLOG.md order, finding 1). Every line number the order cites matches the code at ae0714e. All four items can be built inside the two allowed files, and no red control needs a real attach.

Read at: package-mac.sh and pk_scripts.rs at `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` (`git show`, whole); the verdict (whole); `l2world.sh`, `l2run.sh` and `K_diffs.txt` in `gate_packaging_2_tests/`; the lane brief (whole); ADDENDUM-1; ADDENDUM-2; `BACKLOG.md` at ae0714e (grep); `STATUS_PACKAGING_2.md` (grep only). `git ls-remote origin main packaging-2 packaging-2a` printed: main = ae0714ec…, packaging-2 = ae0714ec…, packaging-2a absent (the branch name is free).

1. **BLOCKING. Appending to BACKLOG.md contradicts ruling C, and the "BACKLOG item" is not in BACKLOG.md.** READ.
   - Order: "You may change ONLY `apps/desktop/scripts/package-mac.sh` and `apps/desktop/src-tauri/tests/pk_scripts.rs`, and append to `BACKLOG.md`." It also says: "If the `image-path` shape also closes your BACKLOG item, say so and amend that BACKLOG line by an appended line, not an edit." The order presents its hard limits as "unchanged from your brief and ADDENDUM-1".
   - What the brief says:
     - brief:117: "**Forbidden:** everything else, including `README.md`, `BACKLOG.md`".
     - brief:196 (ruling C, which binds): "README and BACKLOG words (point 2): you commit none. Write them in your MERGE-IN section … WIZARD commits them at its part 2."
   - Where the line actually is:
     - `git show ae0714e:BACKLOG.md | grep -i -E 'reuse|diskN|images_before|package-mac'` finds no PACKAGING-2 line. PART 1's diff (7 files) does not include BACKLOG.md.
     - The lane's "L-2's record by disk number" line exists only in its STATUS MERGE-IN section (`STATUS_PACKAGING_2.md:115`, `:302`, `:413`: "for WIZARD's part 2 to place in `BACKLOG.md`, which this lane may not edit").
     - So "amend that BACKLOG line by an appended line" has no line in BACKLOG.md to point at. The seat must either break ruling C silently or write STOP.
   - Correction: choose one and say so in the order.
     - (a) Keep ruling C. Drop "and append to `BACKLOG.md`". Have the seat amend the MERGE-IN BACKLOG line in its STATUS by an appended line. The scope check then allows only the two files.
     - (b) Override ruling C explicitly ("ruling C is lifted for BACKLOG.md, append only"). Give the seat the full text of the reused-number line to append, since it is not on main.

2. **should fix. "The network: none" contradicts the brief's standing rule and does not say how cargo runs offline.** READ (brief); INFERRED (cargo behaviour).
   - Order: "The network: none."
   - Brief:130: "Network: crates.io only." The order calls its limits "unchanged from your brief and ADDENDUM-1", but this one is changed.
   - The suite runs `cargo test --locked`. That works offline only if every crate is already in the cargo home the seat uses. The brief's final run (brief:137) uses its "own cargo home", which may be empty.
   - Correction: say "network: none; run cargo with `--offline` (or `CARGO_NET_OFFLINE=true`) against an existing cargo home, which you name; if it needs a fetch, `STOP Q<n>`". Otherwise restore "crates.io only".

3. **should fix. Minor 2's "test row … red before the fix" cannot be a text rule. A run in pk_scripts breaks the file's stated nature and needs a guard against the real `hdiutil`.** READ.
   - Order: "a test row for the reused number that is red before the fix", and "Give the whole case table … with the lines printed".
   - What the test file is: `pk_scripts.rs:1`: "the packaging scripts, read as text (none is run here)". Every L-2 rule is a text match (`:265-279`). A text rule cannot show that a reused `/dev/disk91` is mis-reported, because that depends on `hdiutil info` output at run time.
   - A behavioural row inside pk_scripts.rs is possible: write a stand-in `hdiutil` into `COAGENT_TEST_SCRATCH` at run time, and run the functions cut from the script text with `/bin/bash`.
   - The danger: `detach_ours` calls bare `hdiutil detach` (`package-mac.sh:151`, `:154`, `:156`). If the stand-in is not first on PATH, or is not executable, the call falls through to the real `/usr/bin/hdiutil`. The script also needs `/usr/bin` for `tr` and `sleep`, so that folder cannot simply be dropped from PATH.
   - Correction: say which kind of row is wanted.
     - Text rule: say so, and accept that it shows the fix's shape, not its behaviour.
     - Behavioural: require a stand-in written at run time into `COAGENT_TEST_SCRATCH`, never committed. Require a guard that fails the test before any detach unless `command -v hdiutil` resolves to the stand-in. Say the header line `:1` is to be amended.
     - Either way: say the case table's printed lines come from stand-in runs in B (the check's `l2world.sh`/`l2run.sh` may be copied into B, not committed), not from the test.

4. **should fix. The `image-path` shape breaks the exact lines the existing L-2 rule and controls 10 and 11 match, and paths can hold spaces.** READ.
   - Order: "The verdict offers two fixes (record `image-path` with the device and compare both, or word the lines by device number)."
   - What the existing rules match, as exact strings:
     - The rule at `pk_scripts.rs:267`: `images_before="$(images_ours | tr '\n' ' ')"`.
     - `:275`: `for d in $(images_new); do` and `for d in $(images_ours); do`, each once.
     - Control 10 (`:446-451`) and control 11 (`:461`) do `replacen` on those strings, then `assert_ne!`. If the line changes, the control's edit does nothing and the test panics on the assert.
   - The spaces problem: membership is `case " $images_before " in *" $d "*` (`package-mac.sh:144`), and records are joined with spaces (`:177`). The comment at `package-mac.sh:122` says "the folders hold spaces". An image path under the target can therefore hold spaces, so a device+path record needs newline-separated records, not word splitting.
   - Correction: say in the order that the L-2 rule and controls 10, 11 (and the new 10b) may be rewritten. Each must still fire on its own assertion, quoted. If `image-path` is chosen, records must be newline-separated and the target folder in the stand-in must contain a space.

5. **should fix. The case table misses one false-message case: `hdiutil info` failing inside the trap.** READ.
   - Order: the rows "(no image; ours detached; ours still attached; a foreign image before; a reused number)".
   - Code:
     - `package-mac.sh:149`: `for d in $(images_new); do`
     - `:158`: `left="$(images_new)"`
     - `:162`: "no image this build attached under $target_real is attached"
   - If `hdiutil info` fails in the trap, the substitution comes back empty and set -e does not fire inside a `for` word list. Detach is then skipped silently and `:162` prints the same false "no image … is attached" that Minor 2 is about. This is the in-trap twin of Note 3.
   - Correction: add a sixth row, "hdiutil info fails during the trap". The lines must then say the check could not be made, not "no image". Alternatively, name the case as not in this round and send it to the BACKLOG line (via MERGE-IN, per finding 1).

6. **should fix. Note 3 gives no exit code and no test requirement, and its fix breaks the exact line pinned by rule `:267` and control 11.** READ.
   - Order: "A `hdiutil info` failure before the build ends with a `package-mac.sh` line that says what failed (the check's scenario c). One row."
   - Exit codes: the verdict's fix (verdict:161) is "a `refuse` line", but `refuse` exits 2 (`package-mac.sh:44-47`). The header defines 2 as "refused or usage" and 1 as "a step or a check failed" (`:34-36`). Today scenario c exits 1 (verdict:92).
   - The pinned line: any guard on `:177` (`images_before="$(images_ours | tr '\n' ' ')"`) changes the line that `pk_scripts.rs:267` matches exactly and that control 11 removes by exact string (`:461`).
   - Correction: name the exit code. Exit 1 keeps the header true; exit 2 needs the header changed. Say whether "one row" means a stand-in run row in STATUS only or also a red test. Add "the L-2 record rule and control 11 follow the new line".

7. **should fix. Note 5 names only the Mac. The same rule (`pin_before_build`) covers the PC script, which has the same unpinned "differs" refusal.** READ.
   - Order: "The pin rule also pins the "differs" refusal (`package-mac.sh:102-105`): a control that replaces that `refuse` with a no-op must turn it red."
   - The code:
     - `pk_scripts.rs:88-93`: MAC_PIN lacks the `:104` line.
     - `:97-102`: WIN_PIN lacks `package-windows.ps1:105`, `Refuse "the Tauri bundler differs …"`. That is the same gap.
     - `:282`: `pin_before_build(WIN, …)`.
   - Pinning the PC line needs only `pk_scripts.rs`, not the `.ps1`. The order's own "sibling fault" rule would leave it as a STATUS line.
   - Correction: say whether WIN_PIN gets the PC "differs" line plus its own red control in this round (all inside `pk_scripts.rs`), or is listed only.
   - Note: the Mac line `refuse "the Tauri bundler differs from the pin the uninstaller's data guard was read against (pk_bundler_pin, above)"` is a whole code line before the first build line (`:104` < `:111`), so adding it to MAC_PIN works as `pin_before_build` stands.

8. **note. Minor 1: ask that the red control be K-4's exact edit and assert its own message.** READ.
   - Order: "show the new test or control red with K-4's edit applied and green without it, each on its own assertion."
   - K-4 (`K_diffs.txt`) replaces `:144` with `echo "$d"`. Option (a)'s control as the verdict words it "drops" the `case`, which is a different edit.
   - Controls 12 and 13 already show the pattern for "own assertion": `assert!(e.contains("bundler pin"), …)` (`pk_scripts.rs:478-481`).
   - Correction: "control 10b applies K-4's exact edit (`:144` → `echo "$d"`) and asserts its error names the filter". If shape (b) is chosen, finding 3's PATH guard applies.

9. **note. The scope check uses two dots and no grep control.** READ (brief:119).
   - Order: "`git diff --name-only ae0714e..HEAD` listing only the allowed paths".
   - Brief:119 uses three dots (`BASE...HEAD`), piped to `grep -v -E <allowed>` that "must print nothing", with controls. With main unmoved the two forms agree. If main moves before the seat finishes, `..` lists main's new files.
   - Correction: use `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1...HEAD | /usr/bin/grep -v -E '^apps/desktop/(scripts/package-mac\.sh|src-tauri/tests/pk_scripts\.rs)$'` (plus `|BACKLOG\.md` only if finding 1 is answered with b), must print nothing, with one control.

10. **note. Comments made stale by the fixes are neither ordered nor excluded.** READ.
    - Order: "NOT in this round: … Note 6 (words: they go to the MERGE-IN notes)".
    - Minor 1 and 2 change the behaviour described in:
      - `package-mac.sh:19-32` ("records … the attached images", "says what it did, what is still attached").
      - `:132` ("detach the images under OUR target folder").
      - `pk_scripts.rs:15-20` (the header's list of controls).
    - These are code comments in the two allowed files, not MERGE-IN words.
    - Correction: say "comments in the two files that describe a line you change are updated in the same commit; Note 6's other words stay out".

11. **note. "The app's suite green" is narrower than brief §6, with no copy or archive rule named.** READ.
    - Order: "The app's suite green at the final head".
    - Brief:134-143 requires a fresh `git archive` suite with every red control quoted, a clean-clone run, licence runs and the byte scan. Brief:125: "Its log must show `Compiling coagent-app` from that copy."
    - Correction: say which of §6 applies to 2a. Suggested: the suite from a fresh copy of the head with its own target, a `Compiling coagent-app` line from that copy, and every red control's line quoted. The rest is not needed for a script and test change.

CHECKED AND FOUND SOUND (READ):
- The line numbers match the code at ae0714e:
  - `:144` is the `case` filter.
  - `:102-105` is the differs block (`refuse` at `:104`).
  - `:158-166` are the closing lines.
  - `:177` is the before-record.
  - `pk_scripts.rs:265-279` is the L-2 rule.
  - `pin_before_build` exists at `:106`.
- Item 1 (either shape), Note 3 and Note 5 can each be built inside the two files.
- No red control needs a real attach. The check's stand-in (`l2world.sh`) already produces scenarios a, b and c with a fake `hdiutil`.
- `main` = ae0714e, as the order expects. `packaging-2a` is free on origin.

NOT READ: STATUS_PACKAGING_2.md beyond grep; the rest of the evidence logs (L2_standin.log, K4_standin.log); package-windows.ps1 beyond its pin block; whether the seat's cargo home has every crate (finding 2).
