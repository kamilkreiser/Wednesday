# ROSTER-NOTES: second reader's findings (2026-12-11)

Text under read: `B/2026-12-11_coagent_ROSTER-NOTES_brief_DRAFT.md` (59,318 bytes). Base: `git ls-remote origin main` read `d3f9f3fcc06c6a77828f3a506d6f3674ecfc266c` (RAN, 2026-12-11), the base the draft names. Product code read only with `git show d3f9f3f:<path>` and `git grep`. Every `path:line` below is at `d3f9f3f`. The reader did not write the draft.

## A. The coordinator's first question: does the ground for superseding the 2026-11-17 ruling hold?

The 2026-11-17 ruling and its reasons, read where they are written: M3 ROSTER addendum 3 item 7 (`B/2026-11-17_coagent_M3_ROSTER_ADDENDUM-3_gate_return.md:30`): "do not try to close it in this crate. … the system knows keys, not people, and the starter's approval is the control. So: keep the key-id rule as it is"; the same addendum's §2 (`:44`): "Not changing the `Removed` type, `Member::new`, `RosterBody`, … or any other crate". `STATUS_M3_ROSTER.md:217-220` (DQ3): "closing it means refusing any key of any removed entry, which needs the removed entries' keys, which the roster does not keep"; `:525-526`: the card question "needs removed entries to keep their signing key: a change to the `Removed` type, which the audit crate imports". BACKLOG at main `:520-524` (body, READ): "closing it needs a design decision (keep removed keys, or refuse at the starter's intake from the daemon's records)". So the written reasons were (1) the fix needed a public type change the audit crate imports and (2) keys, not people, with the starter's approval as the control. A private record removes reason (1); reason (2) still describes the result (the new refusal is by keys, and the starter's direct path stays open, RULING 2). **The ground holds, with three conditions written into the rulings (A2/A3 order; the owner sentences; two BACKLOG entries).**

**(a) Is the record invisible to every other crate and to wire and stored forms? YES, except `Debug` text.**
- Type: `ValidRoster` is `#[derive(Debug, Clone)]` only (`crates/coagent-roster/src/lib.rs:446-456`): no serde derive, no `PartialEq`. So it has no wire or stored form and cannot be compared with `==` anywhere.
- Built: one struct literal, in `validate_one` (`lib.rs:603-610`). Every other `ValidRoster` comes from it: `RosterChain::start` (`lib.rs:898`), `RosterChain::apply_with_report` (`lib.rs:931`, then `self.current = valid` at `:983`), `SessionChain::start_provisional` (`crates/coagent-roster/src/deputy.rs:1124`, then a `RosterChain` literal). Mutated in place: `check_first_roster_proposals` (`lib.rs:835`), the `unchecked` carry (`lib.rs:968-974`).
- Cloned: `MemberView::build` (`deputy.rs:876`), roster tests (`tests/api_stability.rs:167`, `tests/prop_common/mod.rs:116-121`, `tests/qa_r3_m3/qa_r3.rs:298`), audit `bundle.rs:780`, `:783` (a `Vec<ValidRoster>` of each applied version), audit `session.rs:1637` (`checkpoint_now`), audit tests `tests/common/mod.rs:124`.
- Stored (in memory only): `RosterChain.current` (`lib.rs:882`), `MemberView.roster` (`deputy.rs:861`), audit `SessionAudit.roster` and `.roster_check` (both `RosterChain`, `crates/coagent-audit/src/session.rs:176`, `:184`), daemon `Sess.chain` (`crates/coagent-daemon/src/engine.rs:271`). The audit crate's `RosterHistory` copies only member keys and devices out of each version (`crates/coagent-audit/src/history.rs:51-58`).
- Persisted: only `SignedRoster` (daemon `SessionRecord.roster`, `crates/coagent-daemon/src/store.rs:264-265`; audit `Record::Roster`, `session.rs:355-358`).
- Compared: never by value (no `PartialEq`). By `Debug` text in one place: `crates/coagent-audit/tests/fix_r5m2_roster_check_first.rs:178` (`format!("{:?}", v.roster())`), used only to compare one object before and after a call (`:310-336`, `:378-396`, `:453-459`); the audit crate's live chain and its second chain are both replayed from the same first stored version (`session.rs:301`, `:361-366`, `:1486-1495`, swap at `:1475`), so their records agree. No `Debug` text of a roster type is pinned anywhere (search of `{:?}` uses with `chain|roster|current()|view()` across `crates`, RAN; the hits are failure messages and that one snapshot).
- Control searches: `git grep -n ValidRoster d3f9f3f -- crates` (RAN): 20 files, all listed above or roster tests; the daemon names `RosterChain` (8 hits in `engine.rs`) and never `ValidRoster` (0 hits in `crates/coagent-daemon/src`, control: `RosterChain` 8); audit-host 0 (control: `.apply(` many hits, all the host's own `apply`).

**(b) After a restart, or on any path that rebuilds a roster from stored versions, is the record rebuilt? Only when the replay starts at or before the version that held the removed entry. The daemon's restart does not.**
- The record lives only in memory and is rebuilt by replay: `RosterChain::start(first)` then `apply` of each later version. The removed entry's keys are in the version before the removal (the HELD version, `check_transition`'s `cur`, `lib.rs:996`, `:1008-1018`), so a replay from version 1 rebuilds it completely; a replay from any later version loses every removal before that version.
- Audit: `SessionAudit::resume` replays from the first stored roster version (`session.rs:355-366`); `rebuild_roster` likewise (`:1486-1495`). Complete for what that member stored.
- Daemon: the session is created at version 1 (`engine.rs:2697-2711`), but the saved record holds ONE version, "The current signed roster" (`store.rs:264-265`), and a restart starts the chain from it (`engine.rs:947`). So after any restart the daemon's chain has an EMPTY record. At `d3f9f3f` this costs nothing yet: the daemon never applies a later roster version (0 hits of `chain.apply|apply_with_report|apply_roster` in `engine.rs`; control `chain.current()` 7 hits) and builds neither intake (0 hits of `ProposalIntake|DeputyIntake|SessionChain` in `crates/coagent-daemon/src`; control `RosterChain` 8). But the draft's RULING 1 (c) says "an honest starter whose chain began at version 1 (the daemon starts it there today …)": true at creation, false after a restart; and the landing line (i) "your computer refuses it before you are asked" is false as worded for the product once the daemon carries removals, unless its save changes. The draft's headline limits do name "a starter whose chain was restarted from a later version" and its NOT ESTABLISHED names the restart; what is missing is that today's save makes EVERY restart such a chain. Fixed by REPLACE 5, 21, 23 and the BACKLOG entry of REPLACE 18.

