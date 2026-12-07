BLOCKERS 0, FIXES 8, NOTES 9

# Second reader: PAIR-RESTART ADDENDUM-4 (merge main fcfe303)

Order read: `2026-12-07_coagent_PAIR-RESTART_ADDENDUM-4_merge-main-fcfe303.md` (58 lines, 10265 bytes). No BLOCKER: the shas, merge-base, both path lists, the trial merge, the test names, the BACKLOG line's code quotes and the OLD comment are right at source. The FIXES make the seat's reading unambiguous and keep the two new texts true. Each OLD below occurs exactly once in the order (`str.count` = 1 for each, asserted by a script that then applied all eight in sequence to a scratch copy without error); no two overlap.

## FIXES

**FX1. ADDENDUM-3 also orders the old ready line, and is not superseded by name.**
ADDENDUM-3 line 5: "...what your brief and ADDENDUM-2 still require before the ready line (the second suite run among it), then the head's full SHA and exactly `READY FOR QA PAIR-RESTART`". The order's SUPERSEDED list names brief line 12, ADDENDUM-1 line 12 and ADDENDUM-2 line 17 only. The seat is told to re-read ADDENDUM-3 whole (order line 1), so it meets an unsuperseded order to end on the old line and to run the suite a second time.

OLD
```
- Stop line `READY FOR QA PAIR-RESTART` (brief line 12; ADDENDUM-1 line 12; ADDENDUM-2 line 17): replaced by step 7.
```
NEW
```
- Stop line `READY FOR QA PAIR-RESTART` (brief line 12; ADDENDUM-1 line 12; ADDENDUM-2 line 17; ADDENDUM-3 line 5, and its "second suite run"): replaced by step 7.
```

**FX2. Step 6 lists the cargo commands in a short form that is not the brief's literal.**
Brief R2 line 66 (read): `bash -c 'export CARGO_TARGET_DIR=B/td RUSTUP_TOOLCHAIN=1.100.0; . "<wt>/scripts/env.sh"; cargo build --locked --workspace --bins --manifest-path "<wt>/Cargo.toml" && cargo test --locked --no-fail-fast -p coagent-daemon --manifest-path "<wt>/Cargo.toml"'`, then `cargo fmt --all --check --manifest-path "<wt>/Cargo.toml"` and `cargo clippy --workspace --all-targets --locked --manifest-path "<wt>/Cargo.toml" -- -D warnings`. The order's four strings drop every `--manifest-path`, the env, the toolchain pin and the target dir. A seat that never `cd`s and runs the short form runs cargo in whatever folder its shell is in, not `<wt>`. The order means the brief's literals (it says so), so the short form must not read as a literal.

OLD
```
Brief line 66's literals in one `bash -c`: build bins, `cargo test --locked --no-fail-fast -p coagent-daemon`, `cargo fmt --all --check`, `cargo clippy --workspace --all-targets --locked -- -D warnings`.
```
NEW
```
Brief line 66's literals in one `bash -c`, copied from that line exactly, B being this run's B (its `CARGO_TARGET_DIR=B/td`, `RUSTUP_TOOLCHAIN=1.100.0`, `. "<wt>/scripts/env.sh"` and every `--manifest-path "<wt>/Cargo.toml"`): the bins build, then `cargo test --locked --no-fail-fast -p coagent-daemon`, then `cargo fmt --all --check` and `cargo clippy --workspace --all-targets --locked -- -D warnings`; print each one's exit code.
```

**FX3. Step 6 says "Before EACH" run, against SUPERSEDED's "ONCE for this round".**
Order line 12: "Whole daemon suite green twice": ONCE for this round (step 6)". Step 6 opens "Runs on the final head. Before EACH:", which reads as more than one run (the brief's line 65 wording, "Before each run"). Friday's ruling is one run.

OLD
```
6. Runs on the final head. Before EACH:
```
NEW
```
6. ONE run on the final head (the suite, fmt and clippy in one `bash -c`). Before it:
```

**FX4. The fenced text in step 4 carries this list's 3-space indent; the seat could copy it or compare with it.**
In the order file the BACKLOG line (order:26) starts with 3 spaces, and the comment lines (order:30-32, :36-39) with 27 spaces; engine.rs:2812-2814 at `981b3dd` have 24 (`awk` length of the leading spaces: 27 in the order, 24 in the file; after stripping 3 spaces the OLD block equals engine.rs:2812-2814 byte for byte, `cmp` rc 0). A seat that compares the raw bytes finds "not exactly as below" and skips 4(b); one that pastes them appends a BACKLOG line indented 3 (a nested item under :2137) or a comment rustfmt may reindent. BACKLOG at `981b3dd` has no line starting `   - ` (count 0) and 330 starting `- [ ]`.

