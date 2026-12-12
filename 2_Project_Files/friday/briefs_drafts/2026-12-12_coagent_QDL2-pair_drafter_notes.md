# QDL2 pair: drafter's notes for Friday (2026-12-12, 11:28 to about 11:45 AEDT)

The two candidates in this folder:
- `2026-12-12_coagent_QDL2-pair_brief_candidate_UNREAD-BY-FRIDAY.md` (issue as `2026-12-12_coagent_QA-DAEMON-LEFTOVERS-2_check_brief.md`)
- `2026-12-12_coagent_QDL2-pair_after-blind_candidate_UNREAD-BY-FRIDAY.md` (issue as `2026-12-12_coagent_QA-DAEMON-LEFTOVERS-2_AFTER-BLIND.md`)
Both refer to each other by the ISSUED names. Both carry `<HH:MM>` for the sent time. The brief tells the check never to open a `<bd>` file whose name holds `QDL2` (these three).

## 1. Is 58ef160f readable in R
YES. [RAN 11:28:11] `git -C R cat-file -t 58ef160ff9a6bd792f2dc1c3f664e3fcd24731c3` printed `commit`; `1d4f136d…` and `cf0e2bea…` printed `commit` too. Nothing fetched. Every figure in the pair was read from R at the full SHAs.

## 2. Commands run (read verbs only; no build, no test, no cargo)
- `wc -l -c` of the lane brief, the first check brief, its AFTER-BLIND, the AUDIT-NOTES ADDENDUM-6 [RAN].
- `git -C R cat-file -t` for H, M, H1 [RAN 11:28:11].
- `git -C R ls-remote origin refs/heads/daemon-leftovers refs/heads/main` [RAN 11:28:47]: `58ef160f…`, `1d4f136d…`.
- `git -C R log --first-parent --format='%H %P %ad' --date=iso H1..H`; `merge-base --is-ancestor` H1 H (0), M H (0), H M (1); `diff --numstat X H`; `diff --name-only M H` (14); `rev-parse` of `X^{tree}`, `H^{tree}`, `apps`, crypto, proto, cli, relay at H and M [RAN].
- `git -C R show H:<app test>` (`sed` of :1-30, :200-235); `git grep -n` for n-3 and `{"ended": false}` in it; `git grep` of `COAGENT_TEST_BIN_DIR`; `show H:apps/desktop/README.md` :100-125; `show H:Cargo.toml` (exclude line); `show H:dl_end_status.rs` :60-80; `diff -U0 X H -- crates/coagent-daemon/src` [RAN].
- `show H:rust-toolchain.toml`; `show H:scripts/env.sh | grep -i rustup…`; `ls` of `<tools>/cargo/bin` and `<tools>/rustup/toolchains/…/bin` [RAN].
- Python over `<e1>/M/x{1,7,8,9}.diff` and `git show` at H1 and H: hunk old/new side counts (first attempt parsed the `+++` path wrong and returned empty blobs; corrected once, the second run is the one used) [RAN].
- Python: red-row counts and the subset regex at H1 and H (16 / 17) [RAN]; Y-T two-line anchor count 1 (doubled 2) [RAN].
- `git grep -n` of `^fn dl` in `tests/dl_*.rs`, and of the anchor lines in `src` at H [RAN].
- `git show H:BACKLOG.md | sed -n 2546,2555p`; `wc -l` 2570 [RAN].
- `ls` of `<rev>` (filtered), of `<e1>`, `<e1>/M`, `<e1>/P`; `shasum -a 256` of `p.py`, `lib.py`, four diffs; `grep -n` of `/private/tmp` paths in `p.py` and `lib.py` [RAN].
- `ls /private/tmp | grep -c '^qdl2'` 0, control `'^qdl'` 1; `df -g`; `sysctl -n hw.ncpu vm.loadavg` [RAN 11:28].
- `ls 5_Project_History | grep -i` (STATUS_QA_DAEMON_LEFTOVERS_2.md absent; control lists the two existing) [RAN]; `head -1 <v1> | od -c` (the long dash present) [RAN].
- `tail -n 60 STATUS_DAEMON_LEFTOVERS.md | cut -c1-1800` [RAN].
Read whole with the Read tool: the lane brief (358 lines), ADDENDUM-6 (381), the first check brief (175), its AFTER-BLIND (129), the first verdict (812), the QA-KNOWN-TOOLS-2 brief (205) and AFTER-BLIND (141), AUDIT-NOTES ADDENDUM-6 (29).

