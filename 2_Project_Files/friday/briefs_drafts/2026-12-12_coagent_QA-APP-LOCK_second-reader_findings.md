STATE: DONE 17:31

# QA-APP-LOCK pair: second-reader findings

FINALs made 17:28 as byte copies of the drafts (53 968 and 24 342 bytes), repaired in place. At 17:31, by program: brief FINAL 228 lines, 54 283 bytes, `<HH:MM>` 1 (line 1), `@@LSREMOTE-LINE@@` 1, `@@` 2 (the token's own pair); AFTER-BLIND FINAL 105 lines, 25 852 bytes, `<HH:MM>` 1 (line 1), `@@LSREMOTE-LINE@@` 0, `@@` 0. Marker `[[FRIDAY FILLS BY HAND BEFORE ISSUE: the seats running at issue, by name]]` count 1, on the last line. issue_pair.py has NO dry form: its checks were run in memory (counts (1,1,1,0), line-1 checks, no token or `@@` after the fill): pass. It does not fill or refuse the hand marker.

## Findings

1. **Major (ruling 6 missing)**, AFTER-BLIND point 8 row "the repository has no CI" graded it "GO with a BACKLOG fix"; the coordinator's answer to the finisher's question 1 (a NOTE, never a NO GO by itself) was not there. Proof: the row's text; `ci/proposed-workflow.yml` line 1 `# NOT ACTIVE. This file is a proposal only…` (my `git show` 17:29). Repair: row now cites RULED 14; RULED 14 added to the AFTER-BLIND only. The brief's point 8 "word for word" row now reads "…or the grade the AFTER-BLIND's RULED section names for that claim, never a NO GO" (no answer given).
2. **Major (verdict table, d)**, brief point 4: the GO row ("plain leaves lock identical, `--locked` exit 0") and the GO WITH NOTES row ("plain exits not 0, lock identical, `--locked` 0") BOTH applied to one result. Repair: GO row now requires the plain run to exit 0.
3. **Minor (d)**, brief point 1, row 3 read "exit not 0 with no lock-refusal line": a refusal line WITH a `Compiling coagent-app` line fit no row. Repair: "exit not 0 and not the fault as point 1 defines it".
4. **Minor (d)**, brief point 2 lock rows: a lock with every line inside the kinds but (d) not exactly the daemon gaining the scanner fit neither row. Repair: NO GO row is now "any other lock result … or (d) not exactly …".
5. **Minor (d)**, brief point 3: a pin run with `exit=0` and no `pinned: ` line was not named as red. Repair: red defined in the "red once" row as "not passing as point 3 defines its pass".
6. **Minor (ruling 5 differs)**, brief RULED 6, section 6 and AFTER-BLIND RULED 6 said "a third is a card to the owner". Repair: "a third: report it (what follows is the coordinator's)" in all three places.
7. **Minor (leak, c)**, brief point 2 named `23b11bad…` as "the app lock's last commit before the lane" and said `B~1 B` prints nothing under the filter. Those are point 8 answers. Repair: both phrases cut; the control literal stays. They are kept in AFTER-BLIND 0.
8. **Minor (f)**, the AFTER-BLIND named no variant that the mutant sketches do not use. Repair: one variant added per mutant in section 3, marked [DR] and not run.
9. **Minor (e)**, brief section 3 says `COAGENT_TEST_SCRATCH` must be "a real path (`README`:99-102)". Lines 99-102 at `HD` say only "at most 32 bytes". Repair: that sentence is now marked unverified.
10. **Minor (completeness)**, AFTER-BLIND point 8 `--locked` hit list left out `package-windows.ps1:121`, `:15` and `stage-programs.sh:85`, `:9` (step text, echo and comments of the ROOT builds). Repair: added. The judgement is unchanged.
11. **Note**: `df -g` at 17:29 shows `/System/Volumes/Data` at 50 GiB, not the 54 the pair records from 17:20. Still above the floor. Not changed.
12. **Note (g)**, `Q/tools` = `/private/tmp/qal-<6 hex>/tools`, which is 29 characters, not "at most 20". The brief's "10 characters, under the 20" counts the folder name only. README:100 limits `<folder>` to 16 ASCII characters, and `qal-xxxxxx` is 10. Not repaired: question 1.

## Rulings
1 applied (brief RULED 3, 9; point 3 lays sums beside the claim) · 2 applied (RULED 8, point 5) · 3 applied (RULED 10; AB RULED 10, 12) · 4 applied (RULED 11; grading rule) · 5 differed, repaired (finding 6) · 6 missing, repaired (finding 1; AB RULED 14) · 7 applied (AB §3 [DR], fallback line, NOT ESTABLISHED); made explicit as AB RULED 15 · 8 applied (count 1, last line).

## Read verbs run (17:28-17:30), outputs
- `cat-file -t` HD, B: `commit`, `commit`; `merge-base --is-ancestor B HD` rc 0; `HD B` rc 1.
- `log --format='%H %P %ad %cd' --date=iso B..HD`: one line, HD, parent B, `2026-12-12 17:05:21 +1100` both.
- `diff --numstat B HD`: `5 0 BACKLOG.md`, `5 0 apps/desktop/Cargo.lock`; `--stat` tail ` 2 files changed, 10 insertions(+)`.
- `rev-parse`: root lock `ea46eba9…` both; app lock `33ff7ae8…` / `c4836d6e…`; BACKLOG `ecc02a56…` / `90bbafbf…`.
- Filtered diff B HD: empty. Control `23b11bad… B`: ` 126 files changed, 28729 insertions(+), 265 deletions(-)`. `B~1 B` under the filter: 0 lines.
- `log -1 --format=%B HD | wc -l`: 4 (3 lines plus a trailing newline line from wc's count of `%B`'s extra newline; the AB says 3 lines: consistent).
- `ls-remote origin` 17:28:57: app-lock `4e6673a3…`, main `7034b233…`.
- `git grep -n -e '--locked' HD -- apps scripts ci .github`: the app builds are README 106/108/112, package-mac.sh 106/218, package-windows.ps1 100/157. Root builds and text are as in finding 10. ci/proposed-workflow.yml 26/28 `--workspace`; check.sh 12/13 `--workspace`. Root `Cargo.toml`:20 `exclude = ["spikes", "apps/desktop"]`.
- `show --stat 89d2e8b…`: 6 files; `Cargo.lock` +1, `crates/coagent-daemon/Cargo.toml` +1; no app lock.
- `ls-tree HD`: no `.github`; `ci` present. `log -1 B -- apps/desktop/Cargo.lock`: `23b11bad… Mon Dec 7 10:11:53 2026 +1100`.
- README 99-102, 106-112, 119-120; env.sh 6-25 (env.sh:21-22 set RUSTUP_HOME/CARGO_HOME from COAGENT_TOOLS and keep CARGO_TARGET_DIR); rust-toolchain `1.100.0`; src-tauri/Cargo.toml 27-28; package-mac.sh 105-106, 111 (`grep '^pinned: '`), 218; pk_bundler_pin.rs:164: all as cited.
- Tests: 65 `.rs` in tests/; attribute sum 164; `#[ignore` 0 files.
- `ls /private/tmp | grep -c '^qal-'` 0, `^apl-` 1, `^qald` 1. `<rev>` app_lock 0 / app_notes 4. 5_Project_History QA_APP_LOCK 0 / QA_APP_NOTES 2. `<tools>`: cargo, rustup, tauri-kit present; cargo/bin has rustup and cargo-deny; registry/src `index.crates.io-1949cf8c6b5b557f`. node → Cellar/node/26.8.1; python3.12 3.12.15; /usr/bin/python3 3.9.6; heavy_runs.sh exists. `ls -d /private/tmp/apl-259b05` present.
- gate_APP_NOTES_verdict.md line 1: one U+2014.

## Re-made by program (Python 3.12 over git show bytes)
App lock sha256, bytes and lines at B and HD: equal to the pair's. Root lock 37 849 bytes, 1 549 lines. BACKLOG sizes and sha256: equal. `startswith` True, control False. Added bytes 1 062, 5 lines, `365382e4…`. Parser: 530/531/164; (a) none; (b) none; (c) scanner 0.0.1 (root 0.0.1); (d) daemon +scanner; (e) none. Mutant anchors, each counted 1 at HD: M1 line 681, after-edit 135 863 B, (d) empty; M2 line 753, 135 884 B, combine removed / added; M3 line 749, old 1 / new 1 after, 135 938 B, coagent-unused added. Lines: daemon 671, scanner dependency 682, scanner block 749, combine 753. Card regex: added 0, message 0, control 1. Old app lock has scanner 0 (control daemon 1).

## Read, not run
Every cargo literal (points 1, 3, 4, M, 5's metadata, TP `rustup show`); `node --version`; `openssl rand`; `mkdir`; `ln -s`; `heavy_runs.sh`; `uptime`; `pgrep`/`kill`; `shasum` (point 4 targets Q, which does not exist yet); `archive | tar`; the scratch-git join form; the `<BACKLOG equal to lb:92-96 filled>` comparison (I did not re-make the fill equality).

## Copied, not re-made
`rustc 1.100.0 (0ef1bc386 2026-11-09)`; heavy_runs 0 at 17:08; the lane's 164/0/0 sums and 68 result lines; the `pinned:` line text; `tauri-cli 2.13.0`; deny `licenses ok`; the `rand_core` BACKLOG lines; the BACKLOG fill equality with `error: `; 303/116 Compiling counts; all [LS] `<apl>` facts; `log 89d2e8b..B` printing 23b11ba; 89d2e8b's date.

## Drafter notes compared (read last)
They agree with every figure I re-made. They did not catch findings 1-10.
