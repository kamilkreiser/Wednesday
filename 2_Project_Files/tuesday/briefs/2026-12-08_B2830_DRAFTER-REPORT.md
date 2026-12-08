STARTABLE: YES (all four: A X367, B X368, C X369, D X370), each after Tuesday's Stamp. No question needs Kam.

# B2830 drafter report (s487, Tue 2026-12-08, drafted 21:41 to 21:55 AEDT)

## BLUF
Four OXPd kits from SWEEP-1940 lanes O1, O2, O5 and O7, written in the form of B2827A/B2821C. BASE moved after the sweep: main is now **36cfa7e3** (PR 244 landed 21:40:59 AEDT; GET 21:41 and again 21:54). Hosted at 36cfa7e3: `hosted3.py ... --total 5858 --rules 1169 ...` printed `HOSTED 36cfa7e3...: PASS` (push run 48042218740; `d2830/hosted_main.out`). Compare f0daf636...36cfa7e3 by GET touches 8 files, none owned by these kits, so every cited line of the sweep still holds, except one premise of O5 (below). Only open PR: 242.
**O5 premise corrected:** the P06 / 30 s guard half is gone. `ProbeTests.cs:13` is 120 s at main (PR 172), and BACKLOG item 294 (P06, Jira OXPD2-95) is TICKED (`BACKLOG.md:2291`, closed 2026-12-05). Kit C drops `ProbeTests.cs` from its owned paths. It adds `PrintStub.cs`, a test support file, for R07's wait on the stub's own record (Q1).

