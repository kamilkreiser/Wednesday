STATE: DONE 17:27:08

# QA-APP-LOCK pair: finisher's notes (in-session finisher for Friday, 2026-12-12)

Started 17:16:56. The first drafter died; it left the check brief DRAFT (215 lines, 50 322 bytes) and a 95-byte stub here. The stub was replaced at 17:16:56 BEFORE it was read (its content is lost; a finding against this finisher). No AFTER-BLIND existed; `..._AFTER-BLIND_DRAFT.md` written 17:22, repaired to 17:26.

## Files at the end (by program, 17:26:28)
- check brief DRAFT: 228 lines, 53 968 bytes. Tokens: `<HH:MM>` 1 (on line 1), `@@LSREMOTE-LINE@@` 1, `@@` 2 (the token's own two).
- AFTER-BLIND DRAFT: 102 lines, 24 342 bytes. Tokens: `<HH:MM>` 1 (on line 1), `@@LSREMOTE-LINE@@` 0, `@@` 0.
- issue_pair.py's own checks simulated over both (no ls-remote, no write): counts (1, 1, 1, 0) as required; line-1 checks pass; no token or `@@` left after the fill.
- PARALLEL SEATS: the brief holds `[[FRIDAY FILLS BY HAND BEFORE ISSUE: the seats running at issue, by name]]`; issue_pair.py does NOT fill or refuse it: Friday replaces it by hand in the `_FINAL` before issue.

## Re-made figures, each beside its output (read verbs on <repo>; Python 3.12 over `git show` output in the finisher's scratch)
- `cat-file -t` HD, B: `commit`, `commit`. `merge-base --is-ancestor B HD` rc 0; `HD B` rc 1.
- `log --format='%H %P %ad %cd' --date=iso B..HD`: `4e6673a3e92e539b97cfbb142682ef680f11bb2f 7034b233cfd781eec5802c97550e67fd95d0bacb 2026-12-12 17:05:21 +1100 2026-12-12 17:05:21 +1100`.
- numstat B HD: `5 0 BACKLOG.md`, `5 0 apps/desktop/Cargo.lock`; stat ` 2 files changed, 10 insertions(+)`.
- rev-parse: root lock B and HD `ea46eba924903eaa4a40ab3c12b7163ae798b31b`; app lock B `33ff7ae89e5f8dedcdc8dee918bce0ff87907555`, HD `c4836d6ee86799b99ddd78c1de4129980fa97393`; BACKLOG B `ecc02a56…`, HD `90bbafbf…`.
- sha256 app lock B `e3fcc4e44e3df6400a63fa4a0a40fbac815e96e9373ed2666f9373155a6a730e` (135 807 B, 5 677 lines); HD `39dcf3b18daf7835ec5e73137f1242b12026c11dadbfe50e599f713dad1987e2` (135 883 B, 5 682 lines).
- filtered diff B HD (Cargo.lock Cargo.toml crates apps/desktop/src-tauri apps/desktop/Cargo.toml): empty. Same over `87e2094b… (B~1) B`: EMPTY (the DRAFT's control could not fire). Over `23b11bad0b452b7a4ee3f502f4bb3972937c844b B`: last line ` 126 files changed, 28729 insertions(+), 265 deletions(-)`.
- ls-remote origin 17:18:39: `app-lock` 4e6673a3…, `main` 7034b233….
- Parser (tomllib, key name/version/source): 530/531/164 packages; (a) none (b) none (c) coagent-scanner 0.0.1, root 0.0.1 (d) coagent-daemon +coagent-scanner (e) none.
- Lines at HD: `name = "coagent-daemon"` 671; ` "coagent-roster",` 681; ` "coagent-scanner",` 682; `name = "coagent-roster"` 738; `name = "coagent-scanner"` 749; `name = "combine"` 753.
- BACKLOG: base 468 523 B, 2 473 lines, sha256 e24e2e18…; head 469 585 B, 2 478 lines; startswith True, control False; added 1 062 B, 5 lines, sha256 365382e4…; equal to `<lb>`:92-96 filled with 101 / `error: cannot update the lock file apps/desktop/Cargo.lock because --locked was passed to prevent this` / 2026-12-12 (True); without `error: ` False.
- Mutants (anchor count at HD; after edit): M1 1 → old 0 new 1, 135 863 B, anchor at line 681; M2 1 → old 0 new 1, 135 884 B, line 753; M3 1 → old 1 new 1 (old inside new), 135 938 B, line 749. Parser over M1: (d) EMPTY; M2: (a) combine 4.6.9, (c) combine 4.6.99 root none, (e) combine; M3: (c) coagent-unused root none.
- README at HD = at B (byte-equal); lines 99-102, 106, 108, 110, 111-112, 114-116, 119-120 as the brief cites; `rust-toolchain.toml` channel 1.100.0; `scripts/env.sh`:21 keeps CARGO_TARGET_DIR, :20 sets RUSTUP_HOME/CARGO_HOME from COAGENT_TOOLS; `package-mac.sh`:106 (`cargo test --locked --manifest-path`), :111 (`grep '^pinned: '`), :218; `package-windows.ps1`:100, :157; `pk_bundler_pin.rs`:164 the `pinned:` print; `src-tauri/Cargo.toml`:27-28 coagent-ipc, coagent-daemon by path; root `Cargo.toml`:20 `exclude = ["spikes", "apps/desktop"]`.
- `git grep -n -e '--locked' HD -- apps scripts ci .github`: app builds only README 106/108/112, package-mac.sh 106/218, package-windows.ps1 100/157; `ci/proposed-workflow.yml` exists (line 1 `# NOT ACTIVE…`), no `.github/`.
- 89d2e8b show --stat: 6 files; Cargo.lock (root) +1, crates/coagent-daemon/Cargo.toml +1 (`coagent-scanner = { path = "../coagent-scanner" }`).
- Tests at HD: 65 `.rs` files directly in tests/; `#[test]`+`#[tokio::test` attributes over src-tauri sum 164; `#[ignore` 0.
- Card-id regex over added lines and message: no match; control `wed-x-1207` matches.
- Prefix `^qal-` in /private/tmp: 0 at 17:18:39 and 17:22; control `^apl-` 1.
- `<rev>` app_lock 0, app_notes 4; 5_Project_History QA_APP_LOCK 0, QA_APP_NOTES 2; df 54 / 31; python3.12 3.12.15; /usr/bin/python3 3.9.6; node link to Cellar/node/26.8.1; `<tools>` has cargo, rustup, tauri-kit; cargo/bin has rustup and cargo-deny; registry/src one folder `index.crates.io-1949cf8c6b5b557f`.
- `gate_APP_NOTES_verdict.md` line 1: `VERDICT: NO GO — head 6c2db797…`, one U+2014.
- `<apl>` [ls/stat/head/tail/grep -c only]: 55 files in logs; build.log 16:11:49-16:12:24, 303 Compiling, coagent-app at line 307; clippy 16:58:39-16:59:22 (1 Compiling); root 16:59:42-16:59:53 (116); test 17:00:13-17:03:59; pin 17:04:37-17:04:38 (0 Compiling); every log's rev-parse B, porcelain ` M apps/desktop/Cargo.lock`.

## Copied, not re-made (marked so in the pair)
`rustc 1.100.0 (0ef1bc386 2026-11-09)`; `heavy_runs.sh` 0 at 17:08; the lane's 164/0/0 sums and 68 result lines (structure re-made, runs not); `pinned:` line text; `tauri-cli 2.13.0`; deny `licenses ok`; `rand_core` BACKLOG line numbers; the scratch-git form of the newest pair; the 303/116 Compiling counts as a forecast of the check's own runs.

## Command literals: run vs read
RUN by the finisher (forms checked by running): `ls /private/tmp | /usr/bin/grep -c -e '^qal-'`; the `ls '<rev>' | grep -i -c` and `ls '<proj>/5_Project_History' | grep -i -c` reads; `df -g`; `python3.12 --version`; `ls -l /opt/homebrew/bin/node`; `git cat-file -t`, `merge-base --is-ancestor`, `log --format=… B..HD`, `diff --stat/--numstat`, `rev-parse "<sha>:Cargo.lock"`, the filtered `diff --stat` and its new control, `git grep -n -e '--locked' HD -- apps scripts ci`, `ls-tree`, `log -1 --format=%B`, `show --stat 89d2e8b`, `ls-remote origin refs/heads/app-lock refs/heads/main`.
READ ONLY (not run): every cargo literal (UNRUN, marked so); `node --version`; `openssl rand`; `mkdir`; `ln -s`; `rustup show active-toolchain`; `heavy_runs.sh`; `uptime`; `pgrep`/`kill`; `shasum`; the scratch-git join form; `archive | tar`.

## Repairs to the brief DRAFT (in place)
1. Point 2 control `B~1 B` printed nothing: replaced by `23b11bad… B` [RAN].
2. Point 2 GO row "(d) only" → "(d) EXACTLY … losing nothing", and (c) named in the row (M1 would have passed "only" with an empty (d)).
3. Point 5 used `MG` (main at the check) for the join: now `MI`, the pair's main; a moved main written, never a STOP (ruling); row added.
4. Section 0 named main `M2`, clashing with mutant M2: renamed `MS`.
5. N1 widened to "not exactly the two paths" (narrower scope had no row); N7 reworded so a byte difference that makes no sentence false is point 2's Minor, not N7; N8 added (planted mutant surviving, no equivalence proof).
6. Verdict table: rows added for deny green; sums differing from the lane's claim; plain metadata failing with the lock unchanged; main moved; point 7 CUT-and-differs, a log on another tree, `<apl>` absent; point 8 untestable claim; own-mutant equivalence needs its proof.
7. RULED 6 contradicted today's ruling (second NO GO = card): now first and second = fix order, third = card; section 6's owner sentence matched. RULED 8-11 added (moved main; lane counts are claims; surviving mutant NO GO unless equivalence proof; Notes never lower a red). Grading rule: a red is graded by point 3 first.
8. Verdict line 1 form `VERDICT: <grade> — head <sha>` named (the model's form).
9. Applier refusal keyed on the NEW text's count (M3's new text holds its old text).
10. Slot rule: mutant `cargo metadata` runs are light.
11. PARALLEL SEATS placeholder made a hand-fill marker; marks updated where the finisher re-made a figure; heavy_runs 0 marked copied.

## Leaks
The DRAFT held no answer (scanned by program for 164, the lock hashes, 101, 5/0, 1062, 468523, combine, M1-M3, ea46eba, proposed, 2.13.0: only a file name hit `164` in `1644`). Nothing moved.

## Log
- 17:16:56 started; notes written first.
- 17:22 AFTER-BLIND draft on disk; 17:24-17:26 brief repairs; 17:26 token simulation passes.
