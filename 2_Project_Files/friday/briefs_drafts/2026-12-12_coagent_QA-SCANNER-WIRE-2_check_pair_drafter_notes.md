Drafter's notes: QA-SCANNER-WIRE-2 re-check pair (2026-12-12, drafted from about 06:20 AEDT)

Files: `QA-SCANNER-WIRE-2_check_brief_candidate.md` (issue as `<bd>/2026-12-12_coagent_QA-SCANNER-WIRE-2_check_brief.md`), `QA-SCANNER-WIRE-2_AFTER-BLIND_candidate.md` (issue as `<bd>/2026-12-12_coagent_QA-SCANNER-WIRE-2_AFTER-BLIND.md`). Both proposed names are free of the nine barred words. Both hold the placeholder `<hh:mm>` for the sent time (line 3 of the brief, line 1 of the AFTER-BLIND), and each RULED section is headed "[DRAFTER'S PROPOSALS …]": replace both before sending.

Read: the first verdict whole; the fix order whole and its second reader's findings whole; the lane's STATUS from `:230` to the end (`:264-361` is the round); the model pair (LINK-UI-2 brief and AFTER-BLIND whole, their second-reader findings whole); the first check brief `:1-40`, `:56-85`, `:113-179` and its headings; the first AFTER-BLIND's headings and `:97-121`. Ran: git read verbs only on `<repo>` (`ls-remote`, `rev-parse`, `cat-file`, `merge-base`, `diff`, `show`, `log`, `ls-tree`, `rev-list`, `grep`); Python over `git show` output under this folder; `ls`, `stat`, `df`, `uptime`, `sysctl`, `pgrep` (nothing found for the lane's folder), and reads of the lane's `/private/tmp/sw2-b0b047` logs. No cargo, no build, no test, no project script.

