VERDICT: NO GO — head 846fcbcc2470057c66cd98bc9afbd802502c7971

# Independent check of lane ROSTER-NOTES (seat QA-ROSTER-NOTES), 2026-12-12

## BLUF
1. **Removed keys:** a removed device's signing key or Noise key no longer comes back through a proposal on a computer whose roster chain saw the removal. This holds at the starter's intake, at the deputy's intake and in `propose`: every red row RED, 12 of 13 mutants killed, and the differential shows only allowed classes. The code is right, but one case has no test: **when ONE roster version removes TWO devices, no test checks that both are recorded.** My mutant X-9, which records only the first, passes every test of the crate, and my probe shows the second device's twins are then accepted. That is **NO GO (N2)**; the fix is one test. Still able to come back, as the lane says: the starter inviting directly; a person with both keys new; a hostile deputy; an honest deputy or any computer whose chain began after the removal; every daemon restart (the daemon keeps one version).
2. **Nothing else moved:** in the differential (4 seeds, my comparer) 0 lines fall outside the allowed classes, once the coordinator's ADDENDUM-1 has placed (i') and the pool-wrap lines. Also equal at D and H: the observer table (PL-3 killed), W-2's counts, the base's release-property classes, and the dependants (417/0).
3. **Reds:** all 8 new rows and rows :57, :130, :131, :142 are RED by hand with their own compile lines, each on its own test's check. The whole script: 122 RED, 4 EQUIV GREEN, exit 0. `<a1>`'s item18 figures are all EQUAL (253/2/1/4; total 256 fires; 255 does not).
4. **Suites, scope, public surface:** fmt, clippy -D warnings and 271/0/0 green at H; T2 417/0. Scope is OWNED only, no `pub` line moved, `envelope.rs` changes `///` lines only (no N1). The lane's STATUS misstates the new reach class's counts (Major). The same false figure sits in BACKLOG (Minor). Several Notes.
5. **Merge:** with main as of 08:19 (1d4f136) and with audit-notes (190b740), each merge conflicts only at BACKLOG.md's end, with an empty base. I resolved both by program with proofs. Both merged trees build and pass: tree A (roster+proto+crypto) 355/0; tree B (roster+audit) 628/0/19 ignored. The merge is ready apart from the N2 fix, which must land first.

## 0. Facts
- H = 846fcbcc2470057c66cd98bc9afbd802502c7971, D = 82617aeec08413eade5180d3596ca2eebd44e22b, M = fc59c31c648cbfaf0d3c1846ca25af8904edc860, O = d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c, K = 4d28f76e4b9ea4559ae12b954fe2c4362d13b093, AN = 190b740a40f5fed5a84cadeaf1ee7ae92a881c1e.
- ls-remote 04:59:38–04:59:40: roster-notes = H, main = M, audit-notes = AN. All of H, D, M, O, AN are commits. K is an ancestor of H. merge-base D H = D; M H = D (M not an ancestor of H); AN M = D.
- D..H 15 commits, linear (no merge commit); D..M 8; D..AN 21.
- Second read 08:19:38–08:19:41: main = MG = 1d4f136dfed7b0dbcc6bdc8e7d320bc71eb894ac (moved; M is its ancestor); audit-notes = AN.
- Toolchain: rustc 1.100.0 (0ef1bc386 2026-11-09) through Q/tools links. Every run used `--locked --offline` and its own target dir under Q.
- Seat started 04:59:35. Q = /private/tmp/qro-846fcbc, made new at 04:59:50 (`qro` count 0 before, 1 after).

