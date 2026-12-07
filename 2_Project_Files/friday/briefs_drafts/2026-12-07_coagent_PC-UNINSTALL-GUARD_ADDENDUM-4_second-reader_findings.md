# Second reader: PC-UNINSTALL-GUARD ADDENDUM-4 (merge main c2f59eb) DRAFT

Read whole: the order (50 lines, 8608 bytes), brief, ADDENDUM-1/-2/-3, lane STATUS (147 lines), R2 verdict, 2C ADDENDUM-2 + its findings, WO-G1/G1b orders and results (READ.md whole; results .txt grepped). Git read verbs only on `<repo>`. No cargo.

## FIXES (no BLOCKER for the seat; FX1 blocks Friday's landing reasoning)

**FX1. "FOR FRIDAY" line 50 is false on two counts (PC work at 030241f exists; see F1).** Old: "The lane's `cfg(windows)` code has never compiled (A1 limit). STATUS records no PC appendix run at any head, though ADDENDUM-2 speaks of \"PC results already taken at `030241f`\". The hook's StrCmp jumps are REASONED until PC rows 1-2."
New: "The lane's `cfg(windows)` code compiled and ran on the PC at `030241f` (WO-G1 1a: 10 passed; 1c release build exit 0; WO-G1b L1/L2 clippy `-D warnings` exit 0); the lane STATUS does not record it (Friday holds it in `pc_results/`). The stand-in NSIS rows 1-7b, 11a/b, 14, 17 all matched at `030241f` (makensis, not a real installer). Never run on Windows: the merged head (main's engine/ipc/link/invite changes in the same `coagentd.exe`), dn_help on Windows (L3 exit 101, main's unix-only `common`), rows 8-10, 15, 16."

**FX2. ADDENDUM-2 item 7 is still binding and not superseded by name.** It says "Commit: ONE new commit on top of `030241f` holding the two test files. Then the red proof of item 3, then the runs of item 8, then push"; ADDENDUM-3 item 3 keeps "Everything else of item 7". A merge commit holds neither test file. Order line 10, old: "- ADDENDUM-2 item 10 and ADDENDUM-3 item 3, the name-only diff from `030241f` listing \"exactly the two test files\": replaced by step 3."
New: "- ADDENDUM-2 items 7 and 10 and ADDENDUM-3 item 3 (one or two commits holding the two test files; the red proof before the runs; the name-only diff from `030241f` listing \"exactly the two test files\"): replaced for this round by steps 2 and 3. The one commit of this round is the merge commit."

**FX3. The red proof: repeat or not is unsaid.** ADDENDUM-3 item 4 covers "The daemon run and the red proof"; the order supersedes it only for the daemon run. Order line 11, old: "the merge changes the daemon crate; step 4 repeats it."
New: "the merge changes the daemon crate; step 4 repeats the daemon run. The red proof (ADDENDUM-2 item 3) is NOT repeated: `redirect_check.rs` and `datadir.rs` are unchanged by the merge (step 3 proves it)."

**FX4. Step 4(e) can STOP a green run on the warning count.** "the one `rand_core` warning" with "a figure unlike the above: STOP". The manifest warning is printed per cargo command on the root workspace (G1b printed it in L1, L2, L3 each). Old: "rc 0 four times, the one `rand_core` warning."
New: "rc 0 four times; no warning but `unused workspace dependency rand_core` (it may print once per command)."

**FX5. Step 4(a): `test result:` lines carry no target name.** Old: "and the result lines of `redirect_check`, `dn_help`, `ds_service`, `pc_code`."
New: "and, for each of `redirect_check`, `dn_help`, `ds_service`, `pc_code`, `pc_code_win`, its `Running tests/<name>.rs` line and the `test result:` line after it (`pc_code_win` is `#![cfg(windows)]`: `0 passed` is right)." Also "it now also runs main's `ds_service.rs`" → "it now also runs main's new `pc_code.rs` and its changed `ds_service.rs`" (ds_service existed at `f7a9381` and ran in the 371).

