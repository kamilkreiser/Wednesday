SEND WITH THESE CHANGES (24)

SCANNER-WIRE ADDENDUM-2, second reader's findings, 2026-12-12. Read at H = d6ffb56d, D = d3f9f3fc, M = fc59c31c, with git read verbs only (show, diff, log, rev-list, rev-parse, merge-base, ls-remote, ls-tree, cat-file, hash-object without -w). Blobs in `/private/tmp/claude-501/s/564014962067/scratchpad/sw/blobs/`, helpers in `…/sw/bin/` (`anchors.py`, `tree.py`, run `python3 -B -I`). Built nothing; ran no cargo, no test, no project script. FINAL: `/private/tmp/claude-501/s/564014962067/scratchpad/sw/SW_fix_order_FINAL.md`, 213 lines (candidate 200), 66 `[SR]` marks (plus 19 `[SR-CNT]` re-count tags). Counts below group the marks into 24 changes: 3 HIGH, 9 MEDIUM, 12 LOW. Rulings O-1 to O-6 are applied and marked.

## Changes

### HIGH
1. **Build target and logs on the shared drive (new section "Where your builds go"; Closing (c); departure (10)).** The candidate put only the by-hand runs in `/private/tmp`. For Closing (c) it said "from `<wt>`'s root as before" and named no target. "As before" was `CARGO_TARGET_DIR=<scratch>/t-head` under `coagent/tools/tmp/sw/822c69/` on the project drive (lane STATUS :74, :213). With no variable set, `scripts/env.sh` falls back to `$COAGENT_TOOLS/target/workspace`, a target every seat uses (READ `scripts/env.sh` at H, the `CARGO_TARGET_DIR` line). The drive had 13 GiB free (`df -g`, this run). The red script writes its row logs to `$COAGENT_TOOLS/tmp/m1-daemon-red/` (`red-controls-daemon.sh:12-17`). The FINAL sets `CARGO_TARGET_DIR=<sw2>/target` and `COAGENT_TOOLS=<sw2>/tools` for every cargo command, the red script included. `<sw2>/tools` holds two symbolic links, built the way the check built them (`STATUS_QA_SCANNER_WIRE.md:16`, `:372`, `:386`). Tests honour `COAGENT_TOOLS` (`p1p_support/mod.rs:31-32`, `:113-114`, READ). The FINAL also adds a socket-length note (V:19: 30 B folder → 73 B socket; `<sw2>/tools` is 29 B), a 6 GiB `df -g` floor on both volumes (mine: the lane brief has no floor; the check brief's were 8 and 2, V:18), and the `--manifest-path` form, because the seat may not `cd`.
2. **SW-8's first panic line is the fake's own, not the assertion (Item 2 Expected; R1; Closing (c)).** Under `sw_panic_drops_text` the red variant catches the fake's panic per text. The default hook still prints `panicked at gate.rs:<fake>: a scanner failure on one text (test)` before the assertion panics. The same thing happened at SW-6 (V:117; lane STATUS :172, :222). The red script prints the line after the first `panicked at` (`red-controls-daemon.sh` row loop), so SW-8's printed line is the fake's message. The candidate asked the seat to "quote the first panic line" and to send "fails … at another assertion" to R2/`STOP Q8`, which is a false STOP. The FINAL says the fake's line comes first and is expected, and that the failure is the first `panicked at` whose message is not the fake's.
3. **Outcome gaps that had no sentence (A).** (i) An old test red in (p1): added R3b. (ii) Closing (a) invariants unlike the one named: added → Q7. (iii) Closing (b) fmt, clippy or `--list` failures: added, with the rule for a finding in main's files. A clippy run with `-p` also lints workspace path dependencies unless `--no-deps` is given [REASONED, not verified], and main's crypto/proto changes are in the merged head. (iv) Item 4's DAEMON.md diff holding something else: → Q7. (v) A git failure in Item 1 that is not named: → Q6, as KNOWN-TOOLS 1. (vi) A binary path outside the target in the red logs: → void, Q7. (vii) Push refused or read-back differs: → Q7. Main moved at push time: write it down and go on. (viii) A byte-scan hit on a new line: → Q7. (ix) A port or clock test in the final clean run: the candidate said "as R3 says", and R3 is scoped to new tests. Written out in full.

### MEDIUM
4. **(p2) ran whole binaries** (`--lib` whole, `--test sw_scan` whole), and R2 sent "fails together with another test" to Q8. This is the KNOWN-TOOLS reader's H2 kind. No other test is predicted to fail (walk B), but `sw_scan` tests drive real daemons, and a flaky one would raise a false Q8. The FINAL runs each row exactly as the script does, with `-- --exact <test>` (row loop READ), and drops the "together with another test" clause.
5. **O-5 premise is wrong.** The drafter said main's new commits touch "crypto, proto, apps and a pair script, not the daemon". `M:crates/coagent-daemon/Cargo.toml:23-24` lists `coagent-proto` and `coagent-crypto` (READ). `git diff --name-only 82617ae fc59c31c` changes `crates/coagent-crypto/build.rs`, four crypto `src` files, two crypto tests and `crates/coagent-proto/src/handshake.rs`. The check's merged run was with `82617ae` (V:122), so no run yet holds these beside the lane. The FINAL adds the coordinator's O-5 sentence to Closing (c), says the daemon depends on both crates, and adds a clause to the old-row STOP Q8: the `COAGENT_RED` → `crypto/build.rs` (`no_key_confirm`) rows. Main changed that build script (diff read: it adds a `RED_PAIR` list; `no_key_confirm` is kept).
6. **A3's marker-grep control referred to a file the rewrite overwrites** (the KNOWN-TOOLS reader's M3). Added: copy to `<sw2>/merge/BACKLOG.conflicted` first. Also verified: 0 marker lines in D, H, M and my merged file (control: planted line 1), so no base line can raise the count.
7. **Unnumbered departure: section 3's CLOSED work list** gains Items 1 to 5 → (12). The KNOWN-TOOLS reader's H3 kind.
8. **Unnumbered departure: R2's "append-only"** for `build.rs`. The two names go inside `SW_RED`, not at the file's end → (11). Scope now checks "two added lines, no removed line".
9. **Unnumbered departure: section 5's scratch location** (`coagent/tools/tmp/sw/<6 hex>/`) → (10).
10. **Q9 redefined** to cover any test red at the plain head, the final clean run included. As drafted, Q9 named only new tests, so the candidate's "final clean run not green: Q9" was outside its own label. F6 stands otherwise: the lane brief defines no Q9 (brief :159 lists Q1–Q5).
11. **Code-block indentation** (the KNOWN-TOOLS reader's L5). The candidate's fences sit inside list items, so the spaces are ambiguous (for example, 2(c) at 8 and 3(c) at 4 against the file's 4 and 0). The FINAL states each block's indent in the file and fixes the formatter to `cargo fmt -p coagent-daemon` (the KNOWN-TOOLS reader's M6: `--all` would touch main's files).
12. **Run budget.** The candidate allowed two whole runs but did not say when the second applies. The FINAL says: only after a byte under `crates/` or the red script changed after the first run started, or when a STOP answer orders it; about 89 min each (V:108, 5 327 s); a third means the budget is spent (Q7).

### LOW
13. Departure (2) extended to section 6's `Cargo.lock` line (base M; Closing (a) already did this, unnumbered).
14. Departure (6) extended: the 20-minute STATUS line carries the load read, not the heavy-job count (brief :154).
15. A1 also checks `rev-parse --abbrev-ref HEAD` = `scanner-wire`, with "every one as named: go on".
16. A4 adds `status --porcelain` empty; M4 lists "a control that does not fire".
17. Item 4 words (O-1): "run once between the base `d3f9f3f` and the lane's code commit `89d2e8b`, and not repeated at a later commit or after main was merged in". Base side at D, head side at an archive of `89d2e8b` (lane STATUS :65-69, :139). The old text was confirmed at `:938-941`, count 1; widest bullet line 143.
18. Item 5 (O-2): the `sw_g` row's red cell (`:1264`, `(as \`sw_a\`, \`sw_b\`)` count 1) → `— (no red row names a \`sw_g\` test)`. The `—` form is the table's own for "no red" (`:1257`, `:1260`, `:1263`, `:1265`).
19. Item 5: the BACKLOG entry for Note 4 plus the R1 gaps is NOT added, with the reason stated (see "Against the rulings").
20. (p2) quotes every `panicked at` line, the `FAILED` line and `test result:`; each run's two commands go into one log file. The build-script warning can appear in the `cargo build` part only [REASONED].
21. Closing (b): if the seat's saved `--list` at H is gone, it re-lists from an archive of H with the same target.
22. Every anchor re-counted, `[SR-CNT]` (table in H).
23. FOR THE CHECK BRIEF: the O-6 line, plus a line saying (T2) is the first daemon run with main's crypto/proto changes.
24. `X` named for the merge commit (the candidate's "<merge commit>").

## A. Outcome tables (re-walked against the FINAL's text)
- Item 1: A1 main≠M → Q6; origin/HEAD/branch → Q7; porcelain → Q6; all → A2. A2 cat-file still not commit → Q6; unnamed git failure → Q6. U = {BACKLOG.md} → M1/A3; U other → M3/Q6; no conflict → M2 (blob ≠ → Q6). A3/A4 figure or control off → M4/Q6; all → M0 → Item 2. Disjoint.
- Proofs: R5 first, then R0 / R1 / R2 / R3 (new test, plain head, with one alone re-run for X-8) / R3b (old test, plain head) / R4. R2 and R1 are disjoint once SW-8's fake line is named.
- Scope: as named → go on; any path or hunk off → Q7.
- Closing (a): each → go on; off → Q7. (b): clean → go on; added/removed name → Q7; own-line fmt/clippy → fix and re-run; main's unchanged file → Note; other → Q9. (c): count ≠226 → Q7 (checked first); SW-8/9 → R2/R4; older row → Q8 (+ build-script clause); foreign binary path → Q7; final red, port/clock → one alone re-run, else Q9 + O-5 line; third run → Q7; all → (d). (d): new-line hit → Q7. Final: push or read-back off → Q7; main moved → note, go on. Slot: load ≥8 → wait; df <6 → Q7.
- One gap I left open: a fix and re-run loop for clippy on own lines has no count limit. The seat could loop, but every loop is a fix it reports.

## B. The new tests (walked by hand over X-7.diff, X-8.diff and the source at H; REASONED, nothing compiled)
- X-7 unit test, at the plain head: keys iterate `kind`, `re`, `text` (the drafter's `preserve_order` absence; not re-checked). The marked text panics inside the single `catch_unwind` → `Err` → `None` ×4. Real scanner: "kaboom now", "the plan", "the build is green" are lower-case words → `Some(false)` ×3 [REASONED; asserted only for the flagged fixture]. The flagged row → `Some(true)`. Green.
- X-7 under X-7.diff: a per-text `catch_unwind` with `filter_map(.ok())`. Row 1 drops `kind` and keeps two clean texts → `Some(false)` ≠ `None` → fails at "a panic on the first text is not scanned". The red `sw_panic_drops_text` behaves the same. Killed. Under the red, `sw_scanner_panic_is_unscanned` (panic on every text → `flags` empty → `None`) and the R1 table stay green.
- X-8 integration test, at the plain head: twin → T2; each `prefix\nshape` (≤ 60 001 + shape < 65 536, asserted) flagged → T3. Green [REASONED; the check measured T3 for shapes after 1 500 and 24 000 bytes, V:49].
- X-8 under X-8.diff: the prefix is exactly 1 000 clean bytes (`clean_of_len` asserts the length, sw_scan.rs:259), so the scanned part is clean → T2 → fails at `assert_t3`'s `starts_with` (sw_scan.rs:87-90). Killed. The red `sw_scans_prefix` gives the same result.
- False STOP: the candidate's whole-binary (p2) could raise one (change 4). The FINAL's `--exact` runs one test, as the script does. SW-8's fake panic line (change 2).
- The X-7/X-8 `<` anchors stay count 1 after Items 2 and 3, provided the red closure variable stays `s` and `scan(t)` stays once at 20 spaces (re-counted at H; (p3) holds the seat to it).

## C. Red branches
Both sit inside `share_verdict`, the "one new function" the lane OWNS (brief §4 :115). A non-red build sees `if cfg!(…)` = `if false`, and the else-if is `false && …`, so the product path is `scan(t)` as at H [REASONED]. The `SW_RED` list feeds `rustc-check-cfg` (build.rs :449-455 READ), so the names raise no `unexpected_cfgs`. R2's rule is "append-only … No existing line of `build.rs` changes" (brief :196). The insert changes no existing line but is not at the file's end → departure (11), and Scope checks two `+` lines and no `-` line.

## D. Merge-in
- My recomputation (line method, independent): `M`'s BACKLOG.md followed by `tail -n +2268` of `H`'s (D is 2 267 lines; D is a line prefix of both H and M; all three end with `\n`) = 2 304 lines, 434 762 bytes, `git hash-object` (no -w) **f28438ab9892e4f5ea75f1aac906b96ff511c293**. This equals the candidate's id, and my file is `cmp`-identical to the drafter's `merged_BACKLOG_expected.md`. Control: `git hash-object` of H's file = `rev-parse H:BACKLOG.md` (03e43908…).
- Merged tree, my own Python (`bin/tree.py`), two routes: M plus the lane's 9 paths, and H plus main's 37 paths. Both give **cb12bd54ed88567a942e4607dff1b07112f84b90**. Controls: M → 73cbfea1… and H → a33de55d…, each equal to `rev-parse`.
- Paths changed by both sides since merge-base D (D = merge-base H M, READ): `BACKLOG.md` only (`comm -12`; lane 9, main 37). Main touches no root `Cargo.lock` and none of the 24 protected paths (0; control BACKLOG 1). Main does change `apps/desktop/Cargo.toml`, `apps/desktop/src-tauri/Cargo.toml` and `apps/desktop/Cargo.lock`.
- Also confirmed: `rev-list --count` D..M 13, D..H 2. Tree ids at M: scanner 05e1ed3b and policy 46e6464b equal D's; apps 621de82c.

## E. Departures
Numbered (1)–(13). Added: (10) scratch on `/private/tmp`, (11) `build.rs` insert inside `SW_RED`, (12) CLOSED list, (13) disk floor; (2) and (6) extended. I found none left unnumbered. The `Q6`–`Q9` labels are additions declared in their own paragraph, as in the KNOWN-TOOLS order.

## F. Disk and load
The lane's red-script target was `coagent/tools/tmp/sw/822c69/t-head` on the drive (STATUS :213). ADDENDUM-1 item 4 moved new targets to the system disk (STATUS :159). The FINAL puts everything under `<sw2>`. Floor 6 GiB (mine, marked) on both volumes; read at this run: drive 13 GiB, /private/tmp's volume 178 GiB; load 6.65. Whole runs: at most two, about 89 min each; a third is Q7, meaning the budget is spent.

## G. Shared log folder
Reading binary paths afterwards is not enough. The row-log names are fixed per row (`<name>__<target>__<item>__<test>.log`), so a seat at another head running the same row writes the same file. The script greps the log right after its own cargo run, so its RED/green line can come from the other seat's bytes, and a later read may see a third version. `final_green.log` is one fixed file. Own `COAGENT_TOOLS` (the check's (T2) method, V:109) removes the sharing. The FINAL keeps the path read as a control, with an outcome (void, Q7).

## H. Figures and paths
Every anchor of Items 2–5 was re-counted at H (all 1; `Gated::new("sw_b3")` 0, control 1; rows 224). Also checked: `build.rs:449`; gate.rs :555, :579-600, :588, :715-719, :721; sw_scan.rs :87-90, :245, :259; DAEMON.md :938, :1264, widest 143; V-line citations V:8, 19, 66, 67, 69, 70, 106, 108, 117, 122, 137-139, 143, 147, 151; `89d2e8b0…` parent of H; toolchain paths exist. The tree and blob ids are marked REASONED (computed). Not re-read: `X-7_confirm.log`, `X-8_confirm_compare.txt` (only named), and the `preserve_order` absence (the drafter's).

## Could NOT establish
- That anything compiles, formats, passes clippy, goes green at the head or red under its row (all REASONED).
- That git conflicts on BACKLOG.md with M (REASONED: both sides insert at the same end point).
- Whether `cargo clippy -p coagent-daemon` lints main's crypto/proto changes under `-D warnings`, and whether those files are fmt/clippy-clean (not run). The FINAL handles both outcomes.
- That cargo prints or replays the build script's `RED CONTROL BUILD` warning exactly as R5 needs.
- That "kaboom now" and the twins are `Clean` (asserted in the tests, not run).
- Whether another seat runs `red-controls-daemon.sh` today (not observed; the FINAL isolates regardless).
- That `la_wrap`'s `include_str!` pins (la_wrap.rs :1720-1725, :1770) are untouched by Items 4–5. Read: they pin viewer header rows and the cut-mark sentence, not the sw rows or the Measured sentence. Not proven by count.

## Against the coordinator's rulings
- O-2 BACKLOG entry: **left out.** The lane brief's R6 (brief :200) allows `BACKLOG.md` appends "for Item 5's entries" only, and Item 5 (:110) names four specific entries, so a new entry for Note 4 plus R1's gaps is outside it. If you want it anyway, it would be a numbered departure (14), with Scope's "BACKLOG equals the merge commit's" changed to "X's file a byte prefix of the head's, one appended line". A draft, worded as measured: `- OPEN (SCANNER-WIRE fix round; the independent check's Note 4 and its finding against the coordinator's ruling R1): measured by the check at \`d6ffb56\`, not fixed: every flagged-half test carries a clean \`kind\`, so no integration test has a flagged text as its only string; and three inputs are asked at T2 although part of them is flagged: a flagged string as a key, a token split over \`text\` and \`re\`, and duplicate \`text\` keys whose last value is clean.` (Its date would need `date +%F`.)
- O-5: the premise "not the daemon" is false (change 5). The ruling's sentence is applied and carries the dependency.
- O-1, O-3, O-4, O-6: applied as ruled. F6: stands; Q9 was widened (change 10).
