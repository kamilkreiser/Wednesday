STATE: DONE Sat 12 Dec 2026 16:01:45 AEDT (DRAFT final: 162 lines, 26 565 bytes)

# APP-LOCK drafter notes

## Listing of names holding APP-LOCK in briefs_drafts (15:53:49)
`ls ... | /usr/bin/grep -i 'APP-LOCK'` printed one name:
- 2026-12-12_coagent_MAIN-APP-LOCK_read.md
Control: same listing `grep -i -c 'APP-NOTES'` printed 39. (My two files did not exist before this.)

## DONE SO FAR
- Both files written. DRAFT: 160 lines, 26 293 bytes (`wc -l -c` at 16:00:53).
- Reader's file read whole; models read: APP-NOTES brief whole, APP-NOTES ADDENDUM-3's standing parts (cargo start form, slot rule, logs, left-over programs, push), KNOWN-TOOLS section 7.
- Every non-cargo literal run (list below); figures re-made by program (list below).

## STILL TO DO
- Nothing of mine. The second reader and the coordinator's RULED / PARALLEL SEATS sections.

## Facts read (at 7034b233 by git show / ls-tree / log / diff on the project repository, read verbs only)
- 15:54:38 `ls-remote origin refs/heads/main refs/heads/app-lock`: `7034b233cfd781eec5802c97550e67fd95d0bacb	refs/heads/main`; no app-lock line. `cat-file -t` = commit.
- 5_Project_History `STATUS_APP_LOCK` count 0 (control `APP_NOTES` 2). worktrees `app-lock` 0 (control `app-notes` 1).
- README: 99-101 the 32-byte rule; 105 export; 106 build --locked; 107 fmt; 108 clippy --locked; 110 root build --locked; 111-112 test --locked; 114-116 deny loop; 119-120 node for wz_page. `which node` = /opt/homebrew/bin/node.
- apps/desktop/Cargo.toml:4-6 own workspace; root Cargo.toml:20 `exclude = ["spikes", "apps/desktop"]` (re-made); :25 license Apache-2.0, :26 publish false.
- src-tauri/Cargo.toml:27 ipc, :28 daemon by path. coagent-daemon/Cargo.toml:31 scanner; [dev-dependencies] :46. coagent-scanner/Cargo.toml: no dependency, build = "build.rs".
- LOCK COMPARE (`/opt/homebrew/bin/python3.12 -I -B` tomllib over git show; `/usr/bin/python3` is 3.9.6, no tomllib): coagent-* entries, root vs app lock: scanner absent in app; daemon's app entry lacks "coagent-scanner"; every other difference is a dev-dependency of a path crate outside the app workspace (daemon: futures-util, rcgen, ring, rustls, tokio-rustls, tokio-tungstenite; audit: proptest, curve25519-dalek; crypto: proptest; relay: peak_alloc) [DR: cargo does not lock dev-deps of non-member path crates; consistent with the 12-07 lock]. App lock: 530 packages, `version = 4`, 5677 lines, 135 807 bytes.
- `git diff 23b11ba 7034b233 -- Cargo.toml 'crates/*/Cargo.toml' apps/desktop/Cargo.toml apps/desktop/src-tauri/Cargo.toml`: one added line (the scanner). App lock blob equal at both: 33ff7ae89e5f8dedcdc8dee918bce0ff87907555. `log 23b11ba..7034b233` on those manifests: 380a4eb (merge) and 89d2e8b only.
- Expected lock diff [DR]: +5 −0 (daemon list line after :681; a 4-line block between coagent-roster :735-744 and combine :746). Root lock scanner block :358-361 = `[[package]]`, name, version, blank (re-made).
- package-mac.sh: :82 lock sha before; :94 `cargo tauri --version`; :100-103 registry glob; :106 the pin cargo test --locked; :108-110 refuse on failure; :111 `grep '^pinned: '`; :218 tauri build --locked. package-windows.ps1 :100, :157. pk_bundler_pin.rs :25 VAR, :157 unset message, :164 `pinned:`.
- Tools: coagent/tools/{cargo,rustup,tauri-kit} exist; tauri-kit/.crates.toml: tauri-cli 2.13.0, bin/cargo-tauri; registry/src: one folder `index.crates.io-1949cf8c6b5b557f` with exactly one `tauri-cli-2.13.0`; toolchains 1.100.0-aarch64-apple-darwin and stable. rust-toolchain.toml channel 1.100.0.
- BACKLOG at main: 2473 lines, 468 523 bytes, last byte \n; last entry form `- [ ] ` + Where / Symptom / Why deferred / Discovered. No entry about the app lock (`Cargo.lock` hits :53, :2342, :2419: other subjects) or a locked app build / CI (`--locked` hits :980, :2265: other subjects).
- Scratch 15:56:16: `ls /private/tmp | grep -c '^apl'` 0, `'^apl-'` 0, control `'^an'` 5. df: Laptop-DEV 31 GiB available, /private/tmp (Data) 69. heavy_runs.sh 0. load 8.62 / 6.26 / 6.38. `/private/tmp/apl-a1b2c3/it` = 26 bytes; `apl-a1b2c3` = 10 characters.
- F1 controls: `diff --name-only 7034b233 89d2e8b | wc -l` = 65; `diff --stat 23b11ba 7034b233 -- Cargo.lock Cargo.toml crates` last line `38 files changed, 6570 insertions(+), 75 deletions(-)`.

