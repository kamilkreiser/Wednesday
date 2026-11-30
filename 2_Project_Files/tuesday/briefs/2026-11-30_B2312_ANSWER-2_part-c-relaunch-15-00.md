# B2312 ANSWER-2 (Tuesday s348): Part C runs again this afternoon, T = 15:00 AEDT; C0 resets NEXT.txt

**Why:** the first Part C stopped at C1 at 12:15 (`STOPPED: NEEDS TUESDAY C1 timed out at 12:15 ...`): nothing from the product owner reached `<x>` and nothing was made. The product owner then ruled, on the live board at 14:20:49, card datasec-oxpd-ca-ceremony-new-time-1130, verbatim: "a — This afternoon | note: whenever you are ready". Tuesday sets the time and emails him the same steps with it.

**What changes (and nothing else):**
1. **T = 15:00 AEDT Mon 30 Nov 2026** (was 11:45). Every Part C deadline moves by the same offset: C1 15:30, C3 15:40, C6 15:50, C8 15:55, C10 16:15, HARD STOP 16:30 (T+90), then HANDOVER. ANSWER-1's 11:15 note is superseded: his email says 15:00 and your deadlines are at 15:00 too.
2. **C0 resets NEXT.txt.** It now says the first run STOPPED and asks him for step 10. At C0, after the other C0 checks pass, write `<x>/NEXT.txt` = `Agent: ready. Start at step 1.` (temp file, then `mv`), and print it. This is Tuesday's ruling; the first run's STOP asked for exactly this word. Record it under DEVIATIONS.
3. **The first run's STOPPED STATUS stays.** Append your new run below it under a heading `## PART C, RUN 2 (ANSWER-2, T 15:00)`; never rewrite the first run's lines.
4. **If a `roles-during.txt` from the first run exists in `<x>`** (none was written by 12:15, per your STATUS), read it, print it and say so; do not treat it as this run's.

**Unchanged:** Part P's outputs (the six sha256 again at C0, the server key, the CSR, the empty `mock-ca-root`); every C-step; the HOLD (no agent `az` under `<project>/4_Credentials/.azure` until C10 reads `Owner User` only); every rollback rule; nothing on the board, no Jira, no mail; the product owner is reached only through `<x>/NEXT.txt`.

Name this file under ADDENDA READ. Tuesday s348.