**(c) Can the record make two honest parties disagree about a roster's validity? NO.** It is read only by three local deciders before anything is signed: the starter's intake `receive` (`crates/coagent-roster/src/intake.rs:453-480`), the deputy's intake `receive` (`crates/coagent-roster/src/deputy_intake.rs:278-299`) and `propose` (`crates/coagent-roster/src/proposal.rs:316-361`). Validity is decided by `validate_one` / `validate_body` / `check_transition` (`lib.rs:593-611`, `:643-747`, `:992-1081`) and admissions by rules 1 to 7 (`deputy.rs:1380-1530`); Item A5 leaves all of them byte for byte, and none would read the record. A refusal at an intake produces nothing another party sees. So a joiner and an old member still decide every version and every admission alike; no fork risk. One path the draft does not list, and which is not a disagreement but is a hole in the headline: an honest deputy whose chain began after the removal (empty record) can admit the removed device under a new Noise key; every member accepts it (rule 5 is key id only, `deputy.rs:1469-1474`); the starter's own `settle` keeps it by default (`deputy.rs:319-371`, kept people are pushed without any record check). So the starter's computer, which saw the removal, still lets the twin back in through that path. It must be stated as a limit (REPLACE 5, 25, 18).

**(d) Does `qa_r2_m3/qa_r2.rs:362-365` stay green for the reason the draft gives? YES.** Its intake comes from `intake(&v[0], &r3)` (`tests/qa_r2_m3/qa_r2.rs:331`), whose roster is `RosterChain::start(…, r)` at `r3` itself (`tests/prop_common/mod.rs:116-128`; `qa_r2_m3/prop_common/mod.rs` is a 3-line re-export of it). `r3` is the version that removes G, so that chain never applied the removal and its record is empty; `receive` accepts the twin as today. A SECOND check-owned test the draft does not name rests on the same reasoning and also stays green: `tests/qa_gate_m3/qa_gate.rs:570` `qa_dq3_removed_signing_key_comes_back_through_a_proposal`, intake `intake(&v[0], &r3)` at `:580`, and it unwraps the answer at `:585` (a refusal would panic). The protected property `tests/gate_return_a3.rs:286-345` builds its intake the same way (`:340`, `intake(&v[0], &cur)` with `cur` the removal version). REPLACE 6 adds the second test to Item 0.

## B. Findings, in order of weight

