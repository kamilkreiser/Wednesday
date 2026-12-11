# Second reader: findings on the QRN answer to STOP Q6 and STOP Q3 (2026-12-12)

Verdict: SEND WITH THESE CHANGES (12). The FINAL is `QRN_answer_Q6_Q3_FINAL.md` in this folder: 62 lines and 11,098 bytes, SENT-TIME once on line 1, no [DRAFTER] mark.
Counts: HIGH 4, MEDIUM 5, LOW 3. No ruling disputed.

## Findings
1. **HIGH: a missed control would block the verdict.** Candidate Q3 row 7: "If a control misses after one correction of yours: `STOP Q5` for that instrument (section 7) … go to 8."
   - What is wrong: under check brief section 7 (:174), STOP Q5 makes the cell VOID. (F) is a never-cut cell (RULED 1 :185), and section 6 (:170) says a never-cut cell that is VOID gives NO VERDICT. So a missed control in the rebuild would void (F) and stop the verdict, although the probe was meant as the fallback.
   - The FINAL (Q3 outcome row 2): a missed control sends the seed to the probe. It is NOT STOP Q5 and voids no cell; this is stated as an override of section 7 for correction 2 alone.
2. **HIGH: the draw count is wrong.** Candidate :30: "1 per `twin_sign_member` line".
   - What is wrong: draws are made per CANDIDATE (`rn_diff.rs:369-371`, `.take(2)` of the members other than the starter). Each candidate prints many lines (intake full and late, plus one propose line per guest). The draws are made even when no line prints: there are no intake lines without a proposer, and no propose lines without guests (the draws at `:335` and `:371` come before the proposer test `:403` and the guest loop `:422`).
   - Effect: a rebuild that followed the text would miscount in every case. C2c would then miss, and by finding 1 that blocked the verdict.
   - The FINAL: "1 per `twin_sign_member` CANDIDATE (the first two members other than the starter, drawn even when no line prints for them)". It also says that invite draws count when the version is refused: the draws (`:187`, `:192`, `:203`) come before `sign` (`:268`) and the acceptance test (`:293`).
3. **HIGH: the probe was not tied to the recorded run, and it left two seeds without a rule.** Candidate row 8: "One lane seed and one of yours."
   - What is wrong, (a): it does not name the pool. The pool is generated at run time (STATUS :478, Q/fout/pool.txt; `rn_diff.rs:720-726`). A probe built on a newly generated pool describes different identities, and its keys say nothing about the recorded lines.
   - (b): nothing checks that the probe's output is the recorded output.
   - (c): the R2-left lines on the other two seeds had no outcome. That is a gap of the kind Friday warned about.
   - The FINAL: same pool file and case count; every seed that row 2 sent; each `RN_DIFF_OUT` `cmp`-silent against the recorded head output, or the probe is VOID for that seed. `eprintln!` goes to stderr, and the output is written only to `RN_DIFF_OUT` (`:739`), so the probe line cannot change the compared bytes.
   - The probe is still ONE heavy run under the slot rule (one build, the needed seeds in sequence; the head run of four seeds took 07:43:36-07:50:08).
