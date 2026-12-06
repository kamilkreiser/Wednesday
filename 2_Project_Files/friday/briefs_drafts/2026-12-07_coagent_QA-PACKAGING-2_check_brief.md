From Friday, 2026-12-07. READ WHOLE FIRST. It holds NO answers. The drafter's readings, traps and faults in the lane's orders are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PACKAGING-2_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Friday fills** `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` = the line above `READY FOR QA PACKAGING-2` in the lane STATUS. **Fixed:** `BASE` = main `71a85fcd20933f31bb8830557518423290e6cbf9`. `packaging-2` was NOT on origin at drafting [RAN `ls-remote`]; literals were laid against the lane's local `ae0714e`: re-read each at `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`.

From Friday. Project CoAgent; no client. You are a NEW seat **QA-PACKAGING-2**, on Opus, no memory: one check of PART 1 of lane PACKAGING-2. You report in STATUS; you are answered only by a `<bd>/2026-12-07_coagent_QA-PACKAGING-2_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files`; `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<bd>` = `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts`; `Q` = `/private/tmp/qa-g2-<6 hex>` (25 bytes; none existed [RAN]). Single-quote paths. [RAN] = drafter ran it; UNRUN = never run. A failing literal: corrected ONCE, said in STATUS.

# Is PART 1 of PACKAGING-2 at `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` done as ordered, every new rule real, nothing outside its seven files changed? Nothing else.

**Read now, whole (the ORDERS):** `<bd>/2026-12-07_coagent_PACKAGING-2_brief.md` (RULED A-J), `<bd>/2026-12-07_coagent_PACKAGING-2_ADDENDUM-1_second-reader.md`, `<bd>/2026-12-07_coagent_PACKAGING-2_second-reader_findings.md`. Their words are their authors'; the code decides.

