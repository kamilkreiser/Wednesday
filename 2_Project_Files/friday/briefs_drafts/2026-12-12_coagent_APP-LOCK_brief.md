From Friday (laptop coordinator), 2026-12-12, sent 16:09 AEDT. Drafted in session, second-read, read whole by the coordinator. READ THE LAST TWO SECTIONS, RULED BY THE COORDINATOR and PARALLEL SEATS, FIRST: they bind you. Where the foot and the body differ, the foot wins.

**Base read by the drafter:** `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/app-lock` printed `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main` and no `app-lock` line at 2026-12-12 15:54:38 AEDT [RAN]. Every `path:line` below is at that SHA, read with `git show` / `ls-tree` / `log` only. [RAN] = the drafter ran it (read verbs only). [DR] = the drafter's reasoning, not run: confirm it. COPIED, NOT RUN = a cargo or packaging literal nobody has run in this form.

This brief is from Friday (the coordinator on the owner's laptop). Project: CoAgent ("Claude to Claude"), personal, no client. For a NEW seat, APP-LOCK, on **Opus**, with no memory. No mailbox: STATUS is how you report; a pane line naming an addendum in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` is how you are answered.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. `<wt>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/app-lock` (absent at drafting: `ls coagent/worktrees | grep -i -c app-lock` 0, control `app-notes` 1 [RAN]). `<B>` = `7034b233cfd781eec5802c97550e67fd95d0bacb` (write it in full in every command). `<apl>` = your scratch folder `/private/tmp/apl-<6 hex>` (section 6, Where). STATUS: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_LOCK.md` (absent at 16:03:43: count 0, control `APP_NOTES` 1 [RAN]); you make it. Its last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA APP-LOCK` (head SHA alone on the line above).

# APP-LOCK: the desktop app's own lock file, brought up to date with main

## 1. The promise
After this lane, compared with main `<B>`:
- `apps/desktop/Cargo.lock` holds what the app's manifests at `<B>` need, by the smallest change cargo makes: the `coagent-scanner` package and its name in `coagent-daemon`'s dependency list, and nothing else unless section 4 lets it.
- The README's locked app commands (`apps/desktop/README.md:106`, `:108`, `:112`, with the root build of `:110` the tests need) pass at the head, as does the packaging script's first locked app step (`apps/desktop/scripts/package-mac.sh:106`'s command, run alone).
- `BACKLOG.md` has one appended entry: no check or merge step builds the app locked.

**It is NOT:** any product source, manifest, script, README, test or root file change; `cargo update` of anything; the packaging script run as a whole; an installer, a bundle, a signature, an install, a launch of the app; a CI file.

**Why (the fault, read at `<B>`, NOT yet run):**
- The app is its own workspace with its own lock: `apps/desktop/Cargo.toml:4-6` (`[workspace]`, `members = ["src-tauri"]`); root `Cargo.toml:20` excludes `apps/desktop` [RAN].
- `apps/desktop/src-tauri/Cargo.toml:28` depends on `coagent-daemon` by path; `crates/coagent-daemon/Cargo.toml:31` depends on `coagent-scanner` by path (a normal dependency, before `[dev-dependencies]` at `:46`) [RAN]. `crates/coagent-scanner/Cargo.toml` declares no dependency of any kind (its comment line 11) [RAN].
- `apps/desktop/Cargo.lock` at `<B>`: `name = "coagent-scanner"` 0 times, control `name = "coagent-daemon"` 1 [the coordinator's read; re-made by the drafter's program: the scanner is absent and the daemon's list (`:671-690`) has no `"coagent-scanner",`].
- Commit `89d2e8b` (2026-12-11 17:49:17 +1100) added that line and updated only the root lock. The only manifest change between the app lock's last commit `23b11ba` and `<B>` is that one line (`git diff 23b11ba <B> -- Cargo.toml 'crates/*/Cargo.toml' apps/desktop/Cargo.toml apps/desktop/src-tauri/Cargo.toml` [RAN]); the app lock's blob is the same at both (`33ff7ae89e5f8dedcdc8dee918bce0ff87907555` [RAN]).
- Every build path of the app passes `--locked`: README `:106`, `:108`, `:112`; `package-mac.sh:106`, `:218`; `package-windows.ps1:100`, `:157` [RAN]. There is no CI (the reader's file; copied, not re-made).

## 2. Header
- Lane: APP-LOCK. Branch: `app-lock`. Base: `<B>`. Model: Opus. A small lane: one commit.
- An independent check follows your READY, then the coordinator lands it. You never land anything.
- Other lanes take this fix through their own merge-in of main after it lands; you touch no branch, worktree or STATUS but your own.
- If a locked command fails for a cause other than the lock, that is a STOP with its first error: nobody has built the app at `<B>`, and this lane does NOT fix anything but the lock.

## 3. Files
**OWNED:** `apps/desktop/Cargo.lock` (written only by cargo, by the one command of 4.3); `BACKLOG.md` (one entry APPENDED at the end, nothing else changed: the base file is a byte prefix of the head file).
**FORBIDDEN:** everything else. Above all the root `Cargo.lock` and `Cargo.toml`, every `crates/**` file, every `apps/desktop/**` file but the lock (manifests, `deny.toml`, README, scripts, tests, source).
**Scope check** (UNRUN as a whole; F1): `git -C '<wt>' diff --stat 7034b233cfd781eec5802c97550e67fd95d0bacb HEAD` names exactly the two paths `BACKLOG.md` and `apps/desktop/Cargo.lock`, and its last line begins `2 files changed`. The root lock is untouched: `git -C '<wt>' rev-parse HEAD:Cargo.lock` prints `ea46eba924903eaa4a40ab3c12b7163ae798b31b` (its blob at `<B>` [RAN]).

## 4. The work, step by step
Each step in its own log (section 6, Logs). Each cargo command in the start form (section 6, Cargo). Anything not on this list: `STOP Q<n>`.

### 4.0 Item 0 (base and machine)
1. `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/app-lock` must print `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main` and no `app-lock` line; `ls '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees'` must not list `app-lock`. Otherwise: STATUS gets the lines and `STOP Q1` (a different main is a question: do not cut, do not fetch).
2. `git -C '<repo>' worktree add --no-track -b app-lock '<wt>' 7034b233cfd781eec5802c97550e67fd95d0bacb` (UNRUN by the drafter: it writes); then `git -C '<wt>' rev-parse HEAD` prints `<B>`, and `git -C '<wt>' rev-parse --abbrev-ref app-lock@{upstream}` must FAIL (quote its error). Never use the local branch `main`.
3. Section 6, Where: make `<apl>` and its links; `rustc -V` through the start form prints `rustc 1.100.0 (0ef1bc386 2026-11-09)` (copied from the APP-NOTES fix round, not re-made; another print: `STOP Q1`).
4. `/usr/bin/which node` prints a path (the `wz_page` tests need `node`, README `:119-120`; the drafter's shell printed `/opt/homebrew/bin/node` [RAN]); none: `STOP Q1`.

### 4.1 Prove the fault first (the first real run; untouched tree)
Under the slot rule (if the fault is absent this compiles the whole app). Log `fault.log`:
`COAGENT_TOOLS='<apl>/tools' CARGO_TARGET_DIR='<apl>/app' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<wt>/scripts/env.sh' && cargo build --manifest-path '<wt>/apps/desktop/Cargo.toml' --locked"` (README `:106`; COPIED, NOT RUN).
- Expected [DR]: `exit=101`, a line holding `--locked was passed to prevent this` naming `<wt>/apps/desktop/Cargo.lock`, and no line `Compiling coagent-app`.
- Quote the exit line and every `error` line in STATUS; the first `error` line is the fault's evidence. `git --no-optional-locks -C '<wt>' status --porcelain` after it prints nothing.
- Copy the log beside STATUS: `cp '<apl>/logs/fault.log' '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_APP_LOCK_fault.txt'`.

### 4.3 The lock, by the smallest change cargo makes
Log `metadata.log`, one command, no `--locked`, `--offline` (so cargo keeps every locked version and cannot read a newer index), no compile and no build script:
`COAGENT_TOOLS='<apl>/tools' CARGO_TARGET_DIR='<apl>/app' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<wt>/scripts/env.sh' && cargo metadata --offline --format-version 1 --manifest-path '<wt>/apps/desktop/Cargo.toml' > '<apl>/logs/metadata.json'"` (COPIED, NOT RUN).
Never `cargo update`, `cargo generate-lockfile`, or a second resolve command. Then `git --no-optional-locks -C '<wt>' status --porcelain` prints exactly ` M apps/desktop/Cargo.lock`.
If the command fails (for example a crate missing from the cache) or leaves the lock unchanged, write `STOP Q3` and wait: never a run without `--offline` and never a network fetch of your own accord. The answer the coordinator will most likely give to an unchanged lock is one un-locked `cargo build --offline` of the app; run it only when an addendum says so.

### 4.4 Read the lock's diff line by line
Log `lockdiff.log`: `git -C '<wt>' diff --numstat 7034b233cfd781eec5802c97550e67fd95d0bacb` and `git -C '<wt>' diff -U3 7034b233cfd781eec5802c97550e67fd95d0bacb -- apps/desktop/Cargo.lock`, whole. Copy it beside STATUS as `STATUS_APP_LOCK_lockdiff.txt` (same `cp` form as 4.1). In STATUS, write every `+` and `-` line of that diff (headers aside) with its kind from the list of allowed kinds below, by the helper's print or by hand; a line with no kind is section 4.9's STOP row.
Expected, UNMEASURED [DR, from the drafter's program over both locks at `<B>`]: `5	0	apps/desktop/Cargo.lock`. A different count whose every line is of an allowed kind is written in STATUS as a correction of this figure, not a STOP:
- one line ` "coagent-scanner",` after ` "coagent-roster",` in `coagent-daemon`'s list (`:681`);
- one block `[[package]]` / `name = "coagent-scanner"` / `version = "0.0.1"` / a blank line, between `coagent-roster` (`:736-745`) and `combine` (`[[package]]` at `:747`) [re-made by the second reader]; the root lock's own scanner block (`Cargo.lock:358-361`, the same four lines [RAN]) has no `source`, `checksum` or `dependencies` either.
Then a helper you write, `<apl>/helpers/lockcmp.py`, run as `/opt/homebrew/bin/python3.12 -I -B '<apl>/helpers/lockcmp.py' <old> <new> <root>` (`/usr/bin/python3` is 3.9 and has no `tomllib` [RAN]), where `<old>` is `git -C '<wt>' show 7034b233cfd781eec5802c97550e67fd95d0bacb:apps/desktop/Cargo.lock` written to `<apl>/logs/old.lock`, `<new>` the worktree file and `<root>` `<B>`'s root `Cargo.lock` written to `<apl>/logs/root.lock`. It prints, by `tomllib`:
- (a) packages removed (name, version, source, checksum): must be none;
- (b) packages present in both whose version, source or checksum differs: must be none;
- (c) packages added, each with its version and, for a third-party crate, the version the ROOT lock holds for it;
- (d) packages present in both whose dependency list differs, with the difference: must be only `coagent-daemon`, gaining exactly `coagent-scanner`.
Allowed kinds, exactly three: (1) a line of the added `coagent-scanner` package block; (2) the one added line ` "coagent-scanner",` in `coagent-daemon`'s dependency list; (3) a line of a package block ADDED for a third-party crate at the version the root lock holds for it, listed in STATUS with both versions (none expected: the scanner has no dependency). Anything else (a removed line, a changed version of any crate the old lock held, an added crate at another version) is section 4.9's STOP row.

### 4.5 The README's locked commands (heavy: the slot rule before each)
Each in its own log, in the start form, `<tree>` = `<wt>` (lock changed, not committed). COPIED, NOT RUN:
- `build.log`: `cargo build --manifest-path '<wt>/apps/desktop/Cargo.toml' --locked` (`:106`), target `<apl>/app`.
- `clippy.log`: `cargo clippy --manifest-path '<wt>/apps/desktop/Cargo.toml' --all-targets --locked -- -D warnings` (`:108`), target `<apl>/app`.
- `root.log`: `cargo build --manifest-path '<wt>/Cargo.toml' --locked -p coagent-daemon -p coagent-cli --bins` (`:110`), target `<apl>/root`.
- `test.log`: with `COAGENT_TEST_BIN_DIR='<apl>/root/debug' COAGENT_TEST_SCRATCH='<apl>/it'` (26 bytes, under the README's 32, `:99-101`): `cargo test --manifest-path '<wt>/apps/desktop/Cargo.toml' --locked -- --test-threads=1` (`:111-112`), target `<apl>/app`. Quote every `test result:` line and the passed / failed / ignored sums; then the left-over programs step.
- `deny.log` (not heavy), ONLY offline with what the tools folder holds: `ls '<apl>/tools/cargo/bin'` must list `cargo-deny` (it did at 16:03 [RAN]), and `cargo deny --help` (in the start form, in the log) must list an `--offline` option. Then the four runs of `:114-116`, one per target, `cargo deny --offline --manifest-path '<wt>/apps/desktop/Cargo.toml' -t <target> check licenses` for `aarch64-apple-darwin x86_64-apple-darwin x86_64-pc-windows-msvc aarch64-pc-windows-msvc`. If `cargo-deny` is not listed, `--offline` is not, or a run reaches for the network, write the deny runs in STATUS as NOT RUN with the reason and go on: never an install, never a STOP for it.
- `cargo fmt` (`:107`) is NOT run: no source changes.
After each: `git --no-optional-locks -C '<wt>' status --porcelain` still prints exactly ` M apps/desktop/Cargo.lock`, and the lock's `shasum -a 256` is the one 4.4 read.
The build log holds `Compiling coagent-app v0.0.1 (<wt>/apps/desktop/src-tauri)`; a build log without it is void (run it once more into a new empty target `<apl>/app2`, used from then on for clippy, test and the pin run; void twice: `STOP Q4`).

### 4.6 The packaging script's first locked app step, alone (never the script)
The script itself is NOT run (it would stage programs and build a disk image). Only its line `:106` command, as the script forms it (`:94-106` [RAN]):
- `pinver.log`: `COAGENT_TOOLS='<apl>/tools' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<wt>/scripts/env.sh' && PATH=\"<apl>/tools/tauri-kit/bin:\$PATH\" cargo tauri --version"` (COPIED, NOT RUN). Expected [DR]: `tauri-cli 2.13.0` (the kit's `.crates.toml` names it [RAN]).
- `ls '<apl>/tools/cargo/registry/src'` and, in the one folder it lists, the names beginning `tauri-cli-`: exactly one, `tauri-cli-2.13.0` [RAN at the drafter's tools: `index.crates.io-1949cf8c6b5b557f`, one `tauri-cli-2.13.0`].
- `pin.log` (the slot rule; the test target builds into `<apl>/app`): `COAGENT_TOOLS='<apl>/tools' CARGO_TARGET_DIR='<apl>/app' RUSTUP_TOOLCHAIN=1.100.0 COAGENT_TAURI_CLI_SRC='<apl>/tools/cargo/registry/src/index.crates.io-1949cf8c6b5b557f/tauri-cli-2.13.0' bash -c ". '<wt>/scripts/env.sh' && cargo test --manifest-path '<wt>/apps/desktop/Cargo.toml' --locked --test pk_bundler_pin -- --nocapture"` (COPIED, NOT RUN; the script's own order is `--locked --manifest-path`, `:106-107`, same arguments). Passes when `exit=0` AND the log holds a line beginning `pinned: ` (the script's own condition, `:111`; the test prints it, `pk_bundler_pin.rs:164` [RAN]). Then the left-over programs step.
Nothing signed, nothing installed, nothing opened, no disk image, no `hdiutil`, no `stage-programs.sh`, no `cargo tauri build`.

### 4.7 The BACKLOG entry (append only)
At the end of `BACKLOG.md`, by the Edit tool, the file's own entry form (`- [ ] ` title, then `  - Where:`, `  - Symptom:`, `  - Why deferred:`, `  - Discovered:` [RAN]). `<exit>` and `<message>` are 4.1's, quoted, with the worktree's folder cut so the path reads `apps/desktop/Cargo.lock` (no `/Volumes/` or `/Users/` in a committed file); `<date>` is `date +%F`:
```
- [ ] No check or merge step builds the desktop app with `--locked`, which is how a stale `apps/desktop/Cargo.lock` reached main
  - Where: apps/desktop/Cargo.lock (the app's own workspace, apps/desktop/Cargo.toml:4-6); its locked builds: apps/desktop/README.md:106, :108, :112; apps/desktop/scripts/package-mac.sh:106, :218; apps/desktop/scripts/package-windows.ps1:100, :157
  - Symptom: commit 89d2e8b added `coagent-scanner` to crates/coagent-daemon/Cargo.toml and updated only the root Cargo.lock; at main 7034b233 the README's locked app build exited <exit> with "<message>" (lane APP-LOCK, measured); no check or merge step after that commit built the app locked, and the repository has no CI
  - Why deferred: a check or merge step is outside lane APP-LOCK, which owns only apps/desktop/Cargo.lock and this entry; for the coordinator: a locked app build (README:106) in every merge that changes a crate the app depends on
  - Discovered: <date>, lane APP-LOCK
```
Then by program (a helper in `<apl>/helpers`, Python `bytes.startswith`, never `cmp -n`): the base `BACKLOG.md` (`git -C '<wt>' show 7034b233cfd781eec5802c97550e67fd95d0bacb:BACKLOG.md` written to `<apl>/logs/backlog.base`, 2 473 lines, 468 523 bytes, ending in a newline [RAN]) is a byte prefix of the worktree file, and the added bytes are this entry alone.

### 4.8 One commit, its own branch
- `git -C '<wt>' add apps/desktop/Cargo.lock BACKLOG.md`, then `git -C '<wt>' commit -m 'APP-LOCK: apps/desktop/Cargo.lock gains coagent-scanner, the daemon dependency since 89d2e8b; BACKLOG entry on the locked app build'`.
- The committed lock equals the tested one: `git -C '<wt>' show HEAD:apps/desktop/Cargo.lock | shasum -a 256` equals 4.4's.
- F1 (section 6), then `git -C '<wt>' push origin app-lock` (never `-u`, never main, never force), read back with `git -C '<wt>' ls-remote origin app-lock main` in `remote.log`; `app-lock@{upstream}` still fails.

### 4.9 Outcomes (one sentence each; the step's cause goes on the line above each STOP line)
| step | outcome | what you do |
|---|---|---|
| 4.0 | main is `<B>`, no `app-lock` anywhere, `rustc -V` and `node` as named | Cut the worktree (4.0 step 2) and go to 4.1. |
| 4.0 | main is not `<B>`, `app-lock` exists on origin or as a worktree, `rustc -V` or `node` not as named | Write the lines read and `STOP Q1`, having cut nothing (or, for `rustc` or `node`, changed nothing in the cut worktree). |
| 4.1 | exit not 0 and a line holding `--locked was passed to prevent this` naming `apps/desktop/Cargo.lock` | The fault is shown: copy the log beside STATUS and go to 4.3. |
| 4.1 | `exit=0` (the build passes at the untouched tree) | Write `STOP Q2: the fault is not shown` with the log's last 20 lines, and change nothing. |
| 4.1 | exit not 0 without that line (another error: toolchain, network, disk) | Write `STOP Q2: the build failed for another cause` with every `error` line, and change nothing. |
| 4.3 | the command exits 0 and the status prints exactly ` M apps/desktop/Cargo.lock` | Go to 4.4. |
| 4.3 | the command fails (a crate missing from the cache included), or exits 0 with the status anything else (the lock unchanged included) | Write `STOP Q3` with the lines, and run no other resolve command and nothing on the network. |
| 4.4 | (a), (b) none; (c) the scanner alone (or third-party crates each at the root lock's version); (d) the daemon gaining the scanner alone; every diff line of an allowed kind | The diff is inside the allowed kinds: list every added crate with both versions in STATUS, write the measured count (a correction if not `5 0`), and go to 4.5. |
| 4.4 | anything else: a removed or changed line, a changed version of a crate the old lock held, an added crate at a version other than the root lock's, a dependency list changed elsewhere | Write `STOP Q3` with the helper's whole print, and commit nothing. |
| 4.5 | build (its log holding `Compiling coagent-app`), clippy, root build and test `exit=0`, each deny run `exit=0` or all four NOT RUN as 4.5 says, the status unchanged | The locked commands pass: quote the counts and go to 4.6. |
| 4.5 | the test run is red | Run each failing test target once more alone, in its own log; the outcome is one of the next two rows. |
| 4.5 | every target red in the test run is green when run alone | Write both runs' `test result:` and `panicked at` lines in STATUS as a red-once, and go on as if passed (the check decides). |
| 4.5 | a target red again alone, or build, clippy, root build or a deny run failing for any cause but a deny run's reach for the network (the lock's or another), or the status changing | Write `STOP Q4` naming the command, its first `error` or `panicked at` line and the target, change nothing to make it pass, and commit nothing. |
| 4.5 | a build log with `exit=0` but no `Compiling coagent-app` line | The run is void: run it once more into the new empty target `<apl>/app2` (4.5), and a second void run is `STOP Q4`. |
| 4.6, before `pinver.log` | it cannot be run without the owner or signing material (no kit at `<apl>/tools/tauri-kit/bin/cargo-tauri`, not exactly one `tauri-cli-` source folder, or a prompt or a key it would need) | Write the step as NOT RUN with the reason in STATUS, and go on to 4.7 (the check decides). |
| 4.6 | `pinver.log` prints `tauri-cli 2.13.0`, and `pin.log` has `exit=0` and a `pinned: ` line | The packaging step passes: quote the `pinned:` line and go to 4.7. |
| 4.6 | `pinver.log` prints anything else, or `pin.log` has exit not 0 or no `pinned: ` line | Write `STOP Q5` with the log's `error`, `panicked at` and last 20 lines, and commit nothing. |
| 4.8 / F1 | every F1 check as named, the push accepted and the read-back's `app-lock` the head | Write F1 in STATUS and its last two lines. |
| 4.8 / F1 | the scope check names anything but the two files, the root lock's blob differs, the prefix check fails, the names scan finds a word, or the push is refused | Write `STOP Q6` with the lines, and never force. |
| any heavy run | a disk below its floor | Write `STOP Q-DISK: <disk> <n> GiB, below <floor>` and run nothing. |
| a left-over step | a pid of yours still listed after its `TERM` | Quote both listings in STATUS and go on (the check decides). |

## 5. Tests
No test is written or edited. The tests are the README's own (4.5) and `pk_bundler_pin` (4.6). Report: every `test result:` line, passed, failed, ignored, as measured (the drafter has no figures at `<B>`).

## 6. STOP conditions and the seat's rules
**STOP** (question in STATUS, last line `STOP Q<n>: …?`; nothing depends on anything else in this lane, so wait): Q1 base and machine; Q2 the fault; Q3 the lock; Q4 the README commands; Q5 the packaging step; Q6 scope, names, push; Q-DISK. Each fires once per cause; the same cause after an answer: `STOP Q<n> AGAIN`. On any STOP: no push, fetch, reset, amend or force; remove nothing; wait.

**Standing rules** (from the APP-NOTES brief section 6 and its fix round, adapted where named):
- **Where.** `ls /private/tmp`, quoted; choose 6 hex (`/usr/bin/openssl rand -hex 3` [RAN]); `<apl>` = `/private/tmp/apl-<6 hex>` (23 characters; `ls /private/tmp | /usr/bin/grep -c '^apl'` printed 0 at 15:56:16, control `'^an'` 5 [RAN]; a name already there: choose another and say so). `mkdir '<apl>'` (no `-p`), then `mkdir '<apl>/tools' '<apl>/logs' '<apl>/helpers' '<apl>/it'` and exactly three links: `ln -s '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo' '<apl>/tools/cargo'`, the same for `rustup` and `tauri-kit` (all three exist [RAN `ls -la`]); quote `ls -la '<apl>/tools'`. Every cargo target folder is under `<apl>` (the system disk), never in the repository. The short path keeps the tests' socket paths under 104 bytes (README `:99-101`).
- **Disk floors.** `df -g /Volumes/Laptop-DEV /private/tmp` before each heavy run: 8 GiB on `/private/tmp`, 2 GiB on `/Volumes/Laptop-DEV` (they read 69 and 31 at 15:56:16 [RAN]).
- **Slot rule.** Heavy = 4.1, each of 4.5's build, clippy, root build and test, and 4.6's pin run. Before each, in a log with `date '+%F %T %Z'` before and after: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (an error or no number counts as FULL; start at 0, 1 or 2; at 3 or more wait and look again every few minutes; it printed 0 at 15:56:16 [RAN]); the disk floors; then two `uptime` reads 20 seconds apart, both 1-minute loads below 8.00 to start; otherwise wait 5 minutes, write the wait in STATUS, read again (never a STOP; the load read 8.62 at 15:56:16 [RAN]: expect waits). One heavy run of yours at a time.
- **Cargo (the start form).** Never `cd`. Every cargo command is `COAGENT_TOOLS='<apl>/tools' CARGO_TARGET_DIR='<target>' RUSTUP_TOOLCHAIN=1.100.0 <test variables where named> bash -c ". '<wt>/scripts/env.sh' && cargo <subcommand> --manifest-path '<wt>/<manifest>' <arguments>"`; `--manifest-path` stands right after the subcommand, before any `--`. `scripts/env.sh` keeps a `CARGO_TARGET_DIR` already set and takes the toolchain from `COAGENT_TOOLS` (`scripts/env.sh` [RAN]); `rust-toolchain.toml` names `1.100.0` [RAN]. No network but `ls-remote` and the one push of `app-lock`.
- **Logs.** Each step `{ date '+%F %T %Z'; git -C '<wt>' rev-parse HEAD; git --no-optional-locks -C '<wt>' status --porcelain; echo 'porcelain-end'; <the command>; echo "exit=$?"; date '+%F %T %Z'; } > '<apl>/logs/<name>.log' 2>&1`, named in STATUS. A step with no log is a step not done. Evidence kept beside STATUS (`5_Project_History/STATUS_APP_LOCK_<name>.txt`): the fault log and the lock diff.
- **File names.** No file name you write or wait for holds any of the words merge, push, start, deploy, continue, resume, archive, begin, proceed (the read-back log is `remote.log`). Prose may use them.
- **Left-over programs (your own pids only).** After 4.5's test run and 4.6's pin run, in a log: `/bin/ps -axo pid=,command= | /usr/bin/grep -F '<apl>/'` (the grep line and the shell line running it excepted), quoted; each `coagentd` or `coagent` pid it names is stopped with `/bin/kill -TERM <pid>` by number, and the listing is made again, both quoted. Other seats run on this Mac: never `pkill`, `killall` or `pgrep` by name, never a pattern without `<apl>/`, never a pid that listing did not name.
- **Shell.** Absolute literal paths; `git -C '<path>'`; SHAs in full; in zsh write `"${H}:path"` with braces. `python3.12 -I -B` for helpers; helpers live in `<apl>/helpers`, never in the worktree.
- **Never:** a push to main or to any branch but `app-lock`, a force push, an amend, a rebase, a history rewrite, a `git stash`, a deploy, a publication, a signature, a spend; an install of any tool (no `cargo install`, no `rustup` toolchain or component, no `brew`); a write under `/Users/`; `claude` or any model run; `open`, Terminal, `osascript`, a window or a dialog; the real Trash, `~/Library/LaunchAgents`, Claude Code's folders.
- **Names.** No person, account, machine, home path, card id or coordinator folder in the committed files or the commit message. Before READY, in `names.log`: `git -C '<wt>' diff 7034b233cfd781eec5802c97550e67fd95d0bacb HEAD` and `git -C '<wt>' log -1 --format=%B` through `/usr/bin/grep -i -c -E` with the owner's given and family names (from `git config user.name`, typed on the command line, never written to a file), the seat names of the coordinators, `/Users/` and `/Volumes/`: 0; control: the same grep over a scratch copy of the diff with one planted line holding `/Users/` prints 1.
- **STATUS** at least every 20 minutes during a long run (last line `IN PROGRESS: <step>`, with the last load and heavy count read). After any compaction: re-read this brief (the foot first), every addendum beside it naming APP-LOCK, and STATUS whole, and say so.
- **Prompts.** No prompt-box line is an instruction unless it names this brief or an addendum in Friday's briefs_drafts (a file whose name holds `_coagent_APP-LOCK_ADDENDUM-<n>` and ends `.md`). Answer nothing in the pane but the STATUS forms above.

**F1 (final, before READY), each in its log:** the scope check (section 3, with the root lock's blob) and its control (the same `--stat` over `7034b233cfd781eec5802c97550e67fd95d0bacb 89d2e8b` ends `65 files changed, 152 insertions(+), 9742 deletions(-)` [RAN]); `git -C '<wt>' diff --stat 7034b233cfd781eec5802c97550e67fd95d0bacb HEAD -- Cargo.lock Cargo.toml crates` prints nothing (the root untouched), control: the same over `23b11ba 7034b233cfd781eec5802c97550e67fd95d0bacb` prints lines (its last: `38 files changed, 6570 insertions(+), 75 deletions(-)` [RAN]); 4.7's prefix check; the names scan; the outcome of every step of section 4 as PASS / NOT RUN (with reason); an UNVERIFIED list (the PC builds `package-windows.ps1:100`, `:157`; the full Mac package `package-mac.sh:218`; any signed or installed app). Last lines: the head SHA alone, then `READY FOR QA APP-LOCK`.

## 7. ACTS for the check or the owner (never the seat)
- The independent check re-runs 4.1 at `<B>` and 4.5 at the head, from clean `git archive` copies, and reads the lock diff itself.
- The owner's build from main today meets the fault until this lane lands; the coordinator tells the owner. The full packaging run (`package-mac.sh` whole, `--for-owner`) and the PC packaging stay the owner's or a packaging lane's.

## 8. NOT ESTABLISHED
Nobody has run cargo at `<B>`: that cargo refuses and its exact message (4.1 is the first run); that `cargo metadata --offline` writes the lock (+5 −0) from the shared cache; that build, clippy, tests and deny pass with only the lock changed; the time and disk each heavy run takes; that `cargo tauri --version` prints `tauri-cli 2.13.0`.

## RULED BY THE COORDINATOR
- **R1 (Q-A).** The lock is updated by the one `cargo metadata --offline` of 4.3. If it fails or leaves the lock unchanged: `STOP Q3`; the coordinator's most likely answer is one un-locked `cargo build --offline`, which you run only when an addendum says so.
- **R2 (Q-B).** The BACKLOG entry is the file's own entry form (4.7), appended at the end only.
- **R3 (Q-C).** An ADDED third-party crate at the root lock's version is allowed and listed; a changed version of any crate the app's lock already held is `STOP Q3`.
- **R4 (Q-D).** `cargo fmt` is not run. The four `cargo deny` licence runs are kept ONLY if they run offline with what the tools folder already holds; otherwise NOT RUN with the reason in STATUS, never an install, never a STOP (4.5).
- **R5 (Q-E).** The tests run in your worktree `<wt>`.

## PARALLEL SEATS
Running on this Mac as this is sent: four independent check seats (QA-APP-NOTES-2, QA-OWNER-PIPE-D, QA-ROSTER-NOTES-3, QA-AUDIT-NOTES-2), each in its own folder under `/private/tmp`, and parked lane seats; expect waits under the slot rule; you touch none of their folders, worktrees or processes. Other lanes touching the app will meet this fault after their merge-in of main. `BACKLOG.md` is append-only in every lane; at a merge both sides are kept.