4. **HIGH: the Q6 rows were not exhaustive.** Candidate rows 1-4 (first that applies) said nothing of a base refused at checks 8-10 whose head word is NOT `CandidateRemoved`. They also said nothing of the must-refuse direction.
   - The FINAL: three rows on base and head results, exactly one per line: (i) base Ok; (i') base later-check plus head CR plus evidence; anything else N3, with the cases listed. Rows 1 and 2 are told apart by the base result, and row 3 is the complement.
5. **MEDIUM: "the rebuild governs" could produce a false NO GO.** Candidate row 6: "Where your rebuild and `elig` disagree: your rebuild governs".
   - What is wrong: every R2-left line has elig=1, and elig is computed on the real keys (`:374-381`). A disagreement is therefore more likely a fault in the rebuild than a fault in the product. Letting the rebuild govern turns the seat's own replay error into an N3 against the lane.
   - The FINAL: any disagreement in a seed sends the whole seed to the probe, which reads the keys. The probe governs over elig, and a disagreement there is a Note against the harness.
6. **MEDIUM: the second route was real but left implicit, and a third route exists.** Ruling 3.
   - Route B verified at source: `lib.rs:738-746` at H refuses a re-add of a removed key id only when `added_in <= at_version` (`ReaddWithoutNewEntry`). `add` with a new version passes `:1100-1110`. The harness's own "direct removed itself" depends on this.
   - The draw wraps: the counter passes 64 within a case (3 + invites + per probe 1 + 2R + up to 2, over 10 steps). Route B is therefore real by source; its frequency in the outputs is unverified.
   - Route C (new): the signing donor of `direct twin(noise of removed)` (`:191-194`, `twin(&f, r)`) can land on a removed identity.
   - The FINAL names A, B and C and states that the index test covers all of them whatever the label.
7. **MEDIUM: the controls had little power.** Candidate C2b, "placement fails on most lines", is not a firing criterion. C2c anchored only on `fresh` lines.
   - The FINAL adds a whole-seed consistency check: one index per short id across cases, and the short ids of the (k,k) identities rise with k. The pool is sorted by `key_id` (`:63`), a short id is the key id's first 4 bytes (`:71-72`), and `same(a,a)` keeps a's key id.
   - The FINAL also makes C2b "breaks C2c in every seed".
8. **MEDIUM: overrides were not stated.** Three overrides were unstated in the candidate, and the third was a live trap:
   - Correction 2 against (F) :140 ("a second fault … STOP Q3").
   - (i') against RULED 2 / `<lb>` :163 "Everything else is a failure".
   - The probe failing against section 4 result 3, which makes a brief-given edit that fails after one correction STOP Q4. That would have made the seat wait on the coordinator instead of reaching row 9.
   - The FINAL states each override and its ground. It also says that Q6 is a ruling, not a correction of R2, so it spends none of R2's corrections.
9. **MEDIUM: Q3 rows mixed instructions with outcomes.** Candidate rows 1-3 were method and rows 4-10 were outcomes, so "first that applies" was ill-formed: row 1, "reading plus elig alone", overlaps every later row. The FINAL separates the method, the controls and the outcomes, and every line ends in row 1, 3 or 4.
10. **LOW: the search scope.** The candidate searched 662 .rs/.sh/.py/.js files. My search covered all 1,593 blobs at H (the 3 symlinks skipped).
    - `CandidateRemoved` outside the crate: only `docs/ROSTER.md` and `BACKLOG.md`.
    - `IntakeError|NoFreeSeat|ProposalIntake|DeputyIntake|ProposalError` outside the crate: 0 code files (only `docs/ROSTER.md` and `crates/coagent-roster/README.md`, inside).
    - Positive control in the same search: `coagent_roster` hits 33 files outside the crate, including `crates/coagent-daemon/src/engine.rs`, `store.rs` and `audit.rs`.
    - The FINAL words this exactly.
11. **LOW: (i') had no must-fire control.** Check brief (F) :136 asks one per allowed class. The FINAL adds one: an (i') line with its chain label turned to `late` must FAIL. It is Python only.
12. **LOW: definitions.** The candidate did not define the "chain start" for propose. The FINAL defines it as the first version listing the proposer's key id (`first_listed`, `:98-101`; `from`, `:432`). It also adds a sentence for outputs that are re-made after a restart.

## Outcome tables walked
**Q6, per differing intake/dintake line (exactly one row):**
| result | FINAL row |
|---|---|
| base Ok, head CR, evidence holds | 1, (i) |
| base later-check word, head CR, evidence holds (chain full) | 2, (i') counted apart |
| base later-check word, head CR, chain late or evidence fails | 3, N3 |
| base later-check word, head another word | 3, N3 |
| base check 1-7 word, head differs | 3, N3 |
| eligible, base passed the record point, head not CR | 3, N3 |
| a deputy (i') line appears | 2 (R2's (i') list holds the deputy's words) |
| a reader of the word found outside the crate | ruling unchanged; section 3: an owner sentence plus a coordinator finding |
| check 9 fires with `crowded` | row 2 places the word; `crowded` goes under NOT checked (ruling 2) |

**Q3, per R2-left line:**
| result | FINAL |
|---|---|
| rebuild made, controls fire and hold, agrees with elig on all lines of the seed | row 1: (i) by correction 2 |
| rebuild cannot be made for a case | row 2, then the probe for the seed |
| control misses after one correction | row 2 (not STOP Q5), then the probe |
| rebuild disagrees with elig anywhere in the seed | row 2, then the probe |
| probe shares a key | row 3: (i) by the probe |
| probe shares none | row 3: N3 |
| probe disagrees with elig | row 3: the probe governs; a Note against the harness |
| probe output not cmp-silent, or VOID, after one correction | row 4: N3, NO GO, fix list |
| probe cannot be built after one correction | row 4 (not STOP Q4) |
| a new kind of unplaceable line (R2 wrong again) | STOP Q3 AGAIN |
| outputs re-made after a restart / other seeds | the closing sentence: the method runs on the outputs (F) rests on |
| head sha other than H | not reachable: the seat checked H at section 0, and its trees are archives of H |

## Verified at source, and how
- Order at H and D: `git diff -U2 D H -- intake.rs` shows a single hunk of 9 lines added after the base's :480 (plus 2 doc hunks). From the blob dump of H: intake.rs :415, :484, :488, :491, :493, :501, :538-555 (the `crowded` increment inside `SessionPendingFull`); deputy_intake.rs :305, :308, :311 (no `crowded`); proposal.rs :339-361 (no member-key test, record :357).
- Harness (sha256 e799c772…4b17, read with `sed`): `take` :141-145; the opening guests; invite draws :187, :192, :203; sign :268 and accepted :293; the probe's draw order :335-372; the proposer test :403 and the guest loop :422; `shares` on real keys :374-381; a new intake per candidate :409; `elig` :432-433; output to `RN_DIFF_OUT` only :739; `twin` in deputy_common :211-217.
- Re-add rule: `lib.rs:738-746` and :1100-1110 at H.
- Error-word search: all blobs of H were written by `git ls-tree -r` + `git cat-file --batch` to `qrn/sr_blobs_H/`. The patterns are in `qrn/sr_pat_word.txt`, `sr_pat_ctl.txt` and `sr_pat_ctl2.txt`, used with `/usr/bin/grep -r -i -I -l/-c -f`. The positive control is as in finding 10.
- File name: it matches `<date>_coagent_QA-ROSTER-NOTES_ADDENDUM-<n>*.md` (Python `re.fullmatch` True). It holds none of the nine words (grep count 0; the control, a name with `-resume` added, counts 1). No QA-ROSTER-NOTES_ADDENDUM file exists yet in `<bd>` (count 0), so n = 1.

## Rulings
All seven of Friday's rulings are built in, and none is disputed.
- Ruling 1 is sound: the head's new refusal fires only on `removed_key_seen`. A refused input stores nothing except the base's `crowded` increment at `SessionPendingFull`, so (i') cannot hide an acceptance.
- Ruling 4/5 ("one probe run"): I read it as one build plus one run over the seeds that need it. A strict one-seed or two-seed run would leave the other seeds' lines with no proof attempt (finding 3). If Friday wants the strict form, the FINAL's row 3 must say that the lines on unprobed seeds are N3.

## Not verified
- The seat's counts, and whether its outputs allow the rebuild.
- How often routes B and C occur.
- That the 64 pool identities are pairwise distinct.
- Body member order (it is not needed: C2c binds the short ids).
