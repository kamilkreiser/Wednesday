# Second reader: AUDIT-NOTES ADDENDUM-5 fix order (candidate → FINAL)

Second reader for Friday, 2026-12-12 from 10:38 AEDT. Read whole: the candidate (132 lines), the drafter's notes (80), the verdict (179), the lane brief (266), ADDENDUM-1 to -4, the SCANNER-WIRE ADDENDUM-3 model; the seat's STATUS 540-681; the check's STATUS 340-395; `<ev>/scripts/plant.py`, `<ev>/bl8/result.txt`, `<ev>/harness/qan_x8.rs`; the seat's `<aun>/scripts/{pl_plant.py,diffs.sh}`, `rdiff.py` 1-60 and its print lines, `<aun>/harness_src`. NOT read: the ROSTER-NOTES ADDENDUM-2 model (only SCANNER-WIRE's), the QA check brief, AFTER-BLIND. Nothing in the project changed; R got read verbs only (`ls-remote`, `merge-base`, `rev-list`, `diff --name-only`, `cat-file`, `ls-tree`, `rev-parse`, `show`). My scratch: `/private/tmp/claude-501/s/111720306548/scratchpad/an5reader` (blobs, `merge3.py`, `tree.py`, `mut.py`, `mut2.py`, `words.py`, `extract.py`, `words/`). No git write verb was needed: every derivation was done in Python over blobs read with `cat-file`.

FINAL: `2026-12-12_coagent_AN5-fixorder_FINAL_UNREAD-BY-FRIDAY.md`, 204 lines. Its issued name, `2026-12-12_coagent_AUDIT-NOTES_ADDENDUM-5_fix-round-after-no-go.md`, is in its first line (the candidate named no issued path).

## Heads (first)
`git ls-remote origin main audit-notes roster-notes` at Sat 12 Dec 2026 10:38:57 AEDT: main `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, audit-notes `190b740a40f5fed5a84cadeaf1ee7ae92a881c1e`, roster-notes `7c16ef94…`. Same as Friday's 10:28 values. No difference. (The candidate wrote "10:25" for Friday's read; the FINAL says 10:28 and adds mine.)

## Re-derived, and how
- **Resolved BACKLOG blob `a0dfcd4e…` (2,477 lines / 471,912 B).** The drafter used merge-tree plus the formula `H[:2305]+M[2279:]+H[2305:]`. I used a different method: a three-way line merge in Python (`difflib` opcodes of B→H and B→M, inserts only, main's lines first at the one shared point). Result: `M` = one insert of 167 lines at 2279; `H` = 24 inserts of 31 lines; one shared point (2279); same blob. Control: the same code's blob hash gives B, H, M as `rev-parse` does (`f2cc9606…`, `87a34746…`, `21cb1bdd…`). The drafter's formula gives byte-equal output. Lane-first order gives `a22b0d72…`, a different blob.
- **Merged tree `d9444f0e…`.** The drafter used git's index three ways. I redid git's tree hashing in Python from `ls-tree -r` output, two ways: `M` + lane's 21 paths from `H`, and `H` + main's 40 paths from `M`, each with the resolved blob. Both give `d9444f0e…`, from equal path maps. Control: the same code gives `M` `b1b36a1c…`, `H` `e9ae3a05…`, `B` `cd704273…`. Subtrees at `X`: audit `2785a8fa…` (= H), crypto `c7d539fd…`, cli `d38a1254…`, relay `254e78d0…`, proto `2169b4a3…` (= M). M0 blob `0ba31eeb…` (= H).
- **Mutant anchors.** I took each mutant by `ast.literal_eval` of `plant.py`'s SPEC, ran it against H's `redact.rs`/`session.rs` and counted before and after the edit (table under M2).
- **The five brief sha256 tails.** Recomputed at B: all as the candidate says (`…1d09c248`, `…fb1f96`, `…50f0804`, `…76f943`, `…92cffa`); control `gate_attacks.rs` `…c87494`.
- **Item D words.** I hashed the texts in scratch and applied them to `X`'s files in Python:
  - BACKLOG block: 3,143 B, `1f55b166…`.
  - BACKLOG at W: `c4ff3deb…`, 2,492 lines / 475,055 B.
  - AUDIT.md at W: `61d19480…`, 1,029 lines. The old span counts 1, at line 771.
  - M0 at W: `95719de6…`, 486 lines.
  - Absolute words (never/every/only/always/all) count 0 in each text. Control: a planted line counts 1.
- **Wrapper `run.sh`.** 4,104 B, blob `508a6867…`, `bash -n` clean, an unknown mode prints `bad mode exit=BAD`; nothing else of it was run.
- **Embedded texts.** `extract.py` pulled each heredoc body out of the FINAL by program: all five are byte-equal to the hashed scratch files.
- **STOP labels.** Highest is Q4 (26 hits) over the brief, the addenda files and STATUS.

## Findings (candidate line → what was wrong → what the FINAL says)

### Majors
- **M1. Ruling 5: the relay and cli suites are owed. Candidate line 66 says "nothing of yours depends on `coagent-cli`".**
  - The candidate's own closing (c) runs the daemon's 13 `aw_*`/`an_*` targets after `cargo build --workspace --bins`.
  - Those tests start the `coagent` binary of `coagent-cli`, which main changed (`src/args.rs`, `src/identity_file.rs`):
    - every daemon gets `--coagent bin("coagent")`: `crates/coagent-daemon/tests/common/mod.rs:201-205`, `:685` [READ at M];
    - `aw_peer.rs:244-245` starts it as an external relay [READ];
    - `coagent-cli` depends on `coagent-relay` (`Cargo.toml:23`), whose tests main changed.
  - FINAL: closing (c) adds `-p coagent-relay -p coagent-cli` (counts recorded, gate 0 failed), with the reason written for STATUS; departure (7) says so.
- **M2. B3's helper check cannot pass for X-4 (candidate line 41: "counts the old text first (must be 1), then the new text (1) and the old (0)").** By program on `plant.py`'s SPEC over H's files:

  | mutant | new text before | new text after |
  |---|---|---|
  | X-1 | 0 | 1 |
  | X-2 | 0 | 1 |
  | X-4 | 1 | 2 |
  | X-5 | 0 | 1 |
  | X-8 | 1 | 1 |

  X-4's new text `masked_to = v.1;` already occurs once in the file; X-8's new text is the first line of its old text. So X-4 would hit `STOP Q6` on a correct edit. FINAL: the exact before and after counts per mutant [DERIVED r].
- **M3. Mutants retyped by hand, not taken by program from the check's evidence (candidate line 42).** The SCANNER-WIRE model takes the mutant from the evidence by program. The candidate transcribed X-2 as "three lines → one line (at its 28-space indent)", which is error-prone. FINAL: the helper reads `<ev>/scripts/plant.py` with `ast.parse` + `ast.literal_eval` of `SPEC` (never runs it: its body copies trees under the check's `/private/tmp/qan-190b740`), entries `x1 x2 x4 x5 x8`.
- **M4. B-X5 as specified cannot go red (candidate line 34).**
  - The padding was `"a".repeat(L)` before the link. `preview` ends in `truncate` (240 characters, `redact.rs:199`, `:258`), so the preview shows only `a`s under both H and X-5. The test passes under the mutant: NR, a `STOP Q7` that is the order's fault. (It would not, only if the redactor happened to mask the whole `a` run as one token, which nobody checked.)
  - The check's measured layout padded with U+200B, which redaction drops (QS:350: "21,8xx ZWSP then … 41 of 190 differ").
  - FINAL: U+200B padding with 0 to 2 leading `a` so that byte 65,536 falls at each `j` from 25 to 36 of the link tail. It also adds a `setup:` check that the preview holds `https://` for every `j`, so a padding that hides the link fails as setup, not silently.
- **M5. Ruling 8 not applied (candidate lines 40, 47, 69, 101, 121).**
  - The candidate stopped on any timing result over the bound with no re-run: at F (Item C) and in closing (f).
  - FINAL: ONE re-run alone after the slot rule; over again, `STOP Q7` with both results. A failure at any other line stops at once.
  - B2's opposite case (under the bound at T) is question F1 below.
- **M6. `X T`'s files as byte prefixes of N's (candidate line 61) fails after a legitimate `audit: layout` commit (candidate line 64).** rustfmt would re-lay T's appended lines. FINAL: `X`'s files (three tests, BACKLOG, M0) are byte prefixes of N's, plus N's exact blobs for BACKLOG, AUDIT.md and M0.
- **M7. The subsequence proof had no must-fire control (candidate line 26).**
  - The candidate's "control" (lane-first order is a different file) is not a control of the subsequence helper.
  - In lane-first order B, H and M are ALSO line subsequences [DERIVED r], so the helper prints True either way.
  - FINAL: the control is `M`'s file against `H`'s, which must print False (matched 2279 of 2446) [DERIVED r]. The blob hash is what pins the order.
- **M8. The words of fix 2 were left for the seat to compose (candidate lines 52-57), and the composed sense was not exact.**
  - "the third word after the flags" is wrong about the code. `htpasswd_batch` (`redact.rs:1047-1103` at H) counts every token after `htpasswd` that is not a `-`+letters cluster, wherever it stands, including a flag's value. And "with `-n`, the last of two" applies only when there are EXACTLY two such tokens.
  - The M0 line "it is still shown" overclaims for the quoted case: only the part after the space is shown.
  - FINAL: the exact texts for AUDIT.md (span 771-772), the three BACKLOG entries and the M0 correction, each written by one heredoc command with byte and hash proofs. Samples are `<x>`/`<a> <b>`, as no doc file holds `hunter2pw` (count 0 in BACKLOG, AUDIT.md, M0 [DERIVED r]). No absolute word. Dates fixed at 2026-12-12 (departure 12, as the SCANNER-WIRE model).

### Minors
- **m1. A2's fetch (candidate line 23).** It allowed "ONE git fetch origin". `M` is already in the shared object store [DERIVED r], and the model forbids fetch. FINAL: `cat-file` in A1, a non-commit is `STOP Q5`.
- **m2. MA (candidate line 23).** It ran "A3's proofs on the committed file", but A3's marker count needs a conflicted file that MA does not have. FINAL: in MA, the marker control is a scratch copy with one planted line.
- **m3. No wrapper, no `exit=` lines, `HOME`/`TMPDIR` not under the scratch, no `CARGO_NET_OFFLINE` (candidate line 9).** The red script's rows run `cargo test --locked` without `--offline` (`red-controls-audit.sh:299`). FINAL: `run.sh` with fixed modes, void rules on its header lines, a per-run red-variable count and departure (13).
- **m4. B-X8's fixture.** It required "at least 3" pieces of evidence and left "the answer lists every piece found" undefined. At H the answer is `Ok(4 found)` [QS:388]; 2 found suffice to tell H from X-8 at k = 1. FINAL: at least 2 found; the answer is compared with a run whose store never fails; the check's probe `qan_x8.rs` is named as a read-only guide.
- **m5. B-X2 lacked the input the check measured under X-2.** FINAL: adds `{"upwards-pw": "8080:80", "pass_id": "alpha", "compasses_id": "appdb"}` with `8080:80` absent (V:87, V:136). The `hunter2pw` cases stay; they are REASONED.
- **m6. B3's "red" was not defined against a crash.** FINAL: R = `FAILED` + `panicked at` at the named assertion's recorded `file:line` + label within 12 lines. A panic under `src/` or no `panicked at` line is RO. A compile error is RC (`STOP Q6`).
- **m7. D1 probe "a scratch test in `<an5>/mut/clean`".** That needs a `[[test]]` stanza (`autotests = false`) in a tree that is B3's diff baseline. FINAL: the seat's own harness (`<aun>/harness_src`, JSON in, triples out [READ]) built on `git archive F` via `run.sh harness`. Outputs are stored hex; STATUS gets classification lines only. The criterion is the classification (password present or absent), not an exact string.
- **m8. Closing (c)'s re-run rule (clock tests: a `setup:`/`unwrap` in a file reading `Instant`) would have stopped at once on a daemon wait timeout.** Those waits live in `tests/common/mod.rs`, not the test file. FINAL: a red in the daemon or relay-cli suites gets one re-run alone. See question F2.
- **m9. Closing (e) assumed `rdiff.py` could compare two heads (UNCHECKED).** I closed it by reading: `rdiff.py:328-338` takes any two harness binaries and prints `differing inputs <n>`. FINAL: that line is read for H against N; the byte-comparer fallback with its control is kept as ruling 7 says.
- **m10. (b) "your saved list, or a `--list` in a `git archive` of H" (a heavy build).** I closed it by reading: `<aun>/final_head/names.txt` 383 lines, `audit.list` 383 `: test` lines. FINAL: uses the saved file.
- **m11. A0 had no check after a heavy run for processes left behind.** FINAL: `pgrep -fl '<an5>'` after each heavy run (as the model does); the candidate's floors (8 GiB `/private/tmp`, 2 GiB Laptop-DEV) are kept.
- **m12. Candidate line 7 said Friday's ls-remote was at 10:25.** The commission says 10:28. Corrected.

### Notes
- n1. The Scope hunk window for AUDIT.md was narrowed from 766-773 to 771-772 (the replaced span counts once, at line 771 [DERIVED r]).
- n2. `htpasswd -nb -C 12 bob <x>` is masked correctly by accident: three tokens, the third is the password (REASONED from the code). It is listed for the re-check; the words do not claim it.
- n3. Roster depends on crypto and proto (both changed by main). Its suite is not added: ruling 5 adds the suite of the crate main changed, and crypto's and proto's run.
- n4. The check's own PL-1 (`plant.py` `pl1`) anchors at `redact.rs:600` in `sensitive` [DERIVED r]. It will need re-anchoring at N for the re-check (seeded in the FINAL's last section). The seat's `pl_plant.py` PL-1 anchors in the same place; the candidate already handled that.
- n5. The candidate's helper-free BACKLOG entries said "date from `date +%F`". With fixed texts the date is 2026-12-12 (departure 12).
- n6. The FINAL is 204 lines; `<SENT-TIME>` is kept once, as in the candidate.

