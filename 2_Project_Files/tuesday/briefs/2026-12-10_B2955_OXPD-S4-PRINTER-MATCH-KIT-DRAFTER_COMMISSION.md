# COMMISSION B2955 (Tuesday s524, Thu 2026-12-10): DRAFTER of build seat kit X415, the S4 printer match step of OXPd's phone sign-in by link. Datasec / OXPd_2 only. You DRAFT; you do not run, stamp or launch the kit, and you write nothing in any project folder.

## Why (Tuesday's handover, read at source)
B2939 found at main 3ab03792 that the printer draws the Refused end once the phone reaches Matching (`src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs:387-388, :536`): the printer match step (S4) is NOT built. Kam's card datasec-oxpd-passkey-phone-test-1209 = a commits Tuesday to "S4 build started, full test carded when it lands". The full passkey + printer test needs it. OXPd is first priority (Kam: working copy before Christmas; as many agents as possible to 2026-12-25).

## Read whole
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2939_PHONE-SIGNIN-PASSKEY-TEST-READ_REPORT.md` (section 3, build B: match and cancel routes, ServerHost's two MapPost lines, the cells, README; section 2 the route map).
- Template, the last OXPd build kit and its prep: `.../tuesday/briefs/2026-12-09_B2927A_SEAT-X405_*.md` (find by `ls | grep -i B2927A`) with `..._B2935_*` and `..._B2953_*` (copy the shape: STATUS channel, REFUSE AT ONCE, Step 0 measured inputs, owned paths, heavy-slot rule, hosted run, READY line, Stamp slots).
- `<OXPd_2>/CLAUDE.md` and `<OXPd_2>/1_Project_Definition/CLARIFICATIONS.md` (grep for phone sign-in, RenderMatch, screen approval, passkey-route). Whether the MATCH screen's look is approved by Kam: find his words (CLARIFICATIONS, `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh` does NOT cover past days; grep `/Volumes/Datasec_DEV/TUESDAY/0_Brain/daily_tuesday/2026-12-0[789].md` for 'screen' and 'approv'). If unapproved, the kit builds behaviour against the existing renderer and the report carries a card text for Kam (one decision, options, recommended, default).

## Measure at source (GitHub GET or read-only git verbs only: show, log, ls-tree, cat-file; never fetch/checkout in the project clone)
- BASE = OXPd main `d2abf624824373f78c0ea4bd754028caf242bd19` (PR 282 landed today). Re-read the line numbers B2939 cites at THIS base; every path, line and symbol in the kit is quoted from d2abf624.
- Hosted totals at d2abf624: linux and windows `total: 6150`, failed 0, `RULES: clean (1208 files)` (Tuesday read the push run's job logs). Predict the new totals from the cells you specify and mark them PREDICTED.

## Partition (state it in the kit, the foreseeable breach as a STOP)
X415 owns only the files the S4 build needs (expected: `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, the ServerHost file holding the MapPost lines, the panel phone sign-in tests, the README that documents the route). Live alongside: X413 (lab forwarder window, writes only its STATUS/lane under `1_Project_Definition/Briefs` and scratch), X414 (tenant reads, no repo writes), a records seat R446 (only `1_Project_Definition/**` and Jira). Own clone, own branch `b2955a/x415-oxpd1-phone-match-step`; one heavy build at a time (heavy.py); no lab redeploy, no device run, no tenant call (INT-1 lab hold stands until S4 lands and is gated).

## Deliver
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2955A_SEAT-X415_oxpd1-phone-match-step.md` (6-10 KB, standalone, house shape, last line `READ-WHOLE-BY-TUESDAY: ____`), its `.measured` sidecar (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>` then filled; rc 0), and report `..._B2955_DRAFTER-REPORT.md` (FOUND / TESTED / NOT TESTED / HOW; the card text if the screen is unapproved) ending `DRAFTER B2955: DONE` or `DRAFTER B2955: STOPPED <reason>`.

Model: Opus (security-relevant sign-in flow; Tuesday's routing choice). Never open `4_Credentials/` or `3_Access_Keys/` files; never `cd`; mark facts MEASURED / RELAYED / DERIVED / PREDICTED. Reply under 60 words.
