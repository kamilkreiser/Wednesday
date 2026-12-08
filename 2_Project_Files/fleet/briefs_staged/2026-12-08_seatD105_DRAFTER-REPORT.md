# DRAFTER REPORT: Seat D 105th brief (k50 run from D 104th's kit)

## Checks
- Draft bytes: 10,321 (target 6,000 to 10,000: 321 over; hard cap 11,000 met).
- At-sign count 0; control, letter e count 770.
- Card id in full, `secuura-kintsugi-next-round-five-merges-1208`: 3 occurrences.
- Kam's sentence `Decision ...: b — Deploy all five now`: exact string present (python assert True). The "Kam answered card ... rollback or a fix." text is a byte-for-byte slice of the D 104th brief (python True).
- PROVENANCE: 11 lines, all match the form by regex, all paths exist (11 of 11). Last line is exactly `SELF-CHECK: <coordinator stamps this>`.
- HANDOVER.md re-hashed: sha256 b19d0f92cf5e47b2e4a42781c91b030bf0667a619e1b40ee3adb544e6943348b, 8,251 bytes (in the brief).
- Items cited and re-read: 1 (kitpaths), 3 (licence line), 4 (box date 20261208), 5 (run order), 6 (STOPs), 7 (rollback), 9 (REVISION), 10 (box at plan). All exist and say what the brief says.
- history.md now: `seat d 105th` count 0, heading 0; no seatD-105th folder (the glob only finds other lanes' 105th).

## Gaps and contradictions
1. Identity control: the brief's mirrored form says to use D 104th's heading as the positive control. history.md has NO D 104th heading (count 0; heading lines run only to 103rd at line 68). I changed the control to `seat d 103rd`. If D 104th wraps first, the control moves.
2. Sender: HANDOVER and DECLARED are silent on a 105th sender. REC104/tools holds none; `send_d104.py` is in plan_tools and hard-coded to 104th (DECLARED). The brief orders a counted-edit copy in REC and asks the seat to say if it finds a ready one. I could not open send_d104.py to confirm it refuses other seats; DECLARED says only that it was edited to 104th.
3. HANDOVER item 5 does not list the run order itself: it points at REC103/STATE.md "Run order" with k50 names, and admits it did not re-derive it. The brief makes the seat confirm it from code lines, but REC103/STATE.md is not in its read-in; I did not open it.
4. SKIP path is not in the kit's documents. K_summary says swapset HELD drops tenant-provisioning, but golic needs order sha16 07d684428d2b395e, bphase5 D2b requires order equal to the GO's two, and the driver and launcher fix the order originate, tenant-provisioning. Whether originate alone passes any of them is unknown; I asked it as numbered item 1 of the plan mail. Not tested by me.
5. HANDOVER item 6 says verify_build REBUILT 3 (originate, migrations, tenant-provisioning). The build builds tenant-provisioning even on a SKIP, so it stays rebuilt but unswapped; the later sweep and REVISION draft (40 __X__) assume both swaps.
6. HANDOVER item 3 and the gate keep the licence file in REC104/mail, not in the seat's REC. The brief says "licence file" only; the path is the kit's.
7. K_summary open point 1: tenant-provisioning's rollback node and alpine versions unmeasured; basecheck is the safety net (HANDOVER item 6 names it).
8. K_summary's "HANDOVER 23:xx" times and the HANDOVER's own heading give launch times; no clock typed from memory in the draft except 2026-12-09T00:00Z from HANDOVER item 4.

## Not done
I opened golic_d104.sh and bswap_d104.sh only through grep lines; I did not read the kit tools whole. K_summary was read whole by me; the brief's "I did not read" line lists it as the coordinator's non-read, as commissioned.
