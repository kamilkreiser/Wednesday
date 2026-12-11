# Drafter notes: AUDIT-NOTES ADDENDUM-5 (fix round after the NO GO at 190b740a)

Drafter for Friday, 2026-12-12 (from 10:25 AEDT). Order: `2026-12-12_coagent_AN5-fixorder_candidate_UNREAD-BY-FRIDAY.md` (same folder). Nothing in the project was changed. Scratch: `/private/tmp/an5-drafter` (helpers, resolved BACKLOG, path lists, index files) and a scratch clone at `/private/tmp/claude-501/s/111720306548/scratchpad/an5clone` (see "Deviation").

## Heads
`git ls-remote origin main audit-notes pair-harden roster-notes` at 10:25:55 (DERIVED): main `1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac`, audit-notes `190b740a40f5fed5a84cadeaf1ee7ae92a881c1e` (both = Friday's 10:25 values), pair-harden `fc59c31c…` (ancestor of main, rc 0), roster-notes `7c16ef9490c1ae8de99002eb24e9f5525c98c9ef` (not on main; not taken in).

## Deviation (say so to Friday)
`git merge-tree` in a clone under `/private/tmp/an5-drafter` was REFUSED by the hook `pretooluse_no_cd.sh` (write verb outside FRIDAY); the hook's text points at the session scratchpad, so the clone and the write verbs (`merge-tree --write-tree`, `hash-object -w`, `read-tree`/`update-index`/`write-tree` with private index files) ran there. The repository R got read verbs only.

## Read
- Verdict whole (179 lines). Model ROSTER-NOTES ADDENDUM-2 whole (226 lines; Read capped at 188, then 188-226).
- Lane brief whole (266). ADDENDUM-1, -2, -4 whole. NOT read: ADDENDUM-3, ADDENDUM-4 second-reader findings, the QA check brief, AFTER-BLIND, the lane's second-reader findings.
- Seat STATUS (681 lines): 1-70, 240-261, 560-681 (READY record) and grep hits for run commands. NOT read: 71-239, 262-559.
- QA STATUS: 384-395 plus grep hits (52-64, 218-235, 326-393, X-rows). Evidence: `scripts/plant.py` whole (the mutant edits), folder listing.
- At H: `redact.rs` 100-280, 560-649, 720-745; `session.rs` 2055-2099; `aun_fork.rs` 24-83, 170-292; `aun_redact_table.rs` 1-60, 452-519; `aun_redact_time.rs` whole; audit `Cargo.toml` 120-160; `scripts/env.sh` 1-28; red script 1-21; build.rs greps (audit at H, crypto at M); docs/AUDIT.md 766-773; M0-OUTCOMES 476-486; BACKLOG 2300-2310 and htpasswd greps. At M: dependency lines of six crates' `Cargo.toml`.
- Seat's scratch: `<aun>/scripts/diffs.sh` 1-40, `red_rows.sh` 1-20, listings. NOT read: `rdiff.py`, `pl_plant.py`, `harness_src`, `final_checks.py`, the check's `qan_x8.rs`, `aun_chain.rs`, `aun_flag_wrappers.rs`.

## DERIVED (my commands printed it)
- merge-base(H,M) = B; B..M 27, B..H 21; paths main 40, lane 21, overlap `BACKLOG.md` only.
- merge-tree H M: tree `d95162ca…` with one conflict, BACKLOG.md, one block (lane 5 lines vs main 167, at the end).
- Resolved BACKLOG (main's 167 first, then lane's 5): blob `a0dfcd4eae2c417b8deb0afd22cd9dad7ee78a77`, 2,477 lines, 471,912 bytes; equal two ways (conflict block replaced; H[:2305]+M[2279:]+H[2305:]); B, M, H each a line subsequence; lane-first order differs (control). M is NOT a byte prefix of the result (the lane inserts inside the file), so the model's prefix proofs do not apply; the order uses line-subsequence proofs.
- Merged tree `d9444f0e62daa3d649ee3a5ce5813cfeb2d03236` three ways; controls: B+lane paths = H's tree `e9ae3a05…`; M re-read = `b1b36a1c…`. `diff --name-only M tree` = lane's 21, `H tree` = main's 40 (cmp silent). Subtrees: audit `2785a8fa…` (= H), crypto `c7d539fd…` (= M), M0 blob `0ba31eeb…` (= H).
- `git diff --quiet H M -- scripts/env.sh Cargo.toml Cargo.lock` rc 0; `.gitattributes` same (only `text=auto eol=lf`, no merge driver); R's local config has no merge/rerere/conflict keys.
- Main's relay change: tests + `red-controls/run.py` only (`diff --stat`). Crate deps at M: audit → proto, crypto, roster; audit-host → audit, proto, crypto, roster; daemon → proto, crypto, roster, relay, ipc, policy, audit, audit-host (no cli).
- Mutant anchors at H, Python count 1 each, doubled-copy control 2: X-1 :172, X-2 :607, X-4 :735, X-5 :258, X-8 session.rs :2075.
- Six new test names: 0 hits under `crates/` at H (control: the existing timing test name, 1 file).
- Five wrong sha256 tails confirmed: gate.rs `…1d09c248` (brief `…c09c248`), gate_return_r2 `…fb1f96` (`…1fb96`), qa_seal `…50f0804` (`…0f804`), redaction `…76f943` (`…7f943`), determinism `…92cffa` (`…ffa84`); control gate_attacks `…c87494` matches.
- STOP labels: highest Q4 in brief, ADDENDUM-1..4 and STATUS.
- df at 10:3x: /Volumes/Laptop-DEV 35 GiB available, /private/tmp (Data) 139 GiB.

## REASONED (not run; each marked in the order)
- Expected counts at N: audit 369 passed / 0 / 20 ignored, 54 results; red script GREEN 369 and still 216 rows (no rows added); `--list` +6 names.
- B-T: compass_ ratio t(512)/t(128) about 12.5 at the pre-fix code (from the check's 0.154 s and 1.930 s, measured through its harness, not this unit); under 8 after Item C. 64→256 was 9.18 at H [V:72], too near 8 for a red proof, hence 128-512.
- B-X5 mechanism (`;` is a window separator; the guard keeps the common prefix); the input layout with an `a` run is mine, untried.
- B-X8 fixture can find >= 3 evidence with the test crate's `World` (the check's probe did with 4; the lane's own aun_fork case finds fewer).
- X-1, X-4, X-5, X-8 lines are untouched by Item C, so their anchors still count 1 at F.
- PL-1's anchor in `pl_plant.py` probably sits in `sensitive` and may break after Item C (UNCHECKED which line it uses).
- `--offline` is safe because Cargo.lock is unchanged H→M.
- Relay and cli need no suite run (relay src unchanged; nothing depends on cli).

## UNCHECKED
- crypto and proto test counts at N (no expected figure given).
- Whether the seat's saved H `--list` file exists.
- Whether `rdiff.py` can run H against N and print "0 differ" (it was written for base vs head with classifiers).
- Conflict marker style in the seat's git (3 or 4 marker lines; the order accepts either).
- The seat's global git config (rerere could resolve automatically: row MA covers it).
- The exact D1 outputs for `htpasswd -b .htpasswd bob hunter2pw` and `-nb` (from the lane's R-table rows, not re-run).

## Where the order differs from the verdict or the lane brief, and why
1. Verdict fix 3 asks for "a red-control row" per test [V:175]; ruling 4 says no product line for fix 3 unless the closed list names one. A row needs a `cfg` branch under src, so the order builds no row and appends BACKLOG entry (c), as the ROSTER model did. Ruling governs (Q1).
2. Verdict fix 2 offers a code option [V:174]; ruling 3: words only. Ruling governs.
3. Verdict fix 2 says the BACKLOG R6 resolution is to "say the shape as built"; ruling 6 makes BACKLOG append-only, so the correction is inside the ONE appended htpasswd entry (a), which also records the open work (ruling 3's one entry).
4. `docs/M0-OUTCOMES.md:479` makes the same htpasswd claim; the verdict does not name it. M0 is append-only by the brief, so D4 appends one correction line (Q2).
5. Verdict "after the fixes: (RD) seed 101 with PL-1..4 and the mutants" is the check's own run; the order re-runs the lane's differential (seeds 11, 29, PL-1..4) and adds H-vs-N equality.
6. Verdict: "add a unit to `aun_redact_time`"; the order adds a new `#[ignore]` test function (existing test byte-identical) in microseconds, best of 3, 128/256/512 KiB (ruling 2).
7. Lane brief departures listed in the order (11 items): merge-in; two-dot diff; scratch on /private/tmp with floors 8 / 2 GiB; slot rule replaces heavy_runs.sh; red script once; no red rows for new tests; crypto+proto suites added; session differential not re-run; protected tails; R6(d) words; Part T long-name unit.
8. The verdict's T1 includes workspace clippy; the order keeps it and makes main's unchanged files a Note.

## Outcome table check
I read the order's table row by row against each step: A0, A1 (4 outcomes), A2 (MA-MD), A3-A4, B (fmt/clippy 4 outcomes), B1 (4), B2 (2), B3 (anchor/diff, void, R, NR/RO, compile errors), C (timing pass/over, B1 at F, X-2', anchors), D1, Scope, (a)-(f), load, disk, Final. Each result I could name has exactly one row. Ruling 8's distinction is applied: a red at a named (labelled) assertion at a head stops at once; a `setup:`/`unwrap` red in a test that reads the clock gets one solo re-run; timing over the bound stops without a re-run (the bound is a ratio taken under the slot rule).

## The seven findings against the coordinator (for Friday's ledger, one line each)
1. Lane brief :80: five of 23 abbreviated sha256 tails wrong (gate.rs, gate_return_r2.rs, qa_seal.rs, redaction.rs, determinism.rs) — order departure 9: the full values at B govern (confirmed DERIVED).
2. Check brief's (RD) prefix property for R7 contradicts lane brief R7's "none: the preview is `[REDACTED]`" on 38 of 260 inputs — not the seat's; the lane brief's R7 governs.
3. FR-3 (b)'s words "keep dropping the rest" name 376 characters the base kept — RULED 3 / AFTER-BLIND RULED 5 governs as built and documented.
4. Lane brief R6 (d) "third non-flag token" is what leaves `-C 12` forms shown — departure 10: the words now state the shape as built.
5. Lane brief Part T named no long-name timing unit for R2 — departure 11: Item B adds it.
6. G-1's assertion accepts any `Receive` error (Note); `aun_fork.rs` pins `Fork` with evidence — no change.
7. PL-1's wording, the four rewrites of the session rule, and ADDENDUM-1/-4 timed after the lane's runs — history; ADDENDUM-4 governs the session differential (not re-run this round).

## Questions for Friday
1. Ruling 4 vs the verdict's "red-control row": the order adds no rows (no src line) and a BACKLOG entry (c). Confirm, or grant `cfg` branches + rows for the five tests.
2. D4 appends an htpasswd correction to `docs/M0-OUTCOMES.md` (the verdict does not name it; the line overclaims to the owner). Keep or strike?
3. BACKLOG entry (c) is a third appended entry beyond ruling 3's one and ruling 5's one. Keep?
4. crypto/proto suites have no expected counts in the order (recorded only, no count STOP). Acceptable?
5. Relay's suite is not run (main changed its tests, not src; the daemon depends on relay). Agree?
6. B-T uses 128/256/512 KiB (not the existing 64/128/256) so the red proof at the pre-fix code has margin (about 12.5 vs 8). Agree?
7. The H-vs-N equality in Closing (e) assumes `rdiff.py` can compare two heads; if it cannot, should the seat write a byte comparer (outputs only), or drop the comparison?
8. Timing over the bound at F or N stops with no re-run (ruling 8 read strictly, since the timing assertion is the named one). Confirm, given the 13.5 load seen this morning in the model.
