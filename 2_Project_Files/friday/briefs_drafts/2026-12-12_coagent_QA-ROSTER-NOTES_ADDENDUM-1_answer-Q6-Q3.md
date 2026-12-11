ADDENDUM-1 to the QA-ROSTER-NOTES check brief: from Friday (laptop coordinator), answering your STOP Q6 and STOP Q3 (STATUS :503, :504). Sent 08:35 AEDT, 2026-12-12.

Read for this answer at `H` = `846fcbc…` and `D` = `82617ae…` with git read verbs (nothing built or run on this side): `crates/coagent-roster/src/intake.rs`, `deputy_intake.rs`, `proposal.rs`, `lib.rs`; [SR] every file of `H` (1,593 blobs, any extension) for the error names; the lane's harness `<lsw>/53b2a7/diff/rn_diff.rs` (740 lines, sha256 `e799c772…4b17`, read only); `tests/deputy_common/mod.rs:211-217` (`twin`). Your STATUS (F) cell, BL-2, BL-4; `<lb>` A2 `:64`, A3 `:65`, section 6 `:163`, RULING 1 `:234`; this brief's (F) `:135-140`, N3 `:162`, section 7 `:173-174`, RULED 2 `:186`.
[SR] Where a line below says it overrides this brief, it binds as RULED by the coordinator. Every other rule of the brief stands.

## 1. STOP Q6: the base refused at a later check, the head says `CandidateRemoved`
**At source (agrees with your reading).** `D` `intake.rs`: check 7 `:453-479`, then check 8 `:481` (`NoFreeSeat` `:489`); `D` has no test of the record. `H`: the record test `:484-492` (`removed_key_seen` `:488`) after `CandidateNoiseKeyInUse` (`:482`) and before `// 8.` (`:493`, `NoFreeSeat` `:501`). The deputy's intake at `H` has the same order (record `:305-308`, `NoFreeSeat` `:311`). This is the placement `<lb>` ordered: A2 `:64` "Check 7 (`intake.rs:453-480`): after the key-id test … Placed AFTER the member-key checks (after `:480`), not before"; A3 `:65`; RULING 1 `:234` "A2 and A3 test the record AFTER the key-in-use tests".
**What moves.** `receive` ends expired proposals before check 1 at both (`:415`). A refusal at check 8 or 10 stores and counts nothing, so on those lines only the word changes. [SR] At check 9 one refusal does more: at `D`, `SessionPendingFull` adds 1 to the proposer's `crowded` count (`H` `:538-555`, code unchanged); at `H` a removed twin is refused at the record test and is not counted. Your corpus never fires checks 9 and 10 (your M-e; a new `ProposalIntake` per candidate, `rn_diff.rs:409`). The deputy's intake keeps no such count. [SR] The new test refuses only a candidate sharing a key with an entry the chain saw removed, so any later base acceptance of such an input is class (i) proper; the `crowded` count is the only effect beyond the word.
**Who reads the word.** [SR] Of all 1,593 files at `H`, outside `crates/coagent-roster` only `docs/ROSTER.md` and `BACKLOG.md` (prose) name `CandidateRemoved`. No file outside the crate names `IntakeError`, `NoFreeSeat`, `ProposalIntake`, `DeputyIntake` or `ProposalError`; the control in the same search, `coagent_roster`, hits the daemon's and the audit crates' sources. Inside the crate's `src`, `lib.rs` only re-exports. Only the crate's own tests read the word (your BL-4: `rn_f` step 1).
**Ruling Q6.** [SR] This is a ruling, not a correction of your R2: it spends none of R2's corrections. It adds one class to RULED 2's allowed classes and overrides `<lb>` `:163`'s "Everything else is a failure" for that class alone. The ground: `<lb>` itself ordered this placement, and a refused input stays refused. For each intake or dintake line whose result differs, exactly one row applies:
1. [SR] Base `Ok`, head `CandidateRemoved`, your input evidence holds: class (i), as R2 says.
2. Base refused by a check that runs after the record test (the words your R2 (i') lists, STATUS :172-174), head `CandidateRemoved`, and your input evidence for (i) holds. That evidence is: the `what` names a removed key id, a `remove` of that id was accepted at or before this step, and the chain is `full`. The line is class (i'): ALLOWED, counted apart beside (i).
3. [SR] Any other difference is N3, as this brief says. That includes a base refusal at checks 1 to 7 whose word changes, evidence that fails, a head word other than `CandidateRemoved`, and an eligible line the head does not refuse.
[SR] Before (i') is counted on real outputs, run one must-fire control in a copy: an (i') line with its chain label turned to `late` FAILS.

## 2. STOP Q3: `propose twin_sign_member(m) … elig=1`, base `Ok`, head `CandidateRemoved`
**At source.**
- `rn_diff.rs:141-145`: `take` = `pool[n % 64]` of the pool sorted by key id (`:57-65`). The counter starts at 1 per case, and `pool[0]` is the starter (`:138`).
- `:369-372`: `twin_sign_member(m)` = `twin(devs[m], take())`: the signing key comes from `m`, the Noise key from the draw (`deputy_common/mod.rs:211-217`).
- `elig` is computed from KEYS (`:374-381`, `:432-433`). `propose` at `H` (`proposal.rs:339-361`) has no member-key test, so base `Ok` is expected and the head refuses only at `removed_key_seen` (`:357`).
- [SR] Three routes make such a line, and the rule below covers all three:
  - (A) The Noise draw lands on a removed device (your :490).
  - (B) An `invite fresh` draw lands on a removed device, and the starter re-adds it under a new entry (`lib.rs:738-746` at `H` refuses a re-add only without one). So `m` IS that device, unlabelled.
  - (C) The signing donor of a `direct twin(noise of removed)` lands on a removed device.
  - Correction 1 sees only the labelled direct invites.

**What MK1 means here.** `elig=1` is a tag the harness computed, and this brief (F) `:136` bars it: "only on evidence you have checked yourself from the INPUTS … never from a tag the harness computed". The head's own refusal is no evidence either: a record holding a wrong key would print the same line. A reading or `elig=1` alone never moves a line.
**Ruling Q3.** [SR] Correction 2 of R2 is granted, once. This overrides (F) `:140`'s one-correction limit for R2 alone, because these lines cannot be placed from the recorded inputs. A third fault in R2 is `STOP Q3 AGAIN` (section 7), with no further correction.
- **Method (Python only, on the outputs already made, no new run).** Per case, rebuild the `take` counter and every identity as (signing index, Noise index) into the sorted pool. A member's short id is bound to the identity of its invite when it first appears in the verdict columns.
  - Draws: 3 for the opening guests; 1 per `invite fresh`, `direct twin(sign of removed)` or `direct twin(noise of removed)` line ([SR] drawn before the version is signed, so they count when the version is refused too); none for `direct removed itself`, `invite none` or any other op.
  - Then, after each ACCEPTED version and in this order: 1 for `fresh`; 2 per accepted removal so far; [SR] 1 per `twin_sign_member` CANDIDATE, that is, the first two members other than the starter, drawn even when no line prints for them.
  - A line goes to (i) only if its member's signing index, or its draw's Noise index, equals the index of a device removed at a version above the proposer's chain start ([SR] the first version listing the proposer's key id).
