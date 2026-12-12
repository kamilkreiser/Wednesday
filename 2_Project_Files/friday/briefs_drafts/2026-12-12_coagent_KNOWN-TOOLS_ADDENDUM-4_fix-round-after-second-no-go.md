From Friday, 2026-12-12. Seat KNOWN-TOOLS only. ADDENDUM-4 to your brief: the fix round after the second check's NO GO at 88fd7ba8. READ WHOLE. Where this addendum and earlier ones differ, this addendum wins.

Your brief is `2026-12-11_coagent_KNOWN-TOOLS_brief.md`; this file sits beside it in Friday's `briefs_drafts`. You answer in your STATUS file and only there: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_KNOWN_TOOLS.md`. Write under a new heading `## ADDENDUM-4 (main 1d4f136d in; the fix round after the second NO GO)` at its end; its first line is the output of `date` when you open this file; then this file's `wc -l -c`. While you work the last line is `IN PROGRESS: ADDENDUM-4 <step>` (every 20 minutes during a long run, with the last load read). First re-read WHOLE your brief, ADDENDUM-1, -2, -3, this file and your STATUS, and say in STATUS that you did (again after any compaction). Your brief's OWNED and FORBIDDEN lists (section 5), protected table (section 6), rules (section 7), both RULED sections, and ADDENDUM-2's load-slot rule bind you, except where this order changes a named line. Where this order is wrong about the code or git, the code and git win and you say so in STATUS.

