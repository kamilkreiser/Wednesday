VERDICT: NO GO — head 2f27833b8dd41664eade264d394c16c65604819e

Seat QA-LAUNCH-3, the one independent DELTA check of lane LAUNCH's fix round (CoAgent, project "Claude to Claude"). Brief: `<bd>/2026-12-08_coagent_QA-LAUNCH-3_check_brief.md`; binding: its RULED section and the AFTER-BLIND file's RULED section. `H` = `2f27833b8dd41664eade264d394c16c65604819e`, `H0` = `68cd610ac1a5d54547917e7d088d26eca4047061`, `M` = `3266ab971e28b7827e26e761f420d412b02b1a5c`, `Q` = `/private/tmp/ql3-2f27833`. Evidence: `<rev>/gate_launch_3_tests/` (`MANIFEST.sha256` last). Started 2026-12-08 07:52:34 AEDT; every cell but (R) done 08:15.

## BLUF
0. **NO GO, on cell (R) only: N15.** The one real launch WAS run (11:05:48, released by ADDENDUM-1). It started exactly ONE `claude` with the planned argv, folder and no listed variable name, and stopped cleanly; but two of R7's graded hashes changed while it ran: `~/.claude/settings.json` (written 17.1 s after LAUNCH NOW) and the `~/.claude/plugins` listing (two `synced/` marketplace-state entries, +7 s). Which process wrote them is NOT proven: five other Claude Code sessions shared `~/.claude` throughout. Closed fix list below.
1. **No NO GO reason in the delta cells (D)-(N).** `H0`→`H` is exactly the four ordered fixes in the five ordered paths; no dependency or pinned test changed.
2. **R1 holds:** a variable whose name begins `ANTHROPIC_` and holds a line break (or byte 0x01, or is the bare prefix plus a line break) makes the launch file print the one ordered line and exit 1 before anything starts; values holding line breaks, `=` or 0x01 never trigger it; the carried environment rows pass exactly as at `H0`. Lower-case `anthropic_…` names still reach the window: reported, proposed grade Note (not a NO GO kind here).
3. **R4 holds:** "Ready to start." is never shown under a blocked part; a Plan part's own refusal keeps its words; nothing starts in a blocked row. Side effect: a refused start's text now ends with "Nothing can be started until the parts above are ready."
4. Suite from a clean clone green (57 / 86 / 0; README block 56 / 85 / 0); all six mutants red on their own assertions; no new sentence false. Notes only: one ambiguous doc parenthesis, one run-on refusal text, a test-hygiene point.
5. **(R) was run once.** The lane does not land before one real launch is observed at the head that lands with R7's graded hashes unchanged (or the coordinator re-rules the graded set).

## Section 0 facts (all as the brief gives them)
- `ls-remote origin launch main`: `2f27833b…` (= H), `3266ab97…` (= M).
- `merge-base --is-ancestor H0 H` exit 0; `M H` exit 0. `log H0..H`: three commits, one parent each (`e7ab4e1` R1, `43bcf2b` R4, `2f27833` words); no merge.
- Lane STATUS last two non-empty lines: `2f27833b8dd41664eade264d394c16c65604819e` / `READY FOR QA LAUNCH`.
- LaunchAgents record 0: `44ff8f74714df2fae8cfc80e1fa2b5b7bea507b62ec2ef744c6e4c4d5e28e590`. `/private/var/select/sh` → `/bin/bash` (bash 3.2 as `/bin/sh`; AFTER-BLIND RULED 5 met).
- Python `/usr/bin/python3` (Xcode shim; its six added variables ignored by the comparers, seen exactly in row x4).
- Sockets: `Q` 24 bytes; longest home socket 96 bytes (bound 103); (R) 85; scratch `Q/it` 27, README scratch 30 bytes (bound 32).

