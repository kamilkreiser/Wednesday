# DRAFTER REPORT (second drafter): Seat C 69th, KS-2049

Brief: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatC69_ks2049_inheritance_owner_ahead_of_time_DRAFT.md
Size: 19,853 bytes by wc -c (cap 20,000; 147 spare). No at-sign. I wrote only two files; no git, network or send. I read no code: every code claim is "from the first drafter, unchecked by the second", marked [D1].

## Rename: 12 replacements
Seat U 36th x5, seat u 36th x1, seatU-36th x1 (record folder), Blockchain-U x3, lane U x1, control 'seat u 35th' x1 (now 'seat c 68th', with fallback to 'seat c 67th'). Left unrenamed on purpose: the kit folder seatU-35th (a real folder of that seat). Names keyed to the old seat: the two old output files (seatU36 draft and report) and the form-reference file seatU34 in the old provenance (dropped; the C 68th brief is the reference now). One mention in line 3 says "the earlier draft of this brief".

## Token sites (__TIME__): 5
Lines 24, 25, 26, 27 (the four clock times of Kam's answers; I typed none) and the SELF-CHECK line. The old COORDINATOR'S STAMP line is gone.

## Changes (old -> new)
1. Title: "who opens inheritance: open" -> executor or heir, waiting period, owner on record.
2. "READY FOR QA" -> "READY FOR GATE" (header, step 7, ORDER).
3. Plan wait: "written confirmation" -> "written YES"; push needs the coordinator's written YES.
4. Context: "75 percent one-line mail" -> 78 percent STATE plus CHECKPOINT instead of a push; 70 percent HANDOVER kept.
5. RULED BY KAM: one card quoted -> four answers verbatim with card ids, plus the not-chosen options.
6. Deleted "NOT his words: current owner... who opens... open".
7. Scope 1: designator = owner "signed in" -> owner on the document's record.
8. Scope 2: "caller as your plan proposes" -> designated executor or designated heir.
9. NEW scope 3: waiting period, owner can reject; constant 14 named, "coordinator's suggestion".
10. Scope 3 old (ordinary): "current owner" open -> owner on record, issuer if none.
11. Tests: added wait cases (approve inside the period, non-designated starter, owner reject inside it).
12. Plan item 2 (options for "current owner") -> the owner-on-record read: how, ownerless, failure refuses.
13. Plan item 4 (who opens: recommend) -> the waiting period items and questions.
14. Mutants: added skip-the-wait and approve-counts-inside-it.
15. STOP: added heir-start path, proof of death or administrator step.
16. Out of scope: added administrator confirmation.
17. Three build lines now explicit: generate before the first push; ServerAliveInterval=30; list every call site before gating a route.
18. Provenance cut to 4 lines of files I opened (old 13 lines cited GitHub, Linear and files I did not open).
19. The model-row, no-merge, no-deploy, one PR, no closing keyword (now stated) kept.

## Where the four answers leave something open (in the brief as Q lines)
- Q-HEIR: card 4 says "after the executor starts it"; card 3 lets the heir start. Wait, notice, reject, approver and whether the start counts as an approval are all unruled. Nothing built for it.
- Q-WAIT: "nothing counts" (refuse or store-and-ignore), where the end time lives, reject after the period, a new notice at start.
- Q-OWNERLESS: card 2 says the issuer counts when no owner is recorded; the document service read is unchecked.
- Q-DELEGATE: the delegated opener (index.ts 513) after owner-only opening. Not ruled.
- Whether 14 is configurable; who may execute when the heir started (kept as today, no licence to edit WHO_MAY).

## Doubts
- Card 1 shows a delivered artefact (seatS169_C3_KS-2049_comment_AMENDED.md), so "NOT YET IN AN ARTEFACT" is only partly true for answer 1. Heading kept as you ordered.
- The old draft kept the card unnamed in the PR body; I kept that, though the C 68th brief copies the ruling verbatim into its PR.
- The first drafter's gate-229 claim "owner cannot reject" is partly contradicted by his own report (owner admitted to reject while pending); not re-checked.
- The 14-day start for the heir path may need the same clock; that is yours to rule.
- The ordinal control 'seat c 68th' may count 0; fallback written.
- Cap margin is thin (147 bytes): any added word needs a cut.

## Model row
claude-opus-5-5, routing row C3, kept. A database change plus cross-service read plus waiting-period state is multi-file; do not drop to a cheaper row.