Tags: [RAN: …] = the drafter, or where it says so the second reader, ran that read (git read verbs on the repository, and `python3 -B -I` over `git show` output; never a build, a test or a write in the repository). [V:n] = line n of the verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_KNOWN_TOOLS_2_verdict.md` (271 lines; a CLAIM of the check until you see it). [DR] = the drafter's reasoning, not run: confirm it. Nobody built or ran anything of this order.

Names. `H` = `88fd7ba855d8a0b8364c385ab66a68178a434e87` (your head, the one checked). `X` = `8d4b3194f895f41025558b38c8c613a5346ca4af` (your first merge commit, parents `75805f2e…` then `M`). `M` = `fc59c31c648cbfaf0d3c1846ca25af8904edc860` (the main you took in under ADDENDUM-2). `MN` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (origin main: `git ls-remote origin refs/heads/main refs/heads/known-tools` printed `1d4f136d…` for main and `88fd7ba8…` for `known-tools` at 11:15:33 [RAN]; the check read the same main at 08:42:21 and 10:41:02 [V:17-18]). `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/known-tools'`. `<tools>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools'`. `<kt4>` = a NEW folder `/private/tmp/kt4-<6 hex>` (ADDENDUM-1 point 4: the system disk; 19 bytes, shorter than the check's `/private/tmp/qkt2-88fd7ba`, whose longest daemon socket path was 75 bytes of 103 [V:21] [DR]). `X4` = the merge commit Item A makes; `W` = the words commit (Item B); `T` = the test commit (Item C); `N` = your head after the last commit. SHAs in full in commands; in zsh write `"${H}:path"` with braces (`$H:c…` is a zsh modifier: unbraced it breaks the path; the drafter's own first read failed this way [RAN]).

**How every cargo run is made (the toolchain trap, closed).** The drive-local rustup holds two toolchains: `1.100.0-aarch64-apple-darwin`, whose `bin` lists `cargo-fmt` and `clippy-driver`, and `stable-aarch64-apple-darwin`, whose `bin` lists neither [RAN: `ls` of both `<tools>/rustup/toolchains/*/bin` folders, 11:2x]. Your own STATUS line 71 says a cargo started with `--manifest-path` from outside the repository picks `stable` [RAN: read]; the repository's `rust-toolchain.toml` names `1.100.0` with `rustfmt` and `clippy` [RAN: `git show H:rust-toolchain.toml`] but is read only from inside the tree. A run in a `/private/tmp` copy without the variable therefore runs `stable`, which cannot run fmt or clippy (another seat's run died this way today) [DR]. So every cargo command of this round, the red script included, is started in this one form, nothing else:
`RUSTUP_TOOLCHAIN=1.100.0 CARGO_NET_OFFLINE=true COAGENT_TOOLS=<tools> CARGO_TARGET_DIR=<target> COAGENT_TEST_TMP=<kt4>/tt/<name> TMPDIR=<kt4>/tmpd bash -c '. "<tree>/scripts/env.sh"; command -v cargo; rustc -V; <the command>; echo "exit=$?"' > <kt4>/logs/<name>.log 2>&1`
with `<tools>` and `<tree>` written out, `<the command>` a `cargo … --manifest-path "<tree>/Cargo.toml" …` (or the red script, Closing (b)). `scripts/env.sh` takes `COAGENT_TOOLS` when set and keeps a `CARGO_TARGET_DIR` already set (`scripts/env.sh:7`, `:20-22` at `H`) [RAN: read]. The result of a run is its `exit=` line, never the process's exit. **Void log:** it lacks `rustc 1.100.0 (0ef1bc386 2026-11-09)` [V:22], or its `command -v cargo` line is not `<tools>/cargo/bin/cargo`, or it holds `is not installed`, `syncing channel`, `downloading component` or `installing component`, or it has no `exit=` line; for a build into an empty target also: no line `Compiling coagent-policy v0.0.1 (<tree>/crates/coagent-policy)` with `<tree>` written out, or for clippy no line `Checking coagent-policy v0.0.1 (<tree>/crates/coagent-policy)` (clippy checks and does not compile the crate; the check's by-hand builds once compiled nothing [V:126]). `CARGO_NET_OFFLINE=true` is the check's own setting [V:220]; the red script already passes `--offline`. A void log: make the run once more; void twice: `STOP Q12`. Never `cargo fmt --all` without `--check`.

**Slot rule and floors.** ADDENDUM-2's load-slot rule stands (two `uptime` reads 20 s apart, both 1-minute loads below 8, before each heavy run; one heavy run of yours at a time; start and end times by `date`). Heavy = any build into an empty target, the red script, the daemon suite, clippy, `--list` when it compiles. Before each heavy run also `df -g /Volumes/Laptop-DEV /private/tmp`, both lines quoted: Available below 8 on the `/private/tmp` line or below 2 on `/Volumes/Laptop-DEV`: `STOP Q12: disk <volume> <n> GiB`, nothing started (11:2x: 130 and 34 [RAN]). After each heavy run: `pgrep -fl '<kt4>'` quoted (a line is a process of your own runs: stop that pid only, a Note).

**Where this order departs from your brief and its addenda (each binds over the line it names):** (1) brief section 7 "do NOT merge it in": Item A takes `MN` in, before any fix, by one merge commit. (2) The base for scope and for `BACKLOG.md`'s byte prefix is `X4` once Item A is done; `git diff --name-only MN N` must equal `git diff --name-only M H`. (3) Scratch is `<kt4>` (ADDENDUM-1 point 4), not `coagent/tools/tmp/kt/`; `9e10aa` and `4b5453` stay as they are: read and copy from them, write nothing into them. (4) The toolchain form above binds every cargo start (your brief had none). (5) The red script whole runs ONCE this round; a second only when an answer to a STOP orders it. (6) Item C's four new rows get NO red feature, no `cfg` branch and no red-script row (no product line this round, the coordinator's ruling); each is proven red by hand against its mutant; one BACKLOG entry says so (Item C). (7) Your brief's Final (f) and (g), ADDENDUM-2's raise-only probe and the two-head differential are NOT re-run: this round changes no line of `src/` but one doc comment in `known.rs` (Scope proves it), and the check found every (P) row right at `H` [V:92-99, V:115]. (8) The texts of the two BACKLOG appends carry the date 2026-12-12 as written, on any day (brief section 7 "dates from `date +%F`"), so the hash proofs hold. (9) ADDENDUM-2 Closing (c)'s "run it once more alone … green then: go on" is replaced by Closing (c)'s five-run rule below (the check's finding 6 against the coordinator [V:236]). (10) ADDENDUM-2 item 1d's `cmp -n` proof is replaced by Item A's helper (the check's finding 4 [V:234]). Nothing else of the brief or its addenda changes.

**STOP labels.** Your brief, ADDENDUM-1 to -3 and your STATUS use Q1 to Q10 and no higher [RAN: `/usr/bin/grep -o -i -E 'Q[0-9]+'` over the five files: 75 hits from Q1 to Q10, Q10 20 of them; control: the same pattern's `q01` hits, 12, are file names, not labels]. This order adds four, and nothing else: **Q11** = the merge-in (Item A) differs from what it names (main moved, the worktree not as named, a conflict in a path other than `BACKLOG.md`, a proof figure unlike); **Q12** = an item cannot be done as written (an anchor or count other than named, a path outside Scope, a compile error in lines this round wrote that survives the fix rule, a toolchain proof unlike, a disk below a floor, a run void twice); **Q13** = a new row or a mutant proof does not do what this order names (a new row red at `T`, a mutant not killed, killed at another statement); **Q14** = an existing test red at a head of yours after the rules below, `NOT GREEN` or a `RED MISSING` in the red script, or an fmt or clippy report in a file this round did not write that is not main's. The cause on the line above each STOP line. Each label fires once for each cause; the same cause met again after an answer: `STOP Q<n> AGAIN`; a different cause under a label already answered: a new `STOP Q<n>` with its cause. On any STOP: no push, fetch, reset, abort or force; remove nothing; wait.

## Why
`VERDICT: NO GO — head 88fd7ba855d8a0b8364c385ab66a68178a434e87` [V:1]. Read its BLUF [V:3-10], (M) [V:103-115], (W) [V:158-184], (O) [V:141-153], (G) [V:186-190], "Findings against the lane" [V:216-228] and "Closed fix list" [V:241-244] (you may read all of it). F-1 is closed [V:4, V:198]. ONE NO GO reason, N5, words only: five places say the two peer-read tools are refused in both modes for "a relative working directory" (and "a sandbox flag"); in the both-agree mode a relative working directory, and any sandbox flag that is not exactly JSON `true`, are allowed [V:5, V:172-182, V:217-219]. The words came, letter for letter, from ADDENDUM-2 item 5: the coordinator's fault, not yours [V:221, V:231]. F-3 is therefore not closed; F-4, F-5 and N-2 are [V:5, V:200-203]. A Major against your tests: `t30` (i) pins no rule of the new fallback; four mutants survive [V:110-113, V:223-226]. Suites green at `H` [V:6]; the daemon test `gb_c_another_sessions_witness_is_not_consumed` was not reproduced in 17 samples [V:7, V:142-149]. The merge-in with `MN` conflicts in `BACKLOG.md` alone [V:8, V:187-188].
**The coordinator's rulings for this round:** R-A: N5 is fixed in the words in all five places (the verdict's fix list [V:242]); no code changes. R-B: the Major's four rows ARE in the round [V:226, V:244], each proven against its mutant by hand. R-C: `MN` is taken in first, so the re-check judges one head. R-D: F-2, N-1, N-3 to N-7 and the coordinator's findings C-1 to C-7 stay out [V:199, V:204]; the landing words are the coordinator's (the check's rewrite of (iv) [V:253] is hers to use).

## Item A. Main `MN` taken in, before any fix
Facts. `git merge-base H MN` = `M`; `git rev-list --count M..MN` = 19 [RAN]. Main changed 30 paths past `M` [RAN: `git diff --name-only M MN | wc -l`; the check's figure, 30 [V:187]]: `BACKLOG.md`, 21 under `apps/desktop/`, 5 under `crates/coagent-cli/`, 3 under `crates/coagent-relay/`; nothing under `scripts/`, `crates/coagent-policy`, `crates/coagent-daemon`, `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml` [RAN: `git diff --stat M MN -- <those>` printed nothing]. Your side changed 13 paths past `M` [RAN: `git diff --name-only M H`; the check's figure 13 [V:78]]. The one path both changed is `BACKLOG.md`: `M`'s file (431 842 bytes) is a byte prefix of both `H`'s and `MN`'s [RAN, Python over `git show`]. So ONE conflict, `BACKLOG.md` (the check's figure [V:8, V:188]). `git -C '<wt>' cat-file -t 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` must print `commit` (the repository holds `MN`: `cat-file -t` printed `commit` in the project checkout, whose objects the worktree shares [RAN]).
A git command of Item A that fails in a way not named here: quote it whole, `STOP Q11`; never retry, abort, reset or force.
- A0. `ls /private/tmp`, quoted; your `<kt4>` name is not in it. `mkdir <kt4>` (no `-p`), then `mkdir <kt4>/logs <kt4>/merge <kt4>/words <kt4>/mut <kt4>/tt <kt4>/tmpd <kt4>/c <kt4>/d`. Then the toolchain proofs, each output quoted (light):
  - P0. `RUSTUP_TOOLCHAIN=1.100.0 RUSTUP_HOME=<tools>/rustup CARGO_HOME=<tools>/cargo <tools>/cargo/bin/rustup show active-toolchain` (paths written out, quoted). Required: it begins `1.100.0-aarch64-apple-darwin` and holds `overridden by environment variable RUSTUP_TOOLCHAIN` [DR: the form another seat's P0 required on this machine today].
  - P1. The same three variables, then `<tools>/cargo/bin/cargo fmt --version` and `<tools>/cargo/bin/cargo clippy --version`: each prints one line holding `0ef1bc386` [DR] and no `is not installed`.
  - P2. The control that shows the trap: `ls <tools>/rustup/toolchains/stable-aarch64-apple-darwin/bin` lists neither `cargo-fmt` nor `clippy-driver`; `ls <tools>/rustup/toolchains/1.100.0-aarch64-apple-darwin/bin` lists both [RAN].
  Any of P0 to P2 unlike: quote it, `STOP Q12`.
- A1. Write `date`. Quote `git -C '<wt>' ls-remote origin main known-tools`, `git -C '<wt>' rev-parse HEAD`, `git -C '<wt>' rev-parse --abbrev-ref HEAD`, `git --no-optional-locks -C '<wt>' status --porcelain`, `git -C '<wt>' cat-file -t 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`. In this order, the first unlike stops you: (1) origin main not `MN`: `STOP Q11: main is <the sha you read>, not 1d4f136d; take in which?` (do not take in any other); (2) origin `known-tools` or `HEAD` not `H`, or the branch not `known-tools`: `STOP Q11: <what differs>`; (3) a porcelain line: `STOP Q11: the worktree is not clean (quoted)`; (4) `cat-file` not `commit` (no fetch is allowed): `STOP Q11`.
- A2. Exactly `git -C '<wt>' merge --no-ff -m "Take main 1d4f136d in; BACKLOG.md: main's file first, then this branch's lines after fc59c31c's file" 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac` (no rebase, not through a local `main`), then `git -C '<wt>' diff --name-only --diff-filter=U`, quoted. Exactly one applies: **MA** the list is empty and `HEAD` is a new commit with parents `H` then `MN` (not expected): run A3's proofs on the committed file (marker control on a scratch copy with one planted `<<<<<<<` line); its blob not `8b7b25a3…`: `STOP Q11: BACKLOG merged by git as <id>; resolve how?`; all as named: A4. **MB** the list is exactly `BACKLOG.md`: A3. **MC** any other path: `STOP Q11: conflict in <each path>`; do not resolve, abort or commit. **MD** anything else: `STOP Q11`.
- A3. Before any rewrite: `xxd -p '<wt>/BACKLOG.md' > <kt4>/merge/BACKLOG.conflicted.hex`; `/usr/bin/grep -c -E '^(<<<<<<<|=======$|>>>>>>>|\|\|\|\|\|\|\|)' '<wt>/BACKLOG.md'` prints 3 or 4 (the control for the 0 below; other: `STOP Q11`). Then `git -C '<wt>' cat-file blob 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac:BACKLOG.md > <kt4>/merge/MN_BACKLOG.md`, the same for `H` (`H_BACKLOG.md`) and `M` (`M_BACKLOG.md`). The coordinator's ruling (BACKLOG append-only, both sides kept): main's file whole first, then the bytes your branch added after `M`'s file; built from the blobs, never from the conflicted file:
  `{ cat <kt4>/merge/MN_BACKLOG.md; tail -c +431843 <kt4>/merge/H_BACKLOG.md; } > '<wt>/BACKLOG.md'`
  Then write the helper with ONE command (every line between the `~~~` lines byte for byte, taken from this file by program, by line numbers you print first) and run it as `python3 -B -I <kt4>/merge/kt4_merge.py '<wt>/BACKLOG.md' <kt4>/merge/MN_BACKLOG.md <kt4>/merge/H_BACKLOG.md <kt4>/merge/M_BACKLOG.md`:
~~~
cat > <kt4>/merge/kt4_merge.py <<'KT4_MERGE_END'
import sys
res, mn, h, m = (open(p, 'rb').read() for p in sys.argv[1:5])
def sub(small, big):
    want, i = small.split(b'\n'), 0
    for line in big.split(b'\n'):
        if i < len(want) and line == want[i]:
            i += 1
    return i == len(want), i
print('result bytes', len(res), 'lines', res.count(b'\n'))
print('lane bytes', len(h) - len(m), 'M a prefix of H', h.startswith(m), 'M a prefix of MN', mn.startswith(m))
print('MN a prefix of result', res.startswith(mn), 'the rest is the lane bytes', res[len(mn):] == h[len(m):])
for name, b in (('M', m), ('MN', mn), ('H', h)):
    print('subsequence', name, *sub(b, res))
print('control: MN a subsequence of H', *sub(mn, h))
KT4_MERGE_END
~~~
  (In the `cat` line write `<kt4>` out.) Proofs, each quoted: the helper prints `result bytes 476897 lines 2480`; `lane bytes 14403 M a prefix of H True M a prefix of MN True`; `MN a prefix of result True the rest is the lane bytes True`; `subsequence M True 2289`, `subsequence MN True 2447`, `subsequence H True 2323`; and its must-fire control `control: MN a subsequence of H False 2288` [RAN: the drafter's Python over the three `git show` blobs; the lane bytes are the check's figure, 14 403 [V:188]]. `git -C '<wt>' hash-object BACKLOG.md` (no `-w`) prints `8b7b25a3c26dfc0a8f67c5556e91c7a5456e3a67` (the check's figure [V:188]; the drafter's rebuild gives the same id [RAN], its control: the same function gives `git rev-parse` of `H:BACKLOG.md` and `MN:BACKLOG.md`); the marker grep over the file prints 0. Any unlike: quote it, do not stage, `STOP Q11`. All as named: `git -C '<wt>' add BACKLOG.md` and `git -C '<wt>' commit -m "<the A2 text>"`.
- A4. Quoted: `git -C '<wt>' log -1 --format='%H %P %T'`: parents `H` then `MN`; tree `099c7ff88dd33cb1fa4b0a0819df0ed8bc417b1b` (the check's figure, its scratch merge's tree [V:188]). `git -C '<wt>' rev-parse HEAD:BACKLOG.md` prints `8b7b25a3c26dfc0a8f67c5556e91c7a5456e3a67`. `git -C '<wt>' diff --name-only 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac HEAD > <kt4>/merge/mn_head.txt` and `git -C '<wt>' diff --name-only fc59c31c648cbfaf0d3c1846ca25af8904edc860 88fd7ba855d8a0b8364c385ab66a68178a434e87 > <kt4>/merge/m_h.txt`: `cmp` silent (13 lines each); `git -C '<wt>' diff --name-only 88fd7ba855d8a0b8364c385ab66a68178a434e87 HEAD > <kt4>/merge/h_head.txt` and `git -C '<wt>' diff --name-only fc59c31c648cbfaf0d3c1846ca25af8904edc860 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac > <kt4>/merge/m_mn.txt`: `cmp` silent (30 lines each); porcelain prints no line. Any unlike: both values, `STOP Q11`; no push. STATUS: `X4` in full. No build between the merge and Item B.

## Item B. N5: the five places say which refusal holds in which mode (one commit, `W`)
**What the code decides at `H`, and the sentence that rests on it** [RAN: each line printed by `git show "${H}:<path>"`]:
- Both mode views, a sandbox flag: `classify` sets `sandbox_disabled` from `dangerouslyDisableSandbox` read as a JSON bool, `.and_then(Value::as_bool).unwrap_or(false)` (`crates/coagent-policy/src/action.rs:671-674`); `assess` raises a set flag to T3 with `Reason::SandboxBypass` (`crates/coagent-policy/src/engine.rs:606-607`); `refused_class` reads that reason as the sandbox class (`engine.rs:1098`). So JSON `true` is refused in both views; `"yes"`, `1`, `null`, `"false"` give no reason line.
- The owner's ALLOW only: `owner_input_facts` sets `sandbox_flag_not_false` when the flag is present with any value but JSON `false`, and `cwd_not_absolute` when the hook's working directory is not absolute (`crates/coagent-policy/src/owner_mode.rs:88-92`); `refused_class` reads them only when owner facts are given (`engine.rs:1068`, `:1074`, folded into the sandbox class at `:1098` and the unresolved class at `:1109`); the doc says "Read ONLY by the owner origin's step [7c]" (`owner_mode.rs:71-72`).
- The both-agree view and a relative working directory: its only unresolved test looks at `Target::Path` targets whose role is not `Mentioned` or `InText` (`engine.rs:1080-1086`); the peer reads' targets are a `Target::Tool` and the raw input (`action.rs:486-496` builds the tool target; the `None` branch keeps "the kind and the targets above", `action.rs:514-517`), no path target. So nothing in that view reads the working directory for these calls.
- An excluded name in the input: denied in both views, and with no view. `classify` scans the raw input as free text and adds each piece as an `InText` path target (`action.rs:594-597`, `:606-616`, `:636-640`); `assess` sets `excluded` for an `InText` target that matches an exclusion (`engine.rs:419-420`); step [5] returns `Deny { Excluded }` before any mode step runs (`engine.rs:782-799`). The check's measured table agrees [V:179]. [RAN: the second reader's read at `H`]
- "Refused" and "denied" are two different steps: "refused" is step [7c]'s `Deny { BypassRefused }` (both-agree) or the owner's refusal (`engine.rs:925-932`); "denied" is step [5]'s `Deny { Excluded }`. The sentence uses each word for its own step.
- The check's measured table agrees with each line [V:174-182]: flag `true` refused / refused; flag `"yes"`, `1`, `null`, `"false"` refused / **allowed**; working directory `rel`, empty, `./x` refused / **allowed**; an excluded name denied / denied. A flag that is absent or JSON `false` is not refused in either view.
- §10 rules 40 and 42 of `docs/POLICY.md` (`:815`, `:823` at `H`) already say the owner's half for every tool [RAN: read]. Rule 40 says "any value but the JSON `false`", which includes `true`. So the new words name the second flag group as "neither JSON `true` nor JSON `false`": "those two" must not take in `true`, which the both-agree view refuses.
The new words (one wording for all five places, the citation adapted to the file; no "never", "every", "only", "always" or "all" in them): "unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and 42), while the both-agree view allows those two".

**The five places at `H`** [RAN: printed with `git show`; each OLD text counted 1 by Python `str.count` over the blob, each NEW 0]:
1. `docs/POLICY.md:165` (§3 row, one line): OLD `allowed in both mode views for a bound session unless another refusal applies (a sandbox flag, a relative working directory, an excluded name) |`; NEW in file `p1_new` below. The row stays one line (687 columns [RAN: second reader]; the file's widest is 2 350 [RAN]).
2. `docs/POLICY.md:267-270` (§3a; the claim is at `:267-268`, [V:162]; `:269-270` are rewrapped with it, their words unchanged): OLD the four lines in `p2_old`; NEW the seven lines in `p2_new` (104, 105, 101, 108, 108, 106, 79 columns; the paragraph's widest at `H` is 113 [RAN]; no new line begins with `| \``, so `t12_docs`' count of §3a rows stays 24 [RAN: simulated]).
3. `docs/POLICY.md:871-875` (§11; the claim is at `:871-872`, [V:163]): OLD the five lines in `p3_old`; NEW the eight lines in `p3_new` (115, 109, 111, 114, 112, 113, 105, 86 columns; the bullet's widest at `H` is 116 [RAN]). "a tool the gate has not been taught" stays on one line (the file holds it 5 times before and after [RAN: simulated]). `(\`t30\`, rows (b))` now stands after the allow claim it backs; the both-agree half is pinned by no row (the check's READ [V:128]).
4. `crates/coagent-policy/src/known.rs:107-108` (the doc of `Strict::OwnPeerRead`, [V:164]): OLD the two lines in `p4_old`; NEW the six lines in `p4_new` (107, 92, 113, 109, 113, 60 columns; the block's widest at `H` is 113 [RAN]).
5. `BACKLOG.md:2322` at `H` ([V:165]; append-only, so not edited): line B-1 of the block below corrects it.
`:2321` (the F-1 note) is true and stays [V:168]. The comment `action.rs:515-517` ("allowed by a mode for a bound session") names no refusal list and is not one of the five [V:158-170]: not touched.

**How.** Write the eight text files with the commands between the `~~~` lines, byte for byte (taken from this file by program, by line numbers you print first; `<kt4>` written out), then the helper, then apply each pair once:
~~~
cat > <kt4>/words/p1_old <<'KT4_P_END'
allowed in both mode views for a bound session unless another refusal applies (a sandbox flag, a relative working directory, an excluded name) |
KT4_P_END
cat > <kt4>/words/p1_new <<'KT4_P_END'
allowed in both mode views for a bound session unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and 42), while the both-agree view allows those two |
KT4_P_END
cat > <kt4>/words/p2_old <<'KT4_P_END'
session with the link open, unless another refusal applies (a sandbox flag, a relative working directory, an
excluded name). Whether APPROVE may offer "allow for this session" for them is the owner's decision, built later
(BACKLOG). With a string `command` field either name is a terminal command (§3). Any other name under our prefix
is strict until it is built and given its own line.
KT4_P_END
cat > <kt4>/words/p2_new <<'KT4_P_END'
session with the link open, unless the call is refused or denied on another ground: in both mode views a
`dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the
owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON
`false`, and a hook working directory that is not absolute, are refused too (§10 rules 40 and 42), while the
both-agree view allows those two. Whether APPROVE may offer "allow for this session" for them is the owner's
decision, built later (BACKLOG). With a string `command` field either name is a terminal command (§3). Any
other name under our prefix is strict until it is built and given its own line.
KT4_P_END
cat > <kt4>/words/p3_old <<'KT4_P_END'
  the two calls are allowed for a bound session with the link open, unless another refusal applies (a sandbox flag,
  a relative working directory, an excluded name) (`t30`, rows (b)); with no mode they ask every time on the red
  card as before, without the line "a tool the gate has not been taught" (`t30`, rows (a)); after the link closed
  with the session tainted they ask in every view (`t30`, rows (f)). Nothing outside this crate builds an
  `OwnerAllow`, so the daemon does not yet reach the owner's ALLOW (lane DAEMON-MODE).
KT4_P_END
cat > <kt4>/words/p3_new <<'KT4_P_END'
  the two calls are allowed for a bound session with the link open (`t30`, rows (b)), unless the call is refused or
  denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an
  excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value
  that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too
  (§10 rules 40 and 42), while the both-agree view allows those two; with no mode they ask every time on the red
  card as before, without the line "a tool the gate has not been taught" (`t30`, rows (a)); after the link closed
  with the session tainted they ask in every view (`t30`, rows (f)). Nothing outside this crate builds an
  `OwnerAllow`, so the daemon does not yet reach the owner's ALLOW (lane DAEMON-MODE).
KT4_P_END
cat > <kt4>/words/p4_old <<'KT4_P_END'
    /// the owner decides); no reason line and no refused class of its own, so a mode allows it for a bound
    /// session unless another refusal applies (a sandbox flag, a relative working directory, an excluded name).
KT4_P_END
cat > <kt4>/words/p4_new <<'KT4_P_END'
    /// the owner decides); no reason line and no refused class of its own, so a mode allows it for a bound
    /// session unless the call is refused or denied on another ground: in both mode views a
    /// `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the
    /// owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON
    /// `false`, and a hook working directory that is not absolute, are refused too (docs/POLICY.md §10, rules 40
    /// and 42), while the both-agree view allows those two.
KT4_P_END
cat > <kt4>/kt4_swap.py <<'KT4_SWAP_END'
import sys
target, old_file, new_file = sys.argv[1:4]
def text(p):
    b = open(p, 'rb').read()
    return b[:-1] if b.endswith(b'\n') else b
old, new = text(old_file), text(new_file)
src = open(target, 'rb').read()
print('before old', src.count(old), 'new', src.count(new))
if src.count(old) != 1:
    print('NOT APPLIED')
    sys.exit(1)
dst = src.replace(old, new, 1)
open(target, 'wb').write(dst)
print('after old', dst.count(old), 'new', dst.count(new), 'bytes', len(src), len(dst))
KT4_SWAP_END
~~~
  Proofs of the files, quoted: `wc -c` of `p1_old` … `p4_new` in that order: 145, 477, 388, 720, 536, 874, 221, 601 [RAN: computed from the same texts by the drafter's verifier, re-run by the second reader]. Unlike: write them once more; unlike again: `STOP Q12`. Then `python3 -B -I <kt4>/kt4_swap.py '<wt>/docs/POLICY.md' <kt4>/words/p1_old <kt4>/words/p1_new`, the same with `p2_*` and `p3_*`, then `'<wt>/crates/coagent-policy/src/known.rs'` with `p4_*`. Each prints `before old 1 new 0` and `after old 0 new 1` [RAN: simulated on `H`'s blobs]. Then `git -C '<wt>' hash-object docs/POLICY.md` prints `b99b018fcc3b7b5ac4a1deb43bda56129fcd1997` (983 lines, 88 416 bytes) and `git -C '<wt>' hash-object crates/coagent-policy/src/known.rs` prints `a4beaac2f9dda2e29db4d12e2b973e967ec59d62` (169 lines, 12 802 bytes) [RAN: simulated]. Any unlike: restore that file from `X4` (`git -C '<wt>' show "${X4}:<path>" > '<wt>/<path>'`), apply once more; unlike again: `STOP Q12`.
**The BACKLOG append (block B, two entries: the N5 correction, and the daemon clock test).** The `gb_c_…` test lives in `crates/coagent-daemon/tests/gb_call_bound.rs`; the daemon crate is FORBIDDEN to you (brief section 5, "every other crate (`crates/coagent-daemon/**` above all …)"). So no edit to it; one open entry records it, in the words the check offered [V:153], with the clock fields read at `MN` (`crates/coagent-daemon/src/engine.rs:1543-1545`; the compare is `gb_call_bound.rs:216` and `:221`) [RAN: read]. Append with ONE command, every line between the `~~~` lines byte for byte:
~~~
cat >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/known-tools/BACKLOG.md' <<'KT4_BLOCK_B_END'
- Correction (KNOWN-TOOLS fix round 2, 2026-12-12; the independent check's N5, by the coordinator's ruling), on the correction above that begins "Correction (KNOWN-TOOLS fix round, 2026-12-12; the independent check's F-3": its list "(a sandbox flag, a relative working directory, an excluded name)" was said of both mode views and holds as written for the owner's ALLOW alone. As built, the two peer reads are allowed in the mode views for a bound session with the link open unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true` is refused and an excluded name in the input is denied; in the owner's ALLOW a `dangerouslyDisableSandbox` present with a value that is neither JSON `true` nor JSON `false`, and a hook working directory that is not absolute, are refused too (docs/POLICY.md §10 rules 40 and 42), while the both-agree view allows those two (docs/POLICY.md, its §3 row, §3a and §11, and the doc of `Strict::OwnPeerRead` in crates/coagent-policy/src/known.rs now say so).
- [ ] coagent-daemon tests: `gb_c_another_sessions_witness_is_not_consumed` compares the whole session status, clock fields included, so it can go red when a second passes between its two reads
  - Where: crates/coagent-daemon/tests/gb_call_bound.rs (the `assert_eq!` with the message "(c) nothing handed out", against the status read before it); crates/coagent-daemon/src/engine.rs (the status fields `not_connected_since`, `last_proven_frame_s` and `oldest_unacked_s`, whole seconds elapsed, worked out at each status read)
  - Symptom: red once at `fc59c31` in the KNOWN-TOOLS fix round (its daemon suite), the two status objects differing in `last_proven_frame_s` alone (1 against 0); green when re-run alone; not reproduced in 17 runs of the independent check on four trees
  - Why deferred: the daemon crate is outside lane KNOWN-TOOLS (the coordinator's ruling); a fix (compare the status without the three elapsed-seconds fields, as the file's own `counts()` helper leaves them out) is for the daemon's owner
  - Discovered: 2026-12-12, lane KNOWN-TOOLS's fix round and its second independent check
KT4_BLOCK_B_END
~~~
  Proofs [RAN: `X4`'s computed file + this block]: `BACKLOG.md` 2 486 lines, 479 055 bytes; `git -C '<wt>' hash-object BACKLOG.md` `1e54a93bcebc843180c0c97b7b69c0cc3cea3e83`; `git -C '<wt>' cat-file blob "${X4}:BACKLOG.md" > <kt4>/merge/X4_BACKLOG.md`, `head -c 476897 '<wt>/BACKLOG.md' > <kt4>/merge/w_head.bin`, `cmp <kt4>/merge/w_head.bin <kt4>/merge/X4_BACKLOG.md`: silent (two files of equal length; no `cmp -n`); `tail -c +476898` of it to `<kt4>/merge/block_b.bin`: `git hash-object --no-filters <kt4>/merge/block_b.bin` `16cd5ff22b85e80345a029e67761f4e30969a9b9` (2 158 bytes, 6 lines). Unlike the first time: restore `X4`'s blob into `BACKLOG.md`, write once more; unlike again: `STOP Q12`.
**Proof by program that the old words are gone (with its control).** Write `<kt4>/words/kt4_count.py` with ONE command:
~~~
cat > <kt4>/words/kt4_count.py <<'KT4_COUNT_END'
import re, sys
old = 'another refusal applies (a sandbox flag, a relative working directory, an excluded name)'
new = 'unless the call is refused or denied on another ground: in both mode views a `dangerouslyDisableSandbox` of JSON `true`'
for p in sys.argv[1:]:
    s = re.sub(r'\s+', ' ', open(p, encoding='utf-8').read().replace('///', ' '))
    print(p.rsplit('/', 1)[-1], 'old', s.count(old), 'new', s.count(new))
KT4_COUNT_END
~~~
  Control first: run it over `git show` copies of `H`'s three files (`<kt4>/words/H_POLICY.md`, `H_known.rs`, `H_BACKLOG.md`): `old 3 new 0`, `old 1 new 0`, `old 1 new 0`. Then over the three worktree files: `POLICY.md old 0 new 3`, `known.rs old 0 new 1`, `BACKLOG.md old 1 new 1` (the BACKLOG keeps `:2322` as written; it is append-only, and B-1 corrects it) [RAN: simulated]. Control silent (an `old 0` at `H`): `STOP Q12`. Any other figure: `STOP Q12`.
**Tests of the words (before the commit).** In the worktree, own target `<kt4>/target-w` (its first build is heavy: slot rule): `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-policy --locked --test t12_docs`, `--test t25_owner_allow -- --exact docs_name_the_owner_origin`, `--test t21_bypass_refusals -- --exact the_word_list_and_the_steps_are_documented`, each `test result` line quoted. Expected: all ok (`t25`'s 36 pinned phrases are each still found in the new file, and the §3a sentence and its 24 rows are unchanged [RAN: simulated]). A pinned phrase broken: your brief's `STOP Q4`. Red for any other cause: `STOP Q14` with the log. All green: commit `W`: `coagent-policy docs: the peer-read allow sentences say which refusal holds in which mode (KNOWN-TOOLS fix round 2, N5); BACKLOG: the correction, and the daemon's clock test`.

## Item C. The Major: four rows that pin the fallback's rules (one commit, `T`)
**The finding** [V:223-226]: "`t30` (i) pins no rule of the new fallback": four mutants of `glob_credential_name` survive (`crates/coagent-policy/src/action.rs:728-746` at `H` [RAN: read]); "Fix: add `{src,lib}/.env` and `.env/..` to the credential rows, and `.env{,.local}` and `/src/main.rs` to the 'no added target' rows." One row per survivor, each held by planting its mutant by hand. **Which row kills which mutant** (the mutant texts are the check's anchors [V:55-57, V:70]; each counted 1 at `H` [RAN]):
| mutant [V] | what it breaks | row | why the row sees it [DR from the code at `H`] |
|---|---|---|---|
| Y-W [V:112] | the guard reads the whole `glob` | `{src,lib}/.env` (credential) | the splitter refuses it (a brace); its last part `.env` is clean, so `H` adds the `.env` target [V:98]; under Y-W the brace in an earlier part stops the fallback: no target, so link Open, no view is not the T3 `CredentialPath` card |
| Y-D [V:111] | `.` and `..` parts not skipped | `.env/..` (credential) | `H` skips `..` and reads `.env` [V:98]; under Y-D the last part is `..`, no credential match, no target |
| Y-G [V:110] | the last-part guard removed | `.env{,.local}` (no added target) | `H` stops at the guard: no target, as the search without `glob` [V:99]; under Y-G the part `.env{,.local}` matches `.env*` and adds a target, so `t30:868`'s `a.targets == a0.targets` fails |
| MY-3 [V:113] | the credential test skipped for a refused glob | `/src/main.rs` (no added target) | the splitter refuses it (empty first part); `H` reads `main.rs`, matches no credential pattern: no target; under MY-3 `main.rs` is added as a target, so the same assert fails |
The four strings occur 0 times in `t30` at `H`; control `".ENV"` 1 [RAN: Python count over the blob].
**The edit.** In `crates/coagent-policy/tests/t30_own_inbox_tools.rs`, four replacements, each by `kt4_swap.py` from two files written by ONE command:
~~~
cat > <kt4>/words/t1_old <<'KT4_T_END'
const CREDENTIAL_GLOBS: [&str; 15] = [
KT4_T_END
cat > <kt4>/words/t1_new <<'KT4_T_END'
const CREDENTIAL_GLOBS: [&str; 17] = [
KT4_T_END
cat > <kt4>/words/t2_old <<'KT4_T_END'
    "../.env",
KT4_T_END
cat > <kt4>/words/t2_new <<'KT4_T_END'
    "../.env",
    "{src,lib}/.env",
    ".env/..",
KT4_T_END
cat > <kt4>/words/t3_old <<'KT4_T_END'
        for g in &CREDENTIAL_GLOBS[..13] {
KT4_T_END
cat > <kt4>/words/t3_new <<'KT4_T_END'
        for g in &CREDENTIAL_GLOBS[..15] {
KT4_T_END
cat > <kt4>/words/t4_old <<'KT4_T_END'
const OTHER_GLOBS: [&str; 6] = ["*", "*.rs", "*.env", "{.env,x}", "env*", ".e[n]v*"];
KT4_T_END
cat > <kt4>/words/t4_new <<'KT4_T_END'
/// `.env{,.local}` holds a brace in its last part, so it gets no target (a limit, recorded in BACKLOG); `/src/main.rs`
/// is refused by the pattern splitter and its last part names no credential file.
const OTHER_GLOBS: [&str; 8] = [
    "*",
    "*.rs",
    "*.env",
    "{.env,x}",
    "env*",
    ".e[n]v*",
    ".env{,.local}",
    "/src/main.rs",
];
KT4_T_END
~~~
  Each swap prints `before old 1 new 0`; after: `t1` old 0 new 1, `t2` old 1 new 1 (its new text holds the old line), `t3` old 0 new 1, `t4` old 0 new 1 [RAN: simulated]. So the two new credential rows come after the seven F-1 spellings and before `*.pem`, and the excluded loop's `[..15]` covers all fifteen `.env` spellings (`*.pem` and `id_rsa` stay out of it, as before). Then `cargo fmt --manifest-path '<wt>/Cargo.toml' -p coagent-policy` (in the cargo form; light), and `git -C '<wt>' diff --stat`: one file, `t30`. Before fmt, the file's `hash-object` is `61cbdba582b7b2ac72de64cc8ee6ba5b44382de6` [RAN: simulated] (quote it). A swap count, this hash or the `--stat` unlike: restore `t30` from `W` (`git -C '<wt>' show "${W}:crates/coagent-policy/tests/t30_own_inbox_tools.rs" > '<wt>/crates/coagent-policy/tests/t30_own_inbox_tools.rs'`), write the eight files and apply the four swaps once more; unlike again: `STOP Q12`. If fmt changes layout, rustfmt's layout is accepted when it touches only lines this round wrote (quote `git diff` of the fmt change); any other line: `STOP Q12`. Fix rule: the sketch above is the specification; if it does not compile, fix the Rust inside the lines this round wrote only, keeping each row string, `17`, `[..15]` and `8`; say what you changed. A fix needing any other change: `STOP Q12` with the compiler's first error.
  What the rows then require [DR, from `t30:820-881` at `H`]: each new credential spelling gets `.env`'s answers in every view, surface, link phase, and with `**/.env*` excluded `deny:Excluded` (its target is `<root>/.env`, the target `.env` gets [V:98]); each new other row has `a.targets == a0.targets` and the codes of the search with no `glob`. `REACH T30-I` rises from 876 to 1 008: per link phase 17 × 3 × 5 (was 15) + 15 × 3 × 5 (was 13) + 8 × 3 (was 6) = 255 + 225 + 24 = 504; two phases [DR: arithmetic from the loops; 876 is ADDENDUM-2's figure].
  Commit `T`: `coagent-policy t30: four rows that pin the rules of the glob fallback (KNOWN-TOOLS fix round 2, the check's Major)`. Record in STATUS, at `T`, the line numbers of `assert!(ok, "T30-I: Grep glob` and of `assert_eq!(a.targets, a0.targets, "T30-I targets: glob {g}")` (`grep -n`; before fmt the drafter's count gives 856 and 881 [RAN: simulated]; at `H` 843 and 868).
