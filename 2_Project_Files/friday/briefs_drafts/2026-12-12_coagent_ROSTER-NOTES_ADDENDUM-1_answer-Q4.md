ADDENDUM-1 to the ROSTER-NOTES brief: the coordinator's answer to STOP Q4. From Friday, 2026-12-12, sent 03:44 AEDT.

To be issued as: `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_ROSTER-NOTES_ADDENDUM-1_answer-Q4.md` (no ROSTER-NOTES addendum existed when this was drafted [READ: `ls briefs_drafts | /usr/bin/grep -i -c 'ROSTER-NOTES_ADDENDUM'` = 0; controls `ROSTER-NOTES` = 4 files, `AUDIT-NOTES_ADDENDUM` = 5]).

What was read for this answer (by the drafter and the second reader Friday commissioned; Friday herself read your STOP Q4 section and this addendum whole): your STATUS whole (119 lines, STOP Q4 at :108-119); the brief's Item C (:83-87), section 4 (:107-109), the stop rule (:158), Final (:168-175) and RULING 6 as ruled (:239); at `4d28f76` by `git show` (nothing built or run): `deputy.rs:1072-1114`, `:1200-1281`, `:1335-1365`; `tests/deputy_intake.rs:484-760`; `tests/deputy_common/mod.rs:1-217`; `tests/common/mod.rs:49-61`; `tests/prop_common/mod.rs:116-128`; `lib.rs:670-677`, `:893-1027`; `intake.rs:495-511`; every line of `src/deputy_intake.rs` that names a version (`:200`, `:209`, `:265`: equality with the held version, no bound); `scripts/red-controls-roster.sh:1-24`, `:125-136`, `:160-240`; `docs/ROSTER.md:568-589`, `:683-718`. Your counts are your claims; no one on this side has run anything.

**Whose fault:** RULING 6 changed what item18 stores and named the rows `:131` and `:142` as the ones to keep red; it did not name row `:130`, whose red (`deputy.rs:1236-1243`) reads `self.evidence.len()` on the same test. That gap is the coordinator's, not yours. You were right to stop.

## The ruling: NOT your option (a). Option (b), made exact: item18 gets three more roster versions; the red variant is not touched.

**This is a ruled exception to the brief's rule on existing tests, for this one test.** The lines it departs from, quoted:
- brief `:239` (RULING 6): "Nothing else in `tests/deputy_intake.rs` or `tests/deputy_props.rs` changes."
- brief `:86` (Item C): "Under the per-holder bound both expect kept 1, unkept 4 (RULING 6); nothing else in either test changes".
- brief `:108` (Owned): "the builder-owned tests `tests/deputy_intake.rs` (item18 only, RULING 6)".
- brief `:158`: "`STOP Q3` at most once per protected or builder-owned test whose expected value would have to change beyond RULINGS 6 and 8."
Under this addendum, and for item18 (`deputy_intake.rs:489`) only, the expected `roster_versions` values and the number of versions built change as section 1 lists; this is NOT a `STOP Q3` and does not use one. The two comment lines of the second item18 test (`:629`, `:676`) are stale-comment corrections ordered here, not an exception for that test: none of its assertions or code changes. Everything else in the brief stands.

Why not (a). The red's label is a STORE shared by roster versions, admissions and evidence. Under RULING 6 the evidence store of item18 holds 1 pair; the variant as it stands (`seen + admissions + evidence.len()`) is still exactly that shared store, so the fault the label names is unchanged. It is the test's INPUT that no longer reaches the edge (250 + 2 + 1 = 253 < 256). Your (a) would count pairs seen (`evidence_kept + evidence_unkept`), four of which the session does NOT hold: the refusal at 250 + 2 + 5 = 257 would rest on four pairs that no store holds, so the row would be red on a counting fault its label does not name. That is not like RULING 6's rebuild of `evidence_unbounded`: there the variant was moved to stay the label's fault (no bound) under the new rule; here the variant already is the label's fault.

Why not a variant that keeps the per-session bound for this red alone: under it item18 keeps 4 pairs and panics at `:576-579` with "more evidence was kept than the bound" before it reaches `:596`, so row `:130` stays NOT-RED (its text is "a roster version was refused because of admissions") [REASONED from `deputy_intake.rs:574-597` at `4d28f76`, UNRUN].

What (b) gives [REASONED, UNRUN]: the member's chain holds 253 versions (2..=254), 2 admissions, 1 kept pair: 253 + 2 + 1 = 256, the red's `>=` fires at the member's `apply_roster` (`:596-597`), the panic text is the row's. Take away the 2 admissions (254) or the kept pair (255) and it does not fire, as at base (250 + 2 + 4 = 256; without the admissions 254, without the pairs 252). While `session_at` builds the chain, admissions and evidence are 0 and the largest `seen` before an apply is 252, so the red does not fire there. In the normal build the top version is 254 and the settled `r_next` is 255, below the version-number bound (`lib.rs:675`, `version > MAX_VERSIONS`, 256) and below the starter intake's check 8 (`intake.rs:507`, `version() >= MAX_VERSIONS`), so the test stays green.