**Scope, CLOSED.** PART 1 as the lane brief defines it. (i) Every ordered item and every case-table row (T1, T2, each ADDENDUM-1 adds) has its evidence or test, or "none". (ii) Each new rule red-first. (iii) No real disk image attached by the lane's controls; you attach none. (iv) `live.coagent.desktop` in the conf; `pk_identifier_one_place` passes. (v) Only the seven owned files changed. (vi) Nothing built "for the owner". **NOT:** PART 2, WO-P2, the PC, other lanes, the Mac uninstall.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PACKAGING_2_verdict.md`; evidence `<rev>/gate_packaging_2_tests/` (both absent [RAN]); logs copied as you go; `MANIFEST.sha256` last.
2. STATUS `<proj>/5_Project_History/STATUS_QA_PACKAGING_2.md` (absent [RAN]); last line `IN PROGRESS: …`, `STOP Q<n>: …` or `VERDICT WRITTEN: <line 1>`; every 20 minutes.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`.
4. Facts by your own read verbs (`git --no-optional-locks -C '<repo>'`); one differs: `STOP Q1`. Never a seat's word for a head, a file list or a count.
   - `ls-remote origin packaging-2 main`: `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`; main = BASE (moved: say so).
   - `merge-base --is-ancestor BASE ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` exits 0; `log --merges --oneline BASE..ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` empty; `log --format='%h %p %s' BASE..ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` quoted; `diff --numstat BASE ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` quoted.
   - Lane STATUS `<proj>/5_Project_History/STATUS_PACKAGING_2.md`: last two non-empty lines `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`, `READY FOR QA PACKAGING-2`. Nothing more of it now.
   - `hdiutil info` WHOLE to evidence `hdiutil_0.txt` (0 `image-path` at drafting [RAN]). Any image listed is the owner's.

## 1. THE BLIND PART
**MAY read:** the orders; `git diff BASE ae0714ec1b16b2dc87dd3c03707b38e61030c5b1 -- apps/desktop/scripts apps/desktop/src-tauri/tauri.conf.json apps/desktop/src-tauri/windows/hooks.nsh`; any file at BASE or `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` outside `src-tauri/tests/`; lines the orders cite in `<proj>/5_Project_History/STATUS_PACKAGING.md` and `<rev>/gate_PACKAGING_R2_verdict.md`. **NOT:** the tests' diff, commit bodies, more lane STATUS, AFTER-BLIND.

Under STATUS `BLIND LIST`, file:line at `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`, with `date`:
- **(a)** The CLOSED list of ordered items (R1-R5, L-1, L-2, the verdict's W-1/W-2 words, N-a, the pin rule of STATUS_PACKAGING :1067, Items 0-6, rulings D, E, F, I, J, each ADDENDUM-1 order): what shows each done; the test you expect, or "words only".
- **(b)** Your own case tables from the scripts' diff: **L-1** (`HOME`, `CARGO_HOME`, `RUSTUP_HOME` × unset / empty / under 4 characters / long, 0 hits / long, hits) → line printed, exit; **L-2** (images before × after a failure: none; foreign under the target; outside it; the bundler's; a recorded one gone, its `/dev/diskN` reused; `hdiutil info` failing) → what is detached; **N-a** (each NSIS way to write `$CoAgentOwner` outside the guard) → counted or not.
- **(c)** T2's rows as you would run them, with each row's preconditions.
- **(d)** At most eight attacks (product broken, tests green), each with its run.
- `date` when done; next line, when you first open AFTER-BLIND.

## 2. Then read WHOLE
AFTER-BLIND (its rulings bind); the lane STATUS; `git diff BASE ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`; commit bodies. Before any run: (a)-(c) against the lane's claims, each disagreement with its lines. **Your lists are the reference.**

## 3. Where you work
Only `Q`, STATUS, verdict, evidence. **Never `cd`.**
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' packaging-2` (UNRUN); `FETCH_HEAD` = `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`. Copies: `mkdir Q/<d> && git -C Q/gho archive <sha> | tar -x -C Q/<d>`: `Q/h` (`ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`, never edited), `Q/m0` (BASE + the head's three test files), `Q/m0b` (`Q/m0` + the head's `check-bundle.sh`), `Q/k<n>` (mutants); `diff -r` of each kept.
- Links `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`; `COAGENT_TOOLS=Q/tools`, `RUSTUP_TOOLCHAIN=1.100.0` (`rustc --version` printed), `TMPDIR=Q/tools/tmp`, `HOME=Q/home`. Own EMPTY target per copy, never under `apps/desktop/`. **A run counts only if its log shows `Compiling coagent-app v0.0.1 (Q/<copy>/apps/desktop/src-tauri)`.**
- Floors before each build: 8 GiB `/private/tmp`, 2 GiB `/Volumes/Laptop-DEV` (27 and 86 free [RAN `df -h`]), else `STOP Q-DISK`; `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` at 0-2.

## 4. What to check (CLOSED; TESTED / READ; seconds per run)
**S. Scope, by program.**
- `git -C '<repo>' diff --name-only BASE...ae0714ec1b16b2dc87dd3c03707b38e61030c5b1 | /usr/bin/grep -v -E '^apps/desktop/(src-tauri/tauri\.conf\.json|scripts/(check-bundle\.sh|package-mac\.sh)|src-tauri/windows/hooks\.nsh|src-tauri/tests/pk_(identifier_one_place|scripts|nsis_hooks)\.rs)$'` prints nothing [RAN at `ae0714e`: 0; with `-c` and no `-v`: 7]. Control: over `83e5387ac1c2c98828e7aae3e4702ae4b44c3b05...BASE` it prints 66 [RAN].
- Conf: `git -C '<repo>' diff BASE ae0714ec1b16b2dc87dd3c03707b38e61030c5b1 -- apps/desktop/src-tauri/tauri.conf.json | grep -E '^[-+]' | grep -v -E '^(---|\+\+\+) '` = one `-` and one `+` line [RAN at `ae0714e`].
- `hooks.nsh`: `git -C '<repo>' diff -U0 BASE ae0714ec1b16b2dc87dd3c03707b38e61030c5b1 -- apps/desktop/src-tauri/windows/hooks.nsh | grep -E '^[-+]' | grep -v -E '^(---|\+\+\+) ' | grep -v -E '^[-+][[:space:]]*;'` empty [RAN: 0]; control over `3ad2bf4c236242c7ee18f95d8a8eee5361764ac1 e3b9346437cc26faf6d6a178715dd3661a49cae1`: 37 [RAN].
- `git -C '<repo>' grep -c -F live.coagent.desktop ae0714ec1b16b2dc87dd3c03707b38e61030c5b1 -- .` [RAN at `ae0714e`]; control: `org.example.coagent` at BASE under `apps/desktop`: 3 files [RAN].