**The BACKLOG append (block C: the four rows are held by hand-applied mutants).** Before commit `T`, append with ONE command:
~~~
cat >> '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/known-tools/BACKLOG.md' <<'KT4_BLOCK_C_END'
- [ ] coagent-policy tests (KNOWN-TOOLS fix round 2): four rows of `t30` (i) are held by mutants applied by hand, not by red-control rows
  - Where: crates/coagent-policy/tests/t30_own_inbox_tools.rs (`CREDENTIAL_GLOBS` rows `{src,lib}/.env` and `.env/..`; `OTHER_GLOBS` rows `.env{,.local}` and `/src/main.rs`); crates/coagent-policy/src/action.rs `glob_credential_name`; crates/coagent-policy/red-controls.sh
  - Symptom: each row was shown red under one mutant of the fallback for a `glob` the pattern splitter refuses (the guard read on the whole `glob`; `.` and `..` parts not skipped; the last-part guard removed; the credential test skipped), applied by its text in a scratch copy, and green without it; no `cfg` variant and no row of the red script names them, so a whole run of the red script does not show their red
  - Why deferred: the coordinator's ruling: a red variant is a product line, and this round adds none for these rows
  - Discovered: 2026-12-12, the second independent check of lane KNOWN-TOOLS (its mutants of the fallback survived the lane's tests)
KT4_BLOCK_C_END
~~~
  Proofs [RAN: computed]: `BACKLOG.md` 2 491 lines, 480 131 bytes, `hash-object` `a3051b3e0509b7f15f430a17e042f7fa943bc02c`; `W`'s file (`1e54a93b…`, 479 055 bytes) a byte prefix (`head -c 479055` of the file to `<kt4>/merge/t_head.bin`, `cmp` with `git -C '<wt>' cat-file blob "${W}:BACKLOG.md"` written to `<kt4>/merge/W_BACKLOG.md`: silent); the appended part (`tail -c +479056` of the file to `<kt4>/merge/block_c.bin`, `git hash-object --no-filters` of it) `11223a00838f4b98acd052c6011f3a0cf63711c9` (1 076 bytes, 5 lines). Unlike: restore `W`'s blob, once more; again `STOP Q12`. Then commit `T` with both files (the proofs below run on `git archive` copies of `T`, so `T` comes first; a `STOP Q13` below leaves `T` local and unpushed, and the answer says whether block C stays).
**Proofs at `T`** (logs under `<kt4>/logs/`, named in STATUS):
- C1. Clean. `mkdir <kt4>/c/clean` and `git -C '<wt>' archive <T> | tar -x -C <kt4>/c/clean`. Slot rule. In the cargo form, tree `<kt4>/c/clean`, own EMPTY target `<kt4>/c/tclean`: `cargo test --manifest-path <kt4>/c/clean/Cargo.toml -p coagent-policy --locked --test t30_own_inbox_tools -- --test-threads=1 --nocapture`. Required: every test of the file `ok`, `0 failed`, the number passed equal to the file's `#[test]` count (`/usr/bin/grep -c '#\[test\]'` over the file, quoted: 9, the same as at `H` [RAN: the same grep over `git show` at `H` prints 9]; this round adds no test function), and the line `REACH T30-I: 1008 decisions`.
- C2. Each mutant by hand. For `<m>` = `yw yd yg my3`: `mkdir <kt4>/mut/<m>` and `git -C '<wt>' archive <T> | tar -x -C <kt4>/mut/<m>`. The mutant texts, written by ONE command (byte for byte; the check's anchors [V:55-57, V:70], counted at `H` [RAN]):
~~~
cat > <kt4>/mut/yw_old <<'KT4_M_END'
            if part.contains(['\\', '[', ']', '{', '}']) {
KT4_M_END
cat > <kt4>/mut/yw_new <<'KT4_M_END'
            if glob.contains(['\\', '[', ']', '{', '}']) {
KT4_M_END
cat > <kt4>/mut/yd_old <<'KT4_M_END'
.find(|c| !c.is_empty() && *c != "." && *c != "..")?;
KT4_M_END
cat > <kt4>/mut/yd_new <<'KT4_M_END'
.find(|c| !c.is_empty())?;
KT4_M_END
cat > <kt4>/mut/yg_old <<'KT4_M_END'
            if part.contains(['\\', '[', ']', '{', '}']) {
                return None;
            }
            part.to_string()
KT4_M_END
cat > <kt4>/mut/yg_new <<'KT4_M_END'
            part.to_string()
KT4_M_END
cat > <kt4>/mut/my3_old <<'KT4_M_END'
            part.to_string()
        }
    };
KT4_M_END
cat > <kt4>/mut/my3_new <<'KT4_M_END'
            return Some(part.to_string());
        }
    };
