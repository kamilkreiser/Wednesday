# B2980 — stamp-prep commission for kit B2958B (seat X417, OXPd1 action README and reply write)

From Tuesday s530, 2026-12-10. In-session Opus agent (model-routing: kit stamp prep, Opus). Dies with s530: RE-COMMISSION if the report below has no last line `STAMP-PREP B2980: DONE|STOPPED ...`.

## Why
The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2958B_SEAT-X417_oxpd1-action-readme-and-reply-write.md` (+ `.measured`) was drafted about 07:36 today at an older main. OXPd main has since moved through PR 286 (X425, phone number-match fix), PR 287 (X419, SOAP normaliser namespaces) and whatever landed before them since the kit's BASE. Tuesday's note records main = `e0ef74f4561409b0c2bf44f4c43baf40ab57bb83`, GREEN 7 of 7 at 15:00 — RELAYED to you; re-read it yourself by GET. Tuesday has NOT stamped this kit. Give Tuesday every stamp value and every correction, measured at current main, so the stamp is one read.

## The job
Follow the shape of `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2967_X419-STAMP-PREP_COMMISSION.md` (read it whole: its steps 1-9 are your steps, with these substitutions) and its report `.../2026-12-10_B2967_X419-STAMP-PREP.md` (report shape only):
- kit = the X417 kit above; main = current main by GET (expected e0ef74f4; if it moved, use the new head and say so).
- Re-measure EVERY file:line literal, census and class name the kit quotes; MATCH or new value with command + output; corrected kit text for any that moved.
- S2: main sha40, hosted `total` and RULES of main's push run (job logs by GET; `gh run view --log` needs `--allow-escape-sequences`), the kit's predictions re-based, and whether its "moved main" paragraphs still apply now that X419, X425 and earlier lanes are on main.
- S3 PARTITION: read `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` yourself. At commission time NO OXPd pane is live (X427 closed 15:44). Planned neighbours: the B2979 restyle lanes (OXPd 1.x panel page markup/CSS; drafter in session, paths not yet known). List X417's OWNED PATHS exactly so Tuesday can partition against B2979's when its kit lands.
- S6: sha256 of every tool file the kit names under its `<src>`.
- REFUSE AT ONCE items checkable read-only now: branch-name counts by GET with a control, absent files, `<lane>` absent, `<project>/.tools/dotnet/dotnet --version`.
- stamp_check read-list lines and rc (`STAMP_CHECK_REPO=<your checkout> python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit>`).
- S7: propose start / push-by / READY-by / stop from `date` printed in your own command, for a HEAVY seat of about 2-3 h; HARD STOP no later than 19:30.
- Score yourself against the 16-item checklist in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`.
Write `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2980_X417-STAMP-PREP.md`: sections S1-S7, CORRECTIONS, sidecar (stale `.measured` lines). Last line `STAMP-PREP B2980: DONE` or `STAMP-PREP B2980: STOPPED <why>`.

## Holds
Project gh config only: `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config` (check `gh auth status` names the Datasec identity first). Write only the one report (and scratch in `/private/tmp/claude-501/s/621731983452/scratchpad/b2980/`). Never write into `/Volumes/Datasec_DEV/!CODING/`; never `cd`; stderr never to /dev/null. No build, no dotnet test run, no push, no branch, no PR, no Azure, no printer, no message to any human or agent, no edit of the kit. No secret printed or saved. A zero you report uses /usr/bin/grep -i with a positive control. Reply under 60 words: report path, last line, the number of CORRECTIONS, S7 times.
