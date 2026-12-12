STATE: IN PROGRESS Sat 12 Dec 2026 19:18:09 AEDT

# ROSTER-KEYSWAP second reader findings

Inputs: the DRAFT 215 lines, 41 160 bytes (`wc -lc` 19:06:42, equal to the drafter's); drafter's notes 67 lines, 14 048 bytes. Not opened: `*ROSTER-NOTES_ADDENDUM-4_*`. FINAL: `2026-12-12_coagent_ROSTER-KEYSWAP_brief_FINAL.md`, 303 lines, 55 522 bytes at 19:18:09.
Code read at roster-notes head S = 8424e22b12a3de50cd2cb4b4cd54090385a6c95d, dumped by `git show` into my scratch folder; read verbs only in R (ls-remote, show, ls-tree, grep). Helpers: `/private/tmp/claude-501/s/689213864191/scratchpad/kr2/{dump.py,remake.py,counts.py}`.

## Figures re-made by program (outputs as printed)
- 19:06:56 `ls-remote origin refs/heads/main refs/heads/roster-notes refs/heads/roster-keyswap`: `7034b233cfd781eec5802c97550e67fd95d0bacb refs/heads/main`, `8424e22b… refs/heads/roster-notes`, no `roster-keyswap`.
- Protected list: 30 entries parsed from the roster brief :112-141 (first 112, last 141). At S 30 of 30 equal; at main 29 of 30, `Cargo.lock` `5b32e2be98b6469b02580aa8d9b074e638459e0d05a816a880a6b60eaed68869`. None of the 30 is an owned path.
- `api_stability.rs` first 218 lines sha256 `c5d8ee6b30ba17c70fc71a8f6d461b5824749ec428a64439b731730b71870b05` at S and at main.
- `rn_removed_keys.rs`: S `100644 blob c49a4417243e962cadc6bdafb95799918d3734ae`; main: empty output. sha256 `6b005b4c2840e8301165d027350b19057a6891098196a3a4f0a863d1d3be6eb9`, 30 688 bytes, 809 lines. `^fn rn_[h-k]_` 4, control `^fn rn_[a-z]_` 11.
- lib.rs at S: `.any(|(n, s)| s == sign_pub || n == noise_static)` 1 (line 520); `fn removed_key_seen(` 1 (517); doc lines 515-516; closing `    }` 521; `valid.removed_keys.insert(*k, (m.noise_static, m.sign_pub));` 1 (1009); `.find(|m| &m.key_id == k)` 1. main lib.rs `removed_key_seen(` 0.
- `git grep -n -F 'removed_key_seen(' S -- crates/coagent-roster/src`: 4 lines, deputy_intake.rs:305, intake.rs:488, lib.rs:517, proposal.rs:357.
- build.rs 238 lines: `"evidence_per_session",` 186, `];` 187. Red script 243 lines: `ROWS=(` 24, `)` 169, 122 entries; `EQUIV=(` 173, `)` 183, 4 entries; evidence row 168.
- BACKLOG at S: `[x]` 103, `[ ]` 400; line 233 resolved form; sub-heads `Where:` 470, `Symptom:` 429, `Why deferred:` 440, `Discovered:` 466, `Still open:` 0. main's BACKLOG is NOT a byte prefix of S's (other lanes on main). Finding-1 entry text at S: 0.
- tests/ at S: 37 entries, `rk*` 0, `rn*` 4.
- docs/ROSTER.md at S: `then neither key belonged to an entry this device's chain SAW removed` 1 (178); `removed device's signing key or Noise key under a new key id` 1 (306); `in either key's place` 0. At main (797 lines): the first two 0, control `| 7 | candidate not a member` 1.
- Dependants: `git grep coagent-roster -- '*Cargo.toml'` at S: coagent-audit, coagent-audit-host, coagent-daemon (cli and relay carry it only in a comment).
- Verdict anchors by program: rustc :18, N3 0 :59, A-I :60, O-3 :65, "So each survivor" :66, p13 :67, 359/0/0 :75, property :88, c49a4417 :125, 1860 s :149, finding 1 :178, Notes 2-7 :179-184, Note 8 :185, "one test" :187, BACKLOG entry :189, NOT checked :217-218. All the draft's verdict citations match.
- `P/P_p1.log:231-236`: the six p13 answers as the draft quotes them.
- Machine 19:11:17: heavy_runs 1; df /Volumes/Laptop-DEV 31, /System/Volumes/Data 32 GiB; load 5.59 6.60 7.39.
- Scratch prefix: `/private/tmp` 168 names, 0 beginning `rks`, control 6 beginning `r`. B's 12-11 and 12-12 files (345, excluding this lane's and ADDENDUM-4's): 0 hits of `/rks`, `rks-`, `rks<`, `rks`+4 hex; control `/private/tmp/` 2 873.
- Placeholders: DRAFT `BASE: <sha filled by Friday at issue>` 0, `<sha filled by Friday at issue>` 1, `<HH:MM>` 0. FINAL: 1, 1, 1.
- File/folder names in the FINAL holding a gate word: 0 of 61 name tokens (program). Product texts of the FINAL (BACKLOG block, fix code and doc, doc insertions, test messages, script comment): never/every/only/always/nothing 0 each, control `removed` 14.

## Findings (graded; each repaired in the FINAL)
### Blockers
1. **Commit messages do not parse.** Steps 1, 2.5 and 6 give `git commit -m '...device's...'`: a single-quoted string with an apostrophe; the shell literal is unterminated. Repair: double-quoted messages with no apostrophe, `$` or backquote.
2. **The `pub` grep misses a top-level `pub` and fails its own control.** `'^[-+][^-+].*\bpub\b'` on a file holding `+pub fn x() {}` and `+    pub(crate) fn y()` counted 1 (only the second): after `+`, `[^-+]` eats the `p` of `pub`. The draft's control (plant `+pub fn x() {}`, expect 1) prints 0, so F1 cannot pass. Repair: `grep -E '^[-+]' | grep -v -E '^(\+\+\+|---) ' | grep -c -E '\bpub\b'` (the same file: 2; a file with `+fn z() {}`: 0); control with both lines expects 2.

### Majors
3. **Step 5 cannot be run as written.** It orders "never cd" and the absolute form `bash '<wt>/scripts/red-controls-roster.sh'`, then `STOP Q5` "if the heavy counter needs the relative form". It does: `heavy_runs.sh` PATTERN is `^(/bin/)?bash (scripts/(check\.sh|red-controls-[a-z-]+\.sh|…)`, and the roster brief :147 says to start `bash scripts/…` from the worktree root. Repair: `… bash -c "cd '<wt>' && bash scripts/red-controls-roster.sh"` (the child's command line matches; the script also `cd`s itself, `:10`), with `heavy_runs.sh --list` quoted once.
4. **The crafted (a2) entry cannot be removed with the crate's `remove`.** `common::remove(b, &d)` pushes `d.key_id()`, D's own identity's key id, which is not the crafted entry's (`key_id(sign, y.sign_pub)`), so the crafted entry stays and the pushed removal names a key id never a member: `check_transition` `lib.rs:1049-1055` returns `BadRemoval`. Repair: remove by its own key id by hand; and the RULED A check: the case IS buildable from public items (`DeviceKeys` fields pub, handshake.rs:97-104; `Member::new` pub, lib.rs:150; `Member` fields pub; `Removed` fields pub, lib.rs:232-237; `key_id` pub, identity.rs:69; `DeviceIdentity::sign` and `SignDomain::Binding` pub). Not a Blocker; a STOP Q2 row if a chain refuses it.
5. **f12 would turn `rk_b` red at `F`.** The starter's intake and `propose` are asked on chains WITHOUT the last version (the probe's `ask`, qa_rn3_probe.rs:45-53); a device removed in the granting (last) version was never removed on those chains, so its twins come back there. Repair: that device is asked at the deputy's intake alone; Q-2.
6. **Placeholders.** The exact line `BASE: <sha filled by Friday at issue>` counted 0 and `<HH:MM>` 0 in the draft. Repair: one each (FINAL 1 and 1); every base-dependent figure listed in section 11 with its command.
7. **Half fixes not all killed.** The draft killed signing-as-Noise-only (MK-1), the other half (MK-2) and first-entry-only (MK-3). Missing: last-entry-only; one decider unfixed (only claimed [DR]); guests-only. Repair: MK-L (killed by (a1) `removed first`, v3 never last), MK-4/5/6 = the existing variables `intake_removed_by_id_only`, `deputy_intake_removed_by_id_only`, `propose_removed_by_id_only` on `rk_a` (labels at that decider only), MK-G (record guests only; killed by `rk_b` f02, f11, f13). Each with its named test and labels (Step 3 table).
8. **Outcome table.** Cells with two actions ("`STOP Q3` (edit) / `STOP Q4` (survivor)"), and results with no row: fmt/clippy on the seat's own line, a fixture that does not build or apply, a VOID run once / twice, heavy count 3+, load 8+, Step 6's proof, a compile error fixed. Repair: Step 8 rewritten, one row per result, one action per cell.
9. **Scope proof had no failing control** (task item 5). Repair: helper compares `diff --name-only <B> HEAD` with the six owned paths; controls: a planted `src/intake.rs` FAILs, the list without `BACKLOG.md` FAILs; per-commit lists `<B> T`, `T F`, `F K`.
10. **The RULED C sentence was wider than the code.** "the cross-kind twin of a device removed and re-invited changes from accepted to CandidateRemoved; a member never removed stays accepted": true for the SIGNING-key-as-Noise twin only (walk: intake.rs 451-455, 458, 461, 467-483 same kind, 488; deputy_intake.rs 272-276, 278-289, 291-298, 305; proposal.rs 339, 340, 343-353, 357, no member test). The Noise-key-as-signing twin of either is `BadCandidate` at check 6, before and after. Also the draft's line "its same-kind twins keep CandidateSignKeyInUse / … / CandidateKeyInUse" omits `propose`, which has no member-key test and answers `CandidateRemoved` (unchanged). Repair: section 6 and test (c) narrowed; controls (c2) `CandidateIsMember` exactly, (c3) not `CandidateRemoved`, fresh `Ok`.

### Minors
11. BACKLOG form: `Still open:` is not a sub-head of the file (0 of 2 519 lines); resolved entries keep `Why deferred:` (:233-237). Repair: a `[x]` entry with the four sub-heads and a separate `[ ]` still-open entry (RULED C). Also unhandled: `<B>`'s BACKLOG may hold the verdict's finding-1 entry (the landing's; ADDENDUM-4 not opened): Step 0.3 counts it and Step 6 adds `<RESOLVES>` text only when it is 1.
12. Hunk-range proof said "inside the function's range": the owned doc lines (515-516) are outside `fn`..`}`; repaired to doc-plus-function, with a planted hunk control.
13. "(a3) v3's entry first and v4's second" is wrong once D is in the record (D's key id is random). Repaired: v4 never first, v3 never last; nothing depends on D's place.
14. Doc anchors: the draft's :178 and :306 are right at S; at origin main both texts count 0 (they arrive with ROSTER-NOTES). Repaired as counted anchors at `<B>`.
15. Mutant runs lacked `--locked` and the copy's `--manifest-path`; Step 1's clippy command was not given; the edit text of half-fix mutants must come from F's own text (rustfmt layout). Repaired.
16. ADDENDUM-3 cited without its file name, and `:4` holds no waiver text (read). Repaired to the full name, `:15` (4) and `:317`.
17. Processes: RULED B adds the daemon suite, so "none of this lane's runs opens a socket" is too wide; narrowed to the three crates. Disk: about 20 targets; noted beside the floor.
18. Owner section used "slot", "channel key", "Noise". Rewritten in plain words.
19. Step 1 "expected at T" carried two alternatives (Q-E open). Repaired by RULED E: exact label counts 9 / 103 / 3 [DR], table section 5 (d).

## Coordinator rulings in the FINAL
- A: **applied** (section 5 (a0) `BadCandidate` exactly with the binding-check lines before the record's; (a2) `CandidateRemoved` exactly; the build check done: buildable from public items, with the hand removal (finding 4); STOP Q2 row if a chain refuses it).
- B: **applied** (Step 4: roster, proto, crypto; audit, audit-host, daemon; red script Step 5; `scripts/check.sh` NOT RUN, said in F1).
- C: **applied** (second BACKLOG entry; test (c); the drafter's sentence checked line by line and narrowed, finding 10; what stays accepted listed and held by (c2), (c3), the fresh controls).
- D: **applied** (Step 2.4; anchors re-read at S, lines 178 and 306, and at main, 0 and 0; held by `rk_a`).
- E: **applied** (`rk_b` asks (a1) on each fixture; table section 5 (d)).

## Copied, not re-made (marked COPIED in the FINAL)
rustc `1.100.0 (0ef1bc386 2026-11-09)` (verdict :18); the probe's mutant-to-fixture rows and `N3` 0 of 186 (verdict :59-66); the daemon's 1 860 s (:149); the EQUIV `property:` lines (:88); the APP-LOCK floors and slot rule (:138-139); "no socket" for roster/proto/crypto (ADDENDUM-3 :30). The label counts 9 / 103 / 3 are [DR] (counted from the probe's `gone` lists, not run).

## READ, NOT RUN (marked in the FINAL)
`git worktree add`; every cargo command (fmt, clippy, test, `--list`, the red script, the hand row, mutants); `git archive | tar`; the commits; the push; `mkdir` / `ln -s` / `openssl rand`; the seat's helpers (protected sha, anchors, scope, hunks, prefix, names); the fix code. The `git -C '<wt>'` read forms were run in their `git -C '<R>'` form at S.

## Questions for Friday (the FINAL takes option 1 of each meanwhile)
- Q-1. (c3), a never-removed member's signing key as a Noise key: (1) assert NOT `CandidateRemoved`, print the answer; (2) assert `Ok` exactly (pins the still-open gap); (3) drop (c3).
- Q-2. f12, a removal in the granting version: (1) keep, its last-version device asked at the deputy's intake alone; (2) drop f12.

STATE: DONE Sat 12 Dec 2026 19:18:58 AEDT