KT4_M_END
~~~
  Then `python3 -B -I <kt4>/kt4_swap.py <kt4>/mut/<m>/crates/coagent-policy/src/action.rs <kt4>/mut/<m>_old <kt4>/mut/<m>_new` for each. Required prints: `yw` before old 1 new 0, after old 0 new 1; `yd` before 1 0, after 0 1; `yg` before 1 1, after 0 1 (its new text is the old's last line); `my3` before 1 0, after 0 1 [RAN: simulated on `H`'s `action.rs`, which `T` does not change]. Then `diff -r -u <kt4>/c/clean <kt4>/mut/<m>`, quoted: one file (`action.rs`), one hunk, the old lines out and the new in. Any unlike: `STOP Q12`. Slot rule; in the cargo form, tree `<kt4>/mut/<m>`, own EMPTY target `<kt4>/mut/t<m>`: `cargo test --manifest-path <kt4>/mut/<m>/Cargo.toml -p coagent-policy --locked --test t30_own_inbox_tools -- --exact a_grep_glob_naming_a_credential_file_asks_on_the_red_card --nocapture`. Expected first panic [DR from the loops' order: link `Open` first, the rows in array order; earlier rows unchanged by each mutant]:
  - `yw`: `panicked at crates/coagent-policy/tests/t30_own_inbox_tools.rs:<the T30-I line recorded at T>:`, message beginning `T30-I: Grep glob {src,lib}/.env Open`.
  - `yd`: the same line, message beginning `T30-I: Grep glob .env/.. Open`.
  - `yg`: `…t30_own_inbox_tools.rs:<the targets line recorded at T>:`, message holding `T30-I targets: glob .env{,.local}`.
  - `my3`: the targets line, message holding `T30-I targets: glob /src/main.rs`.
  Exactly one applies to each run: **K** `test a_grep_glob_… ... FAILED` with its first `panicked at` and message as named: quote those lines and the `test result:` line; next mutant. **NK** it passed: `STOP Q13: <m> not killed`. **KO** it failed first at another line or with another message: `STOP Q13` with the log (no re-run). **KC** a compile error: `STOP Q12` (the check built each mutant [V:115]).

## Scope (after `N`, by program, each with a control)
`git diff --name-only X4 N` is exactly: `BACKLOG.md`, `crates/coagent-policy/src/known.rs`, `crates/coagent-policy/tests/t30_own_inbox_tools.rs`, `docs/POLICY.md`. `git diff --name-only MN N` `cmp` `<kt4>/merge/m_h.txt` (your 13 paths): silent. `X4`'s `BACKLOG.md` is a byte prefix of `N`'s (the `head -c 476897` form). Blob-equal to `H` (`git rev-parse` of each at both, equal), each with the control that `known.rs` at `H` and `N` differs: `src/action.rs`, `src/engine.rs`, `src/bypass.rs`, `src/owner_mode.rs`, `src/glob.rs`, `red-controls.sh`, the crate `Cargo.toml`, the root `Cargo.toml`, `Cargo.lock`, `rust-toolchain.toml`. The 18 protected sha256 of brief section 6 equal at `H` and `N` (`t21` as at `H`). `git diff -U0 X4 N -- docs/POLICY.md crates/coagent-policy/src`: hunks only at `POLICY.md` old lines 165, 267-270, 871-875 and `known.rs` old lines 107-108, by a helper whose control is the same run with one of those ranges taken out of its allowed list (it must report that hunk). Anything unlike: `STOP Q12` naming it.

## Closing (heavy runs under the slot rule; each log named in STATUS)
The expected counts are **the check's figures at 88fd7ba8; yours may differ only by the tests this round adds** — this round adds NO test function (four rows inside an existing test), so the arithmetic is +0 to each count, and the one figure that moves is `REACH T30-I` (876 → 1 008, Item C).
- (a) Scope above.
- (b) The red script WHOLE, once (departure (5)): in the cargo form with `<the command>` = `bash '<wt>/crates/coagent-policy/red-controls.sh'` (it moves to its own repository root itself, brief section 7) and `RED_CONTROLS_LOG=<kt4>/red-normal.log` added to the variables, `CARGO_TARGET_DIR=<kt4>/red-target`, `COAGENT_TEST_TMP=<kt4>/tt/red`. Expected (the check's figures [V:135-136]): 88 rows by program, every row `RED OK`, the normal build `GREEN`, no `Broken pipe` line; the normal build is the policy suite: 39 result lines, 316 passed, 0 failed, 0 ignored, 0 panics (39, not 36 [V:212, V:228]). `red_grep_glob_unchecked`'s first panic still at the `T30-I: Grep glob` line with `.env*` in its message (quote it). A row count other than 88: `STOP Q12`. A `RED MISSING` for `red_decide_slow` (56.07 ms against 50 at the check [V:139]): that row once more alone after a slot read; red then: go on, both in STATUS; missing again: `STOP Q14`. Any other `RED MISSING`, or `NOT GREEN`: `STOP Q14`.
- (b2) `--list` in the cargo form, worktree, target `<kt4>/target-w` (Item B's): `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-policy --locked -- --list`: 316 `: test` lines (the check's figure [V:133]), and the set equal to `X4`'s: no name added or removed (`X4`'s list from the same command in a `git archive` copy of `X4` under `<kt4>/c/x4` with its own target; heavy). Other: `STOP Q12` naming it.
- (c) The daemon suite at `N` (main changed `coagent-cli` and `coagent-relay`, which its tests start [V:50, V:189]): `mkdir <kt4>/d/n`, `git -C '<wt>' archive <N> | tar -x -C <kt4>/d/n`; in the cargo form, tree `<kt4>/d/n`, own EMPTY target `<kt4>/d/tn`, `COAGENT_TEST_TMP=<kt4>/tt/d`: first `cargo build --manifest-path <kt4>/d/n/Cargo.toml --workspace --bins --locked`, then `cargo test --manifest-path <kt4>/d/n/Cargo.toml -p coagent-daemon --locked --no-fail-fast`. Expected (the check's figures on the merged tree [V:190], and at `H` [V:137]): 86 result lines, 395 passed, 0 failed, 2 ignored, 0 panics. Exactly one applies: **D0** as expected: go on. **D1** one or more reds: for each, its whole test binary (`--test <file>`, or `--lib` for a unit test of the crate; a red neither form selects: `STOP Q14`) five times in a row in the same copy and target, after a slot read, each `test result` line quoted: all five green: both results in STATUS, a Note, go on (for `gb_c_another_sessions_witness_is_not_consumed`, block B's entry is its record); any red in the five: `STOP Q14` with its name and the key diff of its two status objects if it is that test. **D2** counts unlike with no red: `STOP Q12`, both figures.
- (d) fmt and clippy, in the cargo form: `cargo fmt --manifest-path '<wt>/Cargo.toml' --all --check` (light); `cargo clippy --manifest-path <kt4>/c/n/Cargo.toml -p coagent-policy --all-targets --locked -- -D warnings` in a `git archive` copy of `N` under `<kt4>/c/n`, own EMPTY target `<kt4>/c/tclippy` (heavy). Both clean (cargo's `unused workspace dependency rand_core` warning is the root manifest's, older than this round [V:139]): go on. fmt reports a line this round wrote: `cargo fmt -p coagent-policy`, a new commit `coagent-policy: layout (KNOWN-TOOLS fix round 2)`, then C1 and (b2) again at that head (once; a second report: `STOP Q12`). fmt reports a file of main's that you did not change (`git -C '<wt>' diff --quiet 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac HEAD -- <file>` rc 0): the same `--check` in a `git archive` copy of `MN`; the same report there: a Note, go on; otherwise `STOP Q14`. clippy not clean: `STOP Q14`.
- (e) The byte scan of brief section 7 over the four changed paths (whole files) and the messages of `X4`, `W`, `T` (and a layout commit), with its two planted controls; a hit on a line byte-identical to one at `MN` or `H`, or on your tool's trailer: report it as such; any other hit: `STOP Q12` with file and line, not the text. The words rule over the lines this round added: "never", "every", "only", "always" without a row covering the whole space they speak of (the new words hold none; the two "every" in §11's rewrapped lines, "ask every time" and "ask in every view", are old words unchanged, which the check found true [V:184] [RAN: regex over every text this order adds: those two hits and no other]). The old and new words of Item B quoted. Every statement tagged READ, RAN, REASONED or UNVERIFIED; one UNVERIFIED list; NOT DONE; STOPs.

