# Second reader: PAIR-CODE ADDENDUM-8 (main-f3900ec), 2026-12-07
Read against: lane brief, ADDENDA 4-7, R2 verdict, STATUS from `## ADDENDUM-4` to end (373 lines; last line `IN PROGRESS: ADDENDUM-8 item 1`), code at 7b9f603 and f3900ec by read verbs. Nothing changed but this file.

## Findings

1. **The merge overrides a standing rule without naming it.** Order: "Your brief and ADDENDA 1 to 7 still bind" and ruling 5 "merge `origin/main` … INTO `pair-code`". Brief §3 (line 116): "if `origin/main` moves, do not merge it in"; ADDENDUM-4 LIMITS: "Do not merge main in this round". [verified by read] A seat that reads "still bind" literally meets two contradicting orders. Correction: one line in ruling 5: "This withdraws, for this round only, brief §3's 'do not merge it in' and ADDENDUM-4's 'Do not merge main'."

2. **The brief's own scope invariant fails after the merge, and the order does not re-base it.** Brief §5 (line 154): `git diff --name-only 33b6c12...HEAD` ⊆ owned paths; §4 (line 123) forbids "every `Cargo.toml`" and `apps/**`; root `Cargo.toml` is a protected value † (line 139). `git diff --stat 7b9f603...f3900ec` [ran]: 100 files, all `apps/desktop/**` plus `BACKLOG.md` and root `Cargo.toml` (`exclude = ["spikes", "apps/desktop"]`). After the merge, `33b6c12...HEAD` holds all 100, and the protected `Cargo.toml` hash changes. Ruling 7 only asks for `7b9f603..<new head>`. Correction: "The §5 invariant is now `f3900ec...HEAD` ⊆ owned paths (same list as R2); protected values are taken at f3900ec; `Cargo.toml` and `apps/**` differ from 33b6c12 by the merge alone."

3. **Ruling 7's closed list leaves out a file ruling 8 orders the seat to write.** Ruling 7: "Scope of the whole round, a closed list: `pc_code.rs`, `docs/DAEMON.md`, `BACKLOG.md`, and what the merge brings." Ruling 8 appends to `1_Project_Definition/CLARIFICATIONS.md`. That file is OUTSIDE the git repo (`git rev-parse --show-toplevel` in `coagent/1_Project_Definition`: "not a git repository" [ran]; `ls-tree` at f3900ec: 0 CLARIFICATIONS names). The brief allows it: point 13 was ruled, which adds it append-only (brief lines 197, 212). So the writing is allowed, but the closed list says no. The seat has ALREADY appended it as **C-42** (file mtime 12:30, heading `## C-42 — 2026-12-07 10:18`) [read]. Correction: ruling 7 reads "…in the repo; outside it only STATUS and the CLARIFICATIONS.md append (ruling 8)". Ruling 8 is done: tell the seat only to name C-42 in STATUS.

4. **The BACKLOG check in ruling 5 does not prove the lane's own appends survive.** Order: "show that main's BACKLOG is a byte prefix of the result up to its own length". Sizes [ran]: base 382,587; main 388,523; lane 396,066; base is a prefix of both. A main-prefix check passes even if the lane's 13,479 appended bytes are cut or changed in the conflict fix. R2 also checked "BACKLOG at H0 a byte prefix of head". That check stops holding after the merge, and the order does not say what replaces it. Correction: also `cmp` the result's bytes after main's length against `tail -c +382588` of the lane's pre-merge BACKLOG (with ruling 4's appends): identical, by program.

5. **N-2 is fixed in one of the three places that hold it.** Order: ruling 3 "Words, in `docs/DAEMON.md` only"; ruling 4 BACKLOG gets N-1 and N-5 only. Verdict W (line 51): "A code that fails is dead" stands in "DAEMON.md §4, the BACKLOG correction, the lane's screen words". STATUS MERGE-IN NOTE R2 (line 353) gives the app lane "if linking fails, it is dead". [read] The app lane will copy the wider words. Correction: add to ruling 4 one appended BACKLOG line that corrects the screen words to N-2's sense, and have the MERGE-IN NOTE R2 (STATUS, not committed) restate them.

6. **N-4's wording is wider than the verdict.** Order: "after a link and `end`, the spent code can run once more at another address and is then dead". Verdict N-4 (line 58): "typed at an impostor runs once … and is then dead". Code: the mark is set only when a `pake.msg` arrives (`engine.rs:2572-2577` at 7b9f603) [read]. At an address where nothing listens, or at the Mac's relay ("code refused by the relay", STATUS line 246), the code is not marked and can run again. Correction: "…can run once more where a peer answers it with a pake message, and is then dead; anywhere else it guessed nothing."

7. **Ruling 5 names a moving ref.** Order: "merge `origin/main` = `f3900ec…`". If main moves again before the merge, the order does not say what to do. Correction: "merge the commit f3900ec by sha. If `git ls-remote origin main` is not f3900ec, merge f3900ec anyway and write the new sha in STATUS; do not merge the newer one."

## Checked and sound
- Ruling 1 can be built without a product change [read pc_code.rs]. (a): the impostor and `Forwarded` counters exist; the guess fails through the existing `pc_dead_code_refused_after_a_failed_guess` shape; under M-3 a `0`/`000` spelling reaches the network and fails `refused(…DEAD)`. (b): the `Impostor` has `mute_after_pake` but no leave mode. The mode is a few lines in `pc_code.rs` (send `Message::Close` on its `tx` after the pake). The PC then hits the `PeerLeft | Down(_) if waiting` arm (`engine.rs:2539`), which is exactly M-2's site. STOP Q14 is a fallback that should not be needed.
- Main touches neither `engine.rs`, `docs/DAEMON.md` nor `pc_code.rs`. In ruling 7's list it touches `BACKLOG.md` only (plus root `Cargo.toml`, the merge's own). Same as STATUS line 354.
- STOP Q14 and Q15 are free (`grep -w` over every PAIR-CODE addendum and STATUS: only ADDENDUM-8). Q11 and Q13 are taken; Q9 was never used.
- Ruling 6: every named command is in STATUS "R2 checks so far" (suite, `pc_code`, fmt, clippy, `RED_ONLY` 4 names / 6 rows, xwin). Skipping the differential holds: main changes no `crates/` file, and `apps/desktop` is excluded from the workspace.
- The verdict is stated right: F-1 (M-3 at `:1983`, M-2 at `:2539`), N-1, N-3 and N-5 (mis-wordings under 5 and 6).
- Ruling 2 against ruling 1: no clash (see the first point). Ruling 5 vs 7: consistent apart from finding 2. The stop line and the never-push-main rule agree with the brief.

## NOT READ
- The lane brief beyond lines 1-7 and 105-217. Its Items 1-3 and RULINGS 1-9 text was read only by grep.
- ADDENDA 1-3; STATUS above line 227; `gate_pair_code_r2_tests/` probes.
- `ShortCode::parse` (leading-zero digit limit), taken from the verdict's P8c1 run.
- Whether `Message::Close` from the double yields `Down` or `PeerLeft` (both arms are the same).
- main's BACKLOG append text.