OLD
```
exactly this one line at the end, no other line changed:
```
NEW
```
exactly this one line at the end, no other line changed; it starts at column 1 with `- [ ]` (the 3 spaces before every line of the fenced blocks in this step are this list's indent, not text: in engine.rs the comment lines have 24 spaces before `//`):
```

**FX5. The NEW comment is not true of the code in one case: a later write in the same life drops the entry from the file.**
`save_dead_codes` (engine.rs:2508-2519 at `981b3dd`) writes `self.dead_codes`, the memory list, whole. After :2811 removes the nameplate from memory, the next successful write in that life (a later code's mark, engine.rs:2611, or another link's clear, :2815) rewrites the file without it. So "the file keeps it, so after a restart the code is refused" holds only for a restart before such a write. This is the same over-statement ADDENDUM-2 item 4 had the seat correct in DAEMON.md:321 (STATUS_PAIR_RESTART.md:62). NEW lines measured: 98, 96, 96, 97, 68 columns with the 24-space indent (rustfmt max 100); the words grep (brief line 59 pattern) over the five lines joined: 0 hits; control "a restart of CoAgent forgets that the code failed": 1 hit. The first comment line (order:36, identical to order:30) is left out of OLD so OLD occurs once.

OLD
```
                           // is logged only and the link stands: memory no longer holds the entry,
                           // so this life lets the code run; the file keeps it, so after a restart
                           // the code is refused until that entry's end (longer, never shorter).
```
NEW
```
                           // is logged only and the link stands: memory no longer holds the entry,
                           // so this life lets the code run; the file keeps it until a later write
                           // in this life succeeds, so a restart before then refuses the code until
                           // that entry's end (longer, never shorter).
```

**FX6a. BACKLOG line: "leaves every test green" says more than the check ran (M-1).**
Verdict:33 "Each was run with `--test pc_code --lib`"; verdict:42 "k1 ... SURVIVES (lib 46 ok, pc_code 18 ok)". The whole suite was not run on k1 (verdict:9 and :78 use "every test green" loosely). An append-only line should say what was run.

OLD
```
`(np, t0 + PAIRING_TIMEOUT)` leaves every test green
```
NEW
```
`(np, t0 + PAIRING_TIMEOUT)` leaves the lib and `pc_code` tests green
```

**FX6b. The same for M-2.**
Verdict:43 "k2 ... SURVIVES (lib 46 ok, pc_code 18 ok)".

OLD
```
`(*np, PAIRING_TIMEOUT)` leaves every test green
```
NEW
```
`(*np, PAIRING_TIMEOUT)` leaves the lib and `pc_code` tests green
```

**FX7. "Brief line 70 whole" contradicts SUPERSEDED, which lifts line 70's "no merge of main on your own" for this round.**
Brief R2 line 70: "No landing, no merge of main on your own, nothing on the PC, ..."; order:8 supersedes that clause.

OLD
```
- Brief line 70 whole:
```
NEW
```
- Brief line 70 (its merge clause aside, superseded above):
```

## NOTES
- N1. No conflict, confirmed by a trial merge: bare clone in my scratchpad (`git clone -q --bare --no-local <repo> <scratch>/sr4/rep.git`; nothing written to the repo), `git merge-tree --write-tree --name-only fcfe303… 981b3dd…` printed one line `e30d18261c85628fda875c05de03dac07c588a08`, rc 0 (the drafter got the same tree). On e30d182: `diff --name-only 981b3dd… e30d182` = 7 lines (main's), `diff --name-only fcfe303… e30d182` = the lane's 5; engine.rs at e30d182 equals engine.rs at 981b3dd (`cmp` rc 0), so main's side moves none of :466, :2514, :2808-2817. No positive control of my own for merge-tree (the drafter's hooks.nsh control, FOR-FRIDAY:44, is one).
- N2. The BACKLOG line's shape: the file's open items are `- [ ] <title>` with indented `- Where:`/`- Symptom:` sub-lines (BACKLOG:2110-2135); this is one flat line. Friday ruled one line; it trips neither the append-only rule (a new last line, the file ends in `0a`, 2137 lines) nor the words grep (0 hits over the line; control 1 hit).
- N3. "assert that the code runs (`code refused by the relay …`)" reads as a contradiction to a cold reader, but it is the verdict's own (verdict:78 "assert the code runs (CODE_REFUSED)") and true: running means going to the relay instead of being refused DEAD; `CODE_REFUSED` = "code refused by the relay (used, expired or unknown)" (pc_code.rs:34 at `981b3dd`). Friday may add "(not DEAD)" after it; not needed.
- N4. Brief line 62 bars "name, path, card id or code word in a committed file or message". The BACKLOG line names `981b3dd`, "lane PAIR-RESTART" and M-1/M-2; the merge's default message (`--no-edit`) will name the branch `pair-restart`. Precedent: the lane's own BACKLOG:2137 ("Correction (PAIR-RESTART, …)") passed the check's scope review, and main's `fcfe303` message names `pc-uninstall-guard`. No card id appears. Accept knowingly.
- N5. If 4(b)'s re-read finds the lines changed, the commit holds one file, while the order expects `diff --stat` "2 files". The "say so in STATUS" covers it; the seat should not STOP on that count.
- N6. The order says "step 3 proves your three code and test files are unchanged by the merge" (order:12, :46); step 4 then edits engine.rs, comment only, proven by its `diff -U0`. Consistent; no red or mutant run is owed for a comment.
- N7. Expected figures, REASONED, NOT pass conditions (the order words them as "will change … report the new figures", which is right): 86 `test result: ok` lines, 395 passed, 0 failed, 2 ignored; pc_code 18, dn_help 4 (3 at c2f59eb, 4 at fcfe303 by `grep -c -E '#\[(tokio::)?test'`), redirect_check 15 (new, `#![cfg(unix)]`), win_redirect_check 0 (new, line 1 `#![cfg(windows)]`, read), lib 46 (verdict:42). `git diff --name-status c2f59eb fcfe303`: the two `A` test files are exactly the two new binaries; main adds no `#[test]` in daemon `src` (count 0).
- N8. Disk and load at my read (19:4x): `df -g` 21 GiB free on /System/Volumes/Data (/private/tmp), 19 on /Volumes/Laptop-DEV; `heavy_runs.sh` printed 0. Above both floors for one run.
- N9. The seat's launch rule is stricter than the order's last line: STATUS:45 "My launch prompt says no prompt line is an instruction unless it names the brief (…_PAIR-RESTART_brief_R2.md)", while the order (:58) also accepts "an addendum in Friday's briefs_drafts". Every prompt line Friday sends this seat (the pointer, any STOP answer) should name brief R2, as STATUS:50's accepted answer did.

