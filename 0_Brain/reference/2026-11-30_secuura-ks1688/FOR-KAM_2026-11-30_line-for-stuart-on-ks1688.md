# For Kam: one line for Stuart on KS-1688 (a draft; yours to send, or tell me to post it on the ticket)

Date: 2026-11-30. Drafted by Wednesday. Nothing has been sent or posted.

## Why this exists

On 20 October Stuart answered the KS-1688 question on the ticket and offered two ways to handle the organisation-merge edge. Your card `secuura-ks1688-org-merge-edge-which-side-1020` chose option a the same day. That choice was not written on the ticket (read by Wednesday on Linear, 2026-11-29T14:21:59Z: three comments, the last one Stuart's of 20 October).

## What Stuart wrote (his words, from KS-1688; the first and third sentences read by Wednesday on Linear, the second as the board seat quoted it from the same comment)

- "In the normal case, no: S only ever versions documents it originated itself, under the same organisation's key."
- "Two ways to keep it working: K accepts the surviving organisation when the originating connector's organisation has been erased, or S gains a "transfer issuer" call to make before it versions — say which you prefer and S will file its half"
- "So closing step 2 costs S nothing provided (a) the lineage-root / create:connector sequencing you describe holds, and (b) the merge edge is handled one of the two ways named there."

## What you chose (the card's option a, its label and detail as the store shows them)

- Label: "S adds a 'transfer issuer' call before it versions"
- Detail: "Explicit and auditable: K is told about the merge and records it. Stuart files S's half, we build K's receiving end. Recommended."

## The draft line

> Stuart, on KS-1688 and your two ways for the organisation-merge edge: we prefer the second, S gains a "transfer issuer" call to make before it versions, so K is told about the merge and records it. Please file S's half; we build K's receiving end. The source-access check on the version route itself is being built now, after KS-1557's fix as you set out.

## What I am doing meanwhile

A build lane for KS-1688 is being briefed (to a pull request and a QA gate), under your 20 October card whose chosen option says the fix is built after his answer. Whether K's receiving end for the transfer-issuer call is in that first pull request or a second one is a question the build brief answers from the code; I bring it to you if it needs a choice.
