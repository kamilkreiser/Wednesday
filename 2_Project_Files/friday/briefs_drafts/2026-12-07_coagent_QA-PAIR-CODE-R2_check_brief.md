From Friday, 2026-12-07. READ WHOLE FIRST. It holds NO answers. The drafter's readings, expected traps and findings on the fix order are in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-07_coagent_QA-PAIR-CODE-R2_AFTER-BLIND.md`, opened only after your blind list is in STATUS.

**Friday fills** `7b9f603699dde7a70a047a9653063ad2fb640354` = head of `pair-code` after ADDENDUM-4 (the line above `READY FOR QA PAIR-CODE R2` in the lane's STATUS). **Fixed:** `H0` = `c5aba93db422445af036387e7ad9a30c516a6482` (judged BROKEN); `BASE` = `33b6c12a6f381f27a660978216197a40717cb49d`.

From Friday. Project CoAgent; no client. You are a NEW seat **QA-PAIR-CODE-R2**, on Opus, no memory: ONE SHORT check of one fix. You report in STATUS; you are answered only by a `briefs_drafts/2026-12-07_coagent_QA-PAIR-CODE-R2_ADDENDUM*` file named in your pane.

**Names.** `<proj>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent`; `<repo>` = `<proj>/2_Project_Files`; `<rev>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review`; `<ev8>` = `<rev>/gate_pair_code_opus_trust_read` (read/copy only); `Q` = `/private/tmp/qa-r2-<6 hex>`. Quote paths. [RAN]/[READ] = drafter at `H0`; UNRUN = never run so. A failing literal: corrected ONCE, said.

# Is "at most one guess per machine per code" true at `7b9f603699dde7a70a047a9653063ad2fb640354`? Nothing else.

**Read now:** the order `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-06_coagent_PAIR-CODE_ADDENDUM-4_trust-read-findings.md` whole; from `<rev>/gate_PAIR_CODE_OPUS_TRUST_READ_verdict.md` the BLUF, A-26 (`:68`, `:192`, step by step `:201`), probes P-5, P-8 (`:222`, `:225`).

**Scope, CLOSED.** (i) Item 1: a code whose PAKE ran and failed is refused for its life, nothing sent on the network; every case-table row (restart row built, or the lane's `STOP Q10` and Friday's answer); what is kept cannot give back the words. (ii) Item 2: the tests are real. (iii) Item 3: the promise is TRUE at `7b9f603699dde7a70a047a9653063ad2fb640354`; every sentence the round changed is true. (iv) Only owned files changed `H0..7b9f603699dde7a70a047a9653063ad2fb640354`; no wire message changed. **NOT:** M-1, M-2, M-3, Minors, Notes (record only whether named); the rest of the lane.

## 0. First acts
1. Verdict FIRST, one line `IN PROGRESS`: `<rev>/gate_PAIR_CODE_R2_verdict.md`; evidence `<rev>/gate_pair_code_r2_tests/` (both absent [RAN]), logs copied as you go, `MANIFEST.sha256` last.
2. STATUS `<proj>/5_Project_History/STATUS_QA_PAIR_CODE_R2.md`; last line `IN PROGRESS: …`, `STOP Q<n>`, or `VERDICT WRITTEN: <line 1>`; every 20 minutes.
3. 6 hex: `python3 -B -c 'import secrets; print(secrets.token_hex(3))'`.
4. Facts (`git --no-optional-locks -C '<repo>'`); one differs: `STOP Q1`. `ls-remote origin pair-code` = `rev-parse pair-code` = `7b9f603699dde7a70a047a9653063ad2fb640354`; `merge-base --is-ancestor H0 7b9f603699dde7a70a047a9653063ad2fb640354` exits 0; `log --merges --oneline BASE..7b9f603699dde7a70a047a9653063ad2fb640354` empty; the lane STATUS `<proj>/5_Project_History/STATUS_PAIR_CODE.md`'s last two non-empty lines `7b9f603699dde7a70a047a9653063ad2fb640354` and `READY FOR QA PAIR-CODE R2` (nothing more of it now); `diff --numstat H0 7b9f603699dde7a70a047a9653063ad2fb640354` quoted.

## 1. THE BLIND PART
**MAY read:** `git diff H0 7b9f603699dde7a70a047a9653063ad2fb640354 -- crates/coagent-daemon/src`; any `crates/` file at either sha (zsh: write `"${H0}:path"` [RAN]); the order, the verdict parts above. **NOT:** test, `docs/`, `BACKLOG.md` diffs; commit messages; more of the lane STATUS; the AFTER-BLIND file; `…ADDENDUM-4_second-reader_findings.md`.

Under STATUS heading `BLIND LIST R2`, file:line at `7b9f603699dde7a70a047a9653063ad2fb640354`:
- **(a)** What value the refusal is keyed on, formed where, and which typed inputs map to it. What is kept (memory/disk, bytes, place), when dropped; whether a holder free to try every possible code gets the words back, at what cost.
- **(b)** `join_code` from entry to its first network act: each refusal in order, where the new one sits, anything sent before it.
- **(c)** Every way a code pairing on the joining machine ends (each caller; daemon stop included): can a peer's pake message have arrived; is the code then recorded dead.
- **(d)** Case table: the order's five rows plus each row (a)-(c) shows missing (at most six), HEAD's result by line.
- **(e)** At most eight attacks for a second guess at one code past the fix, each with the run that would show it.
- `date` when done; next line, when you first open AFTER-BLIND.

## 2. Then read WHOLE
AFTER-BLIND (its rulings bind); lane STATUS from `## ADDENDUM-4`; `git diff H0 7b9f603699dde7a70a047a9653063ad2fb640354`; commit messages. Before any run: (a)-(d) against the lane's claims, each disagreement with its lines. **Your lists are the reference.**

## 3. Where you work
Only `Q`, your STATUS, the verdict and evidence. **Never `cd`** (`git -C`, `--manifest-path`, absolute paths).
- `git init Q/gho`; `git -C Q/gho fetch '<repo>' pair-code`; `FETCH_HEAD` = `7b9f603699dde7a70a047a9653063ad2fb640354` (UNRUN). `git -C Q/gho archive <sha> | tar -x -C Q/<d>`: `Q/h` (`7b9f603699dde7a70a047a9653063ad2fb640354`, never edited), `Q/h0` (`H0` + `7b9f603699dde7a70a047a9653063ad2fb640354`'s test files), `Q/hp` (`7b9f603699dde7a70a047a9653063ad2fb640354` + your probe file), `Q/m<n>`; `diff -r` each against `Q/h`, kept.
- Links `Q/tools/cargo/bin` → `<proj>/tools/cargo/bin`, `Q/tools/rustup` → `<proj>/tools/rustup`; `COAGENT_TOOLS=Q/tools`, `TMPDIR=Q/tools/tmp`; `cargo fetch --locked` once (only network use). Own EMPTY target per tree; `cargo build --workspace --bins --locked` before daemon tests. **A run counts only if its log shows `Compiling coagent-daemon v… (Q/<tree>/crates/coagent-daemon)`.**
- Socket `$COAGENT_TOOLS/tmp/m1-daemon/<8 hex>/a/ipc/daemon.sock`: 72 bytes [RAN], limit 103.
- Before builds: 8 GiB free on `/private/tmp`, 2 GiB on `/Volumes/Laptop-DEV`, else `STOP Q-DISK`; `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` at 0-2.

## 4. What to check (CLOSED; FOUND / TESTED / HOW; seconds)
**S. Scope.** `git -C '<repo>' diff --name-only H0 7b9f603699dde7a70a047a9653063ad2fb640354 | grep -v -E '^crates/coagent-daemon/src/(ipc|engine|link|invite)\.rs$|^crates/coagent-daemon/tests/(pc_code|pc_code_win|ds_service)\.rs$|^crates/coagent-daemon/build\.rs$|^scripts/red-controls-daemon\.sh$|^crates/coagent-relay/src/(client|tls)\.rs$|^crates/coagent-relay/tests/learn_pin\.rs$|^crates/coagent-relay/red-controls/run\.py$|^crates/coagent-relay/README\.md$|^docs/DAEMON\.md$|^BACKLOG\.md$'` empty [RAN `BASE..H0`: 0; control `746f8d54e06c4679546dbab228e044fe002b5e34..BASE`: 31]. `git -C '<repo>' diff --quiet H0 7b9f603699dde7a70a047a9653063ad2fb640354 -- crates/coagent-proto crates/coagent-crypto crates/coagent-relay/src/frame.rs crates/coagent-daemon/src/wire.rs` exits 0 [RAN `BASE` vs `H0`: 0; control `c6e7c729f6e227176a20d540cafa8d0edd6fb640^` vs `H0`: 1]; `link.rs` hunks READ. `ds_service.rs` unchanged; `BACKLOG.md` at `H0` a byte prefix; no `#[test]` gone (`--list`, by program).

**T. Tests.** `Q/h`: `cargo test --locked -p coagent-daemon --test pc_code -- --test-threads=1 --nocapture` green, counts quoted. `Q/h0`: each NEW test red on its own assertion (compile error ≠ red). Per row of (d): its test or "none". The "nothing sent" count: where taken; must-fire control (M-1).

**P. The promise (the heart).** Copy `<ev8>/or_probes.rs` into `Q/hp/crates/coagent-daemon/tests/` (sha256 first; each change in STATUS first). Adapt `p8_…` (`:600-640` [RAN]) only: count TCP accepts at the impostor; no `wait_connected` after a join you expect refused. **P8a** same code twice at one impostor, then the Mac's relay; **P8b** a second impostor address; **P8c** your (d) rows needing a double (at most three); `p5_nameplate_squat_and_one_guess` once, unchanged. Then: **how many guesses one code admits, and where**, each from a run (an impostor's `got PakeMsg` = one guess offered).

**M. Mutants (≤3)**, own copy and empty target, one edit, `Compiling` line quoted, red on its own assertion or "survives": M-1 refusal skipped; M-2 not recorded dead on an end from (c) the lane's tests do not drive; M-3 the key made so two inputs of one code (your (a)) differ.

**W. Words.** Each sentence added or changed (docs, BACKLOG, comments, replies, logs), old/new, true/wider/false; `grep -n -i -w -E 'each|every|all|only|never|always|once|one'` over added lines (control: a planted line).

## 5. NO GO (CLOSED)
(R2-1) a row not as ordered (added rows the order's words cover count); (R2-2) anything sent on the refused row; (R2-3) what is kept gives back the words; (R2-4) a new test not red at `H0`, a "runs" row failing, a count that cannot fire; (R2-5) over one guess per machine per code in a P run; (R2-6) a false sentence of this round; (R2-7) scope or wire. Else rated.

## 6. The verdict
Line 1 exactly `GO`, `GO WITH NOTES` or `NO GO`; line 2 `head 7b9f603699dde7a70a047a9653063ad2fb640354`. Then BLUF (four points); facts; BLIND LIST R2, times, comparison; S, T, P, M, W; findings against the lane (rating, file:line, reproduction, fix; NO GO = CLOSED fix list); against the coordinator apart; for the owner (three plain sentences); NOT CHECKED (the PC, the home network, the backlog).

## 7. Rules
- STOP: anything unsettled or forbidden, a literal failing after one correction: question in STATUS, `STOP Q<n>`; continue what does not depend on it. `Q1`, `Q2` once; `STOP Q<n> AGAIN` after an answer.
- Never: edit, commit, push, merge, fix; remove a file (`Run::finish` excepted, FOR FRIDAY 3); run in the lane's worktree, `<ev8>` or another seat's folder; start a model or session; install; listen beyond `127.0.0.1` or sockets under `Q`; touch the owner's home or `~/.claude`; run a PC program.
- After a compaction: re-read this file, addenda, STATUS (after the blind part, AFTER-BLIND too); say so.
- Done: `VERDICT WRITTEN: <line 1>` last in STATUS; nothing of yours running (`pgrep -fl qa-r2-<hex>`, `pgrep -fl coagentd`); `du -sh Q`.

## RULED BY THE COORDINATOR
Ruled by Friday, 2026-12-07, after reading this brief whole. These bind you. Friday's rulings on substance are in the AFTER-BLIND file, not here.
1. FOR FRIDAY 1: no widening. The lane may change NOTHING in `crates/coagent-crypto` or `crates/coagent-proto` (Friday withdrew that part of the order by name, ADDENDUM-6, and ADDENDUM-7 tells the lane to take its uncommitted comment edits out). Section 4 S stands as written: any change there is (R2-7).
2. FOR FRIDAY 2: the lane's `STOP Q10` was answered (`…/briefs_drafts/2026-12-06_coagent_PAIR-CODE_ADDENDUM-5_Q10-answer.md`; you may read it now, it holds no code readings). The restart row is graded as that answer says; the detail is in AFTER-BLIND.
3. FOR FRIDAY 3: `Run::finish` may remove its own run folder under `Q`. Nothing else is removed.
4. FOR FRIDAY 4: the verdict's line 1 is the bare word, the head on line 2, as section 6 says.
5. FOR FRIDAY 5: `cargo fetch --locked` once is allowed and is the only network use.
6. FOR FRIDAY 6: the AFTER-BLIND file has the name in line 1 of this brief.
7. Time: ninety minutes is an aim, not a hard stop. Past 150 minutes, write what is left under NOT CHECKED in STATUS and go on; do not stop to ask.
8. The head: `7b9f603699dde7a70a047a9653063ad2fb640354`, filled by program into every place of this brief and of the AFTER-BLIND file on 2026-12-07 from the line above the lane's `READY FOR QA PAIR-CODE R2`; `git ls-remote origin pair-code` from Friday's seat printed the same sha. Main is `f3900ec28af9ea481ef8123a842ca453dc4878d8` by the same listing; the lane has NOT merged main in (its MERGE-IN NOTE R2 says so): judge the head as it is.

## FOR FRIDAY TO RULE
(all six ruled above)