1. **STOP for certain: Item D turns a check-owned protected test red.** `crates/coagent-roster/tests/qa_settle_gate_rs/qa_settle_gate.rs:392` (protected, sha256 `33d86749…`, in the draft's own list) asserts, for a kept entry built by `settle`, `e.proposal.is_none()` is `true`. Item D makes it carry a record, so that assertion fails. Two builder tests assert the same and are not in OWNED: `tests/settle.rs:430` (`r2_a_kept_persons_entry_…_with_no_record`, "a kept entry carries a proposal record") and `tests/deputy_admission.rs:1016` (`item11_…`, through `next_keeping`; OWNED allows only an appended test and a comment line there). Section 5's `STOP Q3` covers "beyond RULINGS 6 and 8", so the seat would stop at Item D. W-1 to W-12 do not mention any of the three. Narrowest honest alternative: Item D OUT of this lane, BACKLOG `:920` left open with an appended note naming the three assertions (REPLACE 13, 16, 17, 18, 19, 20, 22, 24; RULING 7 in REPLACE 28). If the coordinator wants Item D built, it needs an explicit exception for the check-owned file, which past rounds have never given.
   Item 7's other claim, "cannot make `settle` fail": REASONED true at `d3f9f3f`, moot now. Rule 6 with ROSTER-SETTLE's R1 forces an admission's proposal to name the current version and its hash (`deputy.rs:1503-1508`), from a roster guest (`:1491-1497`), signed (`:1510-1515`), role not raised (rule 7), key id not removed (`:1470`); so `check_added_proposal` (`lib.rs:1086-1111`) and `check_proposal_shape` (`lib.rs:751-791`) pass for a kept record except `DuplicateProposalId`, which the collision rule handles.
2. **The landing line (i) and RULING 1 (c) over-claim the daemon (see A(b)).** `engine.rs:947` with `store.rs:264-265`. Not a STOP; the owner would be told something false. REPLACE 21, 23.
3. **Unlisted limit: honest late-joined deputy plus `settle` keep-all (see A(c)).** REPLACE 5, 25, 18.
4. **STOP at Final: A2 and A3 put the record test BEFORE the key-in-use tests, which moves errors on inputs the base already refused.** A device removed and then re-invited directly by the starter under the same keys is a current member AND its keys are in the record. A guest's proposal of that device's signing key with a fresh Noise key is `CandidateSignKeyInUse` at base (`intake.rs:463-470`); with the draft's order it becomes `CandidateRemoved`. The same at the deputy's intake (`CandidateKeyInUse`, `deputy_intake.rs:288-299`, becomes `CandidateRemoved`). Section 6 allows only class (i) "base accepted, head `CandidateRemoved`", so the seat's own differential fails if the generator reaches that shape (it generates "removals, invites … member twins / removed twins"). Fix: place the record test after `intake.rs:480` and after `deputy_intake.rs:299`; then every base refusal keeps its error and class (i) is exact (REPLACE 8, 9, 10). `propose` has no key-in-use test, so A4 is unchanged.
5. **STOP Q4 likely: Item C names one `item18` test; there are two, and the red variant must keep every pair.** `tests/deputy_intake.rs:489` (row `red-controls-roster.sh:131`; asserts `:576-586`, `:606`) and `tests/deputy_intake.rs:626` `item18_with_every_deputy_compartment_full_the_starters_intake_works_with_the_grant_standing` (no row; asserts `(2, MAX_DEPUTY_EVIDENCE, 1)` at `:711-714` and `MAX_DEPUTY_EVIDENCE` at `:741`). Both fill the compartment with five forks by ONE holder (`v[1]`, `:541-566`, `:677-702`), so both move to kept 1, unkept 4. And if the rebuilt `evidence_unbounded` only lifts the count of holders, the one-holder case keeps 1 under the red and row `:131` turns NOT-RED. The red must keep every pair. The rows match by `grep -qF -- "$text"` on the test's log (`scripts/red-controls-roster.sh:182-183`), so the texts "more evidence was kept than the bound" and "invariant (e)" must stay word for word. REPLACE 12.
6. **A1's `pub(crate)` allowance contradicts section 6's invariant and is not needed.** `grep -E '^[-+][^-+].*\bpub\b'` matches a `pub(crate)` line, so the allowed accessor would fail the invariant. None is needed: `intake`, `deputy_intake`, `proposal` are child modules of the crate root (`lib.rs:35-38`) and already read its private items (`deputy.rs:48-49` imports the private `validate_one`, `check_first_roster_proposals`; `deputy.rs:878-879` reads `roster.by_slot`, `roster.by_key`). REPLACE 7, 26; RULING 10 says no `pub(crate)` either.
7. **Item B's table cannot prove what it promises as listed.** It names "`NOT_PROVISIONAL` and `ADMIT…` lists of `deputy.rs`": there is no `ADMIT…` list (`deputy.rs` consts, RAN: `ADMISSION_LABEL`, `ADMISSION_HASH_LABEL`, `VIEW_LABEL`, `MAX_ADMISSION_BYTES`, `MAX_DEPUTY_EVIDENCE`, `MAX_DROPPED_KEYS`, `MAX_ADDED_AT`, `NOT_PROVISIONAL` at `:1591-1597`). Its sender axis "member, non-member" leaves out the starter and the grant holder, whose branches decide `roster.update`, `session.end`, `member.propose.result`, `deputy.admission` (`lib.rs:1159-1171`, `deputy.rs:1636-1649`). REPLACE 11.
8. **Item F's sentence is true as far as it goes but reads as more.** The header body is `session_id, author, author_seq, ts, prev_hash, type, tiers` (`crates/coagent-audit/src/header.rs:3-6`, `HeaderBody` at `:39`, signed at `:96-97` in `AuditDomain::Header`, rebuilt from an envelope at `:161-174`). Besides `to`, `seq`, `ack`, `id`, the signature does not cover `v`, `roster_v`, `re`, `crit` or `body` (the body's tiers only as the salted hashes in `chain.tiers`, `crates/coagent-proto/src/envelope.rs:55-75`). And nothing at `d3f9f3f` produces it: the daemon's drafts carry `sig: None` (`engine.rs:2762`, `:3456`); the only reader is `SignedHeader::from_envelope`. "Produced and checked by the daemon's audit layer" is the plan, not the code. REPLACE 15.
9. **Item 0 (5) misses the second check-owned DQ3 test** (`qa_gate.rs:570`; see A(d)). REPLACE 6.
10. Small citations: `item13_a_key_both_member_and_admitted_…` is at `tests/deputy_admission.rs:1130`, its `restamp(b)` at `:1138` (the draft says `:1135-1139`, REPLACE 14); `start_provisional`'s `validate_one` call is at `deputy.rs:1124` (the draft's `:1116-1135` range holds it).

