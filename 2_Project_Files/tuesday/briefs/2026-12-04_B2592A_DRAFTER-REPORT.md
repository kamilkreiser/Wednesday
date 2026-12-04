STARTABLE: yes — kit X245 (OX3 Lab): owed 153, 155 (the lab's half), 156 and 157 re-measured OPEN at main f5cb3f89 and built; the load reds 294 and 298 (with 292's guard half) answered by a 120 s Lab guard proved by a planted delay; 267 stays out; stamp_check rc 0, 169 of 169 claims measured

# Drafter report B2592A (commission B2592, lane A, seat X245, sweep lane OX3)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2592A_SEAT-X245_oxpd2-lab-owed-and-guard.md` (**67565 bytes**, 243 lines, 9 slots) and its `.measured` sidecar (169 lines). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s386/d2592A/`. Drafted from 21:31:46 to about 21:51 AEDT Fri 2026-12-04 (`date` at start and at 21:51:04).

## BLUF
- **The build:** ONE commit, 11 MODIFIED paths, 0 added: 3 under `src/Datasec.Suite.Lab/Commands/Oxpd1/` and 8 under `tests/Datasec.Suite.Lab.Tests/`. No csproj, no lock file, no type, no reference. There are 21 new cases (S17, E13, E14, V20, and 3 rows added to V17) and 9 mutants. Every number is PREDICTED:
  - Lab executable: `Total: 359` -> `380`.
  - Hosted total: `4854` -> `4875`.
  - Rules files: `1112` (unchanged).
- **Reading total for the seat: about 170 KB.** That is the kit (67.6 KB), plus the named source ranges, the eight BACKLOG items and the project CLAUDE.md (86.6 KB), plus kit X216's named sections (about 13.2 KB) and kit B2259's HEAVY (2.9 KB). Kit X240 was 91 KB and its seat reached 82% context.
- **Lock:** ONE heavy slot of `<project>/.tools/heavy-slots`, which reads `2\n`. `launch_when_cool.sh` has **no OXPd slot rule in its header**. The commission said to read one there, but a case-insensitive grep for `oxpd|heavy|slot` over its 94 lines printed 0 (control: `load` printed 13). The slot rule lives in `heavy.py`'s header, lines 7 to 17.
- **Learned from today's seats:**
  - Check (6) counts only a `"""` that OPENS a raw literal. This follows the ANSWER-1 rulings to X240 and X241, both read in the project's Briefs.
  - No ProjectReference is added, so no reference census is needed. I confirmed that the Lab is referenced by the Lab tests only (`BoundaryTests` B01/B02).

## Sweep items, re-measured at main `f5cb3f899304f749adeaa15e7904663bbd000013`
Main was read by GET at 21:32 and is the squash of PR 170. I used the tarball, with 0 key paths in it.

| Item | State | The read |
|---|---|---|
| 153 | **OPEN** | `LabFiles.cs:142` `MaxLinks = 40`, `:179`, `:182` `links++;`. No Lab cell makes a link chain: `CreateSymbolicLink` appears on 9 lines, and `loop` outside `Loopback` 0 times. |
| 155 | **OPEN** | The Oxpd1 README holds `mask` 0 times (control: `## Limits` 1). The client masks at `Oxpd1Client.cs:269`, and the deny-list stems at `DenyListData.cs:13` and `:16` include credential, secret, token and body. |
| 156 | **OPEN** | The four checks are still `Uri.CheckHostName` alone: `Oxpd1Command.cs:37` and `:417`, `Oxpd1EchoVerb.cs:49` and `:129`. The length check calls `CallbackAddress` (`:230` -> `:258`) with no catch. `uD8` occurs 0 times in Oxpd1EchoTests (control: 4 in WriteTests). |
| 157 | **OPEN** | `XmlSpace` at `Oxpd1Command.cs:1041` (it was `:1026` at PR 56). `u00A0` occurs 0 times in the Lab tests (control: `uD800` 2). |
| 267 / OXPD2-89 | **OPEN, held out (Q-A3)** | R07 at `PrintTests.cs` still uses `Assert.Single(stub.Seen)` after a 10 s bound. The "stub's own signal" fix needs a clock seam in the print command, which is a product change. OXPD2-89 is Backlog (GET). |
| 292 | **OPEN; its guard half is built** | R07 at 10 s of a 30 s guard. The W11 half is in the Server tests, outside this lane. |
| 294 / OXPD2-95 | **OPEN, built (guard)** | `ProbeTests.cs:13` `FromSeconds(30)`. OXPD2-95 is Backlog and was updated 19:26 today. |
| 298 | **OPEN, built (guard)** | It is the same class as 294 (P05, P06, P07, U06 and R07 at the 30 s guard). The sweep did not list it, but its owed change is the same one, so I folded it in. |
| "measure first" | **measured** | Lab load-red cell names appear on 32 lines of the 31 STATUS files of 12-03, against 2 lines of the 10 files of 12-04, and both 12-04 lines are non-sightings. The hosted Lab assembly passed in 20.7 s. Today shows no new sighting, so the guard change is the owed remedy and not a reaction to a new red. |

