STARTABLE: yes, after the Stamp (S1 to S7 and READ-WHOLE-BY-TUESDAY are blank on purpose)

# Drafter report B2738 lane B: seat X320, OXPd item 394 (every scan option under Basic)

Kit: `2026-12-07_B2738B_SEAT-X320_oxpd2-item394-scan-options-under-basic.md` (14094 B), with its `.measured` sidecar (stamp_check: 14 of 14 claims measured). Seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s464/d2738B/seat-tools/`. Form taken from X316's kit (B2730C), the newest OXPd code-change kit.

## Decisions (Tuesday's to confirm)
- **The smallest change:** `OptionLayout.Group` maps all eight `ScanSetting` values to Basic, still listed by name so that an unnamed value is still refused. The summary comment is corrected to match. Two edits, one file.
- **An empty tab is hidden, and that is what the landed code already does.** `ScanOptionsPage.cs:41-48` draws a group link only when the group holds a choice, and `OptionViews.cs:169-172` refuses a view of an empty group. After the change one link remains, Basic, and it is marked. Neither file changes. The `ScanGroup` enum keeps Image and Pages.
- **Tests:** the census found every pinning cell in ONE file, `OptionPageTests.cs`. The cells changed are O02, O03, O04 and the `OptionPages()` helper. The helper's page [1] drew `ScanGroup.Pages`, which would now be refused. It becomes a report that holds only blank pages, shown under Basic; that page has one row at every profile, so O15 still holds. One new cell, O17, pins every setting to Basic. That makes 15 edits, frozen in `texts_x320.py`, and one more test case.
- **Red first replaces a mutant tool:** with the new cells on BASE's product, 15 cases are PREDICTED red: O01 x3, O02, O03, O04 x3, O06, O08, O10, O11, O12, O15 and O17.
- **Hosted numbers MEASURED from main c3f26116's push run 47707375234:** total 5342, which becomes 5343 with O17. Also rules 1136, unit and floor 162, skipped 4 on Linux and 21 on Windows, guards 48/46/49/47.
- **Behaviour change Tuesday should see:** the full report needs 8 one-row pages on Compact, 2 on Standard and 2 on Large.

## Questions (defaults are built into the kit)
- **Q-1 empty tabs:** (a) hidden, as the code already does (default). (b) shown empty, or (c) no group bar at all: either needs a re-draft.
- **Q-2 README:** `Options/README.md:45-47` will state the old split. (a) leave it, as the commission's owned paths say (default; FOR RECORDS). (b) apply the frozen `readme` group: one paragraph, already in the tool and covered by the selftest.
- **Q-3:** READY by Step 0 + 90 minutes.

## What was never run
No clone, restore, build or compile of the frozen C#. No test run, commit or push. The Panel.Common test total at BASE was not measured. `dotnet --version` was not run; it is RELAYED. clone.py, heavy.py, hosted3.py and words.py are byte copies of X316's and were not run. The selftest ran once with TMPDIR set to the scratch folder (`selftest.log`: SELFTEST PASS, 7 of 7 controls fired). All 13 sha256 values in the kit were re-hashed by program in the last pass: 13 of 13 match the files on disk.