## Friday's rulings on the drafter's eight questions: where each sits in the FINAL
1. **No red rows; BACKLOG entry.** Departure (6), B3, the third D3 entry. No change needed beyond M2/M3.
2. **M0-OUTCOMES:479.** The brief's scope DOES let the lane append to that file: line 74, OWNED "`BACKLOG.md` and `docs/M0-OUTCOMES.md` (append only, both sides kept at a merge)", and Part W line 165 "`docs/M0-OUTCOMES.md`: appended lines for what the owner can read changes". So the appended correction is KEPT (D4, exact text). The first D3 entry also names the M0 item left as written.
3. **The third BACKLOG entry.** Kept (exact text).
4. **crypto/proto.** No expected count, 0 failed, counts recorded (closing (c)). Unchanged.
5. **Relay suite.** It is now RUN, with cli (M1). Reason written: the daemon tests start `coagent` from `coagent-cli`, which main changed; cli depends on relay, whose tests main changed. Relay depends on no other workspace crate (`Cargo.toml:10-12` [READ]).
6. **128/256/512 KiB.** Kept.
7. **H against N.** Kept. `rdiff.py` can compare (m9), with the ruled fallback and its control; a missed control is `STOP Q6`.
8. **Timing over the bound.** One re-run alone after the slot rule, at C and closing (f); over again STOP with both. Other named-assertion reds stop at once (M5).

