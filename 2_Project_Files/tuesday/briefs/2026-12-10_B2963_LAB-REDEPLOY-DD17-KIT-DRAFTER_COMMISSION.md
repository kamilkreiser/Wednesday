# B2963 — drafter commission: lab redeploy kit of OXPd main dd17b4cf (seat X420)

From Tuesday s526, 2026-12-10. Drafter = an in-session Opus agent (dies with s526: RE-COMMISSION if the report below is absent). Model: claude-opus-5-5 (models_latest.json opus row) -- model-routing.md: deploy kit drafting to a lab, Opus.

## The job
Draft ONE seat kit, `2_Project_Files/tuesday/briefs/2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md` (+ `.measured`, one line per factual sentence: sha8 of the sentence | instrument | result), that redeploys the OXPd 1.x LAB to OXPd_2 main `dd17b4cfde656f1f877d55996573fdb374fb3844`, so Kam can retest the phone + printer passkey sign-in this afternoon. Then a report `2_Project_Files/tuesday/briefs/2026-12-10_B2963_DRAFTER-REPORT.md` whose LAST line is `DRAFTER B2963: DONE` (or `DRAFTER B2963: STOPPED <why>`).

## Why (RELAYED)
- Kam ran the passkey test 09:24-09:32 today: phone side passed (number 90 shown), printer showed 'Sign-in did not work'. The previous Tuesday seat read this as expected because the lab runs da93e8ed, which lacks the printer-side step S4; S4 is now on main (handover DELTA 2431, `0_Brain/tasks/NEXT-PICKUP-TUESDAY.md`). VERIFY both halves at source: which build the lab runs now (from the X408 STATUS / the lab itself, read-only) and that the S4 change is in dd17b4cf (git log on main, read verbs only).
- Kam's words 09:32: "fantastic news. please let me know when you want me to retest".

## Model to copy (read whole)
- Previous lab redeploy kit: `2_Project_Files/tuesday/briefs/2026-12-09_B2931A_SEAT-X408_oxpd1-lab-redeploy-19.md` (+ `.measured`, `.pre-stamp-s522`), its stamp prep `2026-12-09_B2932_X408-STAMP-PREP.md`, the drafter report `2026-12-09_B2931_DRAFTER-REPORT.md`, the tools folder `kit-tools-x408/`, and the seat's own record `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-09_B2931A_X408_STATUS.md` (its DEVIATIONS and FOR TUESDAY are the lessons for this kit).
- The handover says "INT-1 lifts now S4 is on main": find INT-1 in the X408 kit/STATUS and state in the report what lifting it changes in the new kit.
- `2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole; it binds every kit).

## Rules
- READ-ONLY everywhere except the two kit files and the report. Other projects' repos: git read verbs only (log, show, rev-parse, ls-remote, cat-file); `git --no-optional-locks status`. No az write, no deploy, no lab touch: you only draft.
- Keep the kit short and standalone (6-10 KB), the same section shape as X408 (STATUS channel, PLACES, REFUSE AT ONCE, THE WORK, STOP, HOLDS, LAST LINE, Questions with defaults, LAUNCH, Stamp slots, `READ-WHOLE-BY-TUESDAY: ____` last line).
- Every predicted number (file count, sha, health response) is measured or marked PREDICTED.
- Mark every sentence MEASURED / RELAYED / DERIVED / PREDICTED as the X408 kit does.
- Name in the report anything you could not verify, and every difference from X408 with its reason.
- No message to any human or agent; no mail.
