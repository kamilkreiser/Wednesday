STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-7 default-answerable). No OXPd2 pane live at drafting (MEASURED 06:49); S3 should allow Datasec/OXPd2-X345 if B2798's seat is launched first, and Datasec/OXPd2-X332 from about 09:30. Kit 14.1 KB; stamp_check 28 of 28 claims measured.

# B2799 drafter report: seat R441, OXPd records (pull requests 234 to 237 and their four gates)

## Head
- The set by program (GET, every page of closed PRs, 06:48 and again 06:50): merged after 233 = [234, 235], count 2; control with 233 included 3. Main 2272b752. 236 (head b07e86a8) and 237 (head 142a12a4) OPEN, not merged, both at their reviewed heads. Tuesday's expectation (233 to 235 merged; 236, 237 open) holds; 233 is R440's and is not recorded again.
- 234: squash 5b775470, one parent 5b4da814, tree ed8aa4d1 = head 516c0e72's tree. 235: squash 2272b752, one parent 5b775470; its head 4e4fc698 was cut from 5b4da814, so the trees differ (284342a2 vs 787e475b); the tool proves the landing by comparing file changes (name, blob sha, status) of parent...squash with headbase...head: equal (MEASURED). Merge-commit checks 7 of 7 success each.
- The tool branches on 236 and 237 independently (LANDED or OPEN, four combinations, each selftested). An open one: no landing record, say so.
- Partition: R441 edits BACKLOG.md and 5_Project_History/history.md only; live OXPd seats at drafting: none (cockpit.sh status: tuesday only). Built in: the OXL build seat (B2798, Lab src/ and tests/ prefixes) and X332 (no repository path). Overlap 0; planted control (BACKLOG.md) 1. The `partition` command also takes any owned-paths file a live seat's kit names.
- X332's S4 quoted in the kit; Datasec/OXPd2-R441 matches its pattern Datasec/OXPd2-R<n>; no azbridge, M577 or deploy.

## Decisions (each checked at source on main first; none already fixed or filed: 44 needles on 0 lines of the three records)
- New items (415 to 418 at drafting, numbers read at source): 234 gate F1 (Minor, the production device reader uncelled; F4 to F6 named in it as part 2 duties); the Server README paragraph owed by part 3 (README holds ScanOptionRoutes on 0 lines, control ScanResultRoutes 2); 235 gate first Info (K17 leak assert never fires first); 236 gate Info 2 (LeavesUnknown summary, SharePointFiles.cs:210 at main and head).
- 396 ticked with its four boxes (each box's evidence line read at main 2272b752).
- 324: evidence line, not a tick (part 1 only; Options README:82-83 still lists the scan-page link and the options reaching the printer as not built).
- 400: an addition for 237 gate F1 (the settings link and "wire no job source before the store"), in both branches; README and link lines cited at the head while 237 is open.
- 306 ticked and 392 evidence line only in the LANDED branches of 236 and 237.
- History only: 234 F2, F3, F7, F8; 235 two style Infos; 236 Infos 1 and 3; 237 F2 to F5.
- No C-entry, no README or code edit, no Jira.

## Questions (defaults in the kit)
Q-1 234 F4-F6 inside F1's item (alt separate items). Q-2 tick 396 and its 4 boxes (alt header only). Q-3 235 Info as item. Q-4 236 Info 2 filed in either branch. Q-5 237 F1 as an addition to 400 in either branch. Q-6 SV README paragraph as an item. Q-7 check runs as read; no C-entry.

## Never run
- write against the real records and the seat's whole flow. Run: selftest 114 of 114 PASS; partition; gather (GET); check, build, write BACK/HIST + cmp + manifest on COPIES in <d>dry/. Real records sha256 equal before and after.

## Could not read / not done
- Nothing unreadable. B2798's kit was not written at drafting, so X345's owned list is the prefixes its commission names (Lab src/ and tests/), not a file.

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2799/)
- b2799r.py sha256 6b179168b008cbbc479f7e46bf131369a84e09f8c3c4356df95e89118319d15d
- texts_b2799r.txt sha256 76f6efb7faec17ba3f81f8dbfe6781094a2f3640eac8446298e4306d5acb55d4
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2799R_SEAT-R441_oxpd2-records-prs-233-237.md, with .measured.
- GET copies head/, dry run dry/, gather.out, check.out, selftest.out; selftest temp folders left in tmp/ (never deleted).
