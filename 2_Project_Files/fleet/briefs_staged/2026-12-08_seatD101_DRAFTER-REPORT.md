# Drafter report: Seat D 101st brief (Kintsugi clear, then k49 at a884cf7f3765)

Brief: 2026-12-08_seatD101_kintsugi_clear_then_k49_DRAFT.md in this folder (about 15.4 KB, at or under the D 98th brief's 15,412 B). No at-sign. SELF-CHECK carries the literal <STAMP>.

## Read whole
The card (python json read of decisions.json, that one card); the D 98th brief, its ANSWER, the D 100th brief and drafter report; D 98th HANDOVER, STATE, DECLARED; D 97th brief mail/00_brief.txt lines 46 to 100 (authority, pin rule H2, set rules, kit re-key, rollback), plus greps of D 98th mail files for "auth" and "kyc".
## Read in part or by grep only
D 98th mail/01_plan.txt (head), history.md (ordinal counts, line 83), EXPIRING-GRANTS.md (lines 11 and 13 by grep).
## NOT read
The kit scripts and any runner refusal line; the box; develop now; PRs 2308/2309/2310 and their diffs; ancestry of 43507b009dfc in a884cf7f3765; D 96th/D 95th records; any docker listing of the box.

## Where each thing came from
- Auth hold: D 97th brief line 50 (register bracket: auth LEAVES HELD once Azure email settings are set and verified; "auth shipped at k47"); D 98th STATUS B line 37 ("auth and originate are held; originate and migrations are also behind KS-2400 at this pin"); DECLARED item 5 ("auth and originate are refused as unplaced (not held)"); HANDOVER item 5 ("auth/originate 013afdf5ed42"), STATE (no reason given).
- Non-tip precedent: D 97th brief H2 (line 63): "if develop has moved past the pin, you still deploy the pin and nothing newer"; D 98th deployed pin 43507b009dfc with tip efe2a42553e3 (HANDOVER FINAL, STATE line 3).
- k49, REVISION figures, rollback form, Phase 0 stamp, 37 priors: D 98th HANDOVER items 1, 11 to 13, 19. Costs: STATE line 18; D 97th brief line 59.
- Section shapes, context lines, GO line (B), disk gates: D 98th brief, ANSWER lines 17 and 22. Read-only standing lines: D 100th brief.

## Departures from the forms
- Three phases and three mails (plan, `GO CLEAR (Seat D 101st): list sha256 <hex>`, then a second plan and `GO KINTSUGI` for PHASE D). The forms have one plan and one GO; the second plan is my reading of "hard stop after the plan" plus "migration named in the PLAN". Tell me if you want PHASE D's derive and GO folded into the first mail (the draft does the derive in PHASE P so the first plan can size room).
- The GO subject word CLEAR and the subject `QUESTION: plan, image list and k49` are my coinage, not from a form.
- No "launcher FIRST ACTIONS skipped" line and no model-routing citation beyond the form's row C6 (not re-read). No quarantine/clone move-at-wrap steps (D 98th wrap was Wednesday's word; left to her wrap ANSWER).
- PROVENANCE shortened to path-level lines; 'not read' sentences are above it as ordered.

## Doubts
1. The auth hold is unresolved in the record I read: register bracket says it LEFT held and shipped at k47, but D 98th's STATUS B and HANDOVER still call it "held", and the card says "held on an older build". The drafter found no written reason for a 7 Dec hold. "Held" may only mean "not in the k48 set" (Kam: "The rest waits"). The brief makes the seat decide from the record and ships the sign-in fix only if the hold is over.
2. Deploying a non-tip commit: nothing read conflicts, and k48 is precedent, but the kit's scripts were not read. Kit constants hard-code 43507b009dfc as pin AND as the box's current base for security/anchoring (D 97th brief line 94 lists such greps): a blanket re-key to a884cf7f3765 would be wrong; the brief says so.
3. Whether 43507b009dfc is an ancestor of a884cf7f3765, and the 3-merge claim, are the card's compare (carried); the seat checks by merge-base.
4. PR 2308 (KS-2400 build fix) is in the range and touches Dockerfiles; the box builds from its local node:24-alpine (3.24.1) and this Mac's is 3.25 (D 98th HANDOVER item 4), so D 98th's "reproduce the running image locally" mechanism may not work. Unknown what 2308 changes; the brief asks the seat to read it and say.
5. The card names auth and kyc; the set derive may pull in more (shared changes, originate/migrations now buildable after 2308). The brief makes any extra service, anchoring especially, a QUESTION, not part of the round. kyc had `.env.local` as env_file at 013afdf5ed42 (D 97th brief line 50): recreate picks up the ACS pair; brief flags it.
6. Tag removal vs image freeing: the newest Phase 0 tag is on 33 images and older stamps mostly point at the same image ids as running images, so many "removals" would free nothing; the brief asks for freed-space arithmetic. This is Docker general knowledge, not read in the record. If the seat's REMOVE list frees too little, the larger store is the build cache (D 97th HANDOVER item 3: 76.88 GB, 23.11 GB reclaimable at 7 Dec) which this card does not cover: a new card.
7. Whether the kit's runner can run an image removal at all (write-token refusal): not read; the brief routes it to a QUESTION. Register line numbers: row 11 (renewed, "every Kintsugi deploy is its own card first") and 13 (close on merge) by my grep today; the D 98th form's numbers have since shifted.
8. The statement "Ordinal: 101st = 0, control 100th heading line 83" is my read of history.md today; the D 100th wrap entry exists there.
