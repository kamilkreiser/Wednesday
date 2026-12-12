From Friday (laptop coordinator), 2026-12-12. FINAL: the in-session drafter's DRAFT, second-read and repaired (findings: `2026-12-12_coagent_ROSTER-KEYSWAP_second-reader_findings.md` beside this file), with the coordinator's rulings A to E written into the body (section 10). Issued at `<HH:MM>` (filled by Friday at issue).

**Marks.** Every `path:line` is at `8424e22b12a3de50cd2cb4b4cd54090385a6c95d` (origin `roster-notes`, the lane checked by QA-ROSTER-NOTES-3), read with `git show` / `ls-tree` / `grep` only. [RAN] = run by the drafter and re-made by the second reader by program between 19:06 and 19:15 AEDT. [DR] = reasoning from code read, not run: the run you make confirms it or STOPs. READ, NOT RUN = a cargo, worktree, write or push literal nobody has run in this form. COPIED = a figure copied from another file, not re-made. RE-MADE AT ISSUE = a figure that depends on `<B>`, re-made by Friday at issue with the command in section 11. Line numbers in files that ROSTER-NOTES' landing may touch can move: find every anchor by its TEXT (Step 0.3), and use a number only as a hint.

This brief is from Friday (the coordinator on the owner's laptop). Project: CoAgent ("Claude to Claude"), personal, no client. For a NEW seat, ROSTER-KEYSWAP, on **Opus**, with no memory. No mailbox: STATUS is how you report; a pane line naming an addendum in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` is how you are answered.

`<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. `<wt>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees/roster-keyswap`.
BASE: <sha filled by Friday at issue>
`<B>` below = that BASE (origin `main` AFTER the ROSTER-NOTES lane has landed); write it in full in every command. `T`, `F`, `K` = the full SHAs of your three commits (Steps 1, 2, 6), written in full in each command. `<rks>` = your scratch folder `/private/tmp/rks<4 hex>` (20 characters; section 7, Where). STATUS: `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/5_Project_History/STATUS_ROSTER_KEYSWAP.md`; you make it. Its last line begins with one of `IN PROGRESS: `, `STOP Q<n>: `, `READY FOR QA ROSTER-KEYSWAP` (the head's full SHA alone on the line above it).

# ROSTER-KEYSWAP: a removed device's key is refused in either key's place

## 1. The promise
After this lane, compared with `<B>`:
- At the starter's intake, the deputy's intake and `propose`, check 7's record test (`removed_key_seen`) is true when the offered signing key OR the offered Noise key equals EITHER recorded key (Noise or signing) of ANY entry the deciding device's chain saw removed. The call sites are unchanged, so the answer is `CandidateRemoved`. Today (`lib.rs:520` [RAN]) the offered signing key is compared with recorded signing keys and the offered Noise key with recorded Noise keys.
- What reaches that test is decided earlier and does not change: an offer whose signing key cannot sign its own Noise key is refused `BadCandidate` at check 6 (the binding check), before the record is read. So for an HONEST removed device only one swap is new: its signing key offered as a Noise key (bound by another signing key). The other swap reaches the record only for an entry whose recorded Noise key is the bytes of some identity's signing key (the crafted case, test (a2)).
- One new test file, three tests: (a) both swaps at the three deciders with a fresh candidate accepted as the control; (b) one table test of the check's eleven fixtures plus two, each asked same-kind AND signing-as-Noise (the verdict's Notes 2 to 7, RULED E); (c) the re-invited device (RULED C).
- One red variant, its `RED_ROSTER` name and its red-script row (R4, section 3).
- `docs/ROSTER.md`: the words "in either key's place" at two anchors (RULED D, Step 2.4).
- `BACKLOG.md`: two entries appended at the end (Step 6).

**It is NOT:** any change to members' rules (`check_proposal_shape`, admission rule 5, the validator's `DuplicateDeviceKey` rule `lib.rs:714-720` [RAN]); any public item added, removed or changed; any change to how the record is built or carried (`RosterChain::apply_with_report`, `lib.rs:994-1013` [RAN]); the daemon, the audit crates, the app; a refusal of a CURRENT member's key offered in the other key's place (RULED C: out of scope, a BACKLOG entry); a landing.

**Why (the defect, read at `8424e22b…` [RAN]; the verdict `gate_ROSTER_NOTES_3_verdict.md` finding 1 `:178`, p13 result `:67`, its BACKLOG text `:189-197`):**
- `ValidRoster::removed_keys` (`lib.rs:462`) is `BTreeMap<KeyId, (PublicKey32, PublicKey32)>`, the pair stored as `(noise_static, sign_pub)` (`lib.rs:1009`: `valid.removed_keys.insert(*k, (m.noise_static, m.sign_pub));`, count 1 [RAN]).
- `ValidRoster::removed_key_seen` (`lib.rs:515-521`: doc `:515-516`, `fn` `:517`, closing `}` `:521`) is `self.removed_keys.values().any(|(n, s)| s == sign_pub || n == noise_static)` (`:518-520`; the `.any(...)` text count 1, line 520 [RAN]).
- It has three callers (`git grep -n -F 'removed_key_seen(' 8424e22b… -- crates/coagent-roster/src`: 4 lines, the definition and these three [RAN]): the starter's intake `intake.rs:488`, the deputy's intake `deputy_intake.rs:305`, `propose` `proposal.rs:357`. Each returns its `CandidateRemoved` (`intake.rs:491`, `deputy_intake.rs:308`, `proposal.rs:360` [RAN]) and nothing else at that call site.
- Check 6, before each of them: `intake.rs:451-455`, `deputy_intake.rs:272-276`, `proposal.rs:339` call `verify_device` (`crates/coagent-crypto/src/identity.rs:319-333`: a small-order Noise key refused, then `verify_sig(&keys.sign_pub, Binding, noise_static, binding_sig)` with `verify_strict`) and map its error to `BadCandidate` [RAN].
- The check's probe `p13` (`gate_roster_notes_3_tests/M/qa_rn3_probe.rs:267-292`; log `P/P_p1.log:231-236` [RAN, read]): a removed device's SIGNING key as the Noise key, bound by a stranger's signing key: starter's intake `Ok(ProposalId(0101…))`, deputy's intake `Ok(ProposalId(0202…))`, `propose` `Ok("SIGNED")`. Its NOISE key as the signing key, with a junk signature: `Err(BadCandidate)` at the three.

## 2. Header
- Lane: ROSTER-KEYSWAP. Branch: `roster-keyswap` (absent on origin: `ls-remote origin refs/heads/roster-keyswap` printed nothing at 19:06:56, control `main` `7034b233…` and `roster-notes` `8424e22b…` printed in the same call [RAN]; RE-MADE AT ISSUE). Base: `<B>`. Model: Opus. A small lane: a tests-first commit `T`, a fix commit `F`, a BACKLOG commit `K`.
- An independent check follows your READY, then the coordinator lands it. You land nothing; you push `roster-keyswap` and no other branch.
- Other lanes take this fix through their own merge-in of main after it lands; you touch no branch, worktree or STATUS but your own.

## 3. Files
**OWNED (exactly these six paths change; F1 proves it):**
- `crates/coagent-roster/src/lib.rs`: the BODY of `ValidRoster::removed_key_seen` and its `///` doc lines (at `8424e22b…` `:515-521`), and no other line of the file. It reads `self.removed_keys` and no other field; no new field, no new function. Its signature stays `fn removed_key_seen(&self, sign_pub: &PublicKey32, noise_static: &PublicKey32) -> bool`, private.
- ONE new test file `crates/coagent-roster/tests/rk_key_swap.rs` (`ls-tree --name-only 8424e22b… crates/coagent-roster/tests/`: 37 entries, 0 names beginning `rk`, control 4 beginning `rn` [RAN]). It declares `mod common; mod deputy_common; mod prop_common;` as `rn_removed_keys.rs:8-10` does and edits none of them; every helper it needs it writes in itself (the probe's `prop_keys`, `ask`, `chain` at `qa_rn3_probe.rs:16-55` are the model; copy their shape, not the file).
- `crates/coagent-roster/build.rs`: ONE name appended to `RED_ROSTER`, right after `"evidence_per_session",` (at `8424e22b…` `:186`; `];` at `:187` [RAN]).
- `scripts/red-controls-roster.sh`: ONE row appended to `ROWS`, right after the row beginning `"evidence_per_session|rn_evidence|` (at `8424e22b…` `:168`; the array's `)` at `:169`; `ROWS` 122 entries, `EQUIV` 4 [RAN, by program: lines beginning `"` between `ROWS=(` `:24` and its `)`, and between `EQUIV=(` `:173` and `:183`]), under one comment line `# ROSTER-KEYSWAP: a removed device's key in the other key's place`. No existing row edited or removed.
- `docs/ROSTER.md`: the two insertions of Step 2.4 and no other change.
- `BACKLOG.md`: two entries APPENDED at the end; `<B>`'s file a byte prefix of the head's.

**Why a red variant (R4):** the roster lane's brief orders a red for each product property: `2026-12-11_coagent_ROSTER-NOTES_brief.md:68` ("Each property with its red and its opposite case"), `:76` (A7: names appended to `RED_ROSTER`, rows appended under a lane comment), `:108` (owned: `build.rs` "names appended to `RED_ROSTER` only"; the script "rows appended; no existing row edited or removed"), `:171` (Final (c): every row RED on its own test) [RAN, read]. Its ADDENDUM-3 (`2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-3_fix-round-after-second-no-go.md`) waived reds for a round that changed no product line (`:15` departure (4); BACKLOG text `:317` "in a round that changes neither") [RAN, read]. This lane changes a product line, so the rule applies: one new red row.

**FORBIDDEN:** every other path, and every other line of `lib.rs`. Named because they are near: `intake.rs`, `deputy_intake.rs`, `proposal.rs`, `deputy.rs` and every other file under `crates/coagent-roster/src/`; `crates/coagent-roster/tests/rn_removed_keys.rs` and every other existing test file and helper module (`common/`, `deputy_common/`, `prop_common/`); every other crate; every `Cargo.toml`, `Cargo.lock`; `scripts/red-controls-core.sh`, `scripts/check.sh`; `apps/**`.
**PROTECTED** (sha256 equal at head and at `<B>`, by program, Step 0.4 and F1): the 30 paths of `2026-12-11_coagent_ROSTER-NOTES_brief.md:112-141` (30 parsed [RAN]; at `8424e22b…` 30 of 30 equal that list's values; at main `7034b233…` 29 of 30, `Cargo.lock` `5b32e2be…` differs [RAN]; so the base VALUES are read at `<B>` by you, not taken from that list), plus `crates/coagent-roster/tests/rn_removed_keys.rs` (`6b005b4c2840e8301165d027350b19057a6891098196a3a4f0a863d1d3be6eb9`, 30 688 bytes, 809 lines at `8424e22b…` [RAN]; RE-MADE AT ISSUE), plus the first 218 lines of `crates/coagent-roster/tests/api_stability.rs` (`c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05` at `8424e22b…` and at `7034b233…` [RAN]). None of the 30 is an owned path [RAN, compared].
**No public item moved** (the roster lane's RULING 10, brief `:243`: no `pub` and no `pub(crate)` line added or removed in `src`): in `pub.log`, `git -C '<wt>' diff <B> HEAD -- crates/coagent-roster/src > '<rks>/logs/src.diff'`, then `/usr/bin/grep -E '^[-+]' '<rks>/logs/src.diff' | /usr/bin/grep -v -E '^(\+\+\+|---) ' | /usr/bin/grep -c -E '\bpub\b'` prints 0 (a 0 count exits 1: record the printed number, not the exit). Control in the same log: a scratch file `<rks>/helpers/pubctl.txt` holding the two lines `+pub fn x() {}` and `+    pub(crate) fn y()` through the same pipeline prints 2 [RAN by the second reader on such a file: 2; the draft's one-grep form printed 1, missing the line that begins `+pub`]. No `unsafe`. No new dependency.

## 4. The work, step by step
Each step in its own log (section 7, Logs). Each cargo command in the start form (section 7, Cargo). Each result is graded by the table of Step 8: one row, one action. Anything not on this list: `STOP Q<n>`.

### Step 0. Base and machine (no edit before every figure is in STATUS)
1. In `base.log`: `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/roster-keyswap` prints `<B>	refs/heads/main` and no `roster-keyswap` line; `ls '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/worktrees'` does not list `roster-keyswap`.
2. `git -C '<repo>' worktree add --no-track -b roster-keyswap '<wt>' <B>` (READ, NOT RUN); `git -C '<wt>' rev-parse HEAD` prints `<B>`; `git -C '<wt>' rev-parse --abbrev-ref roster-keyswap@{upstream}` FAILS (quote its error). Never the local branch `main`.
3. **The base holds ROSTER-NOTES and the anchors are where the brief says (R3).** In `anchors.log`, each by `git show <B>:<path>` into a helper that counts the exact text (Python `str.count`), printing the count and the line numbers:
   - `git -C '<wt>' ls-tree <B> crates/coagent-roster/tests/rn_removed_keys.rs` prints `100644 blob c49a4417243e962cadc6bdafb95799918d3734ae	crates/coagent-roster/tests/rn_removed_keys.rs` ([RAN] at `8424e22b…`; RE-MADE AT ISSUE). Control: the same at `7034b233cfd781eec5802c97550e67fd95d0bacb` prints nothing [RAN].
   - in `rn_removed_keys.rs`: lines beginning `fn rn_` followed by one of `h i j k` and `_`: 4; control, any letter: 11 [RAN].
   - in `lib.rs`: `.any(|(n, s)| s == sign_pub || n == noise_static)` 1; `fn removed_key_seen(` 1; `valid.removed_keys.insert(*k, (m.noise_static, m.sign_pub));` 1 [RAN: lines 520, 517, 1009]. `git -C '<wt>' grep -n -F 'removed_key_seen(' <B> -- crates/coagent-roster/src` prints 4 lines: `lib.rs` once, `intake.rs`, `deputy_intake.rs`, `proposal.rs` once each [RAN].
   - in `build.rs`: `"evidence_per_session",` 1, the next line `];`. In `scripts/red-controls-roster.sh`: lines beginning `  "evidence_per_session|rn_evidence|` 1, the next line `)`; `ROWS` entries and `EQUIV` entries counted as in section 3 (122 and 4 at `8424e22b…` [RAN]; RE-MADE AT ISSUE).
   - in `docs/ROSTER.md`: `then neither key belonged to an entry this device's chain SAW removed` 1 (line 178 at `8424e22b…`), `removed device's signing key or Noise key under a new key id` 1 (line 306), `in either key's place` 0 [RAN; at main `7034b233…` the first two print 0, control `| 7 | candidate not a member` 1: the sentences arrive with ROSTER-NOTES].
   - in `BACKLOG.md`: the count of `a removed device's signing key offered as a Noise key is accepted at the three deciders` (0 at `8424e22b…` [RAN]; at `<B>` it is 1 if the landing appended the verdict's entry `:189-197`, else 0): write it in STATUS; Step 6 uses it.
4. `protected_base.txt`: the sha256 of each of the 30 listed paths and of `rn_removed_keys.rs` at `<B>` by a helper (`git show <B>:<path>` piped to `hashlib`), and `api_stability.rs`'s first 218 lines. These base values are what F1 compares; also print how many of the 30 equal the roster brief's listed value (information).
5. Section 7, Where: make `<rks>`; `rustc -V` in the start form prints `rustc 1.100.0 (0ef1bc386 2026-11-09)` (COPIED from the verdict `:18`). `env | /usr/bin/grep -c COAGENT_RED` prints 0 (positive control in the same log: `env | /usr/bin/grep -c PATH` at least 1).

### Step 1. Tests first (commit `T`)
Write `crates/coagent-roster/tests/rk_key_swap.rs` (section 5). Then, each in its log and in the start form: `t_fmt.log`: `cargo fmt --manifest-path '<wt>/Cargo.toml' -p coagent-roster` (no `--all` without `--check`); `t_clippy.log`: `cargo clippy --manifest-path '<wt>/Cargo.toml' -p coagent-roster --all-targets --locked -- -D warnings`, target `<rks>/tg`. The porcelain in both is exactly `?? crates/coagent-roster/tests/rk_key_swap.rs`. Commit (READ, NOT RUN): `git -C '<wt>' add crates/coagent-roster/tests/rk_key_swap.rs` then
`git -C '<wt>' commit -m "roster tests: a removed device key offered in the other key place, at the starter intake, the deputy intake and propose; the record on the check fixtures; the re-invited device"`
(double quotes, no apostrophe, no `$`, no backquote in the message).
Then, heavy, at `T` (the base product), `t_run.log`: `cargo test --manifest-path '<wt>/Cargo.toml' --locked -p coagent-roster --test rk_key_swap -- --test-threads=1`, target `<rks>/tg`. **Expected at `T` [DR]** (the table of RULED E, section 5 (d)): `rk_a` FAILED at its last assertion, its list holding exactly the 9 labels (a1) x 2 devices x 3 deciders and (a2) x 3 deciders; `rk_b` FAILED at its last assertion, its list holding exactly the (a1) labels, 103 of them, and no same-kind label; `rk_c` FAILED at its last assertion, its list holding exactly the 3 (c1) labels. Every assertion before each last one passes (the (a0) `BadCandidate`, (c2) `CandidateIsMember`, (c3), the fresh controls). Quote each `panicked at` with its message and the `test result:` line. This red is mutant MK-0 (the base code).

### Step 2. The fix (commit `F`)
1. `removed_key_seen` becomes, in substance [DR] (rustfmt decides the layout):
   ```
   /// Whether `sign_pub` or `noise_static` equals either recorded key (Noise or signing) of an entry
   /// this device's chain saw removed (the record above), so a removed device's key is found in
   /// either key's place. A chain that began after a removal does not hold that removal's keys.
   fn removed_key_seen(&self, sign_pub: &PublicKey32, noise_static: &PublicKey32) -> bool {
       // RED CONTROL `removed_keys_same_kind_only`: the broken variant compares each offered key
       // with the recorded key of its own kind.
       let cross = !cfg!(coagent_red_roster = "removed_keys_same_kind_only");
       self.removed_keys.values().any(|(n, s)| {
           s == sign_pub || n == noise_static || (cross && (s == noise_static || n == sign_pub))
       })
   }
   ```
   No other line of `lib.rs` changes.
2. `build.rs`: after `"evidence_per_session",` append the two lines `    // ROSTER-KEYSWAP (a removed device's key in the other key's place)` and `    "removed_keys_same_kind_only",`.
3. `scripts/red-controls-roster.sh`: after the `evidence_per_session` row, the comment line of section 3 and
   `  "removed_keys_same_kind_only|rk_key_swap|rk_a_a_removed_devices_key_is_refused_in_the_other_keys_place_at_the_three_deciders|a removed device's key came back in the other key's place|RK (a)"`
   (the text column is the first words of `rk_a`'s last assertion message, section 5).
4. `docs/ROSTER.md` (RULED D), each by text, each old text counted 1 before and the new text 1 after, by a helper in `doc.log`:
   - `then neither key belonged to an entry this device's chain SAW removed` becomes `then neither key, in either key's place, belonged to an entry this device's chain SAW removed` (the check-7 row of the starter's intake table; line 178 at `8424e22b…`).
   - `removed device's signing key or Noise key under a new key id` becomes `removed device's signing key or Noise key, in either key's place, under a new key id` (I-6; line 306 at `8424e22b…`).
   The test that holds both sentences as they then read: `rk_a` ((a1) and (a2) refused `CandidateRemoved` at the three deciders; (a0) refused `BadCandidate`). If an old text counts other than 1 at `<B>`: `STOP Q2`.
5. In the start form: `f_fmt.log` (`cargo fmt … -p coagent-roster`), `f_clippy.log` (clippy as Step 1, FRESH target `<rks>/tf`); porcelain exactly ` M` for the four files of this step. Commit (READ, NOT RUN): `git -C '<wt>' add crates/coagent-roster/src/lib.rs crates/coagent-roster/build.rs scripts/red-controls-roster.sh docs/ROSTER.md` then
   `git -C '<wt>' commit -m "roster: the record of removed keys is read across kinds; a removed device key is refused in either key place at the starter intake, the deputy intake and propose"`.
6. Heavy, at `F`, `f_run.log`: the test command of Step 1 (target `<rks>/tf`): `rk_a`, `rk_b`, `rk_c` ok.

### Step 3. Mutants (each in its own copy of `F`, its own empty target, the test target `rk_key_swap` only)
Edit mutants: `mkdir '<rks>/mut/<m>'`, then `git -C '<wt>' archive <F> | tar -x -C '<rks>/mut/<m>'` (READ, NOT RUN; the command printed in the log as text, with `git -C '<wt>' rev-parse <F>`), one edit applied BY TEXT by a helper in `<rks>/helpers` (the old text copied from `git show <F>:crates/coagent-roster/src/lib.rs`, counted exactly 1 before, the new text 1 after), then the start form with `--locked -p coagent-roster --test rk_key_swap -- --test-threads=1`, `--manifest-path '<rks>/mut/<m>/Cargo.toml'`, target `<rks>/mut/<m>-t`. The six diffs of the check (`/Volumes/Laptop-DEV/FRIDAY/0_Brain/reference/2026-11-16_claude-to-claude/m1_review/gate_roster_notes_3_tests/M/edit_<x>.diff`, read only, copy nothing else of the check's files) give the old and new text of A-I to O-3 by their `-`/`+` lines (their line numbers are `8424e22b…`'s: by text only).
Variable mutants (MK-4 to MK-6): no copy; in `<wt>` at `F`, `COAGENT_RED_ROSTER=<name>` in the start form, the same test command, own empty target `<rks>/mut/<m>-t`.
| mutant | edit | must fail, at its last assertion | labels that must be in its list |
|---|---|---|---|
| MK-1 | in `(s == noise_static \|\| n == sign_pub)` keep `s == noise_static` only (the signing-as-Noise half fix) | `rk_a` | (a2) at the three |
| MK-2 | keep `n == sign_pub` only (the other half) | `rk_a`, `rk_b`, `rk_c` | `rk_a`: (a1) x 2 devices x 3; `rk_b`: (a1) on every fixture; `rk_c`: (c1) x 3 |
| MK-3 | the two added terms read the FIRST entry of the record only (a second `.values().take(1).any(...)` for them) | `rk_a` | (a1) for `removed second` at the three (v4's key id is above v3's, so v4's entry is never first) |
| MK-L | the two added terms read the LAST entry only (`.values().rev().take(1)`) | `rk_a` | (a1) for `removed first` at the three (v3's entry is never last) |
| MK-4 | `COAGENT_RED_ROSTER=intake_removed_by_id_only` (one decider unfixed) | `rk_a` | (a1) x 2 and (a2), at the starter's intake only |
| MK-5 | `COAGENT_RED_ROSTER=deputy_intake_removed_by_id_only` | `rk_a` | the same three, at the deputy's intake only |
| MK-6 | `COAGENT_RED_ROSTER=propose_removed_by_id_only` | `rk_a` | the same three, at `propose` only |
| MK-G | the record takes guests only: `.find(\|m\| &m.key_id == k)` becomes `.find(\|m\| &m.key_id == k && m.role == Role::Guest)` | `rk_b` | f02, f11 and f13 (their removed observers: same-kind and (a1)) |
| A-I | `edit_a1.diff` | `rk_b` | f01, f11 |
| A-J | `edit_a2.diff` | `rk_b` | f02, f13 |
| A-K | `edit_a3.diff` | `rk_b` | f03, f11 |
| O-1 | `edit_o1.diff` | `rk_b` | f04, f11 |
| O-2 | `edit_o2.diff` | `rk_b` | f05 |
| O-3 | `edit_o3.diff` | `rk_b` | f03, f06, f11 |
Red = `exit=101`, the named test(s) under `failures:`, each panic line holding the labels named. Other labels or other tests red as well: written as they are (the table's labels are a floor). Fixture rows of A-I to O-3 COPIED from the verdict `:60-65` plus f13 [DR] (the probe's counts there were same-kind only; with (a1) asked, each device that comes back adds its (a1) labels).

### Step 4. Suites at `F` (heavy, RULED B)
- `s_fmt.log`: `cargo fmt --manifest-path '<wt>/Cargo.toml' --all --check` (not heavy).
- `s_clippy.log`: `cargo clippy --manifest-path '<wt>/Cargo.toml' -p coagent-roster -p coagent-proto --all-targets --locked -- -D warnings`, into a FRESH empty target `<rks>/tc` (the verdict's Note 8, `:185`: a closing clippy that compiles nothing is LOOSE). The log holds `Checking coagent-roster` with a path under `<wt>`; without it the run is VOID.
- `s_test.log`: `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-roster -p coagent-proto -p coagent-crypto --locked`, target `<rks>/ts`: every `test result:` line, sums by program per crate.
- `s_dep.log`: `cargo test --manifest-path '<wt>/Cargo.toml' -p coagent-audit -p coagent-audit-host -p coagent-daemon --locked`, target `<rks>/td` (the crates whose `Cargo.toml` names `coagent-roster` at `8424e22b…`: `coagent-audit`, `coagent-audit-host`, `coagent-daemon` [RAN, `git grep`]; the daemon's suite took 1 860 s in the check, verdict `:149`, COPIED). `scripts/check.sh` is NOT run (RULED B: Friday's merge check runs it); F1 says so.
- `s_list.log`: `-- --list` for `-p coagent-roster` at `<B>` (in an archive copy of `<B>` under `<rks>/mut/base`, target `<rks>/mut/base-t`) and at `F` (target `<rks>/ts`); set difference by program: `F` minus `<B>` = exactly the three `rk_` tests; `<B>` minus `F` empty; the roster count at `F` = `<B>`'s + 3 = `s_test.log`'s roster sum.

### Step 5. Red script WHOLE, once (heavy)
The heavy counter (`/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh`, its `PATTERN` [RAN, read]) counts a command line that BEGINS `bash scripts/red-controls-…`, and the roster lane's brief `:147` says to start it as `bash scripts/…` from the worktree root. The script itself `cd`s to its tree (`scripts/red-controls-roster.sh:10` [RAN]). So the form is (READ, NOT RUN), in `red.log`:
`COAGENT_TOOLS='<rks>/tools' CARGO_TARGET_DIR='<rks>/tr' RUSTUP_TOOLCHAIN=1.100.0 bash -c "cd '<wt>' && bash scripts/red-controls-roster.sh"`
(the `cd` lives in the child shell; your own shell does not move). While it runs, `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh --list` names it (quote that line once; it is how other seats see your run).
Expected [DR]: `rows: 123`, 123 `RED` (the base's 122, RE-MADE AT ISSUE, plus `removed_keys_same_kind_only`), the new row's panic line quoted; `equivalence rows: 4`, each `GREEN`, their `property:` lines word for word as the verdict `:88` quotes them (COPIED); `RED: release build refused`; `RED: unknown name refused`; `GREEN: <n> tests ok` with `<n>` equal to Step 4's roster sum; last line `ROSTER RED CONTROLS OK…`; `exit=0`. Then, by hand, `red_row.log`: the new row alone (`COAGENT_RED_ROSTER=removed_keys_same_kind_only` in the start form, `--test rk_key_swap -- --exact rk_a_a_removed_devices_key_is_refused_in_the_other_keys_place_at_the_three_deciders`, own empty target `<rks>/trr`): `exit=101`, `RED CONTROL BUILD (roster)` in the log, the row's text in the panic line.

### Step 6. BACKLOG (append only, commit `K`), after Step 3 is graded
At the end of `BACKLOG.md`, by the Edit tool, in the file's own entry form (`- [x] … — RESOLVED <date> (lane <NAME>): …` as at `8424e22b…` `:233` [RAN], with `  - Where:`, `  - Symptom:`, `  - Why deferred:`, `  - Discovered:`; 103 `[x]` and 400 `[ ]` entries at `8424e22b…` [RAN]), `<date>` from `date +%F`:
```
- [x] coagent-roster: a removed device's signing key offered as a Noise key was accepted at the three deciders — RESOLVED <date> (lane ROSTER-KEYSWAP): each offered key is now compared with both recorded keys of each removed entry
  - Where: crates/coagent-roster/src/lib.rs (ValidRoster::removed_key_seen), called by the starter's intake, the deputy's intake and propose; tests crates/coagent-roster/tests/rk_key_swap.rs (rk_a, rk_b, rk_c)
  - Symptom: before this lane each offered key was compared with the removed keys of its own kind, so a removed device's signing key offered as a Noise key, bound by another signing key, was accepted at the three deciders (the third independent check of lane ROSTER-NOTES, finding 1). Now it is refused CandidateRemoved. A removed device's Noise key offered as a signing key is refused BadCandidate by the binding check before the record is read, as before; a removed entry whose Noise key is the bytes of another identity's signing key is refused CandidateRemoved when that signing key is offered (rk_a)<RESOLVES>
  - Why deferred: not deferred; fixed by lane ROSTER-KEYSWAP under the coordinator's ruling
  - Discovered: 2026-12-12, the third independent check of lane ROSTER-NOTES
- [ ] coagent-roster: still open after lane ROSTER-KEYSWAP: a current member's signing key offered as a Noise key
  - Where: crates/coagent-roster/src/intake.rs and deputy_intake.rs (the member-key tests), proposal.rs (propose), lib.rs (the validator's DuplicateDeviceKey rule)
  - Symptom: a candidate whose Noise key is a current member's signing key, bound by another signing key, is not refused by the member-key tests or by the validator, which compare keys of the same kind. A device removed and invited back under its old keys is the exception: its signing key offered as a Noise key is refused CandidateRemoved through the record (rk_c). Whether a key accepted in the other place could be used to connect was not established
  - Why deferred: the coordinator's ruling: out of scope of lane ROSTER-KEYSWAP
  - Discovered: 2026-12-12, the third independent check of lane ROSTER-NOTES (listed there as not checked)
```
`<RESOLVES>`: if Step 0.3's BACKLOG count was 1, it is `. This resolves the open entry above that begins "- [ ] coagent-roster: a removed device's signing key offered as a Noise key is accepted at the three deciders"`; if it was 0, it is empty. (The words carry no "never", "every", "only", "always", "nothing" [RAN on this block: 0, control `removed` present].) Proof by program in `backlog.log` (Python `bytes.startswith`): `<B>`'s file is a byte prefix of the head's, and the added bytes are these two entries alone; control: `<B>`'s file with its first byte changed is not a prefix. Commit (READ, NOT RUN): `git -C '<wt>' add BACKLOG.md` then `git -C '<wt>' commit -m "BACKLOG: lane ROSTER-KEYSWAP, a removed device key in the other key place; a current member key in the other place still open"`.

### Step 7. F1, push, READY
F1, each in its log:
- `scope.log`: `git -C '<wt>' diff --name-only <B> HEAD` into a file; a helper compares it with the six owned paths of section 3 and prints PASS only when the two sets are equal. Controls, same helper, same log: the list plus a planted `crates/coagent-roster/src/intake.rs` prints FAIL; the list without `BACKLOG.md` prints FAIL. Also `git -C '<wt>' diff --name-only <B> <T>` is exactly the test file, `<T> <F>` exactly the four files of Step 2, `<F> <K>` exactly `BACKLOG.md`.
- `protected.log`: the 31 sha256 and `api_stability`'s first 218 lines equal Step 0.4's.
- `hunks.log`: `git -C '<wt>' diff -U0 <B> HEAD -- crates/coagent-roster/src/lib.rs`; a helper reads each hunk's OLD range and passes only if each lies inside the doc-plus-function range of `removed_key_seen` at `<B>` (found by text: from the first `///` line above `fn removed_key_seen(` to its closing `    }`; `:515-521` at `8424e22b…` [RAN]). Control: a planted hunk header `@@ -1009,1 +1009,1 @@` fed to the same helper prints FAIL.
- `pub.log` with its control (section 3); `backlog.log` (Step 6); the names scan (section 7); the list of every step's outcome PASS, or NOT RUN with its reason (`scripts/check.sh`: NOT RUN, RULED B).
Then `git -C '<wt>' push origin roster-keyswap` (no `-u`, not main, no force; READ, NOT RUN), read back in `remote.log` by `git -C '<wt>' ls-remote origin refs/heads/roster-keyswap refs/heads/main`: `roster-keyswap` = your head, `main` printed and written in STATUS (if `main` is not `<B>` any more, say so; merge nothing, fetch nothing). Last lines of STATUS: the head's full SHA alone, then `READY FOR QA ROSTER-KEYSWAP`.

### Step 8. Outcomes (one row per result, one action; the cause on the line above each STOP line)
| step | result | you |
|---|---|---|
| any heavy run | the counter prints 3 or more, an error or no number | wait, read again every few minutes; write the wait in STATUS |
| any heavy run | a 1-minute load at 8.00 or above in either read | wait 5 minutes, write it in STATUS, read again |
| any heavy run | a disk below its floor | `STOP Q-DISK: <disk> <n> GiB, below <floor>`; run nothing |
| any run | its log VOID (section 7, Logs) the first time | run it once more |
| any run | VOID the second time | that step's STOP |
| 0 | every figure as named | go on to Step 1 |
| 0 | main not `<B>`; the branch or worktree exists; an anchor count other than named; `rustc -V` other | `STOP Q1`; cut nothing more |
| 1 | fmt or clippy reports on a line of your test file | fix it, run that log again |
| 1 | at `T` exactly the labels of Step 1 (9, 103, 3), every earlier assertion passing | Step 2 |
| 1 | at `T` a test green, or a label not named, or a named label missing, or an earlier assertion failing | `STOP Q2` with the log |
| 1 | a fixture does not build or apply (a `.unwrap()` panic in a chain or session start, an `Err` from `RosterChain::apply` or `apply_roster`), the crafted (a2) and f12 included | `STOP Q2`: name the version, the call and the error; invent no helper, no public item, no product change |
| 1 | a compile error in your test file | fix it, run again; the same error a second time: `STOP Q2` |
| 2 | an anchor of 2.4 not counted 1 | `STOP Q2` |
| 2 | fmt or clippy reports on a line you wrote | fix it, run again |
| 2 | fmt or clippy reports on a line you did not write | `STOP Q2` |
| 2 | at `F` the three `rk_` tests ok | Step 3 |
| 2 | at `F` any `rk_` test red | `STOP Q2` |
| 3 | an old text not counted 1, or a new text not 1 after | `STOP Q3` |
| 3 | a mutant that does not compile | `STOP Q3` |
| 3 | each mutant red with its named labels | Step 4 |
| 3 | a mutant green, or red without a named label | `STOP Q4` with its log |
| 4 | fmt clean; clippy exit 0 and not VOID; every `test result:` line with 0 failed; the names as named | Step 5 |
| 4 | any failed test, a clippy finding, or a names difference other than named | `STOP Q5` |
| 5 | as Step 5 expects, and the hand row red | Step 6 |
| 5 | a row `NOT-RED`, an `EQUIV` `NOT-GREEN`, a refusal missing, a count other, the green run failed, or the hand row not red | `STOP Q5` |
| 6 | the prefix proof PASS and its control FAIL | Step 7 |
| 6 | otherwise | `STOP Q6` |
| 7 | every F1 proof PASS with its control FAIL, the names scan 0 with its control 1, push accepted, read-back = head | the last two lines |
| 7 | any proof FAIL or any control PASS, the names scan above 0, a push refused, a read-back other | `STOP Q6`; no force |

## 5. Tests (`crates/coagent-roster/tests/rk_key_swap.rs`)
Shape as the probe's `ask` / `table` (`qa_rn3_probe.rs:44-81`): a helper asks one offer (a `DeviceKeys`, put in a `ProposalBody` with `Candidate::new(&keys)` and signed by the proposer, as `qa_rn3_probe.rs:29-40`) at the three deciders, each with a fresh intake: the starter's intake on the starter's chain from version 1 over every version but the last; the deputy's intake on v1's session chain over all versions (`session_at`, `deputy_common/mod.rs:160-178`; the last version grants v1 seats 6 and 7); `propose` by v2 on v2's chain over every version but the last. Identities by `ids(n)` (sorted by key id, `common/mod.rs:9-15` [RAN]), sessions by `session(n)` with a number no other file of the crate uses (check by `git grep` at `<B>`). Each answer printed (`eprintln!`), with its label: decider, fixture, device, offer. Each test's LAST assertion is `back.is_empty()` over the labels whose answer was not the one named, its message beginning with the words named below; the fresh control (a twin of two identities no version lists) is asserted `Ok` at the three before it.

**(a) `rk_a_a_removed_devices_key_is_refused_in_the_other_keys_place_at_the_three_deciders`.** Last message begins `a removed device's key came back in the other key's place`.
Fixture: `v = ids(16)`; r1 genesis (limit 8, `genesis_at`); r2 adds v1, v2, v3, v4 as guests in slots 1-4 and the crafted entry D in slot 5; r3 removes v3 and D; r4 removes v4 (a device removed SECOND, in a later version); r5 grants v1 seats 6, 7. Stranger `x = v[15]`; `y = v[14]` (D's target); `z = v[13]` (a fresh Noise key); fresh control `twin(&v[12], &v[11])`.
- **The crafted entry D (RULED A; buildable from public items [RAN, read]):** `kd_keys = DeviceKeys { noise_static: y.public_keys().sign_pub, sign_pub: v[5].public_keys().sign_pub, binding_sig: v[5].sign(SignDomain::Binding, y.public_keys().sign_pub.as_bytes()) }` (`DeviceKeys` fields public, `coagent-proto/src/handshake.rs:97-104`; `DeviceIdentity::sign` and `SignDomain::Binding` public, `identity.rs:29-31`, `:156`); `kd = coagent_crypto::identity::key_id(&kd_keys.sign_pub, &kd_keys.noise_static)` (`identity.rs:69`); the entry `Member::new(&kd_keys, kd, Role::Guest, 5, b.version, "2026-11-17T01:00:00Z")` (`lib.rs:150-157`) pushed into `b.members`. It is removed BY HAND, by its own key id: `b.members.retain(|m| m.key_id != kd); b.removed.push(Removed { key_id: kd, at_version: b.version });`. NOT `remove(b, &v[5])`: that pushes `v[5]`'s own key id, never a member, and the chain refuses it `BadRemoval` (`check_transition`, `lib.rs:1048-1055` [RAN]). [DR] the validator takes D: `verify_device` checks D's binding (passes) and refuses a small-order Noise key (an Ed25519 encoding is one with negligible chance), and `DuplicateDeviceKey` compares within each kind (`lib.rs:714-720`). If r2 or r3 does not apply at any of the three chains: `STOP Q2` (Step 8), no invented helper.
- (a1) per removed device g in [v3 `removed first`, v4 `removed second`]: `DeviceKeys { noise_static: g.sign_pub, sign_pub: x.sign_pub, binding_sig: x.sign(Binding, g.sign_pub) }` (as `qa_rn3_probe.rs:276-280`). Named answer: `CandidateRemoved` at the three (in the list when not).
- (a0) per removed device g: `DeviceKeys { noise_static: x.noise_static, sign_pub: g.noise_static, binding_sig: junk_sig() }` (as `:282-286`). Asserted `BadCandidate` EXACTLY at the three (`IntakeError::BadCandidate`, `DeputyIntakeError::BadCandidate`, `ProposalError::BadCandidate`), each by its own `assert_eq!` before the last assertion (RULED A). Its comment says: the binding check (check 6) decides it before the record is read: the starter's intake `verify_device` at `intake.rs:451-452` before the record test at `:488`; the deputy's intake `:272-273` before `:305`; `propose` `proposal.rs:339` before `:357` (numbers at `8424e22b…`; write the numbers you find at `<B>` by the same texts).
- (a2) `crafted`: `twin(&y, &z).public_keys()` (y's signing key = D's recorded Noise key, bound by y; z's Noise key). It passes check 6 and reaches the record. Named answer: `CandidateRemoved` exactly at the three (RULED A). Today `Ok` at the three [DR]: no same-kind term matches, `lib.rs:520`.
- Variants beyond the finding's example: position (v3's entry is never last in the record and v4's never first, since `ids` sorts by key id; D's place among them is random and nothing depends on it); kind ((a2), a Noise key read in the signing key's place); version (two removal versions). Kills: MK-0, MK-1, MK-2, MK-3, MK-L, MK-4, MK-5, MK-6 (Step 3); the new red row.

**(b) `rk_b_the_record_holds_on_the_checks_fixtures_same_kind_and_signing_as_noise_at_the_three_deciders`** (the verdict's Notes 2 to 7 `:179-184`, as ONE table test `:187`; RULED E). Last message begins `the record lost a removed device on a fixture of the check`. One table row per fixture, built device for device as `qa_rn3_probe.rs:104-243` builds p01-p11 (each in its own session number), and two more. For each removed device of a row, three offers at each decider: its signing twin (`twin(g, spare)`), its Noise twin (`twin(spare, g)`) and (a1) (its signing key as the Noise key, bound by `spare`'s signing key); named answer `CandidateRemoved`. Fresh control per row.
| row | probe | fixture | mutants it kills (verdict `:60-65`, COPIED; f13 and MK-G [DR]) |
|---|---|---|---|
| f01 | p01 | a quiet version (an addition) between two removals | A-I |
| f02 | p02 | a guest removed, then an observer | A-J, MK-G |
| f03 | p03 | four removed in one version, not in key-id order | A-K, O-3 |
| f04 | p04 | one removed, then two in one version | O-1 |
| f05 | p05 | a removal beside an addition | O-2 |
| f06 | p06 | four versions removing one each | O-3 |
| f07 | p07 | a removal beside a role change | none of the six (verdict `:66`) |
| f08 | p08 | two removals beside a limit change | none of the six |
| f09 | p09 | the removed grant holder | none of the six |
| f10 | p10 | removed, re-invited, removed again | none of the six |
| f11 | p11 | five removed, five added, five more removed | A-I, A-K, O-1, O-3, MK-G |
| f12 | - | 4 guests; r3 removes v3; r4 removes v4 AND grants v1 seats 6, 7 | v4 is asked at the deputy's intake ONLY (the starter's and `propose`'s chains stop before the last version, so they never saw v4 removed); v3 at the three |
| f13 | - | 4 guests; r3 removes v3; r4 makes v4 an observer; r5 removes v4; r6 grants | A-J, MK-G (an observer removed when the record is not empty) |
Devices asked: f01-f11 31 (2, 2, 4, 3, 1, 4, 1, 2, 1, 1, 10, from the probe's `gone` lists [RAN, read]); f12 v3 at three and v4 at one; f13 2.

**(c) `rk_c_a_reinvited_devices_signing_key_as_a_noise_key_is_refused_and_its_own_keys_stay_a_member`** (RULED C). Last message begins `a re-invited device's signing key came back in the Noise key's place`. Fixture: 4 guests v1-v4; r3 removes v3; r4 re-invites v3 directly under the same keys (`add(b, &v[3], Role::Guest, 5)`, `added_in` 4, as p10); r5 grants v1 seats 6, 7. Offers at the three deciders:
- (c1) v3's signing key as the Noise key, bound by `x`'s signing key: named `CandidateRemoved` (in the last list when not). Walk [code read; effects DR]: the starter's intake passes check 6, `CandidateIsMember` (`intake.rs:458`, the twin's key id is new), the removed-id test (`:461`), the member-key tests (`:467-483`, same kind: no member's signing key is `x`'s, no member's Noise key is v3's signing key), then the record (`:488`): today false, after the fix `s == noise_static` true. Deputy: `:278`, `:281`, `:284`, `:287`, the key-in-use test `:291-298` (same kind), then `:305`. `propose`: `:340`, `:343-353`, then `:357` (it has no member-key test). So: accepted today at the three, `CandidateRemoved` after.
- (c2) v3's own keys: `CandidateIsMember` EXACTLY at the three (`intake.rs:458`, `deputy_intake.rs:278`, `proposal.rs:340`), today and after the fix: the device's own two keys in their own places stay what they were.
- (c3) a member never removed, v4: its signing key as the Noise key, bound by `x`: asserted NOT `CandidateRemoved` at the three (the record holds no key of v4); its answer printed. By reading it is `Ok` today and after the fix (Q-1, section 9).
- the fresh control `Ok` at the three: a new device whose keys equal nobody's stays accepted.
The Noise-key-as-signing-key twin of v3 is not asked here: it is refused `BadCandidate` at check 6 for any honest device, as (a0) holds.

**(d) The table of RULED E: what comes back at `T` and at `F` [DR from the code lines above; f01-f11 same-kind COPIED from the verdict `:59`, `N3` 0 of 186]**
| test | offers | at `T` (base code) | at `F` |
|---|---|---|---|
| `rk_a` | (a0) x 2 devices x 3 | `BadCandidate` (assertion passes) | `BadCandidate` |
| `rk_a` | (a1) x 2 x 3 | accepted: 6 labels | `CandidateRemoved` |
| `rk_a` | (a2) x 3 | accepted: 3 labels | `CandidateRemoved` |
| `rk_b` | signing twin and Noise twin, each device, each decider | `CandidateRemoved`: no label | `CandidateRemoved` |
| `rk_b` | (a1), each device, each decider it is asked at | accepted: 103 labels (31 x 3 + f12 4 + f13 6) | `CandidateRemoved` |
| `rk_c` | (c1) x 3 | accepted: 3 labels | `CandidateRemoved` |
| `rk_c` | (c2) x 3 | `CandidateIsMember` | `CandidateIsMember` |
| `rk_c` | (c3) x 3 | not `CandidateRemoved` | not `CandidateRemoved` |
| all | fresh control x 3 each | `Ok` | `Ok` |

## 6. What the fix changes, decider by decider and offer by offer [code READ at `8424e22b…`; effects DR]
| decider | offer | decides today (line) | today | after the fix |
|---|---|---|---|---|
| starter's intake | signing as signing (removed S, fresh Noise) | `intake.rs:488`, term `s == sign_pub` (`lib.rs:520`) | `CandidateRemoved` | unchanged |
| starter's intake | Noise as Noise | `:488`, term `n == noise_static` | `CandidateRemoved` | unchanged |
| starter's intake | signing as Noise | passes check 6 (`:451-455`), `:458`, `:461`, the member tests (`:467-483`, same kind), the record (`:488`, same kind) | `Ok(ProposalId)` (p13) | `CandidateRemoved` (`:491`) by `s == noise_static` |
| starter's intake | Noise as signing, honest | check 6, `verify_device` (`:451-452`) | `BadCandidate` | unchanged (the record is not reached) |
| starter's intake | Noise as signing, crafted (a2) | passes check 6 and the member tests; `:488` | `Ok` | `CandidateRemoved` by `n == sign_pub` |
| deputy's intake | signing as signing / Noise as Noise | `deputy_intake.rs:305` | `CandidateRemoved` | unchanged |
| deputy's intake | signing as Noise | passes `:272-276`, `:278-289`, key-in-use `:291-301` (same kind), `:305` | `Ok(ProposalId)` (p13) | `CandidateRemoved` (`:308`) |
| deputy's intake | Noise as signing, honest / crafted | `:272-273` / `:305` | `BadCandidate` / `Ok` | unchanged / `CandidateRemoved` |
| `propose` | signing as signing / Noise as Noise | `proposal.rs:357` | `CandidateRemoved` | unchanged |
| `propose` | signing as Noise | passes `:339`, `:340`, the key-id test `:343-353`, `:357` | `Ok(SignedProposal)` (p13 `"SIGNED"`) | `CandidateRemoved` (`:360`) |
| `propose` | Noise as signing, honest / crafted | `:339` / `:357` | `BadCandidate` / `Ok` | unchanged / `CandidateRemoved` |
The error for an offer the fix newly refuses is `CandidateRemoved`: each call site returns that variant and no other, and `docs/ROSTER.md:178` already lists "`CandidateRemoved` for the record" for check 7. A new variant would be a public addition, forbidden (roster lane RULING 10, `:243`).

**What stays accepted (RULED C walk) [code read; DR]:**
- A new device: its two keys are generated apart (`DeviceIdentity::generate`, `identity.rs:95-116`: an Ed25519 seed and a separate Noise key pair); equal to a recorded key of the other kind only by a collision of 32-byte keys. Held by the fresh control in each test.
- A current member offered as itself, a re-invited device included: `CandidateIsMember` decides first (`intake.rs:458`, `deputy_intake.rs:278`, `proposal.rs:340`): unchanged. Held by (c2).
- A device removed and re-invited under the same keys (in the record AND a member): its SAME-kind twins keep `CandidateSignKeyInUse` / `CandidateNoiseKeyInUse` at the starter's intake and `CandidateKeyInUse` at the deputy's (member tests before the record, `intake.rs:467-483`, `deputy_intake.rs:291-301`; `rn_f` holds it), and `CandidateRemoved` at `propose` (no member test there; the record, same kind): unchanged. Its signing key offered as a Noise key goes from accepted to `CandidateRemoved` at the three (held by (c1)); its Noise key offered as a signing key stays `BadCandidate`.
- A current member never removed, its signing key offered as a Noise key: the record holds none of its keys; accepted at check 7 today and after the fix (held as "not `CandidateRemoved`" by (c3)). Its Noise key offered as a signing key: `BadCandidate`. The validator compares within each kind (`lib.rs:714-720`). Out of scope (RULED C; the verdict's not-checked list `:218`): the second BACKLOG entry.

## 7. The seat's rules
**STOP labels** (question in STATUS, last line `STOP Q<n>: …?`; wait): Q1 base and machine; Q2 tests, fixtures and fix; Q3 a mutant edit does not apply or does not compile; Q4 a mutant survives; Q5 suites and the red script; Q6 scope, BACKLOG, names, push; Q-DISK. Each fires once per cause; the same cause after an answer: `STOP Q<n> AGAIN`. On any STOP: no push, fetch, reset, amend or force; remove nothing; wait.
- **Where.** `ls /private/tmp`, quoted; 4 hex by `/usr/bin/openssl rand -hex 2`; `<rks>` = `/private/tmp/rks<4 hex>` (20 characters. `ls /private/tmp`: 168 names, 0 beginning `rks`, control 6 beginning `r` at 19:11:17 [RAN]; in Friday's `briefs_drafts`, the 345 files of 12-11 and 12-12 other than this lane's and ROSTER-NOTES ADDENDUM-4's: 0 hits of `/rks`, `rks-`, `rks<` or `rks` plus 4 hex, control `/private/tmp/` 2 873 [RAN]; a name already there: choose another 4 hex and say so). `mkdir '<rks>'` (no `-p`), then `mkdir '<rks>/tools' '<rks>/logs' '<rks>/helpers' '<rks>/mut'`, and two links `ln -s '/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/tools/cargo' '<rks>/tools/cargo'`, the same for `rustup` (READ, NOT RUN); quote `ls -la '<rks>/tools'`. Every target under `<rks>` (the system disk), none in the repository.
- **Disk floors.** `df -g /Volumes/Laptop-DEV /private/tmp` before each heavy run: 8 GiB on `/private/tmp`, 2 GiB on `/Volumes/Laptop-DEV` (the APP-LOCK brief's floors, `2026-12-12_coagent_APP-LOCK_brief.md:138`, COPIED; they read 32 and 31 at 19:11:17 [RAN]). This lane makes about 20 targets: expect the floor to bind; Q-DISK, not a removal, is the answer.
- **Slot rule** (`2026-12-12_coagent_APP-LOCK_brief.md:139`, COPIED). Heavy = Step 1's and 2's test runs and clippy, each mutant, Step 4's clippy, test, dependants and list runs, Step 5. Before each, in a log with `date '+%F %T %Z'` before and after: `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` (an error or no number counts as FULL; start at 0, 1 or 2; it printed 1 at 19:11:17 [RAN]); the disk floors; then two `uptime` reads 20 seconds apart, both 1-minute loads below 8.00 to start (5.59 at 19:11:17 [RAN]); otherwise Step 8's wait rows. One heavy run of yours at a time.
- **Cargo (the start form).** Your own shell never `cd`s. `COAGENT_TOOLS='<rks>/tools' CARGO_TARGET_DIR='<target>' RUSTUP_TOOLCHAIN=1.100.0 bash -c ". '<tree>/scripts/env.sh' && cargo <subcommand> --manifest-path '<tree>/Cargo.toml' <arguments> -- <test arguments>"`; `--manifest-path` right after the subcommand, before any `--`. `scripts/env.sh` keeps a `CARGO_TARGET_DIR` already set and takes the toolchain from `COAGENT_TOOLS` [RAN, read]. No `COAGENT_RED*` variable set except where Steps 3 (MK-4 to MK-6) and 5 name it. Step 5's script form is the one exception to `--manifest-path` (the script runs from its tree).
- **Logs (record form; ADDENDUM-3 `:35-37`).** Each step `{ date '+%F %T %Z'; git -C '<wt>' rev-parse HEAD; git --no-optional-locks -C '<wt>' status --porcelain; echo 'porcelain-end'; <the command>; echo "exit=$?"; date '+%F %T %Z'; } > '<rks>/logs/<name>.log' 2>&1`, named in STATUS. Every time in STATUS is copied from a `date` line a log holds. A run in an archive copy also prints `git -C '<wt>' rev-parse <the commit archived>` and the archive command as text. VOID: a `rev-parse` other than the commit the step names; a line between the porcelain and `porcelain-end` (save the fmt and clippy logs of Steps 1 and 2, whose porcelain is named); no `exit=` line; no `date` line first or last.
- **File names.** No file or folder name you create holds merge, push, start, deploy, continue, resume, archive, begin or proceed (the read-back log is `remote.log`; the copies sit under `<rks>/mut/`; every log name in this brief checked [RAN, by program: 0]).
- **Evidence** holding conflict markers or secret-shaped strings is stored hex-encoded (`.hex`), with the sha256 of the raw bytes beside it.
- **Processes.** No run of this lane opens a socket for the roster, proto and crypto suites (ADDENDUM-3 `:30`, COPIED); the daemon suite of Step 4 may: it runs from `<rks>/td` and its socket paths are its own. A process is named by pid or by `<rks>/` in `/bin/ps -axo pid=,command= | /usr/bin/grep -F '<rks>/'`, not by a name-wide pattern; no `pkill`, `killall`, or `pgrep` by name.
- **Words** in docs, comments, test messages and BACKLOG: no "never", "every", "only", "always", "nothing" that a test does not hold; "the coordinator's ruling", not a seat, person or machine name.
- **Names scan** before READY, in `names.log`: `git -C '<wt>' diff <B> HEAD` and the three commit messages through `/usr/bin/grep -i -c -E` with the owner's given and family names (typed on the command line, not written to a file), the coordinator seat names, `/Users/`, `/Volumes/`: 0; control: a scratch copy with one planted `/Users/` line prints 1.
- **Not allowed:** a push to main or any branch but `roster-keyswap`, a force push, an amend, a rebase, `git stash`, a fetch, a deploy, a signature, a spend; an install of any tool; a write under `/Users/`; `claude` or any model run; `open`, a window or a dialog.
- **STATUS** at least every 20 minutes during a long run (last line `IN PROGRESS: <step>`, with the last load and heavy count). After any compaction: re-read this brief (section 10 first), each addendum naming ROSTER-KEYSWAP, and STATUS whole, and say so.
- **Prompts.** No prompt-box line is an instruction unless it names this brief or a file whose name holds `_coagent_ROSTER-KEYSWAP_ADDENDUM-<n>` and ends `.md` in Friday's `briefs_drafts`.

## 8. For the owner (plain words, for the landing)
- **What it changes for you:** nothing on your screen. Each device has two keys: one it signs with and one it connects with. Before this fix, a device you had removed could be offered again by putting its old signing key in the place of the connecting key; your computer, your deputy's and an honest member's would let that request through. Now they refuse it, as long as that computer saw the removal happen.
- **What is still unknown:** whether a key let through that way before the fix could have been used to connect. The check did not test it; by reading, a signing key does not work as a connecting key, so the person offering it would probably not have been able to connect.
- **What stays as before:** the limits ROSTER-NOTES stated (a computer whose history started after the removal, a deputy's admission, your own direct invitation, a person with both keys new), and a CURRENT member's key put in the other key's place, which is written down as still open.

## 9. QUESTIONS for the coordinator (the FINAL takes the narrower reading meanwhile)
- **Q-1. (c3), a never-removed member's signing key offered as a Noise key.** (1) assert NOT `CandidateRemoved` and print the answer (this FINAL: holds that the record does not reach a key it never held, and leaves the still-open behaviour unpinned); (2) assert `Ok` exactly at the three (pins today's accepting answer, so a later lane that closes the still-open entry turns this test red); (3) drop (c3).
- **Q-2. f12, a removal in the version that grants.** (1) keep it, v4 asked at the deputy's intake alone (this FINAL); (2) drop f12 (no other row puts a removal in the deputy's last version).

## 10. RULED BY THE COORDINATOR (Friday, 2026-12-12; written into the body)
- **A.** (a0), an honest removed device's Noise key as a signing key: `BadCandidate` exactly, its comment naming the binding check's lines before the record's. The crafted case (a2): `CandidateRemoved` exactly. Buildable from public items (section 5 (a)); if a fixture does not build or apply, `STOP Q2` with the question, no invented item.
- **B.** The lane runs the roster, proto and crypto suites, the red script whole, and the daemon's and the audit crates' suites; it does not run `scripts/check.sh` (Friday's merge check runs it).
- **C.** A current member's key in the other key's place is OUT of scope: a still-open BACKLOG entry (Step 6) and one test pinning the re-invited case ((c), section 5), with the walk and controls of section 6.
- **D.** `docs/ROSTER.md`: "in either key's place" at the two anchors of Step 2.4; held by `rk_a`.
- **E.** Test (b) asks the signing-as-Noise offer on every fixture; the red/green table is section 5 (d).

## 11. RE-MADE AT ISSUE (Friday, at `<B>`, before filling BASE)
1. `git -C '<repo>' ls-remote origin refs/heads/main refs/heads/roster-keyswap`: `main` = `<B>`; no `roster-keyswap`.
2. `git -C '<repo>' ls-tree <B> crates/coagent-roster/tests/rn_removed_keys.rs` (blob `c49a4417…` at `8424e22b…`) and its sha256 by `git show <B>:… | shasum -a 256` (`6b005b4c…`).
3. Step 0.3's anchor counts at `<B>` (lib.rs 1, 1, 1; git grep 4 lines; build.rs 1; red script row 1, `ROWS` 122, `EQUIV` 4; docs 1, 1, 0; BACKLOG finding-1 entry 0 or 1). If `ROWS` is not 122, Step 5's 123 becomes that count plus 1.
4. `git show <B>:crates/coagent-roster/tests/api_stability.rs | head -218 | shasum -a 256` (`c5d8ee6b…`).
5. `ls /private/tmp | /usr/bin/grep -c '^rks'` 0 (control `'^r'`).

## PARALLEL SEATS
(filled at issue)
