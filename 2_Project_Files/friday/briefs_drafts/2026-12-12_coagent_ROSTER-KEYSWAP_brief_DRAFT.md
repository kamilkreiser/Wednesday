From Friday (laptop coordinator), 2026-12-12. DRAFT by an in-session drafter, not yet second-read, not yet ruled on its QUESTIONS (section 9). Where a line of the body and a ruling (section 10, filled by the coordinator) differ, the ruling wins.

**What the drafter read and ran.** Every `path:line` below is at `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` (origin `roster-notes`, the lane checked by QA-ROSTER-NOTES-3), read with `git show` / `ls-tree` / `grep` only, between `date` 18:56:15 and 19:03:36 AEDT on 2026-12-12 (exact `date` outputs in the drafter's notes). [RAN] = the drafter ran it (read verbs only). [DR] = the drafter's reasoning, not run: confirm it. READ, NOT RUN = a cargo, worktree, write or push literal nobody has run in this form. RE-MADE AT ISSUE = a figure the coordinator makes again at `<B>` when filling it in. Line numbers in the files the lane edits WILL move once ROSTER-NOTES lands: find every anchor by its text (Item 0, P0), never by its number.

This brief is from Friday (the coordinator on the owner's laptop). Project: CoAgent ("Claude to Claude"), personal, no client. For a NEW seat, ROSTER-KEYSWAP, on **Opus**, with no memory. No mailbox: STATUS is how you report; a pane line naming an addendum in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` is how you are answered.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. `<wt>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-keyswap`. **BASE: `<B>` = `<sha filled by Friday at issue>`** (main AFTER the ROSTER-NOTES lane has landed; write it in full in every command). `<rks>` = your scratch folder `/private/tmp/rks<4 hex>` (20 characters; section 7, Where). STATUS: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_ROSTER_KEYSWAP.md`; you make it. Its last line always begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA ROSTER-KEYSWAP` (the head's full SHA alone on the line above it).

# ROSTER-KEYSWAP: a removed device's key is refused in either key's place

## 1. The promise
After this lane, compared with `<B>`:
- At the starter's intake, the deputy's intake and `propose`, a candidate is refused `CandidateRemoved` when its signing key OR its Noise key equals EITHER recorded key of ANY entry the deciding device's chain saw removed (R2). Today each offered key is compared with the removed keys of its own kind only.
- One new test file proves both swaps at the three deciders with a fresh candidate accepted as the control (test (a)), and one table test holds the record's carriage on the eleven fixtures of the check's probe (test (b), the verdict's Notes 2 to 7).
- One red variant, its `RED_ROSTER` name and its red-script row (R4).
- `BACKLOG.md`: one entry appended at the end (section 4, step 6).

**It is NOT:** any change to members' rules (`check_proposal_shape`, admission rule 5, the validator's `DuplicateDeviceKey`, `lib.rs:715-720` [RAN]); any public item added, removed or changed; any change to how the record is built or carried (`apply_with_report`, `lib.rs:994-1013` [RAN]); the daemon, the audit crates, the app; a refusal of a CURRENT member's key offered in the other key's place (section 9, Q-C); a landing.

**Why (the defect, read at `8424e22b…` [RAN]; the verdict's finding 1, `gate_ROSTER_NOTES_3_verdict.md:67`, `:178`, `:189-197`):**
- `ValidRoster::removed_keys` (`lib.rs:462`) is `BTreeMap<KeyId, (PublicKey32, PublicKey32)>`, the pair stored as `(noise_static, sign_pub)` (`lib.rs:1009`: `valid.removed_keys.insert(*k, (m.noise_static, m.sign_pub))`).
- `ValidRoster::removed_key_seen` (`lib.rs:517-521`) is `self.removed_keys.values().any(|(n, s)| s == sign_pub || n == noise_static)` (`:520`): the offered signing key is compared with recorded SIGNING keys only, the offered Noise key with recorded NOISE keys only.
- It has exactly three callers (`git grep -n removed_key_seen` over `crates/coagent-roster/src`: 4 lines, the definition and these three [RAN]): the starter's intake `intake.rs:488`, the deputy's intake `deputy_intake.rs:305`, `propose` `proposal.rs:357`. Each returns its `CandidateRemoved` (`intake.rs:491`, `deputy_intake.rs:308`, `proposal.rs:360` [RAN, by program, 19:03]) and nothing else at that call site.
- The check's probe `p13` (`gate_roster_notes_3_tests/M/qa_rn3_probe.rs:269-292`; log `P/P_p1.log:231-236` [RAN, read]): a removed device's SIGNING key as the Noise key, bound by a stranger's own signing key: starter's intake `Ok(ProposalId(0101…))`, deputy's intake `Ok(ProposalId(0202…))`, `propose` `Ok("SIGNED")`. Its NOISE key as the signing key: `Err(BadCandidate)` at the three.

## 2. Header
- Lane: ROSTER-KEYSWAP. Branch: `roster-keyswap` (absent on origin at 18:59:47-18:59:50: `ls-remote origin refs/heads/roster-keyswap` printed nothing, control `main` and `roster-notes` printed their lines; no brief in Friday's `briefs_drafts` names it: `ls | grep -i -c keyswap` 0 before this file [RAN]). Base: `<B>`. Model: Opus. A small lane: a tests-first commit, a fix commit, a BACKLOG commit.
- An independent check follows your READY, then the coordinator lands it. You never land anything; you push only `roster-keyswap`.
- Other lanes take this fix through their own merge-in of main after it lands; you touch no branch, worktree or STATUS but your own.

## 3. Files
**OWNED:**
- `crates/coagent-roster/src/lib.rs`: the BODY of `ValidRoster::removed_key_seen` and its `///` doc lines, and nothing else in the file. It reads `self.removed_keys` only (no other field, no new field, no new function). Its signature stays `fn removed_key_seen(&self, sign_pub: &PublicKey32, noise_static: &PublicKey32) -> bool`, private.
- ONE new test file `crates/coagent-roster/tests/rk_key_swap.rs` (name holds no gate word; `rk_` used by no file at `8424e22b…`: `ls-tree --name-only` of `crates/coagent-roster/tests/`: 37 entries, 0 beginning `rk`, control 4 beginning `rn` [RAN]). It declares `mod common; mod deputy_common; mod prop_common;` as `rn_removed_keys.rs:8-10` does and edits none of them.
- `crates/coagent-roster/build.rs`: ONE name appended to `RED_ROSTER`, right after `"evidence_per_session",` (at `8424e22b…` `build.rs:186`, the list closes `];` at `:187` [RAN]).
- `scripts/red-controls-roster.sh`: ONE row appended to `ROWS`, right after the `evidence_per_session|rn_evidence|…` row (at `8424e22b…` `:168`, `)` at `:169`; 122 `ROWS` entries and 4 `EQUIV` [RAN, Python count of lines starting with `"`]), under a one-line comment `# ROSTER-KEYSWAP: a removed device's key in the other key's place`. No existing row edited or removed.
- `docs/ROSTER.md`: only as Q-D rules (section 9).
- `BACKLOG.md`: one entry APPENDED at the end; the base file a byte prefix of the head file.

**Why a red variant (R4):** the roster lane's brief orders a red for each product property: `2026-12-11_coagent_ROSTER-NOTES_brief.md:68` ("Each property with its red and its opposite case"), `:76` (A7: names appended to `RED_ROSTER`, rows appended under a lane comment), `:108` (owned: `build.rs` "names appended to `RED_ROSTER` only"; the script "rows appended; no existing row edited or removed"), `:171` (Final (c): every row RED on its own test). Its ADDENDUM-3 waived reds only for rounds that change NO product line (`ADDENDUM-3:4`, `:15` departure (4), `:317`). This lane changes a product line, so the rule applies: one new red row.

**FORBIDDEN:** everything else. Above all: every other line of `lib.rs`; `intake.rs`, `deputy_intake.rs`, `proposal.rs`, `deputy.rs` and every other file under `crates/coagent-roster/src/`; `crates/coagent-roster/tests/rn_removed_keys.rs` and every other existing test file and helper module; every other crate; every `Cargo.toml`, `Cargo.lock`; `scripts/red-controls-core.sh`, `scripts/check.sh`; `apps/**`.
**PROTECTED** (equal at head and `<B>`, by program, Item 0 and F1): the 30 paths of `2026-12-11_coagent_ROSTER-NOTES_brief.md:112-141` (at `8424e22b…` all 30 equal that list's sha256 [RAN]; at main `7034b233…` 29 of 30, `Cargo.lock` differs [RAN], so the VALUES are read at `<B>` by the seat, RE-MADE AT ISSUE), plus `crates/coagent-roster/tests/rn_removed_keys.rs`, plus `head -218 crates/coagent-roster/tests/api_stability.rs` (`c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05` at `8424e22b…` and at `7034b233…` [RAN]).
**No public item moved:** `git -C '<wt>' diff <B> HEAD -- crates/coagent-roster/src | /usr/bin/grep -c -E '^[-+][^-+].*\bpub\b'` prints 0 (control: the same grep over a scratch copy of the diff with one planted `+pub fn x() {}` line prints 1). No `unsafe`. No new dependency.

## 4. The work, step by step
Each step in its own log (section 7, Logs). Each cargo command in the start form (section 7, Cargo). Anything not on this list: `STOP Q<n>`.

### Step 0. Base and machine (Item 0; no edit before every figure is in STATUS)
1. `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/roster-keyswap` prints `<B>	refs/heads/main` and no `roster-keyswap` line; `ls '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees'` does not list `roster-keyswap`. Otherwise `STOP Q1` (a different main is a question: do not cut, do not fetch).
2. `git -C '<repo>' worktree add --no-track -b roster-keyswap '<wt>' <B>` (READ, NOT RUN); `git -C '<wt>' rev-parse HEAD` prints `<B>`; `git -C '<wt>' rev-parse --abbrev-ref roster-keyswap@{upstream}` FAILS (quote its error). Never the local branch `main`.
3. **The base holds ROSTER-NOTES (R3).** In one log:
   - `git -C '<wt>' ls-tree <B> crates/coagent-roster/tests/rn_removed_keys.rs` prints `100644 blob c49a4417243e962cadc6bdafb95799918d3734ae	crates/coagent-roster/tests/rn_removed_keys.rs` (the blob at `8424e22b…` [RAN], RE-MADE AT ISSUE; the verdict names the same blob for `T3` and `N3`, `gate_ROSTER_NOTES_3_verdict.md:125`). Control: the same at `7034b233cfd781eec5802c97550e67fd95d0bacb` prints nothing [RAN].
   - `git -C '<wt>' show <B>:crates/coagent-roster/tests/rn_removed_keys.rs | /usr/bin/grep -c -E '^fn rn_[h-k]_'` prints `4`; control: `'^fn rn_[a-z]_'` prints `11` [RAN at `8424e22b…`; the file is 809 lines, 30 688 bytes].
   - `git -C '<wt>' show <B>:crates/coagent-roster/src/lib.rs | /usr/bin/grep -c -F '.any(|(n, s)| s == sign_pub || n == noise_static)'` prints `1` (at `8424e22b…` line 520 [RAN]); `git -C '<wt>' show <B>:crates/coagent-roster/src/lib.rs | /usr/bin/grep -c -F 'fn removed_key_seen('` prints `1`; `git -C '<wt>' grep -n -F 'removed_key_seen(' <B> -- crates/coagent-roster/src` prints exactly 4 lines (`lib.rs` once, `intake.rs`, `deputy_intake.rs`, `proposal.rs` once each).
   - Any figure other: `STOP Q1` (the lane is cut from the wrong base).
4. The protected list: sha256 of each of the 31 paths at `<B>` by a helper (`git show <B>:<path>` piped to `hashlib`), written to `<rks>/logs/protected_base.txt`; `api_stability.rs`'s first 218 lines as named. These base values are what F1 compares.
5. Section 7, Where: make `<rks>`; `rustc -V` in the start form prints `rustc 1.100.0 (0ef1bc386 2026-11-09)` (copied from the verdict `:18`, not re-made); another print: `STOP Q1`. `env | /usr/bin/grep -c COAGENT_RED` prints 0.

### Step 1. Tests first (commit `T`)
Write `crates/coagent-roster/tests/rk_key_swap.rs` (section 5). Format with `cargo fmt -p coagent-roster` (never `--all` without `--check`). Log `t_fmt.log`, `t_clippy.log` (porcelain: exactly `?? crates/coagent-roster/tests/rk_key_swap.rs`). Commit: `git -C '<wt>' add crates/coagent-roster/tests/rk_key_swap.rs` then `git -C '<wt>' commit -m 'roster tests: a removed device's key offered in the other key's place, at the starter's intake, the deputy's intake and propose; the record on the check's eleven fixtures'` (READ, NOT RUN).
Then, heavy, at `T` (the base product), log `t_run.log`: `cargo test --manifest-path '<wt>/Cargo.toml' --locked -p coagent-roster --test rk_key_swap -- --test-threads=1`, target `<rks>/tg`. **Expected at `T` [DR]:** `rk_a_…` FAILED at its last assertion, its list of what came back holding the signing-as-Noise answers at the three deciders (as `P_p1.log:231-233`) and the crafted variant (a2) at the three; `rk_b_…`: as Q-E rules: same-kind only, ok (the probe's eleven fixtures came back 0 of 186 at `N3`, verdict `:59`); with the (a1) offers kept, FAILED at its last assertion with ONLY (a1) labels in its list; every other test of the file ok. Quote every `panicked at` and the `test result:` line. The red at `T` is the proof of the defect against the base code (mutant MK-0 of section 5).

### Step 2. The fix (commit `F`)
1. `removed_key_seen`'s body becomes, in substance [DR]:
   `self.removed_keys.values().any(|(n, s)| s == sign_pub || n == noise_static || s == noise_static || n == sign_pub)`
   with the red variant (R4) as one `cfg!` branch in the same function, named `removed_keys_same_kind_only`, whose broken form is today's line (`s == sign_pub || n == noise_static`). Its doc says: whether either offered key equals either recorded key of an entry this device's chain saw removed; a chain that began after a removal does not hold that removal's keys. No other line of `lib.rs` changes.
2. `build.rs`: append `"removed_keys_same_kind_only",` after `"evidence_per_session",` (one line, preceded by `    // ROSTER-KEYSWAP (a removed device's key in the other key's place)`).
3. `scripts/red-controls-roster.sh`: append, after the `evidence_per_session` row, the comment line of section 3 and
   `"removed_keys_same_kind_only|rk_key_swap|<rk_a's full name>|<rk_a's failure text, word for word>|RK (a)"`.
   The failure text is the first words of `rk_a`'s last assertion message (section 5), present in its panic line.
4. `docs/ROSTER.md`: as Q-D rules.
5. fmt, clippy (fresh target `<rks>/tf`), then commit: `git -C '<wt>' add crates/coagent-roster/src/lib.rs crates/coagent-roster/build.rs scripts/red-controls-roster.sh` (and `docs/ROSTER.md` if Q-D says so); `git -C '<wt>' commit -m 'roster: the record of removed keys is read across kinds; a removed device's signing or Noise key is refused in either key's place at the starter's intake, the deputy's intake and propose'` (READ, NOT RUN).
6. Heavy, at `F`, log `f_run.log`: the same test command as Step 1: every test of `rk_key_swap` ok.

### Step 3. Mutants by hand (each in its own `git archive` copy of `F`, its own empty target, the test target `rk_key_swap` only)
Each: `git -C '<wt>' archive F | tar -x -C '<rks>/mut/<m>'` (the archive command printed in its log as text), one edit applied BY TEXT by a helper in `<rks>/helpers` (the old text counted exactly 1 before, the new text 1 after; otherwise `STOP Q3`), then the start form with `--test rk_key_swap -- --test-threads=1`, target `<rks>/mut/<m>-t`. The six diffs of the check (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_roster_notes_3_tests/M/edit_<x>.diff`, read only, copy nothing else of the check's files) are the edits for (b); their `-`/`+` lines are the old and new text (their line numbers are `8424e22b…`'s and will have moved: by text only). Expected red, from the probe table (verdict `:57-65`; section 5 names the fixture rows):
| mutant | edit | must fail | at the fixtures (probe's own) |
|---|---|---|---|
| MK-1 | `removed_key_seen` with only `s == noise_static` added (the half fix) | `rk_a` | (a2), the crafted device, at the three deciders |
| MK-2 | with only `n == sign_pub` added (the other half) | `rk_a` | (a1) signing-as-Noise at the three |
| MK-3 | the cross comparison made on the FIRST recorded entry only (`.values().take(1)` for the two added terms) | `rk_a` | (a3), the swap of the device removed SECOND |
| A-I | `edit_a1.diff` | `rk_b` | f01 quiet version between two removals; f11 five then five |
| A-J | `edit_a2.diff` | `rk_b` | f02 a guest then an observer |
| A-K | `edit_a3.diff` | `rk_b` | f03 four in one version; f11 |
| O-1 | `edit_o1.diff` | `rk_b` | f04 one then two in one version; f11 |
| O-2 | `edit_o2.diff` | `rk_b` | f05 a removal beside an addition |
| O-3 | `edit_o3.diff` | `rk_b` | f06 four versions removing one each; f03; f11 |
Red = `exit=101`, the named test in `failures:`, its panic line holding the fixture labels named (and no other test of the file failing). Each mutant's log quoted (`panicked at`, `test result:`). A mutant that passes: `STOP Q4` with its log; a mutant red at another test or another fixture: written as it is, not a STOP, if the named one is also red; otherwise `STOP Q4`.

### Step 4. Suites at `F` (heavy)
- `cargo fmt --manifest-path '<wt>/Cargo.toml' --all --check` (not heavy).
- `cargo clippy --manifest-path '<wt>/Cargo.toml' -p coagent-roster -p coagent-proto --all-targets --locked -- -D warnings`, into a FRESH empty target `<rks>/tc` (the verdict's Note 8, `:185`: a closing clippy that compiles nothing is LOOSE). Its log holds `Checking coagent-roster` naming `<wt>`; without it the run is void.
- `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-roster -p coagent-proto -p coagent-crypto --locked`, target `<rks>/ts`: every `test result:` line, sums by program. Expected [DR]: the base's figures plus `rk_key_swap`'s tests, 0 failed (at `N3` roster 268, proto 7, crypto 84, verdict `:75`; RE-MADE at `<B>` by Step 0 if Q-B says so).
- The dependants, as Q-B rules.
- Names: `-- --list` at `<B>` and at `F`, set difference by program: `F` minus `<B>` = the new tests only; `<B>` minus `F` empty.

### Step 5. Red script WHOLE, once (heavy)
`bash scripts/red-controls-roster.sh` run from `<wt>` as the roster lane brief's `:147` says (the counter matches only that form; never `cd`: `bash '<wt>/scripts/red-controls-roster.sh'` with `COAGENT_TOOLS='<rks>/tools'` and `CARGO_TARGET_DIR='<rks>/tr'`, READ, NOT RUN; if the heavy counter needs the relative form, `STOP Q5` and ask). Expected [DR]: 123 rows, every one `RED` (the base's 122 [RAN at `8424e22b…`] plus `removed_keys_same_kind_only`), its panic line quoted; 4 `EQUIV` `GREEN` with their `property:` lines word for word as the verdict `:88` quotes them; release build refused; unknown name refused; `GREEN: <n> tests ok` equal to Step 4's roster count. Then, by hand, the new row alone (`COAGENT_RED_ROSTER=removed_keys_same_kind_only` in the start form, `--test rk_key_swap -- --exact <rk_a's name>`, its own empty target): `exit=101`, `RED CONTROL BUILD (roster)` in the log, the row's text in the panic line. A row `NOT-RED` or an `EQUIV` `NOT-GREEN`: `STOP Q5`.

### Step 6. BACKLOG (append only, commit `K`), after Step 3 is graded
At the end of `BACKLOG.md`, by the Edit tool, in the file's own entry form (`- [ ] `, `  - Where:`, `  - Symptom:`, `  - Why deferred:`, `  - Discovered:`), the date from `date +%F`:
```
- [x] coagent-roster: a removed device's signing key offered as a Noise key was accepted at the three deciders — RESOLVED <date> (lane ROSTER-KEYSWAP): each offered key is now compared with both recorded keys of the removed entries
  - Where: crates/coagent-roster/src/lib.rs (ValidRoster::removed_key_seen), called by the starter's intake, the deputy's intake and propose; tests crates/coagent-roster/tests/rk_key_swap.rs
  - Symptom: before this lane each offered key was compared with the removed keys of its own kind; a removed device's signing key offered as a Noise key was accepted at the three deciders (the third independent check of lane ROSTER-NOTES, finding 1). Now each offered key is compared with both recorded keys. A removed device's Noise key offered as a signing key is refused BadCandidate before the record is read, as before; a device whose Noise key was chosen as another signing key is refused CandidateRemoved (rk_a, the crafted case)
  - Still open: a current member's key in the other key's place is not refused by the intakes or by the validator (DuplicateDeviceKey compares within each kind); whether a key accepted in the other place could be used to connect was not established
  - Discovered: <date>, lane ROSTER-KEYSWAP
```
(Entry form: the file's resolved form, `- [x] … — RESOLVED <date> (lane <NAME>): …`, as at `8424e22b…` `BACKLOG.md:233` [RAN; 103 `[x]` and 400 `[ ]` entries]; `Still open:` is not one of the file's sub-heads, so if Q-C rules (3) it goes; the `Still open` line follows Q-C's ruling; drop or change it as ruled. The words carry no "never", "every", "only", "always", "nothing".) Proof by program (Python `bytes.startswith`): the base file is a byte prefix of the head file, and the added bytes are this entry alone. Commit `git -C '<wt>' commit -m 'BACKLOG: lane ROSTER-KEYSWAP, a removed device's key in the other key's place'` (READ, NOT RUN).

### Step 7. F1, push, READY
F1 (each in its log): scope `git -C '<wt>' diff --stat <B> HEAD` names exactly the owned paths (four or five with `docs/ROSTER.md`, plus the test file); the 31 protected sha256 and `api_stability`'s head equal to Step 0.4's; `lib.rs`'s diff touches only lines inside `removed_key_seen` (by program: every hunk's line range inside the function's range at `<B>`, with a control: a planted hunk at another line is caught); the `pub` grep with its control; the BACKLOG prefix; the names scan (section 7); every step's outcome PASS / NOT RUN (with reason). Then `git -C '<wt>' push origin roster-keyswap` (never `-u`, never main, never force; READ, NOT RUN), read back in `remote.log` by `git -C '<wt>' ls-remote origin roster-keyswap main`. Last lines: the head's full SHA alone, then `READY FOR QA ROSTER-KEYSWAP`.

### Step 8. Outcomes (the cause on the line above each STOP line)
| step | outcome | what you do |
|---|---|---|
| 0 | every figure as named | cut, go on |
| 0 | main not `<B>`, the branch or worktree exists, a base figure other, `rustc -V` other | `STOP Q1`, cut nothing more |
| 1 | `rk_a` red at its last assertion with (a1), (a2) and (a3) labels only, at the three deciders; `rk_b` as Step 1 names under Q-E; every other test ok | commit stands; Step 2 |
| 1 | `rk_a` green at `T`, a label other than named, or another test red, or a compile error that survives one fix of your own test file | `STOP Q2` with the log |
| 2 | every `rk_key_swap` test ok at `F`, fmt and clippy clean | Step 3 |
| 2 | a test red at `F`, or fmt/clippy report on a line you did not write | `STOP Q2` |
| 3 | each mutant red as its row names | Step 4 |
| 3 | a mutant green, a text not counted 1, a mutant that does not compile | `STOP Q3` (edit) / `STOP Q4` (survivor) |
| 4 | suites 0 failed, names as named, dependants as Q-B | Step 5 |
| 4 | any red, or a void clippy twice | `STOP Q5` |
| 5 | 123 RED, 4 GREEN, both refusals, green run; the hand row red | Step 6 |
| 5 | otherwise | `STOP Q5` |
| 7 | F1 as named, push accepted, read-back = head | the last two lines |
| 7 | anything else | `STOP Q6`, never force |
| any heavy run | a disk below its floor | `STOP Q-DISK: <disk> <n> GiB, below <floor>`, run nothing |

## 5. Tests (`crates/coagent-roster/tests/rk_key_swap.rs`), each with the mutant it must kill and the variant it adds
Shape as `rn_removed_keys.rs`'s `rn_h` to `rn_k` and the probe's `ask`/`table` (`qa_rn3_probe.rs:44-81`): a helper asks each offer at the three deciders, each with a fresh intake: the starter's intake on the starter's chain from version 1 over every version but the last; the deputy's intake on v1's session chain over all versions (`session_at`, the last version grants v1 seats 6 and 7 and removes nobody); `propose` by v2 on v2's chain over every version but the last. Fixtures are built in code at run time (identities by `ids`, sessions by `session(n)` with numbers the file uses once). Each test's LAST assertion is `back.is_empty()` on the list of offers that came back, with a message naming the property; a fresh candidate (a twin of two devices no version lists) is `Ok` at the three (the control) before it.

**(a) `rk_a_a_removed_devices_key_is_refused_in_the_other_keys_place_at_the_three_deciders`.** Fixture: r1 genesis (limit 8); r2 adds v1 to v4, guests; r3 removes v3; r4 removes v4 (so a device removed SECOND exists); r5 grants v1 seats 6, 7. Offers, per removed device g in [v3, v4], with stranger x = the last identity:
- (a1) signing-as-Noise: `DeviceKeys { noise_static: g.sign_pub, sign_pub: x.sign_pub, binding_sig: x.sign(Binding, g.sign_pub) }` (as `qa_rn3_probe.rs:276-280`). Expected `CandidateRemoved` at the three after the fix; today `Ok` (p13).
- (a0) Noise-as-signing: `DeviceKeys { noise_static: x.noise_static, sign_pub: g.noise_static, binding_sig: junk_sig() }` (as `:282-286`). Today `BadCandidate` at the three: refused at check 6 (`intake.rs:452-455`, `deputy_intake.rs:272-276`, `proposal.rs:339`: `verify_device` fails, `identity.rs:319-327`, because nobody holds a signing secret for a Noise public key) BEFORE the record is read. What (a0) asserts is Q-A.
- (a2) the crafted device (the variant that makes the Noise-as-signing half reachable): a device D added in r2 whose `noise_static` is the 32 bytes of a stranger y's `sign_pub`, bound by D's own signing key (`Member::new(&keys, key_id(&keys.sign_pub, &keys.noise_static), …)`, `common/mod.rs:21-30`, `coagent_crypto::identity::key_id`, `identity.rs:69`) [DR: `validate_one` checks the binding, `lib.rs:696`, and refuses small-order Noise keys only; an Ed25519 encoding read as an X25519 key is small-order with negligible chance]; D removed with v3 in r3; offer `y`'s own keys rebound: `DeviceKeys { sign_pub: y.sign_pub (= D's recorded Noise key), noise_static: a fresh Noise key, binding_sig: y.sign(Binding, that Noise key) }`. It verifies, so it reaches the record. Today `Ok` at the three [DR]; after the fix `CandidateRemoved`.
- (a3) position: (a1) for v4, the device removed in the LATER version (the record's second entry: the record is a `BTreeMap` by key id and `ids` sorts identities by key id, `common/mod.rs:13` [RAN], so v3's entry is first and v4's second [DR]).
Labels: decider, device (`removed first` / `removed second` / `crafted`), offer (`a0`/`a1`/`a2`). Kills: MK-0 (the base code, Step 1's red: a1 and a2 back), MK-1 (a2 back), MK-2 (a1 back), MK-3 (a3 back); the existing reds `intake_removed_by_id_only`, `deputy_intake_removed_by_id_only`, `propose_removed_by_id_only` (each decider's call skipped) also turn it red at their decider [DR]. Variants beyond the finding's example: position (a3), kind (a2, a Noise key in the signing place), version (two removal versions, not one).

**(b) `rk_b_the_record_holds_on_the_checks_eleven_fixtures_at_the_three_deciders`** (the verdict's Notes 2 to 7, `:179-184`, as ONE table test, `:187`). One table row per fixture of `qa_rn3_probe.rs:104-243`, device for device, each asked as the probe's `table` asks (each removed device's two same-kind twins, at the three deciders):
| row | probe | fixture | the mutant it kills (verdict `:60-65`) |
|---|---|---|---|
| f01 | p01 | a quiet version (an addition) between two removals | A-I (6 of 12 back) |
| f02 | p02 | a guest removed, then an observer | A-J (6 of 12) |
| f03 | p03 | four removed in one version, not in key-id order | A-K (6 of 24), O-3 (6 of 24) |
| f04 | p04 | one removed, then two in one version | O-1 (6 of 18) |
| f05 | p05 | a removal beside an addition in one version | O-2 (6 of 6) |
| f06 | p06 | four versions removing one each | O-3 (6 of 24) |
| f07 | p07 | a removal beside a role change | none of the six (the verdict: `N3` right "beside a role change", `:66`) |
| f08 | p08 | two removals beside a limit change | none of the six (`:66`) |
| f09 | p09 | the removed grant holder | none of the six (`:66`) |
| f10 | p10 | removed, re-invited, removed again | none of the six (`:66`) |
| f11 | p11 | five removed, five added, five more removed | A-I (30 of 60), A-K (24 of 60), O-1 (30 of 60), O-3 (42 of 60) |
Variants beyond the probe (two more rows, the seat writes them): f12 a removal IN the version that grants (the probe's last version removes nobody; here r_last removes one and grants, and the deputy's chain is asked on it); f13 a guest made an observer in one version and removed in the next (kind changed before the removal). After the fix, each row also asks the signing-as-Noise offer (a1) for each removed device, so the swap is held on every fixture shape, not only (a)'s. Expected at `T` [DR]: f01 to f13 same-kind offers all refused (probe: `N3` 0 of 186); the added (a1) offers come back at `T` and are refused at `F`. **This makes (b) red at `T`**; Step 1's expected outcome then names `rk_b` red at its (a1) offers only (Q-E: keep (a1) in (b), or keep (b) same-kind only and green at `T`).

## 6. What the fix changes, decider by decider and offer by offer [code READ at `8424e22b…`; effects DR]
| decider | offer | decides today (line) | today's answer | after the fix |
|---|---|---|---|---|
| starter's intake | signing as signing (removed S as sign_pub, fresh Noise) | `intake.rs:488`, term `s == sign_pub` (`lib.rs:520`) | `CandidateRemoved` | unchanged |
| starter's intake | Noise as Noise | `:488`, term `n == noise_static` | `CandidateRemoved` | unchanged |
| starter's intake | signing as Noise | passes check 6 (`:451-455`), the member tests (`:463-483`, same kind), the record (`:488`, same kind) | `Ok(ProposalId)` (p13) | `:488` true by the new `s == noise_static`: `CandidateRemoved` (`:491`) |
| starter's intake | Noise as signing | check 6, `verify_device` (`:452`) | `BadCandidate` | unchanged (the record is not reached) unless crafted (a2): then `CandidateRemoved` by `n == sign_pub` |
| deputy's intake | signing as signing | `deputy_intake.rs:305`, `s == sign_pub` | `CandidateRemoved` | unchanged |
| deputy's intake | Noise as Noise | `:305`, `n == noise_static` | `CandidateRemoved` | unchanged |
| deputy's intake | signing as Noise | passes `:271-276`, key-in-use `:291-301` (same kind), `:305` | `Ok(ProposalId)` (p13) | `CandidateRemoved` (`:308`) |
| deputy's intake | Noise as signing | `:272-273` `verify_device` | `BadCandidate` | unchanged; crafted (a2): `CandidateRemoved` |
| `propose` | signing as signing | `proposal.rs:357` | `CandidateRemoved` | unchanged |
| `propose` | Noise as Noise | `:357` | `CandidateRemoved` | unchanged |
| `propose` | signing as Noise | passes `:339`, the key-id test `:343-353`, `:357` | `Ok(SignedProposal)` (p13 `"SIGNED"`) | `CandidateRemoved` (`:360`) |
| `propose` | Noise as signing | `:339` `verify_device` | `BadCandidate` | unchanged; crafted (a2): `CandidateRemoved` |
The error for an offer the fix newly refuses is `CandidateRemoved`: the code fixes it (each call site returns only that variant), and `docs/ROSTER.md:178` already lists "`CandidateRemoved` for the record" for check 7. A new variant would be a public addition, forbidden (roster lane RULING 10, `:243`). So no question on that error; the question is only (a0)'s, Q-A.

**Does reading across kinds refuse a legitimate offer? [DR]**
- A new device: its signing key and its Noise key are generated apart; equal to a recorded key of the other kind only by a collision of 32-byte keys: no.
- A current member offered as itself: `CandidateIsMember` decides first (`intake.rs:458`, `deputy_intake.rs:278`, `proposal.rs:340`): unchanged.
- A device removed and re-invited directly under the same keys (in the record AND a member): offered as itself, `CandidateIsMember` first; its same-kind twins keep `CandidateSignKeyInUse` / `CandidateNoiseKeyInUse` / `CandidateKeyInUse` (member tests run before the record, `intake.rs:463-483`, `deputy_intake.rs:291-301`; `rn_f` holds it). Its CROSS-kind twin (its signing key as a Noise key) is accepted today (the member tests are same-kind) and becomes `CandidateRemoved` after the fix: a change of answer for a current member's key in the other place, refused under the removal's name. No legitimate device offers another device's key; but the label differs from what a current member's twin gets. That is Q-C.
- A current member never removed, its key in the other place: accepted today and after the fix (the record does not hold it; members' tests and the validator, `lib.rs:715-720`, compare within each kind). The verdict's NOT-checked list names it (`:218`). Q-C.

## 7. The seat's rules
**STOP labels** (question in STATUS, last line `STOP Q<n>: …?`; wait): Q1 base and machine; Q2 tests and fix; Q3 a mutant edit does not apply; Q4 a mutant survives; Q5 suites and the red script; Q6 scope, names, push; Q-DISK. Each fires once per cause; the same cause after an answer: `STOP Q<n> AGAIN`. On any STOP: no push, fetch, reset, amend or force; remove nothing; wait.
- **Where.** `ls /private/tmp`, quoted; 4 hex by `/usr/bin/openssl rand -hex 2`; `<rks>` = `/private/tmp/rks<4 hex>` (20 characters; `ls /private/tmp | /usr/bin/grep -i -c '^rks'` printed 0 at 18:59, control `-e '^rn' -e '^apl'` printed 5; `rks-` and `/rks` appear in no brief of 12-11 or 12-12 in `briefs_drafts` (every file 0), control `/r3qa` 14 in the QA-ROSTER-NOTES-3 check brief [RAN]; a name already there: choose another 4 hex and say so). `mkdir '<rks>'` (no `-p`), then `mkdir '<rks>/tools' '<rks>/logs' '<rks>/helpers' '<rks>/mut'`, and two links `ln -s '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo' '<rks>/tools/cargo'`, the same for `rustup`; quote `ls -la '<rks>/tools'`. Every target under `<rks>` (the system disk), never in the repository.
- **Disk floors.** `df -g /Volumes/Laptop-DEV /private/tmp` before each heavy run: 8 GiB on `/private/tmp`, 2 GiB on `/Volumes/Laptop-DEV` (the APP-LOCK brief's floors; they read 32 and 31 at 18:59:47 [RAN]).
- **Slot rule** (the APP-LOCK brief's, `2026-12-12_coagent_APP-LOCK_brief.md:139`). Heavy = Step 1's and Step 2's runs, each mutant, Step 4's clippy and test runs, Step 5. Before each, in a log with `date '+%F %T %Z'` before and after: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (an error or no number counts as FULL; start at 0, 1 or 2; at 3 or more wait and look again every few minutes; it printed 1 at 18:59:47 [RAN]); the disk floors; then two `uptime` reads 20 seconds apart, both 1-minute loads below 8.00 to start; otherwise wait 5 minutes, write the wait in STATUS, read again (never a STOP; the load read 9.73 at 18:59 [RAN]: expect waits). One heavy run of yours at a time.
- **Cargo (the start form).** Never `cd`. `COAGENT_TOOLS='<rks>/tools' CARGO_TARGET_DIR='<target>' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<tree>/scripts/env.sh' && cargo <subcommand> --manifest-path '<tree>/Cargo.toml' <arguments> -- <test arguments>"`; `--manifest-path` right after the subcommand, before any `--`. No `COAGENT_RED*` variable set except where Step 5 names it.
- **Logs (record form, R6).** Each step `{ date '+%F %T %Z'; git -C '<wt>' rev-parse HEAD; git --no-optional-locks -C '<wt>' status --porcelain; echo 'porcelain-end'; <the command>; echo "exit=$?"; date '+%F %T %Z'; } > '<rks>/logs/<name>.log' 2>&1`, named in STATUS. Every time in STATUS is copied from a `date` line a log holds, never typed and never a pattern. A run in an archive copy also prints `git -C '<wt>' rev-parse <the commit archived>` and the archive command as text. A log whose `rev-parse` is not the commit named, a line between the porcelain and `porcelain-end` (save Step 1's and 2's fmt/clippy before their commits, whose porcelain is named), or no `exit=` line: the run is VOID; once more; void twice: its step's STOP.
- **File names.** No file or folder name you create holds merge, push, start, deploy, continue, resume, archive, begin or proceed (the read-back log is `remote.log`; the archive copies sit under `<rks>/mut/`).
- **Evidence** holding conflict markers or secret-shaped strings is stored hex-encoded (`.hex`), with the sha256 of the raw bytes beside it.
- **Processes.** None of this lane's runs opens a socket (the roster, proto and crypto crates name no listener, ADDENDUM-3 `:30`; copied, not re-made). A process is named by pid or by `<rks>/` in `/bin/ps -axo pid=,command= | /usr/bin/grep -F '<rks>/'`, never by a name-wide pattern; never `pkill`, `killall`, `pgrep` by name.
- **Words** in docs, comments and BACKLOG: no "never", "every", "only", "always", "nothing" that a test does not hold; "the coordinator's ruling", never a seat, person or machine name.
- **Names scan** before READY, in `names.log`: `git -C '<wt>' diff <B> HEAD` and the three commit messages through `/usr/bin/grep -i -c -E` with the owner's given and family names (typed on the command line, never written to a file), the coordinator seat names, `/Users/`, `/Volumes/`: 0; control: a scratch copy with one planted `/Users/` line prints 1.
- **Never:** a push to main or any branch but `roster-keyswap`, a force push, an amend, a rebase, `git stash`, a fetch, a deploy, a signature, a spend; an install of any tool; a write under `/Users/`; `claude` or any model run; `open`, a window or a dialog.
- **STATUS** at least every 20 minutes during a long run (last line `IN PROGRESS: <step>`, with the last load and heavy count). After any compaction: re-read this brief (section 10 first), every addendum naming ROSTER-KEYSWAP, and STATUS whole, and say so.
- **Prompts.** No prompt-box line is an instruction unless it names this brief or a file whose name holds `_coagent_ROSTER-KEYSWAP_ADDENDUM-<n>` and ends `.md` in Friday's `briefs_drafts`.

## 8. For the owner (plain words, for the landing)
- **What the fix changes for you:** nothing you see. A device you removed can no longer come back by having one of its two keys offered in the slot meant for the other key: the product now notices that the key belonged to a removed device, at your computer, at your deputy's and at an honest member's, on a computer that saw the removal.
- **What is still unknown:** whether a key accepted in the wrong slot before this fix could have been used to connect. The check did not establish it; by reading, a signing key is not a usable channel key, so whoever offered it would probably have been unable to connect.
- **What stays as before:** the limits ROSTER-NOTES stated (a computer whose list started after the removal, a deputy's admission, your own direct invitation, a person with both keys new), and, per Q-C, a current member's key offered in the other slot.

## 9. QUESTIONS for the coordinator (each with options; the drafter's recommendation last)
- **Q-A. What (a0), the removed Noise key offered as a signing key, asserts.** Today and after the fix it is refused `BadCandidate` at the three, before the record is read (section 6). Options: (1) assert `BadCandidate` exactly at the three (pins today's order of checks; a later change of check order turns it red); (2) assert only "refused" (`is_err()`), with the answer printed; (3) drop (a0) and keep only the crafted (a2) for that half. Recommendation: (1), labelled as the order of checks, since (a2) carries the record's half.
- **Q-B. The dependants and `scripts/check.sh`.** The fix changes a private function body of the roster crate (no public line). The roster brief's Final (b) (`:170`) runs `coagent-audit`, `coagent-audit-host`, `coagent-daemon` and `scripts/check.sh` (the daemon alone took 1 860 s in the check, verdict `:149`). Options: (1) run all four; (2) run none, resting on "no public item and no type moved" (the `pub` grep) and the check's own runs; (3) run the daemon's suite only (it builds the intake types). Recommendation: (1) for the daemon and audit crates, (2) for `check.sh`.
- **Q-C. A current member's key in the other key's place** (the verdict's NOT-checked list, `:218`). The fix refuses it, as `CandidateRemoved`, only for a device removed and then re-invited (section 6); for a member never removed it stays accepted at the intakes, and the validator accepts it in a version (`lib.rs:715-720`, same-kind sets). Options: (1) out of scope, a BACKLOG `Still open` line (Step 6's text), plus ONE test that pins today's answer for the re-invited device's cross-kind twin (`CandidateRemoved` after the fix) so the change is seen; (2) in scope: add cross-kind member tests at the two intakes and `propose` (owned files grow to `intake.rs`, `deputy_intake.rs`, `proposal.rs`; a new error? existing `CandidateSignKeyInUse`/`CandidateNoiseKeyInUse`/`CandidateKeyInUse`), and a red each; (3) out of scope, no test. Recommendation: (1).
- **Q-D. `docs/ROSTER.md`.** Its sentences already say "the removed device's signing key or its Noise key" (`:178`, `:285`, `:306`, `:643`, read at `8424e22b…` [RAN]); they were wider than the code, and the fix makes them true for the reachable offers. Options: (1) no doc edit; (2) one phrase "in either key's place" in `:178` (the check-7 row) and `:306` (I-6), nothing else. Recommendation: (2), so the doc names the kind question the check found.
- **Q-E. Whether test (b) also asks the signing-as-Noise offer on each fixture** (red at `T` then) or stays same-kind (green at `T`, a guard of the record's carriage only). Recommendation: ask it (the swap held on every fixture shape), with Step 1's outcome rows reading "`rk_a` and `rk_b` red at their (a1)/(a2) offers only".

## 10. RULED BY THE COORDINATOR
(filled at issue)

## PARALLEL SEATS
(filled at issue)