## The blind list and the comparisons
BLIND LIST BL-1…BL-8 and the comparer rules for (A) are in STATUS (written 07:54, closed 07:54:50; AFTER-BLIND opened 07:54:50). Copied in `STATUS_QA_LAUNCH_3_copy.md` in the evidence folder.
- **Lane tests my list did not have:** the newline row in a MIXED environment (removable names + listed names + kept hostile values, with exact-stderr and two absent-file assertions); red control 3 (the real file with the four lines cut lets the name through, independent of the copy compare); `plan_waits` driving `combine` with each of the four parts blocked, both halves and the all-OK case; red control 2.
- **My items the lane did not test:** 0x01 name (x3), bare prefix + LF (x5), empty environment (x4), lower case (lc1, lc2), a kept value holding `<LF>ANTHROPIC_Z=1<LF>` and 0x01 in an `ANTHROPIC_` value (x6, x7); the Plan rule through the real `gather` with a REAL refused Plan part (pl1, pl2); the start refusal text's new tail; the copy compare masking product-only mutants (MX-1/MX-2); that the refusal's pipeline equals the removal loop's (by program: first three stages byte-equal).

## (D) What is unchanged — TESTED; PASS (N11 not triggered)
- `diff --name-only H0 H`: exactly the five ordered paths. numstat: `mod.rs` 16/7, `plan.rs` 5/1, `ln_check_states.rs` 53/0, `ln_mac_script.rs` 66/1, `claude.js` 2/1. Each diff read whole and saved with its sha256 (`diffs/`).
- Every hunk named: `plan.rs` (1) R1; `mod.rs` (3) R2+R3 doc, R4 doc, R4 body; `claude.js` (1) R2; `ln_mac_script.rs` (5) R1 (doc, copy+const, `run_nl`, row, red control 3); `ln_check_states.rs` (3) R4 (`plan_waits`, call, red control 2). None outside R1-R4.
- Pinned tests: blob ids equal at `H0` and `H` (`as_client_has_six_commands` 9ade0000…, `as_handler_list_is_closed` 433b7830…, `as_web_view_rules` 8f92c648…); control `ln_mac_script` shows two ids.
- `diff --name-only M H | wc -l` = 30; the owned-path filter prints nothing; its control prints `apps/desktop/ui/app.js`.
- Both `Cargo.lock`, the three `Cargo.toml`: ids equal at `H0` and `H`.

## (A) The refusal — TESTED; PASS (N5, N1 not triggered)
Harness: QA-LAUNCH-2's, carried and changed only as STATUS shows by `diff` (folder name; fake-open now runs the file as a child and records its exit, stdout and stderr; `r_launch` without the long waits; the new rows). Built in `Q/hx`/`Q/thx` (`Compiling coagent-app v0.0.1 (/private/tmp/ql3-2f27833/hx/apps/desktop/src-tauri)`). Rows 07:58:57-07:59:16, 1.0-3.1 s each.

