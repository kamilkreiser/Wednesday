From Friday, 2026-12-12, sent `<HH:MM>` AEDT. Seat ROSTER-NOTES only. ADDENDUM-3 to your brief `2026-12-11_coagent_ROSTER-NOTES_brief.md`: the fix round after the second check's NO GO at `7c16ef94`. It adds to the brief, ADDENDUM-1 and ADDENDUM-2, and where they differ this addendum wins. READ WHOLE. You answer in your STATUS file and only there.

## What this round is
The second independent check found your product right and three tests missing. At your head `N` the record of removed keys refused all 48 twins the check sent [V:4, V:57], but two of its mutants pass every test of the crate and let a removed device back at the three deciders: one forgets a device removed by an EARLIER version once a later version removes somebody else (QM-1), one does not record a removed OBSERVER (QM-3) [V:4, V:46-47, V:150-151]; and a third mutant (Y-2, the loop takes two removals) survives the two-removal test you added [V:43, V:152]. This round appends three tests (one helper, three fixtures) to `crates/coagent-roster/tests/rn_removed_keys.rs`, shows each RED under its own mutant made by your hands in an archive copy with its own empty target and green without it, appends one BACKLOG entry and one BACKLOG correction, and changes NO product line: nothing under any `src/`, no `build.rs`, no `Cargo.toml`, no `Cargo.lock`, no script [V:171]. Then Closing, push, READY. It starts from your head `N` = `7c16ef9490c1ae8de99002eb24e9f5525c98c9ef`. No merge-in: main has not moved (below).

Your STATUS is `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_ROSTER_NOTES.md`. Write under a new heading `## ADDENDUM-3 (the fix round after the second NO GO)` at its end; the heading's first line is the output of `date` at the moment you open this file, then `wc -l -c` of this file. While you work the last line is `IN PROGRESS: ADDENDUM-3 <step>` (every 20 minutes during a long run, with the last load read). First re-read WHOLE your brief, ADDENDUM-1, ADDENDUM-2, this file and your STATUS, and say in STATUS that you did (again after any compaction). Your brief's Owned and Forbidden lists (section 4), the STOP rule, sections 5 to 7, both RULED sections, ADDENDUM-1, and ADDENDUM-2's cargo form (its `:9`), slot rule (its `:217`) and push rule (its `:220`) bind you, except where this order changes a named line. Where this order is wrong about the code or git, the code and git win and you say so in STATUS.

Tags: [V:n] = line n of the verdict `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_ROSTER_NOTES_2_verdict.md` (254 lines; a CLAIM of the check until you see it). [READ path:n] = the drafter printed that line with `git show` at the SHA named, or read the file named. [RAN] = the drafter ran that read now (git read verbs on the repository, `/usr/bin/python3 -B` over `git show` output; never a build, a test, or a write in the repository), with its positive control where one is named. [DR] = the drafter's reasoning, unrun: confirm it. UNRUN = a literal of this order that nobody has run. Nobody built or ran anything of this order.

Names. `N` = `7c16ef9490c1ae8de99002eb24e9f5525c98c9ef` (your head, the one checked). `H` = `846fcbcc2470057c66cd98bc9afbd802502c7971`, `D` = `82617aeec08413eade5180d3596ca2eebd44e22b`, `M` = `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, `X` = `5a81469bfaeec71a0f0bd689c92a70116d2258fa` (your ADDENDUM-2 merge commit) [V:11]. `AN` = `190b740a40f5fed5a84cadeaf1ee7ae92a881c1e` (origin `audit-notes`). `T3` = the commit of Item 1 (the tests). `N3` = your head after the last commit of this round. `<wt>` = `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-notes'`. `<ev2>` = `/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_roster_notes_2_tests` (the second check's evidence; read only; its probe `<ev2>/M/qa_rn2_probe.rs` is a QA file: read it, copy nothing of it). `<rn3>` = a NEW folder `/private/tmp/rn3-<6 hex>` you make at A0 (`ls /private/tmp | /usr/bin/grep -c '^rn3-'` printed 0 at 13:0x today [RAN]; control `'^rn2-'` printed 1, your `rn2-fd22d1`). SHAs in full in commands; in zsh write `"${N}:path"` with braces.

Origin as the drafter read it, `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/roster-notes refs/heads/audit-notes` between `date` reads 2026-12-12 13:04:32 and 13:04:35 AEDT [RAN]:
```
190b740a40f5fed5a84cadeaf1ee7ae92a881c1e	refs/heads/audit-notes
1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac	refs/heads/main
7c16ef9490c1ae8de99002eb24e9f5525c98c9ef	refs/heads/roster-notes
```
Main is `M` (Friday read the same at 13:02); `M` is an ancestor of `N` [V:12, V:120], so `N` already holds main.

