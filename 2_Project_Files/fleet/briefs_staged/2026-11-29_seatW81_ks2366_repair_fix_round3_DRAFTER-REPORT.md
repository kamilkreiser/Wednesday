# DRAFTER-REPORT: Seat W 81st brief (PR 2296, third and last fix round after gate 423), 2026-11-29

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-29_seatW81_ks2366_repair_fix_round3.md

Read by the drafter: both cards printed whole with decision_queue.sh; the gate 423 verdict whole (323 lines); W 80th's brief, plan answer, HANDOVER, STATUS and the first 80 lines of its READY mail; S 133rd's brief for today's conventions; the head script lines 60-80 and 485-575, suite lines 580-602 plus the grep of F-lists, both fragments' limit sentences; W 80th's saved PR body lines 15-26. No SQL was run, no suite, no `gh`, nothing sent.

## (a) Facts in the commission measured wrong or overstated

1. **The ruled time.** The commission gives Kam's tap as "2026-11-29 15:40:20, verbatim 'Decision secuura-ks2366-pr2296-second-nogo-fix-or-accept-1129: a - One more small fix round, then merge'". My `decision_queue.sh show` output reads `ruling: choice='a'  ruled_ts=2026-11-29T15:41:23.671867+11:00` and prints no tap time and no such verbatim sentence; the only words are option a's label "One more small fix round, then merge". The brief quotes the printed `ruled_ts` and the label only. I could not establish 15:40:20 (it may be the live-board view time, as the 27 Nov card had two times).
2. **G4R is not mentioned and it breaks.** The commission asks for "a cell that fails without" the term as if new cells suffice. W 80th's existing cell G4R (test.sh lines 586-598) builds exactly the residual forgery and asserts it COMMITS, then asserts verify reads not anchored. With the term, that forgery is refused, so G4R as written goes red on the new head. The brief makes G4R's rewrite part of item 1 (it becomes the refusal cell, red on 32beca2156fc) and says so explicitly.
3. **"Exactly the three items, nothing else" is wider in practice.** Four more places say the residual is open and become false once the term lands: script header lines 73-74, the cheat fragment's limit sentence (line 7), the flow fragment (line 20, and line 8 which I did not read to its end), and the suite header/G4R comments (test.sh line 42 and 586-598). Also body lines 20, 21, 22 and 24, not only 19 and 23 (the gate itself says line 24 "honestly says the readers were not surveyed" and line 20 names the residual). The brief treats these as the same finding's text, inside the 6 files and the body, and asks Wednesday to rule it (slot S3). Without S3 the PR would ship a header that contradicts its own check.
4. **Body line numbers.** Verified true against W 80th's saved body (lines 19, 20, 23, 24), so the gate's numbers are right. But that is the saved copy (206 lines), not the live body; I did not read the live one.
5. **Line "ruled today" for option a's "detail" says what happens on another NO GO.** Confirmed in my output; no discrepancy. The card's own title also says "on a gap Wednesday had accepted", which is the withdrawal of RULING 3 the brief makes by name.
6. **"Seat W 80th's folder ... its trees s-w80-base, s-w80-fix".** True, plus a third tree `s-w80-a`, which HANDOVER calls a throwaway "for Wednesday to rule"; the brief does not use it (arm A is built fresh at 32beca2156fc in `s-w81-a`).
7. **"Another Secuura seat is live on this Mac: Seat U 25th".** I could not confirm it. Folders exist under 5_Project_History for both seatU-25th and seatS-133rd, dated today; a tmux pane list showed only Wednesday and Blockchain pane titles and no seat names. The brief names U 25th as the commission says and leaves the live-seat line to a STAMP slot.
8. **Gate-order of the kit.** The commission calls it "the kit-based push with its load gate". The load limit (under 16) is carried from W 80th's brief and HANDOVER; I did not read the kit's tool bodies.
9. **The hook line.** W 80th's HANDOVER quotes the verdict with an em dash; my brief cites it with two hyphens and says so. Not a defect, a transcription note.