**Checked and TRUE at `d3f9f3f` (RAN unless marked):** every BACKLOG line and quote of section 1 (`:229-232`, `:345-349`, `:520-524`, `:679-683`, `:694-699`, `:700-704`, `:920-924`, `:925-929`, `:930-934`, `:940-944`; 2267 lines); `ROWS` 114 and `EQUIV` 4 (`scripts/red-controls-roster.sh:24-159`, `:163-173`; 118 quoted rows); rows `:40`, `:57`, `:60-62`, `:73` (`propose_removed_ok`), `:111`, `:131`, `:142`; protected sha256 spot-checked for five files (`qa_settle_gate_rs/qa_settle_gate.rs`, `qa_r2_m3/qa_r2.rs`, `qa_gate_m3/qa_gate.rs`, `gate_return_a3.rs`, `scripts/red-controls-core.sh`), all equal to the draft; `api_stability.rs` 218 lines, `head -218` sha256 `c5d8ee6b…`; `envelope.rs` sha256 `4be8fb31…`, its `sig` docs at `:50-51` and `:100`; W-3's struct literals (5 `Removed {`, 6 `RosterBody {` literals outside the roster crate); the crate's last commit `16e83fb` 2026-11-20 20:27; `lib.rs` `:84`, `:447-456`, `:593-611`, `:776-785`, `:967-973`, `:1008-1018`, `:1146-1155`; `intake.rs:5-8`, `:122-123`, `:453-480`; `deputy_intake.rs:86-87`, `:282-284`; `proposal.rs:304-305`, `:316-351`; `deputy.rs:62-64`, `:319-371`, `:447-483`, `:1328-1340`, `:1469-1474`, `:1621-1628`; `build.rs:1-11`, `:72`; `docs/ROSTER.md:178`, `:285`, `:303-305`, `:422`, `:438`, `:570`, `:626`. The standing rules of section 5 match the model `B/2026-11-29_coagent_GATE-BIND_brief.md:159-171` with only the changes GATING RULES COPIED lists (READ side by side; not byte-compared by program). Item E's claims about `settle` on `item13`'s body: REASONED true (keep-all pushes v4 a second time, `DuplicateKey` at `lib.rs:693-695`; keep-none records the drop).

## C. Replace blocks

### REPLACE 1 (the header: the rulings now bind)
<<<OLD
DRAFT by an in-session drafter, 2026-12-11; nothing here is ruled until the coordinator's section RULED BY THE COORDINATOR is added at the end. Where the body says "RULING n", read that ruling; until it exists the drafter's recommendation in section 8 is NOT an instruction.
OLD>>>
<<<NEW
Drafted by an in-session drafter, 2026-12-11, and read by a second reader. The coordinator's rulings on the drafter's twelve points are the last section, RULED BY THE COORDINATOR, numbered as the drafter numbered them; they bind, and where a line of the body differs from a ruling, the ruling wins. Item D is OUT of this lane (RULING 7). Where the body says "RULING n", read that ruling.
NEW>>>

### REPLACE 2 (the headline is now ruled)
<<<OLD
**Headline promise (as recommended in section 8; the coordinator may narrow it):**
OLD>>>
<<<NEW
**Headline promise (as ruled in RULED BY THE COORDINATOR):**
NEW>>>

### REPLACE 3 (Item D is out: no kept record in the promise)
<<<OLD
, a kept person keeps the signed record of who proposed them, and test `item13` has its starter-side companion;
OLD>>>
<<<NEW
, and test `item13` has its starter-side companion;
NEW>>>

### REPLACE 4 (the same, in the "nothing else" sentence)
<<<OLD
Nothing a roster without a removal, a grant or a kept person does changes by a byte.
OLD>>>
<<<NEW
Nothing a roster without a removal or a grant does changes by a byte (Item D is out, RULING 7: kept entries are built exactly as at base).
NEW>>>

### REPLACE 5 (two limits the draft does not state: the daemon's restart, and an honest late-joined deputy plus `settle`)
<<<OLD
and a chain started after the removal (a joiner, or a starter whose chain was restarted from a later version) does not know the removed keys.
OLD>>>
<<<NEW
and a chain started after the removal (a joiner, or a starter whose chain was restarted from a later version) does not know the removed keys. At `d3f9f3f` the daemon saves only "The current signed roster" (`crates/coagent-daemon/src/store.rs:264-265`) and a restart starts its chain from that one version (`crates/coagent-daemon/src/engine.rs:947`), so once the daemon carries removals EVERY restart of the starter's computer gives such a chain, unless that save changes (BACKLOG, Item G); at `d3f9f3f` the daemon never applies a later roster version and builds neither intake, so no product path uses the record yet. And an HONEST deputy whose chain began after the removal can admit the removed device under a new Noise key (its record is empty); every member accepts it (rule 5 is key id only, `crates/coagent-roster/src/deputy.rs:1469-1474`), and the starter's `settle` keeps it by default (`deputy.rs:319-371`: kept people are not checked against the record). This lane closes neither path.
NEW>>>

### REPLACE 6 (Item 0: the second check-owned DQ3 test, which stays green for the same reason)
<<<OLD
Same for `qa_r2_m3/qa_r2.rs::r2_f2_candidate_variants`: confirm by hand that its intake's chain starts at `r3` (the drafter's reading of `prop_common/mod.rs:116-128`).
OLD>>>
<<<NEW
Same for `qa_r2_m3/qa_r2.rs::r2_f2_candidate_variants`: confirm by hand that its intake's chain starts at `r3` (the drafter's reading of `prop_common/mod.rs:116-128`). Same for the check-owned `qa_gate_m3/qa_gate.rs::qa_dq3_removed_signing_key_comes_back_through_a_proposal` (`:570`; intake `intake(&v[0], &r3)` at `:580`; it unwraps the intake's answer at `:585`, so a refusal there panics): its chain also starts at the removal version, so its record is empty and it stays green [second reader's reading].
NEW>>>

