# B2931 DRAFTER REPORT: kit B2931A, seat X408 (lane L4, OXPd lab test server to the main holding X399 + X401)

Drafter B2931 for Tuesday s516, Wed 2026-12-09, 18:15:10 to about 18:25 AEDT (clocks from `date`). Brief: census B2929 section 4 item 1; Common of the B2927-B2929 commission and of B2890 (lines 5-11). Model Opus. Wrote only this report and the kit. No launch, stamp, push, post, mail or message; no `cd`; nothing written under `!CODING`. Scratch: `/private/tmp/claude-501/s/364665198871/scratchpad/b2931/` (`overlap.py`, `files_a624_4249.txt`, `ServerREADME.md`, `LabREADME.md`).

## Kit
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2931A_SEAT-X408_oxpd1-lab-redeploy-19.md`: 12974 bytes (target 12288, hard limit 14336: under the limit, 686 B over the target), 68 lines, ASCII only (`LC_ALL=C grep -c '[^ -~]'` = 0). FORM: X349's redeploy kit B2807 (the run-seat form the census names) plus the X404 section set (WHY, PLACES/OWNED, REFUSE AT ONCE, THE WORK, HOLDS, Questions, Stamp S1-S7, READ-WHOLE last).

## Sidecar
- FOUND: main = `4249bea3258e4b7977f6f332570aec6551f69f3a` (PR 277, X399, merged 07:10:27Z) by GET 18:15:51; X401 = PR 278 OPEN (18b63508, ahead 1 behind 1, 39 files); X403 branch 57e677c7 unmerged; X404 branch 404. `compare/a6245b77...4249bea3`: ahead 38, 136 files, build inputs changed 0 (control `src/` 68); X401 adds no build input. Dockerfile:6 `COPY out/linux/ ./` and Server README:132 say the image is the default edition, so the census's `-p:SuiteEdition=oxpd1` is a Question (Q-1, default: the default edition), not an instruction. X349 READY a6245b774fd7, blob sha 28eb52df..., storage `oxpd2mocksrvbkp`, environment about A$116.33 of A$120 (RELAYED, X349 STATUS:224-225). PRIOR WORK: `X408`/`b2931a`/`a6245b77` 0 in BACKLOG and CLARIFICATIONS; history.md holds `a6245b77` twice (PR 239 entries), `X349` 0.
- TESTED: overlap by program (below). Prior-work counts with controls. The kit's ASCII and size.
- NOT TESTED: the tool. **`vm2931.py` is NOT CUT** (two-file commission); the kit names it owed to Tuesday's stamp prep with the recipe (mk2807.py pattern). No build, no az, no device call. Settings: no new `Suite:` key found in the compare's added `src/` lines, but the API omits some patches (PhoneLink files' patches returned empty), so "no new setting" is NOT MEASURED whole; the kit makes a missing HostName a STOP. The state-route 200 png 67 after-value is PREDICTED from README:37.
- HOW: GitHub GETs with `GH_CONFIG_DIR=<project>/4_Credentials/.gh-config`; file reads; one python overlap program.

## Overlap (MEASURED, `overlap.py`, 18:17:41)
X408's writes: `<project>/.tools/b2931a-x408/**` and `<project>/1_Project_Definition/Briefs/2026-12-09_B2931A_X408_*` (no repo path). Against OWNED/STOP lists of X399, X401, X402, X403, X404 (incl. `AgentRouteCellTests.cs`), X400, X405 (B2927A), X406 (B2928A), R443/R444 (records files), T01 (its run lane): **REAL TOTAL 0**. **Planted control** (`src/Datasec.Suite.Server/README.md`, `contracts/oxpd1/README.md`, `.tools/b2919a-x403/gate/x`): **5 hits** (X399, X401, X403, X405, X406): fired. Device-time (not a path): the M577 is T01's 19:00-20:30; X402's Step 1b and Inactivity write also want the printer after 20:30, so the kit's printer step has its own slot S5 and refuses while X402 or a human test holds the device.

## Azure resources (all in `oxpd2-dev-rg`, subscription a6b8fe11, tenant ec01829b, OXPd agent login only)
Blob `images/suite-images-<sha12>.tar` in `oxpd2mocksrvbkp` (new, about 0.28 GB, about A$0.01 a month); one run-command on VM `oxpd2-mock-vm-server` (three `boot.env` image keys, backup `x408`); one restart (A$0); reads of the VM, blobs and the hybrid connection. Refused whatever the grant: production, another tenant or group, anything HP sees, role assignments, new resources, deletes, 443/azbridge.

## Open questions for Tuesday
1. **Grant row (STOP-class).** The TOP row of `EXPIRING-GRANTS.md` (line 9) is the SPENT X392 sign-in-rows read grant: reads only, under Kam's datasec-rd sign-in, empty scope cell. It covers **no** az call of this kit. As commissioned the seat runs Steps 0-3 (build, no az) and stops `STOPPED: NEEDS TUESDAY grant row`. The rows that covered X349's identical writes are line 16 (2026-12-03 "spin up any resource ... emulated client environment"), line 25 (`oxpd2-dev-rg` full control) and line 18 (A$120 ceiling). Tuesday: name the row (S1), or correct the commission.
2. **Tool cut** (`vm2931.py`, `mk2931.py`, re-pin, selftest, mutants) is owed to a stamp prep; S6 cannot be filled without it.
3. **Lab deploy hold** (X399 kit B2901A:55) must be lifted in S3; X401 (PR 278) must be merged (REFUSE otherwise).
4. Q-1 (edition, default the default edition), Q-2 (writes after 20:30, default), Q-3 (printer reads only), Q-4 (X402 not assumed).

## Launch line
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X408 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2931A_SEAT-X408_oxpd1-lab-redeploy-19.md'"`

DRAFTER B2931: DONE
