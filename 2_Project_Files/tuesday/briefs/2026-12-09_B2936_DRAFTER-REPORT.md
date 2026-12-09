# B2936 DRAFTER REPORT: kit L8 + L17 (OXPd design documents 02 and 03), seat X409

Drafter B2936 for Tuesday, Datasec / OXPd_2 only. Reads 19:17:05 to 19:22:46 AEDT 2026-12-09 (clocks from `date` in the same command). GitHub `gh api` GET only with the project's `GH_CONFIG_DIR`; file reads; nothing written under `!CODING`; no launch, stamp, push, post, mail or message. Scratch: `/private/tmp/claude-501/s/364665198871/scratchpad/b2936/` (`overlap.py` sha256 `3ce768ca...0784`, two README copies at main).

## Output
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2936A_SEAT-X409_oxpd1-docs-l8-l17.md`, 13392 bytes unstamped (hard limit 14336; over the 12 KB target by about 1.2 KB), ASCII only (non-ASCII line count 0), 54 lines, sha256 `27e45a433c867693e4e1f8fc64a30598e955138f7bd3a81ac1ab954820f68e2f`. FORM: the X404 kit's sections (WHY / RULES / PLACES / REFUSE AT ONCE / THE WORK / READ LIST / Questions / Stamp S1-S7 / `READ-WHOLE-BY-TUESDAY: ____` last), with the documents-pass write discipline of X302 (B2706B).
- **One seat, not two.** L8 (owed 140) and L17 (the Action/Security section, owed 451's card-tap lines) write the SAME files, `Design/02_architecture.{md,docx,pdf}` and `Design/03_plan-of-attack-and-build.*`. Two seats would overlap on every byte they write and both remake the Word/PDF, so X410 was not written.

## FOUND (MEASURED)
- main by GET = `3ab03792a5910d6c2497f4a7fd18379ebf4e8b90` (PR 279, X404) at 19:17:05; 278 (X401, squash 9aaa44ed) and 277 (X399, 4249bea3) landed; open PRs 0. Tree 1186 blobs, not truncated: `AG/Action/` 7 (control), `AG/Security/` 0, `contracts/oxpd1/**2025_01_29**` 0, `Adapters.Oxpd1/Oxpd1{Action,Security}.cs` 0. X403 branch `b2919a/x403-oxpd1-security-core` still 57e677c7, ahead 1 behind 3 (X407 fix not pushed). `matching-refs/heads/b2936` 0.
- **Census path correction:** B2929 section 2 and section 4 item 3 name `1_Project_Definition/02_architecture.md` and `03_...md`. They are at `1_Project_Definition/Design/` (beside nine `.pre-*` sets). `1_Project_Definition` is not a git repository. Its documents are written by a documents seat, not a records seat. R444's kit lists `Design/` as read-only to records.
- Docs live sha256: 02 `.md` `d8e20e78...e12b` (1461 lines), `.docx` `a0cefd03...c9ab`, `.pdf` `2c57f37f...f96a`; 03 `.md` `59a4224c...2573` (928 lines), `.docx` `e119521c...5243`, `.pdf` `416fc18a...215b`; `.pre-1209` 0. Every line census/B2918 cite (02: 15, 50, 66, 251-253, 264-266, 366, 408, 502, 657, 881, 1440; 03: 499) re-printed and still says what was cited. `1.8.4.1` in 02: 10 lines (6 body, 4 change log); 03: 10 (6 body, 4 change log). `05_readiness-to-build.md` has 4 `1.8.4.1` lines (out of the census's scope: kit Q3).
- Records: BACKLOG 140 (`:1070`) and 451 (`:3552`) open; C-85 `:1116`, C-356 `:4244`, C-371 `:4332`, C-375 `:4354`, C-376 `:4360`. R443 and R444 STATUS last lines READY (finished; no records pane).
- Render path: `<project>/.tools/b2706b-x302/` holds `docx02.py`, `docx03.py`, `style_r379.html` with X302's pins (re-hashed equal), recipe `b2706b.py:413-458`; pandoc 3.13; Chrome 158.0.8127.108.
- tmux at 19:19: `%0` Tuesday, `%2060` T01 (B2914A); no X403/X404/X405/X406/X407/X408 pane.

## FIRMWARE (Kam 15:01:12, C-356)
`1_Project_Definition/FIRMWARE-COMPATIBILITY.md` read whole (3441 B, sha256 `2f231cdf...3b6c`, 8 rows from R443/R444). The kit uses it in three ways:
1. It is the ONLY source of firmware facts the new text adds (Rule 6). Every value added must occur byte-equal in the register, with its row named. Step 4's checker tests this by program. Its planted control (`FutureSmart 9`) must fail.
2. 02 `:265` (the "Firmware spread" row) gains a passage saying the minimums are kept in the register, the source for the help files. The new section 12.5 copies only the rows that bear on 1.x and the Action/Security services: 1.9 full set FutureSmart 4.7+, 1.x up to FutureSmart 5, OXPd 2 FutureSmart 6+, the lab M577 at Bundle 5.10.0.7, and Action/Security advertised with working UNMEASURED.
3. Any firmware fact the seat finds that is not in the register (02 `:265`'s field-report versions included) is not written into 02. It goes to FOR RECORDS for a records seat, the register's writer. The seat never writes the register.

## OVERLAP (MEASURED, `overlap.py`, fnmatch over owned globs, 19:22:46)
Live lists: X403/X407 (the 10 `A` paths of 57e677c7 by compare GET + lanes/STATUS), X405 (Rule 1: `contracts/oxpd1/hp/*`, `inputs.sha256`, `CR`, `ContractTests.cs`, `StubDevice.cs`), X406 (Rule 1's 9 `A` + `Oxpd1Client.cs`, `OV`, both READMEs under Q7), X408 (lane + STATUS only; no repo or records path), X402 (3 paths), X400 HELD (3 paths), R443/R444 (the four records files). X409 OWNED: 16 paths, **overlap 0**. **Planted control** (`BACKLOG.md`, `contracts/oxpd1/README.md`, `AG/Security/README.md` added): 3 hits, R443/R444, X405, X403/X407: **CONTROL FIRED**. Also by count: `Design/` and `02_architecture` appear 0 times in each of the 8 live kits (X406 names the register once, as a read).

## TESTED / NOT TESTED / HOW
- TESTED: main, PR files, tree counts, branch heads, cited lines, sha256 of docs, register and render tools, overlap with control. All are above.
- NOT TESTED: no text written, no checker written, no render run. Page counts and the Word title string are not measured. X406's final OWNED list is not checked against a stamp (its kit text was used).
- HOW: `gh api` GET, `shasum -a 256`, `/usr/bin/grep -n/-c`, `sed -n`, `python3 -I overlap.py`.

## Launch line (Tuesday, after the stamp)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X409 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2936A_SEAT-X409_oxpd1-docs-l8-l17.md'"`. Model claude-opus-5-5 (project CLAUDE.md line 7, C-56). Level opus: the cite discipline and the firmware check outweigh the prose (a Tuesday call).

## Questions (in the kit, with defaults)
Q1 OXPD2-55 attach: (a) not here, FOR RECORDS. Q2 03 plan rows for L11-L16: (a) none, because the docs describe main. Q3 `05_readiness-to-build.md`: (a) untouched. Q4 main moves before the write: (a) describe S2's BASE, name the new landing in FOR RECORDS. Q5 wait for X403: (a) no, run now; 12.2 states the Security core is not on main.

## Open question for Tuesday
Run now or hold for X403/X407? Under Q5 (a) the section on Security says "not on main at 3ab03792", and a second documents pass must append the Security core once it lands. Under (b) one pass covers both, but the launch waits on X407's fix and X403's gate. Ticks of 140 and 451 stay with the next records pass in either case, as with X302 and item 378.

DRAFTER B2936: DONE
