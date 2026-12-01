STARTABLE: YES

# B2401 DRAFTER REPORT: records kit for pull requests 111 to 114 (seat R373)

Drafter: in-session, read-only, commission B2401. Drafted 2026-12-01 23:58 to 2026-12-02 00:12 AEDT (clocks from `date`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2401/` (gh answers, job logs, raw files, `texts.py`, `build_kit.py`, `measure.py`, `checks.py`, dry builds).

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2401_SEAT-R373_oxpd2-records-111-114.md` (392 lines, sha256 `cec9a176...`). Sidecar `.measured`: 137 claims, 137 measured, `stamp_check.py <kit>` rc 0.
- The kit records four C-entries (C-179 to C-182 in the prototype), four ticks (210, 211, 214, 253), two evidence lines (204, 253), one slip note (under 251), five new owed items (254 to 258: one per landing plus the card review's F1 as a host-slice requirement, quoted verbatim), one history entry. No Jira. No line under 247: none is due.
- **One commission fact is contradicted by measurement.** The commission says PR 112 "was re-tested on a fresh merge against main 3d9005f9". Both linux runs of PR 112 (jobs 142599900862 and 142641696535) print `HEAD is now at a04325f Merge 61a10278... into 074cd373...`. So the second run used the same merge, not one on 3d9005f9. The kit's texts say what the logs show. The success on the fixed main is the squash e83e3bdd (7 of 7; linux 3910 tests, 0 failed). Q6 and a HOLD forbid the commission's wording.

## Facts re-measured (instrument, then result)
- `gh api -X GET` pulls/111..114, /files, /commits, commits/<squash>, check-runs at the 4 squashes and 4 heads, actions/jobs and runs, alerts, main, open pulls (23:58 to 00:05): main e83e3bdd. The chain is 074cd373 -> 300c825a -> c1c65984 -> 3d9005f9 -> e83e3bdd, with one parent each. 0 open PRs, 0 open alerts. All four squashes read `7 of 7 success`. Heads d16e9d41, 404719b1 and b327c546 read 12 of 12. 61a10278 reads `15 of 16 success; linux failure`.
- The branch heads' parents differ from the squashes' parents: d16e9d41 and 61a10278 sit on 2e0041d5, 404719b1 on 074cd373, b327c546 on c1c65984. The texts say so.
- The job log 142599900862, fetched by the drafter, is byte-equal (sha256 `e9ba0aa1...`) to the coordinator's `s355/pr112_linux/job-linux.log`. It reads P24 failed in 719 ms at `PanelCellTests.cs:745`, total 3870, 1 failed, 0 CELL-WATCH lines.
- The three record files equal R372's manifest lines. The history strip with h = 3 reproduces the manifest. R372's last line, the manifest's 40 hex, and `C-number C-175 to C-178` / `new owed 249 to 253` all agree (`checks.py`).
- LOCATE: 8 prefixes, each matching exactly 1 open item. TICK RULE literals: each count is 1 in the item's block and 1 in its VERDICT. P-C: 41 pointer lines, each found at its line in the raw file at its ref. P-R: the counts printed in the kit. `step start` appears 0/1/2/0 times in the four lane STATUS files, and none of those lines is a recurrence that R372's line lacks.
- The project scanner copy (`cmp`-equal, sha256 `5e766b28...`) reads 0 problems on every filled text and every line. Its 6 controls fired. P-T reads 0, and its controls fired.
- The dry build in scratch: CLARIFICATIONS 2360 -> 2392 line feeds. BACKLOG 1917 -> 1959 line feeds, `[x]` 92 -> 96, owed 1 to 258. history 536 -> 543. Every proof by position passed.

## D-decisions
- D1: F1 is filed as its own item (N5), with the span from `FOUND:` to `Record it as owed.` copied verbatim and proved to be a substring of VERDICT B2399 found exactly once.
- D2: the slip note goes under owed item 251 (PR 109's lane item). An existing C-entry is never edited, and the history entry stays put.
- D3: ticks use B2342's form: a one-byte `[ ]` -> `[x]` change plus one inserted `Closed:` line. Item 253 gets its evidence line first.
- D4: the 210 and 211 `Closed:` lines state that the rows landed as H01 to H03 in a new file, not as the C04 rows the items asked for.
- D5: the Stamp slot HOSTED-MAIN is replaced by TICKS. There are still 11 slots.

## Q-questions for Tuesday (each with its default)
- Q3: tick 253? Its text names the wait as the follow-up that owns it but has no "stays open until" clause. Default: tick (the commission says so).
- Q4: F1 as its own item. Default: yes.
- Q5: slip note under 251. Default: yes.
- Q6: the commission's re-test fact is wrong by the logs. Default: the texts follow the logs.

## Step input table (rule 4)
Step 0 uses BASE files and makes copies. Step 1 uses scratch copies only. Step 2 uses BASE, GitHub, the SOURCES and the copies from Step 0. Step 3 uses the fills from Step 2 and the kit copy from Step 0. Step 4 uses the dry-run proofs from Step 3, re-read live. Step 5 uses the outputs of Step 4. No step needs a file that a later step makes.

## UNMEASURED
- The launch line was not run.
- The model routing has no records-pass row (line 18 holds the Opus override).
- Whether the build kit X165 "forbids" a history entry is the coordinator's reading (RELAYED): `grep -c -i history` over that kit reads 0.

## Outside the fences
- One Bash call contained `cd`. The no-cd hook refused it, nothing ran, and it was re-issued without the `cd`.
- I read the coordinator's s355 scratch files: the pr112 log and the d2396 helper scripts.
- I read four lane STATUS files beyond their P-R literals in order to choose the literals.
- GitHub was read with `-X GET` only. Nothing was written outside the kit, its sidecar, this report and the d2401 scratch folder.
- No Jira, no Azure, no mail, and no read of `3_Access_Keys/`, `4_Credentials/` (beyond `GH_CONFIG_DIR`) or `Source_Documents/`.
