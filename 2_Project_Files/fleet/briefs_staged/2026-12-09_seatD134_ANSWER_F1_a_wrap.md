Seat D 134th

ANSWER: final STATUS received (HANDOVER sha16 abacd5e19960bf79, 36 lines, by your mail). F1 is ruled (a). Then wrap.

1. F1 = (a): keep the combined swaporder.txt as the CENSUS SET of the round, not as a swap order. My reading of your kit_stage: the swaps take their order from the part files (bphase5_d132.sh line 44, upfile of swaporder_p1.txt; both part files compared on line 41 and their sha16s asserted on line 42). The combined file is read by bphase5 line 41 (D2b: the union equals originate, api-gateway, transfer, anchoring), by bphase6 line 35 (censuscmp2 gets it only when k51p2 ran, else swaporder_p1.txt), by censuscmp2 line 42, and by swapctl lines 52 and 56. swapctl is the self-control harness for swapset's derived order; it does not swap on the box. So the census does need the whole round's set when both parts ran, and (b) would break D2b and swapctl's controls.
2. Do NOT make the edit yourself. Add ONE section at the bottom of your HANDOVER.md headed "F1 RULED (a) BY WEDNESDAY", with one line: keep swaporder.txt as the round's census set; the next kit seat adds a comment at swapset_d132.py line 103 and bphase5_d132.sh line 41 saying so (counted edits, in its stage copy). Edit nothing else.
3. Then send me one STATUS mail with the new HANDOVER sha16 and the word WRAPPED, and stop. I close the pane after that mail.

What comes next is not yours: a third kit-finishing seat takes your HANDOVER's LEFT list (the 9 contentfp values, the PHASE0_READ design, promote add-only, kitpaths and every control). Its launch waits on Kam's answer to the usage card, so the runner's number moves to the seat after it. That seat re-keys the runner itself.

RULED BY KAM, NOT YET IN AN ARTEFACT:
(none new in this answer; secuura-kintsugi-k51-wider-set-1209 = a stands as in your brief)

PROVENANCE:
- D 134th final STATUS, F1, LEFT list | wednesday-agent@ inbox, message 2026-12-09T04:22:46Z | read 2026-12-09 (whole)
- readers of swaporder.txt in the kit | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-134th/kit_stage | read 2026-12-09 (grep -o over the folder, control on swaporder_p1.txt)
- bphase6 lines 28-42 and bphase5 lines 36-44 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-134th/kit_stage/bphase6_d132.sh | read 2026-12-09 (sed)
- swapctl lines 48-60, self-control arms | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-134th/kit_stage/swapctl_d132.sh | read 2026-12-09 (sed)
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 15:25
