All ten run steps exit 0, every expected test count is met, the lint is clean apart from the known manifest warning, and step 6 is UNRUN as the order said; the only gap is that the commands are not echoed as typed.

# WO-G2 results, read against the order (reader, 2026-12-07)

Order: `2_Project_Files/friday/briefs_drafts/2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303.md` (61 lines by wc -l, read whole; O:n).
Mail: friday-laptop-agent@ inbox, "[Windows agent - Friday] WO-G2 results", 2026-12-07T07:58:32Z. Saved in `pc_results/2026-12-07_WO-G2/`: body.txt (3560 bytes = the JSON text length) and 11 attachments. `wc -c` equals the JSON size for all 11: B1 4379, B2 2636, exits.txt 111, L1 4055, L2 497, L3 497, L4 839, T1 3270, T2 819, T3 3709, v 326. Same as the step 7 `out` listing (body:75-85). Each `C:\c2c\g2\*.log` is 2 bytes smaller (body:57-68), which fits the CRLF that Set-Content adds. Bytes via the attachment route's `download_url`.

## Steps

| Step | exits.txt | Order expected | Log shows (deciding line) | Verdict |
|---|---|---|---|---|
| 0 | (none asked) | Test-Path False; toolchain starting 1.100.0; size line; bundle 4246862 / 4b27c597... (O:14-19) | body:31 `Test-Path C:\c2c\g2 -> False`; body:33 `1.100.0-x86_64-pc-windows-msvc`; body:37 `Bundle: 4246862 bytes, SHA256 4B27C597D268EB62EBD7EE9B7E1EC3430DFD44FBD9AA81678298FB3AD459CE3E (match)` (the same 64 characters as O:19, case aside) | MATCH |
| 1 | (none asked) | HEAD fcfe303... in full, status empty, two eol lines (O:23) | body:39 `HEAD fcfe303fbcd055cc61cbd1c64064beaeb5c362b3; status: (nothing)`; body:40-41 `i/lf w/lf attr/text=auto eol=lf` for Cargo.toml and hooks.nsh | MATCH |
| 2 | `v exit 0` (exits:1) | rustc starts `rustc 1.100.0` (O:27) | v.log:1 `rustc 1.100.0 (0ef1bc386 2026-11-09)` | MATCH |
| B1 | `B1 exit 0` (exits:2) | exit 0, else STOP (O:31) | B1:124 ``Finished `release` profile [optimized] target(s) in 1m 11s`` | MATCH |
| B2 | `B2 exit 0` (exits:3) | build coagent (O:33) | B2:78 ``Finished `dev` profile [unoptimized] target(s) in 19.15s`` | MATCH |
| L1 | `L1 exit 0` (exits:4) | clippy lib+bin -D warnings (O:36) | L1:114 ``Finished `dev` profile ... in 17.08s`` | MATCH |
| L2 | `L2 exit 0` (exits:5) | clippy win_redirect_check (O:38) | L2:10 `Checking coagent-daemon`; L2:11 `Finished ... in 0.53s` | MATCH |
| L3 | `L3 exit 0` (exits:6) | clippy pc_code_win (O:39) | L3:10 `Checking coagent-daemon`; L3:11 `Finished ... in 0.49s` | MATCH |
| L4 | `L4 exit 0` (exits:7) | clippy coagent-relay lib (O:41) | L4:21 `Checking coagent-relay`; L4:22 `Finished ... in 6.45s` | MATCH |
| T1 | `T1 exit 0` (exits:8) | 10 passed (O:46) | T1:80 (below) | MATCH |
| T2 | `T2 exit 0` (exits:9) | 1 passed (O:48) | T2:17 (below) | MATCH |
| T3 | `T3 exit 0` (exits:10) | datadir 7+1 ign, guards 5, guest 6+1 ign, rules 16 (O:50) | T3:24, 35, 48, 70 (below) | MATCH |
| 6 | (none) | `UNRUN: 6: by the order.` (O:53) | body:16 `UNRUN: 6: by the order.` | UNRUN (by order) |
| 7 | (none) | two listings, Downloaded count, cargo-home line again (O:56-59) | body:50-68, 71-85, 88, 89-91 | MATCH |

exits.txt: 10 lines, all `exit 0` (copied at body:4-13).

## Test logs

- T1 (win_redirect_check), T1:80: `test result: ok. 10 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 1.24s`. Expected 10: MATCH. Ten `... ok` lines (T1:69-78).
- T2 (pc_code_win), T2:17: `test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.11s`. Expected 1: MATCH.
- T3, win_datadir, T3:24: `test result: ok. 7 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 0.03s`. Expected 7+1: MATCH.
- T3, win_guards, T3:35: `test result: ok. 5 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.04s`. Expected 5: MATCH.
- T3, win_guest, T3:48: `test result: ok. 6 passed; 0 failed; 1 ignored; 0 measured; 0 filtered out; finished in 1.08s`. Expected 6+1: MATCH.
- T3, win_rules, T3:70: `test result: ok. 16 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 2.50s`. Expected 16: MATCH.