## Where this order departs from your brief and its addenda (each binds over the line it names)
(1) Scope's base is `N`, not `<base>...HEAD` and not ADDENDUM-2's `X`: `git diff --name-only N HEAD` is the round's list (Scope). (2) No merge-in this round: main is `M` at the drafter's read; if origin main is not `M` at your A1, that is `STOP Q9` and you take nothing in (ADDENDUM-2's "no second merge in this round" stands). `audit-notes` is not taken in. (3) Scratch: `<rn3>` on the system disk (ADDENDUM-2 departure (5), with a new folder); nothing under `coagent/tools/tmp/`. (4) Brief section 3 A6/A7 and section 7 Final (e) ("each property with its red", "each new test against its old self"): the three new tests get NO red variant, NO red row and no base run; each is proven against the check's own mutant, applied by text in an archive copy of `T3`, red under it and green without it (Item 2). The coordinator's finding 5 is answered under "Findings 5 and 6" below. (5) Brief section 7 Final (b)'s dependants (`coagent-audit`, `coagent-audit-host`, `coagent-daemon`) and `scripts/check.sh` are NOT run: the coordinator's finding 6 is answered under "Findings 5 and 6" below. (6) The differential, the planted loosenings and the release property are NOT re-run: no line under `src/` or in a `build.rs` changes, and Scope's S2 proves it (as ADDENDUM-2 departure 6 [V:180]). (7) The red script WHOLE runs ONCE in this round (Closing (d)); a second only when an answer to a STOP orders it. (8) The two BACKLOG texts carry the date `2026-12-12` as written, on any day (brief section 5 "dates from `date +%F`"), so the byte proofs hold. (9) ADDENDUM-2 (p2)'s literal "any other `diff` output: `STOP Q6`" is WITHDRAWN (the coordinator's finding 3 [V:161]: `diff -r` follows the repository's committed links and prints "Directory loop detected" lines [V:116]); Item 2's tree comparer decides instead, and `diff` output is quoted and decides nothing. (10) The record rules below bind every run and every program step (the verdict's Notes 4 to 7 [V:153-156]). Nothing else of the brief or its addenda changes.

## STOP labels
Your brief, ADDENDUM-1, ADDENDUM-2 and your STATUS use Q1 to Q8 and nothing higher [RAN: `/usr/bin/grep -o -i -E '\bQ[0-9]+\b'` over the four files: highest Q4, Q4, Q8, Q8; control: Q4 counted 19 times in ADDENDUM-1]. This order adds four, and nothing else: **Q9** = the start state is not the one named (main moved, origin `roster-notes` or `HEAD` not `N`, the branch not `roster-notes`, the worktree not clean); **Q10** = an item cannot be done as written (an anchor or count other than named, a mutant that does not apply or does not compile, the tree comparer naming another path, a path outside Scope, a compile error in the appended items that survives the fix rule, a disk read below the floor, a run void twice, a `rustc -V` other than named, a push refused); **Q11** = a new test or a mutant proof does not do what this order names (a new test red at `T3`, a mutant not killed, killed at another line or with other labels); **Q12** = an existing test red at a head of yours after its one re-run, a build error in a file this round did not write, an fmt or clippy report on a line this round did not write, or a red-script row `NOT-RED` or equivalence row `NOT-GREEN`. The cause goes on the line above each STOP line. Each label fires once for each cause; the same cause met again after an answer: `STOP Q<n> AGAIN`; a different cause under a label already answered: a new `STOP Q<n>` with its cause. On any STOP: no push, fetch, reset, abort, amend or force; remove nothing; wait.

## Machine rules (copied from ADDENDUM-2, which you already work under)
- Never `cd`. Every cargo command runs as `bash -c ". '<tree>/scripts/env.sh' && cargo <args> --manifest-path '<tree>/Cargo.toml' …"` with `COAGENT_TOOLS=<rn3>/tools`, `CARGO_TARGET_DIR=<the target named>` and `RUSTUP_TOOLCHAIN=1.100.0` exported in the same command (`<tree>` is `<wt>` or an archive copy under `<rn3>`) [ADDENDUM-2 :9; your STATUS :194 for `RUSTUP_TOOLCHAIN`].
- No variable named `COAGENT_RED`, `COAGENT_RED_ROSTER` or `COAGENT_RED_PAIR` set in any cargo command of this round, except the ones the red script sets itself; quote `env | /usr/bin/grep -c COAGENT_RED` (0) once before (p1). Never `cargo fmt --all` without `--check`: format with `cargo fmt -p coagent-roster` [ADDENDUM-2 :9].
- Python helpers under `<rn3>/helpers/`, run as `python3 -B -I`, never importing a project file [brief section 5; ADDENDUM-2 (p2)].
- **Slot rule** (ADDENDUM-2 :217, unchanged): heavy = a build into an empty target (each archive copy of Item 2, the first build into `<rn3>/target`), the suite (c), the red script WHOLE (d). Before each: `df -g /Volumes/Laptop-DEV /private/tmp`, both lines quoted; `/Volumes/Laptop-DEV`'s Available 5 or less: `STOP Q10: disk /Volumes/Laptop-DEV <n> GiB, below 6` (it read 32 at 13:08 [RAN]). Then two `uptime` reads 20 seconds apart; both 1-minute loads below 8.00: start; either at 8.00 or above: wait 5 minutes, write the wait in STATUS, read again (as many times as it takes; never a STOP). The load read 7.41 at 13:08 [RAN]: expect waits. One heavy run of yours at a time.

## Record rules (the verdict's Notes 4 to 7 [V:153-156]; they bind every step of this round)
- **Times.** Every time in STATUS is copied from a `date '+%F %T %Z'` output that a log of this round holds; no time is written as a pattern (`09:5x`) or an estimate [V:153].
- **Each cargo run in its own log**, `<rn3>/logs/<step>.log`, named in STATUS, made in this one form (the cargo form above as `<the cargo command>`):
  `{ date '+%F %T %Z'; git -C '<wt>' rev-parse HEAD; git --no-optional-locks -C '<wt>' status --porcelain; echo 'porcelain-end'; <the cargo command>; echo "exit=$?"; date '+%F %T %Z'; } > '<rn3>/logs/<step>.log' 2>&1`
  The run's result is its `exit=` line. Its first `date` is the start time, its last the end time. The `rev-parse` line must be the commit the step names, and no line may stand between `status --porcelain`'s output and `porcelain-end` (a clean worktree) [V:154], save in Item 1's fmt and clippy runs before `T3`, whose porcelain must be exactly the one line ` M crates/coagent-roster/tests/rn_removed_keys.rs` (its `rev-parse` then is `N`); for a run in an archive copy, the step's log also prints `git -C '<wt>' rev-parse T3` and the archive command, and the copy is made from `T3` by `git archive`, never from the worktree. A log whose `rev-parse` is not the commit named, or that holds a line between the porcelain and `porcelain-end`, makes the run VOID (Item 2's V row; for (p1) and Closing the same rule: once more after the cause is cleared; void twice: `STOP Q10`).
- **Each program step in its own log** (anchor counts, the append, the mutant helper, the tree comparer, Scope, S2, invariants, list difference, byte scan, words review): the same braces form, with the helper or git commands in place of the cargo command [V:155]. A step with no log is a step not done.
- **`diff` is quoted, never graded** (departure 9): every claim that two trees differ in one file rests on the tree comparer of Item 2.

## A. The start
- A0. `ls /private/tmp`, quoted; your `<rn3>` name is not in it (if it is, choose another 6 hex and say so). `mkdir <rn3>` (no `-p`), then `mkdir <rn3>/tools <rn3>/logs <rn3>/helpers <rn3>/mut <rn3>/p0` and exactly two symbolic links, `<rn3>/tools/cargo` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo'` and `<rn3>/tools/rustup` → `'/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/rustup'` (ADDENDUM-2 A0's method); quote `ls -la <rn3>/tools`. Then, in a log, `bash -c ". '<wt>/scripts/env.sh' && rustc -V"` with `COAGENT_TOOLS=<rn3>/tools` and `RUSTUP_TOOLCHAIN=1.100.0` exported: it must print `rustc 1.100.0 (0ef1bc386 2026-11-09)` [V:13].
- A1. In one log: `date`; `git -C '<wt>' ls-remote origin refs/heads/main refs/heads/roster-notes refs/heads/audit-notes`; `git -C '<wt>' rev-parse HEAD`; `git -C '<wt>' rev-parse --abbrev-ref HEAD`; `git --no-optional-locks -C '<wt>' status --porcelain`; `date`. Lay them against these IN THIS ORDER; the first one unlike stops you and the rest are not tried: (1) origin `main` not `M`: `STOP Q9: main is <sha>, not 1d4f136d; take in which?`; (2) origin `roster-notes` not `N`, or `HEAD` not `N`, or the branch not `roster-notes`: `STOP Q9: <what differs>`; (3) a porcelain line: `STOP Q9: the worktree is not clean (quoted)`. `audit-notes` other than `AN`: write it down and go on (not taken in this round). None unlike: P0.
- P0. Anchor counts at `N`, BEFORE any edit, by a helper (`str.count` over `git -C '<wt>' show "${N}:<path>"` written to `<rn3>/p0/`), each with its positive control (the anchor doubled in a scratch copy counts 2). The drafter's counts at `N` [RAN, the same method, controls 2]:
  - In `crates/coagent-roster/tests/rn_removed_keys.rs` (573 lines, 21 622 bytes, 8 `#[test]` [RAN]): the append anchor, the three lines `        "a device removed by a version that removed two came back: {missed:?}"` / `    );` / `}` each with its newline: **1**, and the file ends with it (`endswith` True). `rn_i_`, `rn_j_`, `rn_k_`, `twins_back_at_the_three_deciders`, `two_version_removal_world`, `observer_removal_world`, `three_removal_world`, `RN-I`, `RN-J`, `RN-K`: **0** each. `RN-H`: 3 (control for the tag form).
  - In `crates/coagent-roster/src/lib.rs` (1 217 lines, 52 883 bytes [RAN]): `                for k in removed {` + newline (16 spaces) **1**, at line 1000; `                        .find(|m| &m.key_id == k)` + newline (24 spaces) **1**, at line 1007; and each mutant's new text (Item 2's table) **0**.

## Item 1. The three tests (the verdict's closed fix list, items 1 to 3 [V:167-171])
**What the code does at `N`, and the rule the tests pin** [READ `git show "${N}:crates/coagent-roster/src/lib.rs"`]: `RosterChain::apply_with_report` sets the new version's record to the held version's record (`:998`), then, for each key id in `removed` (`:1000`), inserts the two public keys of the held version's entry with that key id (`:1001-1010`, the entry found by `.find(|m| &m.key_id == k)` at `:1007`, with no role test). `check_transition` returns `removed` as the body's new `removed` entries in list order (`:1047-1058`), with no bound on their number. The record's doc: "The two public keys (Noise static, signing) of every entry this device's chain SAW removed" (`:456-457`). The reader `removed_key_seen` (`:517-521`) asks whether either key is a key of any entry of the record. So the rule has three parts no test holds today, each broken by one of the check's mutants (all three pass the crate 265/0 [V:43, V:46, V:47]):
| # | property | mutant [V] | edit in `lib.rs` (by text; Item 2's table) | measured by the check's probe at the three deciders [V:52-54] |
|---|---|---|---|---|
| 1 | removals in two DIFFERENT versions: version n removes A, version n+1 removes B, and A stays in the record | QM-1 (`<ev2>/M/y4.diff`) | three lines inserted before `:1000`: the record cleared on a version that removes somebody | `N` 12 of 12 refused; QM-1: A back, 6 of 12 |
| 2 | a removed OBSERVER is in the record | QM-3 (`<ev2>/M/y5.diff`) | `:1007` finds the entry only if it is a guest | `N` 6 of 6 refused; QM-3: back, 6 of 6 |
| 3 | ONE version removing THREE devices, not in key-id order: the three are in the record | Y-2 (`<ev2>/M/y2.diff`) | `:1000` takes the first two removals | `N` 18 of 18 refused; Y-2: the third device back, 6 of 18 |
Item 3 is a landing item of the coordinator's earlier ruling, which applied if Y-2 survived [V:152, V:170]; it survived [V:43].

**The fixtures and the assertions (every test the same shape as `rn_h`, which compiled and passed at `T`, your STATUS :203-206).** One helper asks each removed device's two twins (its signing key under a partner's Noise key; the partner's signing key under its Noise key; the partner is a device no version lists) at the three deciders, each twin with a fresh intake: the starter's intake on the starter's chain from version 1 over every version but the last; the deputy's intake on v1's session chain over all versions (v1 first listed in version 2; the last version grants v1 seats 6 and 7 and removes nobody); `propose` by P = v2 on P's chain over every version but the last (P first listed in version 2). The answer must be `Err(IntakeError::CandidateRemoved)`, `Err(DeputyIntakeError::CandidateRemoved)`, `Some(ProposalError::CandidateRemoved)`; each other answer adds one label to the list the helper returns. At each decider a fresh candidate (a twin of two devices no version lists) must be accepted (`is_ok()`): the control. Each test then asserts its fixture, and its LAST assertion, the named one, is `back.is_empty()`.
- (i) `rn_i_removals_in_two_versions_record_both_devices_at_the_three_deciders`: r1 genesis (limit 8); r2 adds v1, v2, v3 (A), v4 (B), all guests, slots 1 to 4; r3 removes A; r4 removes B; r5 grants seats 6, 7 to v1. Fixture assertions: version 3's `removed` = [A], version 4's = [A, B], version 5's = version 4's. Labels name "the device removed by version 3" (A) and "the device removed by version 4" (B).
- (j) `rn_j_a_removed_observer_is_recorded_at_the_three_deciders`: r2 adds v1, v2 guests and v3 an OBSERVER (slot 3); r3 removes v3; r4 grants. Fixture assertions: v3's role in version 2 is `Observer`; version 3's `removed` = [v3]. Labels name "the removed observer".
- (k) `rn_k_three_removals_in_one_version_not_in_key_id_order_are_recorded_at_the_three_deciders`: r2 adds v1 to v5, guests, slots 1 to 5; r3 removes v5, then v3, then v4 (ONE version; `ids` sorts by key id [READ `tests/common/mod.rs:9-15`], so removal order is not key-id order); r4 grants. Fixture assertions: version 3's `removed` = [v5, v3, v4]; v3 < v4 < v5 by key id. Labels name "the first of three removed" (v5), "the second of three removed" (v3), "the third of three removed" (v4) (not "the device removed second", which `rn_h`'s labels already use).
Every name used is in the file's `use` lines or its three helper modules [READ `rn_removed_keys.rs:8-21` at `N`; `tests/common/mod.rs:9-73`, `tests/deputy_common/mod.rs:17`, `:160`, `:211`, `tests/prop_common/mod.rs:15`, `:44`, `:88`, `:162`]; `Member.role` and `Removed.key_id` are `pub` (`lib.rs:113`, `:234`); `KeyId` derives `Ord` (`crates/coagent-proto/src/bytes.rs:11`, `:78-80`); `Role` derives `PartialEq`, `Debug`, `Copy` (`lib.rs:90-93`) [READ]. Session numbers 209 to 211 are not used in this file (0 [RAN]; `qa_r2.rs` uses them in another test binary, which does not matter). The test names hold none of never, every, only, always.