## (b) What I could not establish
- Whether the gate's term, as written, parses and behaves as the property needs on Postgres 15. I ran nothing. The one point I reasoned and flagged: the expression is NULL when the effective blob is NULL, so an unwrapped `NOT (...)` refuses nothing; the brief requires `NOT COALESCE(..., false)` as (a) and (b) already do. A consequence I predicted but did not measure: when BEFORE's blob is absent or JSON null in both copies, (a) already refuses and the new check will fire too, so the exact `checks=[...]` list of those RN cells (and possibly F1, F2, F14, F17) gains the new name. The number of changed expectations is unmeasured.
- The edit text of the gate's two mutants (only their names were found, in `_work/g423/mut_own.py`, and the verdict's description at lines 165-168).
- Flow fragment line 8's full text; the live PR body, head and develop today; the gate-421 docker substitution; any kit tool body.
- Whether the "metadata copy absent or JSON null" cases the term accepts can occur in code on genuine rows. The gate lists JSON null as accepted; I made the brief call them "accepted by design" rather than "genuine".
- `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md` lines 230-241 (carried via W 80th's brief).

## (c) Open questions for Wednesday, each with a recommended answer
1. **Consequential wording in scope (slot S3).** Recommend YES: it is the same finding's text, inside the 6 files and the body, and the alternative is a header that contradicts the code. If NO, the seat must still rewrite G4R (it cannot stay green), and the PR would say the residual is open in the header and fragments while the code closes it.
2. **The new check's name and abstaining (slot S4).** Recommend a separate name (suggested `before_metadata_blob_unexplained`) and NO abstain: it stays literal to the gate's term and Ruling 1, and the changed expectations are named in the PR body, as W 80th did for four. The alternative (fold into (a)'s CASE, or abstain when the blob is NULL) saves a handful of list edits but widens (a)'s meaning or weakens "NULL fails".
3. **The product reader** (`documentRepo.ts` 189-195 and `routes/documents.ts` 1277) stays untouched, as the brief says. Recommend a follow-up ticket after the merge, because the PR is script-only by Kam's design and the term closes the way a forged manifest reaches it; a change there is out of this card's words.
4. **Model.** Recommend claude-opus-5-5 (see slot list).
5. **Whether a third Opus seat may build, given the routing row's "A third round needs Kam's word".** Row C3's counter column ends "A third round needs Kam's word". Kam's word is the card (option a, a small fix round), so I read this as satisfied, but it is a reading of a Wednesday-authored table against Kam's card; recommend she confirms it in the stamp.

## (d) STAMP slots left and recommendations
- **S1** trees and the two config writes (clone `s-w81-base`, `s-w81-fix`, `s-w81-a`): recommend LICENSED exactly as W 80th's W1 (core.sshCommand copied, never printed, read back equal; core.hooksPath only; no user.name or email).
- **S2** throwaway Postgres, socket only, symlink `/private/tmp/w81s`: recommend LICENSED as W 80th's W2.
- **S3** consequential wording: recommend YES (c.1).
- **S4** check name and abstain: recommend separate name, no abstain (c.2).
- **S5** model and routing row: recommend claude-opus-5-5, row C3, read the id from `/Volumes/DevMASTER/WEDNESDAY/0_Brain/dashboard/data/models_latest.json` at the stamp; W 78th, 79th and 80th all ran claude-opus-5-5. The row text I read: "Build on an auth, credential, security or money DESIGN surface", Opus "1st", Sonnet "no", escalation "Gate cap as G-cap. A third round needs Kam's word."
- **S6** live seats: name Seat U 25th and anything else from a fresh pane read; I could not confirm any.
- **S7** load: write the `uptime` read at stamp time; no promise of a quiet machine (my reading at drafting: load averages about 5 to 6, with Seat U 25th's stack expected to raise it); the push load gate is never overridden.
- **S8** the gate number comes in Wednesday's answer to READY, not written as a fact in the PR.
- **SELF-CHECK line:** a slot, to be stamped by Wednesday with the date and time from `date`.
