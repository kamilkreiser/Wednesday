# FOR RECORDS: MPSCALC-233 round 2 Part A and MPSCALC-316 of the MPS Commercial Calculator (kit B2298, seat M178), head 084724d4 (gate B2306: GO WITH FINDINGS)

For the records lane only, AFTER a landing of this gated head (its squash on main); nothing here is written into a
project file by the gate. Who decided every choice of this lane: the coordinator (Tuesday), as coordinator, inside the
product owner's 2026-11-30 ruling on card datasec-mps-clone-ref-and-length-words-1130, option a "Take both
recommendations" (ruled_ts 2026-11-30T07:33:04+11:00, read by the gate with `decision_queue.sh show`); its detail,
verbatim: "Copy names take the next free number; create and edit refuse a taken reference; the three messages use your
agreed unit wording. One change with its own review; nothing deployed." The split into Part A (this head) and Part B
(create and edit refuse) is the coordinator's design call (kit stamp S5, Q1); the ruling's "one change" becomes two
changes with a review each, and Tuesday tells the product owner on the board. Earlier rulings this keeps: C-119 (the
2026-11-11 acceptance "Refuse. Two quotes with one reference break the audit trail.", built by MPS #229), C-64 and C-108
(the agreed unit sentence). All RELAYED from the kit's THE AUTHORITY; the gate did not re-read CLARIFICATIONS.md or Jira.

**Nothing is deployed.** The landing is a squash on main; the CI package job keeps a 7-day artefact; an MPS hosted deploy
is a card of the product owner's.

## MPSCALC-233: STAYS OPEN (Part B)
- **The shared derived reference: CLOSED by this head.** A clone with no typed reference takes the source's reference
  with `-COPY`, else `-COPY-2`, `-COPY-3` and on, the first that the current version of no stored quote holds, looked at
  and stored under the store's reference lock (`QuoteStore.AddWithFreeRef`, QuoteStore.cs:161; QuoteEndpoints.cs:567-569).
  Cells C1 (three copies), C2 (after a typed `-COPY`), C3 (a typed `-COPY-3` stepped over: `-COPY-4`), C6 (eight
  simultaneous clones, eight references), and the three edited cells. Never refused.
- **The first acceptance line's NOT MET shape (records note 41502: a 100-unit source that ends `-COPY`): now MET**
  (cell C4: 93 letters + `-COPY-2`, 100 units, not the source's own). The cut never splits a surrogate pair at any
  number (cell C5; the gate's mirror probe of 5100 sources x 1199 numbers: 0 violations).
- **The typed refusal (C-119, MPS #229): unchanged** (`AddIfRefFree` byte-identical; cells N1 to N6 unedited and green).
- **The ruling's "create and edit refuse a taken reference": NOT BUILT (Part B).** `POST /api/v1/quotes` and
  `PATCH .../draft` still store a reference another quote holds, and they do not take the reference lock, so a create
  or an edit can still give a derived (or typed) clone's reference a twin. Part B is its own kit, drafted next with the
  **42-method fixture census frozen** (the kit's Reading 1: Part B on a prototype turned 164 rows of 64 methods red; three
  fixture edits left 120 rows in 42 methods in 23 files, MEASURED by the drafter), and its own G1 review. A restart loads
  persisted quotes as they are (any old shared `-COPY` pair stays).

## MPSCALC-316: the three messages DONE
- `quoteRef is at most 100 UTF-16 code units (an emoji counts as two) and customer at most 200.` (QuoteEndpoints.cs:1458,
  the agreed wording, unedited).
- `accountManager and deliverySite are at most 200 UTF-16 code units each (an emoji counts as two).` (:1472, edited).
- `opportunityNotes is at most {MaxOpportunityNotes} UTF-16 code units (an emoji counts as two).` (:1476, edited; 2000).
- The checks count `string.Length`, UTF-16 code units (:1470, :1474); cell C7: 199 letters + one emoji refused, 198 + one
  accepted. docs/API.md (the opportunity fields) says the same unit. `maxLength` unchanged (8 places at 100);
  `info.version` unchanged at 0.9.0-b103 (Q6).

## Owed lines (the kit's FACT 7, confirmed by the gate at the head; none edited by this lane)
- (a) Part B and its 42-method census (above).
- (b) The dev stub's derived copy name: `web/src/api/stub/purchaseQuotes.ts:295` `COPY_SUFFIX`, `copyRef` at :307-314,
  still gives every derived stub copy `-COPY` (its own store only; BACKLOG `[B2108-OWED-1]` already owes its refusal).
- (c) Messages that still say "characters", not named by the ruling: QuoteEndpoints.cs:173 (a reason), :382 (a comment);
  ALSO found by the gate: :192 (a reason of 1 to 500 characters), :435 (a rejection reason), :1289 (a correction
  reason), and the quoteRef message's "customer at most 200" at :1458 carries no unit word.
- (d) `src/MpsCalc.Api/Contracts/Dtos.cs:78`, `:80`, `:82`: the XML summaries of accountManager, deliverySite and
  opportunityNotes still say characters (not contract text).
- (e) `web/src/api/generated/SOURCE.txt` (and schema.ts's header) names the branch commit e260149d, which the squash does
  not keep on main; row `[B1703-OWED-4]` stands.

## Gate findings for the records (VERDICT.md)
- F1 Minor: docs/API.md:444 keeps the sentence that a cut source reference "still ends `-COPY`" (a numbered copy ends
  `-COPY-<n>`; the next sentence says so); QuoteEndpoints.cs:597's internal summary says "the 100-character bound".
  A words line for a later docs pass.
- F2 Info: Part B (above). F3 Info: candidate references after the first are not re-validated; safe by construction.
- F4 Info: the extra "characters" places of owed line (c). F5 Info: the seat's process slips (its STATUS RESIDUE 1-3),
  none touching the project or the repository.