**The edit (one program step; its own log).** Take the lines strictly between the two lines `~~~` below by program, by the line numbers of this file that you print first; the file becomes: `N`'s file, then one empty line (`\n`), then those lines each with its newline. The append helper asserts, before writing, the anchor count 1 and `endswith` True; after writing, it prints the new file's line count and bytes, and `git -C '<wt>' hash-object crates/coagent-roster/tests/rn_removed_keys.rs` (no `-w`) must print the pre-fmt id below. No line of the file before the anchor's end changes, the `use` lines included.
~~~
/// The twins of the removed devices in `gone` (a label, the device's index in `v`, and the index of
/// a partner no version lists), asked at the three deciders: each device's signing key under the
/// partner's Noise key, and the partner's signing key under the device's Noise key. The last
/// version of `rs` grants v1 seats 6 and 7 and removes nobody. Returns one label for each twin that
/// was not refused as removed; a fresh candidate must be accepted at each decider.
fn twins_back_at_the_three_deciders(
    tag: &str,
    v: &[DeviceIdentity],
    rs: &[SignedRoster],
    gone: &[(&str, usize, usize)],
    fresh: &DeviceIdentity,
) -> Vec<String> {
    let last = rs.len() - 1;
    let mut twins = Vec::new();
    for (who, g, partner) in gone {
        twins.push((*who, "signing", twin(&v[*g], &v[*partner])));
        twins.push((*who, "Noise", twin(&v[*partner], &v[*g])));
    }
    let mut back: Vec<String> = Vec::new();
    // 1. The starter's intake, on the starter's chain from version 1, without the last version.
    let ch = chain_of(&v[0], &v[0], &rs[..last]);
    let vr = ch.current().clone();
    for (n, (who, key, cand)) in twins.iter().enumerate() {
        let mut i = ProposalIntake::new(&vr, &v[0].key_id()).unwrap();
        let got = starter_receive(v, &vr, &mut i, cand, n as u8 + 1);
        eprintln!("{tag} the starter's intake, {who}, {key} key: {got:?}");
        if got != Err(IntakeError::CandidateRemoved) {
            back.push(format!("the starter's intake: {who}, its {key} key"));
        }
    }
    let mut i = ProposalIntake::new(&vr, &v[0].key_id()).unwrap();
    assert!(
        starter_receive(v, &vr, &mut i, fresh, 9).is_ok(),
        "{tag}: a fresh candidate was refused at the starter's intake"
    );
    // 2. The deputy's intake, on the deputy's chain (v1 is first listed in version 2; the later
    // versions applied, the last one included).
    let top = rs[last].clone();
    let dep = session_at(&v[0], &v[1], &rs[0], &rs[1..]);
    for (n, (who, key, cand)) in twins.iter().enumerate() {
        let mut di = DeputyIntake::new(dep.view(), &v[1].key_id()).unwrap();
        let p = proposal(&v[2], &top, cand, Role::Guest, n as u8 + 11);
        let got = di.receive(dep.view(), &v[2].key_id(), &enc(&p), t0());
        eprintln!("{tag} the deputy's intake, {who}, {key} key: {got:?}");
        if got != Err(DeputyIntakeError::CandidateRemoved) {
            back.push(format!("the deputy's intake: {who}, its {key} key"));
        }
    }
    let mut di = DeputyIntake::new(dep.view(), &v[1].key_id()).unwrap();
    let p = proposal(&v[2], &top, fresh, Role::Guest, 19);
    assert!(
        di.receive(dep.view(), &v[2].key_id(), &enc(&p), t0()).is_ok(),
        "{tag}: a fresh candidate was refused at the deputy's intake"
    );
    // 3. `propose` by P, on P's chain (P is first listed in version 2), without the last version.
    let p_chain = chain_of(&v[0], &v[2], &rs[..last]);
    for (n, (who, key, cand)) in twins.iter().enumerate() {
        let got = propose(
            &v[2],
            p_chain.current(),
            &cand.public_keys(),
            Role::Guest,
            pid(n as u8 + 21),
        )
        .err();
        eprintln!("{tag} propose, {who}, {key} key: {got:?}");
        if got != Some(ProposalError::CandidateRemoved) {
            back.push(format!("propose: {who}, its {key} key"));
        }
    }
    assert!(
        propose(&v[2], p_chain.current(), &fresh.public_keys(), Role::Guest, pid(29)).is_ok(),
        "{tag}: a fresh candidate was refused by propose"
    );
    back
}