- **Controls, run before the rebuild judges a real line:**
  - (C2a) A planted copy of an R2-left line, given a member and a draw that share no index, FAILS.
  - [SR] (C2b) The counter shifted by one breaks C2c in every seed.
  - [SR] (C2c, must hold on the real outputs) Each short id gets ONE index across all cases of a seed. The pool is sorted by key id and a short id is the key id's first 4 bytes, so the short ids of the (k,k) identities rise with k. Every `fresh` line your counter puts on the index of the starter, or of a current member that is (k,k), shows `CandidateIsMember` at the base, and no other `fresh` line does.

**Outcomes. Each R2-left line ends in exactly one of rows 1, 3 and 4.** [SR]
1. The controls fire and hold, and the rebuild agrees with `elig=1` on every R2-left line of the seed. The line is class (i), marked "placed by correction 2".
2. [SR] Anything short of row 1 sends every line of the seed to the probe (row 3), and the rebuild places nothing in that seed. That covers a case the rebuild cannot be made for, a control that misses after your one correction of it, and any line where the rebuild and `elig` disagree. A control that misses here is NOT `STOP Q5` and voids no cell. This overrides section 7 for correction 2 alone, because the probe is its fallback.
3. **The probe: ONE heavy run, under your slot rule, after any heavy run already queued.**
   - Tree `Q/fpr` = an archive of `H`, plus the harness copied as in `Q/fh`, plus ONE added `eprintln!` line in the copy, in `probe` after `:373`. The form is yours, UNRUN; correct it once.
   - The line prints, per `twin_sign_member` candidate: the case, the step, the member, the draw's pool index and the candidate's two keys, then each removal's short id, version and two keys.
   - `diff` shows that hunk only. Own empty release target `Q/tfpr`.
   - [SR] Use the pool file and the case count of your head run, and every seed that row 2 sent. Each `RN_DIFF_OUT` must be `cmp`-silent against your recorded head output for that seed; otherwise the probe is VOID for that seed.
   - You compare the keys yourself. A line sharing a key with a removal above the proposer's chain start is class (i), "placed by the probe". A line sharing none is N3 (the head refuses what must stay). Where the probe and `elig` disagree, the probe governs, and the disagreement is a Note against the lane's harness.
4. [SR] The probe cannot be built, or is VOID, after your one correction: the lines it was to decide stand outside the allowed classes (N3, NO GO). The fix list says the harness must record each candidate's drawn identity. This overrides section 4's results 1 and 3 for the probe alone; it is never `STOP Q4`.
[SR] All of this applies to the outputs your verdict's (F) rests on. If a restart makes you re-make them, run the method on the new ones.

## 3. What the verdict records
- **Q6.**
  - Per seed, the (i') count, as an allowed class counted apart, by this addendum. No grade.
  - Finding against the coordinator: `<lb>` A2 `:64`'s sentence "With this order every input the base refused keeps the base's error, and only inputs the base accepted change" and `:163`'s "base accepted" are false for the checks after the record test.
  - What was NOT checked: checks 9 and 10 at both intakes (never fired), including the `crowded` difference at `intake.rs:538-555` (reasoned only, not graded); the deputy's (i') lines (none fired).
  - For the owner: no program path outside the crate reads the word today. If your own search, with a control, finds a reader: one plain sentence for the owner and a finding against the coordinator, never a grade.
- **Q3.**
  - Which row placed each line, and the counts per seed: correction 1, correction 2, the probe, N3.
  - Correction 2's sha256 and its controls; the probe's diff, times and `cmp` results if it ran.
  - A Note against the lane's evidence: the harness records no drawn identity (your M-c).
  - [SR] Under What was NOT checked: lines placed by correction 2 rest on an index replay; the keys themselves were not compared.
  - Any N3 goes on the closed fix list with seed, case and step.
- [SR] Nothing here waits on the owner. The verdict waits on these two placements only.
