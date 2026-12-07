From Friday, 2026-12-07. READ WHOLE FIRST. It holds NO answers. The drafter's readings, the second reader's, the rating rulings and the drafter's findings on the order are in `<bd>/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-R2_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Head** `f576d97e17c07093ec90d34a9c48d51871fc5964` (= `H2`; the line above `READY FOR QA PC-UNINSTALL-GUARD R2` in the lane STATUS). **Fixed:** `H1` = `030241f250db68050fb4b07cf606ac8e1ae12357` (passed the full check, GO WITH NOTES); `BASE` = main `f7a9381fe2dd04451c3d476aaf9653a6baabd085`.

Project CoAgent, personal; no client. You are a NEW seat **QA-PC-UNINSTALL-GUARD-R2**, on Opus, no memory: a SHORT DELTA CHECK of one test-only round. Aim 30 minutes; bound 60 (section 7). You report in STATUS; you are answered only by a `<bd>/2026-12-07_coagent_QA-PC-UNINSTALL-GUARD-R2_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files` (READ ONLY); `<wt>` = `<proj>/worktrees/pc-uninstall-guard` (the lane's; never run in it); `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `Q` = `/private/tmp/qg-<6 hex>`. Files: `hk` = `apps/desktop/src-tauri/windows/hooks.nsh`; `pk` = `apps/desktop/src-tauri/tests/pk_nsis_hooks.rs`; `dd` = `crates/coagent-daemon/src/datadir.rs`; `rc` = `crates/coagent-daemon/tests/redirect_check.rs`. Single-quote every path. SHAs in full; never `$H:<path>` in zsh. Never the local branch `main`; use SHAs and `ls-remote`. A failing literal: corrected ONCE, said in STATUS.

# Did the round change ONLY the two test files, is everything it touched green at `H2`, and do its four new tripwires (a test of an entry that cannot be read, a pin of the data-folder variable `G5`, a refusal of lines ending in `\` `G6`, and the token-count check `G5a` beside the old count loop) each bite a real edit? Nothing else.

**Scope, CLOSED.** Only the delta `H1..H2`. NOT: anything the full check settled at `H1` (worlds, the hook's reading, the Windows code, the case table, red first); the whole daemon suite; `build.sh`; any app, installer, `makensis` or PC step; `/private/tmp/pcug-*`; the full check's `/private/tmp/qg-c8c078`.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PC_UNINSTALL_GUARD_R2_verdict.md`; evidence `<rev>/gate_pc_uninstall_guard_R2_tests/` (logs as you go; `MANIFEST.sha256` last).
2. STATUS `<proj>/5_Project_History/STATUS_QA_PC_UNINSTALL_GUARD_R2.md`; last line `IN PROGRESS: …`, `STOP Q<n>: …` or, at the end, `VERDICT WRITTEN: <GO | GO WITH NOTES | NO GO> f576d97e17c07093ec90d34a9c48d51871fc5964`; updated at least every 15 minutes.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`; make `Q`. `id -u` quoted.
4. Facts (`git --no-optional-locks -C '<repo>'`; one differs: `STOP Q1`): `ls-remote origin pc-uninstall-guard main` (branch = `H2`; main has moved past BASE since this lane forked: it read `c2f59eb8d130cb592ea3a9e8f101737b1141abdb` at Friday's last read (two lanes have landed since the fork); quote what you see; a main that differs from BASE is NOT a difference here and no STOP); `merge-base --is-ancestor H1 H2` exits 0; `log --merges --oneline H1..H2` empty; `log --format='%H %p %ad %s' --date=iso H1..H2` quoted; the lane STATUS `<proj>/5_Project_History/STATUS_PC_UNINSTALL_GUARD.md`: its last two non-empty lines only.

## 1. THE BLIND PART
Before you read any order, verdict, test or the lane's account. Under STATUS `BLIND LIST PCUG-R2`, `date` at its start.
- **(a)** From `git show H2:apps/desktop/src-tauri/windows/hooks.nsh` ALONE (read whole): every line, by number and text, that a rule "the code lines naming the data-folder variable, any case, any instruction, are exactly these, in order" must hold; and the lines you leave out, with why.
- Then, and only then, read `git diff H1 H2` (the two test files) whole.
- **(b)** Three one-line edits, to `hk` or to either test file, that you predict would still slip past `G5`, `G5a`, `G6` or the new unreadable-entry test (for `hk`: the pin test stays green; for a test file: its tests stay green and every control still fires, while a catch is lost: name the catch). Each: file:line at `H2`, exact text, what it would let through, why it slips.
- `date` when the list closes, NO SOONER than 10 minutes after its start; next line, the `date` you first open AFTER-BLIND. A wrong prediction is recorded in the verdict, never repaired.

## 2. Then read WHOLE
AFTER-BLIND first (its rulings bind; it names the order files); the order and second-reader files it names; the lane STATUS's `## ADDENDUM-2` and `## ADDENDUM-3` sections; `<rev>/gate_PC_UNINSTALL_GUARD_verdict.md`; `<rev>/gate_pc_uninstall_guard_tests/logs/T2.log`. **The lane STATUS's clock times are typed, not measured: take none as evidence.**

## 3. Where you work
Only `Q`, your STATUS, the verdict, the evidence folder. **Never `cd`.** Nothing in the owner's home.
- `git init 'Q/gho'`; `git -C 'Q/gho' fetch '<repo>' pc-uninstall-guard`; `FETCH_HEAD` = `H2`. Copies by `git -C 'Q/gho' archive <sha> | tar -x -C 'Q/<d>'` (make `Q/<d>` first; then `ls` one file in it): `Q/h` (`H2`, never edited); `Q/k<n>` (`H2` + ONE edit). `diff -r` of each `Q/k<n>` against `Q/h` kept in `K_diffs.txt`, one line each.
- **Toolchain**, exactly as the full check: `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`; `RUSTUP_TOOLCHAIN=1.100.0`; ONE `cargo fetch --locked` per manifest (root, `apps/desktop`) before the first build, nothing else on the network; every run its OWN EMPTY `CARGO_TARGET_DIR` under `Q`, set before `env.sh`:
  `env -i HOME='Q/home' TMPDIR='Q/tmp' PATH=/usr/bin:/bin:/usr/sbin:/sbin COAGENT_TOOLS='Q/tools' RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR='Q/<copy>T<n>' /bin/bash -c '. "Q/<copy>/scripts/env.sh" && rustc --version && <cargo command>' > '<log>' 2>&1; echo "rc=$?"`
- **Runs at `H2`** (default profile): **P** `cargo test --locked --manifest-path "Q/h/apps/desktop/Cargo.toml" --test pk_nsis_hooks -- --nocapture`; **RC** `cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "Q/h/Cargo.toml" --test redirect_check -- --nocapture`; **F** `cargo fmt --all --check` and `cargo clippy --workspace --all-targets --locked … -- -D warnings`, each for `Q/h/Cargo.toml` and `Q/h/apps/desktop/Cargo.toml`. **Mutants** lean (`CARGO_PROFILE_DEV_DEBUG=0 CARGO_INCREMENTAL=0`): `hk` edits by P's line; `dd` edits by RC's line. A run counts only if its log shows `Compiling coagent-daemon v0.0.1 (Q/<copy>/crates/coagent-daemon)` or `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`.
- **Disk.** Before each build: `df -g /private/tmp` and `df -g /Volumes/Laptop-DEV` (floors 8 and 2 GiB; below: `STOP Q-DISK`, delete nothing) and `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (must print 0-2).

## 4. What to check (CLOSED)
**S. Scope** (git). `diff --name-only H1..H2` quoted whole; control: `diff --name-only BASE..H1` lists something. `diff --stat H1 H2 -- crates/coagent-daemon/src apps/desktop/src-tauri/windows apps/desktop/src-tauri/src` prints nothing. `rev-list --count H1..H2`: 1 or 2 may stand; say which.
**T. Green at `H2`** (TESTED). P: `ok. 1 passed`; every `fired` line quoted; your count of them; for each control the rule its message starts with; controls 1-21's lines against `T2.log`'s. RC: `test result:` line, passed count, every `SKIPPED`/`NOTE`/`UNRUN` line. F: each rc. Say why you ran RC and not the whole daemon suite.
**C. The count loop** (READ, git). Every removed (`-`) line of `git diff H1 H2 -- 'apps/desktop/src-tauri/tests/pk_nsis_hooks.rs'`, quoted (or "none"). The loop that counts texts over the whole file (`s.matches(v).count()`), quoted at `H1` and at `H2` with its rows and numbers, file:line each. The check whose error text begins `G5a:`, quoted, and where it sits among the rules (after which, before which; file:line).
**M. The new tripwires bite** (TESTED, lean, own copy and target each). Each in its own `Q/k<n>`:
- **M1** in `dd`: the line `unreadable.get_or_insert(p);` inside the `Err(_)` arm of the entry loop (find it by `grep -n`; quote its number) made blank. RC's line.
- **M2** in `hk`: `      strcpy $CoAgentData $CoAgentHome` inserted after the line `      RMDir "$CoAgentHome\plugin"`.
- **M3** in `hk`: `    StrCpy  $CoAgentData "$CoAgentHome\plugin"` (two spaces) inserted between the two `${EndIf}` lines that close `CoAgentStopDaemon`.
- **M4** in `hk`: `    GetFullPathName $CoAgentData "$CoAgentHome"` inserted after `NSIS_HOOK_POSTUNINSTALL`'s `!insertmacro CoAgentFolders`.
- **M5** in `hk`: `    ; reviewed \` inserted before the line `StrCmp $CoAgentGuard "0" 0 coagent_data_kept`.
- **M6** in `hk`: `    ${IfThen} 1 = 1 ${|} StrCpy $CoAgentHome "$TEMP" ${|}` inserted after `NSIS_HOOK_POSTUNINSTALL`'s `!insertmacro CoAgentFolders`.
- **M7** in `hk`: `    strcpy  $CoAgentHome "$TEMP"` (lower case, two spaces) inserted at the same place as M6.
Per run: the failing test(s) and the message (quote), or "survives"; for a pin mutant, the rule its message starts with. For M6 and M7: quote the failing message, or "survives"; which rule should catch each is in AFTER-BLIND, as is the rating of a red on another rule than a mutant's own.
**D. The unreadable-entry test's own safety.** READ: in `H2`'s `rc`, the new test restores the folder's mode before any assertion and removes its scratch folder on every path that returns (file:line each). TESTED, after M1: `find 'Q/k1T/tmp/rc' -type d -name sub` prints the left scratch folder (control), and `find 'Q/k1T/tmp/rc' -type d ! -perm -u=rwx` prints nothing; `ls -laR 'Q/k1T/tmp/rc'` stderr quoted (empty).
**B. Your blind edits** (TESTED): up to three of (b), each its own copy; red (quote) or survives, against your prediction.
**L. The lane's claims** (READ): each RAN figure in its `## ADDENDUM-2` and `## ADDENDUM-3` sections against your runs.

## 5. NO GO (CLOSED)
(B-1) a path outside the two test files changed in `H1..H2`, a merge, `H2` not a descendant of `H1`, or `ls-remote` ≠ `H2`; (B-2) P, RC, fmt or clippy red at `H2`; RC not 15 passed; the new test SKIPPED; (B-3) a lane RAN claim contradicted by your run. Else Major, Minor, Note, as AFTER-BLIND rates them.

## 6. The verdict
Line 1 exactly `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head f576d97e17c07093ec90d34a9c48d51871fc5964`. Then BLUF (three points); facts; BLIND LIST PCUG-R2 with its three times and each prediction against its run; S, T, C, M, D, B, L, each FOUND / TESTED (and NOT tested) / HOW; findings against the lane (rating, file:line, reproduction, fix); **"Findings against the coordinator's rulings"**; for the owner (two plain sentences); NOT CHECKED.

## 7. Rules
- **Bounds.** Aim 30 minutes; past 60, what is left goes under NOT CHECKED and you finish without asking. After any compaction: re-read this file, every addendum, your STATUS whole (after the blind part, AFTER-BLIND too); say so.
- **Redos.** A run lacking its `Compiling … (Q/<copy>/…)` line: redone ONCE in a fresh empty target, then `STOP Q<n>`. Each STOP once per question; continue what does not depend on it.
- **Never:** edit, commit, push or fix anything of the lane; run in `<wt>`, `/private/tmp/pcug-*` or another seat's folder; run `build.sh`, `makensis`, an installer or the app; start a model or session; install anything; touch the owner's home, `~/.claude` or Keychain; remove a file.
- Done: `VERDICT WRITTEN: <line 1> f576d97e17c07093ec90d34a9c48d51871fc5964` last in STATUS; `pgrep -fl qg-<hex>` empty; `du -sh Q` quoted.