Keyword counts with `grep -c -i` per file, as FAILED / panicked / error / warning / UNRUN / ignored, with `... ok` as the control:
- T1: 1/0/2/2/0/1, control 10.
- T2: 1/0/0/2/0/1, control 1.
- T3: 4/0/0/2/0/6, control 34 (= 7+5+6+16).

Every hit, read:
- The FAILED hits are all `0 failed` inside the result lines. Case-sensitive `FAILED` gives 0 in each file.
- The `ignored` hits are `0 ignored` / `1 ignored` in the result lines, plus the two ignored tests:
  - T3:15 `test a_junction_inside_the_profile_is_refused ... ignored, needs a junction made by hand: see the doc comment`
  - T3:40 `test ctrl_c_stops_cleanly ... ignored, needs a person to press Ctrl-C: see the doc comment`
- The `error` hits in T1 are test names: T1:70 `test absent_says_error_and_creates_nothing ... ok` and T1:71 `test outside_the_profile_says_error ... ok`.
- The `warning` hits (2 per file) are the manifest warning, quoted below.
- panicked 0 and UNRUN 0 in all three files (controls as above).

## Lint logs (and the build logs)

The only warning lines in all nine logs (`grep -c '^warning'` = 2 in each of B1, B2, L1-L4, T1-T3):
- line 1: ``warning: unused workspace dependency `rand_core` `` (`--> Cargo.toml:38:1`)
- line 9: `warning: workspace (manifest) generated 1 warning`

A cargo manifest lint, not a clippy lint on code (the helper says the same, body:15).

Errors: `grep -c '^error'` = 0 in every log. The control is `Finished` = 1 in each lint log. Every `-i error` hit in B1, B2 and L1 is the crate name `thiserror` or `thiserror-impl`. L2-L4 have 0 hits.

## Facts asked for

- Versions (v.log:1-11): `rustc 1.100.0 (0ef1bc386 2026-11-09)`, host `x86_64-pc-windows-msvc`, `LLVM version: 23.1.5`, `cargo 1.100.0 (3acc79c0c 2026-11-05)`, `clippy 0.1.100 (0ef1bc3860 2026-11-09)`, `git version 2.53.0.windows.2`, `pwsh 7.6.10`.
- HEAD: body:39 `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`, the order's sha.
- Bundle: body:37 gives 4246862 bytes and the hash `4B27C597...59CE3E`, against 4246862 and `4b27c597...59ce3e` (O:19): equal. The step 7 listing also gives `g2.bundle 4246862` (body:60).
- Downloaded: body:88 `Downloaded count: 0`. My `grep -c -i Downloaded` gives 0 in all nine logs (control: `Compiling` 114 in B1, `Checking` 86 in L1).
- Cargo home before (body:35-36): `<PROFILE>\.cargo\registry 944869247`, `<PROFILE>\.cargo\git   (absent, empty sum)`.
- Cargo home after (body:90-91): `registry 944869247`, `git ` (empty). Unchanged, and the same number as WO-G1. "absent" is the helper's word; an empty folder prints the same thing.
- body:92: `Written outside C:\c2c\g2: nothing measured (no Downloaded lines, cargo home unchanged; compiler scratch in the system temporary folder not measured).`
- Run window, as the mail gives it (body:1): `Run 18:54-19:01 local (2026-12-07)`. "No dialog" (body:1) is the helper's word; a log cannot show an absence.

## Commands the helper changed (quoted, body:44-48)

- "Step 0: the existence check, toolchain list, size line, New-Item and the bundle save/hash were run in ONE call (the order lists them as separate lines); the bundle was saved by my mail-attachment download (Invoke-WebRequest to C:\c2c\g2\g2.bundle)."
- "Step 1: "2>&1" added after git clone; status printed inside "status [ ]"."
- "B1, B2, L1-L4: "| Select-Object -Last 3" added after Tee-Object (display only; the .log files are whole)."
- "T1: "| Select-String '^test |test result:|UNRUN' | % Line" added after Tee-Object; T2: "... '^test |test result:|error' ..."; T3: "... 'Running |test result:|FAILED|panicked|^error' ..." (display only; logs whole)."
- "Step 7: run as written, in one call together with the mail (a first attempt of that call failed to parse in my own code and ran nothing)."

Read:
- The display filters come after Tee-Object, so the logs are untouched (byte counts agree).
- Step 0 in one call: whether it would have stopped on True is not shown; the result was False.
- "ran nothing" (step 7 first attempt) is the helper's word.

## MISSING (against the RESULTS MAIL list, O:61)

- "every command as you typed it, marking any change": the mail gives only the changes (body:43-48), not the typed commands. The commands as typed are NOT SHOWN.
- Step 1 status: the helper says it printed `status [ ]`, but the body carries only `status: (nothing)` (body:39), not the raw line.

Everything else on the list is present.

## For Friday

- No decision is needed to accept WO-G2. Main at fcfe303 builds, lints by named target and passes its Windows tests on the PC.
- Optional: the rand_core manifest warning (Cargo.toml:38) is in every log, as in WO-G1.
- Two Windows tests stay ignored by design (a hand-made junction, a person pressing Ctrl-C; T3:15, T3:40). They are untested on Windows until someone orders a manual run.
- If "every command as typed" matters for the record, ask the helper for its typed blocks; no result depends on them.
