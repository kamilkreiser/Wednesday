OPEN CHOICES 2, UNVERIFIED 9, FRIDAY MUST DO 5

For Friday, from the WO-G2 drafter. The order: `briefs_drafts/2026-12-07_windows-pc_WO-G2_build-and-test-main_at-fcfe303_DRAFT.md` (referred to below as "the order"; line numbers are its own). The repository was read only with `git show`, `git log`, `git diff`, `git ls-tree` (and one `git grep`, which is also read-only), all at fcfe303 unless a line says otherwise. Nothing was built, run, fetched or mailed.

## The mail

Subject, in the form of WO-G1 line 2 and WO-G1b line 2:
[Friday -> Windows agent] WO-G2 (main after the uninstall guard landed: build, lint by named target, Windows tests) at fcfe303
Reply subject, which the order asks for (order line 4): `[Windows agent - Friday] WO-G2 results`.
Sender: `friday/windows_wo_send.sh '<subject>' <body file> <bundle>` (usage at windows_wo_send.sh line 9; one attachment allowed, line 2).

## Open choices

**[FRIDAY TO RULE 1] (order line 52): the uninstall guard's stand-in rows.** WO-G1 ran two things for the guard: the Rust test `win_redirect_check` (WO-G1 line 28, step 1a) and the stand-in installer rows (WO-G1 lines 35-67). The order carries 1a as T1. The rows do not fit: WO-G1 was 16,621 bytes by the sender's line (daily note 2026-12-07, the 14:32 entry), and the rows and their functions are about half of it, against this order's 8 KB.
- What changed for them since 030241f: `git diff --stat 030241f fcfe303 -- apps/desktop/src-tauri/windows/hooks.nsh crates/coagent-daemon/src/datadir.rs crates/coagent-daemon/src/main.rs crates/coagent-daemon/tests/win_redirect_check.rs Cargo.toml Cargo.lock rust-toolchain.toml crates/coagent-daemon/Cargo.toml` printed nothing. As a control, the same command on `tests/pc_code_win.rs` printed `30 ++++`. The only daemon source files that mention "redirect" are datadir.rs (38 lines) and main.rs (16), by a loop of `git show | grep -ci redirect` over `ls-tree` of `crates/coagent-daemon/src`. The changed daemon sources are engine.rs, invite.rs, ipc.rs and link.rs (`git diff --name-only 030241f fcfe303 -- crates/coagent-daemon/src`). Whether the redirect-check path calls into those four was NOT traced.
- (a) Leave the rows out here; T1 is the guard's run at fcfe303. If Friday wants the rows on the landed program, send them as WO-G2b in the same folder after this order's results come back.
- (b) Put the rows in this order and give up the 8 KB limit (about 16 KB, as WO-G1).
- **Recommendation: (a).** The guard's text and its check code are byte-identical to the commit whose rows all matched (the WO-G1 reader's file, as the daily note's 14:46 entry reports it). T1 covers the check on the new program build. For (a), replace line 52 with: `Not in this order (Friday's ruling). Send: UNRUN: 6: by the order.`

**[FRIDAY TO RULE 2] (order line 41): lint other crates whose product code changed.** The merge brought in `crates/coagent-relay/src/client.rs` (+115) and `tls.rs` (+85) (diff --stat 030241f fcfe303). L1 lints only coagent-daemon's own code. Clippy does not lint a dependency's code (general knowledge, unverified here), so the new relay code gets no Windows lint.
- (a) Add `L4 [pwsh] <the same prefix>; cargo clippy --locked -p coagent-relay --lib -- -D warnings 2>&1 | Tee-Object C:\c2c\g2\L4.log; "L4 exit $LASTEXITCODE" | Tee-Object -Append C:\c2c\g2\exits.txt`. `coagent-relay` is a package name at fcfe303 (`crates/coagent-relay/Cargo.toml` is in `ls-tree`; the daemon's Cargo.toml lists `coagent-relay = { path = "../coagent-relay" }`). Its lib target is NOT checked: `git show fcfe303:crates/coagent-relay/Cargo.toml` was not read for a `[lib]` section, though `src/lib.rs` exists in the tree.
- (b) Leave it out: WO-G1 and WO-G1b linted coagent-daemon only.
- **Recommendation: (a), but only after Friday reads that Cargo.toml.** It is about 250 bytes, the order is 8,077 bytes now, and its first line after the slot needs the full prefix from line 39. No relay TEST is proposed: `tests/learn_pin.rs` has `mod common;` (line 7) and binds 127.0.0.1 (line 51), and whether coagent-relay's `tests/common/mod.rs` builds on Windows is unknown from the sources.

## Every command literal, and how it was checked at fcfe303

- **Package `coagent-daemon`, lib `coagent_daemon`, bin `coagentd`:** `git show fcfe303:crates/coagent-daemon/Cargo.toml`, the `[package]`, `[lib]` and `[[bin]]` lines.
- **Package `coagent-cli`, bin `coagent`:** `git show fcfe303:crates/coagent-cli/Cargo.toml` lines 2 and 14-15. Why B2 exists: `tests/win_support/mod.rs` lines 77-86 say "the PC run builds it first (`cargo build --locked -p coagent-cli --bin coagent`)", and the test asserts the file is there.
- **Test targets `win_redirect_check`, `pc_code_win`, `win_rules`, `win_datadir`, `win_guest`, `win_guards`:** each is `crates/coagent-daemon/tests/<name>.rs` in `ls-tree -r --name-only fcfe303`. None is renamed by a `[[test]]` entry: the crate's only `[[test]]` is `gate_r6_model`.
- **The file-level cfg of each test file:**
  - `#![cfg(windows)]` on line 1: win_redirect_check, pc_code_win, win_datadir, win_guest.
  - No cfg: win_rules and win_guards (each file's doc comment says "this file has no `cfg`").
  - `#![cfg(unix)]`: `pc_code.rs` and `redirect_check.rs`, so neither is run on the PC.
- **Toolchain `1.100.0`:** `rust-toolchain.toml` line 2, `channel = "1.100.0"`. The same file lists clippy as a component (line 4).
- **Paths `apps/desktop/src-tauri/windows/hooks.nsh` and `Cargo.toml` (step 1 eol line):** both are in `ls-tree`.
- **Commit `fcfe303fbcd055cc61cbd1c64064beaeb5c362b3`:**
  - `git log -1 --format='%H %cd' origin/main` printed it.
  - `git log --format='%H %D' -1 fcfe303` printed `origin/pc-uninstall-guard, origin/main, origin/HEAD, pc-uninstall-guard`.
  - The lane's STATUS says the same: `STATUS_PC_UNINSTALL_GUARD.md`, ADDENDUM-5 step 3, "Main = L" with L = fcfe303….
- **Expected counts:**
  - T1, 10: `git show fcfe303:…/win_redirect_check.rs | grep -cE '^#\[test\]'` printed 10. The PC's own 10 passed is in the daily note's 14:48 entry (WO-G1b results). The file is unchanged since 030241f (diff above).
  - T2, 1: the same count on pc_code_win.rs printed 1.
  - T3: quoted from WO-T `2026-12-01_windows-pc_WO-T_reprepare_at-740903a.md` line 25 ("These are your counts at 945087d"). `git diff --stat 945087d fcfe303 --` on the four files and `win_support/mod.rs` printed nothing. Control: `git log -1 --format=%H 945087d` resolves to 945087df630682d89bba4751ab79371842472471.
- **The folder guard of the sender:** its own regex was run by `python3 -I` on the order (windows_wo_send.sh lines 24-38). It printed WHERE 1, DO NOT TOUCH 10, in both 0. `<<` occurs 0 times (`grep -c`), so the sender's line-20 refusal will not fire.

## Tests known not to build on Windows (from the sources only)

These are from the WO-G1 reader's file `0_Brain/reference/2026-11-16_claude-to-claude/pc_results/2026-12-07_WO-G1_results_READ.md` lines 94-139 (the 44 errors of WO-G1's 1b), and the WO-G1b results in the daily note's 14:48 entry:
- coagent-daemon's library unit tests, because of the `#[cfg(test)]` modules of `src/datadir.rs` and `src/store.rs`. So `cargo test --lib` does not build on Windows.
- `tests/common/mod.rs` (lines 18, 540, 546, 548), and so `dn_help` (WO-G1b L3, exit 101).
- `tests/aw_util.rs`, `tests/rr_property.rs`, `tests/aw_lifecycle.rs`.

