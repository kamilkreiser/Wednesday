# Second reader: PACKAGING-2C ADDENDUM-2 (merge main 83fffc3) against the brief, ADDENDUM-1 and STATUS

Read whole: the order (22 lines), the brief (133 lines), ADDENDUM-1 (41 lines), STATUS_PACKAGING_2C.md lines 220-299 (of 299) plus a grep of the whole file for command forms. Git read verbs only, `--no-optional-locks`, on `<repo>` and the worktree. No cargo run.

## BLOCKERS

**X1. Order line 8 says "Everything else in your brief and ADDENDUM-1 stands", and three brief lines it does not name are then contradicted by the order's own steps.** [READ]
- Brief :99-101 (Final: "The suite's `Compiling coagent-app` line … `SUITE fail=0`", "The byte scan") vs order step 4 ("Do NOT repeat the suite or the byte scan").
- Brief :104 ("End: the head SHA alone on a line, then `READY FOR QA PACKAGING-2C`") vs order step 6 (last line `READY FOR MERGE CHECK PACKAGING-2C`).
- Brief :24-26 (CLOSED LIST, "Any other file: `STOP Q<n>`") vs the merge, which puts 16 other files into the branch's history. Order line 8's "You edit no file … except your STATUS" answers it in substance but does not name :24-26.
- ADDENDUM-1 :3 tells the seat "An item here that cannot be met with a ruling of the brief: `STOP Q<n>`, do not choose." A literal seat that sees line 8 keep :99-104 in force and steps 4 and 6 drop them may STOP, or may run the suite.
- Fix: replace order line 8 with F1's text.

## FIXES

**F1 (for X1), replace order line 8 with:** [REASONED]
"- Your brief's Final list (brief lines 99-101: the suite and the byte scan) and its end line (brief line 104, `READY FOR QA PACKAGING-2C`) are SUPERSEDED for this round by steps 4 and 6 below.
- Your brief's CLOSED LIST (brief lines 24-26) governs the files YOU change; the 16 files the merge brings are not yours and do not trigger its STOP. You edit no file in this order except your STATUS.
Everything else in your brief and ADDENDUM-1 stands."

**F2. `<wt>` is used but never defined, in the order (steps 1, 3, 5) and in the brief (:74, :85).** The brief gives the path only inside the `worktree add` line (:22); STATUS used `<wt>` without defining it either. [READ] Add after order line 1:
"`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/packaging-2c'` (single-quoted). `<B>` = `/private/tmp/p3-3f8e59`, your folder from the last round."

**F3. Step 4: neither command can be formed from the brief as the order asks ("`cargo fmt --check` as your brief runs it").** [READ + RAN]
- The brief names fmt only inside the suite (:77, "fmt `--check`"). STATUS reports "fmt 0" for the dev runs (:27, :88) without the command. The only written form is `suite-nolic.sh:16`: `cargo fmt --manifest-path "$M" --all --check` with `M="$root/apps/desktop/Cargo.toml"` [RAN `cat -n /private/tmp/p2-b22025/tools/suite-nolic.sh`].
- The test line exists (ADDENDUM-1 B7), but its target `<B>/dev2c` is not empty: 1.1 GiB [RAN `du -sh`]. That clashes with "an own empty target" in step 4 and brief :68.
- Step 4 says "If you cannot form the two commands … skip them: no STOP". So a careful seat may skip fmt altogether.
- Replace order step 4's command sentence with:
"4. Runs. First `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` and `df -g /private/tmp /Volumes/Laptop-DEV` (floors 8 and 2 GiB; below a floor `STOP Q<n>`; delete nothing). Then exactly:
`. '<wt>/scripts/env.sh' && RUSTUP_TOOLCHAIN=1.100.0 cargo fmt --manifest-path '<wt>/apps/desktop/Cargo.toml' --all --check`
`. '<wt>/scripts/env.sh' && RUSTUP_TOOLCHAIN=1.100.0 CARGO_TARGET_DIR='<B>/m2c' cargo test --locked --manifest-path '<wt>/apps/desktop/Cargo.toml' --test pk_scripts -- --nocapture`
(`<B>/m2c` is new and empty.) Quote `rustc --version` once, each exit code, and the count of `red control … fired` lines from pk_scripts: it must equal your last round's count. `--all` also checks the app's path dependencies (coagent-daemon and the crates it depends on), so fmt now reads merged files. If fmt fails only on a file among the 16: `STOP Q<n>`, change nothing."

