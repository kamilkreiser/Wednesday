# COMMISSION B3015 (Tuesday s538, Fri 2026-12-11, after the 00:30:42 GET): G1 round 1, TWO readers, OXPd_2 X447 (Lane F, BACKLOG 130 part: the release guard finds a DER certificate framed 30 83). Read only except your own verdict file.

You are ONE of two readers; your prompt says A or B. Output ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3015_verify/VERDICT-X447-<A|B>.md` (create the folder), last line exactly `VERDICT B3015<A|B>: GO` or `VERDICT B3015<A|B>: NO GO <one line>`. Reply to Tuesday under 60 words.

## Subject
- Repo datasecau/OXPd_2. Main `70711e0b6c28d9ff78efee2be572e76f9f27b2f1`. Branch `b3013a/x447-oxpd-release-guard-long-frame` at `bce7adc347724d01ca58c9220738450101d2add4` (one commit on main; 4 files: `build/release_guard.py`, `build/tests/test_release_guard.py`, `.github/workflows/ci.yml`, root `README.md`).
- Clone (read only; `git --no-optional-locks` read verbs only, never fetch/checkout/commit): `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3013a-x447/clone`. You may copy files into your OWN scratchpad and run `python3 -I -m unittest` there (never in the clone). GitHub: `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`.
- Kit (read whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3013A_SEAT-X447_oxpd-lane-f-build-ci-python.md`; drafter report `.../2026-12-11_B3013_DRAFTER-REPORT.md`; the seat's STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3013A_X447_STATUS.md`; BACKLOG item 130 in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/BACKLOG.md` (read whole); project rules `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`.

## Reader A (whole lane)
1. The diff `70711e0b..bce7adc3` against the kit's Rules 1-5 and CELLS: print it; any change the kit did not name is a finding.
2. Every new or changed sentence in the guard's text and the root README: true against `build/release_guard.py` at bce7adc3 (cite lines). The README's G2/G3/G4 lists against the code's actual forms and formats.
3. Cells: does each cell call the product (the guard's real entry), and would each go red without its rule (reason from the code; you may run the mutants in a scratch copy)?
4. Which BACKLOG 130 points are met, which stay open (quote 130's words).
5. **PR body draft** under `## PR BODY` for the squash (what changed, cells, the measured costs as one Mac's measures, not measured items, records line; no seat ids, B-numbers or names of people; ASCII).

## Reader B (adversarial)
1. Attack the new frame reader: off-by-one at `start + 6`, `start + 5`, the MIN/MAX bounds, a frame at the very end of the file, overlapping frames, a 30 83 inside a 30 82 frame, UTF-16 and base64 paths (does the 30 83 reach the x5c/base64 and UTF-16 readers the same way as 30 82?). Run cases in a scratch copy if useful.
2. Cost: a crafted file of many 30 83 heads with lengths in bound (who chooses the input: a release artefact's bytes). Is the stated cost true, and is the time bounded as the Limits say?
3. Is any certificate the guard found at BASE now missed (a regression)? Is any new false finding possible on ordinary release files?
4. CI: `FLOOR=164` and the hosted counts (check-runs on bce7adc3 by GET; the seat's `logs/hosted3.out`).

## Rules
Model Opus. Never open `4_Credentials/` or `3_Access_Keys/` files (passing GH_CONFIG_DIR by path is fine); never `cd`; never type a clock (print `date`); no GitHub writes. Severity: Blocker/Major/Minor/Info; GO = no Blocker or Major.