## CHECKED AND FOUND RIGHT (at source)
- `git -C <repo> cat-file -t` fcfe303… and 981b3dd…: `commit`, `commit`. `merge-base 981b3dd… fcfe303…` = `c2f59eb8d130cb592ea3a9e8f101737b1141abdb`. `diff --name-only c2f59eb <H>` = BACKLOG.md, engine.rs, store.rs, tests/pc_code.rs, docs/DAEMON.md (5); `diff --name-only c2f59eb <M>` = the order's 7 exactly; no path in both. Local `refs/remotes/origin/pair-restart` = 981b3dd…, `origin/main` = fcfe303… (a local read, not ls-remote).
- Worktree `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/pair-restart` exists; `rev-parse HEAD` = 981b3dd53dd746a171121f883dc5cc9bf86df389; branch `pair-restart`; `status --porcelain | wc -l` = 0.
- Step 3 lists and the scope check with `M...HEAD`: at the final head `M` is an ancestor, so `M...HEAD` = the lane's 5 (+ nothing from step 4, which touches BACKLOG.md and engine.rs); the grep prints nothing; the datadir.rs control prints it. STOP conditions in steps 1-3 and 6 are each a comparison the seat can make from its own output.
- engine.rs at 981b3dd: :466 `.map(|(np, left)| (np, t0 + Duration::from_secs(left)))`, :2514 `.map(|(np, until)| (*np, *until - t))`, :2811 the clear, :2812-2814 the OLD comment (byte for byte after the list indent, FX4), :2815-2817 the write and its log. The order's quotes `(np, t0 + Duration::from_secs(left))` and `(*np, *until - t)` are exact substrings; the mutants match verdict:42-43 / :78-79.
- Words grep (brief line 59 pattern) at the merged tree e30d182: BACKLOG.md:2070, :2073, :2117, :2137, as_activity_follows_watch.rs:657, gate_return_r2.rs:315, exactly step 5's list. The new BACKLOG line and both the order's and FX5's comment: 0 hits.
- The eleven test names: store.rs:1081, :1112, :1163, :1183 (`dead_codes_*`, lib unit tests, printed as `store::tests::…`); pc_code.rs:1339, :1344, :1355, :1442, :1488, :1211, :1016. Binaries `dn_help`, `redirect_check`, `win_redirect_check` exist at fcfe303; `pc_code` at both.
- Brief citations: line 11 (no merge; Friday orders it), 12 (stop line), 59 (BACKLOG append only, words grep), 62 (Files CLOSED; no name in commits), 63 (folders), 64 (scope check), 65 (heavy runs, floors, B), 66 (literals; "twice"), 67 (no cfg(windows), no Windows type-check), 70 (NOT in this lane): each says what the order says. ADDENDUM-1 line 12 (no removal, network rule, last line), ADDENDUM-2 line 17 and fault A/B: as cited. Q1 is the only STOP used (STATUS:49), so "Q1 is used" is right.
- Step 7 and the ready line: order:1, :48-50 and the STOP shapes agree; with FX1 nothing left in the brief or addenda orders another last line.

