From Friday, Sat 2026-12-12 SENT-TIME AEDT. Seat SCANNER-WIRE only. ADDENDUM-3 to your brief `2026-12-11_coagent_SCANNER-WIRE_brief.md`: main taken in, one test-only addition, closing runs, push of your branch, READY. After GO WITH NOTES. READ WHOLE.

You report in your STATUS (`/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_SCANNER_WIRE.md`) under a new heading `## ADDENDUM-3 (main in, the Y-T rows, closing, READY)`, its first line the output of `date`; last line `IN PROGRESS: ADDENDUM-3 <step>` while you work (every 20 minutes during a long run, with the last load read). Record this file's `wc -l -c` in STATUS. ADDENDUM-1 and ADDENDUM-2 stand except where named below. Where this order is wrong about the code or git, git wins and you say so in STATUS. First re-read whole your brief, ADDENDUM-1, ADDENDUM-2, this file and your STATUS, and say in STATUS that you did (again after any compaction).

Tags: [V:n] = line n of the verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_SCANNER_WIRE_2_verdict.md` (272 lines; line 1 `VERDICT: GO WITH NOTES — head a02ebe771486410f5ae92ca9618909863bc4e232`); `<ev>` = the evidence folder `gate_scanner_wire_2_tests/` beside it (read only; copy nothing of it into a committed file). [AB:n] = line n of `2026-12-12_coagent_QA-SCANNER-WIRE-2_AFTER-BLIND.md` (Friday's briefs_drafts). [S:n] = line n of your STATUS at the drafter's read (361 lines, 61 740 B, sha256 `4eb2206f…`). [READ] = the drafter printed it with git read verbs. [CNT] = counted by the drafter (Python `str.count`/`len` over blobs from `git cat-file`), with a control named. [COMP] = computed by the drafter by two methods in a scratch repository of its own (objects read through an alternates path; no write in the project): `merge-tree --write-tree` then `mktree` with the resolved blob, and an index built from main's tree plus your paths, `write-tree`; both agree; controls: the same builder gives `H`'s tree `28c47e88…` from `M`'s, and `mktree` of main's root listing gives main's tree `b1b36a1c…`. [DR] = reasoning, unrun: confirm it. UNRUN = a literal nobody has run. Nothing here was built or tested by anyone.

`<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire'` (single-quoted, in full in every command; never `cd`). `B` = `/private/tmp/sw3-a02ebe` (NEW, 23 bytes like your `sw2-b0b047`, so test socket paths stay as short as ADDENDUM-2's [DR]; absent at the drafter's read, 10:01, `ls /private/tmp | grep -c -i sw3` 0, control `sw2` 2). `H` = `a02ebe771486410f5ae92ca9618909863bc4e232` (your head, checked). `M` = `fc59c31c648cbfaf0d3c1846ca25af8904edc860` (the main you merged at `380a4eb8…`). `N` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (main now: LINK-UI's merge-in and RELAY-NOTES have landed since `M`, 12 + 7 commits [READ]). `X` = the merge commit of step 1; `T` = the test commit of step 2; `Z` = the BACKLOG commit of step 4 (the head you push). SHAs in full in commands; in zsh write `"${H}:BACKLOG.md"` with braces; no unquoted word may begin with `=`.

STOP labels: your brief Q1 to Q5, ADDENDUM-2 Q6 to Q9; your STATUS names none above Q5 [CNT `Q(\d+)` over STATUS: 1 to 5]. This order adds six and nothing else: **Q10** a read of step 0 or the merge-in (step 1) not as named; **Q11** the rows (step 2) or their proof (step 3) not as named; **Q12** the BACKLOG block (step 4) or the STATUS corrections (step 5) not as named; **Q13** a closing run (step 6) not as named; **Q14** scope (step 7), the push or its read-back (step 8) not as named; **Q-DISK** `/Volumes/Laptop-DEV` Available 5 or less. The cause on the line above each STOP line; the same cause after an answer: `STOP Q<n> AGAIN`. On any STOP: no push, no fetch, no reset, no abort, no force, remove nothing; wait.

## What this order overtakes
- Brief section 5 "do NOT merge it in" and ADDENDUM-2 Final's "no second merge in this round": this is the merge-in order for `N`; ONLY `N` is taken in. Your section 6 invariants read from `N` after step 1 (step 7).
- ADDENDUM-2 Item 5's "No `BACKLOG.md` entry": overtaken for exactly the two entries of step 4 (append only; the entry at `BACKLOG.md:815-822`, `rr_refused_bytes_shard_2`, is NOT edited [READ at `H`, unchanged in `N`, whose file `H`'s prefix `M` is]).
- Brief Item 4 "each red names the test …": the rows of step 2 get NO red variant and NO red-script row (the coordinator's ruling); they are proven against the check's mutant Y-T applied by hand (step 3). No line under any `src/` and no `build.rs` changes in this round (step 7 proves it). The verdict's Note Y2 row is NOT built (one clause in step 4's first entry records it).
- Brief section 5's `heavy_runs.sh` gate: replaced by the slot rule below, as in ADDENDUM-2. The red script WHOLE runs once in this round (step 6); a second only when an answer to a STOP orders it.
- ADDENDUM-2's folder `<sw2>`: not used, read only. Every target, copy, helper and log of this order is under `B`. Nothing is built on `/Volumes/Laptop-DEV` (10 GiB free at Friday's read; 33 at the drafter's, 10:01).
- You do NOT push `main`. Your part ends at step 8's READY; then Friday runs her own clean-clone check of your branch and only then rules the landing on `main` (last section; nothing of it is yours).

**Slot rule and floor (every heavy run: the first build into an empty target, `run.sh check` in step 2, `p1`, `yt`, `t1`, `red`, a re-run).** First `df -g /Volumes/Laptop-DEV /private/tmp`, both lines quoted: `/Volumes/Laptop-DEV` Available 5 or less: `STOP Q-DISK`, nothing started, nothing removed. Then two `uptime` reads 20 s apart: both 1-minute loads below 8.00: start; otherwise wait 5 minutes, write the wait in STATUS, read again (as often as it takes). Start and end times from the log's `==` lines. One heavy run of yours at a time. After each run: `pgrep -fl '/private/tmp/sw3-a02eb[e]'`, quoted (a line is a process of your own runs: stop that pid only, `/bin/kill -TERM`, then `-KILL` after 15 s if still shown; a Note).

