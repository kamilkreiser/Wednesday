# B2367 GATE COMMISSION (tier G1, in-session, Opus, READ-ONLY) -- Datasec / OXPd_2: seat X155 (kit B2359 Teams panel pages), head 9eb8434b

Commissioned by Tuesday s352. Seat X155 ended `READY B2359-X155: 9eb8434b828d1ccd634c10d9730c211174b2c5ce` (status_watch 22:53:04). Tuesday verified at GitHub (gh api -X GET): `refs/heads/b2359/x155-panel-teams-pages` = 9eb8434b; compare main...9eb8434b ahead 1 behind 0, merge base e5322eb4; 9 files, all `added`, exactly the kit's MANIFEST paths under `src/Datasec.Suite.Panel/Apps/Teams/` and `tests/Datasec.Suite.Panel.Teams.Tests/`; check runs rules, secret-scan, windows, linux all `completed success`. The pane is closed.

## READ WHOLE
1. The kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2359_SEAT-X155_oxpd2-panel-teams-pages.md` (stamped), above all FOR TUESDAY's THE G1 BRIEF, THE CODE, THE NEW CELLS, THE MUTANTS, THE REQUIRED SECTION.
2. The seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-11-30_B2359_X155_STATUS.md` whole.
3. The diff `e5322eb4..9eb8434b` whole: fetch it by `gh api -X GET repos/datasecau/OXPd_2/compare/e5322eb4ee287fb66f52ccc5c51237c2a09c2684...9eb8434b828d1ccd634c10d9730c211174b2c5ce` (and raw file contents at the head) under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (point at it by path; never read its contents). The seat's lane `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2359-x155/` (logs, the mutant run's output, red-first error count) read-only.
4. The frozen files `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2359/seat-tools/files/teams/` and `rows_teams.json`: the committed bytes must equal them (sha256 per file, by program).

## THE QUESTIONS (THE G1 BRIEF of the kit, each answered with the line or count that settles it)
- whether any view value reaches a page without `PanelHtml.Text` or `PanelHtml.Handle`;
- whether any link, form target or query value can leave `/panel/` or carry a non-handle value;
- whether a service id or a typed value can reach a page;
- whether every bound holds at its edge (25 and 26 entries);
- whether a README line states a device or Microsoft behaviour as fact;
- whether the scan page can post to a channel other than the one shown;
plus: the committed bytes equal the frozen MANIFEST (9 of 9); the red-first error count and the mutant run's last line (`MUTANTS: 10 of 10 MATCH, 10 of 10 undone equal` required); the hosted run green on both legs; no landed file changed. Adversarially: look for anything the frozen cells cannot fail on.

## FENCES
READ-ONLY: no write in the OXPd project, its lanes or GitHub; no build or test run of your own except in a scratch folder of yours with no lock and no port outside 47780-47789 (say if you ran one); no Jira, board or mail; never read `3_Access_Keys/` or `4_Credentials/` contents; never cd (absolute single-quoted paths; the project path holds '!'); never delete. Output folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2367_verify/`: `VERDICT.md` whose FIRST line is exactly `GATE B2367: GO @ 9eb8434 on main e5322eb` or `GATE B2367: GO WITH FINDINGS @ 9eb8434 on main e5322eb` or `GATE B2367: NO GO @ 9eb8434 on main e5322eb`, findings ranked, a FOR-RECORDS paragraph (no person, card or seat names), and `landing.txt` with the exact head-pinned squash command (`gh pr merge <n> --squash --match-head-commit 9eb8434b828d1ccd634c10d9730c211174b2c5ce`, the PR number left as `<n>`) and a PR body draft whose every sentence about workflow or deploy cites the line of `.github/workflows/ci.yml` at the head that settles it. Final message under 1500 characters, first line the verdict line.
