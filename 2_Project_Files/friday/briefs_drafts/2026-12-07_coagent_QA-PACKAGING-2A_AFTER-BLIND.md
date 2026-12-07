AFTER-BLIND FILE for the QA-PACKAGING-2A check. RULED. Do NOT read before your BLIND LIST 2A is in STATUS. Write in STATUS the clock time you first opened this file.

`f3900ec28af9ea481ef8123a842ca453dc4878d8` occurs 5 times in this file, this line included; Friday fills it with the head named in the brief.

Drafted for Friday on 2026-12-07 (`date` at the drafter's last read: Mon 7 Dec 2026 11:26:54 AEDT), while the build seat was mid-work. Everything below is the drafter's: readings and questions, none a finding until your runs show it. Line numbers are at BASE `ae0714ec1b16b2dc87dd3c03707b38e61030c5b1` [READ by `git show`, read verbs only, nothing built or run]; re-read each at `f3900ec28af9ea481ef8123a842ca453dc4878d8`. The lane STATUS was read at 11:24:33 (471 lines, ending `IN PROGRESS: 11:21 …`); the local branch `packaging-2a` was then `f3900ec28af9ea481ef8123a842ca453dc4878d8`, 2 commits past BASE [RAN `rev-parse`, `log | wc -l`]; its content was NOT read.

## 1. Readings at BASE
- **R-1. The trap's order.** `package-mac.sh:176` `target_real`, `:177` `images_before="$(images_ours | tr '\n' ' ')"`, `:178` `trap on_exit EXIT`, `:179` the build. `on_exit` (`:168-175`) runs `detach_ours` on ANY nonzero exit after `:178` and prints "failed (exit $code) after the bundler started" (`:171`).
- **R-2. Where `hdiutil info` is called:** only inside `images_ours` (`:133-139`), reached from `:177`, from `images_new` (`:143`), which `detach_ours` calls twice (`:149`, `:158`). `set -euo pipefail` (`:37`): a failure at `:177` ends the script (no message of its own; verdict scenario c). Inside the trap, a failing substitution in a `for` word list (`:149`) or in `left="$(images_new)"` (`:158`, whose function returns the empty loop's 0) gives an empty list, so `:162` prints "no image this build attached … is attached" [DR; second reader finding 5].
- **R-3. Word splitting on records:** `:143`, `:149` (`for d in $(…)`), `:144` (space-joined membership), `:160` `$(echo $left)`, `:177` `tr '\n' ' '`, `:164` `${images_before// /}`. The comment at `:122` says the folders hold spaces.
- **R-4. The pinned literals the round may rewrite (ruling 4):** `pk_scripts.rs:267` (the record line, exact), `:275` (each loop line once), control 10 (`:443-455`, `replacen` of `:149`'s loop), control 11 (`:458-465`, removes `:177` by exact text). Controls 10 and 11 at BASE assert NO message of their own (`expect_err` only); controls 12 and 13 do (`:478-481`, `:495-498`).
- **R-5. `check()` stops at its first failing rule** (`pk_scripts.rs:144-350`, one `Result`): at `Q/r0` only the first new rule in file order can show red; the others are shown only by their controls and your K-mutants (PART 1 trap 2).
- **R-6. The pins.** `MAC_PIN` (`:88-93`) holds the `pin_out=… \` line, its `|| {` line (`:90`), the `pinned:` grep and its refusal; NOT `:104`. `WIN_PIN` (`:97-102`) holds the `$pinOut` line, the `$pinned` line, `if ($pinned.Count -ne 1) {` and its refusal; NOT `package-windows.ps1:105`, nor its guard `:103` `if ($code -ne 0) {` (one code line of that exact text in the file [RAN `grep -n -F`: `:103`; control: the same grep finds `:125`, `:160` as longer lines]), nor `:101` `$code = $LASTEXITCODE`. `pin_before_build` (`:106-127`) needs each line once, exactly, before the first build line.
- **R-7. The stand-in harness** (`<ev1>/l2world.sh`): worlds `a`, `b`, `c`, `e` only (`:9-12`); `$W/target` holds no space (`:5`); the shim fails `info` only on the first call in world `c` (`:20`); the stand-in bundler fails after attaching (`:46-51`); `cargo test` always prints `pinned:` (`:44`). `l2run.sh:6` hardcodes `HOME` and `TMPDIR` under `/private/tmp/qa-g2-f8533b`. The `hdiutil info` text the shim prints is the PART 1 check's own invention (verdict NOT CHECKED, `gate_PACKAGING_2_verdict.md:191`).
- **R-8. The lane's claims so far** (STATUS `:466-471`, CLAIMS): it chose the record "by device AND file", `images_new`/`images_kept`/`images_gone` over newline-separated records, a "NOT known" line for the sixth row, Note 3 changed from `refuse` (exit 2) to the ruled exit-1 form, and Minor 1 as shape a (a text rule plus 10b).

## 2. Traps the drafter expects
1. **K-4's text gone** (R-8 with ruling 8): under the `image-path` shape `:144` may not exist; a 10b that replaces a missing text either panics on `assert_ne!` or was written against a line kept only for it. Read 10b's needle at `f3900ec28af9ea481ef8123a842ca453dc4878d8`.
2. **Note 3's line placed after `trap on_exit EXIT`:** the exit 1 then runs `on_exit`, which prints "after the bundler started" (false) and calls `hdiutil info` again (R-1).
3. **Newline records but a `for d in $(…)` left** (R-3): one path with a space splits into two records. Only world D2 shows it.
4. **The sixth row half-fixed:** the first trap call fails but the closing call succeeds (or the reverse). Your world 6 fails every call after the build; vary it once if your (b) shows two calls.
5. **10b asserting a message another rule also prints:** "names the filter" must be a word only the new rule's error holds.
6. **The PC pin pinned but its guard free** (R-6): `if ($code -ne 0) {` → `if ($false) {` keeps `pk_scripts` green; a K-8 candidate.
7. **The shim not first on PATH after `env.sh`:** the brief's `command -v` check is the guard; a run without it does not count.

## 3. What to attack hardest
K-4 in world `a` first (the owner's image); then rows 5 and 6 (the false line); then D2; then K-5/K-6.

## FINDINGS AGAINST THE COORDINATOR'S ORDER (ADDENDUM-3 as corrected by ADDENDUM-4; each unverified by Friday)
1. **Ruling 8 contradicts ruling 4.** `…ADDENDUM-4…:14` orders control 10b to apply "K-4's exact edit (`package-mac.sh:144` to `echo "$d"`)"; `:10` allows the `image-path` shape, which rewrites `:144` (R-3). With that shape the exact edit has no target text. The lane says it chose that shape (STATUS `:468`).
2. **Note 5's PC half pins the refusal but not what reaches it.** `…ADDENDUM-4…:13`; `package-windows.ps1:101`, `:103` are in no pin (R-6). The Mac half is tight because `|| {` is pinned (`pk_scripts.rs:90`).
3. **Note 3 does not say where its line sits relative to the trap.** `…ADDENDUM-3…:21`, `…ADDENDUM-4…:12`; `package-mac.sh:171`, `:178`. A placement after the trap prints a false "after the bundler started".
4. **The case table misses rows.** `…ADDENDUM-3…:20` plus ruling 5: no row for a recorded image gone without reuse; no row for the build failing before any attach (the order's "no image" is open to two readings); no row for an image outside the target (only inside world `a`); no row for the target with a space, though ruling 4 (`:10`) requires it of the stand-in; no success row.
5. **The sixth row gives words only.** `…ADDENDUM-4…:11`: no exit code, nothing on whether a detach is tried, nothing when only one of the two trap calls fails (R-2).
6. **"The independent check will run the stand-in scenarios itself"** (`…ADDENDUM-4…:9`): the harness has worlds a, b, c, e only (R-7); rows 1, 3, 6 and the space world do not exist, and `l2run.sh:6` writes into the PART 1 check's folder if run as is.
7. **Ruling 4 "must STILL fire on its own assertion"** (`:10`): controls 10 and 11 never asserted their own message (R-4).
8. **Ruling 11 "the suite"** (`:17`) names no command (all `cargo test`, or the named tests; fmt and clippy unnamed).
9. **Ruling 9's scope command** (`:15`) has no `-C <worktree>` and uses `...` where the commission asked `..`; the two agree while BASE is an ancestor of the head (the brief checks that).
10. **Red-first per rule cannot show at BASE** (R-5); ADDENDUM-3 item 1 (`:19`) asks it for Minor 1 only; Minor 2's and Note 3's rules rest on their controls.

## FOR FRIDAY TO RULE (numbered; points 1, 2 and 9 bind the check's process)
1. **Real attaches.** PART 1's check had one real build and could detach only an image under its own `Q` (`…QA-PACKAGING-2_check_brief.md:83`). Drafter: tighter for 2a: NO build, no real `hdiutil` verb but `info` (brief section 7). The round changes a script's failure path, which only a stand-in reaches.
2. **Network:** section 0's `git ls-remote origin` and one `cargo fetch --locked` per manifest. Drafter: allow both, nothing else (as PART 1, ruling 6 there).
3. **Finding 1 (K-4 text gone):** Drafter: if K-4's text is not at `f3900ec28af9ea481ef8123a842ca453dc4878d8`, the check applies "the filter removed" (images under the target all printed by the new-images function), grades 10b on that, and it is NOT against the lane.
4. **Finding 2 (PC guard):** a Note against the coordinator, not the lane, if K-8 survives.
5. **Finding 3:** a false "after the bundler started" on the N3 row: Drafter: Minor against the lane (it is a false line, the class Minor 2 is about).
6. **Rows D1-D3 (finding 4):** graded at most Minor, never NO GO. Drafter: yes.
7. **The sixth row's exit code and detach (finding 5):** graded on words and on no recorded image detached; the exit code recorded only.
8. **The stand-in's `hdiutil info` format** is the PART 1 check's: accepted; the real format NOT CHECKED.
9. **Bounds:** six mutants; one hour is the aim; past two hours, what is left goes under NOT CHECKED and the check goes on without asking.
10. **Names** as the PART 1 pattern: STATUS `STATUS_QA_PACKAGING_2A.md`, verdict `gate_PACKAGING_2A_verdict.md` (line 1 the bare word, line 2 `head f3900ec28af9ea481ef8123a842ca453dc4878d8`), evidence `gate_packaging_2a_tests/`. The pattern and the commission agree.
11. **Where FOR FRIDAY TO RULE lives:** here (as commissioned), unlike the PART 1 brief, which carried its process points in the brief. Friday copies her rulings on 1, 2 and 9 into the brief's RULED section.

## NOT READ / UNRUN (by the drafter)
- UNRUN: every build, test, mutant and stand-in run; `ls-remote` (no network). RAN: `git show`, `rev-parse`, `log`, the scope grep over `BASE...BASE` (0) and `71a85fc...BASE` (5) and a planted line, `grep -c`/`-n -F` literal counts.
- NOT READ: anything of `packaging-2a` past BASE; the lane's build folder and worktree; `env.sh` and `stage-programs.sh` at BASE; `check-bundle.sh` beyond one `grep -n` (`:115`, not in this round's scope); `<ev1>` logs other than `l2world.sh`, `l2run.sh`, `K_diffs.txt`; the lane STATUS before `:420`; the lane brief's PART 2 beyond its outline.

## RULED BY FRIDAY (the coordinator), on the eleven points above
1, 2, 9: ruled in the brief's RULED section (no build and no real `hdiutil` verb but `info`; `ls-remote` and one `cargo fetch --locked` per manifest; six mutants, one hour the aim, two hours the bound).
3. RULED as the drafter proposes. If K-4's exact text is not at the head, the check applies "the filter removed" (every image under the target printed by the new-images function), grades control 10b on that, and writes the mismatch as a finding against the COORDINATOR (ADDENDUM-4's rulings 4 and 8 contradict each other), not against the lane.
4. RULED: a surviving K-8 on the PC guard (`if ($code -ne 0) {`) is a Note against the coordinator. Give the exact lines a pin would need.
5. RULED: a false "after the bundler started" line on the N3 row is a Minor against the lane.
6. RULED: rows D1, D2, D3 are graded at most Minor, never NO GO. One exception, Friday's own: if a D-row run DETACHES an image of the before-record or one outside the target, that is NO GO reason A-2 as written, whatever the row.
7. RULED: the sixth row is graded on its words and on no recorded image being detached; its exit code and whether a detach was tried are recorded only. If only one of the two trap calls fails in your varied run, record what is printed; a false "no image … is attached" there is a Minor.
8. RULED: the stand-in's `hdiutil info` format is accepted; the real format goes under NOT CHECKED.
10. RULED: the names as written.
11. Done: rulings 1, 2 and 9 are in the brief.
The ten findings against the order are UNVERIFIED by Friday. Where your runs bear on one, say so under "against the coordinator" with its number.