## 0. Setup and reads
- 0a. `ls /private/tmp`, quoted, and `ls /private/tmp | /usr/bin/grep -c -x sw3-a02ebe` prints 0 (control `-x sw2-b0b047`: 1); 1: `STOP Q10: B exists`. Then `mkdir /private/tmp/sw3-a02ebe` (no `-p`), then `mkdir /private/tmp/sw3-a02ebe/tools /private/tmp/sw3-a02ebe/logs /private/tmp/sw3-a02ebe/merge /private/tmp/sw3-a02ebe/mut /private/tmp/sw3-a02ebe/home /private/tmp/sw3-a02ebe/tmpd`, then exactly two links: `ln -s '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo' /private/tmp/sw3-a02ebe/tools/cargo` and the same for `rustup`; quote `ls -la /private/tmp/sw3-a02ebe/tools`. Then `bash -c "export COAGENT_TOOLS=/private/tmp/sw3-a02ebe/tools RUSTUP_TOOLCHAIN=1.100.0; . '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire/scripts/env.sh' && rustc -V"` prints `rustc 1.100.0 (0ef1bc386 2026-11-09)` [V:91]; other: `STOP Q10`.
- 0b. Write `date` and `date +%F`; quote `git -C '<wt>' ls-remote origin main scanner-wire`, `git -C '<wt>' rev-parse HEAD`, `git -C '<wt>' rev-parse --abbrev-ref HEAD`, `git --no-optional-locks -C '<wt>' status --porcelain`, `git -C '<wt>' cat-file -t 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, `git -C '<wt>' merge-base a02ebe771486410f5ae92ca9618909863bc4e232 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. Lay them against these IN THIS ORDER; the first unlike stops you: (1) main not `N`: `STOP Q10: main is <sha>, not 1d4f136d; take in which?`; (2) origin's `scanner-wire` or `HEAD` not `H`, or the branch not `scanner-wire`: `STOP Q10: <what differs>`; (3) a porcelain line: `STOP Q10` quoting it; (4) `cat-file` not `commit` (the drafter read `commit` in `<wt>`, 10:01; no fetch is allowed): `STOP Q10`; (5) merge-base not `M` [READ]: `STOP Q10`; (6) `date +%F` not `2026-12-12` (step 4's block and its blob carry that date): `STOP Q10`. The drafter read (1), (2), (4), (5) so at 09:55 and 10:01.

## 1. Main in: one merge commit, before anything else (MA to MD as in ROSTER-NOTES ADDENDUM-2)
What the drafter measured [READ; CNT]: `git diff --name-only M H` 9 paths (yours), `git diff --name-only M N` 30 paths (21 under `apps/desktop`, 8 under `crates/coagent-cli` and `crates/coagent-relay`, and `BACKLOG.md`); `comm -12` of the two sorted lists: `BACKLOG.md` alone (control: a list against itself, 9). `BACKLOG.md`: `M`'s 431 842 B / 2 288 lines is a byte prefix of `H`'s (434 762 B) and of `N`'s (462 494 B / 2 446 lines) (control: `M`'s with its first byte flipped is a prefix of neither); your block after `M` is 2 920 B / 16 lines; no file of the three holds a marker line, none a CR byte. `merge-tree --write-tree H N` in the drafter's scratch repository: `CONFLICT (content): Merge conflict in BACKLOG.md` and no other; its conflicted file has 3 marker lines [COMP]. Main changed no `scripts/`, root `Cargo.toml` or `Cargo.lock` [READ: empty `git diff --name-only M N` over them].
- 1a. Exactly `git -C '<wt>' merge --no-ff -m "Take main 1d4f136 in; BACKLOG.md: main's file first, then this branch's additions" 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (no rebase, no force, not through a local `main`), then `git -C '<wt>' diff --name-only --diff-filter=U`, quoted. A git command of step 1 that fails in a way not named here: its lines whole, `STOP Q10`; no retry, abort, reset or force. Exactly one applies:
  - MA. The list is empty and `HEAD` is a new commit with parents `H` then `N`: run 1c's file proofs on the committed file (no `add`, no commit), the marker control on a scratch copy with one planted `<<<<<<<` line; `hash-object` not `dc758d79…`: `STOP Q10: BACKLOG merged by git as <id>; resolve how?`.
  - MB. The list is exactly `BACKLOG.md`: the expected case; 1b.
  - MC. Any other path, alone or beside `BACKLOG.md`: `STOP Q10: conflict in <each path>; resolve how?`; do not resolve, abort or commit.
  - MD. Anything else (empty list and no merge commit; the merge refused): `STOP Q10`.
- 1b. Before any rewrite, each output quoted:
  ```
  cp '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire/BACKLOG.md' /private/tmp/sw3-a02ebe/merge/BACKLOG.conflicted
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire' cat-file blob "1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac:BACKLOG.md" > /private/tmp/sw3-a02ebe/merge/N_BACKLOG.md
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire' cat-file blob "a02ebe771486410f5ae92ca9618909863bc4e232:BACKLOG.md" > /private/tmp/sw3-a02ebe/merge/H_BACKLOG.md
  git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire' cat-file blob "fc59c31c648cbfaf0d3c1846ca25af8904edc860:BACKLOG.md" > /private/tmp/sw3-a02ebe/merge/M_BACKLOG.md
  tail -c +431843 /private/tmp/sw3-a02ebe/merge/H_BACKLOG.md > /private/tmp/sw3-a02ebe/merge/H_block.bin
  wc -c /private/tmp/sw3-a02ebe/merge/N_BACKLOG.md /private/tmp/sw3-a02ebe/merge/H_BACKLOG.md /private/tmp/sw3-a02ebe/merge/M_BACKLOG.md /private/tmp/sw3-a02ebe/merge/H_block.bin
  /usr/bin/grep -c -E '^(<<<<<<<|=======$|>>>>>>>)' /private/tmp/sw3-a02ebe/merge/BACKLOG.conflicted
  ```
  `wc -c` prints 462494, 434762, 431842 and 2920 [CNT]; the marker count prints 3 [COMP] (the control for 1c's 0). Either not so: `STOP Q10`. The resolution is built from the blobs, never from the conflicted file: `cat /private/tmp/sw3-a02ebe/merge/N_BACKLOG.md /private/tmp/sw3-a02ebe/merge/H_block.bin > '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire/BACKLOG.md'`.
- 1c. Proofs before staging, each quoted [COMP; the hash function's control: it gives `M:`, `H:` and `N:BACKLOG.md` as `rev-parse` does, `d23a9f03…`, `f28438ab…`, `21cb1bdd…`]: `wc -c` and `wc -l` of `'<wt>/BACKLOG.md'` print 465414 and 2462; `head -c 462494 '<wt>/BACKLOG.md' > /private/tmp/sw3-a02ebe/merge/R_head.bin` then `cmp` with `N_BACKLOG.md`: nothing; `tail -c +462495 '<wt>/BACKLOG.md' > /private/tmp/sw3-a02ebe/merge/R_tail.bin` then `cmp` with `H_block.bin`: nothing; `head -c 431842 '<wt>/BACKLOG.md' > /private/tmp/sw3-a02ebe/merge/R_base.bin` then `cmp` with `M_BACKLOG.md`: nothing; control: `cmp /private/tmp/sw3-a02ebe/merge/R_head.bin /private/tmp/sw3-a02ebe/merge/H_BACKLOG.md` prints a difference (`char 431846` [CNT]); never `cmp -n`. `git -C '<wt>' hash-object BACKLOG.md` (no `-w`) prints `dc758d79bfe6ed1aa54e9e3e0aba7ff9d5d7b6cb`. The marker grep over `'<wt>/BACKLOG.md'` prints 0. Any unlike: quote it, `STOP Q10`, do not stage. All as named (MB): `git -C '<wt>' add BACKLOG.md`, then `git -C '<wt>' commit -m "Take main 1d4f136 in; BACKLOG.md: main's file first, then this branch's additions"` (this text again, so git's `# Conflicts:` lines are not in the message).
- 1d. Proofs at `X`, quoted: `git -C '<wt>' log -1 --format='%H %P %T%n%B'`: parents `H` then `N`, tree `4e67d759fba256d9c284547e5a5d5d5874242fa7` [COMP], the message's first line the 1a text (any other non-empty line only your tool's `Co-Authored-By:` trailer); `git -C '<wt>' rev-parse HEAD:BACKLOG.md` `dc758d79…`; `git -C '<wt>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac HEAD` (9 lines) `cmp` with `git -C '<wt>' diff --name-only fc59c31c648cbfaf0d3c1846ca25af8904edc860 a02ebe771486410f5ae92ca9618909863bc4e232`: silent; `git -C '<wt>' diff --name-only a02ebe771486410f5ae92ca9618909863bc4e232 HEAD` (30 lines) `cmp` with `git -C '<wt>' diff --name-only fc59c31c648cbfaf0d3c1846ca25af8904edc860 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`: silent (lists written to files under `B/merge/`, sorted); porcelain: no line. Any unlike: both values, `STOP Q10`. All as named: `X` in full in STATUS; no build or test before step 2.