## What each result means (void rule first; then the rows of the step, in order; exactly one applies, the first that matches)
| step | result | what you do |
|---|---|---|
| any | a void log / a load at 8.00 or more / `df` below a floor | once more, twice: `STOP Q12` / wait 5 min, write it, read again (never a STOP) / `STOP Q12` |
| A0 | P0-P2 as named / any unlike | A1 / `STOP Q12` |
| A1 | first unlike of (1) to (4) | its `STOP Q11` as written; all as named: A2 |
| A2 | MA / MB / MC / MD | A3 proofs then A4 (blob unlike: `STOP Q11`) / A3 / `STOP Q11` / `STOP Q11` |
| A3-A4 | every figure as named / any unlike (the check's figure or the drafter's) | commit `X4`, Item B / `STOP Q11`, both values |
| B files and swaps | sizes, counts, hashes as named / unlike once / unlike twice | go on / restore, once more / `STOP Q12` |
| B count | control at `H` fires and after-figures as named / control silent or figures unlike | tests / `STOP Q12` |
| B tests | all ok / a pinned phrase missing / red otherwise | commit `W` / `STOP Q4` / `STOP Q14` |
| C edit | swaps as named, fmt touches only this round's lines, compiles / a swap count, the hash or `--stat` unlike / fmt touches another line / compile error in this round's lines | block C / restore from `W`, once more; again `STOP Q12` / `STOP Q12` / fix rule once; needs another change or fails again: `STOP Q12` |
| C1 | all ok, count equal, `REACH T30-I: 1008` / a new row red (the first panic message of test (i) names `{src,lib}/.env`, `.env/..`, `.env{,.local}` or `/src/main.rs`) / any other test red, or test (i) red on an old row / REACH another figure | C2 / `STOP Q13` / `STOP Q14` / `STOP Q13` with the figure |
| C2 | K / NK / KO / KC / helper counts or `diff -r` unlike | next mutant; after the fourth, Scope / `STOP Q13` / `STOP Q13` / `STOP Q12` / `STOP Q12` |
| Scope | as named, controls fire / anything unlike or a control silent | Closing / `STOP Q12` |
| (b) | 88 `RED OK`, `GREEN`, 39 lines, 316/0/0 / `red_decide_slow` missing / other missing, `NOT GREEN` / rows not 88 / a policy count unlike with all green | (b2) / one re-run alone; missing again `STOP Q14` / `STOP Q14` / `STOP Q12` / `STOP Q12`, both counts |
| (b2) | 316, sets equal / other | (c) / `STOP Q12` |
| (c) | D0 / D1 / D2 | (d) / five runs of the binary, then as D1 says / `STOP Q12` |
| (d) | clean / report on your line / report on main's unchanged file / any other report | (e) / layout commit and re-proofs once; twice `STOP Q12` / the `MN` copy decides: Note or `STOP Q14` / `STOP Q14` |
| (e) | as named / a hit not explained | Final / `STOP Q12` |
| Final | push read back `N` / refused or unlike | READY lines / `STOP Q12` |