## 3. Outcome table (each result, the ONE sentence of the brief that applies)
| part | result | the brief's sentence |
|---|---|---|
| (M) X-8/X-7/X-1/X-9 | killed on the expected line | RULED 2 (a) |
| (M) same | killed on another line of the same property | RULED 2 (b) |
| (M) same | red only on a fixture line, twice | RULED 2 (b2) → `STOP Q8` (added after the table showed none applied) |
| (M) same | NOT closed (green, red by crash, X-1 green once in three) | RULED 2 (c): N2 per mutant |
| (M) any | EQUIVALENT | RULED 2 (d) |
| (M) own / Y-T | survives on the lane's new branch, an input moves it | RULED 2 (e): N2 |
| (M) own / Y-T | survives on the lane's new branch, no input moves it | RULED 2 (f): Major (Q1 below) |
| (M) own | survives on older code | RULED 2 (g): Note |
| (D)/(X) | a path outside Scope, S2 prints a line, a byte outside | section 5 N1 (with (D)'s last bullet) |
| (X) | a merge byte that changes no lane byte | (X)'s last sentence: a Note against the merge-in |
| (T1) at H (= the merged tree while main = M) | fmt/clippy on a round line | (T1) grade (a): N6 |
| (T1) | fmt/clippy on main's file | (T1) grade (b): Note |
| (T1) | test red twice, lane file or crate | (T1) grade (c): N6 |
| (T1) | test red twice, only main's files | (T1) grade (d): Major for the merge-in |
| (T1) | red once, green alone | (T1) grade (e): Note |
| (T1) | list name removed / extra added | (T1) grade (f) |
| (G) merged tree when main moved | suite red not seen at H | RULED 9 last sentence: Major for the merge-in |
| (R1) | lane row not RED twice / RED on the wrong line | RULED 5 (b) / (c): N4 |
| (R1) | pre-lane row not RED twice | RULED 5 (d): N3 |
| (R1) | final clean run red | RULED 5 (e) → (T1)'s grades |
| (R2) | own test not red / another test red | RULED 5 last sentences |
| (F) | no not-RED at H / not higher / higher (and again) | RULED 6 (a) / (b) / (c) |
| (P) at H | a figure differs in kind from v1's | section 5 N2 (the (P) clause) |
| (P) under mutants | any | (P)'s sentence: evidence for (M), never graded alone |
| (A) | n-3 red at H's daemon, green at D's | RULED 9 (a): a LANDING CONDITION, not a NO GO |
| (A) | red at both | RULED 9 (b): Note |
| (A) | green at H's | RULED 9 (c) |
| (A) | the app workspace does not build offline | (A) step 3's last sentence: judged on steps 1 and 2 |
| (W) | protection wider / false / wider-untested / narrower | RULED 7 (a)-(f) |
| section 0 | main moved | RULED 4 (and section 6's second line) |
| section 0 | TP fails (either half) | section 0 TP: `STOP Q6` (result 1 was narrowed to exclude TP's fmt run after the table showed two sentences applied) |
| any run | started without `RUSTUP_TOOLCHAIN` | RULED 3: VOID, made again |
| any | disk below a floor | section 3 floors: `STOP Q-DISK` (section 4 result 5 points to the same) |
| any | a new finding not in a cell | section 5 last bullet: written at its grade |
Two fixes were made to the brief from this table (b2; result 1's TP exclusion).

## 4. The two owner questions (BACKLOG at `H`, `:2546-2555` [RAN]; not for the check)
(d) `BACKLOG.md:2546`:
> - [ ] A new pairing is accepted while an ended session exists, and end then answers both new fields (the owner's)
>   - Where: crates/coagent-daemon/src/engine.rs (invite, invite_code, cmd_end)
>   - Symptom: with an ended session kept, a new invite or invite_code is accepted (the pairing reads waiting and a line or code comes back), before lane DAEMON-LEFTOVERS and after it; end then answers {"already_ended": true, "ended": true, "pairing_ended": true}. Whether a new pairing should be refused while an ended session exists is the owner's to rule; nothing was built.
>   - Why deferred: the owner's ruling
>   - Discovered: 2026-12-12, the independent check of lane DAEMON-LEFTOVERS

(e) `BACKLOG.md:2551`:
> - [ ] After end with the other side never proven, pairing.state stays "confirming" (the owner's)
>   - Where: crates/coagent-daemon/src/engine.rs (the status pairing map)
>   - Symptom: in both roles, an end before the other side proved itself on the session channel leaves pairing.state "confirming" for the rest of the daemon's life; whether it should read "failed" is the owner's to rule; nothing was built. The installed app reads only "waiting" from this field.
>   - Why deferred: the owner's ruling
>   - Discovered: 2026-12-11, lane DAEMON-LEFTOVERS; confirmed in both roles 2026-12-12 by the independent check

Also open for the coordinator [S]: the app test n-3 against the `end` field (BACKLOG (h), `:2566`).

## 5. What I did NOT check
- The bodies of the four new tests (only their `fn` lines; the lane may have changed `<a6>`'s sketches).
- The red script's row comments at `H` (so the (R2) "named opposite" grading rests on the first check's form).
- `docs/DAEMON.md` at `H` and the three new sentences as committed.
- `<a3>`-`<a5>`; `<ls>` beyond 60 lines; `<lsw>` (not listed: the brief names it by prefix `dl6-`; the lane's is `/private/tmp/dl6-3019ce` [S]).
- Whether the app workspace (Tauri) builds `--offline` from the project's cargo cache: unknown, and it is the costliest step of cell (A).
- The merged `BACKLOG.md` figures at `X` (taken from `<a6>`, marked so).
- `cmp` of the 14-path lists (counted only).
- Whether `<e1>/P/p.py` still runs at `H` with only its paths changed.
- The first check's blind-list items beyond what its verdict copied.

## 6. Questions for Friday (each with my recommended answer)
1. **Ruling (ii) and Y-T** (the `on_tick` retry, which `<a6>` itself says no test reaches): a survivor on the lane's own branch that no input of the check can move: NO GO or Major? *Recommend Major (brief RULED 2 (f) as drafted), with a finding against the fix order; a NO GO here would block on a gap the order knowingly left and the first check graded the same shape Minor/Major.*
2. **Cell (A) is never a NO GO, but a LANDING CONDITION** (brief RULED 9 (a), [DR-PROPOSED]). *Recommend yes: the app test is `apps/**`; the landing order (or an app-lane edit landing first) carries the one-line change at `as_ipc_against_a_real_daemon.rs:226`, and the comment at `:220`.*
3. **Who makes the n-3 change, and when.** *Recommend: the coordinator's landing addendum grants one named edit of `:220` and `:226` to whichever seat lands DAEMON-LEFTOVERS, in the same merge, with the app test run against the landed binaries; else main carries a test that goes red the next time an app lane runs its integration tests.*
4. **(A) step 3 cost.** Building the Tauri workspace may be long and may fail offline. *Recommend keep it (never cut at `H`'s binaries) but let its offline failure fall back to steps 1-2, as drafted.*
5. **Ruling (iv)'s word "scratch clone".** The model forbids a clone of `<repo>`; I kept the model's `git init` scratch with archived trees, and since `H` contains `M` the merged tree is `H` (no build). *Recommend keep.*
6. **N2's cap.** Drafted "At most 4" so each of the four re-applied mutants can be its own reason (the first verdict's cap problem, [V:78]). *Recommend 4.*
7. **Time: four and a half hours** with the cut order in RULED 1. *Recommend yes; the F-F series and the red subset are each about 40 to 45 minutes on the lane's and the first check's figures.*
8. **RULED 2 (b2)** (red only on a fixture line twice → `STOP Q8`). *Recommend keep: otherwise it would fall to (c) as `red by crash` and become a NO GO on a timing effect.*
9. **(T1)'s `--list` against `H1`** needs an archive and target of `H1` (one `--no-run` build). *Recommend keep but cuttable (in RULED 1's list), using `<v1>`'s 411 + 4.*
10. **The brief fixes the F-F rule itself** (10 a side, the order of `<a6>` Closing (f), Fisher with two controls) instead of asking for it in the blind list. *Recommend yes: the rule was already ruled for the lane; a second rule invented by the check would not be comparable.*
</content>
</invoke>
<invoke name="Bash">
<parameter name="command">wc -l /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_QDL2-pair_*