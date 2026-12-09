# B2964 — stamp-prep commission for kit B2963A (seat X420, OXPd1 lab redeploy to main dd17b4cf)

From Tuesday s526, 2026-12-10. In-session Opus agent (claude-opus-5-5; model-routing: deploy-kit tooling, Opus). Dies with s526: RE-COMMISSION if the report below has no last line `STAMP-PREP B2964: DONE|STOPPED ...`.

## The job (same shape as B2932 did for X408)
1. Read whole: the kit `2_Project_Files/tuesday/briefs/2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md` (+ `.measured`), the drafter report `2026-12-10_B2963_DRAFTER-REPORT.md`, the X408 precedent `2026-12-09_B2932_X408-STAMP-PREP.md`, and `2_Project_Files/tuesday/DRAFTER_RULES.md`.
2. CUT the kit's tool: `2_Project_Files/tuesday/briefs/kit-tools-x420/vm2963.py` + `stamp2963.json`, from the X408 tool `kit-tools-x408/vm2931.py` + `stamp2931.json` using the recipe `kit-tools-x408/mk2931.py` (copied today from a scratchpad by s526; sha256 ec62fdf2...), changed ONLY where the B2963A kit says it differs (BASE dd17b4cf, INT-1 met not lifted, printer step dropped, grant rule by row opening words, etc.). Keep the cut recipe as `kit-tools-x420/mk2963.py`.
3. Run the tool's own `--selftest` (fake az only) and print its last line; run every other non-writing mode the kit names that needs no Azure (plan/list on fakes). NO real `az`, no login, no lab or Azure touch, no deploy, no repo write in OXPd_2 (read verbs only there; never cd; stderr never to /dev/null).
4. Write `2_Project_Files/tuesday/briefs/2026-12-10_B2964_X420-STAMP-PREP.md`: for EACH stamp slot of the kit, the value Tuesday should write and the measurement behind it (sha256 of the cut files, measured predictions vs PREDICTED ones); the diff of vm2963.py against vm2931.py (stat + every hunk's purpose); every kit sentence you find wrong against the source (quote it, give the correction); the S7 window (drafter proposed latest start 14:00, hard stop 15:30) checked against `date` printed in your own command. Note: X414 (the other seat using the same Azure login folder) ENDED READY and its pane is closed, so the kit's X414 refusal is satisfied; check its STATUS last line yourself. Last line `STAMP-PREP B2964: DONE` or `STAMP-PREP B2964: STOPPED <why>`.

## Holds
Write only under `kit-tools-x420/` and the one report. No message to any human or agent. Never delete (quarantine). No secret printed or saved.