### REPLACE 7 (A1: no crate-private accessor is needed, and one would trip section 6's `pub` grep)
<<<OLD
never `pub`, never `pub(crate)` outside `lib.rs`, `intake.rs`, `deputy_intake.rs`, `proposal.rs`)
OLD>>>
<<<NEW
never `pub` and never `pub(crate)`: `intake`, `deputy_intake` and `proposal` are child modules of the crate root (`lib.rs:35-38`) and read a private field of `ValidRoster` directly, as `deputy.rs:878-879` already reads `roster.by_slot` and `roster.by_key`; a `pub(crate)` line would also hit section 6's `pub` grep)
NEW>>>

### REPLACE 8 (A2: put the record test AFTER the key-in-use tests, so every input the base refused keeps its error)
<<<OLD
Same order: before the member-key checks (`:461-480`), so the first failure still decides.
OLD>>>
<<<NEW
Placed AFTER the member-key checks (after `:480`), not before: a device removed and then re-invited directly under the same keys is a current member AND in the record, and a twin of it (its signing key, a fresh Noise key) is `CandidateSignKeyInUse` at base (`:463-470`); it must stay so. With this order every input the base refused keeps the base's error, and only inputs the base accepted change, which is section 6's class (i) exactly.
NEW>>>

### REPLACE 9 (A3: the same order at the deputy's intake)
<<<OLD
- **A3. The deputy's intake.** `deputy_intake.rs:282-284`: the same test, the EXISTING `DeputyIntakeError::CandidateRemoved` (`:86-87`, doc changes from "(key id only)").
OLD>>>
<<<NEW
- **A3. The deputy's intake.** `deputy_intake.rs:282-284` is the key-id test; the record test goes AFTER the key-in-use test (`:288-299`), for the reason of A2 (at base a twin of a re-invited device is `CandidateKeyInUse` and stays so), with the EXISTING `DeputyIntakeError::CandidateRemoved` (`:86-87`, doc changes from "(key id only)").
NEW>>>

### REPLACE 10 (A6 (f): the test of A2's order)
<<<OLD
(it is a member: `CandidateIsMember` decides first, as today);
OLD>>>
<<<NEW
(it is a member: `CandidateIsMember` decides first, as today); and a twin of that re-invited device (its signing key with a fresh Noise key, and its Noise key with a fresh signing key) is refused `CandidateSignKeyInUse` / `CandidateNoiseKeyInUse` at the starter's intake and `CandidateKeyInUse` at the deputy's, as at base, never `CandidateRemoved` (A2 and A3's order);
NEW>>>

### REPLACE 11 (Item B: there is no `ADMIT…` list, and the senders must include the starter and the grant holder)
<<<OLD
every kind named in `NOT_PROVISIONAL` and `ADMIT…` lists of `deputy.rs`, three unknown kinds) × role (guest, observer, provisional guest, provisional observer) × sender (member, non-member)
OLD>>>
<<<NEW
every kind named in `NOT_PROVISIONAL` (`deputy.rs:1591-1597`; `deputy.rs` has no other list of kinds), three unknown kinds) × sender (the starter, the grant holder, a guest member, an observer member, a provisional guest, a provisional observer, a non-member; `admit` sees a provisional sender as a non-member), on a roster with a grant and on one without
NEW>>>

### REPLACE 12 (Item C: two `item18` tests change, and the red must keep every pair)
<<<OLD
- Existing guards: `deputy_intake.rs::item18_…` (row `red-controls-roster.sh:131`) and the property invariant (e) (`deputy_props.rs`, row `:142`) are rewritten to the per-holder bound KEEPING their failure texts ("more evidence was kept than the bound", "invariant (e)") so both existing rows stay red under `evidence_unbounded` unedited [DR]; item18's expected count changes only as RULING 6 allows.
OLD>>>
<<<NEW
- Existing guards: TWO `item18` tests fill the compartment with five forks by ONE holder (`v[1]`): `tests/deputy_intake.rs:489` `item18_a_roster_version_and_the_starters_intake_work_with_every_deputy_compartment_full` (row `red-controls-roster.sh:131`; asserts at `:576-586` and `:606`) and `tests/deputy_intake.rs:626` `item18_with_every_deputy_compartment_full_the_starters_intake_works_with_the_grant_standing` (no row; asserts `(2, MAX_DEPUTY_EVIDENCE, 1)` at `:711-714` and `MAX_DEPUTY_EVIDENCE` at `:741`). Under the per-holder bound both expect kept 1, unkept 4 (RULING 6); nothing else in either test changes, and the failure text "more evidence was kept than the bound" stays word for word. The property invariant (e) (`deputy_props.rs`, row `:142`) is rewritten to the per-holder bound with every message still beginning "invariant (e)". The rows match by `grep -qF` of that text in the test's log (`scripts/red-controls-roster.sh:182-183`), so both existing rows stay red unedited ONLY IF the rebuilt `evidence_unbounded` keeps EVERY pair (it lifts the one-per-holder rule AND the holder count); a red that lifts only the holder count keeps 1 in the one-holder case and row `:131` turns NOT-RED.
NEW>>>