| row | file exit / stderr | stand-in | names reaching (ANTHROPIC_ or listed) | kept values | Q/out, home outside L | grade |
|---|---|---|---|---|---|---|
| e1, e1b, e1c, e1d, e1e | 0 / empty | ran | none | exact | none | PASS, = H0 |
| e1f | 0 / empty | ran | none | exact (bash re-writes `BASH_FUNC_qa%%`'s text, not run; identical at H0) | none | PASS, = H0 |
| x2 `ANTHROPIC_NL<LF>X` | 1 / the R1 line + LF | not run | — | — | none | REFUSED (at H0 it reached) |
| x3 `ANTHROPIC_A<0x01>B` | 1 / the same line | not run | — | — | none | REFUSED ("line break" inexact: known) |
| x4 empty environment | 0 / empty | ran | none | received only `OLDPWD`, `PWD` (the work folder), `SHLVL=0` and the Python shim's six | none | PASS |
| x5 `ANTHROPIC_<LF>` | 1 / the line | not run | — | — | none | REFUSED |
| x6 values with LF | 0 / empty | ran | none (`ANTHROPIC_QV` removed) | `QA_V` = `x<LF>ANTHROPIC_Z=1<LF>` exact | none | PASS |
| x7 `ANTHROPIC_QW=a<0x01>b=c` | 0 / empty | ran | none (removed) | exact | none | PASS |
| x8 E1 + x2's name + `ANTHROPIC_OK=1` | 1 / the line | not run | — | — | none | REFUSED |
| lc1 `anthropic_nl<LF>x` | 0 / empty | ran | lower-case name REACHES | exact | none | reported |
| lc2 `anthropic_x` | 0 / empty | ran | lower-case name REACHES | exact | none | reported |

- The carried rows' window environments equal QA-LAUNCH-2's records at `H0` name for name and value for value (folder substituted; `logs/A_vs_H0.log`).
- In each row the argv after the program is `--plugin-dir <P(home)>`; the home changes only at `L(home)` and `F(home)`.
- The app's start answer in the refused rows is `Ok("A Terminal window was opened …")`: the opener returns at once, and the refusal shows only in the window.
- READ at `H` (x2's `F(home)`, sha256 `156a1351…`): the four refusal lines (10-13) hold no non-printing byte but LF (`od -c`). Before `exit 1` the shell runs only: `cd -- '<work>' || exit 1`, `set -f`, `IFS=<LF>`, `set --`, the `[ -n "$(…)" ]` test (five programs by absolute path, `LC_ALL=C`; only `x` bytes come back), the fixed `echo … >&2`. Nothing from a name or value is run, expanded as code or exec'd.
- `repro_x2.py` over x2's `F(home)`: `exit 1 ANTHROPIC names reaching the program: []`.

## (PL) The Plan rule — TESTED; PASS (N6 not triggered)
- b1: ready, "Ready to start.", opened: identical to `H0`.
- b2-b8, b15, g1, g3, g4, g5 (start added to g5): `ready` false; the other four parts equal to `H0` line for line; the Plan part now `{ok: false, ["Nothing can be started until the parts above are ready."]}` (at `H0` `{ok: true, ["Ready to start."]}`); opener not called; no `F(home)`.
- pl1 (`L(home)` a link, all else OK): the Plan part keeps its own "The start file cannot be written: … is a link; CoAgent does not follow links to its add-on folder."; not started.
- pl2 (the same, no daemon): the Plan part keeps that own line (not the waits text); start refused with both lines.
- PLAN_WAITS_TEXT read by program from `words.rs` at `H`. No write outside `L(home)`/`D`/`service` (g4: `app.log`, as at H0); `Q/out` unchanged.
- READ at `H`: `combine` `mod.rs:116-138`; `blocked_lines` `mod.rs:476-484`; `check`'s fallback `mod.rs:497-506` (five blocked parts; the Plan part is not OK, so it keeps the fallback's line: unchanged).

## (RC) The lane's new guards — READ + TESTED
- `ln_mac_script` alone: exit 0 (23 s); `ln_check_states` alone: exit 0 (3 s). Lines quoted in STATUS: the newline-row line, red control (`'` row), red control 2, red control 3 (mac); red control, red control 2 (states). No NOT RUN / SKIPPED.
- (a) Each plants the fault its message names. The newline row asserts exit 1, stderr EXACTLY the line (so `cd`'s exit 1 cannot pass it), and two absent records. Red control 3 fires at `env_ok`'s ANTHROPIC_ rule, reached only when no REMOVED name arrived; its message lists the whole recorded environment, whose only ANTHROPIC_ key is `ANTHROPIC_NL\nX`. Red control 2 names "the Plan part is … Ready to start."
- (b) Neither can pass emptily: exact values, `PLAN_WAITS_TEXT` imported, not retyped. Limit: `plan_waits` drives `combine` with a literal refused Plan text; the real `gather` route is shown by (PL), not by a lane test.
- (c) `assert_eq!(MAC_REMOVE, REMOVE)` (`ln_mac_script.rs:216` at H) runs before the behaviour rows: MX-1 and MX-2 are red THERE, on text equality (see (M) and weighing (b)).
- Note (test hygiene): red control 3 does not clear `rec/env` before its run; a stand-in that failed to run would leave red control 2's record, which would fail with a DIFFERENT message ("ANTHROPIC_MADE_UP_ONE reached the window"). So it cannot fire silently with the same words.

## (T) The suite from the clean clone — TESTED; PASS (N14 not triggered)
- cwd `Q/h`, target `Q/th`: build 0 (1 s; the lib already compiled by (RC) in `Q/th`, as ordered), fmt 0 (2 s), clippy 0 (12 s), test 0 (190 s). `Compiling coagent-app v0.0.1 (/private/tmp/ql3-2f27833/h/apps/desktop/src-tauri)` in the clippy and test logs (and RC's).
- **57** `test result: ok`, **86 passed, 0 failed, 0 ignored**, as the brief gives. The same 86 test names as QA-LAUNCH-2's `H0` log.
- Red-control / NOT RUN / SKIPPED lines: 182; against `H0`'s log exactly two added (`ln_check_states` red control 2, `ln_mac_script` red control 3), none removed. SKIPPED `ln_spawn_pc_console` (Windows only); `pk_bundler_pin` "the pin was NOT checked" (as at H0).
- **README block:** EXIT 0 in 230 s, **56 / 85 / 0**, three `Compiling coagent-app … (/private/tmp/ql3-2f27833/h/…)` lines. Run as written (`<folder>` → `ql3-2f27833/rd`, `. scripts/env.sh` first, `bash -e -x`, `env -i`) EXCEPT its closing four-target `cargo deny` loop, which this brief forbids: one correction of mine, a finding against the coordinator.
- 57/86 vs 56/85: `as_join_blob_child` counted twice under `--nocapture`, as the brief says.

## (M) Mutants — TESTED; all 6 RED (N14 not triggered)
| mutant | first red | message |
|---|---|---|
| MX-1 product cut | `ln_mac_script.rs:216` | the copy compare (`set --\nfor n` vs `set --\nif [ -n`) |
| MX-1p both cut | `ln_mac_script.rs:259` (= :263 at H) | newline row: exit `Some(0)`, want `Some(1)` (stand-in ran) |
| MX-2 product `exit 0` | `ln_mac_script.rs:216` | the copy compare |
| MX-2p both `exit 0` | `ln_mac_script.rs:263` | newline row: exit `Some(0)`, stderr holds the line, want `Some(1)` |
| MX-3 rule literal | `ln_check_states.rs:251` | "part 0 blocked: a refused Plan part became … Nothing can be started …" |
| MX-4 `H0`'s rule | `ln_check_states.rs:251` | "part 0 blocked: the Plan part is … Ready to start." |
- Each in its own copy and EMPTY target; every log shows its `Compiling coagent-app … (/private/tmp/ql3-2f27833/m<n>/…)`; 21-22 s each.
- Harness re-runs, each its own copy (`mutant + qa_ln_run.rs`) and target: x2 on MX-1p, the name REACHES the stand-in; x2 on MX-2p, file exit 0 with the line, no program, the app answers "opened"; pl2 on MX-3, the Plan part's own refusal replaced by the waits text; b2 on MX-4, "Ready to start." (ok) under the blocked Program part. Each fault reported.

## (W) The words — READ + by program; PASS (N13 not triggered)
Swept: the 148 added lines of `git diff -U0 H0 H` and the three messages (14 lines hold one of the nineteen words; control found). Full table in STATUS; summary:
| where (H) | sentence | grade |
|---|---|---|
| `launch/mod.rs:15-17` | "… nothing else is removed (a stale regular `.new` is, ADDENDUM-1 B3)." | true (one removal in `src/launch/`, `mod.rs:586`) |
| `launch/mod.rs:21` | "Covered by main's `--gate-dir <CoAgent>` on the Mac; a gated agent's write is denied (shown by the check)." | true in substance (`service/daemon.rs:143-160`; QA-LAUNCH-2 (P), daemon code unchanged); "(shown by the check)" is ambiguous in a module where "the check" is the app's five-part check: Note |
| `launch/mod.rs:22-24` | "… still never trusted: at every start it is compared …; a link … refuses the start." | true |
| `launch/mod.rs:113-115` | combine's doc (R4) | true ((PL)) |
| `launch/plan.rs:209-212` | the refusal doc, the 0x01 sentence | true (x2, x5, x8; x3) |
| `plan.rs:16-19`, MAC_REMOVE doc, its two `#` lines (kept by R1) | "every `ANTHROPIC_*` variable" not passed; "No name or value is run." | true at H (every upper-case name removed or refused; nothing run); lower case outside the words (RULED 3) |
| the refusal line | "CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove." | true (x3's 0x01: known, excepted) |
| `ui/claude.js:1-3` | "… (also when the page loads already showing it)." | true (`claude.js:53-66`) |
| test docs and comments (`ln_mac_script.rs:11-13`, `:68`, `:145`, `:255-256`, `:303-304`; `ln_check_states.rs:201-202`, `:302`) | — | true ((RC)) |
| commits `e7ab4e1`, `43bcf2b`, `2f27833` | the three subjects | true |
| lane STATUS, the two dated correction lines (`:179`, `:147`) and the NOT VERIFIED list | — | true |
- No sentence claims a real `claude` run, a window opened or a PC run. Rulings named only as addenda in the added lines; card ids: 0.

## (N) Names — TESTED; PASS
- 134 needles on the command line only (owner and account names, user and host names, home path, drive and workspace parts, every folder name under `!CODING` and one level below, the WO records' PC user names); forms plain/any case, URL, backslash, JSON `\u`, UTF-16LE; over the added lines and messages; output 12-hex hashes.
- 159 hits, all generic words that are also folder names (Claude, coagent, tests, Agent, and, main, …). No personal, account, machine or path name. Controls (through a pipe, no file): a planted surname line and its `\u`-escaped form, both found. Card ids: 0.

## (R) The one real launch — TESTED; NO GO N15 (one reason)
Released by `<bd>/2026-12-08_coagent_QA-LAUNCH-3_ADDENDUM-1_owner-at-the-mac.md` (line in pane 11:04:29; read 11:04:36). Conditions held (1 min; `Q/tr/debug` and the harness binary present). R2 11:05:40; `LAUNCH NOW: Tue  8 Dec 2026 11:05:48 AEDT`; R7 11:06:16 (28 s). Records: hashes, sizes, names and pids only (`L/` in the evidence folder).
- **R1:** home `Q/L/h` 0700; `Q/L/h/.local/bin/claude` a link to the owner's canonical program `~/.local/share/claude/versions/2.1.339` (mode 0755); work folder `Q/L/ws` 0700; add-on rendered with `Q/tr/debug` (`Ok(Written)`); settings by main's writer (`Ok(())`); Service `Running`, daemon pid 5910; check READY. Claude part: "Version: 2.1.339 (Claude Code)" and "This Claude Code version is newer than the versions CoAgent was tested with. …"; Plan "Ready to start.".
- **R4:** one start, production opener `/usr/bin/open`: `Ok("A Terminal window was opened for /private/tmp/ql3-2f27833/L/ws. The first time, Claude Code asks whether you trust this folder.")` in 0.134 s. `F(Q/L/h)` sha256 `b15158b7…`, 1063 bytes, mode 0700, byte-equal to the plan. Service Quit `Exit`; harness `1 passed`, exit 0.
- **R5:** exactly ONE new `--plugin-dir` pid (5992), the same 3 s later. argv = the plan's program + `--plugin-dir /private/tmp/ql3-2f27833/L/h/Library/Application Support/CoAgent/plugin`; cwd = `/private/tmp/ql3-2f27833/L/ws` = the plan. 27 variable names, none of `CLAUDE_CONFIG_DIR`, `CLAUDECODE`, `CLAUDE_CODE_ENTRYPOINT`, `ANTHROPIC_*`. Parent chain: claude ← `-zsh` ← `login` ← `/System/Applications/Utilities/Terminal.app/Contents/MacOS/Terminal`.
- **R6:** SIGTERM once at about 20 s; gone in 0.67 s; no `--plugin-dir` process left. No typing; no dialog reported.
- **R7** against R2: `settings.local.json` absent (same); LaunchAgents same (= record 0); real CoAgent folder absent (same); `~/.claude` top-level names same (no new name); plugins entry count 1090 (same). **Changed: `~/.claude/settings.json`** (`1a518679…`, 2228 bytes, last written 2026-11-03 → `54a6bcd1…`, 2925 bytes, written 11:06:05, LAUNCH NOW + 17.1 s); **changed: the `~/.claude/plugins` listing** (`synced/<id>/.marketplaces.json` 392 → 661 bytes and `synced/<id>/.last-complete-round` 37 → 37 bytes, both at + 7 s). `~/.claude.json` changed at + 20.0 s, the SIGTERM (not graded).
- **Attribution NOT proven.** For the launch: `settings.json` had not changed for 35 days while the same five other `claude` sessions ran, and both changes fall in the launched process's 20-second life. Against: those sessions shared `~/.claude` the whole time, and no per-process write record was possible (`fs_usage` needs root). No file content was read.
- Daemon stopped through its Service; `pgrep -fl coagentd` and `pgrep -fl '/private/tmp/ql3-2f27833'`: nothing of mine.
- **Grade:** N15's "a changed hash of R7's graded files" is met (two files, one reason). Its other clauses (argv, folder, listed names, a second window or process): not met.

## Weighing the AFTER-BLIND's points
**(a) The shell.** Every row ran under this Mac's `/bin/sh` = bash 3.2. Here the refusal is what keeps the promise: at `H0` bash passed `ANTHROPIC_NL<LF>X` to the program (x2 at H0), at `H` the file refuses. On a Mac whose `/bin/sh` drops non-identifier names (dash, zsh as sh, by the second reader's run, not mine), nothing would reach the window, so the promise would still hold, but the newline row would see exit 0 and FAIL there. It would fail loudly, not pass for another reason. Not checked by me (RULED 5).

**(b) The two copies.** Yes: for MX-1 and MX-2 the copy compare at `:216` fires first and the behaviour row is never reached. That still pins the product: any edit of `MAC_REMOVE` turns the suite red. MX-1p and MX-2p show the behaviour row catches a wrong shared text, on its own exit-code assertion. No promise is left unpinned; the cost is that a product-only change is reported as "text differs", not as the behaviour it breaks.

**(c) Lower case.** `anthropic_nl<LF>x` and `anthropic_x` reach the window (lc1, lc2), at `H` as at `H0`. The kept sentences say `ANTHROPIC_*`, and macOS variable names are case-sensitive; that Claude Code reads only the upper-case names is UNVERIFIED (not re-read from documentation today). **Proposed grade: Note.** The lane's own PC lists compare without case (`NEVER_PASS`), so the Mac file's case-sensitive match is an inconsistency worth one owner ruling. If wanted: match `[Aa][Nn]…_` in the file's sed, or say "upper-case" in the sentences.

**(d) R4's side effects.** Exactly as the order lists: every refused start whose Plan part was OK now ends with the waits sentence (b2-b15, g1-g5); the Plan part's own refusals show whatever the other parts are (pl1, pl2); `check`'s fallback unchanged (READ). One more, seen in b15, g3, g4: main's not-ours line has no final full stop, so the joined text reads "… until it is gone Nothing can be started until the parts above are ready." A run-on sentence the new join makes visible: Note.

## Findings against the lane
**NO GO reasons:** one. **N15** (cell (R)): `~/.claude/settings.json` and the `~/.claude/plugins` listing changed during the real launch (above). Attribution to the launched process probable, not proven.

**CLOSED fix list (the only things that lift this NO GO):**
1. **Attribute the change.** One real launch at the head that lands, with no other Claude Code session running on the Mac (or with a per-process write record), and R2/R7 as here. If the graded hashes stay the same, N15 is lifted without a code change. If they change, go to 2.
2. **If the launched Claude Code writes them:** the coordinator rules, with the owner, ONE of: (a) a change to the launch so the user's settings and plugin state are not written (any such change re-checked by a delta check with cells (A), (PL) and (R)); or (b) the graded set of R7 re-ruled to exclude what the owner's own Claude Code writes by itself at start (e.g. marketplace sync state, settings it updates), with that written into the lane's words for the owner ("CoAgent starts your own Claude Code with your own settings; Claude Code itself may update them").
Nothing else is on this list; every other cell is GO WITH NOTES as written.
**Major:** none.
**Minor:** none.
**Notes:**
- **N3-1** `launch/mod.rs:21` "(shown by the check)": ambiguous; in this module "the check" is the app's five-part check, which shows nothing about the gate. Reproduce: `git -C <repo> show 2f27833:apps/desktop/src-tauri/src/launch/mod.rs | sed -n '5p;21p'`. Fix: "(shown by the independent check's live gate request)".
- **N3-2** The refused-start text after a not-ours Program line: "… until it is gone Nothing can be started …". Reproduce: row b15 (`qa_ln_run --exact b15`). Fix: end main's line with a full stop where it is joined, or join with ". ".
- **N3-3** Lower-case `anthropic_` names reach the Mac window (lc1, lc2). Proposed grade above.
- **N3-4** In refused rows (x2, x3, x5, x8) the app answers "A Terminal window was opened for …" while the window then shows the refusal and runs nothing. By design (the opener cannot see the file's exit); worth one sentence to the owner.
- **N3-5** Red control 3 does not clear `rec/env` before its run (see (RC)); harmless as shown.
- QA-LAUNCH-2's Minors L-m2, L-m3, L-m4 and Notes N-1 to N-11 are carried, not re-graded (AFTER-BLIND RULED 2); no row of mine shows one of them changed.

## Findings against the coordinator
- **This brief, (R)/R7:** the graded hashes cover files that every running Claude Code session on the Mac may write (five other sessions shared `~/.claude` during the launch), and the cell has no way to attribute a write. A changed hash can therefore not be pinned on the product; the closed fix list asks for the attribution.
- **My process fault in (R):** the harness was given its cwd `Q/L` by `( cd … && … )` in a subshell; the brief says never `cd` (inside `Q` only).
- **This brief, (T):** the README block as written ends with the `cargo deny` licence loop, which the same cell forbids. I cut that loop (one correction) and ran the rest; the block was therefore not run fully "as written".
- **This brief, harness list:** `silent.py` is needed by the carried rows b3 and g5 but was not in the list of carried scripts; I copied it unchanged (sha256 equal).
- **This brief, (PL) pl2:** "the same" as pl1 cannot reuse pl1's link target (l4's setup refuses an existing folder); pl2 links to `Q/out/l2`.
- Literals corrected: none of the brief's line numbers failed (`ln_mac_script.rs:182` at H0 is `:216` at H; the AFTER-BLIND's [READ-H] numbers matched).
- My own process fault, corrected: the first tools links were made one level wrong; moved to `Q/_quarantine_20261208/` (nothing removed) and re-made.

## For the owner, in plain words
- **What changed since the last check:** three small commits. The launch file now refuses a variable it cannot remove; the "Start" line no longer says "Ready to start." while something else is not ready; three comments now say what the code does.
- **What the launch file does with a variable it cannot remove:** if your shell holds a variable whose name begins `ANTHROPIC_` and contains a line break (only a program could set such a name), the Terminal window prints "CoAgent did not start Claude Code: a variable whose name begins ANTHROPIC_ holds a line break, which CoAgent cannot remove." and stops; Claude Code is not started. CoAgent itself will still say it opened a window. Every ordinary `ANTHROPIC_…` variable is removed as before. Names in lower case (`anthropic_…`) are not removed; whether that matters is your call (proposed: a note).
- Nothing was written outside CoAgent's own launch folder in any row.
- The one real launch with your own Claude Code was made at 11:05:48: one Terminal window, your own Claude Code in a test folder, stopped after about 20 seconds. It started exactly as planned. But your `~/.claude/settings.json` and two plugin-sync files changed while it ran (and nothing else that was checked). I did not read them; most likely your Claude Code updated them itself as it started, but another of your open Claude Code sessions could have. If you know of a change you made to your settings around 11:06, please say so.

## What was NOT checked
- (R): which process wrote `settings.json` and the plugins `synced/` files (NOT proven); what changed inside them (not read, by rule); the window itself (no screenshot; the owner closed it); the trust question's answer (none given); the refusal line in a REAL window (no hostile variable in the owner's shell; refusal shown only by (A)).
- Every QA-LAUNCH-2 cell not re-run, standing for unchanged code: (H) beyond (D)'s checks, (F), (V), (B) beyond the rows named in (PL), (S), (PG) beyond g1/g3/g4/g5, (Y), (Q), (E) beyond e1-e1f, (L), (P), (K), (C) beyond the listings of my rows, (S7), (G7), (X).
- A `/bin/sh` other than this Mac's bash 3.2 (dash, zsh as sh).
- The installed, unsigned app; the PC (any run or type-check); Windows quoting; the trust question, `/mcp`, a gated tool call; a real `coagent-app` window and the tray.
- `scripts/check.sh`, the root red scripts, root `cargo test --workspace`, `cargo deny`, `cargo xwin` (forbidden); the README block's `cargo deny` loop (cut).
- The lane's red-first runs.
- That Claude Code reads only upper-case `ANTHROPIC_` names (UNVERIFIED).
- Every closed set's limits; outside them nothing was run.
