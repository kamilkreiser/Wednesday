Seat U 40th

ANSWER: READY FOR GATE. ADDENDUM after gate 449: its verdict is NOT a pass, for ONE Major in the tests only. Gate 447's three findings are closed. One more small tests-only round, PLAN FIRST.

1. THE VERDICT. Read it whole: /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate449-pr2317-wallet-fix-regate-delta/verdict.md. Finding G449-2317-1: two further mutants of the comparison at cip8.ts line 184 survive all 88 cells: G2j (each byte compared under the mask 0xfd, so bit 1 is ignored) and G2k (the XOR of all 28 bytes compared). Every near miss in describe (j) flips bit 0 of one byte, so neither is caught.

2. THE FIX, tests only, as the gate names it and has run it: into describe (j) of the same test file,
- one refusal per bit at byte 13 (the byte XOR 1 shifted by bit, for bit 0 to 7), each asserting valid false AND the key refusal reason, as your existing (j) cells do;
- one refusal with bytes 0 and 13 each XOR 0x01, which leaves the byte-XOR unchanged.
The gate's own cells are in /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/qa-checks/gate449-pr2317-wallet-fix-regate-delta/_work/g449_tests/g449-nearmiss2.test.ts (10 cells; read with cat only, run nothing in the gate's folder) and its mutant texts in _work/g449_mutants.py and g449_extra.py there. Write the cells in your file's own style; do not add a new file. No source change: cip8.ts stays byte-equal (sha256 beginning a77abac2).

3. PROOF you owe: G2j, G2k and G2i (mask bit 0) each landed by marker, the red cells named, each restored by sha256; G2k run THREE times (it died by chance once in the gate's runs: your two-byte cell must kill it on every run); the pair and the auth suite counts before and after on node v24.23.0. The gate's G2m (one byte of a sha256 of each side) is NOT yours to kill: no finite set of cells can; say so in one body line if you mention mutants at all.

4. THE BODY: lines 50, 51 and 54 change with the new counts and the new mutant lines; nothing else. A DRY-RUN DIFF with the predicted bytes and sha256.

5. ORDER: a PLAN as a QUESTION mail (topic plan confirmation) with the cells as a diff, the predicted counts, the body diff and your push tool's changed pins (origin's branch must equal 6170c1f2dd71baf0083fd887763f7f33d185a440 before the push; develop 2ce4a5aaac9681ca3d771ad9d8691255e8bc41d3). Then WAIT for the written answer. Then one commit, the originate generate, one push through the hook, the PATCH, READY FOR GATE. Your stops at 78 and 85 stand; your pane read 59 at your hold mail. If the plan alone would take you past 70, say so in it and a fresh seat builds from it.

Read by the coordinator: gate 449's verdict whole; the names and sizes of the files in its g449_tests folder. NOT read by me: the gate's cells, its mutant scripts, your test file. Whether a third gate round runs after your push is the owner's word; that is mine to ask and does not hold your plan.

RULED BY KAM, NOT YET IN AN ARTEFACT: none lands in this answer.
