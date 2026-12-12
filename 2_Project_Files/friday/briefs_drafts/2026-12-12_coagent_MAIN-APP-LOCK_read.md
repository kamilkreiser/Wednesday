STATE: IN PROGRESS

# MAIN-APP-LOCK read (CoAgent, main 7034b233)

Question: at origin main 7034b233, does the desktop app's Cargo.lock lack coagent-scanner although the daemon now depends on it, so a `--locked` app build would fail at main itself?

Repository read: '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files' (read verbs only: ls-remote, remote get-url, cat-file, ls-tree, show, log, grep, rev-parse, merge-base --is-ancestor). No cargo, npm or build command was run.

## Origin confirmed
- `date`: Sat 12 Dec 2026 15:50:32 AEDT
- `ls-remote origin refs/heads/main`: `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main` (matches the brief)
- origin URL: git@github.com:kamilkreiser/coagent.git
- `ls /private/tmp | grep -i '^mal'`: no match.

## Clone: REFUSED (recorded, not worked round)
`git clone --quiet git@github.com:kamilkreiser/coagent.git /private/tmp/mal1` answered:
`git@github.com: Permission denied (publickey).` / `fatal: Could not read from remote repository.`
(This shell has no deploy key for that repo; the project's key is wired only as repo-local core.sshCommand.) No clone exists; /private/tmp/mal1 was never created.
Fallback as briefed: `git -C '<project repo>' cat-file -t 7034b233` -> `commit`. Every read below is `git show/ls-tree/log/grep 7034b233...` on the project repository, read verbs only.

## 1. Manifests and lock files; workspace membership
`ls-tree -r --name-only 7034b233 | grep -i 'cargo\.'`: Cargo.lock files at `Cargo.lock`, `apps/desktop/Cargo.lock`, and seven under `spikes/*/`. Cargo.toml at root, `apps/desktop/Cargo.toml`, `apps/desktop/src-tauri/Cargo.toml`, the 13 `crates/coagent-*/Cargo.toml`, `crates/coagent-relay/fuzz/Cargo.toml`, and the seven spikes.

The app is its OWN workspace with its own lock:
- root `Cargo.toml:20`: `exclude = ["spikes", "apps/desktop"]` (members lines 5-19 include `crates/coagent-daemon` line 12 and `crates/coagent-scanner` line 18, no apps path)
- `apps/desktop/Cargo.toml:1-2`: `# The CoAgent app (lane APP-SHELL): its OWN Cargo workspace, excluded from the root one` ... `[workspace]` line 4, `members = ["src-tauri"]` line 6.
- The app crate is `apps/desktop/src-tauri/Cargo.toml:2` `name = "coagent-app"`. Its lock is `apps/desktop/Cargo.lock`.

## 2. Dependency path app -> daemon -> scanner
- `apps/desktop/src-tauri/Cargo.toml:28`: `coagent-daemon = { path = "../../../crates/coagent-daemon" }` under `[dependencies]` (line 21). Plain normal dependency: not optional, no feature gate, no target cfg, not dev or build. (Line 27 also `coagent-ipc = { path = ... }`.)
- `crates/coagent-daemon/Cargo.toml:31`: `coagent-scanner = { path = "../coagent-scanner" }` under `[dependencies]` (line 22). Plain normal dependency: not optional, no features, no target cfg, not under `[dev-dependencies]` (that section starts line 46).
- `crates/coagent-scanner/Cargo.toml:11`: `# No dependency of any kind: std only.` It has `build = "build.rs"` (line 9) but no [build-dependencies]. So the scanner brings no new registry crates; the only missing lock entry would be coagent-scanner itself (and its name in coagent-daemon's dependency list).
- `crates/coagent-ipc/Cargo.toml`: deps tokio/serde/serde_json, windows-sys under `[target.'cfg(windows)'.dependencies]` (line 17); no scanner. Not relevant to the scanner question.
Nothing on the path softens it: the scanner is an unconditional normal dependency of a normal dependency of the app.

## 3. Lock entries (counts with positive controls)
apps/desktop/Cargo.lock at 7034b233:
- `grep -i -c 'name = "coagent-scanner"'` -> **0**
- positive control `grep -i -c 'name = "coagent-daemon"'` -> **1**
- its coagent-daemon entry (lines 671-690) lists dependencies: coagent-audit, coagent-audit-host, coagent-crypto, coagent-ipc, coagent-policy, coagent-proto, coagent-relay, coagent-roster, data-encoding, getrandom 0.4.3, hex, serde, serde_json, tokio, zeroize. **No coagent-scanner.**

root Cargo.lock at 7034b233:
- `grep -i -c 'name = "coagent-scanner"'` -> **1**
- positive control `grep -i -c 'name = "coagent-daemon"'` -> **1**
- its coagent-daemon entry (line 254 on) lists `"coagent-scanner",` at line 265.

## 4. History
- `log --oneline 7034b233 -S'coagent-scanner = ' -- crates/coagent-daemon/Cargo.toml` -> `89d2e8b SCANNER-WIRE: the gate scans an own share call before the policy decides it` (2026-12-11 17:49:17 +1100). Its `--stat` touches `Cargo.lock | 1 +` (root) and `crates/coagent-daemon/Cargo.toml | 1 +`; it does NOT touch apps/desktop/Cargo.lock. 89d2e8b is an ancestor of 7034b233 (merge-base --is-ancestor: yes).
- Scanner crate itself added by `e63da66 SCANNER-CORE`.
- `log --oneline 7034b233 -- apps/desktop/Cargo.lock` -> only `23b11ba WIZARD item 1: pin tauri-plugin-dialog 2.9.0 ...` (2026-12-07) and `02917c0 APP-SHELL part 2 ...`. 23b11ba is NOT an ancestor of 89d2e8b (parallel lines merged into main later), and `log 89d2e8b..7034b233 -- apps/desktop/Cargo.lock apps/desktop/Cargo.toml apps/desktop/src-tauri/Cargo.toml` lists only 23b11ba. Blob check: `rev-parse 7034b233:apps/desktop/Cargo.lock` = `23b11ba:apps/desktop/Cargo.lock` = 33ff7ae89e5f8dedcdc8dee918bce0ff87907555. So the app's lock at main is byte-identical to the one written on 12-07, before the scanner was wired in; no commit refreshed it.

## 5. How the app is built (every build path found)
No CI: `ls-tree` shows no `.github/` file and no package.json anywhere (count 0). `tauri.conf.json` `"build"` block holds only `"frontendDist": "../ui"` (lines 5-6): no beforeBuildCommand.
- `apps/desktop/README.md:106` (what the owner is told to type): `cargo build  --manifest-path apps/desktop/Cargo.toml --locked`; also `:108` clippy `--locked`, `:112` `cargo test ... --locked`. All LOCKED. (`:107` cargo fmt and `:115` cargo deny carry no --locked; fmt does not resolve; deny reads the lock.)
- `apps/desktop/scripts/package-mac.sh:106`: `cargo test --locked --manifest-path "$app/Cargo.toml" --test pk_bundler_pin` (runs BEFORE the build; on failure the script refuses, line 109) and `:218` `run cargo tauri build --target aarch64-apple-darwin --config src-tauri/bundle/macos.json --no-sign -- --locked`. LOCKED, both.
- `apps/desktop/scripts/package-windows.ps1:100`: `cargo test --locked --manifest-path (Join-Path $App 'Cargo.toml') --test pk_bundler_pin` and `:157` `cargo tauri build --config src-tauri\bundle\windows.json --no-sign -- --locked`. LOCKED, both.
- `apps/desktop/scripts/stage-programs.sh:87` and `package-windows.ps1:122` build coagentd etc. from the ROOT manifest with `--locked` against the root Cargo.lock, which does hold the scanner: those are not affected.
- `apps/desktop/src-tauri/tests/pk_scripts.rs:357,374` assert the scripts' `cargo tauri build` lines carry `-- --locked`.
No build path for the app omits --locked. The only unlocked case would be someone typing a bare `cargo build --manifest-path apps/desktop/Cargo.toml` by hand (README line 123 mentions "A plain `cargo build`" only to say it embeds ui/); that would rewrite apps/desktop/Cargo.lock to add coagent-scanner rather than fail.

## 6. Conclusion
READ (facts, outputs above):
- App = separate workspace `apps/desktop` (root Cargo.toml:20 exclude; apps/desktop/Cargo.toml:4-6), own lock apps/desktop/Cargo.lock.
- app -> daemon (src-tauri/Cargo.toml:28) -> scanner (coagent-daemon/Cargo.toml:31), both unconditional normal path dependencies.
- apps/desktop/Cargo.lock at main: coagent-scanner 0 (control coagent-daemon 1), and its coagent-daemon entry omits coagent-scanner. Root Cargo.lock: scanner 1, listed at line 265.
- 89d2e8b (SCANNER-WIRE, in main) added the dependency and updated only the root lock; the app lock at main is unchanged since 23b11ba (12-07), same blob.
- Every repository build path for the app (README 106/108/112, package-mac.sh 106/218, package-windows.ps1 100/157) passes --locked. No CI exists.

REASONED (no cargo was run; this is reasoning only): cargo resolves the app workspace, finds coagent-daemon now requires coagent-scanner, sees the lock lacks it, so the lock needs updating; with `--locked` cargo refuses ("the lock file ... needs to be updated but --locked was passed to prevent this"). So I expect the README `cargo build ... --locked` and both packaging scripts to stop at their first app cargo call at main (on the Mac that is the pk_bundler_pin `cargo test --locked`, package-mac.sh:106, before the tauri build). A build without --locked would instead add the scanner entry to apps/desktop/Cargo.lock silently (path crate, std-only, no registry fetch) and proceed, leaving a dirty lock. The drafter's reasoning matches what I read.

NOT ESTABLISHED: that cargo actually fails (exact message, and that nothing else in the app resolution also differs, e.g. other root-side changes since 12-07 to daemon/ipc/audit deps that the app lock also misses). Only a real resolution settles it. The one command, from a clean checkout of 7034b233, read-only on the lock and without compiling: `cargo metadata --manifest-path apps/desktop/Cargo.toml --locked --format-version 1 >/dev/null` (or `cargo build --manifest-path apps/desktop/Cargo.toml --locked`, the README line itself).

Clone: none; the clone from origin was refused (publickey). All reads were read verbs on the project repository.

STATE: DONE Sat 12 Dec 2026 15:51:28 AEDT