## 1. What may change (exactly these lines; nothing else under `crates/`; no line added or removed in the file)

`crates/coagent-roster/tests/deputy_intake.rs`, in `item18_a_roster_version_and_the_starters_intake_work_with_every_deputy_compartment_full` [lines READ: `git show 4d28f76:…/deputy_intake.rs`]:
- `:492` old `    // Starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions up to 251 (members are`
  new `    // Starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions up to 254 (members are`
- `:493` old `    // first listed in version 2, so each member's chain holds 250 versions: 2..=251).`
  new `    // first listed in version 2, so each member's chain holds 253 versions: 2..=254).`
- `:502` old `    while versions.len() < 251 {` new `    while versions.len() < 254 {`
- `:540` old `    // The evidence compartment: full (four pairs kept) and one more counted, not kept.`
  new `    // The evidence compartment: one pair kept (the bound for its one holder), four more counted.`
- `:581` old `    assert_eq!(acc.roster_versions, 250);` new `    assert_eq!(acc.roster_versions, 253);`
- `:600` old `    assert_eq!(member.accounting().roster_versions, 251);` new `    assert_eq!(member.accounting().roster_versions, 254);`

In `item18_with_every_deputy_compartment_full_the_starters_intake_works_with_the_grant_standing`, two comment lines (stale the same way; your STOP named neither):
- `:629` old `    // As item18: starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions up to 251.`
  new `    // Starter v0, deputy v1, guests v2..v4; grant over seats 6, 7; versions to 251 (item18: 254).`
- `:676` old `    // The evidence compartment at the member: full (four pairs kept) and one more counted.`
  new `    // The evidence compartment at the member: one pair kept (one holder), four more counted.`

Every new line is at most 100 characters. The file keeps its line count, so the panic line of item18's member `apply_roster` stays `:597`.

Unchanged: both test NAMES (rows `:130` and `:131` name the first); every assertion text; every other line of both tests and of the file (`:638` `< 251` of the second test included); `deputy.rs` (the red variant at `:1236-1243` stays byte-identical); `scripts/red-controls-roster.sh` (no row added, none edited).

Words (owned, not under `crates/`):
- `docs/ROSTER.md:577` (the 8.4 storage table, "Roster versions kept" row): old `(250 held, 251st applies)`, new `(253 held, 254th applies)`; nothing else in the line.
- `docs/ROSTER.md`: after the sentence ending at `:714` ("Invariant (e) of the property is checked per holder."), append one sentence: "The same ruling left `admissions_share_roster_store` (row `D5.1-18`) unchanged and gave its test three more roster versions, so the stored total (253 versions, 2 admissions, 1 kept pair) again reaches `MAX_VERSIONS`." [`:711-714` READ at `4d28f76`]
- `BACKLOG.md` (append only): one entry: the per-holder bound left row `admissions_share_roster_store` not red on item18 (250 + 2 + 1 = 253 below 256, measured in the first whole run at `4d28f76`); by the coordinator's ruling the red is unchanged and item18 builds 253 member versions; the test names still say "every deputy compartment full" while the evidence compartment holds one holder's pair of four holders' room (names kept because two red rows name them).

One commit for the test edit, one for the two word files (new commits only; no amend).

## 2. What must be shown, both ways, before READY (quote each in STATUS)