## What this round does NOT do (carried; do not fix these)
- F-1: closed [V:198]; F-4 closed [V:201]; F-5 and N-2 closed [V:202-203]: nothing this round.
- F-3: closed by Item B (it is the N5).
- F-2 (the lane's `compare.py`): out of the round [V:199]; nothing this round.
- Notes N-1, N-3 to N-7 [V:204] (N-7: `red_decide_slow`'s thin margin, handled only by Closing (b)'s re-run rule); C-1 to C-7: nothing this round.
- `gb_c_another_sessions_witness_is_not_consumed`: no edit (forbidden crate); block B's entry; Closing (c)'s rule.
- The other refusal kinds the check measured but no sentence claims (stopped or paused: denied in both views [V:180]): no words this round.
- The landing words: the coordinator's.

## Final
Push `known-tools` only, new commits only: `git -C '<wt>' push origin known-tools` (a fast-forward from `H`: `X4`, `W`, `T`, any layout commit; no `-u`, never an amend, a rebase or a force; main is never pushed). Quote `git -C '<wt>' ls-remote origin known-tools main`. Main moved past `MN` by then: write the sha down and go on; no second merge in this round. A push refused, or `known-tools` not `N`: `STOP Q12`. Remove nothing (`<kt4>`, `9e10aa`, `4b5453`, the branch, the worktree). Last lines of STATUS: `Head SHA: <N's full SHA>` alone on a line, then exactly

READY FOR QA KNOWN-TOOLS

## FOR THE RE-CHECK BRIEF (Friday's, not the seat's)
**A third check must re-open:**
1. **N5's five places** at `N` against the (W) table [V:172-182] and the code lines Item B names (`action.rs:671-674`, `engine.rs:606-607`, `:1068-1109`, `owner_mode.rs:88-92`): the §3 row (`docs/POLICY.md:165`), §3a (`:267-273` after the rewrap), §11 (`:874-881` after it) [DR: line numbers shift by +3 after §3a's rewrap; re-find by words], `known.rs` (`:107-112`), and BACKLOG block B's first line; `t12_docs`, `t25::docs_name_the_owner_origin`, `t21::the_word_list_and_the_steps_are_documented` [V:244]. Re-measure at least the both-agree rows (flag `"yes"`, `1`, `null`, `"false"`; working directory `rel`, empty, `./x`) and the owner's, so the words are judged against answers, not the order. By the coordinator's ruling no `t30` row pins "while the both-agree view allows those two" this round: the re-check measures it (both-agree, link open, bound: flag `"yes"`, `1`, `null`, `"false"` and working directory `rel`, `""`, `./x` each allowed; flag `true` refused; an excluded name in the input denied), and says whether a pinning row is owed. "An excluded name in the input is denied" was read in code by the second reader (`action.rs:594-640`, `engine.rs:419-420`, `:782-799`); measure it once with the name in a nested string of the input.
2. **The Major**: Y-W, Y-D, Y-G and MY-3 re-applied by the check's own anchors [V:55-57, V:70], each killed by `t30` (i) alone at the statement Item C names; then the whole policy suite under each. Also mutants the check named but did not run against these rows: MY-2 (backslash dropped from the guard [V:56]: still unpinned, no row holds a backslash in an earlier part), and the excluded loop's slice (`[..15]`) narrowed back to `[..13]` (it would leave the two new rows out of the excluded check; the rows' presence in that loop is not otherwise pinned) [DR].
3. **The merge-in `X4`**: parents `H` then `MN`; tree `099c7ff8…` (the check's figure) and `BACKLOG.md` blob `8b7b25a3…`; `MN..X4` = the lane's 13 paths, `H..X4` = main's 30; the daemon suite at `N` (Closing (c)) against [V:190]; a trial merge of `N` with main as it then stands (main moved twice during the last two rounds [V:214, V:237]).
4. The two BACKLOG appends (`X4`'s file a byte prefix of `N`'s; blocks B and C as written) and the toolchain form in the seat's logs (every log names `rustc 1.100.0` and `<tools>/cargo/bin/cargo`).
**It may take as closed from the second check** (if `src/action.rs`, `engine.rs`, `bypass.rs`, `owner_mode.rs`, `glob.rs` are blob-equal at `H` and `N`, which Scope proves): F-1 and the (P) comparison [V:86-101, V:198]; the (F1) differential [V:155-156]; F-4 [V:167, V:201]; F-5 and N-2 [V:117-128, V:202-203]; the names scan of `H`'s lines [V:192-193] (only the lines added since need scanning); the (D) scope of the previous round [V:72-81]; the PEER rows need not run again where no code changed [V:244].