None of the items was closed by PRs 166 to 170 (the commits touching the Lab folders, read by GET). Nothing was dropped.

## D-decisions (Tuesday's defaults)
- **D1:** one helper, `Oxpd1ReadOptions.HostWord` (printable ASCII, then `CheckHostName`). Read uses `HostWord(host)` and write uses `Oxpd1ReadOptions.HostWord(host)`, so that each mutant's OLD text occurs once in its file.
- **D2:** echo's device host and callback host use the same helper.
- **D3:** README R1 (the host rule) and R2 (the masked-element Limit).
- **D4:** the cells.
- **D5:** guard 30 -> 120 s, one constant plus eight summaries.

## Q for Tuesday (each with its default)
- **Q-A1 (STOP-class), the guard:** default 120 s in this lane. Alternatives: record the class as known, or 60 s.
- **Q-A2, no loop row for 153:** default no loop row, because with the count removed a loop never ends and `RealPath` cannot be cancelled, so the mutant would hang. The 40/41 chain pins the bound instead.
- **Q-A3, 267 out:** default out.
- **Q-A4, the hosts:** default covers read, write, echo and callback, and leaves out probe, print and lab-cert.
- **Q-A5 (STOP-class), Lab reds:** default is that any Lab red in a run of this lane's tree is a STOP, V04 included, because the lane changes V04's file and the guard. X216's recording form applies to BASE runs only.
- **Q-A6, the gate:** default G2.
- **Q-A7, the window:** default 180/160, following X240's stamp.
- **Q-A8, names:** default `X245` and `b2592a/x245-lab-owed-and-guard`. At 21:31 `ls briefs | grep -i -c X245` printed 0 (control X240: 3), and it prints 2 now because of this kit and its sidecar.

## Chain inputs
- Step 0: the stamp.
- Step 1: `<src>`, heavy.py (S8), origin, S2.
- Step 2: the clone.
- Step 3: the decisions and the json from `<src>`.
- Step 4: the built BASE and empty `redproof/` and `keep-compile`.
- Step 5: the compiled tree and the json.
- Step 6: the green tree.
- Step 7: the staged tree, `words.py` and the message.
- Step 8: the commit and S2.

No step needs anything a later step produces.

## UNMEASURED / NEVER RUN
- No C# was compiled, and no test, mutant or tool was run (rule 5 forbids running a tool's `--list`). The compile-first step catches a frozen-text error as a STOP.
- RP-A's expected red set (E13, E14, V20) is DERIVED from the review's measurements of PR 56: a lone surrogate reads as a DNS name, and U+00FC, U+200B and U+FF0E are taken.
- The xunit v3 `-method` selector form for RP-G is not verified.
- The local duration of the Lab executable.
- **Lane B's own owned-path list:** lane B's kit did not exist at drafting. A program checked this lane's 11 paths against lane B's three globs and found 0 hits (a planted control hit 1).
- The `S17` arithmetic is from my Python re-statement of `RealPath` over real link chains, not from the C#.

## Records-lane sources
Not applicable: this is a build lane with no Jira write.

## NEEDS KAM
None. Owed 267's clock seam is a later build lane, not a question for Kam.

## Outside the fences (disclosure)
- **Read whole:** the commission, DRAFTER_RULES, sweep B2580, commission B2581 and its form B2561, kit X240 and report B2581A, the two ANSWER-1 files in the project's Briefs, and the 12-04 ledger rows 22 and 28.
- **Read in part:** `launch_when_cool.sh` (lines 1 to 60 read, grep over all of it) and the headers of heavy.py, mutants_c3.py, hosted3.py and stamp_check.py.
- **Jira:** one search, `project = OXPD2 AND ( key in (...) )`.
- **GitHub:** GETs only.
- **Key folders:** none opened.
- **No card read.**
- **System temp folder:** my RealPath prototype left two `lab-tests-<hex>` folders of empty link chains there, not in scratch. They were not deleted, under the never-delete rule.
- **Writes:** none beyond the kit, its sidecar, this report and `fleet/state/s386/d2592A/`.
