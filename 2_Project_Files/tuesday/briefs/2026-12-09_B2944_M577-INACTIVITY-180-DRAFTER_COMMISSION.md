# COMMISSION B2944 (Tuesday s520, Wed 2026-12-09): drafter for device kit X411, the M577's inactivity time-out 60 -> 180 s (Datasec / OXPd_2 only). Read only except the two output files.

WHO DECIDED: Kam, card `datasec-oxpd-m577-inactivity-180s-1209` ruled a at 17:01 today ("Set the lab printer to 180 seconds"; check it with `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-m577-inactivity-180s-1209` and quote its option detail in the kit). The kit shape, steps and limits are Tuesday's.

Measured today: X402 Step 1b read `DEVICE INACTIVITY: 60 s` (field `InactivityTimeout`, range 10-300) at 20:29 (`'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2910A_X402_STATUS.md'` line 11). Its read tool is in `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2910a-x402/gate/'` (READ-ONLY to you and to X411: X411 copies it).

Outputs: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2944A_SEAT-X411_m577-inactivity-180.md` (under 8 KB, standalone, Stamp `____` slots in the labelled shape of `.../tuesday/briefs/2026-12-09_B2910A_SEAT-X402_oxpd1-panel-timeouts.md`) and a report `..._B2944_DRAFTER-REPORT.md`, last line `DRAFTER B2944: DONE` or `DRAFTER B2944: STOPPED <reason>`.

## What X411 does (one device seat; no repo commit, no code)
1. Read before writing: one EWS sign-in (credentials by NAME through `envsecret.py`, as X402's tool; never shown, saved, on argv or in env), GET `/hp/device/DisplaySettings/Index`, save the page to the lane, parse EVERY form field of the DisplaySettings form (names and values), print `BEFORE InactivityTimeout <n>`.
2. Write: ONE POST to the form's own action (`/hp/device/DisplaySettings/Save`, read from the page, not typed) carrying every field exactly as read except `InactivityTimeout=180` (plus the page's anti-forgery token if it has one). Study `'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2044/gate/ews_admin.py'` `set` verb (it POSTs a Save form for another page) for the shape, and say in the kit which of its lines the seat copies. No other page, no other field, no OXPd call.
3. Read back: GET the page again, diff every field against step 1's: exactly one field changed, `InactivityTimeout` 60 -> 180. Any other difference: STOP and report it (do not try to undo by guessing; print both values).
4. Sign out (`/hp/device/SignIn/Leave`). A refused or unconfirmed sign-in is `NOT DONE: sign-in refused`, never a second attempt (five refusals lock the admin account).
5. Final line `DONE B2944A-X411: InactivityTimeout 60 -> 180 (read back)` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>`. The undo is the same POST with the BEFORE value: write it in the kit as Tuesday's to run, not the seat's.

Device rules: the printer is ON from Kam's word of 2026-11-27; no printer session is booked tonight (check `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh` for any newer word and quote it). X402 (live, panel code) does not touch the printer again; X411 must not run while another seat is signed in to the EWS (the kit checks other seats' STATUS for an open device step). For every frozen sentence: measure it (the saved page `m09__hp_device_DisplaySettings_Index.html` under `<project>/.tools/b2044/ews/m1/` shows the form shape from 2026-11-24) and write the measurement in the kit. Never open a file under `4_Credentials` or `3_Access_Keys`.

Model: Opus (an irreversible-looking device write, small; Tuesday's choice, written as mine). Reply under 60 words.