## Still UNCHECKED (each marked in the FINAL where the seat meets it)
- The seat's git conflict style (3 or 4 marker lines; A3 accepts either, other: `STOP Q5`) and any `rerere`/merge driver (row MA).
- The crypto/proto and relay/cli counts at N. Recorded only; SCANNER-WIRE C1's 200/0/5 with 4 SKIPPED on the same relay/cli trees is a reference for the re-check, not a gate.
- B-X2's `hunter2pw` cases at H, B-X5's per-`j` behaviour, B-X8's fixture and B-T's ratio at T. All REASONED from the check's measurements. A wrong guess surfaces as a `setup:` red (fix rule) or NR/B2 (STOP Q7), never silently.
- Whether `rdiff.py` runs cleanly on H against N (read, not run): fallback in (e).
- The wrapper, beyond `bash -n` and its bad-mode path; the D1 harness on F's tree.
- The six new test names' absence under `crates/` at H: the drafter's `git grep` only (I did not re-run it; `git grep` was outside my read-verb list).

## Questions only Friday can rule
- **F1. B2 at T (the red proof of the timing unit) under 8.** The candidate said STOP, no re-run; ruling 8 covers only "over the bound". An under-the-bound result at T also reads the clock (a loaded 128 KiB sample shrinks the ratio).
  - Recommend: one re-run alone after the slot rule, then STOP.
  - FINAL now: one re-run (table row B2).
- **F2. Daemon and relay-cli reds in closing (c).** These tests talk to processes and sockets and wait on clocks in shared support code.
  - Recommend: one re-run alone for any red there (as SCANNER-WIRE K4), STOP if red again.
  - FINAL now: as recommended. If Friday reads ruling 8's "any other named assertion stops at once" to cover these too, the row becomes `STOP Q8` at once.
- **F3. Fixed dates (2026-12-12) in the three committed texts, against the brief's `date +%F`.**
  - Recommend: fixed. They date the check and the ruling, and fixed text makes the hashes checkable on any day.
  - FINAL now: departure (12), fixed.
- **F4. Relay/cli expected counts.**
  - Recommend: record only, gate 0 failed (no measurement on this tree by anyone).
  - FINAL now: record only.
