# COMMISSION B2689 (Tuesday s441, 2026-12-06, written after OXPd pull request 207 opened, per the gh output in the same session): ONE Opus G2 docs gate of pull request 207 (seat X292, kit B2687A, lane DOCS, owed 368, 370, 351 and the README half of 152; round 1 of 2), per the kit's Q-X4 ("one G2 docs gate")

**You are a read-only gate reviewer** (Opus). Decide whether the change at head `8cb7474ef07b9f2737360c5af31d2ef0fae0970e` (branch `b2687a/x292-readmes-hub-sharepoint-lab`, one commit on `cdd365488c9830c0f87d676967a0e047b38e6d12`, repo `datasecau/OXPd_2`, pull request 207) is correct and described truthfully. Main moved after the branch was cut: it is now `11a39c026ac164f56d3b1ffc1fcde4537a7e8a06` (pull request 206, Mailflow only). Say whether that commit touches any path or line this change relies on. Pull request 207's body is part of the change: check each of its sentences too. Round count: NO GO 0 of 2 on this lane; this is round 1.

**Where you may write:**
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2689_verify/`: create it, and STOP if it already holds anything. Write VERDICT.md, whose LAST line is exactly `GATE B2689-X292: <GO|GO WITH FINDINGS|NO GO>`, plus your evidence files.
- Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s441/g2689/`.

**Limits (hard):**
- No write in any project folder (`/Volumes/Datasec_DEV/!CODING/...` is read-only to you). In the seat's clone `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2687a-x292/clone` use git READ verbs only, each with `git --no-optional-locks` (diff, show, log, rev-parse, cat-file, grep). No fetch, checkout, build, test or commit there. The clone may not hold `11a39c02`: read that commit by `gh api -X GET`.
- GitHub: `gh api -X GET` only, with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. No PR comment, review, merge or any other write. No Jira, mail, board post, device, Azure or browser.
- No compile or test run is expected (README text only).
- Never open `4_Credentials/` or `3_Access_Keys/` contents. Never cd. Never delete.

**Sources (read each WHOLE with the Read tool, never through `cut -c` or `head`):**
1. The diff `cdd36548..8cb7474e` (3 files, +44 -8) from the clone, checked once against `gh api -X GET repos/datasecau/OXPd_2/compare/cdd36548...8cb7474e`: say whether they agree.
2. The three changed READMEs whole at the head: `src/Datasec.Suite.Panel/Hub/README.md`, `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`, `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md`. Plus, read only, the code each new sentence describes. The seat's list (verify each line yourself at the head, do not trust it): `src/Datasec.Suite.Server/ServerHost.cs` 180 to 205; `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs` (find it with `git grep -n StartPath`) around :35 and :125 to :145; `PanelRoutes.cs` around :790 to :810; `SharePointRoutes.cs` around :529; `src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs` (the scan-profile verb: :41, :268, :1260 to :1460); `LabFiles.cs` :440 to :465; `RunRecorder.cs`; `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` :67 and `Oxpd1Client.cs` :29; `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1ScanProfileTests.cs`.
3. The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-06_B2687A_X292_STATUS.md` (15396 B, 113 lines) and its reading notes `.tools/b2687a-x292/scratch/reading.md`.
4. The kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687A_SEAT-X292_oxpd2-readmes-hub-sharepoint-lab-368-370-351-152.md` (THE EDITS, THE REQUIRED SECTION, the stamp S1 to S7: Tuesday's rulings as coordinator, not the product owner's). Owed items 368, 370, 351, 152 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (find them with `/usr/bin/grep -n -i -E '^(368|370|351|152)\. '`, controls `^369\. ` and `^153\. `).

**Questions:**
1. Does each changed sentence say what its code does at the head? In particular: is `GET /oxpd1/signin` mapped in BOTH editions (read the `#if`/`#endif` span yourself), and does it serve H1 exactly when the host refuses a setting (which exceptions)? Does the SharePoint pattern sentence match the regex exactly (leading minus optional; 1 to 15 digits; optional point plus 1 to 15)? For `scan-profile`: the order of the two reads, the defaults `Pdf`/`Color` and their 1-to-64 letters-or-digits rule, the pin requirement and the `--read` refusal, no credentials on the discovery fetch, a non-pin cert stopping before the password, a refused first read not sending the second, every exit code (0, 2, 4, 5, 6, 7, 8, 9), the run folder's two files, "a call of any other kind is refused before it is sent (exit 8)".
2. Does any new sentence claim more than the code or a landed test shows? Census any "only", "never", "every", "nothing" claim yourself with a positive control.
3. Is any OTHER sentence in the three files (or in `src/Datasec.Suite.Lab/README.md`) now inconsistent with the change (e.g. still "five verbs", a verb list without `scan-profile`)? Census with a positive control.
4. Do the items' texts (368, 370, 351, 152) ask for exactly this? Is 152's code half correctly left open?
5. The pull request's check-runs on the head by GET: list each check's name, status and conclusion at the time you read (CodeQL may still be running: say so, do not wait).

**How to report:**
- Grade each finding Blocker, Major, Minor or Info, each with FOUND, TESTED (and what was NOT tested) and HOW (the command, with a positive and a negative control where a count or absence is claimed).
- A Blocker or Major means NO GO for this round; Minor or Info only means GO WITH FINDINGS; none means GO.
- Finish with a short reply under 120 words: the VERDICT's last line, the count of findings by grade, and each Blocker or Major in one line.
