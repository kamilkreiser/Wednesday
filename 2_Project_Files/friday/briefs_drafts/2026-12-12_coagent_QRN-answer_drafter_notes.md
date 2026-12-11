# Drafter notes: ANSWER to QA-ROSTER-NOTES STOP Q6 and STOP Q3 (2026-12-12)

Repo `<repo>` = `/Volumes/Laptop-DEV/!CODING/Claude to Claude/coagent/2_Project_Files`. H = 846fcbcc2470057c66cd98bc9afbd802502c7971, D = 82617aeec08413eade5180d3596ca2eebd44e22b (from the check brief :5 and the seat's STATUS :11-14). Read verbs used: `show`, `ls-tree`, `diff`. No git grep (not on my allowed list): I searched with `git show` blob by blob.

## What I read
- **STATUS_QA_ROSTER_NOTES.md** (504 lines):
  - :1-24 (section 0); BL-1 to BL-9 :52-94 (BL-2 :61 already names the order and the A2 falsity).
  - (F) rules :160-199 (R2 :170-186; masks M-a to M-e :199).
  - (F) RESULTS :477-504: table :483-488, the R2-left lines :490, (i') :491, controls :494, MK1 :496, MK2 :497, STOP Q6 :503, STOP Q3 :504.
  - Correction 1 :481 (twin_sign_member eligible when m was invited by `direct twin(sign of removed)` or `direct removed itself`).
- **Check brief** (211 lines), read whole:
  - The answer name pattern is at :9: "a line in your pane naming a file `<bd>/<date>_coagent_QA-ROSTER-NOTES_ADDENDUM-<n>*.md` (`<date>` any day) is how you are answered".
  - (F) :135-140: "only on evidence you have checked yourself from the INPUTS … never from a tag" :136; the comparer correction rule :140.
  - N3 :162. STOP rules :173-174 (STOP Q3 once per rule; STOP Q5 for an instrument; "STOP Q<n> AGAIN").
  - RULED 2 :186 (the (ii-b) precedent).
- **AFTER-BLIND** (111 lines), read whole: nothing on (i') or the pool wrap.
- **Lane brief** (253 lines): :1-80, :155-253. A2 :64; section 6 :160-166 (class (i) at :163); RULING 1 :234.
- **ADDENDUM-1** (93 lines): grep only for class, differential and order. It says nothing on the differential classes; its :65 says the differential was not re-run.
- **Existing addenda.** In `<bd>`, 3 names hold `QA-ROSTER-NOTES` (brief, AFTER-BLIND, second-reader findings) and 0 hold `QA-ROSTER-NOTES_ADDENDUM`. So n = 1.

## Q6 at source
- **`D` intake.rs (892 lines).**
  - `// 7.` :453; CandidateIsMember :456; CandidateRemoved (key id) :459; CandidateSignKeyInUse :470; CandidateNoiseKeyInUse :479.
  - `// 8.` :481; NoFreeSeat :489; LifetimeFull :492; VersionBound :498.
  - `// 9.` :500 (ProposerHasPending :524, SessionPendingFull :543, QuotaUsed :547, Muted :551); `// 10.` :553.
  - No record test.
- **`H` intake.rs (904 lines).** The record test :484-492 (removed_key_seen :488, return :491) sits between NoiseKeyInUse :482 and `// 8.` :493 (NoFreeSeat :501).
- **`git diff -U0 D H -- intake.rs`.** Three hunks: module doc :19, the variant doc :123, and the 9 added lines after base :480. Nothing else moved.
- **Base error kept or changed.**
  - `receive` calls `check_roster` and `advance` (expiry) before check 1 (H :414-415). Same at D.
  - Check-8 refusals return before any store, so on those lines only the word differs.
  - Check 9 SessionPendingFull increments `self.crowded` (H :538-555; the field doc is at :264-265). A removed twin refused at check 7 at H is not counted, while D would count it. That is a difference beyond the word.
  - The difference is not reached by the corpus: STATUS M-e at :199, and the harness builds a new intake per candidate at rn_diff.rs:409.
  - [DRAFTER] This rests on reading only.
- **Deputy intake at H.** Record test :305-308; NoFreeSeat :311; check 9-10 errors :326-350.
  - `crowded` is case-insensitive 0 in deputy_intake.rs, with control 33 in intake.rs.
  - The seat reports 0 such dintake lines (:491).
- **Who reads the error word.**
  - Pattern files are in this folder: `pat_cr.txt` holds CandidateRemoved; `pat_ctl.txt` holds NoFreeSeat and IntakeError.
  - Over 662 files of H with extension .rs/.sh/.py/.js (`code_files.txt`, from `tree_H.txt`, 1596 paths), hits fall only under `crates/coagent-roster/` (`hits_cr.txt`, `hits_ctl.txt`).
  - Positive controls: intake.rs 3 / 61; the daemon's engine.rs names `coagent_roster` 2 times; 21 daemon src files and 107 apps/ files were in the searched list.
  - In src, lib.rs only re-exports at :48 and :53. deputy.rs's 2 hits are `AdmissionError::CandidateRemoved` (:761, :1498), a different type.
  - Not searched: .ps1 (2 files) and .nsh (1 file). [DRAFTER] I judge them installer scripts, unread.
- **Lane's words.** In docs/ROSTER.md at H, no sentence claims "refused keeps its error". Patterns `keeps (the|its) (base|error)|refused keeps|every input|before check` gave 0. The control in the same command, `NoFreeSeat|check 8`, hit :179 and :209. So there is no N5 angle.

## Q3 at source (harness `<proj>/tools/tmp/rn/53b2a7/diff/rn_diff.rs`, 740 lines, sha256 e799c772…4b17; read only)
- :141-145 take = `same(pool[n % pool.len()], …)`, n += 1. :138 starter = pool[0]. :139 `fresh = 1` per case.
- :57-65 load_pool sorts by key_id. pool.txt holds secret bytes, so Python cannot get key ids without Ed25519/X25519. That is why the rebuild is by index, not by key.
- Draws:
  - :187 and :192: a direct twin draws 1.
  - :202-203: invite fresh draws 1.
  - `direct removed itself` draws 0.
  - These draws happen BEFORE the sign or accept check (:279-304), so they count even when the version is refused.
- Probe (only after an accepted version, :315): draws f at :335, then 2 per removal at :342-343, then 1 per member at :371 (`.take(2)` of the non-starter members, :369).
- :372 `dk = twin(d, &a)`. `deputy_common/mod.rs:211-217`: `twin(signer, noise_of)` takes bytes [..37] from signer and [37..101] from noise_of.
- :374-381 shares are compared on the actual keys (`kk = dk.public_keys()`), with key id excluded. :432-433 sets propose `elig` = any shared removal version > `rs[at].body.version` (chain start). So the tag IS computed from the keys actually used.
- proposal.rs at H :318-361: propose checks member by key id (:340), removed id (:343-352) and the record (:357). It has NO member-key-in-use test, so a twin_sign_member is Ok at the base. At the starter intake and the deputy intake, key-in-use comes before the record, so there it is EQ at both. This fits the seat finding R2-left on propose only.
- [DRAFTER] Route B, reasoned and not verified: after the counter wraps, `invite fresh` can draw a pool identity that was removed earlier and re-invite it, labelled "invite fresh". The member's signing key is then a removed key. Correction 1 covers only labelled direct invites. The seat's :490 names only route A (the Noise draw).
- What MK1 means: elig is sound by reading, but the check brief :136 forbids placing a line on a harness tag, and the lane's comparer cannot see a wrong tag (MK1). Relying on elig = relying on unread-by-test harness code.
- [DRAFTER] I rejected the head's own refusal as proof: it is circular, because a record holding a wrong key gives the same line.

## Outcome table, Q6 (each with the one sentence of the answer that applies)
| result the seat can reach | sentence |
|---|---|
| base check 8 to 10 word, head CandidateRemoved, input evidence holds | Ruling Q6 row 3: (i'), allowed, counted apart. |
| same, but the input evidence fails for a line | Row 2: N3, as R2 already says. |
| base refused at check 1 to 7, head word differs | Row 1: N3. |
| a deputy-intake (i') line appears | Row 3 ("`NoFreeSeat` and later at the deputy's"). |
| the seat's search finds a reader of the word outside the crate | Row 4: row 3 still applies; the reader goes in For the owner (section 3), never a grade. |
| the seat's search finds no reader (expected) | Section 3 Q6: "no program path reads the word today". |
| a check-9 line with the crowded difference ever fires | Row 3 places the word; section 3 lists the crowded count under What was NOT checked as reasoned only. [DRAFTER] If it fires with accounting recorded, the parenthesis of :163 ("the accounting of a proposal never stored") covers it by my reading. |

## Outcome table, Q3
| result | sentence |
|---|---|
| seat rests on elig=1 plus reading | Row 1: N3. |
| rebuild passes C2a to C2c and places every line | Row 4: class (i), "placed by correction 2". |
| rebuild places some lines and shows no share for others | Rows 4 and 5: placed lines are (i); the rest are N3. |
| rebuild and elig disagree | Row 6: the rebuild governs; a Note against the harness. |
| a control misses after one correction | Row 7: STOP Q5, then row 8. |
| the rebuild cannot be made at all | Row 8: one probe run, slot rule. |
| the probe cannot be built or run either | Row 9: N3, NO GO; the fix list asks the harness to record the drawn identity. |
| R2 wrong again after correction 2 | Row 10: STOP Q3 AGAIN. |

## Rule laid against the texts
- `<lb>` :64 (A2): "Check 7 (`intake.rs:453-480`): after the key-id test … Placed AFTER the member-key checks (after `:480`), not before … With this order every input the base refused keeps the base's error, and only inputs the base accepted change, which is section 6's class (i) exactly." The placement order is obeyed at H. The last sentence is false for checks 8 to 10.
- [DRAFTER] I read "after :480" together with "Check 7 (:453-480)" as inside check 7, so before check 8. A reading of "anywhere after :480" would not change the ruling.
- `<lb>` :163: "(i) a candidate equal in a signing or Noise key to an entry the deciding device's chain saw removed: base accepted, head `CandidateRemoved` (and what follows from it: …) … Everything else is a failure." (i') widens "base accepted". It is ruled as RULED 2 widened (ii) to (ii-b).
- `<lb>` :234 (RULING 1): "A2 and A3 test the record AFTER the key-in-use tests".
- Check brief :162 (N3): "a line of your differential outside the allowed classes (RULED 2), in either direction". The addendum adds (i') to the allowed classes. Q3 lines not shown inside (i) remain "outside".
- Check brief :140: "corrected ONCE (Python only, on outputs already made), together with a must-fire control …; a second fault in the same rule: `STOP Q3`." The addendum grants correction 2 under the same form.

## [DRAFTER] marks (all)
1. Q6 placed as an allowed class (i'), not N3, which follows the coordinator's leaning. The strict reading of :163 would make it N3.
2. The check-9 `crowded` difference is reasoned only; it is not graded and goes under What was NOT checked.
3. Route B (unlabelled wrap re-invite) is my reading, not checked against the outputs (the seat's folder is untouched).
4. The rebuild method (index replay) is my proposal; the seat may find the recorded lines insufficient (row 8 covers that).
5. The fallback probe run and the N3 when no proof can be made are my choice. The alternative was "What was NOT checked", which I rejected because check brief :136 makes an unproven line not placed.
6. The error-word search skipped .ps1/.nsh and used `git show` per file instead of git grep.
7. File name suffix `_answer-Q6-Q3` is my choice inside the pattern.

## Not verified
The seat's counts; whether its outputs let the counter be rebuilt; route B's frequency; that pool identities are pairwise distinct (assumed: 64 generated identities); the harness's `same(a,a)` keeping a's key id (by reading: key_id hashes both keys, crypto identity.rs:69 per BL-4).

## Answer file
`/private/tmp/claude-501/s/660943380587/scratchpad/qrn/QRN_answer_Q6_Q3_candidate.md`. It is to be issued as `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/2026-12-12_coagent_QA-ROSTER-NOTES_ADDENDUM-1_answer-Q6-Q3.md`, and named in the seat's pane. Not written by me.
