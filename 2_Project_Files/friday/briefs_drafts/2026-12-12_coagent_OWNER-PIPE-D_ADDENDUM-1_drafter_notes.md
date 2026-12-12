Drafter notes, OWNER-PIPE-D ADDENDUM-1 (base 1d4f136), 2026-12-12 about 11:05 AEDT. R = the coagent `2_Project_Files` repository; O = d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c; N = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac.

## Base named by the brief
The brief names `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` as its base (line 3, line 7). Same as Friday's OLD. No discrepancy.

## Commands run (read verbs only, all `git -C R`)
1. `diff --stat=200 O N` (59 files, 9482+/150-, as Friday read).
2. `log --oneline --name-only O..N` (the 32 commits and their files).
3. `diff O N -- <the brief's twelve Item-0 paths> | wc -c` = 0; control `diff O N -- docs/CRYPTO-GLUE.md | wc -c` = 4004.
4. `show N:<path> | shasum -a 256` for the 24 protected files of brief section 4: all 24 equal the brief's figures.
5. `diff O N -- BACKLOG.md | grep '^@@'`: one hunk `@@ -2265,3 +2265,182 @@`; `--numstat`: 179 added, 0 removed.
6. `show O:BACKLOG.md | wc -lc` = 2267 / 426922; `show N:BACKLOG.md | wc -lc` = 2446 / 462494; `show N:BACKLOG.md | head -n 2267 | shasum` = `86ac4394…54ec3` = O's whole-file sha (prefix holds); N's whole file `ca7ddf72e0ff6371debd09a5e8a2f75be32608b20d5d209011c6a418ea2a9be6`; last byte `\n`.
7. `show N:BACKLOG.md | sed -n '2242,2256p'`: the SERVICES pid entry at :2242 and the "stops answering" entry at :2252, as the brief cites.
8. `show N:BACKLOG.md | sed -n '2268,2446p' | grep -n '^- \['`: titles of the appended entries (WIZARD 1, LINK-UI 19, PAIR-HARDEN 1, RELAY-NOTES 14, the `rand_core` warning 1). None names the daemon crate, the owner channel or the socket identity (read by eye over the 37 titles; not a pattern count).
9. Per path `diff --name-only O N -- <p> | wc -l`: 0 for `crates/coagent-daemon`, `crates/coagent-ipc`, `crates/coagent-hook`, `crates/coagent-mcp`, `crates/coagent-policy`, `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`, `docs/DAEMON.md`, `docs/M0-OUTCOMES.md`, `scripts/red-controls-daemon.sh`, `scripts/check.sh`, `scripts/windows`, `preview`, `spikes`, `apps/desktop/src-tauri/src/service`, `CLARIFICATIONS.md`; controls 1 for `BACKLOG.md` and `docs/CRYPTO-GLUE.md`.
10. `ls-tree -r --name-only N -- crates/coagent-daemon | grep -i -E 'owner|/op_|op_support'`: nothing; control `grep -c '/dn_'` = 8.
11. `merge-base --is-ancestor O N`: rc 0. `rev-list --count O..N`: 32.
12. `log --first-parent --format='%h %p %s' O..N` and `O..00afbf1` (how the lanes came in: main fast-forwarded to the RELAY-NOTES lane, which merged main 00afbf1; 00afbf1's line holds WIZARD, LINK-UI and, through 14a0cd6, PAIR-HARDEN `fc59c31`).
13. `show N:<p> | wc -l` for `main.rs` 391, `lib.rs` 45, `build.rs` 457, red script 358, `docs/DAEMON.md` 1226, `docs/M0-OUTCOMES.md` 460.
14. `show N:crates/coagent-daemon/build.rs | grep -o -E 'COAGENT_RED_[A-Z0-9_]+' | sort -u`: the eight of the brief; no `_SW`, `_DL`, `_OP`.
15. `ls-tree --name-only N -- <12 cited files outside the twelve-path list>`: all 12 present.
16. `log --oneline O..N -- BACKLOG.md`: 13 commits; `log --oneline O..N -- crates/coagent-daemon docs/DAEMON.md scripts/red-controls-daemon.sh docs/M0-OUTCOMES.md | wc -l` = 0 (control: the BACKLOG query of the same form, 13).
17. `ls-remote origin refs/heads/main` at 2026-12-12 11:04:28 AEDT: `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (my read; Friday writes its own time into @@LSREMOTE-LINE@@).
One command was refused by the zsh-word hook (an unquoted `===` separator) and re-run with `----`; one failed on a zsh `:c` modifier (`$N:crates…`) and was re-run with the literal SHA.

## Counts
Classified by file, because every cited file but one is byte-identical (a line-by-line count adds nothing): **same** = 31 cited files (30 byte-identical + `BACKLOG.md`'s cited lines :2242-2246, :2252-2256); **moved** = 0; **CHANGED** = 1 (`BACKLOG.md`'s whole-file figure, section 4: sha and 2267 lines; now 2446). Not a citation but stale: PARALLEL SEATS' status of RELAY-NOTES, PAIR-HARDEN, LINK-UI (now in main) and WIZARD (in main, not named).
Design assumptions, acceptance rows, tests, STOP conditions: none affected. Section 8's `BACKLOG.md` prefix check reads `<base>`, so it follows the new base by itself. Item 11's `:2242` still holds.

## The 32 commits against the lane's files
Only `BACKLOG.md` is touched, by 13 commits: 1d4f136, 0ab4c22 (merge), 00afbf1, 14a0cd6 (merge), ec3e8ac, 82c0fc5, ab868f0, aa27664, 87eae0c, 6afbe28, bda5b6a, 13c431e, 00e5f63. All appends at the end (one hunk from :2265 at O..N). No commit touches `crates/coagent-daemon/**`, `docs/DAEMON.md`, `docs/M0-OUTCOMES.md` or the red script.

## Not checked, and why
- Citations outside R (vendored tokio `ucred.rs`, `stream.rs`; `STATUS_WIN_FOLLOWUP.md`; sister briefs; notes 35/35b): not in R, and no commit of O..N can change them.
- The second reader's findings file: not read (the brief says its 22 changes are in it).
- Every single `path:line` one by one: not needed; blob equality at O and N settles them all (command 3 and 4 and 9).
- Whether APP-NOTES, MEASURE-3 or WIN-SECURITY have landed or are still running: not in Friday's facts; no commit subject in O..N names them (by eye over 32 subjects). Left as in the brief.
- Whether the open lanes' branches already touch this lane's files: their worktrees and branches were not read (forbidden); the overlaps named come from the brief's own text only.

## Outcome walk (one sentence each)
1. All same: addendum section 1 step 2 (cut from N) with section 2's replaced top-paragraph checks (expected exit 0 and `0`); then the brief as written.
2. A moved line: addendum section 4, "If a cited line reads differently … or sits at another line number, and it is not one of the two rows of section 3: … STOP Q1".
3. A CHANGED line listed: addendum section 3's table row (and section 2's replaced section-4 sentence for the figure).
4. A CHANGED line not listed: the same section 4 sentence as outcome 2 (one sentence covers both by design: at N every cited file is byte-identical, so either result means a misreading to settle before any edit).
5. Origin main not N at launch: addendum section 1 step 3 (`STOP Q1: main is <sha>, not 1d4f136; cut from which?`).
No outcome meets two sentences: step 3 stops before Item 0, so section 4 never fires on a moved main.

## Questions for Friday
1. If origin main has moved past 1d4f136 when the seat launches, stop (as drafted) or let it cut from the new main when that main contains N and `git diff N <new> --` the brief's twelve paths is 0? Recommended: stop as drafted (one short wait, no ambiguity; SCANNER-WIRE or DAEMON-LEFTOVERS landing would change `build.rs` and need a real reread anyway).
2. The brief's own Item-0 diff and Note rules (written against d3f9f3f) are kept with N in place of `origin/main`; keep the base in that diff as `d3f9f3f` or switch it to N? Recommended: keep `d3f9f3f` (the brief's line map is against it; the diff is 0 either way).
3. WIZARD and PAIR-HARDEN landed too (not only RELAY-NOTES and LINK-UI); the addendum says so. Confirm that is right to tell the seat. Recommended: yes, one sentence, as drafted.
4. APP-NOTES, MEASURE-3 and WIN-SECURITY: still open, held, or landed? The addendum leaves the brief's lines on them as written. Recommended: if WIN-SECURITY can land while this seat works, add one line that its landing is settled by the merge-in addendum (the brief already says Items 3, 4, 9 (2), (6) re-run then).
5. The @@LSREMOTE-LINE@@ token: Friday's own `ls-remote` line with time. My read at 11:04:28 AEDT gave N; recommended Friday reads again just before issuing.