**F4. Step 2 gives no command; give one.** [REASONED + RAN]
- The commit is already in the shared object store, so no fetch is needed: `git cat-file -t 83fffc36…` → `commit`; `rev-parse refs/remotes/origin/main` → `83fffc36de04264073531d50a4038e96273e52fe` [RAN]. The order does not say so. The brief allows no fetch, and a seat might think one is needed.
- Add to step 2: "Exactly `git -C '<wt>' merge --no-ff --no-edit 83fffc36de04264073531d50a4038e96273e52fe`. The commit is already present locally (`git -C '<wt>' cat-file -t 83fffc36de04264073531d50a4038e96273e52fe` prints `commit`; quote it). No fetch."

**F5. Step 1, "If `packaging-2c` is not `554bc49…`", does not say whether it means the local or the remote branch.** [READ] Replace with:
"If origin's `packaging-2c` (from that `ls-remote`) or `git -C '<wt>' rev-parse HEAD` is not `554bc49eabc366c6c7ea38e36dc463f97101fff4`, or `git --no-optional-locks -C '<wt>' status --porcelain` prints anything: `STOP Q<n>`."
At my read, local HEAD = `554bc49eabc366c6c7ea38e36dc463f97101fff4` and porcelain printed 0 lines [RAN]. STATUS :282-286 records origin's `packaging-2c` = 554bc49 [READ].

## NOTES

- N1 [RAN]: Disk. `/private/tmp` showed **13 GiB** free at my read. STATUS recorded 59-62 GiB earlier today. The floor is 8, and a fresh target for the app build plus its dependencies took 1.1 GiB last round. It still clears the floor, but by less than before: the floor check before the run matters.
- N2 [READ]: The brief's moved-BASE rule (:21, ruling 11) could make the seat run the Q1 diff because main moved. It is harmless: `git diff --name-only f7a9381 83fffc3 -- apps/desktop/scripts/package-mac.sh apps/desktop/src-tauri/tests/pk_scripts.rs | wc -l` → `0` [RAN]. Optionally say in the order that it is not needed.
- N3 [RAN/REASONED]: The merge changes what the pk_scripts test COMPILES, but not what it READS. The app depends on `coagent-daemon` by path (`apps/desktop/src-tauri/Cargo.toml:27` at 83fffc3) [RAN `git show`]. So the test build compiles the merged `engine.rs`, `invite.rs`, `ipc.rs`, `link.rs` and `build.rs`. The `build.rs` diff only adds three names to `DN_RED`, which only act when `COAGENT_RED_*` variables are set [RAN `git diff … build.rs`]. pk_scripts reads only `apps/desktop/scripts/{MAC,STAGE,WIN,CHECK}` (`pk_scripts.rs:70-80` at 554bc49) [RAN]. No one of the 16 is under `apps/` (`git diff --name-only f7a9381 83fffc3 -- apps/` printed nothing) [RAN]. If the daemon at 83fffc3 does not compile under the app's lock, the test fails on compile, not on a rule. The order's "the code wins" line covers that.
- N4 [RAN]: The rename check shows 3 A and 13 M, no renames (`diff -M --name-status`). So the `--name-only` list cannot hide an old name.
- N5 [READ]: The last heavy_runs at STATUS :26 showed a `scripts/red-controls-daemon.sh` job. That script is one of the 16, and that is not a conflict: it was another lane's run.
- N6 [REASONED]: The merge commit's default message ("Merge commit '83fffc3…' into packaging-2c") carries no path or identity text. The byte scan is superseded anyway.

## CHECKED AND FOUND RIGHT