### REPLACE 13 (Item D is out of this lane)
<<<OLD
### Item D. A kept person keeps the signed record of who proposed them (B:920, note 14 C-3; RULING 7 as recommended)
OLD>>>
<<<NEW
### Item D. OUT OF THIS LANE (RULING 7). Build nothing in this item: the check-owned, protected `tests/qa_settle_gate_rs/qa_settle_gate.rs:392` asserts that a kept entry built by `settle` carries no proposal record, as do `tests/settle.rs:430` and `tests/deputy_admission.rs:1016`. The text below is kept only as the record of what a later round would build. (Was: a kept person keeps the signed record of who proposed them, B:920, note 14 C-3.)
NEW>>>

### REPLACE 14 (Item E: `item13`'s line at the base)
<<<OLD
(`:1135-1139` per the check, N-4)
OLD>>>
<<<NEW
(`:1130`, its `restamp(b)` at `:1138`, at `d3f9f3f`; the check's N-4)
NEW>>>

### REPLACE 15 (Item F: name what the signature does not cover, and that nothing produces it yet)
<<<OLD
becomes, in substance: for audit-class types this is the author's event-header signature made by the audit layer (`coagent-audit` `header.rs`: over the canonical header body `session_id, author, author_seq, ts, prev_hash, type, tiers`, `header.rs:1-6`, `:161-173`), the same for every recipient, so it covers none of the per-recipient fields (`to`, `seq`, `ack`, `id`); produced and checked by the daemon's audit layer, not by this crate.
OLD>>>
<<<NEW
becomes, in substance: for audit-class types this is the author's event-header signature of the audit layer (`coagent-audit` `header.rs`: in that crate's header domain, over the canonical header body `session_id`, author (= `from`), `chain.author_seq`, `ts`, `chain.prev_hash`, `type`, `chain.tiers`; `header.rs:3-6`, `HeaderBody` at `:39`, signed at `:96-97`, rebuilt from an envelope by `SignedHeader::from_envelope` at `:161-174`). The header has no recipient field, so the signature is the same in every recipient's copy and covers none of `id`, `to`, `seq`, `ack`; it also does not cover `v`, `roster_v`, `re`, `crit` or `body` (the disclosure tiers are covered only as the salted hashes in `chain.tiers`). The audit layer makes and checks it; this crate does neither. (At `d3f9f3f` no code yet puts it in an envelope: the daemon's drafts carry `sig: None`, `crates/coagent-daemon/src/engine.rs:2762`, `:3456`; the sentence describes what the field is for and must not say it is produced today.)
NEW>>>

### REPLACE 16 (Item G: the kept-record words do not change)
<<<OLD
§8.1 (`:422`, `:438`) kept record;
OLD>>>
<<<NEW
§8.1 (`:422`, `:438`) unchanged (Item D is out: kept entries still carry no record);
NEW>>>

### REPLACE 17 (Item G: `:920` is not resolved by this lane)
<<<OLD
`:694`, `:920`, `:930` naming this lane
OLD>>>
<<<NEW
`:694`, `:930` naming this lane (`:920` stays open: see the new entries below)
NEW>>>

### REPLACE 18 (Item G: the new OPEN entries say the restart, the deputy-plus-settle path and the three no-record assertions)
<<<OLD
the daemon must rebuild the starter's chain from version 1 or the record is incomplete).
OLD>>>
<<<NEW
the daemon must keep every roster version of a session and rebuild the starter's chain from version 1 after a restart, or the record is empty after it: `crates/coagent-daemon/src/store.rs:264-265` saves one version and `crates/coagent-daemon/src/engine.rs:947` restarts from it; `settle` and `next_keeping` do not check kept people against the record, so a removed device that an honest deputy whose chain began after the removal admitted is kept by default; and, under `:920`, a note that the kept record is not built because three tests assert today's no-record behaviour: `tests/qa_settle_gate_rs/qa_settle_gate.rs:392` (check-owned), `tests/settle.rs:430`, `tests/deputy_admission.rs:1016`).
NEW>>>

### REPLACE 19 (section 6: class (iii) goes with Item D)
<<<OLD
; (iii) a kept entry's `proposal` field and everything hashed over it (the version hash, the view hash, later `prev_hash`), with the same members, seats, roles and keys.
OLD>>>
<<<NEW
. (Class (iii) of the draft, a kept entry's `proposal` field, is withdrawn with Item D: a kept entry that differs in any byte is a failure.)
NEW>>>

### REPLACE 20 (Final (e): Item D's test is gone)
<<<OLD
the G2 test of Item C and Item D's first test PASS
OLD>>>
<<<NEW
the G2 test of Item C PASS
NEW>>>

### REPLACE 21 (RULING 1 (c): the daemon starts at version 1 only when it creates a session)
<<<OLD
(the daemon starts it there today, `crates/coagent-daemon/src/engine.rs:2697-2711`, READ)
OLD>>>
<<<NEW
(the daemon starts it there when it creates a session, `crates/coagent-daemon/src/engine.rs:2697-2711`; after a restart it starts from the one saved current version, `engine.rs:947`, `crates/coagent-daemon/src/store.rs:264-265`, so the record is then empty; at `d3f9f3f` the daemon applies no later version and builds no intake, so nothing in the product reaches this yet)
NEW>>>

### REPLACE 22 (FOR THE CHECK BRIEF: the kept record is not built)
<<<OLD
the per-holder bound, the kept record and its collision rule)
OLD>>>
<<<NEW
the per-holder bound)
NEW>>>

