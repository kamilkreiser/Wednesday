GO WITH NOTES
head f3900ec28af9ea481ef8123a842ca453dc4878d8

# QA-PACKAGING-2A: check of PART 2a of lane PACKAGING-2

Seat QA-PACKAGING-2A (Opus 5.5), 2026-12-07 11:31-11:43 AEDT. Brief: `FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2A_check_brief.md` (+ its RULED section, + AFTER-BLIND). STATUS: `coagent/5_Project_History/STATUS_QA_PACKAGING_2A.md`. Evidence: `m1_review/gate_packaging_2a_tests/` (MANIFEST.sha256). Q = `/private/tmp/qa-2a-d02748`. BASE = main `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`.

## BLUF
1. **PART 2a's four items are done as ordered, and only the two allowed files changed.** Two commits, no merge, `BACKLOG.md` untouched, and the MERGE-IN line is in the lane STATUS (:523). Every case-table row (1-6 and N3) ran in my own stand-in at the head exactly as ordered. No run detached a recorded image or one outside the target. The reused-number row (5), the in-trap failure (6) and N3 are each false or silent at BASE and correct at the head.
2. **Every new rule is real.** fmt, clippy and the seven tests are green at the head. `Q/r0` (BASE script) is red. K-4 (the filter removed, per AFTER-BLIND ruling 3), K-5 (Mac differs), K-6 (PC differs) and K-7 (Note 3's line) are each red on the new rule's own assertion. K-4 in stand-in world a detaches the owner-side `disk91`. K-5 in a world whose pin test prints `pinned:` and exits 1 lets the build go on.
3. **No NO GO reason holds. Two Notes are against the lane:**
   - The Minor-2 text rule pins the record's print line but not the path capture (`package-mac.sh:140`). K-9 (`path = $0` → `$1`) stays green. With a space in the target it detaches nothing and prints the false "no image … is attached".
   - When only the first `hdiutil info` in the trap fails, the bundler's image is reported "still attached" (true), but no line says that the detach was skipped.
4. **Against the coordinator:**
   - Rulings 4 and 8 contradict each other: K-4's text no longer exists at the head.
   - The PC pin's guard `if ($code -ne 0) {` is free: K-8 survives (a Note, per ruling 4; the exact lines are given below).
   - Limits: stand-in `hdiutil` only (its text format is the PART 1 check's own); no build of the app or of an image; the PC is not run.

## Facts (section 0) [facts_0.txt, hdiutil_0.txt]
- `ls-remote origin packaging-2a main`: packaging-2a = f3900ec2…, main = ae0714ec… (= BASE, not moved). `merge-base --is-ancestor BASE head` exit 0; no merges.
- `f3900ec 41e8b22 PACKAGING-2a item 1-4 code: …`; `41e8b22 ae0714e PACKAGING-2a item 1-4 tests: …`.
- numstat `56 24 apps/desktop/scripts/package-mac.sh`, `178 12 apps/desktop/src-tauri/tests/pk_scripts.rs`.
- Lane STATUS ends `f3900ec28af9ea481ef8123a842ca453dc4878d8` / `READY FOR QA PACKAGING-2A`.
- Real `hdiutil info`: no image attached (it was the same before R, after R, after K-5 and at the end).

## Blind list, times, comparison
- BLIND LIST 2A was written into STATUS before I read the tests, the commit bodies, the lane STATUS or AFTER-BLIND. Its `date` was 11:33:45. AFTER-BLIND was first opened at 11:33:45.
- The lane agreed with it on every point: the filter now lives in an awk `!($0 in before)` (so K-4's text is gone); records are newline "<device> <file>" lines; the only word split left is pm:165, on the device field; and my expected (b) table matches the lane's table row for row.
- My (d) was re-planned within the six mutants:
  - `P2_BEFORE=""` is pinned by the `IMAGES_NEW` window (by reading).
  - `print $1` is the lane's own control 14.
  - So K-8 became AFTER-BLIND's PC guard and K-9 the path capture.
- Own process items:
  - Two breaches of "never cd", neither of which changed anything: a stray `cd /` in one read-only listing, and a no-op `( cd …; : )` subshell in the command that wrote MANIFEST.
  - zsh read `$B:apps` as a modifier; corrected once to `${B}:`.
  - The first STATUS clock labels were estimates; I corrected them to `date` and file times.
  - r0 and the mutants built with `CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0 --offline` to stay above the 8 GiB floor. The head suite used the default profile.

## S. Scope [S_scope.txt] — PASS
- `git diff --name-only BASE...head | /usr/bin/grep -v -E '^apps/desktop/(scripts/package-mac\.sh|src-tauri/tests/pk_scripts\.rs)$'` printed nothing.
- Controls: over `71a85fc…...BASE` it prints 5 names; on `BACKLOG.md` it prints `BACKLOG.md`.
- No merge. `BACKLOG.md` has no change. `package-windows.ps1` has no change.

## T. Tests [T_h.log, T_r0.log, T_k4..k9.log, K_diffs.txt]
`Q/h` (archive of the head), own target, project toolchain `rustc 1.100.0 (0ef1bc386 2026-11-09)`, `Compiling coagent-app v0.0.1 (/private/tmp/qa-2a-d02748/h/apps/desktop/src-tauri)`. One `cargo fetch --locked`, exit 0. `cargo fmt --all --check` exit 0. `cargo clippy --all-targets --locked -- -D warnings` exit 0. The seven named tests gave 7 × `test result: ok`, exit 0. Every `red control … fired` line of `pk_scripts`:
```
red control 1 fired: package-mac.sh does not set CI=true
red control 2 fired: stage-programs.sh holds "rm -rf"
red control 3 fired: check-bundle.sh holds "hdiutil attach"
red control 4 fired: package-mac.sh: CARGO_ENCODED_RUSTFLAGS is not exported before the tauri build
red control 5 fired: package-windows.ps1: the tauri build does not get the remaps (set before, cleared after)
red control 6 fired: package-mac.sh: no detach trap before the tauri build
red control 7 fired: check-bundle.sh lacks "c=\"$(count \"$e\" \"$repo\")\""
red control 8 fired: check-bundle.sh: HOME, CARGO_HOME and RUSTUP_HOME are not each counted and failed on
red control 9 fired: check-bundle.sh: HOME, CARGO_HOME and RUSTUP_HOME are not each counted and failed on
red control 9b fired: check-bundle.sh: HOME, CARGO_HOME and RUSTUP_HOME are not each counted and failed on
red control 10 fired: package-mac.sh: the detach does not leave alone the images recorded before the build
red control 10b fired: package-mac.sh: images_new does not filter out the records made before the build (the L-2 filter)
red control 11 fired: package-mac.sh: the images under the target are not recorded before the trap and the bundler
red control 11b fired: package-mac.sh: a failed hdiutil info before the bundler does not end with a package-mac.sh line and exit 1
red control 14 fired: package-mac.sh: the images under the target are not recorded by device AND file
red control 14b fired: package-mac.sh: a failed hdiutil info in the trap is not reported as NOT known
red control 12 fired: package-mac.sh: the bundler pin line "pin_out=\"$(COAGENT_TAURI_CLI_SRC=\"${cli_src[0]}\" cargo test --locked --manifest-path \"$app/Cargo.toml\" \\" is not once before the first build line "run bash \"$here/stage-programs.sh\" mac"
red control 13 fired: package-windows.ps1: the bundler pin line "$pinOut = (& cargo test --locked --manifest-path (Join-Path $App 'Cargo.toml') --test pk_bundler_pin -- --nocapture | Out-String)" is not once before the first build line "& cargo build --release --locked --manifest-path (Join-Path $Repo 'Cargo.toml') -p coagent-daemon -p coagent-mcp --bins"
red control 15 fired: package-mac.sh: the bundler pin line "refuse \"the Tauri bundler differs from the pin the uninstaller's data guard was read against (pk_bundler_pin, above)\"" is not once before the first build line "run bash \"$here/stage-programs.sh\" mac"
red control 16 fired: package-windows.ps1: the bundler pin line "Refuse \"the Tauri bundler differs from the pin the uninstaller's data guard was read against (pk_bundler_pin, above)\"" is not once before the first build line "& cargo build --release --locked --manifest-path (Join-Path $Repo 'Cargo.toml') -p coagent-daemon -p coagent-mcp --bins"
```
| copy (one edit) | pk_scripts | unaffected |
|---|---|---|
| r0 = BASE script + head test | RED `pk_scripts.rs:428` "package-mac.sh: a failed hdiutil info before the bundler does not end with a package-mac.sh line and exit 1" (the first new rule; as the lane said) | 3 ok |
| K-4 pm:149 `!($0 in before)'` → `1'` | RED own: "images_new does not filter out the records made before the build (the L-2 filter)" | 3 ok |
| K-5 pm:107 `refuse "the Tauri bundler differs …"` → `:` | RED own: "the bundler pin line \"refuse \\\"the Tauri bundler differs …\\\"\" is not once before the first build line" | 3 ok |
| K-6 ps1:105 `Refuse "the Tauri bundler differs …"` → `$null = 0` | RED own (package-windows.ps1, same message) | 3 ok |
| K-7 pm:207 Note 3's echo removed | RED own: "…does not end with a package-mac.sh line and exit 1" | 3 ok |
| K-8 ps1:103 `if ($code -ne 0) {` → `if ($false) {` | survives | 3 ok |
| K-9 pm:140 `path = $0;` → `path = $1;` | survives | 3 ok |

## R. Stand-in runs (no build) [R_standin.log, K5_standin.log, l2world.sh, l2run.sh]
- **Harness.** My copies of `<ev1>`'s harness, changed as written first in STATUS:
  - HOME and TMPDIR point into Q, and the target name is per world.
  - A shim guard runs before each run, and `$W/scenario` is quoted.
  - I added worlds n, s, f, g, d, p and q, and targets with a space.
- **Totals.** 32 runs. Each shim check printed the world's own `shim/hdiutil`. There were 0 UNEXPECTED calls and 0 attaches. Device numbers 91-93 do not appear in `hdiutil_0.txt`.

| # | head (f3900ec): detach calls; closing lines; exit | BASE (ae0714e) |
|---|---|---|
| 1 n | none; "no image this build attached under T is attached" (true); 1 | same |
| 2 e | disk93; "no image …" (true); 1 | same |
| 3 s | disk93, disk93, `-force` disk93; "could not detach"; "still attached under T, not attached there before this build:" + disk93 with its file; never "no image"; 1 | same calls; "still attached under T: /dev/disk93" |
| 4 a | disk93 only; "no image …"; "left alone …:" + "/dev/disk91 T/foreign/P2FOREIGN.dmg"; disk92 never named; 1 | same calls |
| 5 b | disk91 (the bundler's); "no image …" (true: after = disk92 only); "attached under T before this build, not attached now:" + disk91 foreign; no "left alone"; 1 | **no detach; false "no image …"; false "left alone … /dev/disk91"** |
| 6 f | none; "hdiutil info failed: whether an image this build attached under T is still attached is NOT known"; never "no image"; 1 (the bundler's image stays: recorded only, ruling 7) | **false "no image …" + "left alone"** |
| 6 varied g (only the first trap call fails) | none; "still attached …:" disk93 (true); "left alone" disk91 (true); 1. No line says why no detach was tried | "still attached under T: /dev/disk93" |
| N3 c | none; bundler never called; "hdiutil info failed (exit 1), so the images already attached under T could not be recorded; the bundler was not started"; **exit 1**; no "after the bundler started" | only the shim's error; exit 1 |
| D1 d | disk93; "no image …"; gone: disk91; 1 | false "left alone … /dev/disk91" |
| D2 (a, b; target `tar get`) | as 4 and 5; paths whole | as BASE 4, 5 |
| D3 p (test FAILED, exit 1) | test output on stderr; "refused: the Tauri bundler differs …"; **2**; calls: `cargo tauri --version`, `cargo test` only (no stage-programs.sh) | same |
| D3 q (`pinned:` then exit 1) | the same refusal; 2 | same |
| D3 must-pass (e) | `pinned:`; stage-programs.sh runs; the build goes on | same |

- **K-4** in world a (`Q/c_k4`): `hdiutil detach /dev/disk91` (the recorded foreign image), then disk93. The world can see the fault.
- **K-5's edit** in world q: the build goes on after a failed pin test. In world p, the older "no pinned: line" refusal still catches it.
- **K-9's edit**: with target `tar get`, no detach, disk93 is left attached, and the line "no image this build attached … is attached" is false. With a plain target it behaves as the head.
- **Real `hdiutil info`** after the last run is identical to `hdiutil_0.txt`.

## W. Words
- **The header of `package-mac.sh` (:24-30) and the comments at :136 and :144-145** are TRUE against the runs. The phrase "says what it did" is WIDER for row g: there, no line says the detach was skipped.
- **The closing lines at :166, :175, :179, :189, :193 and :207** are TRUE.
- **The closing line at :182** is TRUE wherever it is printed at the head. It is WIDER as before this round: any image not in the record counts as "this build's".
- **The closing line at :185** was not reached in my worlds; it is TRUE by reading.
- **N3 does not print "after the bundler started"**, so the Minor of AFTER-BLIND ruling 5 does not arise.
- **The header of `pk_scripts.rs` (:21-26):** "K-4's edit" is WIDER (it is K-4's edit in the new shape). "it made a no-op" is a slip of grammar. Line 1, "read as text (none is run here)", remains TRUE.

## Findings against the lane
1. **Note: the Minor-2 rule leaves the path capture free.**
   - Where: `pk_scripts.rs` `IMAGE_RECORD`, which pins only `package-mac.sh:142`; the unpinned subject is `package-mac.sh:140`.
   - Reproduction: K-9 (`path = $0;` → `path = $1;`) keeps `pk_scripts` ok. In stand-in world a with target `tar get`, nothing counts as "ours": no detach, and "no image this build attached … is attached" is printed while disk93 is attached. Real target paths hold spaces (`package-mac.sh:125`).
   - Fix: pin `:140` together with `:142` as one window, with a red control that takes `$1`.
2. **Note: when the trap's first listing fails, the detach is skipped silently.**
   - Where: `package-mac.sh:165`. The failure of `for d in $(images_new | cut …)` is swallowed by the `for` word list.
   - Reproduction: world g (only the first `hdiutil info` after the bundler fails). No detach is tried. The next listing names disk93 "still attached" (true), with no line saying why.
   - Fix: a line naming the skipped detach, or a retry. Under ruling 7 this is recorded only; it is not a false line.

No lane RAN claim was contradicted by my runs. Reproduced: the r0 red at `:428` with the lane's message; K-4's red on "the L-2 filter"; the eight new control lines word for word; the lane's case-table rows n, e, s, a, b, f and c (head and BASE); and the scope result. A-6: the lane STATUS states the shim check before each of its 14 runs.

## Against the coordinator (apart)
- **AFTER-BLIND finding 1 is confirmed.** Ruling 8 ("K-4's exact edit") cannot be applied at the head, because ruling 4's image-path shape removed the line. 10b and my K-4 use "the filter removed" (ruling 3), and both are red on their own assertion. This is not against the lane: it said so in its ruling-8 line.
- **Finding 2 is confirmed. K-8 survives.** A pin of the PC guard needs:
  - `if ($code -ne 0) {` added to `WIN_PIN`. It is one exact code line (:103), so `pin_before_build` accepts it as it stands.
  - `$code = $LASTEXITCODE` cannot be pinned "once": it is three exact code lines (:101, :123, :158). Tying the guard to the pin's own exit code needs a window over ps1:100-106:
    - `$pinOut = (& cargo test … | Out-String)`
    - `$code = $LASTEXITCODE`
    - `$env:COAGENT_TAURI_CLI_SRC = $null`
    - `if ($code -ne 0) {`
    - `[Console]::Error.WriteLine($pinOut)`
    - `Refuse "the Tauri bundler differs …"`
    - `}`
- **Finding 3 (Note 3's placement)** did not bite: the guard sits before the trap.
- **Finding 6 is confirmed.** The PART 1 harness had worlds a, b, c and e only, and `l2run.sh:6` wrote into the PART 1 folder. I built the rest and redirected it.
- **Finding 7 is resolved by the lane:** controls 10 and 11 now assert their own phrases.
- **Finding 10 is confirmed:** r0 shows only the first new rule (`RECORD`).
- **Brief section 3:** its 8 GiB floor allows about four default-profile builds from Friday's 13 GiB. I used a no-debug profile for the mutants; the brief did not say how.

## For the owner
The fix for the false "nothing left attached" message and the other three small items work as ordered in every simulated case. Nothing outside the two allowed files changed. Two small test gaps remain (one on the Mac, one on the PC script's pin), and neither changes what the script does today.

## NOT CHECKED
- A real failed build and real `hdiutil` output. Ruling 1 forbids both, so the stand-in's `hdiutil info` text format is the PART 1 check's invention (AFTER-BLIND ruling 8).
- The PC: no PowerShell was run, and K-6 and K-8 are text only.
- Notes 4 and 6 of PART 1, and PART 2.
- The closed sets' limits:
  - Six mutants only.
  - My worlds fail every `info` call after the build (f) or only the first one (g). The "kept/gone fails, images_new succeeds" path (pm:185) was read, not run.
  - The full lane suite (82 control lines, licence runs) was not run; only the seven named tests were.
  - A space in the target was tested for rows 4 and 5 only.
