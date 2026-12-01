# B2404 COMMISSION (one in-session drafter, READ-ONLY) -- Datasec / OXPd_2: the onboarding binding follow-up of review B2392 (PR 108), F1 to F3 (seat X172)

Commissioned by Tuesday s356 on Kam's words in the Tuesday terminal on 2026-12-01, verbatim: "please continue to push OXPD as fast as you can. the more time we have to test the betters". `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole. Main is `e83e3bdd4432a111e75896474a7f0b6122b4bf05` (read by `gh api -X GET` just before this commission; the kit's Step 1 runs hosted3 on BASE itself).

## WHY
Review B2392 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2392_verify/VERDICT.md`; read it WHOLE) graded PR 108 (the onboarding binding, squash 27dc6b2d) GO WITH FINDINGS:
- **F1 (Minor):** the agent shape rule's four refusal branches and the CA and button bounds have no cell: a cell per branch and per bound, each red-proved by its mutant.
- **F2 (Minor):** the stub never lists an agent record in the shape the writer registers: make the stub list that shape (from HP's description the review cites, never invented) and a cell that reads back what the writer registered.
- **F3 (Minor):** the stub answers the CA store as base64 DER, not base64 PEM as HP's description says: the stub follows the description the review cites (quote its lines in the kit); cells that were green on DER are re-read (census: grep the landed tests for the CA store's reads and list each).
- F4, F5, F6 are notes: NOT in scope. **F5 restates the product owner's ruling C-84 (CLARIFICATIONS.md): the first caller wired to a REAL device needs his word.** This lane wires NO caller and touches no device: a stub and cells only. Any step that would reach the printer or add a caller is a STOP.

## OUTPUT
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2404_SEAT-X172_oxpd2-onboarding-followup-b2392.md`, its `.measured` sidecar (`stamp_check.py --init`, then filled, UNCONDITIONALLY), and a report `..._B2404_DRAFTER-REPORT.md` (first line `STARTABLE: YES|NO`). **Form: kit X164 (`tuesday/briefs/2026-12-01_B2388*_SEAT-X164_...`, landed as PR 108: find the real file name) and kit X169**: frozen whole files applied by a lane tool, mutants, the hosted run.

## THE LANE
- **Owned:** the folders PR 108 changed (read `gh api -X GET repos/datasecau/OXPd_2/pulls/108/files` and list them) that hold the binding, its stub and its tests, ONLY. **Partition stated from both sides:** sibling seats commissioned the same hour: X170 owns `src/Datasec.Suite.Adapters.Oxpd1/` and `tests/Datasec.Suite.Adapters.Oxpd1.Tests/`; X171 owns `src/Datasec.Suite.Server/` and `tests/Datasec.Suite.Server.Tests/`. **If any path this lane must change falls inside X170's or X171's folders, the report says `STARTABLE: NO` and names the path (Tuesday re-partitions); never share a file.** The kit's S3 names X170 and X171 as allowed beside; prove disjoint by program over the tree of e83e3bdd.
- **Kit-form lines (owed from s355):** "No history.md entry, even at wrap: STATUS only." Every WORKING clock from `date` in the same command.
- Seat runs on Opus; ONE G2 gate (stub and cells, no product path to a device). Launch line through `launch_when_cool.sh` with `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` and `BRIEF_SEAT_LEVEL=opus`. Seat id X172 (free at commissioning). The kit ends with a Stamp section of `____` slots and the last line `READ-WHOLE-BY-TUESDAY: ____`.

## FENCES
READ-ONLY toward the OXPd project and repository (`gh api -X GET` and a scratch clone only), Jira, Azure, the printer, the board and mail; no heavy build or test run; never read `3_Access_Keys/`, `4_Credentials/` (beyond `GH_CONFIG_DIR`) or `Source_Documents/`; never cd; never delete. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2404/`. Final message under 1500 characters, first line `STARTABLE: YES|NO`, then the output paths and what Tuesday decides at the stamp.
