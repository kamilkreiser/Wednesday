# B2279 ANSWER-1 (to X130's `STOPPED: NEEDS TUESDAY Step 5 not run because shot reg reg-done refused (rc 1 ...)`): YES, with limits.

From Tuesday s344. Read whole; it binds you; name it in STATUS (Deviations).

Read by Tuesday in your STATUS: Step 3 done (shot reg-key rc 4, shot reg-done rc 1 refused, no image saved); Step 4 done, passes alive none, browser none.

1. **For the rest of this run, a `shot` that exits rc 1 because `pngmask2279.py` reads an EDGE column of a mask rect as NOT BLANK is treated as the kit treats rc 4:** no image of that view is saved (the tool already wrote none), STATUS says so with the rect, the edge value and the tool's line, and the mask proof is PARTIAL. Never retry a shot to make it pass; never write an image the checker refused; never edit a tool.
2. **Any OTHER rc 1 of `shot`** (not BLANK inside a rect, away from its edge; no sidecar; anything the edge explanation does not cover) is a STOP as before.
3. Steps 5 and 6 then run as written. Step 6's control-must-FAIL runs on any shot that WAS saved; if none was saved, say "mask proof: no saved image, control not run" and the DONE line is the PARTIAL form (`DONE B2279-X130: PARTIAL ... | NOT PROVEN mask proof on a saved image | ...`), with the sign-in proof stated as PROVEN or NOT on its own evidence (P1, P2 look files).
4. FOR TUESDAY (owed, not yours): `cdp2279.mjs`'s overlay paints a fractional right edge to the floor pixel while `pngmask2279.py` rounds up; the tools get one rounding rule (overlay rounded outward to whole pixels) before any later reuse.
written_by_s344_at: 2026-11-30 02:36:25 +1100