## Literals in the brief: run / not run
RUN by me (read-only): the ls-remote (with app-lock); `ls` of worktrees; `ls /private/tmp | grep -c '^apl'`; `/usr/bin/openssl rand -hex 3` (printed 14c3cb); `/usr/bin/which node`; the two-file `shasum -a 256` of the Claude settings (2 lines); `df -g`; `heavy_runs.sh`; `uptime`; `ls -la` of coagent/tools; `ls` of the registry src and tauri-cli names; `git show <B>:BACKLOG.md | wc -l -c`; the two F1 controls; `/opt/homebrew/bin/python3.12 -V` (3.12.15); file-name gate-word check of every name the brief gives (0 hits; control `push.log` 1).
COPIED, NOT RUN (cargo, or writes, or the project's script): worktree add; `rustc -V` via env.sh (expected print copied from APP-NOTES ADDENDUM-3 A0 / its verdict V:15, not re-made); 4.1 locked build; 4.3 `cargo metadata --offline`; 4.5 build, clippy, root build, test, four deny runs; 4.6 `cargo tauri --version` and the pin `cargo test`; `mkdir`/`ln -s`/`cp` (they write); the lockcmp helper (the seat writes it); the commit, push, ls-remote app-lock read-back; the names scan (needs the head); the log wrapper as a whole.
Figures NOT re-made: the rustc version string; the reader's "no CI" (marked copied in the brief).

## Outcome table (each cell -> the ONE brief sentence that applies; all are rows of brief 4.9)
| step | outcome | brief sentence |
|---|---|---|
| base | main = 7034b233, no app-lock | 4.9 row 0 "Cut the worktree (4.0 step 2) and go to 4.1." |
| base | main other / app-lock exists / rustc or node wrong | 4.9 row 1 "Write the lines read and STOP Q1, having cut nothing." |
| fault | shown (exit≠0, --locked line, no Compiling) | 4.9 row 2 "The fault is shown: copy the log beside STATUS and go to 4.3." |
| fault | not shown (exit 0) | 4.9 row 3 "Write STOP Q2: the fault is not shown … and change nothing." |
| fault | fails for another cause | 4.9 row 4 "Write STOP Q2: the build failed for another cause … and change nothing." |
| lock update | status other than one M line, or command fails (incl. lock unchanged) | 4.9 row 5 "Write STOP Q3 … and run no other resolve command." |
| lock diff | inside allowed kinds | 4.9 row 6 "The diff is inside the allowed kinds: list … and go to 4.5." |
| lock diff | outside (removed/changed line, changed version, added crate ≠ root version, other dep list) | 4.9 row 7 "Write STOP Q3 with the helper's whole print, and commit nothing." |
| each locked command (build, clippy, root build, test, deny) | passes | 4.9 row 8 "The locked commands pass: quote the counts and go to 4.6." |
| each locked command | fails (test target: once more alone) or status changes | 4.9 row 9 "Write STOP Q4 naming the command … and commit nothing." |
| packaging step | passes | 4.9 row 10 "The packaging step passes: quote the pinned: line and go to 4.7." |
| packaging step | fails | 4.9 row 11 "Write STOP Q5 … and commit nothing." |
| packaging step | cannot be run without the owner | 4.9 row 12 "Write the step as NOT RUN with the reason in STATUS, and go on to 4.7 (the check decides)." |
| scope / names / push | wrong or refused | 4.9 row 13 "Write STOP Q6 with the lines, and never force." |
| disk | below floor | 4.9 row 14 STOP Q-DISK sentence. |
| left-over pid | still listed after TERM | 4.9 row 15 "Quote both listings in STATUS and go on (the check decides)." |
| a build | exit 0 but no `Compiling coagent-app` line | 4.9 void row "The run is void: run it once more, and a second void run is STOP Q4." |

## Least sure (for the second reader)
1. That `cargo metadata` (no --locked) writes Cargo.lock. I believe it does (it resolves and saves the lock like build), but nobody ran it here. Fallback written as R1 (b) via STOP Q3.
2. That `--offline` resolves from the shared CARGO_HOME cache with the existing lock (the index cache for all 530 locked packages should be there from earlier app builds). If not, it is STOP Q3, not a network run.
3. That the app tests, clippy -D warnings and deny pass at main with only the lock changed: nobody has built the app at 7034b233 (APP-NOTES and other app lanes may already carry fixes not on main). A clippy or test failure unrelated to the lock would STOP this small lane at Q4.
4. The 4.6 `PATH=\"…:\$PATH\"` escaping inside the double-quoted `bash -c`: it is meant to pass a literal `$PATH` to bash so env.sh's cargo path is kept. Check it reads right in zsh.
5. The names-scan words: I wrote them as a description ("the owner's given and family names, the seat names of the coordinators, /Users/, /Volumes/"), not literals, to keep names out of files; a reader may want the model's exact form.
6. Whether running the README test suite inside the worktree (rather than a `git archive` copy as APP-NOTES' final did) can leave files in the worktree; 4.5's per-command status check catches it as Q4.
7. The seat's home path in 4.0 step 5 (the Claude settings checksum) names the owner's home; it is in the brief only, never committed.

## QUESTIONS (with my proposed answer; I did not wait)
- Q-A. Lock-update command: `cargo metadata --offline` (compiles nothing, no build script, no newer index) vs an unlocked `cargo build --offline`. Proposed: metadata (brief R1 a).
- Q-B. "One BACKLOG line": the file's own entry form is a `- [ ]` title plus four sub-lines. Proposed: the entry form (brief R2 a), text in 4.7.
- Q-C. An ADDED third-party crate at the root lock's version: allowed and listed; any version change of a crate already held: STOP. Proposed: as written (R3). None expected (scanner has no dependency).
- Q-D. Should the seat also run README :107 (fmt) for a complete block? Proposed: no; no Rust source changes, and the order named three commands plus :110; deny (:115) IS included because the lock changes what it reads.
- Q-E. Tests in the worktree vs a clean `git archive` copy. Proposed: worktree (the lock is the only change; one fewer cold build); the independent check uses archive copies (brief section 7).
