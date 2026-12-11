# COMMISSION B3045 (Tuesday s548, Fri 2026-12-11): ONE kit drafter, re-cut of UP4 (Universal Print cloud IPP client) for seat X463 (Datasec / OXPd_2). Read only except your own output files.

## Why
Kam's instruction (live board 2026-12-11 10:08:20, verbatim): "Please build universal print and everything else you can.  as many agents as you can and I will test Sunday around midday". The kit B3039C (seat X462) put `CloudIppClient` in `src/Datasec.Suite.UniversalPrint`. The landed cell `SurfaceTests.L03` (`tests/Datasec.Suite.UniversalPrint.Tests/Registration/SurfaceTests.cs`, around line 232; summary line 11 "no network") bans every `System.Net*`, `Microsoft.Identity*` and logging reference in that library, so the seat STOPPED (UP.Tests whole 573, failed 1: "L03: System.Net.Http, System.Net.Primitives"). That was a fault of the drafter and of Tuesday's stamp.
**TUESDAY'S RULING (Tuesday's, not Kam's): L03 stays as it is. No change to SurfaceTests.cs, and no new exemption in it.** Move ONLY what needs networking out of the UniversalPrint library.

## Read whole
1. The parked seat's handover `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-11_B3039C_X462_HANDOVER.md`. It holds the measured results, which members pull System.Net.Http and System.Net.Primitives (CloudIppClient.cs only), and the test-helper visibility problem.
2. The six parked files in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3039c-x462/keep/` (each one verified green except L03), and `.../b3039c-x462/mut.py`.
3. The old kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039C_SEAT-X462_oxpd-up-cloud-ipp-client.md` (stamped by s548), its drafter report, and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039C_X462_ANSWER-1.md`.
4. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`; `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`.
5. Source at main through `gh api -X GET` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'`. Read main's sha first and name it. It was 30bdb7c5f146853fc1ee1117ec3f13cc67b02f54 at commissioning.

## Decide and measure (the placement is yours to measure; Tuesday stamps it)
- Measure at least two homes and pick one, with the evidence in the report:
  - (i) a NEW library project (for example `src/Datasec.Suite.UniversalPrint.Cloud`). Its csproj references UniversalPrint. Measure what it needs: the slnx entry, a `packages.lock.json` produced the way the repo's other projects' lock files are (measure how), Directory.* defaults, any repo rule or test that enumerates projects (repo_rules.py, slnx-walk cells, release_guard), and its rules count.
  - (ii) an EXISTING project that already may reference networking and could reference UniversalPrint without a cycle. Read every candidate's references and its own surface or reference guard cells, the way L03 guards UniversalPrint.
- **For the chosen home, grep its test project and the whole tests/ tree for reference and surface guards (`GetReferencedAssemblies`, `banned`, `no network`, `L0[0-9]_`) and print each one beside the Rule that places a type there.** This is the step that was missed.
- Keep `CloudIppClientOptions`, `CloudIppException` and `CloudIppError` in UniversalPrint only if that is the better design, and say why. Re-use the parked files' text verbatim where the placement allows; any change to them is a listed D-decision.
- The tests: the cells need internal helpers of UniversalPrint.Tests (FakeIssuer, TestClock, Bench.T0, Expect.NewId; see the handover). Measure both ways (cells stay in UniversalPrint.Tests with a ProjectReference to the new home, or a new test project with copies) and confirm L03 stays green in the chosen layout. L03 reads the library's references, not the test assembly's: prove that from its code.
- CX09's folders and its 85-file floor and R1 count are re-measured for the new layout.
- OWNED PATHS will include csproj, slnx and lock files: list each one exactly. Name the STOP list: X459's owned paths (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b3037a-x459/gate/owned_x459.txt`, cut -f2) and UP2 / PH from their kits (`2026-12-11_B3039B_SEAT-X461_*`, `2026-12-11_B3035A_SEAT-X455_*` in Tuesday's briefs). If a slnx or lock-file change collides with one of them, that is a STOP question in your report.
- Seat **X463**, kit **B3045A**, lane `.tools/b3045a-x463`, branch `b3045a/x463-oxpd-up-cloud-ipp-client`. Model Opus (security-surface: bearer token and host allow-list).

## Output
Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3045A_SEAT-X463_oxpd-up-cloud-ipp-client.md` + `.measured` (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0). The template shape is B3039C's: the Stamp section with slot lines ending in ____, and last line `READ-WHOLE-BY-TUESDAY: ____`. The kit tells the seat to start from the keep/ files (cp, cmp, sha256 equal to the handover's table). Report `..._B3045A_DRAFTER-REPORT.md` (BLUF first, the placement evidence, Q-questions each with a default), last line `DRAFTER B3045A: DONE` or `DRAFTER B3045A: STOPPED <reason>`.

## Holds
Read-only toward OXPd_2; never write under `!CODING`. No dotnet run in the project tree: a probe goes in your own scratchpad with the project-local dotnet. No Azure, tenant, Graph, device, board, mail or Jira action. No HPSM-POC. No stamp, launch or message. Never `cd`; never type a clock (print `date`). A zero you report uses /usr/bin/grep -i with a positive control. Reply under 60 words: kit path and bytes, stamp_check rc, the chosen home, and the report's last line.