/// Starter v0, deputy v1, P = v2, A = v3, B = v4; version 3 removes A and version 4 removes B (two
/// different versions); version 5 grants seats 6 and 7 to v1.
fn two_version_removal_world(v: &[DeviceIdentity], s: SessionId) -> Vec<SignedRoster> {
    let r1 = genesis_at(&v[0], s, 8);
    let r2 = next(&v[0], &r1, |b| {
        add(b, &v[1], Role::Guest, 1);
        add(b, &v[2], Role::Guest, 2);
        add(b, &v[3], Role::Guest, 3);
        add(b, &v[4], Role::Guest, 4);
    });
    let r3 = next(&v[0], &r2, |b| remove(b, &v[3]));
    let r4 = next(&v[0], &r3, |b| remove(b, &v[4]));
    let r5 = next(&v[0], &r4, |b| grant(b, &v[1], &[6, 7]));
    vec![r1, r2, r3, r4, r5]
}

// (i) Removals in two DIFFERENT versions: the record keeps the device an earlier version removed
// when a later version removes another, at the starter's intake, the deputy's intake and `propose`.
#[test]
fn rn_i_removals_in_two_versions_record_both_devices_at_the_three_deciders() {
    let v = ids(12);
    let rs = two_version_removal_world(&v, session(209));
    let removed_in = |n: usize| -> Vec<_> { rs[n].body.removed.iter().map(|r| r.key_id).collect() };
    assert_eq!(removed_in(2), vec![v[3].key_id()], "fixture: version 3 removes v3");
    assert_eq!(
        removed_in(3),
        vec![v[3].key_id(), v[4].key_id()],
        "fixture: version 4 removes v4"
    );
    assert_eq!(removed_in(4), removed_in(3), "fixture: version 5 removes nobody");
    let back = twins_back_at_the_three_deciders(
        "RN-I",
        &v,
        &rs,
        &[
            ("the device removed by version 3", 3, 9),
            ("the device removed by version 4", 4, 10),
        ],
        &twin(&v[8], &v[11]),
    );
    assert!(
        back.is_empty(),
        "a device removed by an earlier version came back after a later removal: {back:?}"
    );
}

/// Starter v0, deputy v1, P = v2, and an OBSERVER v3; version 3 removes v3; version 4 grants seats
/// 6 and 7 to v1.
fn observer_removal_world(v: &[DeviceIdentity], s: SessionId) -> Vec<SignedRoster> {
    let r1 = genesis_at(&v[0], s, 8);
    let r2 = next(&v[0], &r1, |b| {
        add(b, &v[1], Role::Guest, 1);
        add(b, &v[2], Role::Guest, 2);
        add(b, &v[3], Role::Observer, 3);
    });
    let r3 = next(&v[0], &r2, |b| remove(b, &v[3]));
    let r4 = next(&v[0], &r3, |b| grant(b, &v[1], &[6, 7]));
    vec![r1, r2, r3, r4]
}

// (j) A removed OBSERVER: its keys enter the record as a removed guest's do, at the starter's
// intake, the deputy's intake and `propose`.
#[test]
fn rn_j_a_removed_observer_is_recorded_at_the_three_deciders() {
    let v = ids(12);
    let rs = observer_removal_world(&v, session(210));
    let role = rs[1]
        .body
        .members
        .iter()
        .find(|m| m.key_id == v[3].key_id())
        .map(|m| m.role);
    assert_eq!(role, Some(Role::Observer), "fixture: v3 is an observer in version 2");
    let gone: Vec<_> = rs[2].body.removed.iter().map(|r| r.key_id).collect();
    assert_eq!(gone, vec![v[3].key_id()], "fixture: version 3 removes v3");
    let back = twins_back_at_the_three_deciders(
        "RN-J",
        &v,
        &rs,
        &[("the removed observer", 3, 9)],
        &twin(&v[8], &v[11]),
    );
    assert!(back.is_empty(), "a removed observer came back: {back:?}");
}

/// Starter v0, deputy v1, P = v2, and v3, v4, v5 (`ids` sorts by key id, so v3's key id is the
/// lowest and v5's the highest); version 3 removes v5, then v3, then v4, in ONE version, so the
/// removal order is not the key-id order; version 4 grants seats 6 and 7 to v1.
fn three_removal_world(v: &[DeviceIdentity], s: SessionId) -> Vec<SignedRoster> {
    let r1 = genesis_at(&v[0], s, 8);
    let r2 = next(&v[0], &r1, |b| {
        add(b, &v[1], Role::Guest, 1);
        add(b, &v[2], Role::Guest, 2);
        add(b, &v[3], Role::Guest, 3);
        add(b, &v[4], Role::Guest, 4);
        add(b, &v[5], Role::Guest, 5);
    });
    let r3 = next(&v[0], &r2, |b| {
        remove(b, &v[5]);
        remove(b, &v[3]);
        remove(b, &v[4]);
    });
    let r4 = next(&v[0], &r3, |b| grant(b, &v[1], &[6, 7]));
    vec![r1, r2, r3, r4]
}