## Per kit
| Kit | STARTABLE | Path (bytes) | Read list | Owned | Gate | Hosted total |
|---|---|---|---|---|---|---|
| A X367 O1 (410/411/413) | yes | `2026-12-08_B2830A_SEAT-X367_oxpd2-o1-panel-key-enrolment-followups.md` (10700) | 61374 B | 4 M: Oxpd1PanelKeyEnrolment.cs, PanelKeyEnrolmentTests.cs, Oxpd1EnrolPanelKeyVerb.cs, Oxpd1EnrolPanelKeyVerbTests.cs | **G1** (a key's record; who-else answered: nobody new, operator CLI only) | S2 + 6 |
| B X368 O2 (415) | yes | `2026-12-08_B2830B_SEAT-X368_oxpd2-o2-scan-options-reader-cells.md` (10517) | 56887 B | 1 A: `tests/Datasec.Suite.Server.Tests/PanelDeviceOptionsReaderTests.cs` (new; ScanOptionRoutesCellTests.cs untouched) | G2 tests only | S2 + 11 (derived from its cell list) |
| C X369 O5 (267, 292-R07) | yes | `2026-12-08_B2830C_SEAT-X369_oxpd2-o5-lab-cell-timing.md` (10255) | 59206 B | 3 M: Print/PrintTests.cs, Print/PrintStub.cs, Lab Commands/Oxpd1/README.md | G2 | S2 + 1 |
| D X370 O7 (418/405) | yes | `2026-12-08_B2830D_SEAT-X370_oxpd2-o7-summary-wording.md` (9236) | 34856 B | 2 M: SharePointFiles.cs, Panel/ScanRoutes.cs; every changed line `///` | G2 comments only | S2 |

Sidecars `<kit>.measured`: 15, 21, 25 and 33 claims, all measured; `stamp_check.py` exit 0 on all four. Kit-tools: `fleet/state/s487/d2830/kit-tools-{a,b,c,d}/`. `clone.py`, `heavy.py`, `hosted3.py`, `mutants_c3.py` and `words.py` are byte-equal to d2827's (sha256 printed at drafting). `owned_x36N.txt` and `commit-message-x36N.txt` are new. Kits A, B and C are 0.3 to 0.7 KB over 10 KB, near the 10.2 KB of B2821C, and D is 9.2 KB. A further cut would have dropped required lines.
Seats: `ls tuesday/briefs | grep -oE 'SEAT-X[0-9]+'` (file names, top level; the content grep was not read, see below) gives highest X365, plus B2829A's X366 (file present), so X367 to X370 are taken. Siblings use N226, N228 and M195. READY lines `READY B2830<L>-X36N: <sha40>` match `status_watch.sh:56` `"READY B"[0-9]*`: a bash `case` test printed MATCH, as it did for the STOPPED and HANDOVER forms.

## Partition (by program)
`d2830/partition2830.py`: each new kit against X356, X357, X358, X359, X360, X361, M194, X365, X366 (B2829A's owned_x366.txt, present), PR 242 and PR 244 (file lists by GET), and each other. Final run at 21:54 printed `PARTITION: 0 shared paths` (rc 0). Control: planting `SharePointFiles.cs` into X357's set FIRED (`X357 vs X370: shared paths 1`, rc 1). Shared TEST PROJECT: A and B with X356, X357, X358, X365 and each other (`Datasec.Suite.Server.Tests`). That is a heavy-run neighbour, not a conflict, and the one-slot heavy.py rule covers it. Sibling drafters B2831/B2832 wrote no owned_*.txt by 21:54. Their kits (N226, N228, M195) are NexusAI and MPS, other repositories, so they cannot share an OXPd path.

## D-decisions (the drafter's)
D1 BASE 36cfa7e3, not f0daf636. D2 O5: P06 and the guard are dropped and PrintStub.cs is added. D3 O2: a new file rather than the 41 KB cell file, which keeps scan-options part 2 apart. No part-2 kit exists (grep of 12-07/12-08 kits). D4 O1: StoppedUnknown plus the existing owed line, the gate's first option, with the button state taken from the answer. D5 every seat on Opus, per `OXPd_2/CLAUDE.md:7` (row C2, `model-routing.md:92`).

## Q-questions for Tuesday (defaults; none needs Kam)
A: Q1 (a) StoppedUnknown; Q2 (a) `Written` on a Yes whose promote failed; Q3 (a) the nodelete shape (the table key stops proving the device, item 412's shape) goes to FOR RECORDS for the gate. B: Q1 (a) new file; Q2 (a) lands before part 2. C: Q1 (a) own PrintStub.cs; Q2 (a) README names the three causes; Q3 (a) accept R11's ~12 s. D: Q1 (a) Opus; Q2 (a) the seat's words inside the rules.

## Step inputs (MEASURED-LITERALS rule 4)
Every kit's Step 1 makes the lane, gate copy and clone from `<src>` (exists) and S2 (Tuesday's). The tests and the change use BASE files only, plus the new cells written in the same or an earlier step. Mutant JSON is written by the seat before its run step. The commit message is in `<src>`. hosted3 needs Step 5's (D/C/B: Step 4's) rules count. No step needs a later step's file.

## NEVER RUN / UNMEASURED
No build, test, mutant or compile in OXPd (no lock held): every frozen-free edit and the new cells are uncompiled. Never run: mNoRecordReads' NEW text (B), the xunit `-class` selector form (B), PrintStub's behaviour when a client aborts before its planted delay ends (C, DERIVED), and whether `nodelete` can occur with a real SecretStore. The Jira tickets OXPD2-89/95 were not read: the commission named them as references, the BACKLOG is the source, and their Jira status is a records pass's. `dotnet --version` was not run by the drafter (the seat's REFUSE check). The cell-prefix census (DO, PE12/13, EK07/08, R11) ran at f0daf636 in Tuesday's draft clone `s484/d2821/clone-oxpd`; none of those files changed to 36cfa7e3. The windows hosted leg's skipped count (21) was read only for 36cfa7e3, and the kits copy it.

## Outside the fences
None. Every read was by GET or a local read. No `cd`. No credential files opened: GH_CONFIG_DIR was passed as a variable only. No Jira call, no message, and no write outside `tuesday/briefs/` (4 kits, 4 sidecars, this report) and `fleet/state/s487/d2830/` (scratch, kit-tools, partition). Two scratch error files were quarantined to `d2830/_quarantine/`, not deleted. A recursive grep over `tuesday/briefs/` (subfolders included) was started in the background, ran past 120 s and was left to finish; it reads only and was not re-run.
