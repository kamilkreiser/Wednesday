# B2974 — drafter commission: lab redeploy kit of OXPd main 46522dcb (seat X426)

From Tuesday s528, 2026-12-10. Drafter = an in-session Opus agent (dies with s528: RE-COMMISSION if the report below is absent). Model: claude-opus-5-5 (models_latest.json opus row) -- model-routing.md: deploy kit drafting to a lab, Opus.

## The job
Draft ONE seat kit, `2_Project_Files/tuesday/briefs/2026-12-10_B2974A_SEAT-X426_oxpd1-lab-redeploy-4652.md` (+ `.measured`, one line per factual sentence: sha8 of the sentence | instrument | result), that redeploys the OXPd 1.x LAB to OXPd_2 main `46522dcb28021c1a1ffbdf882fd57670449430db`, so the product owner can retest the phone + printer number match on the M577. Then a report `2_Project_Files/tuesday/briefs/2026-12-10_B2974_DRAFTER-REPORT.md` whose LAST line is `DRAFTER B2974: DONE` (or `DRAFTER B2974: STOPPED <why>`).

## Why (RELAYED, verify at source)
- PR 286 landed today (squash 46522dcb on dd17b4cf; Tuesday read main by GET): the number match posts its place in its own form per number, and a sent number disables the others. The retest at 11:54-11:56 failed with "The number did not match" because the old single form posted no pick (`2026-12-10_B2969_NUMBER-MATCH-DIAGNOSIS.md`).
- The lab was last redeployed by X420 to dd17b4cf: its final line `READY B2963A-X420: datasec-suite-server:dd17b4cfde65 | health ok | state route 200 png 67 | previous image datasec-suite-server:da93e8ed1006 kept for rollback`. VERIFY which build the lab runs now (read-only) and that 46522dcb is main (git ls-remote / gh api GET).

## Model to copy (read whole)
- The previous lab redeploy kit: `2_Project_Files/tuesday/briefs/2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md` (+ `.measured`), its drafter report `2026-12-10_B2963_DRAFTER-REPORT.md`, its stamp prep `2026-12-10_B2964_X420-STAMP-PREP.md`, the tools folder `2_Project_Files/tuesday/briefs/kit-tools-x420/`, and the seat's own record `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-10_B2963A_X420_STATUS.md` (its DEVIATIONS and FOR TUESDAY are the lessons for this kit: fold each into the new kit or say why not).
- `2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole; it binds every kit).
- Heavy slot: seat X419 (`Datasec/OXPd2-X419`) is LIVE and holds the one OXPd heavy slot (`heavy.py`). State whether the redeploy needs that slot (an image build on this Mac) and, if so, how the kit waits for it (never forces).

## Rules
- READ-ONLY everywhere except the two kit files and the report. Other projects' repos: git read verbs only (log, show, rev-parse, ls-remote, cat-file); `git --no-optional-locks status`. No az write, no deploy, no lab touch: you only draft.
- Keep the kit short and standalone (6-10 KB where possible), the same section shape as X420, with Stamp slots and `READ-WHOLE-BY-TUESDAY: ____` as the last line.
- Every predicted number (sha, image tag, health response) is measured or marked PREDICTED. Mark every sentence MEASURED / RELAYED / DERIVED / PREDICTED.
- Run `python3 -I -B 2_Project_Files/tuesday/tools/stamp_check.py <kit> --init`, fill the sidecar, and run it until rc 0; print the result in the report.
- Name in the report anything you could not verify, and every difference from X420 with its reason. Questions go in the kit as Questions with defaults.
- No message to any human or agent; no mail; no board post.