## The blind list, the comparison lists and the run table
BLIND LIST complete 05:04:40; AFTER-BLIND first opened 05:04:40 (both by `date`). The blind list (BL-1 to BL-9), the comparison lists (L-1..L-4: items the lane held and I did not; M-1..M-6: items I held and the lane did not) and the run table (21 rows) are in STATUS, lines 25–137, and are copied here unchanged by reference (`<proj>/5_Project_History/STATUS_QA_ROSTER_NOTES.md`).
In short:
- M-1: base refusals at checks 8–10 become CandidateRemoved at H. Fired: the (i') lines, ruled allowed by ADDENDUM-1.
- M-2: no test removes two devices in one version. Fired: X-9, N2.
- M-3: the no-holder evidence case is unreachable in a normal build.
- M-4: rows RN-A3 and RN-A4 name only the first twin.
- M-5: shared name+target logs overwrite each other.
- M-6: §8.9 gives the label `D5.1-18` to two rows.
Run table:
- SHOWN: rows 1–5, 9, 13, 14, 17, 21.
- LOOSE: rows 6, 7, 8, 10, 15, 16, 18, 19, 20.
- Rows 11–12 (differential and plants) are re-measured in (F).

## (D) Scope, invariants, public surface — TESTED, 05:06–05:08 (programs, < 1 min each)
- **Scope:** 17 paths, all OWNED (the filter prints nothing; control D..M prints 10). No Cargo.toml or lock file changed. build.rs: only added names in RED_ROSTER. Red script: one appended block of 8 rows, none edited (114 → 122 rows).
- **envelope.rs:** only `///` lines change (control fires).
- **Granted test files:**
  - deputy_intake.rs D→K: the RULING 6 figure lines plus ONE `use`-line change (MAX_DEPUTY_EVIDENCE dropped); K→H: exactly `<a1>`'s eight lines.
  - deputy_props.rs: 54 added lines, each feeding the per-holder invariant (e) or the reach class.
  - deputy_admission.rs: one comment line.
- **BACKLOG:** D is a byte prefix of H; M0-OUTCOMES unchanged.
- **Protected lines and trees:** 30 protected lines are unchanged. The tree ids of crypto, audit, audit-host, daemon and apps are equal at D and H. The api_stability prefix sha matches `<lb>`.
- **Public surface:** my `\bpub\b` pattern over non-doc ± lines finds 0 (two planted controls: 2 hits). pub items: 185 at D, 185 at H, the same lists. No `unsafe`. check_proposal_shape, SessionChain::check and check_rules_4_to_7 are byte-identical at D and H.
- **Reach:** the record is read only by the three deciders (intake.rs:488, deputy_intake.rs:305, proposal.rs:357). ValidRoster is built only through validate_one. The daemon builds no intake.
- **Result: no N1.** One Note (the use line). The rest goes to the findings against the coordinator.

## (S) Suites — TESTED
| step | tree | seconds | result |
|---|---|---|---|
| T1 fmt / clippy -D warnings / roster+proto tests / list | Q/h → Q/th | 130 (05:13:12–05:15:22) | each step exit 0; 34 `test result` lines, **271 passed, 0 failed, 0 ignored**; the 12 added tests ok; 0 panics |
| T1d list at D | Q/d | 25 (08:38:51–08:39:16) | D 259 names, H 271. D minus H = empty (no test removed). H minus D = exactly the 12 added rn_* tests (control fires). |
| T2 audit + audit-host at H | Q/h → Q/th | 1505 (08:13:26–08:38:31, incl. build) | 57 result lines, **417 passed, 0 failed, 18 ignored** (release-only `#[ignore]` measurements, none in a lane file) |
The cargo warning "unused workspace dependency `rand_core`" appears at H and at D alike, and clippy exits 0: no finding.

## (A) `<a1>`'s item18 exception — TESTED, 05:15:59–05:23:52
| run | seconds | result |
|---|---|---|
| a18 probe, normal | 9 | `A18 253 admissions=2 kept=1 unkept=4 evidence_len=1`, ok |
| a18 under admissions_share_roster_store | 11 | same line; FAILED at :597 (H numbering) "a roster version was refused because of admissions: TooManyVersions" |
| row :130 by hand | 10 | RED (all four conditions + own compile line), :597:29, its own check |
| edge (252+2+1 = 255), normal / under the control | 8 / 8 | green / **green**: the row does not fire below the stored total |
| row :131 by hand | 7 | RED, :576 "more evidence was kept than the bound" |
Every `<a1>` figure is EQUAL: 253 held, 2 admissions, 1 kept, 4 unkept, a total of 256 ≥ MAX_VERSIONS (deputy.rs:1238-1242). The other two sums (254, 255) were checked by reading. My RED-rule program has three controls, and all fire.

## (R) Red rows — TESTED
Rows by hand, each in its own empty target, with its compile line in its own log (seconds): :161 6, :162 6, :163 27, :164 10, :165 22, :166 6, :167 8, :168 6, :57 17, :142 8, plus :130 and :131 from (A). **All RED**, each first panic on its test's own check of the row's property (table in STATUS :327-341).
WHOLE run (331 s, 06:01:29–06:07:00, exit 0):
- 122/122 RED; EQUIV 4 GREEN; release build refused; unknown name refused.
- Green run 264 = 271 − 7 proto.
- Q/c's sources and Cargo.lock are unchanged.
**Marker question:** 6 pairs of rows share a name and a target, and so one log; the AFTER-BLIND says 7. In each pair the second row's log has no compile line (a replayed banner). The script's RED rule accepts that: a Note against the script's rule (RULED 4). The lane's added pairs :161/:162 and :163/:164 are graded on my hand runs. **No N4.**

## (W2) W-2's counts — TESTED (head 11 s, base 11 s, qa tests 1 s)
- Both D and H print "396 cases, 84 approvals, 0 refused approvals, 18 reused-roster-id cases (12 refused as IdCarriedByRoster)".
- The counts by kind and state are identical, including removed_sign_key with_removal = 12 at both.
- The check-owned DQ3 tests stay green because their intake chain starts AT the removal version: exactly the stated limit (an empty record).
- No N3.

## (P) Release property — TESTED (H 177 s, D 108 s)
- All 5 seeds at H and 3 at D exit 0.
- Every D class is present at H with the same count. The only extra at H is the new class "evidence: a second holder forks after a first holder's pairs":
  - 10 / 12 / 28 at the committed seeds 0xD3B07E5EED000001 / 0x0BADC0DE20261120 / 0x5EED0000DE9A0003;
  - 33 / 25 at my seeds 0xA1612D6600A09C8F / 0xA41B9ED052C02EBF.
- Classes per seed: H 110/110/109; D 109/109/108.
- My base figures equal `<ls>`:38 (deterministic). **No N6.**
- **The lane's STATUS (`<ls>`:63) and its committed BACKLOG note give the new class as 12 / 10 / 10, and 28 / 14 at its own seeds.** Its classes per seed are 109/108/109 at the base and 110/109/110 at the head. Its own logs (prop_head_*.log) give 10 / 12 / 28 and 10 / 14, the same as my runs. The lane ran it right and copied it wrongly.

## (M) Mutants — TESTED (whole crate, `--no-fail-fast`, own empty target each)
| mutant (edit) | s | failing tests → first panic | expected | grade |
|---|---|---|---|---|
| PL-1 intake record test → `if false` | 119 | rn_a :78, rn_b :105, rn_f :266 | rn_a rn_b rn_f | KILLED |
| PL-2 record reset each apply | 122 | rn_c :151, rn_f :266 | rn_f | KILLED (rn_c explained: the deputy chain holds none) |
| PL-3 admit_view list without member.propose | 120 | rn_observer_list rn_b :469 | same | KILLED |
| X-1 Noise half of removed_key_seen dropped | 119 | rn_b, rn_c, rn_d, rn_f | rn_b, c/d 2nd twin, rn_f | KILLED |
| X-2 signing half dropped | 112 | rn_a, rn_c, rn_d, rn_f | rn_a, c/d 1st twin | KILLED (rn_f explained) |
| X-3 `||` → `&&` | 120 | rn_a, rn_b, rn_c, rn_d, rn_f | same | KILLED |
| X-4 keys stored crosswise | 123 | rn_a, rn_b, rn_c, rn_d, rn_f | rn_a rn_b | KILLED (the rest explained) |
| X-5 deputy checks sign twice | 128 | rn_c :151 (Noise), rn_f :277 | rn_c 2nd | KILLED |
| X-6 propose checks sign twice | 112 | rn_d :192 (Noise) | same | KILLED |
| X-7 starter record test before key-in-use | 118 | rn_f :386 | same | KILLED |
| X-8 per-holder bound dropped | 93 | item18 ×2 (:576, :711), deputy_props :511 (e), rn_evidence :133, :112 | same | KILLED |
| **X-9 (mine) lib.rs:1000 `for k in removed` → `.iter().take(1)`** | 181 | **none (264/0)** | survives | **SURVIVES, not EQUIVALENT → N2** |
| X-10 (mine) deputy record test before key-in-use | 118 | rn_f :407 | same | KILLED |
X-9 proof (input on which H and X-9 differ, written before the run):
- The input: one version removes v1 THEN v3. P proposes v3's signing twin and Noise twin at the starter's intake.
- Probe Q/prog/qa_x9_probe.rs (a QA file), in copies Q/hp and Q/x9p (diff = the X-9 hunk only), 6 s and 5 s.
- H: all four twins → `Err(CandidateRemoved)`.
- X-9: v3's twins → `Ok(ProposalId(0303…))`, `Ok(ProposalId(0404…))`; panic at qa_x9_probe.rs:43.
- check_transition (lib.rs:1047-1057) accepts any number of removals in one version. The (F) corpus never fires such a version (its remove op removes one per step), so neither the tests nor the differential reach it.

## (F) Differential — TESTED (head 392 s, base 394 s, plants 81/81/84 s; seeds: lane 0x31E4968BD55E2849, 0x2B9A34A9B8EB320D; mine 0x66F42BA257B76445, 0x0F5531AE46FE875F; pool of 64 generated in Q)
- **Setup:**
  - The harness was copied cmp-silent into Q/fd and Q/fh (and fpl1-3).
  - Noise control: the base at seed1 run twice is `cmp`-silent; the head twice is too.
  - My comparer: qcmp.py 8432dccac1e1… (rules in STATUS before the lane's comparer was opened).
- **Corrections, each with its controls:**
  - Correction 1 of R2 (directly invited carriers): qcmp_c1 efd6407d9aa1….
  - Instrument correction for MK3 (per-map holders): qcmp_c2 53966e339547….
  - ADDENDUM-1 Q6 ruling: qcmp_q6 6de3f87d2a0b….
  - ADDENDUM-1 correction 2 of R2 (index replay of the harness's pool draws): corr2_v1 bdbd5095bb76…. Its controls:
    - C2c holds in every seed;
    - C2b (the counter shifted by 1) breaks C2c in every seed;
    - C2a (a planted line) is not placed;
    - the rebuild agrees with elig=1 on every R2-left line.
    → Row 1 in every seed; no probe run needed.
  - Disclosed beside it, not graded: v2, which adds the harness's same-key-id exclusion, leaves 4 R2-left lines undecided. I grade on v1, which is how the addendum words the method.
- **Per seed (mine, final):**
| seed | (i) intake / propose / dintake | of propose (i): corr 1 / corr 2 | (i') NoFreeSeat | (ii) | (ii-b) | outside the classes | lane comparer: class_i / ii / ii_b, rc |
|---|---|---|---|---|---|---|---|
| 0x31E4… | 2274 / 5428 / 627 | 58 / 20 | 86 | 33 | 797 | **0** | 8435 / 181 / 616, 0 |
| 0x2B9A… | 2411 / 5039 / 572 | 74 / 15 | 70 | 18 | 875 | **0** | 8107 / 186 / 689, 0 |
| 0x66F4… | 2240 / 5025 / 648 | 51 / 25 | 48 | 12 | 829 | **0** | 7986 / 176 / 653, 0 |
| 0x0F55… | 2516 / 5804 / 667 | 80 / 38 | 49 | 10 | 812 | **0** | 9074 / 150 / 662, 0 |
- **Where the two comparers disagree:**
  - The (i') lines and the pool-wrap lines are class (i) for the lane. For me they are placed by ADDENDUM-1 (allowed).
  - (ii) vs (ii-b): the lane labels a line by the number of holders in the history; I label it by which pairs each side keeps. Both are allowed classes, so no grade moves.
- **Plants on my seed** (rc, mine / lane): PL-1 1 / 1 (2288 must-refuse); PL-2 1 / 1; PL-3 1 / 1 (3 `observer member.propose` admit lines). The unplanted head leaves 0 failures after placement.
- **Must-fire controls** (copies of seed1): K1–K5b, C1a/C1b and the Q6 `late` control fire on both comparers or on mine as the table in STATUS says.
- **Masks of the lane's comparer**, each shown by a control that the lane passes and mine fails (each a Note against the lane's evidence):
  - MK1: it trusts the harness's elig tag;
  - MK2: it accepts a base-later-check → CandidateRemoved line as (i);
  - MK3: it checks per-map values, not which holder;
  - MK4: it trusts the hist tag.
- **Input classes never fired:** a version removing two entries; `sign` lines; the deputy on a late chain; evidence with no holder or about an old holder.
- **No N3.**

## (W) Words — READ, with my runs
- **envelope.rs:50-57 and :106-107** against crates/coagent-audit/src/header.rs at H:
  - HeaderBody holds session_id :41, author :43, author_seq :45, ts :47, prev_hash :49, kind "type" :51-52, tiers :54, in that order; signed at :97; from_envelope :161-172.
  - Every covered and not-covered field the doc names is TRUE; "the header has no recipient field" TRUE; "this crate does neither" TRUE.
- **The absolute words:** 52 added lines with never/every/only/always/nothing/no+noun (Python; controls fire).
  - Code docs: lib.rs:456-461, :910, :995-996; deputy.rs:1335-1338, :1344. ROSTER.md: :178, :285, :304-306, :511, :577, :581, :640-650, :711-717. BACKLOG H:2280-2325.
  - Each is TRUE as scoped against the code at H: the refusal is scoped to "a device whose roster chain goes back to before the removal", and the open limits are listed in ROSTER.md :644-650 and five open BACKLOG entries.
  - lib.rs:456 "every entry this device's chain SAW removed" is TRUE at H. The probe shows both removals of one version recorded, but no lane test holds it: the N2 above.
  - The one false committed sentence is the BACKLOG ruling-9 note's figures (H:2320, "12 / 10 / 10"): wider/false, but it says nothing of protection → Minor (RULED 6). **No N5.**
- **`<lb>`'s landing lines against my figures:**
  - (i) TRUE: rows :161-:164 RED, rn_a/rn_b/rn_f green, PL-1/PL-2/X-1..X-4 killed. A two-device removal holds in code but has no test (N2). "The program does not use this yet … saves only the current list" TRUE (daemon store.rs:264-265, engine.rs:947; no intake built).
  - (ii) TRUE: row :165, rn_c, X-5 and X-10 killed.
  - (iii) TRUE: row :168, rn_evidence G2, X-8 killed.
  - The known limits (`:217`) are each TRUE: rn_e and the W2 DQ3 tests show the late-chain and direct-invite paths still accepted.
- **`<a1>`'s docs sentence** (ROSTER.md:715-717) and BACKLOG entry (H:2321-2325) are TRUE against my (A) figures.

## (G) Merge readiness — TESTED (tree A 131 s, 08:40:39–08:42:50; tree B 1239 s, 08:43:10–09:03:49)
- Trees by program: tree A = H merged with MG (MG not an ancestor of H; D is an ancestor of MG). Tree B = tree A merged with AN (AN not in MG; D is an ancestor of AN).
- Paths: D..MG 40, D..H 17, D..AN 21; each pair shares BACKLOG.md only.
- Q/mg has no remote. Tree proofs equal for base, h, m and an. A literal I corrected once: `base^{tree}` names no ref, so I read the root commit's tree.
- **Tree A:** merged with diff3; the only conflict is BACKLOG.md, one hunk with an empty base. Resolved (m's lines, then h's). Proofs PASS: no marker; subsequences; every line from a side; 2493 = 2447 + 46; all byte proofs. Both controls fail as they should.
- **Tree B:** the only conflict is BACKLOG.md, one end hunk with an empty base; AN's inner insertions merged by git. Resolved. Proofs PASS (2524 = 2311 + 213; byte proofs not applicable). Both controls fail as they should.
- Builds against: in tree A the roster builds against main's coagent-crypto (4 src files changed) and coagent-proto (handshake.rs). In tree B coagent-audit builds against the lane's roster.
- Tree A tests (Q/ga → Q/tga; compile lines name Q/ga for proto, crypto and roster): `-p coagent-roster -p coagent-proto -p coagent-crypto --no-fail-fast`, 37 Running, 40 `test result` lines, **355 passed, 0 failed, 0 ignored**, EXIT 0. No red to lay against (S).
- Tree B tests (Q/gb → Q/tgb; compile lines name Q/gb for proto, crypto, roster and audit): `-p coagent-roster -p coagent-audit --no-fail-fast`, 86 `test result` lines, **628 passed, 0 failed, 19 ignored** (release-only `#[ignore]` measurements), EXIT 0.
- Grade (RULED 5): no red in either tree; nothing graded. Logs and the resolver, proofs and controls are in evidence G/.

## (N) Names — TESTED (< 1 min)
- 54 needles, given on the command line only, over 1,504 added lines and 141 message lines. Planted text and binary controls both fire.
- One hit: my slug form "coding" inside the word "encoding" (BACKLOG, envelope.rs:52). A false hit.
- Id shapes: 0. **No N7.**

## Judgement of the AFTER-BLIND's section 6
- **(a) The record:** at all three deciders a chain that saw the removal refuses both twins (rows, mutants, differential). Paths that build a chain without the record: RosterChain::start and SessionChain::start_provisional, by design and documented. The one unguarded clause is "every entry a version removes" (X-9: right in code, no test) → N2.
- **(b) Nothing else moved:** the differential has 0 lines outside the classes after ADDENDUM-1. The no-holder case is unreachable in a normal build (rule 1 + GrantEpochNotNew clear the admissions), and the harness never makes it. W-2 is equal. The dependants are 417/0.
- **(c) The reds:** all RED by hand with own compile lines; the whole run green as a script. The marker question gives 6 pairs, a Note against the script's rule. Every `<a1>` figure is EQUAL.
- **(d) The words:** TRUE as scoped. One false figure (Minor). The landing lines hold, with the N2 test gap.
- **(e) Scope and public surface:** clean (no N1). My pattern and its two controls fire. `<lb>`'s own pattern misses a column-0 `pub` (confirmed by a run: it prints only the indented line).
- **(f) The lane's evidence:**
  - LOOSE figures confirmed by my runs are Notes: rows 6, 7, 8, 10, 15, 16, 18, 19, 20 (test counts, rows alone, suites, dependants, `<a1>` points).
  - Not confirmed: `<ls>`:63's reach figures → Major.
  - `<ls>`:168 "STOPs: None raised" contradicts its own STOP Q4 → Note.
- **(g) Merge:** see (G).

## Findings against the lane
| # | grade | where | finding | reproduction | fix |
|---|---|---|---|---|---|
| 1 | **Blocker (NO GO, N2)** | crates/coagent-roster/src/lib.rs:1000 (tests: rn_removed_keys.rs) | No test checks that EVERY entry a version removes enters the record: X-9 (`removed.iter().take(1)`) passes all 264 roster tests, and on a two-removal version it accepts the second device's twins | copy H, apply X-9, add evidence M/qa_x9_probe.rs as tests/, `cargo test -p coagent-roster --test qa_x9_probe -- --nocapture` (H passes; X-9 fails at :43) | add a test (and a red row if wanted) where ONE version removes two members, asserting CandidateRemoved for both members' signing- and Noise-key twins at the starter's intake, the deputy's intake and `propose` |
| 2 | Major | `<ls>`:63 | The new reach class is given as 12/10/10 (28/14 at the lane's seeds), and classes per seed as base 109/108/109, head 110/109/110. Measured: 10/12/28 (10/14); base 109/109/108, head 110/110/109 | `COAGENT_DEPUTY_PROP_CASES=1024 COAGENT_DEPUTY_PROP_SEED=0xD3B07E5EED000001 cargo test -p coagent-roster --release --test deputy_props -- --nocapture` (and the other seeds; evidence P/) | correct the figures from the logs |
| 3 | Minor | BACKLOG.md:2320 (ruling-9 note) | the same false "12 / 10 / 10" in a committed sentence | as #2 | correct the figures |
| 4 | Note | crates/coagent-roster/tests/deputy_intake.rs:14-15 | a `use` line changed outside RULING 6's grant (forced by clippy once the constant left the figure lines) | `git diff D K -- …deputy_intake.rs` | none needed; record it |
| 5 | Note | `<ls>`:168 | "STOPs: None raised" contradicts `<ls>`:108-119 (STOP Q4) | read | correct the line |
| 6 | Note | `<ls>` run table rows 6, 7, 8, 10, 15, 16, 18, 19, 20 | LOOSE (a tree that is no commit, overlap, unnamed logs, replayed banners); each confirmed by my fresh run | STATUS run table | name logs; run on commits; one heavy run at a time |
| 7 | Note | scripts/red-controls-roster.sh RED rule (:187-198) | a row whose log is a replayed banner (no compile line) counts RED; 6 name+target pairs share one log (2 of them added by this lane: :161/:162, :163/:164) | red_whole/ logs | give each row its own log name; require a compile line |
| 8 | Note ×4 | the lane's compare.py | masks MK1–MK4 (tag trust; base-later-check as (i); holder identity unchecked; hist tag trusted) | evidence F/controls_lane.txt | compare from inputs; check per-map holders |
| 9 | Note | the lane's harness rn_diff.rs | records no drawn identity (the pool wraps at 64), never removes two entries in one version, never makes a no-holder conflict | F/fire_table.txt | record each candidate's identity; add a multi-removal op |

## Findings against the coordinator (never grades)
1. `<lb>` section 6's `pub` grep misses a `pub` at column 0. Confirmed by a run.
2. `<lb>` section 6 lacks class (ii-b), as ruled.
3. RULING 6 missed row :130 (`<a1>` was needed).
4. `<a1>` was acted on before its file existed (born 03:45:05; the lane's runs began 03:44:40) and on a tree that is no commit.
5. The check brief's literal "`<a1>` :502 old text count == 1" fails: there are 2 occurrences, at :502 and :638.
6. RULING 6 allowed no `use`-line edit, but clippy -D warnings forces one.
7. Roster tests DO open files (the crate's own src, and QA_PIN_IN): harmless, but not as the brief read it.
8. `<lb>` A2 (:64) "every input the base refused keeps the base's error" and `:163` "base accepted" are false for the checks after the record test (ADDENDUM-1 Q6).
9. AN inserts inside BACKLOG.md (not append-only), so tree B's byte proofs cannot hold.
10. The AFTER-BLIND §4 says 7 shared-log pairs; there are 6.
11. The check brief's (G) literal `rev-parse 'base^{tree}'` names no ref.
12. AFTER-BLIND row 4 / `<ls>`:37's "110 classes each" at D.

## Own deviations (said)
- A bare `cd` (always inside Q or /tmp, a no-op) at 05:00, 05:16 and twice around 06:3x.
- (F): my comparer judged the real outputs before the must-fire controls ran. The (i') counts were printed about a minute before the Q6 control ran.
- Three STATUS times were typed, not read (corrected in STATUS).

## Merge readiness
Not ready: NO GO on N2 (finding 1). Both trial merges are otherwise clean except BACKLOG.md's append conflict (empty base, resolved by program with proofs), and both merged trees pass. Once the lane adds the two-removal test, the merge-in addendum must re-run: the lane's new test, and X-9 against it (it must then be killed); the roster suite and the red script whole at the new head; trees A and B against main and audit-notes as they then stand (main moved from fc59c31 to 1d4f136 during this check); and the BACKLOG resolution with its proofs. It must also correct `<ls>`:63 and the BACKLOG note's figures.

## For the owner, in plain words
- **What changed for you:**
  - Another member can no longer propose someone you removed back in under a new channel key or a new signing key, on a computer that saw the removal. Your deputy's computer refuses the same.
  - If your deputy is caught telling two stories, the proof about each deputy is kept, so one deputy can no longer crowd out the proof about another.
  - I measured all three, and they hold.
- **What stops it going in today:** one case has no test. When you remove two people in one change, the code does record both (I checked by running it), but no test would notice if a later change recorded only the first. Adding that one test is the fix.
- **Still not protected:**
  - you can bring a removed person back yourself;
  - someone with all-new keys is not recognisable;
  - an altered deputy, or a deputy or computer that joined after the removal, can still let a removed person back under a new channel key, and the others accept it;
  - today's program saves only the current list, so after every restart it no longer knows old keys.
- **What nobody has seen:** the program itself does not use this refusal yet. Only the roster code and its tests do.

## What was NOT checked
- The daemon's tests and any daemon run; Windows; the desktop app; `scripts/check.sh`; anything landing on `main` after (G)'s read at 08:19:41.
- Checks 9 and 10 at both intakes: never fired. This includes the `crowded` count difference at intake.rs:538-555, reasoned only.
- The deputy's (i') lines: none fired.
- Lines placed by correction 2 rest on an index replay; the keys themselves were not compared.
- The 18 ignored release-only dependant tests.
- The no-holder evidence case at run time (unreachable in a normal build; reasoned).
- A version removing two entries in the differential (the harness never makes one).

## Q's size and what a restart would need
`du -sh /private/tmp/qro-846fcbc` = 8.0G /private/tmp/qro-846fcbc (read at 09:04:26, after every run).
A restart emptying /private/tmp loses Q. The evidence folder keeps every log and table I graded on. The (F) outputs are kept only as sha256 and size, so (F) would need re-running (harness, both trees, 4 seeds, plants) and ADDENDUM-1's method re-applied to the new outputs. The X-9 probe, (M), (A), (R), (P), (W2), (S) and (G) would need re-running only if their results had to be shown again.
