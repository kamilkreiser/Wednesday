# B2975 — stamp-prep commission for kit B2974A (seat X426, OXPd1 lab redeploy to main 46522dcb)

From Tuesday s529, 2026-12-10. In-session Opus agent (claude-opus-5-5; model-routing: deploy-kit tooling, Opus). Dies with s529: RE-COMMISSION if the report below has no last line `STAMP-PREP B2975: DONE|STOPPED ...`.

## The job (same shape as B2964 did for X420)
1. Read whole: the kit `2_Project_Files/tuesday/briefs/2026-12-10_B2974A_SEAT-X426_oxpd1-lab-redeploy-4652.md` (+ `.measured`), the drafter report `2026-12-10_B2974_DRAFTER-REPORT.md`, the X420 precedent `2026-12-10_B2964_X420-STAMP-PREP.md`, the X420 kit `2026-12-10_B2963A_SEAT-X420_oxpd1-lab-redeploy-dd17.md` (as stamped), and `2_Project_Files/tuesday/DRAFTER_RULES.md`.
2. CUT the kit's tool: `2_Project_Files/tuesday/briefs/kit-tools-x426/vm2974.py` + `stamp2974.json`, from the X420 tool `kit-tools-x420/vm2963.py` + `stamp2963.json` using the recipe `kit-tools-x420/mk2963.py`, changed ONLY where the B2974A kit says it differs (BASE 46522dcb, before-state = X420's after dd17b4cfde65, INT-1/PhoneMatch checks replaced by the compare + `ps-pick` checks, X414 neighbour replaced by the no-forwarder/no-retest refusal, NEVER_BESIDE adds X420, etc.). Keep the cut recipe as `kit-tools-x426/mk2974.py`.
3. Run the tool's own `--selftest` (fake az only) and print its last line (the drafter PREDICTED 353: say measured vs predicted); run every other non-writing mode the kit names that needs no Azure (LIST/PLAN/DRY-RUN on fakes) and compare with X420's S6 values. NO real `az`, no login, no lab or Azure touch, no docker, no deploy, no repo write in OXPd_2 (read verbs only there; never cd; stderr never to /dev/null).
4. Write `2_Project_Files/tuesday/briefs/2026-12-10_B2975_X426-STAMP-PREP.md`: for EACH stamp slot S1-S7 of the kit, the value Tuesday should write and the measurement behind it (sha256 of the cut files, measured vs PREDICTED); the diff of vm2974.py against vm2963.py (stat + every hunk's purpose); every kit sentence you find wrong against the source (quote it, give the correction, K-numbered as B2964 did).

## Tuesday's rulings, already made (write them into the slot values; they are Tuesday's, not Kam's)
- **Q-5 heavy slot = (a)**, heavy.py's own two-slot rule (Tuesday read `<OXPd_2>/.tools/heavy-slots` = 2 at the start of s529). Check heavy.py's code for the slot rule the kit describes (two load1 reads under 24, 30-minute wait, never moves a live holder) and quote the lines; X419 (pane %2127) is live and may hold slot 1.
- **Q-A S7:** LATEST START 15:30, HARD STOP 17:00 AEDT, unless your own printed `date` shows these cannot fit the kit's own step timings (X420's STATUS has its real durations): then propose times with the measurement.
- **Q-B S5:** the retest forwarder is raised by Tuesday only after READY, never during this seat (drafter default).
- **Q-1 to Q-4:** X420's approved defaults, as the kit carries them.

## Holds
Write only under `kit-tools-x426/` and the one report. No message to any human or agent. Never delete (quarantine). No secret printed or saved. The STARTABLE line stays NO in your report until the cut files exist and selftest passes.