**T. Tests.**
- `Q/h`: `cargo fmt --all --check`; `cargo clippy --all-targets --locked -- -D warnings`; `cargo test --manifest-path Q/h/apps/desktop/Cargo.toml --locked --test pk_identifier_one_place --test pk_nsis_hooks --test pk_scripts --test pk_expected_lists --test pk_bundler_pin --test pk_no_auto_merged_config --test as_web_view_rules -- --test-threads=1 --nocapture` (UNRUN); red-control lines counted by program.
- **Red-first:** `Q/m0`, then `Q/m0b`, the three tests with `--no-fail-fast`: each new rule red on its OWN assertion (panic line quoted; a compile error is not red). A rule whose subject already holds at BASE: name it; it is graded per AFTER-BLIND.
- Each row of your (a), (b): its test or "none".

**R. Runs that build nothing.**
- **T2:** each row under `env -i` with only `HOME=Q/home`, `PATH=/usr/bin:/bin`, `COAGENT_TOOLS`, `PK_B`; first print both, show the tools folder EXISTS and is EMPTY, `PK_B` exists, `env | grep -c ^COAGENT_RED` = 0. The placeholder row: a copy of `Q/h` with the conf put back (`diff -r`: that line only). Both folders still empty after.
- **L-2:** a stand-in `hdiutil` of your own on `PATH` (never the lane's harness): a foreign image under the target listed before, the bundler's added during the run, the run failing; at `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` and at BASE (control); every call logged.
- **L-1 real, no build:** `cp -R` `/private/tmp/qa-p2-853625/tf/aarch64-apple-darwin/release/bundle/macos/CoAgent.app` (present [RAN]) into `Q/l1/`; the head's `check-bundle.sh` on it with `CARGO_HOME=/private/tmp/qa-p2-853625/tools/cargo` and the other two set. Planted controls on a copy of your build's app: one per tool home, unset, short.
- **T1** Mac rows: `test -e`, `stat`, `lsof -U` on the named paths only (FOR FRIDAY 3).

**B. One build** of `Q/h`, no flag (FOR FRIDAY 1), environment as R: `plutil -extract CFBundleIdentifier raw`; check-bundle's lines; the `-NOT-FOR-INSTALL.dmg` name, size, sha256, never opened; `hdiutil info` before and after.

**K. Mutants (at most four)**, archive of `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`, ONE edit, own empty target, `diff -r`, `Compiling` quoted, red on its own assertion or "survives": K-1 N-a, a write to `$CoAgentOwner` outside the guard by an instruction the lane's control does not use; K-2 the pin block after the first build line in the real `package-mac.sh`; K-3, K-4 from your (d).

**W. Words.** Each sentence added or changed (comments, DERIVED rows, MERGE-IN, the WO-P1 report, the WO-P3 text, BACKLOG lines): true / wider / false against `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` and your runs. WO texts as documents: CHECKED BY READING or CANNOT JUDGE; every `{{…}}` they hold listed.

## 5. NO GO (CLOSED)
(P-1) an ordered item or row not done and not answered by a STOP and addendum; (P-2) a new rule neither red-first nor shown by a firing control, or K-1/K-2 survives; (P-3) the identifier wrong in the conf or your build's Info.plist, or `pk_identifier_one_place` red; (P-4) L-2 asks to detach an image of its before-list, or one outside its target; (P-5) L-1 silent on a set tool home with hits, or on an unset one; (P-6) scope: a path outside the seven, a non-comment `hooks.nsh` line, more than one conf line, a merge; (P-7) a `--for-owner` build, or a real image attached by the lane's controls; (P-8) a lane RAN claim contradicted by your run. Else Major, Minor, Note.

## 6. The verdict
Line 1 exactly `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`. Then BLUF (four points); facts; BLIND LIST, times, comparison; S, T, R, B, K, W; findings against the lane (rating, file:line, reproduction, fix; NO GO = CLOSED fix list); against the coordinator apart; for the owner (three plain sentences); NOT CHECKED (the PC, PART 2, WO-P1's reply, the image's contents, each closed set's limits).

## 7. Rules
- STOP: anything unsettled or forbidden, a literal failing after one correction: question in STATUS, `STOP Q<n>: …`; continue what does not depend on it. `Q1`, `Q2` once; `STOP Q<n> AGAIN` after an answer.
- Never: edit, commit, push, merge, fix; remove a file; run inside the lane's worktree, `/private/tmp/p2-*` or another seat's folder (R's one `cp -R` is a read); attach or mount an image; open a window, dialog or app on the owner's screen; start a model or session; install; touch the owner's home, `~/.claude`, Keychain or login items (T1's reads only if ruled); build `--for-owner`; listen beyond `127.0.0.1` or sockets under `Q`; run a PC program.
- After a compaction: re-read this file, every addendum, STATUS whole (after the blind part, AFTER-BLIND too); say so.
- Done: `VERDICT WRITTEN: <line 1>` last in STATUS; `pgrep -fl qa-g2-<hex>` empty; `hdiutil info` against `hdiutil_0.txt`; `du -sh Q`.

## RULED BY THE COORDINATOR
Ruled by Friday, 2026-12-07, after reading this brief whole. These bind you. Friday's rulings on substance are in the AFTER-BLIND file, not here.
1. The head is filled: `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1`, the line above `READY FOR QA PACKAGING-2` in the lane's STATUS and the value of `git ls-remote origin packaging-2`, both read by Friday after the lane's READY (main read `71a85fcd20933f31bb8830557518423290e6cbf9` in the same call). Line 3's "NOT on origin at drafting" is overtaken: the branch IS on origin now. Section 0 still has you check it.
2. FOR FRIDAY 1: ONE real build is allowed (section 4 B). The bundler's own hidden attach and detach of its image inside `Q` during that build is not an attach of yours. Take `hdiutil info` whole just before and just after the build. If an image whose image-path lies under your `Q` is still attached afterwards, detach THAT one image, say so in STATUS, and record it as a finding; any other image listed is the owner's and is never touched.
3. FOR FRIDAY 2: yes, the copy of the earlier check's app for L-1's real control; if it is gone at launch, write UNRUN and the planted controls stand alone.
4. FOR FRIDAY 3: allowed as reads: `test -e`, `stat` and `lsof -U` on the named paths only. You read no file's content in the owner's home.
5. FOR FRIDAY 4: yes: one build, four mutants, one copy of that app.
6. FOR FRIDAY 5: yes: `cargo fetch --locked` once per manifest is the only network use; `COAGENT_TAURI_CLI_SRC` may point read-only at the path named there.
7. FOR FRIDAY 6: ninety minutes is an aim, not a hard stop. Past 150 minutes, write what is left under NOT CHECKED and go on; do not stop to ask.
8. FOR FRIDAY 7: the AFTER-BLIND file has the name in line 1 of this brief.

## FOR FRIDAY TO RULE
(all seven ruled above)