## 2. The rows (verdict Major [V:214-217]; test-only; one commit)
The fault [V:82, V:86, V:215]: every shape of `sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3` stands at the END of its text (`format!("{prefix}\n{shape}")`, `tests/sw_scan.rs:265` at `H` [READ]), so Y-T (scan only the LAST 1 000 bytes of a text under `MAX_SCAN_BYTES`, `gate.rs:613`) passed `--lib` 49/0 and `sw_scan` 14/0. The rows put each family's shape at the START (shape + `\n` + 1 000 and 60 000 clean bytes) and in the MIDDLE (1 000 and 30 000 clean bytes each side) of a text under the bound (the verdict's fix words), each asked through the same `g.decide("default", SEND, call("chat", None, None, …))` as the existing deep rows. They go INSIDE that test, after its `for at` loop and before its `g.finish();` (`:276`/`:277` at `H` [READ]), so the test count stays (414), SW-9's red line `sw_scan.rs:87:5` [V:101] does not move, and its 22 existing calls run first. Each row is asked; the rows not asked at T3 are collected and the one named assertion, last, lists them (so step 3 can show EACH row red under Y-T).
- 2a. Write the rows and the helper, each with ONE command (every line between the two `~~~` lines, byte for byte; taking them from this file by program, by line numbers you print first, is the safe way):
~~~
cat > /private/tmp/sw3-a02ebe/rows.rs <<'SW3_ROWS_END'
    // The shape first, and in the middle (at least 1 000 clean bytes on each side), of a long
    // clean text under `MAX_SCAN_BYTES`: each family is asked at T3 there too. Each row is
    // asked; the rows not asked at T3 are listed together at the end. Opposite, first for each
    // form and length: clean words in the shape's place are asked at T2.
    let mut missed: Vec<String> = Vec::new();
    for (form, at) in [
        ("start", 1_000usize),
        ("start", 60_000),
        ("middle", 1_000),
        ("middle", 30_000),
    ] {
        let clean = clean_of_len(at);
        assert_eq!(scan(&clean), Verdict::Clean, "the {at} clean bytes are clean");
        let place = |s: &str| {
            if form == "start" {
                format!("{s}\n{clean}")
            } else {
                format!("{clean}\n{s}\n{clean}")
            }
        };
        let twin = place(words(4).as_str());
        assert_eq!(scan(&twin), Verdict::Clean, "the {form} twin is clean");
        let a = g.decide("default", SEND, call("chat", None, None, &twin));
        assert_t2(&format!("clean words at the {form}, {at} clean bytes"), &a, SEND);
        for (kind_f, shape) in family_texts() {
            let full = place(shape.as_str());
            assert!(
                full.len() <= MAX_SCAN_BYTES,
                "under the bound: {}",
                full.len()
            );
            assert!(
                scan(&full).names(kind_f),
                "the whole text is flagged as {kind_f:?} ({form}, {at})"
            );
            let (d, r) = g.decide("default", SEND, call("chat", None, None, &full));
            let t3 = format!("coagent asks: {SEND} (Share, T3); why: {LINE}");
            if d != "ask" || !r.starts_with(&t3) {
                let head = r.split(';').next().unwrap_or("");
                missed.push(format!("{kind_f:?} at the {form}, {at} clean bytes: {d}: {head}"));
            }
        }
    }
    assert!(
        missed.is_empty(),
        "a shape at the start or in the middle of a long text was not asked at T3: {missed:?}"
    );