### REPLACE 23 (landing line (i): what the owner may be told)
<<<OLD
- (i) "Someone you removed can no longer be proposed back by another member under a new channel key; your computer refuses it before you are asked." Rows: A6 (a), (b), (f).
OLD>>>
<<<NEW
- (i) "In the roster code, someone you removed can no longer be proposed back by another member under a new channel key or a new signing key: a computer that saw the removal refuses it before you are asked. The program does not use this yet. It does not carry removals today, and when it does it must keep the whole list across a restart, because today it saves only the current list." Rows: A6 (a), (b), (f).
NEW>>>

### REPLACE 24 (landing line (iv) goes with Item D)
<<<OLD
- (iv) "People your deputy let in and you kept still show who proposed them." Rows: Item D.
OLD>>>
<<<NEW
- (iv) Withdrawn with Item D (RULING 7): people your deputy let in and you kept still carry no record of who proposed them.
NEW>>>

### REPLACE 25 (known limits: the honest late-joined deputy and the restart)
<<<OLD
a computer that joined after the removal, or whose list was restarted from a later version, does not know the old keys.
OLD>>>
<<<NEW
a computer that joined after the removal, or whose list was restarted from a later version, does not know the old keys (today's program saves only the current list, so every restart is such a case once removals are carried); and a deputy that joined after the removal can let the person back in under a new channel key, every other member accepts it, and your computer keeps them by default the next time you change the list.
NEW>>>

### REPLACE 26 (NOT ESTABLISHED: the accessor question is settled)
<<<OLD
that Item A fits without a `pub(crate)` reach outside the four files named (`intake.rs` and `deputy_intake.rs` read `ValidRoster` fields today only through methods; a crate-private accessor is assumed);
OLD>>>
<<<NEW
(settled by the second reader: Item A needs no accessor and no `pub(crate)`; the modules are children of the crate root, `lib.rs:35-38`, and read its private items, as `deputy.rs:48-49` and `:878-879` do);
NEW>>>

### REPLACE 27 (section 6 headline: three changed behaviours, not four)
<<<OLD
**Nothing outside the four changed behaviours moved.**
OLD>>>
<<<NEW
**Nothing outside the changed behaviours moved (Item D is out).**
NEW>>>

### REPLACE 28 (PARALLEL SEATS written in full, and the coordinator's rulings appended)
<<<OLD
- AUDIT-NOTES (sister lane, this round): `crates/coagent-audit/**`, `docs/AUDIT.md`, `scripts/red-controls-audit.sh`. It imports roster types; this lane moves no public item (RULING 10). Other seats of this round: see the coordinator's addendum at launch. Shared: the heavy-run counter, and `BACKLOG.md` and `docs/M0-OUTCOMES.md` on different branches (the coordinator's merge-in addendum settles them after your check). A process you did not start is never yours to stop.
OLD>>>
<<<NEW
- **AUDIT-NOTES** (sister lane, this round): `crates/coagent-audit/**`, `docs/AUDIT.md`, `scripts/red-controls-audit.sh`; its brief forbids `crates/coagent-roster/**`. It imports roster types (`ValidRoster`, `RosterChain`, `Applied`, `SignedRoster`, `Removed`, `RosterBody`, `Member`) and builds `Removed` and `RosterBody` literals in its tests (W-3). This lane adds no field to either and moves no public item (RULING 10). The only thing the audit crate can see change is `ValidRoster`'s `Debug` text (one private field more), which its tests compare only within one object before and after a call (`crates/coagent-audit/tests/fix_r5m2_roster_check_first.rs:178`, `:310-336`), and its live and second roster chains are replayed from the same first stored version, so their records agree. Item C changes nothing the audit crate calls (it uses no `SessionChain`, `AdmissionEvidence`, `admit_view` or `settle`: 0 hits in `crates/coagent-audit`, control `RosterChain` hits in `src/session.rs` and `src/bundle.rs`).
- **PAIR-HARDEN** (this round): `crates/coagent-crypto/**` and `crates/coagent-proto/**` EXCEPT `crates/coagent-proto/src/envelope.rs`, which is this lane's for the `///` lines of the two `sig` fields only; that lane holds `envelope.rs` byte-identical to `d3f9f3f` (`4be8fb31…`). Neither lane adds a name to the core red list or edits `scripts/red-controls-core.sh` (RULING 11).
- **Daemon and app lanes** of this round do not touch `crates/coagent-roster/**`, `docs/ROSTER.md`, `scripts/red-controls-roster.sh` or `envelope.rs`. If your base shows that one did (Item 0's `git diff` is not 0), that is `STOP Q1`. The daemon at `d3f9f3f` neither advances a roster chain nor builds an intake, so no daemon lane this round reaches Item A.
- **Shared:** the heavy-run counter; `BACKLOG.md` and `docs/M0-OUTCOMES.md`, appended on different branches (the coordinator's merge-in addendum settles them after your check, both sides kept). Other seats: see the coordinator's addendum at launch. A process you did not start is never yours to stop.

## RULED BY THE COORDINATOR (2026-12-11; numbered as the drafter numbered them; they bind; where the body differs, the ruling wins)
1. **(c).** The coordinator's ruling of 2026-11-17 (M3 ROSTER addendum 3 item 7, "do not try to close it in this crate") is SUPERSEDED for the intake refusal only, on the ground that a private record carried inside `ValidRoster` needs no public change, no encoding change and no change to members' rules. A second reader confirmed that ground at `d3f9f3f`: `ValidRoster` derives only `Debug, Clone` (`lib.rs:446`), has no serde form and no equality, is built in one place (`validate_one`, `lib.rs:603`), and no stored or wire form carries it; members' rules do not read it, so it cannot make two honest parties disagree about a version or an admission. The 2026-11-17 reason "the system knows keys, not people, and the starter's approval is the control" still holds: the new refusal is by keys, and the starter's direct path stays open (RULING 2). Conditions, written into the body: A2 and A3 test the record AFTER the key-in-use tests; every sentence about the result says it holds on a computer whose chain goes back to before the removal and names the paths it does not close (a chain started or restarted after the removal, which today's daemon restart always is, `engine.rs:947`, `store.rs:264-265`; a deputy's admission, hostile or honest but joined after the removal, which `settle` keeps by default; the starter's own direct invitation; both keys new). The stronger public-type fix (option (b)) is recorded in BACKLOG for a later round.
2. **(a).** The starter's direct invitation is not refused; R2-11 is closed by this ruling for that path.
3. **(a).** Deputy-dropped provisional keys under a new Noise key: out; a new OPEN BACKLOG entry.
4. **Yes** (A4).
5. **(a)**, with Item B's table as now written (senders include the starter and the grant holder; with and without a grant).
6. **(a), rebuilt this round**, with: the two `item18` tests named in Item C may change their expected evidence figures to kept 1, unkept 4, their failure texts unchanged; invariant (e) rewritten to the per-holder bound, every message beginning "invariant (e)"; the rebuilt red `evidence_unbounded` keeps every pair; both existing rows unedited and red; the reach class; one new row. Nothing else in `tests/deputy_intake.rs` or `tests/deputy_props.rs` changes.
7. **NOT as recommended: Item D is OUT of this lane.** The check-owned, protected `tests/qa_settle_gate_rs/qa_settle_gate.rs:392` asserts that a kept entry built by `settle` carries no proposal record, and the builder tests `tests/settle.rs:430` and `tests/deputy_admission.rs:1016` assert the same; Item D would turn all three red, and no ruling of this round opens a check-owned file. BACKLOG `:920` stays open with the appended note of Item G. The red rows `kept_record_dropped` and `kept_record_collides`, the differential's class (iii) and landing line (iv) are withdrawn.
8. **(a).**
9. **As recommended.**
10. **As recommended, made exact:** no `pub` line and no `pub(crate)` line added or removed in `crates/coagent-roster/src` (none is needed); section 6's grep is the test; a needed one is `STOP Q<n>`. Doc text of an existing item may change.
11. **As recommended.**
12. **As recommended**, in the wording Item F now gives. The coordinator tells AUDIT-NOTES the sentence at its launch; that lane does not edit proto.

**OWNER items:** none is needed to build this lane. At the landing the coordinator tells the owner the lines under "At the landing" as now worded, the known limits included, and that I-6 was an interpretation never marked ruled (section 8, OWNER items (1) and (2)).
NEW>>>

## D. NOT READ / NOT ESTABLISHED

- **NOT READ:** design notes 03, 04, 06 and 14 (every quote of them in the draft is taken as the draft's, not re-checked); the verdict files under `m1_review/` (D-3, D-7, N-4, NOT TESTED are taken from the BACKLOG bodies at main, which were read); `STATUS_M3_DEPUTY.md`, `STATUS_ROSTER_SETTLE.md`; the M3 DEPUTY and ROSTER-SETTLE briefs and addenda (only the M3 ROSTER addendum 3 whole and `STATUS_M3_ROSTER.md:200-228`, `:493-530`); `tests/deputy_props.rs` beyond its grep hits (its generator: whether it proposes a removed twin to an intake whose chain applied the removal); the roster builder tests `tests/intake.rs`, `tests/proposal.rs`, `tests/deputy_roles.rs` beyond grep hits; `tests/settle.rs` beyond `:405-436`, `:750-780`; `deputy.rs:505-850`, `:930-1040`, `:1240-1290`; `intake.rs:500-892`; `docs/ROSTER.md` beyond the cited lines; the daemon's `recovery.rs`; the AUDIT-NOTES and PAIR-HARDEN drafts beyond grep hits; note 25 and note 33; the owner's clarifications file.
- **NOT ESTABLISHED:** whether any builder test outside the files named builds an intake from a chain that applied a removal and expects a removed twin accepted (`git grep` for removed-key twins in `crates/coagent-roster/tests` found only the three check-owned uses, all on chains started at the removal version; a twin built under another name would not be found: the cargo run of Final (b) is the test); whether the per-holder bound changes any expected value besides the two `item18` tests and invariant (e) (the other evidence assertions found, `tests/deputy_admission.rs:780`, `:820`, `qa_settle_gate.rs:436-438`, use one fork each or compare before and after; REASONED unchanged); whether `deputy_props.rs`'s alphabet can reach the new reach class at every committed seed without a generator change larger than the draft's estimate; the size of the lane after Item D's removal.
- **Not run:** nothing was compiled or run; every "stays green", "turns red" and "becomes" above is the reader's reading of the code at `d3f9f3f`.