All of these files are unchanged from 030241f to fcfe303: `git diff --stat` printed nothing for datadir.rs, store.rs, tests/common/mod.rs, dn_help.rs, aw_util.rs, rr_property.rs and aw_lifecycle.rs.

Any other test that does not build on Windows is unknown from the sources. 50 top-level daemon test files declare `mod common;` and only 1 of them (pc_code.rs) is gated `#![cfg(unix)]` (loop over `ls-tree`; control: pc_code.rs printed both lines). That they fail is likely but was not run. This is why the order lints and tests by named target only.

## Statements in the order not verified at source (UNVERIFIED 9)

1. Every command is unrun by this drafter and by Friday. The PowerShell forms were not run anywhere: `Tee-Object -Append`, `& { … } 2>&1` in step 2, `$LASTEXITCODE` read after a pipe into Tee-Object, and `[string](Get-Content -Raw …)` for an empty log. WO-G1 used the `$LASTEXITCODE`-after-Tee form, and the helper added `| Out-Null` to it (daily note, 14:48 entry).
2. The helper's mail tool may not attach files. The sources show the helper downloading Friday's attachment (`windows/2026-11-21_WO-1_results.md` line 15) and twice sending "no zip attached (text only)" (`WO-19_results.md` line 195, `WO-21_results_part1.md` line 369). The order allows pasting whole as a fallback (line 60).
3. T3's counts are the helper's at 945087d as WO-T quotes them. They were not read from a results file. The product code those tests drive changed (engine.rs, ipc.rs and others), so the counts may move.
4. T2 has never run anywhere. pc_code_win.rs line 6 says "RUN ONLY ON THE OWNER'S PC (a separate work order)".
5. "Never built or run on Windows" (order line 4): from the commission. Also, the lane's STATUS ADDENDUM-4 step 6 says "Not run: … anything on the PC", and the merge commit postdates WO-G1b.
6. The DO NOT TOUCH folder list (order line 7) is WO-G1 line 7 plus C:\c2c\pg. Later orders' folders (for example WO-T's C:\c2c\mU, tU, woU, by its line 12) are covered only by "any other folder that already exists under C:\c2c". Whether C:\c2c\g2 is absent on the PC is unknown; step 0 tests it.
7. The firewall dialog during win_guest (order line 49) comes from WO-T line 25's rule. Whether one ever appeared is not established. win_guest starts `coagent relay --listen 127.0.0.1:0` (`win_support/mod.rs` lines 210-213).
8. Whether cargo will download anything is unknown. Cargo.lock is unchanged from 030241f (diff above), and the PC built coagent-cli at 740903a under WO-T, but its cargo home now is not known.
9. Toolchain 1.100.0 present on the PC: the order checks this in step 0. Whether `cargo clippy -V` works through rustup's proxy with `RUSTUP_TOOLCHAIN` set was not checked.