// (k) ONE version removes THREE devices, not in key-id order: the record takes the three, at the
// starter's intake, the deputy's intake and `propose`.
#[test]
fn rn_k_three_removals_in_one_version_not_in_key_id_order_are_recorded_at_the_three_deciders() {
    let v = ids(14);
    let rs = three_removal_world(&v, session(211));
    let gone: Vec<_> = rs[2].body.removed.iter().map(|r| r.key_id).collect();
    assert_eq!(
        gone,
        vec![v[5].key_id(), v[3].key_id(), v[4].key_id()],
        "fixture: version 3 removes v5, then v3, then v4"
    );
    assert!(
        v[3].key_id() < v[4].key_id() && v[4].key_id() < v[5].key_id(),
        "fixture: ids sorts by key id"
    );
    let back = twins_back_at_the_three_deciders(
        "RN-K",
        &v,
        &rs,
        &[
            ("the first of three removed", 5, 9),
            ("the second of three removed", 3, 10),
            ("the third of three removed", 4, 11),
        ],
        &twin(&v[8], &v[12]),
    );
    assert!(
        back.is_empty(),
        "a device removed by a version that removed three came back: {back:?}"
    );
}
~~~
  Proofs of the append (the append itself is UNRUN; the figures are the drafter's, computed in Python from `N`'s blob and the lines above, the git blob id by `sha1("blob <len>\0" + bytes)`, whose control gave `N`'s own ids `8c83a801…` and `aa6d0329…` exactly [RAN]): the file after the append, before fmt: **789** lines, **30 506** bytes, `hash-object` **`5b4adead2372c9b10b9fb5889b5472b29c0233a2`**; the appended part (everything after `N`'s 21 622 bytes: the empty line and the 215 lines) **8 884** bytes, 216 lines; it holds 3 `#[test]` and 3 `back.is_empty()`, none of never, every, only, always (by `\b` regex, case ignored [RAN]). Unlike: restore the file from `N` (`git -C '<wt>' show "${N}:crates/coagent-roster/tests/rn_removed_keys.rs" > '<wt>/crates/coagent-roster/tests/rn_removed_keys.rs'`), append once more; unlike again: `STOP Q10`.
  **What is not established, said where you act:** the block has NOT been compiled by anyone, and its layout after `cargo fmt` is not known. If it does not compile: fix the Rust inside the appended lines only, keep every named assertion, its message and their order, every fixture assertion, every label word for word and the three test names, and say in STATUS what you changed and why. A name not yet imported is written as a full path inside the appended lines, never by editing a `use` line. A fix that needs any other change (an assertion or its message changed, dropped or moved; a label or a name changed; a fixture made different from the one above; a line before the anchor's end changed; a helper module edited): do not make it; `STOP Q10` with the compiler's first error and what a fix would need.
- Then, in `<wt>` with `<rn3>/target` (heavy: the slot rule first): `cargo fmt -p coagent-roster`, then `cargo fmt --all --check` and `cargo clippy -p coagent-roster -p coagent-proto --all-targets --locked -- -D warnings`, each in its log. fmt may change the layout of the appended lines only: quote `git -C '<wt>' diff --stat` (one file) and say by program that every changed line is after the anchor's end. A clippy report on an appended line: the fix rule above, then both again; the same report on the same line after a second fix: `STOP Q10`. Any other report: Closing (b)'s rules. Both clean: commit `T3` (Commits, below).
- At `T3`, record by program (its own log) the line numbers `L_i`, `L_j`, `L_k`: the file holds exactly three lines containing `back.is_empty()` (in tests i, j, k, in that order); `L` is that line if it holds `assert!(`, otherwise the line above it, which must be `    assert!(`. Also record `rn_h`'s named assertion line (569 at `N` [V:42]; the appended lines come after it, so it must still be 569).

## Item 2. The proofs (each in its own log, named in STATUS; order: (p1), then (p2) for the six copies, then (p0-after))
- (p1) GREEN at `T3`, plain, in `<wt>` with `<rn3>/target`: `cargo test -p coagent-roster --locked --test rn_removed_keys -- --nocapture --test-threads=1` (one thread, so no stderr line is split by another test's output; your STATUS :206 saw one split). Quote each new test's `ok` line and the `test result:` line. Expected [DR]: `11 passed; 0 failed`; on stderr 12 lines beginning `RN-H `, 12 `RN-I `, 6 `RN-J `, 18 `RN-K ` (counted by program), each ending `Err(CandidateRemoved)` or `Some(CandidateRemoved)`.
- (p2) Each mutant by hand. For `<m>` in `clean qm1 qm3 y2 x9 yl`, in that order, one at a time: `mkdir <rn3>/mut/<m>` and `git -C '<wt>' archive T3 | tar -x -C <rn3>/mut/<m>`, then every `.rs` under it given a new mtime. For each `<m>` but `clean`, the mutant helper (`python3 -B -I <rn3>/helpers/mutant.py <m>`) edits `<rn3>/mut/<m>/crates/coagent-roster/src/lib.rs` by TEXT, never by line number, with the old and new texts below (each the evidence diff's own lines: for a `c` hunk the `< ` lines become the `> ` lines; `y4.diff` is the one `a` hunk, `999a1000,1002`, three lines inserted after line 999, which is the same as inserting them before line 1000's text [RAN: the drafter parsed the five files and compared each with these texts]):
  - `qm1`, from `<ev2>/M/y4.diff`: old `                for k in removed {⏎`; new `                if !removed.is_empty() {⏎                    valid.removed_keys.clear();⏎                }⏎                for k in removed {⏎`. Prints: old before 1, new before 0, new after 1, old after **1** (the old text is the new text's last line).
  - `qm3`, from `<ev2>/M/y5.diff`: old `                        .find(|m| &m.key_id == k)⏎`; new `                        .find(|m| &m.key_id == k && m.role == Role::Guest)⏎`. Prints: 1, 0, 1, 0.
  - `y2`, from `<ev2>/M/y2.diff`: old `                for k in removed {⏎`; new `                for k in removed.iter().take(2) {⏎`. Prints: 1, 0, 1, 0.
  - `x9`, from `<ev2>/M/x9.diff`: the same old; new `                for k in removed.iter().take(1) {⏎`. Prints: 1, 0, 1, 0.
  - `yl`, from `<ev2>/M/yl.diff`: the same old; new `                for k in removed.iter().rev().take(1) {⏎`. Prints: 1, 0, 1, 0.
  (`⏎` is one newline; leading spaces 16, 20 or 24 as written. The counts before are over `N`'s `lib.rs`, which `T3` does not change [RAN: the two old texts 1, at lines 1000 and 1007, controls 2; the five new texts 0].) The helper reads the `.diff` file and builds old and new from it by the rule above, asserts them equal to the texts above (which it holds as literals), prints the three counts, and refuses (writes nothing, exit 1) if an old count before is not 1 or a new count before is not 0.
  Then the **tree comparer** (`python3 -B -I <rn3>/helpers/trees.py <rn3>/mut/clean <rn3>/mut/<m>`): it walks both trees with `os.walk(followlinks=False)`, compares each symbolic link by `os.readlink`, each file by its bytes, and the two path sets, and prints every path that differs and the number of links it compared. Required: exactly one path, `crates/coagent-roster/src/lib.rs`, and at least the two committed links under `crates/coagent-daemon/tests/gate/` compared equal (the repository commits three links at `N`: those two and `spikes/U6-configchange-block/raw/latest` [RAN: `git ls-tree -r N`, mode 120000]). Run the comparer once BEFORE the helper too: it must print no path (the two copies are equal). Then quote `diff -r -u --no-dereference <rn3>/mut/clean/crates/coagent-roster/src <rn3>/mut/<m>/crates/coagent-roster/src`: it is a record, not a grade (departure 9; the `--no-dereference` form printed one hunk and no loop line in your ADDENDUM-2 run [READ your STATUS :208] and in the check's [READ `<ev2>/M/x9.diff` header]; `/usr/bin/diff --help` does not list that option on this machine [RAN], so if it is refused, quote the refusal and go on: the comparer decides).
  Then the run, its own EMPTY target `<rn3>/mut/t<m>` (heavy; the slot rule first): `cargo test -p coagent-roster --locked --test rn_removed_keys -- --nocapture --test-threads=1` with `<tree>` = `<rn3>/mut/<m>`. Void (Item 2's V row): the log holds no line `Compiling coagent-roster v0.0.1 (<rn3>/mut/<m>/crates/coagent-roster)` with `<rn3>` written out, or holds `RED CONTROL BUILD`. Quote every `panicked at` line with its file:line:column and message, every `test … FAILED` line and the `test result:` line.
  **Expected [DR from the code and the check's runs; the check measured the deciders for QM-1, QM-3, Y-2 [V:52-54] and X-9, Y-L on `rn_h` [V:42, V:44]; the rows marked [DR*] for `rn_k` under X-9 and Y-L nobody measured]:**

| `<m>` | `test result` | the failing tests, each at its named assertion | the labels, exactly these, in this order |
|---|---|---|---|
| `clean` | 11 passed, 0 failed | none | none |
| `qm1` | 10 passed, 1 failed | `rn_i` at `rn_removed_keys.rs:<L_i>:5` | the six of "the device removed by version 3": starter's intake signing, Noise; deputy's intake signing, Noise; propose signing, Noise |
| `qm3` | 10 passed, 1 failed | `rn_j` at `:<L_j>:5` | the six of "the removed observer", in the same order |
| `y2` | 10 passed, 1 failed | `rn_k` at `:<L_k>:5` | the six of "the third of three removed", in the same order |
| `x9` | 9 passed, 2 failed | `rn_h` at `:569:5`; `rn_k` at `:<L_k>:5` | `rn_h`: the six "the device removed second" labels of ADDENDUM-2 Item 2 (your STATUS :210); `rn_k` [DR*]: twelve: at the starter's intake "the second of three removed" signing, Noise, then "the third of three removed" signing, Noise; the same four at the deputy's intake; the same four at propose |
| `yl` | 9 passed, 2 failed | `rn_h` at `:569:5`; `rn_k` at `:<L_k>:5` | `rn_h`: the six "the device removed first" labels [V:44]; `rn_k` [DR*]: twelve: "the first of three removed" and "the second of three removed", in the order of the `x9` row |

  (Each label is the helper's text, `<decider>: <who>, its <key> key`, for example `the starter's intake: the device removed by version 3, its signing key`. Why the others pass [DR]: QM-1 changes nothing for a version that removes from an empty record or removes all its devices at once; QM-3 changes nothing where the removed are guests (every other `rn_` test removes guests [V:59]); Y-2 changes nothing for a version that removes one or two; X-9 and Y-L change nothing for a version that removes one.)
- (p0-after) At `N3`, by the P0 helper over `git show "${N3}:…"`, with controls: the two `lib.rs` old texts still 1 at lines 1000 and 1007, and `git -C '<wt>' diff --quiet N N3 -- crates/coagent-roster/src` exits 0, so the next check can re-apply every mutant by text; each of the three new test names 1; `#[test]` 11.

## Item 3. BACKLOG (append only, after `N`'s bytes; written after (p2) is graded)
Append with one program step the lines strictly between the two `~~~` lines below, byte for byte (taken by program by line numbers you print first), each with its newline, after `N`'s file (which ends with a newline [RAN]):
~~~
- [ ] coagent-roster: three more tests of the record of removed keys are held by mutants applied by hand, not by red-control rows
  - Where: crates/coagent-roster/tests/rn_removed_keys.rs (rn_i_removals_in_two_versions_record_both_devices_at_the_three_deciders, rn_j_a_removed_observer_is_recorded_at_the_three_deciders, rn_k_three_removals_in_one_version_not_in_key_id_order_are_recorded_at_the_three_deciders); crates/coagent-roster/src/lib.rs (RosterChain::apply_with_report: the record carried from the held version, and the loop over the removed key ids); scripts/red-controls-roster.sh
  - Symptom: each test was shown RED under one mutant of the second independent check, applied by hand in a scratch tree, and green without it: rn_i under the record cleared on a version that removes somebody, rn_j under a removed entry recorded if it was a guest and not otherwise, rn_k under the loop taking the first two removals of a version; no red variant names those mutants, so a whole run of the red script does not show these tests' red. A row reusing the existing red name removed_keys_not_carried needs no line under src and was not added: it shows the record absent, which the rows on rn_a and rn_f already show, and it would add a row to that name's shared log (the entry on shared logs above).
  - Why deferred: the coordinator's ruling: a red variant for each mutant adds a line under src and a name in build.rs, in a round that changes neither
  - Discovered: 2026-12-12, the second independent check of lane ROSTER-NOTES
- Note (ROSTER-NOTES, 2026-12-12; correction, under the coordinator's ruling, of the entry beginning "[ ] scripts/red-controls-roster.sh: rows that share a red name and a test target share one log"): its words "the independent check found each second log holding no compile line" say more than was measured. In five of the six pairs the second row's log held no compile line; in the sixth (crowded_kept_for_non_guests, whose two rows are not next to each other in the script) it held one (the second independent check, which read the first check's logs and its own). The entry is left as written (this file takes appends, not edits).
~~~
  Proofs (the append itself is UNRUN; the figures computed by the drafter as for Item 1 [RAN]): `BACKLOG.md` **2 519** lines, **477 255** bytes, `hash-object` **`a6555a8683c9242e4959861e4a408a3337eb45af`**; `N`'s file (2 513 lines, 475 090 bytes, blob `aa6d032934448d96517d611cb0f7add2fad57d50` [RAN]) a byte prefix (`head -c 475090` of the file to `<rn3>/p0/bl_head.bin`, `cmp` with `git -C '<wt>' cat-file blob "${N}:BACKLOG.md"` written to `<rn3>/p0/N_BACKLOG.md`: silent); the appended part **2 165** bytes, 6 lines, blob `6b03af47b2c5a6a0ab9637c40f0a46bd783e66ba` (`git hash-object --no-filters` of `tail -c +475091` of the file written to `<rn3>/p0/block.bin`); none of never, every, only, always in it [RAN]. Unlike: restore `N`'s blob, append once more; unlike again: `STOP Q10`.
  (The second text corrects the coordinator's own words, which your ADDENDUM-2 Item 4 (c) copied as ordered [V:93, V:162]: the fault is not yours.)

## Findings 5 and 6 against the coordinator: how this round answers them
**Finding 5 [V:163]: the new tests have no red row.** How a row works [READ `scripts/red-controls-roster.sh:6-21`, `:185-200` at `N`]: a row is `name|target|test|text|item`; the script builds the crate with `COAGENT_RED_ROSTER=<name>` and calls the row RED when the test FAILED, the log holds `RED CONTROL BUILD (roster)`, and it holds the row's text. A name must be in `RED_ROSTER` (`crates/coagent-roster/build.rs:72`, an unknown name is refused, `:228-234` of the script), and it does something only through a `cfg(coagent_red_roster = "<name>")` branch in `src` (`lib.rs:996-997` holds the one for `removed_keys_not_carried`). So:
- A row that shows a new test red under ITS mutant (QM-1, QM-3, Y-2) needs a new `cfg` branch in `lib.rs` and a new name in `build.rs`: a product line. **Not possible in this round.**
- A row that REUSES an existing name IS possible with no product line (rows already reuse names: `removed_keys_not_carried` stands on `rn_a` and `rn_f`, `:161-162`). Under `removed_keys_not_carried` (no record at all) each new test would fail with every label [DR], and the row would be RED. **Not added, the drafter's recommendation:** it shows the record absent, which rows `:161-162` already show, and holds none of the three wrong forms this round is about; and it shares the log `removed_keys_not_carried.rn_removed_keys.log` with `:161-162`, the defect BACKLOG already records (the shared-log entry; finding 7 of the first check), so it would add pairs whose second log holds no compile line.
- So the script, its 122 rows and its blob `e6665a590ae98abf6dc7a45ce7eaeebdbfead288` stay as at `N`, and Item 3's first entry records that the four record tests of this lane beyond `rn_a` to `rn_g` (`rn_h` has its own entry) are held by hand-applied mutants. The next check re-applies them (below).
**Finding 6 [V:164]: which dependant runs the READY rests on.** On the check's runs at `N`, and on Scope proving that nothing they build changed: the dependants `coagent-audit`, `coagent-audit-host` (417/0/18) and `coagent-daemon` (395/0/2) ran at `N` beside main's crypto and proto [V:67-71]. This round changes only `crates/coagent-roster/tests/rn_removed_keys.rs` and `BACKLOG.md`; a file under `crates/coagent-roster/tests/` is compiled only as a test target of `coagent-roster` [DR: cargo builds a package's `tests/*.rs` for that package's tests only], and no file of the three dependant crates names `coagent-roster/tests` [RAN: `git grep -c -i 'coagent-roster/tests' N` outside the roster crate: hits only in `BACKLOG.md`, `docs/`, and comments of `crates/coagent-crypto/tests/channel.rs:189` and `crates/coagent-policy/tests/qa_strict.rs:4`; 0 in `crates/coagent-audit`, `crates/coagent-audit-host`, `crates/coagent-daemon`; control: `coagent-roster` in `*.toml` hits 7 manifests]; the three dependants' manifests name `coagent-roster` only as `path = "../coagent-roster"`, and each `[[test]] path` in them is a file under their own `tests/` [RAN: grep of the three `Cargo.toml` at `N`]. So the verdict's rule applies: "(D)'s proof that no `src/` line moved stands in for the dependants" [V:171]. Your Scope below is that proof: you run no dependant. If Scope finds any path changed beyond the two, that is `STOP Q10`, not a reason to run them.

## Scope (after `N3`, by program, each with a control; one log)
- `git -C '<wt>' diff --name-only N N3` is exactly `BACKLOG.md` and `crates/coagent-roster/tests/rn_removed_keys.rs`; `N T3` exactly the test file; `T3 N3` exactly `BACKLOG.md`; `git -C '<wt>' diff --name-only M N3` equals `git -C '<wt>' diff --name-only D H` (17 paths; `cmp` of the sorted lists silent [V:28]).
- `N`'s `rn_removed_keys.rs` (21 622 bytes) and `N`'s `BACKLOG.md` (475 090 bytes) are byte prefixes of `N3`'s; control: each with its first byte flipped is not.
- **S2** (ADDENDUM-2's helper, its `:202`): over `git -C '<wt>' diff -U0 N N3 -- crates`, every `+`/`-` line (not the headers) in a file matching `^crates/[^/]+/(src/|build\.rs$)`: **0 lines, 0 files**; control first, the same helper over `D H`: nonzero (your ADDENDUM-2 run printed 191 in 7 files [READ your STATUS :240]).
- Blob and tree ids equal at `N` and `N3` (`git rev-parse <sha>:<path>`), each with the control that `crates/coagent-roster/tests/rn_removed_keys.rs` differs: `crates/coagent-roster/src` `8e6329f5c4724fc783c47917cb6bed947433742d`, `crates/coagent-roster/build.rs` `bd02eb2fa9d8583d816e436f6a9412ffb38d5b49`, `crates/coagent-roster/Cargo.toml` `8cb7a0bc6298896eee3bf5f09b1170b74dc1355c`, `Cargo.toml` `874bdf7469718c4c15583ad7063370012ca358a0`, `Cargo.lock` `bc4b0a864edbca0f763da1838da451211afc7fcd`, `scripts/red-controls-roster.sh` `e6665a590ae98abf6dc7a45ce7eaeebdbfead288`, `crates/coagent-roster/tests/common` `e6167d20d87dfa42ad76071e3fcee6fa3f2d2dad`, `crates/coagent-roster/tests/deputy_common` `a0e72b7b88d3b7bcce5fe85f5d7ccdaa6ae0e3fc`, `crates/coagent-roster/tests/prop_common` `d2a7e4cd20452121c53a57505029ff766c62727a` [RAN at `N`].
- Everything else stays byte-equal: `git -C '<wt>' diff --stat N N3` lists the two paths and nothing else (the name-only check above is the program's).

## Closing (before READY; each in its own log; heavy runs under the slot rule)
- (a) ADDENDUM-2 Closing (a) again at `N3`, each with its control: the 30 protected sha256 equal; `head -218 crates/coagent-roster/tests/api_stability.rs | shasum -a 256` = `c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05` [READ your STATUS :244]; the ids of that Closing (a) equal `N`'s; the `pub` check over `git diff D N3 -- crates/coagent-roster/src` with ADDENDUM-2's pattern and its two planted controls.
- (b) `cargo fmt --all --check`; `cargo clippy -p coagent-roster -p coagent-proto --all-targets --locked -- -D warnings`; `cargo test -p coagent-roster -p coagent-proto --locked -- --list` at `N3`, set difference by program by (program, name) against the same list at `N` (272 names [V:66]; your `<rn2>/logs/b_list_N.txt` [READ your STATUS :250], or the same `--list` in a `git archive` of `N` under `<rn3>/n` with its own target `<rn3>/target-n`, heavy): exactly the three new names added (program `rn_removed_keys`), none removed; 275 names. The `rand_core` unused-workspace-dependency warning is known and not a failure [V:66].
- (c) `cargo test -p coagent-roster -p coagent-proto -p coagent-crypto --locked --no-fail-fast` WHOLE at `N3` (heavy). Expected [DR]: 40 `test result` lines, **359 passed, 0 failed, 0 ignored** (356 at `N` [V:66] + 3).
- (d) `bash '<wt>/scripts/red-controls-roster.sh'` WHOLE, ONCE, with `CARGO_TARGET_DIR=<rn3>/target`, `COAGENT_TOOLS=<rn3>/tools`, `RUSTUP_TOOLCHAIN=1.100.0` exported in the same command, in the log form above. Expected [DR from V:83 and `N`'s script]: `rows: 122`, 122 `RED`, 0 `NOT-RED`; `equivalence rows: 4`, all `GREEN`, with the two `property:` lines of your STATUS :260 word for word; release refused; unknown name refused; `GREEN: 268 tests ok` (265 [V:83] + 3); `ROSTER RED CONTROLS OK`; `exit=0`; every binary path of `<rn3>/tools/tmp/m3-roster/red/green.log` under `<rn3>/target/`.
- (e) The byte scan of your brief's section 5 over the two paths of Scope (whole files) and the messages of `T3` and `N3`, with its two planted controls; a hit on a line byte-identical to one at `N`, or on your tool's `Co-Authored-By:` trailer: report it as such; any other hit: `STOP Q10` with file and line number, not the text. The words review over the lines this round added (`git diff N N3`, `+` lines): never, every, only, always, each hit read against what it speaks of (the drafter's read of the appended lines finds none of the four [DR]). Every statement tagged READ, RAN, REASONED or UNVERIFIED; one UNVERIFIED list (the `rn_k` labels under X-9 and Y-L stay in it, marked TRUE or FALSE by (p2)); NOT DONE; STOPs.

## Commits
New commits only, on top of `N`; messages name no person and no seat: Item 1 in one commit (`T3`), `roster tests: removals in two versions, a removed observer, three removals in one version; the removed devices' keys refused at the starter's intake, the deputy's intake and propose`; Item 3 in a second (`N3` unless Closing changes a file), `BACKLOG: three record tests held by hand-applied mutants; a correction of the shared-log entry`. Your tool's `Co-Authored-By:` trailer may stand under each. If Closing (b) makes you change `rn_removed_keys.rs`: one more commit `roster tests: layout of the three record tests` on top, then (p1), (p2) and (p0-after) again at that commit (once; a second such change: `STOP Q10`), and Scope reads `T3` as that commit.

## What each result means (void rule first; then the step's rows; exactly one row applies, the first that matches; every cell is one sentence)
| step | result | what you do |
|---|---|---|
| any run | its log void (the `rev-parse` not the commit named, a line between the porcelain and `porcelain-end`, no `exit=` line, or the V row of (p2)) | clear the cause and make the run once more, and if it is void again write `STOP Q10` with both logs. |
| any heavy run | `/Volumes/Laptop-DEV` Available 5 or less | write `STOP Q10: disk /Volumes/Laptop-DEV <n> GiB, below 6` and start nothing. |
| any heavy run | a 1-minute load at 8.00 or above | wait 5 minutes, write the wait in STATUS, and read again. |
| A0 | the links and `rustc -V` as named | go to A1. |
| A0 | a link not as named, or `rustc -V` other than named | write `STOP Q10` with the lines quoted. |
| A1 | origin `main` not `M` (main moved) | write `STOP Q9: main is <sha>, not 1d4f136d; take in which?` and change nothing. |
| A1 | main is `M`, and origin `roster-notes` or `HEAD` is not `N`, or the branch is not `roster-notes` | write `STOP Q9: <what differs>`. |
| A1 | the above as named and a porcelain line | write `STOP Q9: the worktree is not clean (quoted)`. |
| A1 | all as named (whatever `audit-notes` reads, which you write down) | go to P0. |
| P0 | every count as named and every control 2 | go to Item 1. |
| P0 | a count other than named, or a control not 2 | write `STOP Q10` with the count. |
| Item 1, append | anchor 1, `endswith` True, the pre-fmt figures as named | run fmt and clippy. |
| Item 1, append | a figure unlike, the first time | restore the file from `N` and append once more. |
| Item 1, append | a figure unlike, the second time | write `STOP Q10` with both values. |
| Item 1, build | a compile error in the appended lines that the fix rule can mend | mend it under the fix rule, say what changed, and build again. |
| Item 1, build | a fix the rule forbids, or the same error after a second fix | write `STOP Q10` with the first error and what a fix would need. |
| Item 1, build | a build error in a file this round did not write | write `STOP Q12` with the compiler's first error. |
| Item 1, fmt/clippy | fmt changed only appended lines, and clippy is clean | commit `T3` and record `L_i`, `L_j`, `L_k`. |
| Item 1, fmt/clippy | fmt or clippy touches or reports a line before the anchor's end or in another file | write `STOP Q12` with the line. |
| Item 1, lines | not exactly three `back.is_empty()` lines, or an `L` line not `assert!(`, or `rn_h`'s line not 569 | write `STOP Q10` with the lines. |
| (p1) | 11 passed, 0 failed, and the `RN-` counts 12, 12, 6, 18 with each line ending in a `CandidateRemoved` answer | go to (p2). |
| (p1) | a new test fails at its named assertion (a twin accepted at `T3`, the head itself red) | write `STOP Q11` with the printed list and the log, and change no fixture. |
| (p1) | a new test fails at another line (a fixture or fresh-candidate assertion, an `unwrap` or `expect`) | run that test once more alone (`-- --exact <name> --nocapture`) under the same build in its own log, and if it then passes write both results in STATUS and go on, otherwise write `STOP Q11` with both logs. |
| (p1) | a test of `N` fails (one of the eight `rn_a` to `rn_h`) | run it once more alone in its own log, and if it then passes write both results and go on, otherwise write `STOP Q12` with both logs. |
| (p1) | all pass and an `RN-` count or a line's ending is not as named | write `STOP Q11` with the counts. |
| (p2), each `<m>` | the helper refuses (an old count before not 1 or a new count before not 0: the mutant does not apply), or its texts are not the table's | write `STOP Q10` with its prints. |
| (p2), each `<m>` | the comparer before the helper prints a path, or after it prints any path but `crates/coagent-roster/src/lib.rs`, or compares fewer than two links | write `STOP Q10` with its prints. |
| (p2), each `<m>` | the mutant copy does not compile | write `STOP Q10` with the compiler's first error (the check built each of them [V:42-47]). |
| (p2), `clean` | not 11 passed, 0 failed | run the failing test once more alone in the same copy and target, and if it then passes write both and go on, otherwise write `STOP Q12` with both logs. |
| (p2), each `<m>` | as its row of the expected table: the tests named fail at the lines named with exactly the labels named, in order, and the others pass | quote it and go to the next `<m>`. |
| (p2), each `<m>` | a test named fails at the line named but its labels differ (one missing, one extra, one twice, or out of order) | write `STOP Q11` with the log. |
| (p2), each `<m>` | a test named PASSES (the mutant not killed by it) | write `STOP Q11: <m> not killed by <test>` with the log. |
| (p2), each `<m>` | a test named fails at another line, or a test not named fails (killed at another line) | run that test once more alone in the same copy and target, in its own log, and if it then gives its row's result write both in STATUS and go on, otherwise write `STOP Q11` with both logs. |
| (p0-after) | every count and the `--quiet` exit as named | go to Scope. |
| (p0-after) | a count or the exit other than named | write `STOP Q10` with it. |
| Scope | every list, prefix, S2 figure and id as named, each control firing | go to Closing. |
| Scope | anything unlike, or a control silent | write `STOP Q10` naming it. |
| (a) | as named, controls firing | go to (b). |
| (a) | any unlike | write `STOP Q10` with both values. |
| (b) | the set difference other than the three new names | write `STOP Q10` naming each name, and read nothing more of (b). |
| (b) | the set as named, and fmt and clippy clean | go to (c). |
| (b) | fmt or clippy reports a line of `rn_removed_keys.rs` this round wrote | fix it under the fix rule and make the layout commit with its re-proofs (Commits). |
| (b) | fmt or clippy reports any other line | write `STOP Q12` with the report. |
| (c) | 40 lines, 359/0/0 | go to (d). |
| (c) | a build error | write `STOP Q12` with the first error. |
| (c) | a failing test | run it once more alone (`--exact`, in its package and target), and if it then passes write both and go on, otherwise write `STOP Q12` with its name and both logs. |
| (c) | no failing test and a count other than named | write `STOP Q10` with both counts. |
| (d) | everything as named | go to (e). |
| (d) | a row count other than 122 or an equivalence count other than 4 | write `STOP Q10` with both counts. |
| (d) | counts as named and a row `NOT-RED`, an equivalence row `NOT-GREEN`, a `property:` line not word for word, or release or unknown name not refused | write `STOP Q12` naming each. |
| (d) | a `green.log` binary path outside `<rn3>/target/` | write `STOP Q10`: the run is void. |
| (d) | rows as named and the green run not `GREEN: 268 tests ok` | apply (c)'s rows to each failing test, and if every test passed and the count is not 268 write `STOP Q10` with both counts. |
| (e) | every hit explained as named, controls firing | go to Final. |
| (e) | a hit not explained, or a control silent | write `STOP Q10` with file and line number. |
| Final | the push accepted and `ls-remote` reads `N3` | write the closing lines. |
| Final | the push refused, or `roster-notes` at origin not `N3` | write `STOP Q10` with the lines quoted, and never force. |
| Final | main moved past `M` at the read-back | write the sha in STATUS and go on (no merge this round). |
[DR: the drafter read each step's results against this table; each result above lands in one row.]

## What this round does NOT do (carried)
- No product line, no red variant, no red row, no edit of the red script, `docs/ROSTER.md`, `build.rs`, a helper module or any other test file.
- No merge of `main` or `audit-notes`; no dependants, no `scripts/check.sh`, no differential, no release property (departures (2), (5), (6)).
- The first check's findings 4, 7, 8, 9 stay OUT OF THE ROUND [V:133-137]; the second check's Notes 4 to 7 are answered by the record rules, not by STATUS edits; your ADDENDUM-2 STATUS lines stay as written (the verdict corrected none of them).
- The check's other untested inputs (a removal beside an addition, which `N` refuses 12 of 12 [V:55]; a key offered in the other key's place; more than three removals; a removal beside a role change): not this round; the next check may run them.

## Final
Push `roster-notes` only, new commits on top of `N`, with `git -C '<wt>' push origin roster-notes`: never main, never an amend, a rebase or a force push. Read back with `git -C '<wt>' ls-remote origin roster-notes main`, quoted, in a log. `git -C '<wt>' rev-parse --abbrev-ref roster-notes@{upstream}` still fails (quote its error). Last lines of STATUS, as your brief's Final (g) and your STATUS :293-294: `N3`'s full SHA alone on a line, then exactly

READY FOR QA ROSTER-NOTES

## For the next check (Friday's, not the seat's)
A third check must re-run, at `N3` [V:171-172]:
1. QM-1, QM-3 and Y-2 by the evidence's own edits (`<ev2>/M/y4.diff`, `y5.diff`, `y2.diff`; by text, with `y4`'s inserted lines placed before line 1000's text), each in its own archive and empty target, the whole crate with `--no-fail-fast`: each must be killed, by `rn_i`, `rn_j`, `rn_k` respectively, at the named assertion, with the labels the seat recorded. X-9 and Y-L the same way: each killed by `rn_h` (as before) and now `rn_k` too.
2. The roster suite (and proto, crypto) at `N3`, and the red script WHOLE (its two lane pairs graded by hand again; the shared-log entry stands).
3. Scope and S2 at `N3`: if only `rn_removed_keys.rs` and `BACKLOG.md` changed since `N`, (D)'s proof stands in for the dependants [V:171]; otherwise the dependants run.
4. If `main` or `audit-notes` has moved by then: the merge-in again, with the roster, proto and crypto suites, the dependants if a crate they build on changed, the red script whole, and the `BACKLOG.md` resolution with its proofs [V:172]; a trial merge with `audit-notes` as it then stands (its one conflict was at the end of `BACKLOG.md` [V:121]).
5. The seat's record against the record rules (times from `date`, `rev-parse` and porcelain in each log, one log per program step), and BACKLOG's two appends.
6. Optional, the drafter's [DR]: Y-P (`propose` reads the first record entry) is now killed by `rn_i` (two propose labels of the device removed by version 4) and `rn_k` (four propose labels), not only by `rn_h`; QM-2 and the check's other unrun inputs [V:19, V:180].
A third NO GO on this lane goes to the owner as a card, not to a fourth fix order.