1. Normal build: `cargo test -p coagent-roster --locked --test deputy_intake`: every test `ok` (12 at base), both item18 tests among them.
2. Row `:130` alone, by the script's own rule (`red-controls-roster.sh:190-197`: test FAILED, the banner `RED CONTROL BUILD (roster)`, the text `a roster version was refused because of admissions`): RED; quote the first panic line; it must be the member's `apply_roster` at `deputy_intake.rs:597` with `TooManyVersions`.
3. The edge, the other way: a scratch copy of your head (`tools/tmp/rn/<6 hex>/`, outside the worktree, own target) with `:502` at `< 253` and the two version assertions set to 252 and 253: under `COAGENT_RED_ROSTER=admissions_share_roster_store` the test is `ok` (252 + 2 + 1 = 255 does not fire). This shows the row is red at the stored total of 256 and not on some other bound.
4. Neighbour row `:131` (`evidence_unbounded`, same test) alone: RED with "more evidence was kept than the bound".
5. `cargo fmt --all --check`; `cargo clippy -p coagent-roster -p coagent-proto --all-targets --locked -- -D warnings`; `cargo test -p coagent-roster -p coagent-proto --locked` (271 passed at `d4c16d7`; the same count now).
6. `git diff 4d28f76 HEAD -- crates/coagent-roster/src` is empty; `git diff 4d28f76 HEAD --stat` lists only `deputy_intake.rs`, `docs/ROSTER.md`, `BACKLOG.md`; the `deputy_intake.rs` hunks hold only the eight lines of section 1 and no added or removed line (by program, with a control: a planted extra changed line in a scratch diff must be caught); the `docs/ROSTER.md` hunks hold only `:577` and the appended sentence; `BACKLOG.md` at `4d28f76` a byte prefix of the head file.
7. `bash scripts/red-controls-roster.sh` WHOLE, the second and last run allowed at your head (a byte under `crates/` changed after the first): `rows: 122`, 122 RED, 0 NOT-RED; `equivalence rows: 4` all GREEN with the same two `property:` lines as the first run; release refused; unknown name refused; `GREEN: 264 tests ok`; `ROSTER RED CONTROLS OK`; exit 0. Compare it row by row with the first run's log (`logs/final/red_head.log`): the only verdict that may differ is row `:130` (NOT-RED to RED).
8. The redaction scan over the new commits' added lines and messages, as in your STATUS.

NOT repeated, and why: `scripts/check.sh` and the dependants' run (no byte outside `crates/coagent-roster/tests/deputy_intake.rs` changes under `crates/`, and no other crate compiles that file); the release property at the five seeds (it is `tests/deputy_props.rs` over `src`, neither changed); the differential (its harness, helper modules and the `src` it compares do not change; point 6 is the proof of all three).

## 3. The `:540` comment

Yes: corrected in the same commit, with the words of section 1, and `:629` and `:676` as well. None is an assertion.

## 4. STATUS

A section `## ADDENDUM-1 (answer to STOP Q4)`: that you read this addendum whole; each result of section 2 with its log path; the two commits. Then Final (g) as the brief says: the push of `roster-notes` stays part of Final (g), after every point of section 2; `git ls-remote origin roster-notes main` recorded; last line `READY FOR QA ROSTER-NOTES` with the head SHA above it. In the record, under "At the landing" nothing changes; under the RULING 9 rows for the check add row `:130` (its guard's input was edited by this addendum).

## 5. OUTCOME TABLE (after acting; one sentence each; every outcome other than the first ends in `STOP Q4 AGAIN`, you edit nothing more and run nothing more after the failing result)

1. Row `:130` RED on its label with the first panic at `:597` (`TooManyVersions`), and every other point of section 2 as stated: record them, push `roster-notes`, and end with `READY FOR QA ROSTER-NOTES`.
2. Row `:130` run alone fails but on another line or another text (for example a panic at a `roster_versions` assertion, or before `:596`): `STOP Q4 AGAIN` with the first panic line and the log path.
3. Row `:130` run alone is still NOT-RED (the test passes under the red): `STOP Q4 AGAIN` with the test's result line and the edge control's result.
4. Row `:131`, or any other existing row run alone (point 4), changes result: `STOP Q4 AGAIN` naming the row, its verdict before and after, and the log.
5. Item18 (`:489`) fails in the normal build on a version bound (`TooManyVersions`, `VersionBound`, `Gap`, `Stale`, or any refusal at a version from 253 to 255): `STOP Q4 AGAIN` with the first panic line, naming the bound.
6. Item18 (`:489`) fails in the normal build for any other reason: `STOP Q4 AGAIN` with the first panic line.
7. Any other test of the normal build changes result, or the count of point 5 is not 271: `STOP Q4 AGAIN` with the test, its first panic line, and both counts.
8. A compile error (the variant is not touched by this ruling, so the error is in your edit of the test): `STOP Q4 AGAIN` with the first error and the diff of the file.
9. The edge control (point 3) is not `ok` under the red: `STOP Q4 AGAIN` with its result and its diff.
10. `cargo fmt --check` or clippy is not clean, or a check of points 6 or 8 fails (a byte changed outside the three files of point 6 included): `STOP Q4 AGAIN` with the first failing line.
11. The second whole run (point 7) differs from the first anywhere but row `:130`, or row `:130` is not RED in it (a verdict, the row count, an equivalence line, the green count, the exit code): `STOP Q4 AGAIN` with both lines, and run the script no third time.

Not an outcome: the release property and the differential would need a re-run only if a byte outside the three files of point 6 changed, which is outcome 10; with point 6 clean neither is re-run (section 2).

`STOP Q4 AGAIN` form: the section under `## STOP Q4 AGAIN`, what you ran and what it printed, nothing changed after the failing result, last line exactly `STOP Q4 AGAIN`. You write no new rule and choose no other option.

The check re-runs row `:130` one by one and the edge control with its own copy; nothing here is taken as shown until it has.
