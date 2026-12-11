# B3047 — DRAFTER COMMISSION: kit B3047A, seat X464, M577 inactivity timeout 180 -> 300 (Datasec/OXPd)

Commissioned by Tuesday (s549), 2026-12-11. Model: Opus (light device-setting kit; routing table row: drafter).

## The ruling this delivers (quote it verbatim into the kit's provenance; read it yourself first)
Kam, live board 2026-12-11 13:43:29 view=tuesday: "Decision datasec-oxpd-printer-timeout-300-1211: a — Set the lab printer to 300 seconds".
Verify with: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/decision_queue.sh show datasec-oxpd-printer-timeout-300-1211` (read the option a detail; it says a seat changes ONLY this one setting on the lab M577 from 180 to 300 seconds before Sunday's test, records the old value and can put it back). If the tool path differs, find it under 2_Project_Files/fleet/ and say so in the report.

## The template (read ALL THREE whole first)
- Kit: `2_Project_Files/tuesday/briefs/2026-12-09_B2944A_SEAT-X411_m577-inactivity-180.md` (as STAMPED by s521: its Stamp corrections C1-C4 are part of it: two forms on the page, the secret_read global, Form option pairs, census excludes own STATUS).
- Its drafter report `2026-12-09_B2944_DRAFTER-REPORT.md` and commission `2026-12-09_B2944_M577-INACTIVITY-180-DRAFTER_COMMISSION.md`.
- The outcome: today's/9 Dec note lines (0_Brain/daily_tuesday/2026-12-09.md, grep X411): BEFORE 60, one Save POST 200, AFTER 180, diff exactly one difference, SignIn/Leave 302; UNDO line `python3 -I <lane>/gate/ews_set_x411.py <lane>/logs/undo --from 180 --to 60 --execute`.

## The job
Write kit `2_Project_Files/tuesday/briefs/2026-12-11_B3047A_SEAT-X464_m577-inactivity-300.md` (target 6-10 KB, standalone, the X411 kit as the recipe, never an addendum to it) + `2026-12-11_B3047_DRAFTER-REPORT.md` whose LAST line is exactly `DRAFTER B3047A: DONE` (or `DRAFTER B3047A: BLOCKED <why>`).
The kit makes seat X464:
1. READ the current InactivityTimeout from the EWS first and REFUSE (STOP, question to Tuesday by mail) if it is not 180 (Kam's card says 180 -> 300; another value means someone changed it and he must hear it).
2. Set 300 with ONE Save, read it back, diff the whole form before/after: exactly one difference allowed, else STOP.
3. Sign out (SignIn/Leave), write STATUS with BEFORE/AFTER, the request count, and the UNDO line (--from 300 --to 180).
4. Reuse the X411 lane tool (find where ews_set_x411.py lives from the X411 kit; copy it into X464's own lane folder or call it read-only, the drafter decides and says why); the printer is at 192.168.8.157 per the pickup (re-check the X411 kit's address and say if they differ). Credentials by NAME only from /Volumes/Datasec_DEV/TUESDAY/4_Credentials/.env (OXPD_M577_ADMIN_USER / OXPD_M577_ADMIN_PASSWORD), never echoed, never written.
5. A census before touching the device: no other OXPd seat may be on the printer (copy X411's census, which reads December STATUS files; exclude own STATUS).
6. No records write by the seat: the C-entry for CLARIFICATIONS goes to the next records kit (R458), named in the report.
7. Hard stop 45 min after launch; STATUS final line format `DONE B3047A-X464: BEFORE <v> AFTER <v> | ...` or `STOPPED B3047A-X464: <why>`.

## Measure, do not predict
Run each command literal from the kit that is read-only (address ping/HTTPS head, tool --help or dry mode if it has one) and paste real output; anything not run is marked "not run". Do NOT contact the printer's admin pages with credentials, do NOT run any --execute. Read-only only.

## Report
FOUND / TESTED (and what was not) / HOW; the stamp slots Tuesday must fill; any question with a default.