## What Friday must make, start or stop, and when (FRIDAY MUST DO 5)

1. **Rule slots 1 and 2 and edit the order by program** (each replacement asserted to match once). Then confirm that `grep -c 'FRIDAY TO RULE'` prints 0 and `wc -c` stays under 8192.
2. **Make the bundle** before the send, in Friday's scratch, never in the project. This is WO-G1's route (daily note 2026-12-07, the 14:32 entry: "made in Friday's scratch with `git bundle create` from refs/heads/pc-uninstall-guard"). The local branch `pc-uninstall-guard` is at fcfe303 today (`git log --format='%H %D' -1 fcfe303`, above). Local `main` is NOT: it is at 18005d63ae1311df9649893060caf1f98510a4c1 (`git log -1 --format=%H main`), so do not bundle `main`. The commands:
   `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' bundle create <scratch>/g2.bundle refs/heads/pc-uninstall-guard`
   `git -C '<repo>' bundle verify <scratch>/g2.bundle`
   `git -C '<repo>' bundle list-heads <scratch>/g2.bundle`, which must print fcfe303fbcd055cc61cbd1c64064beaeb5c362b3 (anything else: do not send)
   `wc -c` and `shasum -a 256` of the bundle.
   The order's clone is `--no-checkout` and then a checkout of the full sha (line 22), so the branch name in the bundle does not matter.
3. **Fill `{{G2_BUNDLE_BYTES}}` and `{{G2_BUNDLE_SHA256}}` (order line 19) by program**, then check that `grep -c '{{'` prints 0. The sender refuses `<<` but NOT `{{` (windows_wo_send.sh line 20).
4. **Dry run, then send.** `WO_DRY=1` through `friday/windows_wo_send.sh` (it stops after the folder guard, line 39). Then the send with `g2.bundle` as the one attachment. Then read back the `attachments:` line the sender prints.
5. **Nothing on the Mac to start or stop.** No step of the order reaches the Mac. The only listener any step makes is win_guest's relay on 127.0.0.1 on the PC itself (`win_support/mod.rs` line 213). pc_code_win uses no relay URL (a grep for `wss://|https?://|TcpListener|relay_url|<ip>` gives 0 in pc_code_win.rs and win_redirect_check.rs; control: 31 hits in pc_code.rs). So Friday need not stop any listener on port 7443 or elsewhere for this order. The helper must be running on the PC (the 14:32 entry says the same for WO-G1): that is Kam's, and worth one plain line to him with the send.