SW3_ROWS_END
~~~
~~~
cat > /private/tmp/sw3-a02ebe/sw3.py <<'SW3_PY_END'
import re, sys
EV = '/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_scanner_wire_2_tests/M/M_diffs.txt'
OLD = '                    scan(t)\n'
NEW = '                    scan(if t.len() > coagent_scanner::MAX_SCAN_BYTES { t } else { let mut b = t.len().saturating_sub(1000); while !t.is_char_boundary(b) { b += 1; } &t[b..] })\n'
A = '            assert_t3(&format!("{kind_f:?} after {at} clean bytes"), &a, SEND);\n        }\n    }\n'
Z = '    g.finish();\n}\n'
mode, path = sys.argv[1], sys.argv[2]
s = open(path).read()
if mode == 'rows':
    rows = open(sys.argv[3]).read()
    print('anchor', s.count(A + Z), 'missed', s.count('let mut missed'))
    if s.count(A + Z) != 1 or 'let mut missed' in s:
        sys.exit('NOT APPLIED')
    s = s.replace(A + Z, A + rows + Z)
    print('after: anchor with rows', s.count(A + rows + Z))
elif mode == 'yt':
    y1 = open(EV).read().split('== y1\n')[1].split('== y2')[0]
    gt = [l[2:] + '\n' for l in y1.split('\n') if l.startswith('> ')]
    print('evidence y1 new side equal:', gt == [NEW], 'old', s.count(OLD), 'new', s.count(NEW))
    if gt != [NEW] or s.count(OLD) != 1 or s.count(NEW) != 0:
        sys.exit('NOT APPLIED')
    s = s.replace(OLD, NEW)
    print('after: old', s.count(OLD), 'new', s.count(NEW))
elif mode == 's2':
    n, fo, fn = 0, None, None
    for l in s.split('\n'):
        if l.startswith('--- ') or l.startswith('+++ '):
            p = l[6:] if l[4:6] in ('a/', 'b/') else None
            if l[0] == '-':
                fo = p
            else:
                fn = p
            continue
        f = fn or fo
        if f and l and l[0] in '+-' and re.match(r'crates/[^/]+/(src/|build\.rs$)', f):
            n += 1
            print(f, l[:100])
    print('lines under src or in a build.rs:', n)
    sys.exit(0)
else:
    sys.exit('bad mode')
open(path, 'w').write(s)
SW3_PY_END
~~~
  Proofs, quoted: `wc -c /private/tmp/sw3-a02ebe/rows.rs /private/tmp/sw3-a02ebe/sw3.py` prints 2094 and the figure of step 9; `git -C '<wt>' hash-object --no-filters` of each prints `39ca8218c0be440424479d28f5b4e1cfc1e30e9f` and the figure of step 9. Unlike: write it once more; unlike again: `STOP Q11`.
- 2b. `/usr/bin/python3 -B -I /private/tmp/sw3-a02ebe/sw3.py rows '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire/crates/coagent-daemon/tests/sw_scan.rs' /private/tmp/sw3-a02ebe/rows.rs`, quoted: `anchor 1 missed 0`, then `after: anchor with rows 1` [CNT at `H`; control: the anchor doubled in a copy counts 2]; `NOT APPLIED`: `STOP Q11`. Then `git -C '<wt>' hash-object crates/coagent-daemon/tests/sw_scan.rs` prints `228c84982d8515e43ceb9ad0d4021ba39ead5e06` and `wc -l` 567 (before `cargo fmt`) [CNT]; unlike: `STOP Q11`.
- 2c. The wrapper, ONE command, byte for byte (bash 3.2 at `/bin/bash`: no `;;&`):
~~~
cat > /private/tmp/sw3-a02ebe/run.sh <<'SW3_RUN_END'
#!/bin/bash
# SCANNER-WIRE ADDENDUM-3: one run into its own log. usage: run.sh fmt|check|p1|yt|t1|red|one <pkg> <lib|test> <name>
set -u
B=/private/tmp/sw3-a02ebe
WT='/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire'
mode=$1
is() { case " $1 " in *" $mode "*) return 0 ;; esac; return 1; }
is "fmt check p1 yt t1 red one" || { echo "bad mode exit=BAD"; exit 9; }
if [ "$mode" = yt ]; then C=$B/mut/yt; T=$B/mut/tyt; else C="$WT"; T=$B/target; fi
export COAGENT_TOOLS=$B/tools CARGO_NET_OFFLINE=true RUSTUP_TOOLCHAIN=1.100.0 HOME=$B/home TMPDIR=$B/tmpd CARGO_TARGET_DIR=$T
. "$C/scripts/env.sh"
echo "== mode $mode tree $C target $CARGO_TARGET_DIR start $(date +%T)"
command -v cargo; rustc -V; echo "red variables set: $(env | grep -c '^COAGENT_RED')"
M="$C/Cargo.toml"
if is "fmt"; then cargo fmt --manifest-path "$M" -p coagent-daemon; echo "fmt-daemon exit=$?"; fi
if is "check t1"; then
  cargo fmt --manifest-path "$M" --all --check; echo "fmt exit=$?"
  cargo clippy --manifest-path "$M" -p coagent-daemon --all-targets --locked --offline -- -D warnings; echo "clippy exit=$?"
fi
if is "p1 yt t1 one"; then cargo build --manifest-path "$M" --workspace --bins --locked --offline; echo "bins exit=$?"; fi
if is "p1 yt"; then cargo test --manifest-path "$M" -p coagent-daemon --locked --offline --no-fail-fast --lib --test sw_scan; echo "test exit=$?"; fi
if is "t1"; then
  cargo test --manifest-path "$M" -p coagent-mcp -p coagent-scanner -p coagent-hook --locked --offline --no-fail-fast; echo "others exit=$?"
  cargo test --manifest-path "$M" -p coagent-relay -p coagent-cli --locked --offline --no-fail-fast -- --nocapture; echo "relay-cli exit=$?"
  cargo test --manifest-path "$M" -p coagent-daemon --locked --offline -- --list > $B/logs/list_final.txt; echo "list exit=$?"