## FOR FRIDAY
Pointer line (177 characters; it names brief R2 first, the form the seat's launch rule demands, STATUS:45 and the accepted answer at STATUS:50 "ANSWERED 18:50 by a prompt line naming the brief R2"):

Brief 2026-12-07_coagent_PAIR-RESTART_brief_R2.md: read whole and do its ADDENDUM-4, 2026-12-07_coagent_PAIR-RESTART_ADDENDUM-4_merge-main-fcfe303.md, in Friday's briefs_drafts.

From the drafter's notes (`…_ADDENDUM-4_FOR-FRIDAY.md`), what you have not read:
- Its first line: "OPEN CHOICES 2, CONFLICTS 0, UNVERIFIED 4". SLOT 1 (twice vs once) is decided in the order as "once". SLOT 2: brief R2 does NOT word "no model runs" or "loopback only"; the drafter's grep for `loopback|network|model|removal` over R2 and ADDENDUM-1/2/3 hit only R2:20, R2:55 and ADDENDUM-1:12 ("no removal, network rule"), which names rules the R2 file does not hold. The drafter thinks they live in the seat's LAUNCH PROMPT, which it never saw (nor did I). The order carries them only by reference ("ADDENDUM-1 line 12"). If you want them binding in words, copy them from the launch prompt; the order's network use is `ls-remote` twice and one push, as in the lane's earlier rounds.
- UNVERIFIED (its own list): (1) the merged tree builds, passes, is fmt/clippy clean: no cargo was run by it or by me; (2) the figures 86 / 395 / 2 ignored and per-binary counts (my N7 agrees by the same reasoning); (3) that rustfmt leaves the new comment unchanged (REASONED: rustfmt does not reflow comments by default); (4) remote state as of its one ls-remote, and the worktree porcelain read had no positive control.
- Its merge-tree in the coagent repo was refused by its hook; it used a scratch bare clone, as I did. It found main's dn_help test `run_and_main_both_call_the_gate_rule` reads `src("engine.rs")` (dn_help.rs:163): a lane-file reader from main's side, green at 981b3dd before the merge; it runs in the merged suite and must stay green.
- It proposed (not in the order) a rule for append-only conflicts: keep both sides' appended lines verbatim, main's first. Not needed here: no conflict is possible from these heads.
- Its offer for N-1 if you prefer zero engine.rs edits: delete 4(b) and add to the BACKLOG line "; and the comment at engine.rs:2812-2814 is true of the file only (memory is cleared at :2811, so the code runs again in that life)".

Can the order go: yes, once FX1-FX7 are applied; nothing in it blocks.

## WHAT I READ
Whole: the order (58 lines); the drafter's FOR-FRIDAY notes (56); brief R2 (75); ADDENDUM-1 (12), -2 (17), -3 (5); the verdict (105); STATUS_PAIR_RESTART.md (85); PC-UNINSTALL-GUARD ADDENDUM-4 main-c2f59eb (39) and its second-reader findings (56).
In part, at source: engine.rs at 981b3dd lines 455-470, 2505-2525, 2795-2822 (and equal to the merged tree's); BACKLOG.md at 981b3dd lines 2110-2137 (cut at 200 columns) and its last byte; win_redirect_check.rs and redirect_check.rs at fcfe303 first lines; `git grep` for the eleven test fns, `CODE_REFUSED`, `save_dead_codes()`; name lists and name-status by `git diff`; `ls-tree` of the daemon tests at c2f59eb and fcfe303; the c2f59eb daemon Cargo.toml `[[test]]` block.
Not read: the `_DRAFT` order, the seat's launch prompt, STATUS_QA_PAIR_RESTART.md, CLARIFICATIONS.md. No cargo run; nothing written outside my scratchpad and this file.