## DRAFTER-MARKs (15; brief 1-13, AFTER-BLIND 3, 4, 7, 14, 15)
1. **Time** (brief RULED 1): about three hours of work, waits not counted, as asked; my rough heavy-run sum: (T2) about 89 min [V:108], (R) 9 binary runs × about 3 min plus two from-empty builds, (M) 3-5 mutants × a few minutes, (T1) a few minutes, (F1) two release builds plus a run (the first check: 103-109 s each [V:101]). The cut order is mine.
2. **Disk floor on `/Volumes/Laptop-DEV`: 6 GiB** (the fix order's floor) instead of the check briefs' 2 GiB; `/private/tmp` 8 GiB as both check briefs. The drive had 12 GiB free at my read. Alternative: 2 GiB as `<qb>`.
3. **(F1)'s base side: `M`**, not `D`. With `main` merged in, `D`-against-`H` would also hold `main`'s 13 commits; `M`-against-`H` is exactly the lane. The first check used `D`. The fix order's O-6 names no base. Also open: whether one seed plus two must-fire plants is enough for "decides on one differential seed".
4. **(G) builds nothing when the merged tree differs from `H` only under `apps/` and in `BACKLOG.md`** (root `Cargo.toml` excludes `apps/desktop` [READ at `MN`]). Saves a ~30-minute daemon run (the first check's merged-tree run: 1 921 s [V:122]). Alternative: run the daemon tests on tree A anyway.
5. **(R)'s design**: three whole-binary runs at each of `H`, `H0`, `M`, interleaved; a 60 s instrumented copy of `finish()`'s wait only if a red recurs. Alternatives: more runs per tree; the instrumented copy always; runs beside a whole suite (closer to the failure's setting but heavier on a shared machine). I chose not to make the check add load on purpose.
6. **(R)'s grades** (brief RULED 6): (a) lane cause N6; (b) `main`'s cause Major for the merge-in; (c) load-shown test fault Note; (d) a process that does not end Major; (e) not reproduced Note. All mine.
7. **A surviving own mutant (Y-T included) while `H`'s code is right: Major + a finding against the fix order, not NO GO** (the LINK-UI-2 model's RULED 3 row). Alternative: the first check's RULED 1, under which a surviving named mutant of the property was NO GO. This is the choice most likely to decide the verdict: Y-T is expected to survive (AFTER-BLIND section 6 point 1, REASONED).
8. **Clippy `-p coagent-daemon -p coagent-mcp`** as `<qb>` (T1), wider than the lane's round.
9. **`STEP daemon` not run** (the red script's final clean run stands), carried from `<qb>`'s RULED AFTER THE SECOND READ.
10. **`Q` = `/private/tmp/qsw2-a02ebe7`** (25 bytes; the first check's 24-byte folder gave a 73-byte longest socket [V:19]).
11. **The check may READ the lane's `/private/tmp/sw2-b0b047` after the blind list** (logs and `TEST` files only; it holds key files). The failing shard's run folder there is the best evidence of what happened; it is emptied by a restart.
12. **At most 3 own mutants** (the first check: X-7 to X-9, three; the model: 6). Y-T counts toward them.
13. **The scan's time not re-run**, on the reading that every added product line is behind a `cfg!` that is false without `COAGENT_RED_SW`.
14. **Y-T is a mutant the check MUST run** (as the model's section 6 mutants were made mandatory by its second reader).
15. **The lane's record inconsistencies are Notes, carried, not grounds.**

## Figures I could not verify
- The 24 protected sha256 lines and `Cargo.lock`'s one line at `H` (lane claims, [S:312], [S:314]): not recomputed.
- Test counts at `H` (lib 49, sw_scan 14, list 414): lane claims, not measured.
- The final clean run's sums (416 / 1 / 2): not summed by me.
- The first check's harness sha256 beyond its first 8 hex (`10e623af…` [V:87]).
- That Y-T compiles and survives; that X-7.diff and X-8.diff apply and compile at `H`; every expected red.
- That the trial merge with `MN` conflicts only in `BACKLOG.md` (REASONED); the merged blob `03d7ebe1…` and tree `6c791f67…` are computed (two routes, controls held) but no merge was run.
- The family shapes' lengths (only `PrivateKey`'s ≈108 bytes, inferred from the lane's SW-9 line).
- How the BACKLOG entry of 2026-11-20 "ruled out" pid reuse.
- The ruling record of O-1 to O-6 itself (known only through the fix order's text).

## Disagreements between the fix order, the STATUS and git
1. `<ls>:286` names the fix commit "`a02ebe74…`"; git and `<ls>:310`, `:360` say `a02ebe77…`. A typo.
2. `<ls>:284` says "The sketches compiled as written so far (build under way)" beside the commit; the commit is dated 04:39:14 and (p1)'s first build began 04:39:39 (`p1_green.log` line 1 and [S:288]). The commit came before any build; the sentence was written before or without a build. (p1) then built and passed the commit as committed (READ `p1_green.log`), so no result depends on it.
3. `<ls>:276-278` time A2 and A3 at "04:38" and A4 at "04:39"; `X` is dated 04:37:48 (author = committer). Rounding or a later write; minor.
4. `<ls>:331` cites a 06:13 load read (12.69 / 19.45) "in `<sw2>/logs/rr_wait.txt`"; that file holds only the 06:14:37 and 06:19:38 reads (READ whole, 6 lines).
5. The fix order and its second reader's file both carry mtime 04:38:35, after `X` (04:37:48) and after the FRIDAY commit holding them (35b484b2, 04:38:31). The seat says it read the order before 04:37:19. Most likely the commit or a pull rewrote the same bytes; I could not show the text the seat read equals the committed text, only that `git diff X H` matches the committed Items 2-5 by eye.
6. The fix order's Closing (c) let a single-test re-run ALONE clear a red that happened with eight sibling shards and the whole suite running; the lane did exactly that [S:332]. Not a disagreement with the order, but a weaker test than the failure's setting.
7. The fix order's "Not explained further" outcome sits beside an open BACKLOG entry on the same wait (`BACKLOG.md:815-822` at `H`, shard 2, 2026-11-20) that neither the order nor the lane cites.

## Findings against the coordinator
- **The fix order's Item 3 test puts every shape at the end of its text.** A scan of only the last part of a text (Y-T) is expected to pass every lane test [REASONED]. If the check confirms it, the order's sketch, not the lane, left the gap (the lane built it exactly as sketched). This is why mark 7 matters.
- **O-6 handed the differential to the check without naming its base** (mark 3).
- **Closing (c)'s re-run rule** (point 6 above) sent the `rr_refused` question onward without a plan to answer it; the brief's cell (R) is the plan.
- **The task note's STATUS last-line form** ("last line beginning `IN PROGRESS`, `STOP` or `VERDICT`") is met by the model's `VERDICT WRITTEN: ` form; kept.

## Things in the seat's round that look wrong or unproven
- `rr_refused_bytes_shard_1`: unproven either way. What I read: the failing wait is `finish()`'s 10 s wait on every relay/guard pid `Run::status()` collected; the lane's kept failing folder (`/private/tmp/sw2-b0b047/tools/tmp/m1-daemon/90011002`, `TEST` = `rrf1`) shows the host's last guard stopped 1 ms after its end of input and the daemon stopped; so what stayed "alive" for 10 s is not shown. Candidates: pid reuse under load (12-32 just after), a guest-side process, a real orphan, or `main`'s crypto/proto changes (first run with them). Three earlier whole runs of this binary were green (167-174 s).
- The re-run proved less than it claims: one shard alone, not the binary or the suite.
- The new deep test cannot see a tail-window scan (above).
- No STOP was raised; every A1-A4 figure in `<ls>` matches what I read at git (parents, tree `cb12bd54…`, BACKLOG blob `f28438ab…`, 9 and 37 path lists by my own `cmp` for the 9).

## Slips and rule notes (mine)
- One command of mine held a `cd` and was refused by a hook before it ran; one unscoped recursive `grep` was refused by a hook; both re-issued in scoped forms. No `cd` ran.
- I left a three-line helper stub `tree2.py` in this folder (unused); I may not remove files, so it stays. `blobs/` here holds `BACKLOG.md` copies and `ls-tree` listings used for the measurements.
- One `grep -i 'FAILED'` over the lane's final log matched "0 failed" lines first; re-run case-sensitively with a control count; no figure rests on the first.
- I read files in the lane's `/private/tmp/sw2-b0b047` (logs, one `TEST` file, one `a.stderr`); I wrote nothing there and ran nothing there.
