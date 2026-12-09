# COMMISSION B2958 (Tuesday s524, Thu 2026-12-10): DRAFTER of three seat kits from sweep SWEEP-B2957. Datasec only (OXPd_2 and MPS). You DRAFT; you do not run, stamp or launch, and write nothing in any project folder.

## Read whole
- The sweep: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_SWEEP-B2957_datasec-actionable-lanes.md` (lanes OX1, OX2, OX3, OX4, MS1: their scope quotes, owned paths, re-read lines, heavy-slot notes).
- Template build kit and its prep: `.../tuesday/briefs/` files matching `B2927A_SEAT-X405`, `B2935`, `B2953` (house shape: STATUS channel, REFUSE AT ONCE, Step 0 measured inputs, owned paths, heavy-slot rule via heavy.py, hosted run read, READY line, Stamp slots `____`, last line `READ-WHOLE-BY-TUESDAY: ____`). For MPS, the newest MPS kit in `.../tuesday/briefs/` (`ls -t | grep -i -E 'SEAT-M[0-9]+'`, first hit) and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`.
- Each project's `CLAUDE.md` and the BACKLOG items / tickets each lane quotes (OXPd BACKLOG 454 to 457 at the project root; MPSCALC-369 through the project's own read script, never printing a key; never open any `.env` or `3_Access_Keys`).

## Kits (one seat each; Tuesday's lane merge, written as mine: OX1+OX2 and OX3+OX4 share a test project and the one heavy slot, so each pair is one seat)
1. **X416 = OX1 + OX2** (Action and Security names read-back cells, BACKLOG 457; tests only, G2). Kit `.../tuesday/briefs/2026-12-10_B2958A_SEAT-X416_oxpd1-names-readback-cells.md`. Note: R446 (live now) adds a Note line to 457 and comments on OXPD2-111; X416 never edits BACKLOG.md or Jira; it reports FOR RECORDS.
2. **X417 = OX3 + OX4** (Action README overclaim + signature-before-parse cell, BACKLOG 454/456; reply write XmlWriter refuses, 455; G1 because of 455). Kit `..._B2958B_SEAT-X417_oxpd1-action-readme-and-reply-write.md`.
3. **M-lane MS1** (MPSCALC-369 web tests timing out under load; measure first; tests only). Kit `..._B2958C_SEAT-M<next>_mps-web-test-timeouts.md` (find the next free M number by `ls`).

## Rules
- BASES by GET: OXPd main `d2abf624824373f78c0ea4bd754028caf242bd19`, MPS main as the sweep printed (re-read). Every cited line re-read at that base and quoted. Hosted totals at d2abf624: linux and windows 6150, failed 0, RULES 1208; predict new totals, mark PREDICTED.
- Partition (state in each kit, the foreseeable breach a STOP): live or planned beside: X413 (lab window), X414 (tenant reads), X415 (S4: `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs`, ServerHost, panel phone tests, a README), R446 (`1_Project_Definition/**`, BACKLOG.md, Jira). X416 and X417 must share no file with each other or with those. Own clone each, own branch (`b2958a/x416-...`, `b2958b/x417-...`, `b2958c/...`); one heavy OXPd build at a time (heavy.py; X415 may hold it: the kit waits, never forces).
- Each kit 6-10 KB, standalone; `.measured` sidecar each (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>` then filled; rc 0).
- Report `..._B2958_DRAFTER-REPORT.md` (per kit: FOUND / TESTED / NOT TESTED / HOW, open questions with defaults) ending `DRAFTER B2958: DONE` or `DRAFTER B2958: STOPPED <reason>`.

Model: Opus (X417 is G1 on a signed route; Tuesday's routing choice). Never `cd`; mark facts MEASURED / RELAYED / DERIVED / PREDICTED. Reply under 80 words.