## NOTES
- N1 (B, REASONED): no expected daemon totals. Main adds 14 `#[test]`s in `pc_code.rs` and 2 in daemon `src`, removes none; two new test binaries. Sanity figure ~86 ok lines / ~387 passed; not a pass condition.
- N2 (disk, RAN `df -g`, `du -sg`): `/private/tmp` 17 GiB free now; the lane's targets were 1-3 GiB each; this order makes six fresh ones. The floor (8) may be met mid-step 4; STOP is defined and visible, but Friday may want to allow reusing (a)'s target for (b) and (c)'s for (d) before sending.
- N3 (D): a conflict STOP leaves the worktree mid-merge (MERGE_HEAD); a red run leaves an unpushed local merge commit. Both are visible; the next addendum must start from them (step 1's checks would then refuse).
- N4: `coagent-relay/tests/learn_pin.rs` is compiled by root clippy only; not run (drafter said so).
- N5: line 1 "ADDENDUM-1 to -4": B holds `_DRAFT` and findings files beside each; name the four files.

## F1. Was the lane's Windows code compiled / PC appendix run?
YES, at `030241f` only, by WO-G1 and WO-G1b (not recorded in lane STATUS; STATUS:85 still names `030241f` as the head to clone; STATUS:15, :78 still say "never compiled").
- WO-G1 results (`pc_results/2026-12-07_WO-G1_results_at-030241f.txt`, read in `..._READ.md`): HEAD `030241f…`, status empty (R:31-32; READ.md:20). 1a `cargo test -p coagent-daemon --test win_redirect_check`: exit 0, `ok. 10 passed; 0 failed` (R:37-48; READ.md:22) = first compile of the lane's `cfg(windows)` code. 1b clippy `--all-targets`: exit 101, 44 errors, all in main's unix-only test code, none on lane lines (READ.md:23, :154). 1c release `coagentd` exit 0 (READ.md:24). makensis stand-ins x3 exit 0 (READ.md:28). Rows 1, 2, 3, 4, 5, 6, 7, 7b(p/a/l/c), 11a, 11b, 14, 17: all MATCH, every `marker survives: True`, 0 MISMATCH (READ.md:29-45, :172). Row 8 UNRUN; 9, 10, 12, 13, 15, 16 not run by order.
- WO-G1b (`..._WO-G1b_results_at-030241f.txt`:3-40): L1 clippy `--lib --bin coagentd -D warnings` exit 0; L2 `--test win_redirect_check` exit 0; L3 `cargo check --test dn_help` exit 101 (4 errors, `tests/common/mod.rs`, main's code). Downloaded/UNRUN in 1a-1c logs: 0.
- Never run on the PC: any head after `030241f` (`6c81074`, `f576d97`, the merge); dn_help on Windows; a real installer/uninstaller (stand-in .nsi only, silent, `/SD IDOK`, so no box was seen); rows 8-10, 15, 16. Product code `030241f`→`f576d97` is byte-identical (R2 verdict:9, :28), so the results hold at H; the merged `coagentd` adds main's daemon changes, never built for Windows by any file I found.

## F2. KL/KE placeholders
- R6 (brief:97): "KL is the owner's: placeholder marked awaiting him, `/SD IDOK`. No half-way box: follow-up."
- R12 (brief:105): "KL and KE are the OWNER'S words and are on a card to him today. Build on the two placeholders above, each marked AWAITING THE OWNER in a comment and in STATUS, each held ONCE in `hooks.nsh` and once as a const in the pin test, so new words are a two-line change."
- They forbid the seat inventing words and fix where the words live. Neither, nor any addendum (grep `land|ship|release`: no rule), forbids LANDING with the placeholders. Whether to land before the owner rules is Friday's/the owner's call, not a brief rule.
- What a user sees (hooks.nsh:168, :171 at `f576d97`): complete English sentences, not tokens. KL: "CoAgent kept your data folder and deleted nothing: <path>. This folder, or something inside it, points to another place on this PC, and deleting it could have removed files there." KE: "CoAgent kept your data folder and deleted nothing: <path>. It could not check that deleting it was safe." "AWAITING THE OWNER" is only in a comment (hooks.nsh:156). Known flaw: KL is untrue for row 7b, a link ABOVE the data folder (verdict C5; AFTER-BLIND:49). Shown only on an interactive No; silent/passive/update show nothing.

## CHECKED AND FOUND RIGHT
- `ls-remote`: main `c2f59eb8…`, lane `f576d97e…`; both commits present locally (`cat-file -t` → commit); merge-base `f7a9381fe2dd…`; neither an ancestor (rc 1 both); 10 / 4 commits.
- Main side 17 paths (3 A, 14 M) = step 3's list exactly; lane side 7; `comm -12` overlap: none.
- Unchanged on main's side (`diff --quiet` rc 0): root and app `Cargo.toml`/`Cargo.lock`, `crates/*/Cargo.toml`, `tauri.conf.json`, `rust-toolchain.toml`, `scripts/env.sh`, `scripts/check.sh`, daemon `lib.rs`. Lane side: manifests unchanged too.
- Dependencies without path overlap: main removes no `pub` item in daemon `src` (only `COMMANDS` 14→16, `Command` gains variants); lane `main.rs` matches no `Command`. Main's side uses no lane symbol. `build.rs` adds 3 `DN_RED` names (act only under `COAGENT_RED_*`). `pk_scripts` reads only `apps/desktop/scripts/*` (pk_scripts.rs:70-80), untouched by the lane. `dn_help.rs:162-163` reads `engine.rs` text (main changed it) but is main's own pre-existing test, passing at main. `la_wrap.rs:1721` includes `docs/DAEMON.md`: main's change, lane untouched.
- Test targets at both heads (`ls-tree`): `redirect_check`, `pk_nsis_hooks`, `dn_help`, `ds_service` at H; `pk_scripts`, `pc_code`, `pc_code_win` at M; merged tree holds all.
- Figures: 15 `#[test]` in `redirect_check.rs` at H; one `#[test]` in `pk_nsis_hooks.rs` and 24 `fired` (STATUS:132; verdict:32); `pk_scripts` 36 (STATUS_PACKAGING_2C.md:340), one `#[test]` (pk_scripts.rs:629). No merged head can legitimately change 15/24/36: the merge touches none of the files those tests read or are.
- Citations: brief R8 :99, R9 :100, Files :76, scope :77, no-build :83, "Friday orders it" :11, stop line :12; A2 items 1, 10; A3 items 3, 4: quoted right. 84/371 at `6c81074` = STATUS:129.
- `apps/desktop/src-tauri/gen/` (Tauri build script output) is gitignored, so step 1's porcelain check is not tripped by it; no git hooks in `.git/hooks`.
- Watcher: every stop is `STOP Q<n>…` or `READY…` as last line; no step blocks another. No Windows, PC, Administrator or push to main ordered; nothing destructive ordered ("delete nothing", "resolve nothing", "fix nothing"). Network: `ls-remote` and the push only, as in earlier rounds.

## NOT CHECKED
- Whether the merged tree compiles, passes, or is fmt/clippy clean (no cargo). Whether main's `c2f59eb` was ever fmt-checked in the root workspace.
- Whether the merged `coagentd` compiles for Windows.
- The seat worktree's untracked files (`git status` not on my verbs; `ls` showed only tracked-looking entries plus ignored `gen`).
- NSIS behaviour in a real installer.