fi
if is "red"; then bash "$C/scripts/red-controls-daemon.sh"; echo "red exit=$?"; fi
if is "one"; then
  if [ "$3" = lib ]; then s=(--lib); else s=(--test "$3"); fi
  cargo test --manifest-path "$M" -p "$2" --locked --offline "${s[@]}" -- --exact "$4"; echo "one exit=$?"
fi
echo "== end $(date +%T)"
SW3_RUN_END
~~~
  Proofs: `wc -c` and `git -C '<wt>' hash-object --no-filters` of `run.sh` print the figures of step 9; `bash -n` prints nothing. Unlike twice: `STOP Q11`. Every run is started exactly as `bash /private/tmp/sw3-a02ebe/run.sh <mode> > /private/tmp/sw3-a02ebe/logs/<name>.log 2>&1` (UNRUN), and its result is the log's `exit=` lines, never the process's exit. A log whose `== mode` line names another tree or target, whose `red variables set:` is not 0, or without its `== end` line: void; run once more; void twice: `STOP Q11` (steps 2-3) or `STOP Q13` (step 6).
- 2d. Slot rule; `run.sh fmt` (log `fmt.log`); then slot rule; `run.sh check` (log `check.log`; heavy: the first build into `B/target`). Then `git -C '<wt>' diff --numstat`, `git -C '<wt>' diff --name-only`, quoted: one path, `crates/coagent-daemon/tests/sw_scan.rs`, its numstat `<n> 0` (lines added, none removed) [DR: n is 47 or more after `cargo fmt`]. Expected: `fmt-daemon exit=0`, `fmt exit=0`, `clippy exit=0` (cargo's own `unused workspace dependency rand_core` warning is known [V:94]). A report on a line of the rows, or a compile error there: fix the layout or the Rust INSIDE the inserted rows only (the sketch has NOT been compiled by anyone), keep each assertion, its message, the `missed` label text and their order, say in STATUS what changed and why, run 2d again; the same report after a second fix, or a fix that needs any other change: `STOP Q11`. A report on any other line, or a numstat with a removed line: `STOP Q11`.
- 2e. `git -C '<wt>' add crates/coagent-daemon/tests/sw_scan.rs`, then `git -C '<wt>' commit -m "scanner tests: the deep-text rows put the shape at the start and in the middle of a long text"`. This is `T`; its full SHA in STATUS.

## 3. Proof of the rows (each log under `B/logs/`, named in STATUS)
- (p1) GREEN at `T`: slot rule, `run.sh p1` (log `p1.log`). Quote `bins exit=`, `test exit=`, both `test result:` lines and `test sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3 ... ok`. Expected [DR, from V:81-82]: lib `ok. 49 passed; 0 failed`, sw_scan `ok. 14 passed; 0 failed`.
- (p2) RED under Y-T: `mkdir /private/tmp/sw3-a02ebe/mut/yt /private/tmp/sw3-a02ebe/mut/clean`; `git -C '<wt>' archive <T> | tar -x -C /private/tmp/sw3-a02ebe/mut/yt` and the same into `mut/clean`; `/usr/bin/python3 -B -I /private/tmp/sw3-a02ebe/sw3.py yt /private/tmp/sw3-a02ebe/mut/yt/crates/coagent-daemon/src/gate.rs` (the file, not the folder), quoted: `evidence y1 new side equal: True old 1 new 0`, then `after: old 0 new 1` (the mutant is `<ev>/M/M_diffs.txt`'s `== y1` `>` line, the AFTER-BLIND's exact edit [AB:85], and the helper refuses any other [CNT: old side 1 at `H`, line 613; new side 0; control doubled 2]); `NOT APPLIED`: `STOP Q11`, never a reworded mutant. `diff -r -u /private/tmp/sw3-a02ebe/mut/clean /private/tmp/sw3-a02ebe/mut/yt`, quoted: exactly one changed line, at `gate.rs:613`; other output: `STOP Q11`. Slot rule; `run.sh yt` (log `yt.log`, its own EMPTY target `mut/tyt`; heavy). Quote the `Compiling coagent-daemon v0.0.1 (/private/tmp/sw3-a02ebe/mut/yt/crates/coagent-daemon)` line (absent: void, as 2c), both `test result:` lines, every `FAILED` line, the `panicked at` line of the deep test with its message whole. Count by program the entries of its `missed` list and those ending `(Share, T2)`.
What each result means; exactly one row applies, read in this order (p1 first):
- G0. (p1) as expected: go on to (p2).
- G1. (p1): the deep test fails at its last assertion (a row asked at T2, or not asked, at your real head): `STOP Q11` with the list (a fact about the product or a fixture; change nothing).
- G2. (p1): the deep test fails at a scanner-only fixture line (`the {at} clean bytes are clean`, `the {form} twin is clean`, `under the bound`, `the whole text is flagged as …`): `STOP Q11` with the line (pure function calls; no re-run).
- G3. (p1): any other failure of the deep test (a hook, daemon, `assert_t2` or activity-line panic), or another test of `--lib`/`sw_scan` red: these talk to a real daemon and read clocks: slot rule, then ONE re-run alone, `run.sh one coagent-daemon <sw_scan|lib> <test>` (log `p1_rerun.log`); green: both results in STATUS, go on; red again: `STOP Q11` with both logs.
- Y1. (p2), expected: lib `ok. 49 passed`; sw_scan `13 passed; 1 failed`, the failed one `sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3`, at its last assertion (`a shape at the start or in the middle of a long text was not asked at T3`); the list holds 40 entries, one for each family (10) at each of `start, 1000`, `start, 60000`, `middle, 1000`, `middle, 30000`, none twice, each ending `ask: coagent asks: mcp__plugin_coagent_link__send (Share, T2)` [DR: under Y-T the last 1 000 bytes of each such text are clean bytes alone]: quote, go on to step 4.
- Y2. (p2): the deep test fails at its last assertion with FEWER than 40 entries (a row not red under Y-T): `STOP Q11` naming the rows missing; no reworded mutant, no changed row.
- Y3. (p2): the deep test passes under Y-T (a survivor): `STOP Q11` with the log and the `diff -r -u`.
- Y4. (p2): it fails at another line (a fixture line, a twin's `assert_t2`, or the existing rows' `sw_scan.rs:87:5`), or another test fails (the check saw none [V:82]), or an entry not of Y1's form: `STOP Q11` with the log (a daemon-side panic as in G3 gets one re-run of `run.sh yt` first; red the same again: STOP).
- Y5. (p2) does not build: an error at `gate.rs:613` (the check compiled this edit at `H` [V:82]) or elsewhere: `STOP Q11` with the compiler's first error.

## 4. BACKLOG: one appended block, two entries (its own commit; after Y1 only)
Entry 1 is the coordinator's ruling 2 (with the Y2 clause of ruling 3); entry 2 is ruling 4: shard 1 recorded beside the open shard 2 entry at `BACKLOG.md:815-822`, which stays byte for byte; the cause marked a hypothesis. Each phrase is the verdict's [V:9, V:82-87, V:111-148, V:214-224] or your STATUS's [S:326-331].
- 4a. `git -C '<wt>' cat-file blob "<X>:BACKLOG.md" > /private/tmp/sw3-a02ebe/merge/X_BACKLOG.md`. Then ONE command, every line between the two `~~~` lines byte for byte (a hook refusing it: quote, `STOP Q12`; no other way of writing it):
~~~
cat >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire/BACKLOG.md' <<'SW3_BLOCK_END'
- [ ] coagent-daemon (SCANNER-WIRE, second independent check, its Major on the tests): the deep-text rows with the shape at the start and in the middle of a long text are held by a mutant applied by hand, not by a red-control row
  - Where: crates/coagent-daemon/tests/sw_scan.rs (`sw_b_a_shape_deep_in_a_long_text_is_asked_at_t3`, the rows added after that check); crates/coagent-daemon/src/gate.rs `share_verdict` (the scan of each text); scripts/red-controls-daemon.sh
  - Symptom: the check's mutant Y-T (a scan of the last 1 000 bytes of a text under `MAX_SCAN_BYTES`) passed the lane's `--lib` and `sw_scan` tests (49 and 14 passed); the rows added for it were shown red under that mutant, applied by hand in a scratch copy, and green without it; no red variant and no row of the red script names them, so a whole run of the red script does not show their red
  - Why deferred: the coordinator's ruling: a red variant would add a line under src in a round that changes none. Not built either, by the same ruling: the check's optional row {flagged, clean, panicking} for `gate::tests::sw_scanner_panic_on_one_text_is_unscanned`; its mutant Y2 changes no answer at the gate (the policy reads the field as `!= Some(false)` and `== Some(false)`, crates/coagent-policy/src/engine.rs:576 and :1454)
  - Discovered: 2026-12-12, the second independent check of lane SCANNER-WIRE
- [ ] `rr_refused_bytes_shard_1` failed once at the protected `finish()` wait ("timed out after 10s waiting for: relay and guard processes gone"); this widens to shard 1 the entry beginning "`rr_refused_bytes_shard_2` failed once", which is left as written
  - Where: crates/coagent-daemon/tests/rr_refused.rs (shard 1) → tests/common/mod.rs `finish()` (protected): it waits 10 s until no pid in `relay_pids` is alive, `alive` being `/bin/kill -0 <pid>`, and `relay_pids` holds each relay and guard pid that `status()` saw during the whole test
  - Symptom: in lane SCANNER-WIRE's whole red-controls run at a02ebe77 (2026-12-12 04:43-06:13, its final clean run) the shard failed (its binary 11 passed, 1 failed); it passed alone afterwards; the second independent check ran it 10 times (four at a02ebe77, one of them inside a whole-suite run; three at d6ffb56; three at fc59c31c) with 0 failures. The lane's kept host log of the failing test shows 81 relay starts and 81 stops, each logged "relay guard stopped" 1 to 4 ms "after its end of input", and guard pids that wrapped around the pid counter twice within the shard (about 2.6 minutes)
  - Hypothesis, not shown by a run: a pid the wait recorded was taken by another process of the same user after the counter wrapped, so `kill -0` found it alive; for this run the shard 2 entry's "pid reuse ruled out" does not hold
  - Why deferred: the wait is in protected test support, outside lane SCANNER-WIRE; for the owner of that file. The check's fix in words: make `finish()` wait on the run's own children, or check that a pid is still the relay or guard it recorded, rather than `kill -0` by number
  - Discovered: 2026-12-12, the second independent check of lane SCANNER-WIRE
SW3_BLOCK_END
~~~
- 4b. Proofs before staging, each quoted [COMP: `X`'s computed file + this block, written by this heredoc in bash and in zsh, hashed without `-w`]: `wc -c` and `wc -l` of `'<wt>/BACKLOG.md'` print 468523 and 2473 (465 414 + 3 109 B; 11 lines, 2 entries, each a `- [ ] ` line); `head -c 465414 '<wt>/BACKLOG.md' > /private/tmp/sw3-a02ebe/merge/Z_head.bin` then `cmp` with `X_BACKLOG.md`: nothing; `git -C '<wt>' hash-object BACKLOG.md` prints `ecc02a5633838cd1418bf6163b4832db79206e88`; `git -C '<wt>' diff --name-only` prints `BACKLOG.md` alone; your Names byte scan (brief section 5, words on the command line at run time, its two planted controls) over the block (`tail -c +465415 '<wt>/BACKLOG.md' > /private/tmp/sw3-a02ebe/merge/block.bin`, a regular file) finds nothing and both controls fire; `/usr/bin/grep -o -i -w -E 'never|every|only|always|all'` over `block.bin` counts 0 [CNT; control: a planted `every` line counts 1]. Any unlike the first time: do not stage; `git -C '<wt>' cat-file blob "<X>:BACKLOG.md" > '<wt>/BACKLOG.md'`, its `hash-object` `dc758d79…`, then 4a's command once more; unlike again: `STOP Q12`.
- 4c. `git -C '<wt>' add BACKLOG.md`, then `git -C '<wt>' commit -m "BACKLOG: the deep-text rows held by a hand-applied mutant; rr_refused shard 1 recorded beside shard 2"`. This is `Z`. `git -C '<wt>' diff --name-only <T> HEAD` prints `BACKLOG.md` alone, `git -C '<wt>' rev-parse HEAD:BACKLOG.md` `ecc02a56…`, porcelain no line; unlike: `STOP Q12`. `Z` in full in STATUS.

## 5. STATUS: the record inconsistencies, in place (the coordinator's ruling 5; Notes [V:225, AB:88])
First copy STATUS to `/private/tmp/sw3-a02ebe/merge/STATUS_before.md` and count each anchor below in it by program (each **1** at the drafter's read [CNT; control: an anchor doubled counts 2]; another count: `STOP Q12`). Change only the text named; append to each changed line ` (corrected 2026-12-12 under ADDENDUM-3; see that section)`; under your ADDENDUM-3 heading quote each line before and after.
- [S:286] `Commit **`a02ebe74…`**` becomes `Commit **`a02ebe77…`**` (`a02ebe74` then counts 0 in the file; git: `a02ebe77…` [V:225]).
- [S:284] `The sketches compiled as written so far (build under way)` becomes `The sketches were committed before any build (the commit is dated 04:39:14; (p1)'s first build began 04:39:39) and then compiled as written in (p1)` [AB:88; S:288].
- [S:276] `- A2 (RAN 04:38) ` becomes `- A2 (RAN by 04:37:48, the merge commit's date; first written as 04:38) `; [S:277] `- A3 (RAN 04:38): ` becomes `- A3 (RAN by 04:37:48, the merge commit's date; first written as 04:38): ` [AB:7, AB:88]. `- A4 (RAN 04:39)` [S:278] is after `X`'s date and stays.
- [S:331] the 06:13 read: first `/usr/bin/grep -l -F '12.69'` over every file of your `/private/tmp/sw2-b0b047/logs/` and of `<822c69>` you name, with the control `-F '27.59'` (found in `rr_wait.txt` at the drafter's read; `12.69` found in no file of `sw2-b0b047/logs` [CNT]). Then `20 s later **19.45** (≥ 8: waited)` becomes `20 s later **19.45** (≥ 8: waited; source: <file>)` if a file holds it, else `20 s later **19.45** (≥ 8: waited; this pair is in no kept file: `rr_wait.txt` holds the 06:14:37 and 06:19:38 reads)`.
- Proof: `diff` of `STATUS_before.md` against STATUS's first 361 lines prints exactly these five changed lines; anything else: `STOP Q12`.

## 6. Closing runs on `Z` (ruling 6; heavy, one at a time, slot rule before each)
Why these crates [READ, the `Cargo.toml` files at `N`]: main changed `coagent-cli` (`src/args.rs`, `src/identity_file.rs`, two tests, README) and `coagent-relay` (two tests and `red-controls/run.py`; no `src/`). `coagent-daemon` depends on `coagent-relay` (`crates/coagent-daemon/Cargo.toml:26`), and its tests run the `coagent` binary of `coagent-cli` as the relay (`tests/common/mod.rs:205`, `:685`; `tests/p1p_support/mod.rs:192`), though it is not in a `Cargo.toml`. `coagent-mcp` and `coagent-hook` depend on `coagent-ipc` alone, `coagent-scanner` on nothing; main changed none of these. So: the daemon and mcp suites (the red script's final run, as the verdict's (S) ran them [V:97-102]), the T1 "others" [V:93], and `-p coagent-relay -p coagent-cli`. Write this reason in STATUS.
- C1. `run.sh t1` (log `t1.log`). Expected [DR from the figures named]: `fmt exit=0`, `clippy exit=0`, `bins exit=0`; `others exit=0` with 16 `test result:` lines (15 `Running` + 1 `Doc-tests`), 34 passed, 0 failed, 0 ignored [V:93]; `relay-cli exit=0` with 26 `test result:` lines (24 `Running` + 2 `Doc-tests`), 200 passed, 0 failed, 5 ignored, 4 lines holding `SKIPPED` (printed under `--nocapture`; `B/tmpd` is on the case-insensitive system volume, as RELAY-NOTES' `tmpd` was) [RELAY-NOTES' R1 on main's tree, `STATUS_RELAY_NOTES.md:462`: its relay and cli trees `254e78d0…`, `d38a1254…` are `X`'s [COMP]]; `list exit=0`, and by program the `: test` names of `B/logs/list_final.txt` equal those of `<ev>/S/list_h.txt` (414 each; set difference empty both ways [CNT 414 in the check's file]). Then `git --no-optional-locks -C '<wt>' status --porcelain`: no line.
- C2. `run.sh red` (log `red.log`; about 89 min [V:97]). Expected [DR, V:98-102]: rows by program 226 (the script is unchanged from `H` [READ]), each `RED (as required)`, 0 `STILL GREEN`, 0 `BUILD OR HARNESS ERROR`; SW-9's row log first failing line `sw_scan.rs:87:5` "PrivateKey after 1000 clean bytes …"; SW-8's first non-fake `panicked at` `gate.rs:798:13`; `final clean run: green (89 test binaries; ignored under rulings: 2)`; `red exit=0`; in `B/tools/tmp/m1-daemon-red/final_green.log` summed 417 passed, 0 failed, 2 ignored (the rows add no test function), every `Running` path under `/private/tmp/sw3-a02ebe/target/`.
What each result means (exactly one, the first that applies):
- K1. A floor not met: `STOP Q-DISK`. A void log (2c): run once more; void twice: `STOP Q13`.
- K2. `fmt`, `clippy` or `bins` not 0: `STOP Q13` with the first error (a Note instead when every `Diff in`/warning names a file of main's 30 paths that `git -C '<wt>' diff --quiet 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac HEAD -- <file>` shows unchanged by you).
- K3. The final clean run's ONE failure is `rr_refused_bytes_shard_1` (the known flaky one [V:111-148]): slot rule, then `run.sh one coagent-daemon rr_refused rr_refused_bytes_shard_1` once (log `rr1_rerun.log`); green: both results in STATUS, a Note, go on; red: `STOP Q13` with both logs.
- K4. Any other existing test red (in `others`, `relay-cli` or the final clean run): for each, slot rule and ONE re-run alone with `run.sh one <pkg> <lib|target> <test>`; green: both results in STATUS, go on; red again: `STOP Q13` with both logs, saying by `git diff --name-only fc59c31c648cbfaf0d3c1846ca25af8904edc860 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` names whether its crate or a crate it runs changed in main.
- K5. A row not `RED (as required)`, or a row count other than 226: `STOP Q13` naming it.
- K6. All exits 0 and a count of C1 or C2 unlike the one named (binaries, passed, ignored, `SKIPPED`, list names, a path not under `B`): `STOP Q13` with both values.
- K0. None of these: step 7.

## 7. Scope and invariants at `Z`, by program (each list to a file under `B/merge/`; quote each output)
- `git -C '<wt>' diff --name-only <X> HEAD` exactly `BACKLOG.md` and `crates/coagent-daemon/tests/sw_scan.rs`; `<X> <T>` exactly the second; `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac HEAD` equals `fc59c31c648cbfaf0d3c1846ca25af8904edc860 a02ebe771486410f5ae92ca9618909863bc4e232` (9 lines, `cmp` silent); `merge-base --is-ancestor 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac HEAD` exits 0; `rev-list --count 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac..HEAD` prints 7 (your 4 [READ] + `X`, `T`, `Z`).
- S2 (no line under `src/`, no `build.rs`): `git -C '<wt>' diff -U0 <X> HEAD -- crates > /private/tmp/sw3-a02ebe/merge/s2_round.diff`, then `/usr/bin/python3 -B -I /private/tmp/sw3-a02ebe/sw3.py s2 /private/tmp/sw3-a02ebe/merge/s2_round.diff` prints `lines under src or in a build.rs: 0`. Control FIRST, over `git -C '<wt>' diff -U0 fc59c31c648cbfaf0d3c1846ca25af8904edc860 a02ebe771486410f5ae92ca9618909863bc4e232 -- crates` (your lane's code): a count above 0. Control at 0, or a count above 0 at `Z`: `STOP Q14` with the lines.
- Your brief's 24 protected sha256 at `Z` equal (your `<822c69>/out/protected.txt`, with its control; main changed none of the 24 paths [READ]); `crates/coagent-scanner` `05e1ed3b…` and `crates/coagent-policy` `46e6464b…` as at `H`; `apps` now `c7c8b6013595923f470ffb450367357f408ccecb` (`N`'s [READ]); `Cargo.lock` against `N`: exactly the one `+ "coagent-scanner",` line; `N`'s `BACKLOG.md` a byte prefix of `Z`'s. The byte scan of section 5 over `sw_scan.rs` (whole) and the three new commit messages, with its controls (a hit on a line byte-identical to `H`'s file: report it as such). Any unlike: `STOP Q14` naming it.

## 8. Push your branch, then READY (never `main`)
- `git -C '<wt>' ls-remote origin main scanner-wire`, quoted: `scanner-wire` not `H`: `STOP Q14`. Main not `N`: write it down and go on (no second merge in this order; Friday rules it).
- `git -C '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/scanner-wire' push origin scanner-wire`, quoted (expected `a02ebe7..<Z short>  scanner-wire -> scanner-wire`); never `main`, never an amend, a rebase or a force. Refused: git's lines whole, `STOP Q14: push refused: <reason>`.
- Read back `git -C '<wt>' ls-remote origin scanner-wire main`, quoted: `scanner-wire` = `Z`; otherwise `STOP Q14`.
- STATUS: tagged READ/RAN/REASONED/UNVERIFIED, one UNVERIFIED list, NOT DONE, STOPs; then `Head: <Z in full>` alone on a line, then exactly `READY FOR QA SCANNER-WIRE` (your brief's form; here it calls Friday's clean-clone check). Remove nothing: not `B`, `<sw2>`, `<822c69>`, your branch or worktree.

## 9. Figures of the helper files [COMP; filled by the drafter's run of the heredocs above]
- `sw3.py`: 1889 bytes, blob `0bf123a03271557ea3522af8d4dd4f34a5dbfe02`. `run.sh`: 2114 bytes, blob `ab7020e4240189ab4d25f492198cbf7a507ccfc6`. `rows.rs`: 2094 bytes, blob `39ca8218c0be440424479d28f5b4e1cfc1e30e9f`. Each heredoc of this file was taken from it by program (the `~~~` lines), its target path moved into the drafter's scratch, and run in `/bin/bash` 3.2.57 and in zsh: the two outputs equal (`cmp`), these figures; the BACKLOG heredoc over the computed `X` file gave `ecc02a56…`; `bash -n run.sh` silent. `sw3.py` was run in the drafter's scratch: `rows` on `H`'s `sw_scan.rs` gave `228c8498…` / 567 lines and refused a second apply (`NOT APPLIED`); `yt` on `H`'s `gate.rs` gave exactly the one-line diff at :613 and refused a second apply; `s2` gave 276 over `M..H` (your lane), 87 over `380a4eb8..H` (the fix round), 0 over `380a4eb8..H -- crates/coagent-daemon/tests`. Nothing was built.

## FOR FRIDAY'S CHECK AND THE LANDING (Friday's; the seat does nothing with this part)
- Her clean-clone check of `Z` (a clone by SHA in her scratch, not the project): `X` parents `H`, `N` and tree `4e67d759…` [COMP]; `X:BACKLOG.md` `dc758d79…` (465 414 B) = `N`'s file + `H`'s 2 920 B; `X..T` = `sw_scan.rs` only, numstat `<n> 0`; `T..Z` = `BACKLOG.md` only, `Z:BACKLOG.md` `ecc02a56…` (468 523 B) = `X`'s + the 3 109 B block; S2 0 with its control; `N..Z` = the 9 lane paths. Re-make (p2) in her own copy: Y-T by text (the old side counted 1), `--lib --test sw_scan` from an empty target: red at the deep test's last assertion with 40 entries; and (p1) green. The suites of step 6 if she wants the tree that lands re-run by a second pair of hands (the seat's run is the first with main's `coagent-cli` binary beside the daemon tests). `Z`'s tree is NOT computable ahead (`cargo fmt` lays out the rows): read it from the seat's STATUS and her clone.
- The landing [DR]: `Z` descends from `N` through `X`, so if `main` is still `N` when she rules, `main` moves by a FAST-FORWARD `N` → `Z` (the RELAY-NOTES form); a `--no-ff` merge of `Z` into `N` would also be conflict-free (merge-base `N`) and its tree would be `Z`'s. If `main` has moved past `N`, neither figure holds: a new merge-in (BACKLOG again, the same by-program form).
- Not done by anyone: the Y-T rows have not been compiled; the 40-entry red is reasoned; the relay-cli and others counts on `Z`'s tree are carried from runs on other trees.
