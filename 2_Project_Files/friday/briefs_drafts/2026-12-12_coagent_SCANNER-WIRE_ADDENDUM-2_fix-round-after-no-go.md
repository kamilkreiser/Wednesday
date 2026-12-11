From Friday, Sat 2026-12-12 04:36 AEDT. Seat SCANNER-WIRE only. ADDENDUM-2 to your brief `2026-12-11_coagent_SCANNER-WIRE_brief.md`: main taken in, then the fix round after the check's NO GO at d6ffb56. READ WHOLE.

You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_SCANNER_WIRE.md`) under a new heading `## ADDENDUM-2 (main in, then the fix round after the NO GO)`, last line `IN PROGRESS: ADDENDUM-2 <what>` while you work. ADDENDUM-1 stands. Your brief's OWNED and FORBIDDEN lists (section 4), the STOP rule, sections 5 to 8 and both RULED sections bind you, except where this order changes a named line. Where this order is wrong about the code, the code wins and you say so in STATUS. Your context may have been compacted since your READY: first re-read whole your brief, ADDENDUM-1, this file and your STATUS, and say in STATUS that you did.

Tags: [READ path:n] = Friday's drafter printed that line at `H` with `git show` (not re-read by Friday herself). [V:n] = line n of the verdict (a CLAIM until you see it). [CNT] = counted by the drafter with Python `str.count` over the blob at `H` (`git show`). [DR] = the drafter's reasoning, unrun: confirm it. [SR-CNT] = re-counted by a second reader the same way, at `H`, with the same result. Friday built and ran nothing.

`H` = `d6ffb56deb8136016c224a365ad31d42b507e5bc` (your head, the one checked). `D` = `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (your base). `M` = `fc59c31c648cbfaf0d3c1846ca25af8904edc860` (main; lane PAIR-HARDEN landed on it today). `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire'`. Write SHAs in full; in zsh write `"${H}:path"` with braces (a bare `$H:c…` is read as a modifier). `X` = the merge commit Item 1 makes. `<sw2>` = a NEW folder `/private/tmp/sw2-<6 hex>` (exactly 23 bytes long: test socket paths are built under it, see "Where your builds go"); `ls /private/tmp` before you make it and quote the check that the name is not there.

The spaces inside the code blocks below are not the file's: each block says the indent of its lines in the file, and `cargo fmt -p coagent-daemon` (never `cargo fmt --all`) sets the rest. Never `cd`: every cargo command runs as `bash -c ". '<wt>/scripts/env.sh' && cargo <args> --manifest-path '<wt>/Cargo.toml' …"` (or with `--manifest-path` placed where cargo takes it), with `COAGENT_TOOLS` and `CARGO_TARGET_DIR` exported as "Where your builds go" says.

