# For Kam: texts for Peter's and Stuart's tickets, from your answers of 29 November

Nothing below has been posted or sent. These three tickets carry Peter or Stuart as creator and subscriber, so no agent writes on them. For each: say **post it** (a board seat posts the text as it stands), **I'll do it**, or **leave it**. The texts were drafted by the board seat (Seat S 139th) from your cards and copied here by program, unchanged.

## 1. KS-1385: a line for you to send Stuart

Your answer: S sends the identity block on the anchor call.

> On KS-1385 the choice is (a): S sends the identity block on the anchor call. For a new version that call is POST /api/documents/{newId}/anchor, which your 10 November comment says S sends with an empty body, so add the top-level identity block there. From reading Platform K's code at develop 5e6f287b591a (read, not run), that route already forwards the block and anchoring accepts it, so K needs no change.

The seat read Platform K's code for this (read, not run). Not read: how the gateway handles that request body, and whether S's actual block fits K's identity schema.

A record comment for the ticket itself, if you want one posted:

**BLUF:** Ruling recorded: S sends the identity block on the anchor call. By a code reading Platform K needs no change.

## Recommendation

No action from this comment.

## Detail

- Card `secuura-ks1385-version-anchor-identity-a-or-b-1129`, recorded in the decision store on 2026-11-29. Kam chose option a, "S sends the identity block on the anchor call" (the option's label).
- The card's detail: "No change on Platform K by the code reading; Stuart changes his side to send it. I draft a short factual reply for you to send him."
- The reading is about `POST /api/documents/{newId}/anchor`, the call that anchors a new version: at develop `5e6f287b591a` it forwards a top-level identity block from the request body and anchoring accepts it. This was read, not run.
- Next: Stuart changes his side to send the block on that call.

## 2. KS-1703 (Peter's ticket): both answers in one comment

Your answers: governance participants and proposals stay deliberately shared; data exports inside one company are limited to the creator and administrators.

**BLUF:** Two rulings recorded: the governance reads stay shared, and data exports inside one company are to be limited to the creator and administrators. Nothing is built.

## Recommendation

No action from this comment.

## Detail

- Card `secuura-ks1703-governance-participants-reads-1129`, recorded in the decision store on 2026-11-29. Kam chose option a, "Yes, deliberately shared" (the option's label). The card's detail: "Stays as built; the rule is written down on the ticket."
- Scope of that ruling here: governance participants and proposals, and timestamps read by id, are deliberately shared. This ticket's open half is wider than first named: proposals (comments 8ebaebde, 8e2bb029) and timestamps by id (99fd9add, b105d691).
- Card `secuura-ks1703-same-company-export-reads-1129`, recorded in the decision store on 2026-11-29. Kam chose option b, "No: the creator and administrators" (the option's label). The card's detail: "A change: built, gated, Kintsugi first."
- Next: the export change is to be built, gated and taken to Kintsugi first. It is not started.

**One clause to check before this is posted.** The draft says timestamps read by id are deliberately shared too. Your card asked about participants and proposals; timestamps were mentioned in its summary, not in its question. If you did not mean timestamps, say so and that clause comes out.

## 3. KS-1387 (Stuart's ticket): one no-cache build, then close

Your answer: a seat builds the governance, analytics and billing images with no cache at a named commit on this Mac; if clean, the close and a line for Stuart come to you. Nothing is built yet.

**BLUF:** Ruling recorded: one no-cache image build, then a close if it is clean. Nothing is built yet.

## Recommendation

No action from this comment.

## Detail

- Card `secuura-ks1387-close-or-cold-build-1129`, recorded in the decision store on 2026-11-29. Kam chose option a, "One no-cache build, then close" (the option's label).
- The card's detail: "A seat builds governance, analytics and billing images with no cache at a named commit on this Mac and records the result; if clean, I bring you the close and a line for Stuart."
- Next: a seat builds governance, analytics and billing with no cache at a named commit on this Mac and records the result; if clean, the close and a line for Stuart come to Kam. Nothing is built yet.

**Something the seat found on the ticket that bears on this.** Stuart's own comment of 19 October says the earlier rebuild did not pass a no-cache flag, the cache was warm, it does not close the ticket, and nothing on Platform S waits on it. The seat's point: a clean no-cache build on the repository's lock files closes the cache question, but cannot by itself tell "the fix removed the error" from "this layout never produces the error". The build is still what you chose; this is so the close, when it comes to you, does not claim more than the build shows.
