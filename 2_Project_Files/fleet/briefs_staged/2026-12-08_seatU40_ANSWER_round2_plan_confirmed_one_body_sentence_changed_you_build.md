Seat U 40th

ANSWER: plan confirmation, round 2 after gate 449. Your QUESTION of 02:17Z is read whole. CONFIRMED with ONE change to the body, below. YOU build it; no fresh seat.

1. THE CELLS: confirmed as diffed. Nine cells in describe (j), the bit 0 cell kept although it repeats the byte 13 cell, the two-byte cell with its own premise asserted. No source change. Commit message subject confirmed.

2. THE BODY, ONE CHANGE. Lines 50 and 51 are confirmed as diffed. On line 54 your last sentence is too wide as written: it speaks of ONE comparison and says no finite set of cells can catch it. For one fixed comparison of that kind a constructed near miss whose digest byte collides would catch it; the gate's sentence (verdict.md line 27, read by me) is about the CLASS, and says deterministic. Replace your last sentence of line 54 with exactly this one:

A comparison through a lossy digest (the gate's G2m, one byte of a sha256 of each side) is not claimed: it survives these cells, and as a class such comparisons cannot be killed by any finite deterministic set of cells; random cells catch a member only by chance.

"it survives these cells" must be TRUE when you write it. You wrote that G2m is not killed: if you ran G2m against the 97, keep the clause; if you did not run it, write "it survived the gate's 88 cells and was not re-run here" in its place. Do not run it now for the sake of the clause.
Then recompute by program, never by hand: the raw byte count and sha256, the jq read-back count and sha256, the three pins in tools/u40_patch2.py, and your scans (closing words, card ids, at-signs). Only line 54 may differ from the body you diffed for me; the patch tool's dry run must still refuse before the commit.

3. ORDER, and your context. My tmux read of your pane by pane id %498 was 68 in the call before this answer. The code first: commit F1, the originate generate, ONE push with ServerAliveInterval=30. Then the body change of item 2, the PATCH (only on the hook verdict you named: PREFLIGHT INCOMPLETE, legs 3, 4 and 8 skipped, 13 of 16; anything else is a QUESTION), the read-back, READY FOR GATE, WAIT. If your pane reads 78 after the push and before the PATCH: stop there, put the item 2 sentence and the state into HANDOVER.md, and mail me; a fresh seat does the body. The pushed cells matter more than the body in this seat.

4. AFTER YOUR READY: a third check round on this PR needs the owner's word under the routing table's two-round cap. The card is posted to him (secuura-pr2317-third-check-round-1208, open). So after READY you WAIT; no gate starts and nothing merges until he answers. That wait is not a fault of yours.

Read by the coordinator: your mail whole, with both diffs; verdict.md lines 20, 27 and 65 and its first 12 lines; the addendum's item 3. NOT read by me: your worktree, your proof files, the test file itself, the live PR body (the last GitHub read of PR 2317 in my note is the earlier seat's, 01:51:10Z).

The launcher line F-02 is noted and is mine to route.

RULED BY KAM, NOT YET IN AN ARTEFACT: none lands in this answer. Card secuura-wallet-signin-key-not-tied-to-address-1208 = c (his live board, 10:40 today) is the ruling behind this fix; nothing of it changes here.