- [RAN] `git diff --name-only f7a9381 83fffc3` printed 16 paths. They are identical, name for name and in the same order, to order step 2's list: BACKLOG.md; daemon build.rs, src/{engine,invite,ipc,link}.rs, tests/{ds_service,pc_code,pc_code_win}.rs; relay README.md, red-controls/run.py, src/{client,tls}.rs, tests/learn_pin.rs; docs/DAEMON.md; scripts/red-controls-daemon.sh.
- [RAN] `git diff --name-only f7a9381...554bc49` → `apps/desktop/src-tauri/tests/pk_scripts.rs` only. It is not among the 16. So the order's "NO conflict is expected" holds at the level of whole files.
- [RAN] `merge-base 83fffc3 554bc49` = `f7a9381…`; f7a9381 is an ancestor of both (rc 0); 554bc49 is not an ancestor of 83fffc3 (rc 1). So the order's line 3 is right: the branch cannot land by fast-forward.
- [REASONED] **Step 3's proof is right.** The merge-base is f7a9381. 554bc49 changes only `ps`; 83fffc3 changes only the 16, and the two sets do not overlap. So the merged tree is 83fffc3's tree with `ps` from 554bc49, and `diff --name-only 554bc49 HEAD` prints exactly the 16 (16 lines). `ps` is absent from that output, which proves `ps` is byte-identical to 554bc49, as step 4 says.
- [REASONED + RAN sim] **S1 with the new base prints nothing after the merge.** HEAD contains 83fffc3, so the merge-base for `83fffc3...HEAD` is 83fffc3 itself. The list is 83fffc3→HEAD = `ps` alone, and the `grep -v -x -F` line on `ps` alone exits 1 with no output [RAN printf sim].
- [REASONED + RAN] **S2 prints nothing.** It runs over the same one-line list, and brief :94 says `ps` alone gives nothing. The guard pattern also matches none of the 16: grep over them exited 1 with no output, and the control (the 16 plus `crates/coagent-daemon/src/main.rs`) printed that one line, rc 0 [RAN]. For a three-dot diff from 83fffc3 this does not matter: the 16 are on the base side, so they never reach the list. It would matter only with the old base, `f7a9381...HEAD`, which would list all 17 paths. S1 would then print the 16, but S2 would still print nothing.
- [RAN] Cargo.lock: `git diff --quiet f7a9381 83fffc3 -- Cargo.lock apps/desktop/Cargo.lock` → exit **0** (unchanged). Control `-- crates/coagent-daemon/src/engine.rs` → exit **1**. `-- '*Cargo.toml'` → exit 0. No new crate and no lock change, so `--locked` holds. The test needs no fresh `cargo fetch`, provided the registry cache under env.sh's CARGO_HOME is intact (last round's runs filled it). The brief :80 allows crates.io in any case.
- [READ] The stop line `READY FOR MERGE CHECK PACKAGING-2C` appears nowhere in the brief or ADDENDUM-1 and is distinct from `READY FOR QA` and `IN PROGRESS: …`. Its only clash is brief :104, which is X1/F1.
- [READ] Order line 6 supersedes brief :23 by name and correctly ("and no merge" only; "Never main" stands). Line 7 supersedes the S1 base by name.
- [READ] The wake rule (order :20-22) agrees with brief ruling 12 (a short pointer in the pane). "Do NOT merge on your own" agrees with brief :23 binding again.
- [READ] Step 5's push is a fast-forward of `packaging-2c`, because the merge commit's first parent is 554bc49. That is consistent with brief :23.

## NOT CHECKED

- Whether 83fffc3's daemon and relay files pass `cargo fmt --all --check` through the app manifest, and whether they compile in the app's workspace. No cargo was allowed.
- Whether rustfmt picks up a root `rustfmt.toml` for path dependencies outside the app workspace.
- The gate verdict file `gate_PACKAGING_2C_verdict.md` named on order line 3 (not opened).
- The remote state at send time. I did not run `ls-remote`, so main may have moved since Friday's read.
- STATUS lines 1-219 beyond the grep.
