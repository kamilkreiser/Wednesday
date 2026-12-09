STARTABLE: YES (after Tuesday's stamp; S2 BEFORE-VALUE should read 60)

# B2944 drafter report: kit B2944A, seat X411, the M577's Inactivity Timeout from 60 to 180 s

## BLUF
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2944A_SEAT-X411_m577-inactivity-180.md`: 7904 B (under 8 KB), 0 non-ASCII bytes, 7 Stamp slots `____`, last line `READ-WHOLE-BY-TUESDAY: ____`. Sidecar `.measured`: 12 claims, all measured. `stamp_check.py <kit>` rc 0, read list 33514 B.
- The seat writes one tool, `ews_set_x411.py`. It is built from copied lines of `ews_read_x402.py` and `ews_admin.py`, both named by line number. It runs one live call: sign in once, read the page (BEFORE), send ONE POST of the page's own form with `InactivityTimeout=180`, read the page again (AFTER), diff the two, sign out. The tool refuses before sending if the form's 18 field names, its action, or any field other than the token and the timeout differ from X402's 20:29 page. The undo is the same tool run with `--from 180 --to 60`. The kit marks it as Tuesday's to run.

## Facts re-measured (instruments)
- Card (`decision_queue.sh show datasec-oxpd-m577-inactivity-180s-1209`): status ruled, choice a, ruled_ts 2026-12-09T17:01:48. Option a detail is quoted in the kit. Its default text says "not before tonight's 19:00 test" and "after the time-out seat's read-only re-read confirms 60 seconds". X402 confirmed 60 at 20:29:39. The test2 rulings ran from 19:46 to 20:03. T01's STATUS (`fleet/state/s513/t01/STATUS-T01.md`) ends `STOPPED`.
- `kam_rulings_today.sh` (read 20:34:14, 46 rows): there is no word on the printer setting after 17:01. The rows after it (19:46-20:03) are about the test2 re-run and passkeys. The newest live row is at 20:03:06. The "printer ON" word of 2026-11-27 is not in today's window and was not re-read.
- Form: my HTMLParser read X402's signed-in page r03 (sha256 93e2c59ec8e9d8c209b5fc7ffe3e86c1d332b6a28930fc9ef41b2685faee0ad3) and the 2026-11-24 m09 page. Both have 18 controls in the same order, and their states differ in 0 fields. Neither has a `disabled` control. In the raw HTML the action is entity-encoded (`&#47;`); the parser decodes it to `/hp/device/DisplaySettings/Save`. Two controls are named `FormButtonSubmit`; the body sends only the first. BannerDescription is a textarea, so its value is its text (empty); `ews_admin.py`'s Form would miss this, which is why the kit adds `handle_data`.
- Prototype (`/private/tmp/claude-501/s/220868367051/scratchpad/b2944/proto.py`, offline only): the body has 15 pairs, 369 B. Diffs: r03 against r03 with 60->180 gives 1 difference; a planted copy that also changes KeyPressSound gives 2 (the control fires); r03 against m09 gives 0.
- Line pointers were printed by `sed -n`. `ews_admin.py` (sha256 4e79c0cf...): Form :89, build :126-169, POST :242-243. `ews_read_x402.py` (2edb6bda...): call :51-74, guard :52-53, asks_sign_in :110-112, sign-in :131-155. `envsecret.py` 53174619... (= X402's S6).
- Census of other seats on the EWS (20:35): of today's open STATUS files, X402 is at Step 3 and X407 at hosted. Neither last WORKING line is a device step. `<lane>` is absent. There are 0 x411/b2944 names in `<briefs>`. No STATUS file records a prior `DisplaySettings/Save` (control `DisplaySettings`: 4 files).

## Decisions (mine)
- D1: CSRFToken is left out of the read-back diff, because it can rotate. Whether it changed is printed.
- D2: before the POST, BEFORE is checked against X402's r03 (every field but the token and the timeout must match). This catches a manual change since 20:29.
- D3: the tool is specified by copied line ranges, not given as frozen text. A frozen tool would have pushed the kit over 8 KB. The offline test with a planted control has to fire before the live call.
- D4: stamp_check counted the template's REFUSE wording, which quotes the kit's own last line, as a read list (rc 4). I reworded that clause to "the kit's last line not stamped DONE by Tuesday" and added an explicit READ LIST.

## Questions for Tuesday (each has a default)
- Q-A: the 19:00 test condition in the card's default. Default: met. T01 STOPPED at about 20:00. Confirm no printer test is live at launch.
- Q-B: the "printer ON" word of 2026-11-27 was not quoted (it is outside today's rulings window). Default: Tuesday quotes it in S1.
- Q1-Q4 are in the kit, all defaulting to (a) STOP or FOR RECORDS.
- Model: Opus `claude-opus-5-5` (`models_latest.json`). This was the commission's choice, written as Tuesday's. The routing row is model-routing.md:94 (C4: "the irreversible step itself is P1 (Kam)", and Kam's ruling covers it). Launch: `BRIEF_SEAT_LEVEL=opus` inside the quotes, name `Datasec/OXPd2-X411`.

## UNMEASURED
- The answer to the Save POST (status, Location, any message), and whether the device applies the change at once.
- Whether the token rotates per page.
- Whether the EWS accepts an empty BannerDescription (marked `required`, form `novalidate`) when DisclaimerWindow is off.
- Whether anyone (Kam in a browser) is signed in to the EWS at launch.
- The seat's tool and its output lines (not yet written). No code was compiled or run against a device.

## Outside the fences
I made no HTTP to the printer, no git verb, no `cd`, and sent no message. Nothing under `4_Credentials`/`3_Access_Keys` was opened. `!CODING` was read only. I wrote the kit, its `.measured` sidecar (required by DRAFTER_RULES, a third file beyond the commission's two) and this report. Scratch is in `/private/tmp/claude-501/s/220868367051/scratchpad/b2944/`.

DRAFTER B2944: DONE
