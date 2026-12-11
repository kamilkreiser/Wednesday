# B3072: Tuesday's rulings on the FOR-TUESDAY items of the four OXPd flow-1 kits (Tuesday s557, Fri 2026-12-11 evening)

These are Tuesday's rulings, written as Tuesday's (not the product owner's). Each lane's Stamp slot S4 carries its section below verbatim. Sources read by Tuesday s557 before ruling: fix reports B3071A, B3071B, B3071C, B3071D (whole for A and C; the FOR TUESDAY sections for B and D); kit A lines 13-17, 47, 63; kit C lines 12-18, 38, 54; `decision_queue.sh show datasec-oxpd-q03-card-interop-1118` (status ruled, choice a "Full sharing", ruled_ts 2026-11-19T03:34:11+11:00).

## Lane A (kit B3068A, seat X477, card blob codec): Q7 (security)
RULING (b), narrowly:
1. The GHASH multiply (SPEC 5, the standard's Algorithm 1) is written WITHOUT any branch, conditional expression (`if`, `?:`, `switch`, `&&`/`||` on a value), early exit, or array/span index that depends on a bit or byte of H, X, Y, V or Z. Each per-bit selection uses an all-ones/all-zeros mask made from the bit (for example `ulong m = 0UL - bit;` then `z ^= v & m;`), and the reduction by R (0xE1 || 0^120) uses the same mask form on V's low bit. The loop runs exactly 128 times per block. Spans and arrays are indexed only by loop counters.
2. The 48-bit derived nonce is FIXED by the Workpath card format, which the product owner's card datasec-oxpd-q03-card-interop-1118 (ruled a, "Full sharing") requires to be byte-compatible. It is a LIMIT, recorded in SPEC 6 exactly as kit:63 words it (collision near 2^24 cards per key, one key for every customer: two colliding cards share a keystream). Not changed here.
3. Named limit for item 1, added to SPEC 6 Limits: "the multiply is constant-time by construction in the C# source (no branch or index on key- or data-dependent bits); the JIT's machine code and real timing are NOT measured; no cell tests timing."
4. Enforcement: the lane's G1 gate security reader checks the multiply's source against item 1 line by line and names any branch or index it finds as a NO GO. The seat itself prints the multiply's method body into STATUS at Step 5.
So: SPEC 6 Limits hold the nonce (item 2) and the line of item 3; it does NOT hold "a GHASH whose time depends on H".

## Lane B (kit B3068B, seat X478, card pages): Q1-Q4 (what a person sees)
RULING: Q1 (a), Q2 (a), Q3 (a), Q4 (a), the drafter's defaults, as Tuesday's ruling under the product owner's flow-1 instruction of 2026-12-11 17:25 (build flows 1 and 2). Limits on it:
- Q3: the 21 texts are DRAFTS; the product owner may reword them.
- This commit serves nothing. Before lane F (wiring) serves these pages on ANY host, Tuesday sends the product owner a rendered screens PDF of every page and state (the phone sign-in screens precedent) and nothing is deployed before he has had it.
No redraft of SPEC 2/3 or CS01/CS02 is needed (every answer is (a)).

## Lane C (kit B3069A, seat X479, 1.9 card trigger handler): Q2 and Q7 (security)
Q2 RULING (a): answer the HID trigger with the read AND `ReserveAuthenticationContext`, read first. Reason: it is the flow-1 sign-in the product owner asked to be built (2026-12-11 17:25). Limit: nothing is wired in this lane (Q4: the seam stays off every route), so no device shows the effect until the wiring lane and a device run; the first observation is at a device session.

Q7 RULING (a), NARROWLY, for this lane only:
1. Accepted ONLY while the signature seam stays off every route (Q4). The kit's AR Limits sentence at kit:18 is written as frozen.
2. What already bounds the risk (kit lines 14-15, 17, read by Tuesday): the completion is decoded only for a device whose signing client verifies (HMAC, client id compared by `FixedTimeEquals`), only when that device has ONE unexpired pending read this handler created (lifetime 10 s default, 2 min maximum), and the pending entry is dropped on first use.
3. REQUIRED BEFORE THE SEAM GOES ON ANY ROUTE (the wiring lane F1-F, or whichever lane first registers this handler on a route): the endpoint passes the operation id it issued to the handler; the pending entry records it; `CompletedAsync` decodes only a result whose operation id equals the recorded one, and refuses (returns, nothing decoded) otherwise, with a cell for the mismatch. A wiring kit without that is refused at Tuesday's stamp. Recorded by Tuesday in the handover OWED list and in the wiring lane's commission when it is written.
4. The relayed coordinator note (P1 / K2c, and drafter report B3069's line on `HidStartReading` with a callback) is NOT a kit question: Tuesday cards the product owner on whether the 1.9 card trigger fires without the accessories callback, default "measure at the next device session". Nothing in this lane waits on it.

## Lane D (kit B3069B, seat X480, 1.9 device registration)
No FOR-TUESDAY kit items. The relayed note is the same question as lane C item 4 (one card covers both).

RULINGS B3072: DONE