**Where this order departs from your brief (each binds over the brief line it names):** (1) brief section 5 "If `origin/main` moves after your cut, do NOT merge it in": this IS the merge-in addendum that line promises; Item 1 takes `M` in before any fix. (2) Section 6's scope line `git diff --name-only <base>...HEAD` reads `git diff --name-only M HEAD` (two dots) after the merge; the three-dot form from `D` would list main's 37 paths. The same base change holds for section 6's `Cargo.lock` line: against `M`, exactly one added line. (3) Section 4's tree id for `apps` is compared with `M`'s, `621de82c90f1d3c93d1d4e62c86b904b8ad03343`, not `D`'s `d23bcdee…` (main changed `apps/desktop`); `crates/coagent-scanner` and `crates/coagent-policy` stay `D`'s ids (equal at `M`, [READ `git rev-parse`]). (4) Section 6's BACKLOG rule reads: `M`'s `BACKLOG.md` is a byte prefix of the head's. (5) Item 3's closed test list gains two tests and Item 4's closed red list gains two variants and two rows (Items 2 and 3 here). (6) Section 5's heavy-run gate ("count … with `heavy_runs.sh` … Start at 0, 1 or 2; at 3 or more wait") is replaced by the slot rule under Closing; section 5's "STATUS every 20 minutes … with the heavy-job count you read" carries the last load read instead. (7) Final (b) to (e) are replaced by Closing; Final (a), (f), (g) stand as Closing says. (8) The red script whole runs at most twice in this round, counted afresh. (9) Item 4's sentence carries no date (section 5's `date +%F` rule then needs none). (10) Section 5's "Fixtures … scratch, harness copies and planted copies under `coagent/tools/tmp/sw/<6 hex>/`": this round's build target, toolchain links, test run folders, red-script logs and helpers go under `<sw2>` on the system disk instead (ADDENDUM-1 item 4 already lets the target go there). (11) Ruling R2's "`build.rs` … append-only": Items 2 (b) and 3 (b) insert two lines inside your own `SW_RED` list, before its `];`, not at the file's end; no existing line of `build.rs` changes. (12) Section 3's CLOSED work list gains this order's Items 1 to 5; Items 4 and 5 edit two of your own Item 5 sentences in `docs/DAEMON.md` (the "Measured" parenthesis and the `sw_g` row's red cell) and add two table rows. (13) A disk floor the brief does not have (Closing, slot rule). Nothing else of the brief changes.

STOP labels: your brief names Q1 to Q5; your STATUS raised none. This order adds four, and nothing else: **Q6** = the merge-in (Item 1) differs from what it names; **Q7** = an item cannot be done as written (an anchor count other than 1, a compile error that survives fixing the Rust with every named assertion kept, a path outside Scope, origin's `scanner-wire` not at `H` at the first read, a Closing (a) invariant unlike the one named, a disk read below the floor, a run budget spent); **Q8** = a new red row is not RED as this order names it, or an older row not RED; **Q9** = a test, new or old, is red at your plain new head (in (p1) or in Closing (c)'s final clean run), or clippy reports a line this round did not write and main did not change. Each label fires once for each cause (write the cause on the line above the STOP line); the same cause met again after an answer: `STOP Q<n> AGAIN`, and wait. A different cause under a label already answered is a new `STOP Q<n>` with its new cause named.

## Why
The independent check returned `VERDICT: NO GO — head d6ffb56…`: `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_SCANNER_WIRE_verdict.md`. Read its BLUF, (M), (T2), (G), both Findings sections and "Merge readiness" (you may read all of it). The mutants' exact edits are beside it in `gate_scanner_wire_tests/M/` (`X-7.diff`, `X-8.diff`, and the logs `X-7_confirm.log`, `X-8_confirm_compare.txt`). Copy nothing of them into a committed file.
The code at `H` behaves as ruled on everything the check sent [V:8, V:151]. What blocks is two tests that do not exist: NO GO (N2) twice [V:137-138]. X-7: a scanner panic on ONE of several texts, caught per text, drops that text and lets the rest decide, giving `Some(false)` where `H` gives `None`; the only panic test (`gate.rs:715`) panics on every text [V:69]. X-8: only the first 1 000 bytes of a text under the bound are scanned; no test puts a shape past byte 1 000 [V:70]. The verdict's readiness line: "After the two test fixes (and the Minor doc fix), a re-check needs only (M) X-7/X-8 and (T1)/(T2) again" [V:151].

## Where your builds go (read before Item 1)
- Every cargo command of this round, the red script included, runs with `CARGO_TARGET_DIR=<sw2>/target` and `COAGENT_TOOLS=<sw2>/tools`, both exported in the same command. Without them `scripts/env.sh` falls back to `$COAGENT_TOOLS/target/workspace` under `coagent/tools` on the project drive [READ `scripts/env.sh` at `H`], a target other seats build in, and the red script writes its row logs to the shared `coagent/tools/tmp/m1-daemon-red/` [READ `red-controls-daemon.sh:12-17`].
- Make `<sw2>/tools` with exactly two symbolic links, `<sw2>/tools/cargo` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo'` and `<sw2>/tools/rustup` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/rustup'` (the check's method: `STATUS_QA_SCANNER_WIRE.md:16`, `:372`); quote `ls -la <sw2>/tools`. The tests then make their run folders under `<sw2>/tools/tmp/` (`p1p_support/mod.rs:31-32`, `:113-114` [READ]) and the red script its logs under `<sw2>/tools/tmp/m1-daemon-red/`, written by you alone.
- Socket paths: the check's folder of 30 bytes gave a longest socket of 73 bytes [V:19]; `<sw2>/tools` is 29 bytes, so yours stay under the 104-byte limit [REASONED]. A test that fails naming a socket path too long: `STOP Q7`.
- Before every heavy run, read `df -g /Volumes/Laptop-DEV /private/tmp` with the load reads and quote it. Either volume below **6 GiB** available (the coordinator's floor; your brief has none: departure 13): do not start; `STOP Q7: disk <volume> <n> GiB, below 6`. The drive held about 13 GiB free at the second reader's read; other seats build there.

## Item 1. Main in: one merge commit, before any fix (standing ruling)
The drafter's facts, by read verbs [SR-CNT for each]: `git merge-base H M` = `D`; `git rev-list --count D..H` = 2, `D..M` = 13; `git ls-remote origin main scanner-wire` printed `M` and `H` [READ]. Paths changed on both sides since `D`, by `comm -12` of the two sorted `git diff --name-only` lists: `BACKLOG.md` only (lane 9 paths, main 37). `Cargo.lock` (root) is the lane's alone; main changed `apps/desktop/Cargo.lock` only. None of the 24 protected paths of section 4 is among main's 37 (by `grep -c -x -F -f`: 0; method control, `BACKLOG.md` against main's list: 1).
A git command of Item 1 that fails in a way not named in this item: quote its lines whole, `STOP Q6`; do not retry, abort, reset or force.
- A1. Quote `git -C <wt> ls-remote origin main scanner-wire`. Main not `M`: `STOP Q6: main is <sha>, not fc59c31c; take in which?`. Origin's `scanner-wire` or `git -C <wt> rev-parse HEAD` not `H`, or `git -C <wt> rev-parse --abbrev-ref HEAD` not `scanner-wire`: `STOP Q7: <what differs>`. `git --no-optional-locks -C <wt> status --porcelain` prints a line: `STOP Q6: the worktree is not clean (quoted)`. Every one as named: go on to A2.
- A2. `git -C <wt> cat-file -t fc59c31c648cbfaf0d3c1846ca25af8904edc860` must print `commit`; if not, ONE `git -C <wt> fetch origin`, then the same `cat-file`; still not `commit`: `STOP Q6`. Then exactly `git -C <wt> merge --no-ff --no-edit fc59c31c648cbfaf0d3c1846ca25af8904edc860`: no rebase, no force, not through a local `main`. Then `git -C <wt> diff --name-only --diff-filter=U`, quoted.
- A3. Resolve `BACKLOG.md` by program, keeping both sides, main's file first, then the bytes your lane added after its base (`D`'s file is 426 922 bytes; `H`'s 429 842; `M`'s 431 842 [CNT, `len` of each blob; SR-CNT by `wc -c`]; `D`'s file is a byte prefix of both `H`'s and `M`'s [CNT, `startswith`; control: `D` with one byte flipped is not a prefix of `H`'s]). First, before any rewrite, in this order: `mkdir -p <sw2>/merge`; copy the conflicted `<wt>/BACKLOG.md` to `<sw2>/merge/BACKLOG.conflicted`; run the marker grep below over that copy and quote its count (nonzero: the control). Then the rewrite:
  ```
  { git -C <wt> show fc59c31c648cbfaf0d3c1846ca25af8904edc860:BACKLOG.md; git -C <wt> show d6ffb56deb8136016c224a365ad31d42b507e5bc:BACKLOG.md | tail -c +426923; } > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire/BACKLOG.md'
  ```
  Each proof quoted (output, or "no output" for a silent `cmp`): `wc -c` prints 434762; `git -C <wt> hash-object BACKLOG.md` (no `-w`) prints `f28438ab9892e4f5ea75f1aac906b96ff511c293` [the drafter's computed blob id of `M` + the lane's 2 920 bytes, 16 lines; a second reader rebuilt it by another method (`M`'s file followed by `H`'s lines after `D`'s 2 267 lines: 2 304 lines, 434 762 bytes) and got the same id; REASONED, no merge was run]; `head -c 431842 <file> | cmp - <(git -C <wt> show fc59c31c…:BACKLOG.md)` silent; `tail -c +431843 <file> | cmp - <(git -C <wt> show d6ffb56d…:BACKLOG.md | tail -c +426923)` silent; `head -c 426922 <file> | cmp - <(git -C <wt> show d3f9f3fc…:BACKLOG.md)` silent; control: `head -c 431842 <file> | cmp - <(git -C <wt> show d6ffb56d…:BACKLOG.md)` prints a difference. Marker grep `/usr/bin/grep -c -E '^(<<<<<<<|=======$|>>>>>>>)' <file>` prints 0 (0 also in `D`'s, `H`'s and `M`'s files, so no base line can raise it [SR-CNT]); if the merge did not conflict, say so and give the control on a scratch copy holding one planted `<<<<<<<` line. Then `git -C <wt> add BACKLOG.md` and `git -C <wt> commit --no-edit` (git's `# Conflicts:` lines stay in the message; the byte scan covers it).
- A4. Proofs at the merge commit, quoted: `git -C <wt> log -1 --format='%H %P'`: parents `H` then `M`. `git -C <wt> rev-parse 'HEAD^{tree}'` prints `cb12bd54ed88567a942e4607dff1b07112f84b90` [the drafter's computed tree: `M`'s tree with the lane's 8 other paths taken from `H` and `BACKLOG.md` as A3; computed by a read-only helper whose two controls held: `M`'s own tree recomputed equal to `73cbfea1…`, and `D`'s tree with the lane's 9 paths equal to `H`'s `a33de55d…`; a second reader's own helper gave the same id two ways (`M` plus the lane's paths; `H` plus main's paths), its controls `M`'s and `H`'s real trees; REASONED]. `git -C <wt> diff --name-only M HEAD` prints exactly the 9 paths of `git diff --name-only D H` (`cmp` of the two lists silent); `git -C <wt> diff --name-only H HEAD` prints exactly the 37 paths of `git diff --name-only D M` (`cmp` silent). `git --no-optional-locks -C <wt> status --porcelain` prints no line.
- A5. Push nothing yet. STATUS: the merge commit's full SHA, then `IN PROGRESS: ADDENDUM-2 main in; fixes under way`.
- No build or test between the merge and Item 2. Main's commits since the check's trial merge (`82617ae..fc59c31c`, 8 commits) changed `crates/coagent-crypto/**` (its `build.rs`, four `src` files, two tests) and `crates/coagent-proto/src/handshake.rs` [SR-CNT, `git diff --name-only`], and the daemon depends on both crates (`M:crates/coagent-daemon/Cargo.toml:23-24`, `coagent-proto`, `coagent-crypto` [READ]). The check's merged-tree run was with `82617ae` [V:122], so no run yet holds main's crypto and proto changes beside your code: Closing (c) is the first.
What each result means (one sentence applies to each; nothing else decides it):
- M0. A1 to A4 each print what they name: go on to Item 2.
- M1. A2's `--diff-filter=U` prints exactly `BACKLOG.md`: the expected conflict; A3 applies.
- M2. A2's merge ends with no conflict at all: commit as git made it; A3's file proofs are run on the committed `BACKLOG.md` (no `add`, no new commit); `hash-object` not `f28438ab…`: `STOP Q6: BACKLOG merged by git as <id>; resolve how?`.
- M3. A2 lists any path other than `BACKLOG.md` as conflicted: `STOP Q6: conflict in <each path>; resolve how?`; do not resolve, abort or commit.
- M4. Any A3 or A4 figure unlike the one named (size, blob id, a `cmp` that prints, a marker count, a control that does not fire, parents, tree id, a path list, a porcelain line): both values in STATUS, `STOP Q6: <figure> is <value>, not <named>`; no push.

## Item 2. X-7: a panic on ONE text is "not scanned" (verdict finding 1 [V:137]; (M) row X-7 [V:66, V:69])
- Fault: `share_verdict` catches a panic around the scan of ALL texts (`gate.rs:579-600` [READ]); a per-text catch that drops the panicking text survives every lane test, because `sw_scanner_panic_is_unscanned` (`gate.rs:715-719` [READ]) passes a scan that panics on every text.
- Code, four parts:
  - (a) Red variant in `crates/coagent-daemon/src/gate.rs`, inside `share_verdict`, inserted immediately BEFORE the anchor line `    let scanned = std::panic::catch_unwind(|| {` (count **1** [CNT] [SR-CNT]):
    ```
    // RED CONTROL `sw_panic_drops_text`: the broken variant catches a panic per text, drops the
    // text that panicked and lets the other texts decide.
    if cfg!(coagent_red = "sw_panic_drops_text") {
        let flags: Vec<bool> = texts
            .iter()
            .filter_map(|s| {
                std::panic::catch_unwind(|| !matches!(scan(s), ScanVerdict::Clean)).ok()
            })
            .collect();
        return if flags.is_empty() { None } else { Some(flags.iter().any(|f| *f)) };
    }
    ```
    (Four spaces of indent before `// RED CONTROL` and `if` in the file, as the anchor line has; `cargo fmt` decides the rest.) Keep the closure variable `s`: written `t`, the block would hold a second `scan(t)`, the X-8 anchor of the check (FOR THE CHECK BRIEF).
  - (b) `crates/coagent-daemon/build.rs`: `"sw_panic_drops_text",` added as a new line inside `SW_RED`, after `    "sw_nonstring_skipped",` and before its `];` (anchor `    "sw_nonstring_skipped",\n];\n`, count **1** [CNT] [SR-CNT]); no other line of `build.rs` changes (the `SW_RED` block's `rustc-check-cfg` then names the value, so `cfg!` raises no `unexpected_cfgs`) [DR] (departure 11).
  - (c) New unit test in `gate.rs`'s `mod tests`, inserted immediately BEFORE the anchor line `    /// The coordinator's ruling R1 as a table, with the real scanner (fixtures built at run time).` (count **1** [CNT] [SR-CNT]), so it sits after `sw_scanner_panic_is_unscanned`. The scan parameter is a `fn` pointer (`scan: fn(&str) -> ScanVerdict`, `gate.rs:555` [READ]), so the fake cannot capture state: it panics on the one text that holds a marker word.
    ```
        const PANIC_MARK: &str = "kaboom";

        fn scan_panics_on_the_marked_text(t: &str) -> ScanVerdict {
            if t.contains(PANIC_MARK) {
                panic!("a scanner failure on one text (test)")
            }
            coagent_scanner::scan(t)
        }

        /// Item 3 (i), each text: a scanner panic on ONE of several texts is "not scanned" (`None`),
        /// wherever that text stands and whether it is clean or flagged; the other texts never decide.
        /// Opposite in the same rows: the same inputs with the real scanner give `Some(false)` (all
        /// clean) and `Some(true)` (the flagged row). Keys are in name order (`kind`, `re`, `text`).
        #[test]
        fn sw_scanner_panic_on_one_text_is_unscanned() {
            use serde_json::json;
            let long = format!("{}{}", "a7", "b".repeat(28)); // a run of 30 with a letter and a digit
            let flagged = format!("{PANIC_MARK} {long}");
            assert_ne!(coagent_scanner::scan(&flagged), ScanVerdict::Clean, "fixture is flagged");
            let m = format!("{PANIC_MARK} now");
            let rows: Vec<(&str, serde_json::Value, Option<bool>)> = vec![
                ("the first text", json!({"kind": m, "re": "the plan", "text": "the build is green"}), Some(false)),
                ("the middle text", json!({"kind": "chat", "re": m, "text": "the build is green"}), Some(false)),
                ("the last text", json!({"kind": "chat", "re": "the plan", "text": m}), Some(false)),
                ("the flagged text", json!({"kind": "chat", "re": "the plan", "text": flagged}), Some(true)),
            ];
            for (at, input, real) in rows {
                assert_eq!(share_verdict(&input, coagent_scanner::scan), real, "opposite, panic on {at}: {input}");
                assert_eq!(share_verdict(&input, scan_panics_on_the_marked_text), None, "a panic on {at} is not scanned: {input}");
            }
        }
    ```
    (In the file, `const`, `fn`, `///` and `#[test]` stand at 4 spaces, as the other items of `mod tests`.) (The sketch is [DR], not compiled. Format it with `cargo fmt -p coagent-daemon` (never `cargo fmt --all`: it would reformat main's files). Where it does not compile as written, fix the Rust, keep every named assertion, its message and the row order, and say what you changed in STATUS.)
  - (d) Red row appended in `scripts/red-controls-daemon.sh` right after the SW-7 row and before the closing `)` (anchor: the SW-7 row line plus `\n)\n`, count **1** [CNT] [SR-CNT]), in the rows' format:
    `  "COAGENT_RED_SW|sw_panic_drops_text|coagent-daemon|lib|gate::tests::sw_scanner_panic_on_one_text_is_unscanned|SW-8"`
- Expected under the row [DR]: the opposite assertion of the first row passes (the real scanner never panics), then the test fails at `"a panic on the first text is not scanned"` with `left: Some(false)`, `right: None`. Before that assertion's `panicked at` line, the log holds the fake's own panic: `panicked at crates/coagent-daemon/src/gate.rs:<the fake's line>` with the message `a scanner failure on one text (test)` (the red variant catches it and goes on), as SW-6's row log does [V:117]. That line is expected and is not the failure: the failure is the first `panicked at` whose message is not the fake's. `sw_scanner_panic_is_unscanned` stays green (every text panics, so the variant's `flags` is empty and it answers `None`), and so does the R1 table (real scanner).

## Item 3. X-8: the whole decoded string is scanned, not its start (verdict finding 2 [V:138]; (M) row X-8 [V:67, V:70])
- Fault: `gate.rs:588` `scan(t)` [READ] can scan only the first 1 000 bytes of a text under the bound and every lane test stays green: `sw_b` fixtures are short, `sw_c1` is clean, `sw_c2` is over the bound [V:138].
- Code, four parts:
  - (a) Red variant in `share_verdict`: replace the three lines (anchor, count **1** [CNT] [SR-CNT]; 16, 20 and 16 spaces of indent):
    ```
                    } else {
                        scan(t)
                    };
    ```
    with:
    ```
                    } else if cfg!(coagent_red = "sw_scans_prefix")
                        && t.len() <= coagent_scanner::MAX_SCAN_BYTES
                    {
                        // RED CONTROL `sw_scans_prefix`: the broken variant scans only the first 1 000
                        // bytes of a text under the bound.
                        let mut e = t.len().min(1000);
                        while !t.is_char_boundary(e) {
                            e -= 1;
                        }
                        scan(&t[..e])
                    } else {
                        scan(t)
                    };
    ```
    (In the file, `} else if` and the last `} else {` and `};` stand at 16 spaces, `scan(t)` at 20, as at `H`; `cargo fmt -p coagent-daemon` decides the rest. The line `                    scan(t)` must stay exactly once in the file: (p3).)
  - (b) `build.rs`: `"sw_scans_prefix",` added inside `SW_RED` after Item 2's line, before `];` (departure 11).
  - (c) New test in `crates/coagent-daemon/tests/sw_scan.rs`, inserted immediately BEFORE the anchor line `// ---- (c) the bound ----` (count **1** [CNT] [SR-CNT]), so it follows `sw_b_each_family_is_asked_at_t3`; it uses the file's own `Gated`, `call`, `family_texts`, `words`, `clean_of_len`, `assert_t2`, `assert_t3` [READ :26-195, :248-261]. Its opposite is in the same test, first at each offset (your brief Item 3: "each with its opposite case in the same test") (the coordinator's ruling O-3; all ten families at both offsets, ruling O-4):
    ```
    /// (b) deep: each family's shape after 1 000 and after 60 000 clean bytes, in one text under
    /// `MAX_SCAN_BYTES`, is asked at T3: the whole decoded string is scanned, not its start. Opposite,
    /// first at each offset: the same clean bytes followed by clean words are asked at T2.
    #[test]
    fn sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3() {
        let g = Gated::new("sw_b3");
        for at in [1_000usize, 60_000] {
            let prefix = clean_of_len(at);
            assert_eq!(scan(&prefix), Verdict::Clean, "the first {at} bytes are clean");
            let twin = format!("{prefix}\n{}", words(4));
            assert_eq!(scan(&twin), Verdict::Clean, "the twin is clean");
            let a = g.decide("default", SEND, call("chat", None, None, &twin));
            assert_t2(&format!("clean words after {at} clean bytes"), &a, SEND);
            for (kind_f, shape) in family_texts() {
                let full = format!("{prefix}\n{shape}");
                assert!(full.len() <= MAX_SCAN_BYTES, "under the bound: {}", full.len());
                assert!(scan(&full).names(kind_f), "the whole text is flagged as {kind_f:?}");
                let a = g.decide("default", SEND, call("chat", None, None, &full));
                assert_t3(&format!("{kind_f:?} after {at} clean bytes"), &a, SEND);
            }
        }
        g.finish();
    }
    ```
    (In the file, `///`, `#[test]` and `fn` stand at column 0, as the file's other tests.) (`Gated::new("sw_b3")`: count 0 at `H`, control `Gated::new("sw_b")` 1 [CNT] [SR-CNT]; the name is written to the run folder's `TEST` file only, the folder itself is a fresh random one, `p1p_support/mod.rs:113-124` [READ]. Same compile and format note as Item 2 (c).)
  - (d) Red row appended right after Item 2's SW-8 row:
    `  "COAGENT_RED_SW|sw_scans_prefix|coagent-daemon|sw_scan|sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3|SW-9"`
- Expected under the row [DR]: at offset 1 000 the twin passes (T2), then the first family's call (`PrivateKey`) is asked T2 and the test fails in `assert_t3`'s second assertion with `PrivateKey after 1000 clean bytes: asked at T3 with the line: coagent asks: mcp__plugin_coagent_link__send (Share, T2)…`. Every other test of `sw_scan` stays green (none has a shape past byte 1 000 of a text under the bound [V:70]; `sw_c2` is over the bound, which the variant leaves whole).

## Item 4. The Minor: the "Measured" sentence names its run (verdict finding 3 [V:139]) (the coordinator's ruling O-1: name the run; no re-run)
- `docs/DAEMON.md` §8, the SCANNER-WIRE bullet (`:923-957` at `H`), old text (count **1** [CNT] [SR-CNT], line breaks as in the file, `:938-941`):
  ```
  Measured
    (`tests/sw_scan.rs`, and the lane's two-head differential over two seeds of 1 058 generated events
    each, no paired or tainted session among them): those are the only answers and activity lines that
    changed.
  ```
  New text, re-wrapped to the bullet's width (no line wider than 143 columns, the bullet's widest at `H` [CNT] [SR-CNT]), the bullet's own two-space indent kept: `Measured (`tests/sw_scan.rs`, and the lane's two-head differential over two seeds of 1 058 generated events each, run once between the base `d3f9f3f` and the lane's code commit `89d2e8b`, and not repeated at a later commit or after main was merged in; no paired or tainted session among them): those are the only answers and activity lines that changed.` (`89d2e8b0f74f3086a8b765a1e2aa2dda658060bf` is the parent of `H` and the commit that holds all the code [READ `git log`]; the base side ran at `D` and the head side at a `git archive` of `89d2e8b`, your STATUS "0 (6)" and "Section 6 differential" [READ].)
- Proof: `git -C <wt> diff X HEAD -- docs/DAEMON.md` quoted whole: Item 4's hunk and Item 5's three changes, nothing else. Anything else in it: `STOP Q7`.

## Item 5. The tests table (your brief Item 5: "The tests table … gains the `sw_*` rows") (the coordinator's ruling O-2)
In `docs/DAEMON.md`'s tests table, two rows, each inserted immediately AFTER the row named (anchors count **1** each [CNT] [SR-CNT]):
- after the row beginning `| \`sw_b_each_family_is_asked_at_t3\` |`:
  `| \`sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3\` | each family's shape after 1 000 and after 60 000 clean bytes of one text under \`MAX_SCAN_BYTES\` is asked at T3; the same clean bytes followed by clean words are asked at T2 | \`sw_scans_prefix\` |`
- after the row beginning `| \`gate::tests::sw_scanner_panic_is_unscanned\` (unit) |`:
  `| \`gate::tests::sw_scanner_panic_on_one_text_is_unscanned\` (unit) | a scan function that panics on one of three texts (the first, the middle or the last; and on the flagged one beside two clean texts) gives \`None\`; the same inputs with the real scanner give \`Some(false)\`, and \`Some(true)\` for the flagged one | \`sw_panic_drops_text\` |`
- The `sw_g` row (`:1264` at `H`, beginning `| \`sw_g_share_tool_clean_is_asked_at_t2\`, \`sw_g_share_tool_flagged_is_asked_at_t3\` |`, count 1 [SR-CNT]): its last cell `(as \`sw_a\`, \`sw_b\`)` (count 1 in the file [SR-CNT]) becomes `— (no red row names a \`sw_g\` test)`, nothing else of the row. Why: the verdict's Note 7 [V:143]: no red row names a `sw_g` test, and the reds of `sw_a` and `sw_b` do not make `sw_g` fail by name; the cell claims no red.
(Remove the backslashes: they are this file's escaping only.)
- Not in this round, by the coordinator's ruling O-2: the verdict's Notes 4, 5, 6, 8 and the rest of Note 7, and the coordinator's own R1 gaps [V:147]. No `BACKLOG.md` entry is added for them: ruling R6 allows your appends only for Item 5's named entries, so `BACKLOG.md` stays as the merge commit has it.

## Proof of Items 2 and 3 (each command and its output in STATUS, each log named)
All by hand on `<wt>` at your new head (the reds are switched by `COAGENT_RED_SW`, so no source copy is needed), with the one build folder `<sw2>/target` and `COAGENT_TOOLS=<sw2>/tools` ("Where your builds go"), named in STATUS. Every run first `cargo build --workspace --bins --locked`, then the test, both with the same `COAGENT_RED_SW` value or both without it (as the red script does); both commands' output go into ONE log file per run under `<sw2>/logs/`, named in STATUS.
- (p1) GREEN without a row: `cargo test --locked -p coagent-daemon --lib` whole and `cargo test --locked -p coagent-daemon --test sw_scan` whole. Quote the `ok` line of each new test and each `test result:` line. The log holds no line `RED CONTROL BUILD` (control: (p2)'s logs hold it).
- (p2) RED under each new row, each run exactly as the red script runs its row (`red-controls-daemon.sh` row loop: `-- --exact <test>` [READ]), never the whole binary: `COAGENT_RED_SW=sw_panic_drops_text` with `--lib -- --exact gate::tests::sw_scanner_panic_on_one_text_is_unscanned`; `COAGENT_RED_SW=sw_scans_prefix` with `--test sw_scan -- --exact sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3`. Why: a whole binary under a red runs every test that talks to a real daemon, and one that fails for its own reason would read as "fails together with another test" and raise a false `STOP Q8`; the other tests under each red are the red script's final clean run's and (p1)'s business. Quote the build's `RED CONTROL BUILD: coagent_red="<name>"` warning, every `panicked at` line with its file:line and message (for SW-8 the fake's own panic first, Item 2's Expected), the `test … FAILED` line and the `test result:` line (1 failed, 0 passed).
- (p3) Anchor counts, by Python `str.count` over the files as committed (a helper under `<sw2>`, `python3 -B -I`, never importing a project file), each with a positive control (one anchor counted in a scratch copy where you doubled it: 2): every anchor of Items 2 to 5 before you edit (each 1), and after the last commit: the verdict's X-7 `<` hunks (`X-7.diff`: the four lines from `    let scanned = std::panic::catch_unwind(|| {` and the three lines from `            })` to `    });`) and its X-8 `<` line `                    scan(t)` each **1** (at `H` each 1 [CNT] [SR-CNT]). Do NOT count a multi-line anchor with `grep`.
What each result means (read R5 first; one sentence applies to each result; nothing else decides it):
- R0. A new test passes at your plain new head (p1): the expected green; quote its `ok` line and go on.
- R1. A new test fails under its own row (p2) at the assertion named for it in Item 2 or 3 (for SW-8, after the fake's own panic line): the expected red; quote it and go on.
- R2. A new test stays green under its own row, or fails there at another assertion (a fixture or opposite line included): `STOP Q8` with the log.
- R3. A new test that compiles and fails at your plain new head: `STOP Q9` with the log. Item 3's test talks to a real daemon through the real hook, so before Q9 for it alone, run it once more alone (`--exact`) with the load read first; green then: say both results and go on; red again: `STOP Q9`.
- R3b. In (p1), a test that is not new fails: if it opens a port, a socket or reads a clock, run it once more alone (`--exact`) after a load read; green then: both results in STATUS, go on; red again, or any other old test red: `STOP Q9` with its name, its log, and the O-5 line of Closing (c).
- R4. A test or row that cannot be built as sketched even after fixing the Rust with every named assertion kept, or an anchor count other than 1 (before or after): `STOP Q7` with the compiler's first error or the count.
- R5. Run in this order: (p1), (p2) SW-8, (p2) SW-9. Each run's `COAGENT_RED_SW` differs from the run before it, so the build script runs again (`cargo::rerun-if-env-changed=COAGENT_RED_SW`, `build.rs:449` [READ] [SR-CNT]) and a red build prints its warning [DR]. A (p2) log without the `RED CONTROL BUILD` line for its value, or a (p1) log with one: the run is void; say so, run (p1) once (to change the value), then that run again once; the same again: `STOP Q7`.

## Scope
After your last commit, by program: `git -C <wt> diff --name-only X HEAD` is exactly `crates/coagent-daemon/src/gate.rs`, `crates/coagent-daemon/build.rs`, `crates/coagent-daemon/tests/sw_scan.rs`, `scripts/red-controls-daemon.sh`, `docs/DAEMON.md`; `git -C <wt> diff --name-only M HEAD` is exactly your 9 paths of `D..H`. Either list differing from the one named (a path more or a path missing): `STOP Q7` naming the path. In `gate.rs` only `share_verdict` and `mod tests` change; in `build.rs` only `SW_RED`, by two added lines and no removed line; in the red script only the two appended rows; in `DAEMON.md` only Items 4 and 5. `BACKLOG.md` equals the merge commit's. Any of these unlike the one named: `STOP Q7` naming it.

## Closing (before READY)
Your brief's Final (a), (f) and (g) stand, with these changes; (b) to (e) are replaced by (b) and (c) here.
- (a) Section 6's invariants each with a control, at the new head: Scope above; the 24 protected sha256 lines EQUAL; tree ids `crates/coagent-scanner` `05e1ed3b…`, `crates/coagent-policy` `46e6464b…` (as `D`) and `apps` `621de82c90f1d3c93d1d4e62c86b904b8ad03343` (as `M`, departure 3); `Cargo.lock` against `M`: exactly the one `+ "coagent-scanner",` line; `M`'s `BACKLOG.md` a byte prefix of the head's. Each as named: go on. Any unlike the one named: both values in STATUS, `STOP Q7`.
- (b) `cargo fmt --all --check`; `cargo clippy -p coagent-daemon --all-targets --locked -- -D warnings`; `cargo test -p coagent-daemon --locked -- --list` at the new head, set difference by program against your list at `H` (412 [V:106]; the file you saved at Final (b), named; if it is gone, run the same `--list` in a `git archive` of `H` under `<sw2>` with the same target): added exactly the two new names, removed none. What each result means: all clean and the set as named: go on. A name added or removed other than the two: `STOP Q7` naming it. fmt or clippy reports a line of one of your 5 paths that this round wrote: fix the layout or the Rust (every named assertion kept), say what changed, run (b) again. fmt or clippy reports a file that is one of main's 37 paths and `git -C <wt> diff --quiet M HEAD -- <file>` exits 0 (the file is main's, unchanged by the merge): quote it as a Note and go on. Any other fmt or clippy report: `STOP Q9` with it.
- (c) `bash '<wt>/scripts/red-controls-daemon.sh'` WHOLE (heavy), with `CARGO_TARGET_DIR=<sw2>/target` and `COAGENT_TOOLS=<sw2>/tools` exported in the same command (the script moves to its own checkout itself: `red-controls-daemon.sh:14` [READ]): rows by program 226 (`H`'s 224 + SW-8, SW-9; derive both numbers [SR-CNT: 224 at `H`]), every row `RED (as required)`, SW-8 and SW-9 each caught by its own test, their first panic lines quoted, the final clean run green with its binary count and ignored count. SW-8's line as the script prints it is the fake's own message, `a scanner failure on one text (test)` (the script prints the line after the first `panicked at`, as it did for SW-6 [V:117]): read SW-8's row log and quote the first `panicked at` whose message is not the fake's; it must be Item 2's named assertion. Then read the row logs of SW-1 to SW-9 and `final_green.log` from `<sw2>/tools/tmp/m1-daemon-red/` and say that every binary path in them is under `<sw2>/target/` (a path elsewhere: the run is void, `STOP Q7`). A row not RED: SW-8, SW-9 by R2 (`STILL GREEN`, or another test failed) or R4 (`BUILD OR HARNESS ERROR`); SW-1 to SW-7 or an older row: `STOP Q8` naming it and saying whether its variable is read by a build script main changed (`COAGENT_RED` → `crates/coagent-crypto/build.rs`, changed in `82617ae..fc59c31c`; the `no_key_confirm` rows). A row count other than 226: `STOP Q7` with both counts. The final clean run not green: a failing test that opens a port, a socket or reads a clock: run it once more alone (`--exact`) after a load read; green then: both results in STATUS, go on. Otherwise `STOP Q9` with its failing lines. (O-5) If that red test is outside the `sw_` tests, the STOP also says, by names only from `git diff --name-only 82617aeec08413eade5180d3596ca2eebd44e22b fc59c31c648cbfaf0d3c1846ca25af8904edc860`, whether that test's file or a crate it depends on changed in main; the daemon depends on `coagent-crypto` and `coagent-proto`, both of which main changed there, so a daemon red after the merge may come from main. The second whole run of this round is allowed only after a byte under `crates/` or in `scripts/red-controls-daemon.sh` changed after the first run started, or when an answer to a STOP orders it; it costs about 89 minutes [V:108: 5 327 s]. A third whole run in this round: `STOP Q7` (the round's run budget is spent; the coordinator decides).
- (d) The byte scan of section 5 over every file this round changes, the merge commit's message and each new commit message, with the two planted controls. A hit on a line this round wrote: `STOP Q7` with the file and line number, not the hit's text. Every statement tagged READ, RAN, REASONED or UNVERIFIED; one UNVERIFIED list; NOT DONE; STOPs.
**The heavy-run slot rule (it REPLACES section 5's `heavy_runs.sh` gate; "one heavy run of yours at a time" stands).** Heavy = the red script whole, any build from an empty target, the by-hand (p1) and (p2) runs' first build. You may start a heavy run when the machine's 1-minute load is BELOW 8 on two reads 20 seconds apart (`uptime`), whatever `heavy_runs.sh` shows, and `df -g` shows both volumes at 6 GiB or more ("Where your builds go"); quote both load reads and the `df` read in STATUS before each heavy run. Load at 8 or above: wait, read again every 5 minutes, and write each wait in STATUS. Write the start and end time of each heavy run in STATUS (from `date` in the same command).

## Final
Push `scanner-wire` only, new commits on top of `H` (the merge commit, then the fixes), with `git -C <wt> push origin scanner-wire`: never main, never an amend, a rebase or a force push. Read it back with `git -C <wt> ls-remote origin scanner-wire main`, quoted. If main has moved past `M` by then: write it down and go on; no second merge in this round. A push refused, or a read-back whose `scanner-wire` is not your new head: quote it, `STOP Q7`; never force. Last lines of STATUS: `Head: <the new head's full SHA>` alone on a line, then exactly

READY FOR QA SCANNER-WIRE

## FOR THE CHECK BRIEF (Friday's, not the seat's)
The re-check re-applies (M) X-7 and X-8 by the verdict's exact edits (`gate_scanner_wire_tests/M/X-7.diff`, `X-8.diff`) to the new head, each in its own copy and target, and runs `--test sw_scan --lib`: each must now go red, X-7 at `sw_scanner_panic_on_one_text_is_unscanned`, X-8 at `sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3`. Those diffs are `diff -r` hunks with `H`'s line numbers (`579,582c…`, `598,600c…`, `588c…`); Items 2 and 3 insert lines above them, so they are applied by their `<` text, each counted 1 at the new head ((p3) holds the seat to that), not by line number. Then (T1) and (T2) again [V:151], and Scope, the merge commit (parents, `BACKLOG.md` = `M` + the lane's bytes) and the byte scan. The re-check decides on one differential seed at the new head (the coordinator's ruling O-6: the seat runs none this round). (T2) is the first run of the daemon suite with main's `82617ae..fc59c31c` crypto and proto changes beside the lane's code; the check's merged-tree run [V:122] was with `82617ae`.
