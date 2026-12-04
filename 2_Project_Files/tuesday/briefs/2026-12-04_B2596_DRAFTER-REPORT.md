STARTABLE: yes — Q-B1 outcome (c): no real device capture of a request to either Agents request reader exists, so D1 (the frame check, its G05/C13 rows and four mutants) is withdrawn; kit X248 is re-drafted as owed 269 whole plus owed 270's second note (one test cell, three READMEs) at BASE c69b8f11, stamp_check rc 0 (113 of 113)

# B2596 DRAFTER REPORT (seat X248 re-drafted; amends kit B2593B)

Commission `tuesday/briefs/2026-12-04_B2596_X248-Q-B1-MEASURE-AND-REDRAFT_COMMISSION.md` and `tuesday/DRAFTER_RULES.md`, each read whole; kit B2593B and its report read whole; its `.measured` sidecar read in part (its first 40 lines and every line on uptime, NuGetAudit, git identity, panes and STOPPED, as the form for this sidecar). First `date` 22:44:56 AEDT. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s388/d2596/`.

## Q-B1: the evidence for outcome (c)
**No real capture of a request to `Oxpd1AuthenticationAgent` (POST `/oxpd1/agents/authentication`) or to `Oxpd1CheckedAccessoriesEndpoint` exists anywhere I was allowed to look.** Each search, with its positive control:

1. **The repository at origin main `c69b8f11`** (tarball into `<d>/base`, 1368 entries, 0 key-like paths). `grep -r -n -i -E 'M577|captur|recorded|real device|from a device|device sends|UNMEASURED|not measured'` over `AT`, `AG` and `tests/Datasec.Suite.Server.Tests/AgentRig.cs`. Every hit about framing says UNMEASURED:
   - `AT/AuthenticationAgentTests.cs:12` and `AT/Accessories/FakeCardReader.cs:9` ("how a device frames a callback is UNMEASURED");
   - `AG/Accessories/README.md:69` ("UNMEASURED: how an M577 or any other OXPd 1.x device frames either callback");
   - `AG/Callbacks/README.md:37`;
   - `AgentRig.cs:130` ("how a device frames it is UNMEASURED").
   
   The search's own control: it matched the `UNMEASURED` lines above. A `find` for `*.xml|*.soap|*.txt|*.http` outside bin/obj found only `build/denylist/dev_ca_sha256.txt`, so the repository holds no recorded fixture.
2. **The device runs named by the commission.**
   - **2026-11-24, seat X62 (`Briefs/2026-11-24_B2044_STATUS.md`) and seat X72 (`..._B2068_STATUS.md`):** every OXPd call went Mac to M577. B2044's named limits, line 168, say "Still UNMEASURED: the printer-to-Mac direction".
   - **2026-12-04, seat X228 (`Briefs/2026-12-03_B2547C_X228_STATUS.md`, READY line):** it wrote a top-level button only ("No sign-in agent write"). The tap reached `/panel/entry`, which is not an agent reader.
   - **2026-12-04, seat X233, the printer at 13:32 (`Briefs/2026-12-03_B2558_X233_STATUS.md` FOR TUESDAY; `..._ANSWER-1.md`):** choosing 'Datasec X233 agent' gave one relay connection, 13:39:20 to 13:40:20. The STATUS says: "Which route answered is UNMEASURED here; the server's request log for that minute would say". It also says: "The server's own request log for the K2 window was not read". The relay log `.tools/b2558-x233/logs/azb-k2.azb.out` has 44 lines of `LocalForwardBridgeConnectionStart/Stop` events. `grep -c -i -E 'Envelope|POST |agents'` printed 0; the control `LocalForwardBridgeConnectionStart` printed rows at 02:23:18, 02:32:48 and 02:39:20Z.
   - **Why no instrument could have recorded it.** The server logs no request line: `ServerHost.cs:78` sets `Microsoft.AspNetCore.Hosting.Diagnostics` to `None` (MEASURED at `c69b8f11`; also B2568's report, lines 145-150). azbridge forwards TLS bytes only. Kit B2570B (X237, the VM retest) has no STATUS in `Briefs/`.
3. **Program census of `<project>/.tools/b*/`** (`<d>/tools/scan.py`; output `<d>/scan_tools.txt` and `<d>/scan_tools_filtered.txt`).
   - **Frame:** 298 lane folders; 893157 regular files read; 7588 names skipped. Skipped: `clone`, `home`, `tmp`, `pipes`, `dotnet-home`, `bin`, `obj`, `out`, `.git`, and any name matching cert, key, pem, pfx, p12, secret, password, `.env` or keychain, plus FIFOs.
   - **Patterns:** `agents/authentication`, the SOAP 1.2 namespace, `HidReportEvent`, `AuthenticationContextId`, `CheckedAccessoriesEndpoint|oxpd1/accessories`.
   - **Control:** a planted `<d>/ctl/b9999-ctl/logs/planted.log` fired 1 on each of the five patterns. A planted FIFO was skipped: the first run hung on a FIFO in some lane, and I stopped it and re-ran.
   - **Hits after removing source copies, gates, keeps and scripts** (128 / 421 / 114 / 258 / 78 files): all are repository blob scans, `gh` fact files, tool checks and mutant logs.
   - **In the device lanes** (b2044, b2068, b2547a-x226, b2547b-x227, b2547c-x228, b2558-x233, b2552tb-x232):
     - The SOAP namespace appears only in the lab client's own `session/*/oxpd1-client.log` (Mac-to-printer request/answer records, fields `Read, Url, Request, Answer`) and in dry-run summaries.
     - `agents/authentication` appears only in `b2558-x233/ledger.json` (the registered service URL) and in a source copy in x232.
     - `HidReportEvent` and the accessories endpoint have 0 hits in any device lane.
4. **`1_Project_Definition/` read-only, `Source_Documents/` skipped** (flat scan, `<d>/scan_pd.txt`: 1552 files read, 16 names skipped). The 11 `agents/authentication` files are kits and STATUS files (X113, X125, X226, X228, X230, X233, X236), and the one SOAP-namespace hit is a quoted code constant (X178 STATUS:175). `CLARIFICATIONS.md` has one "request log" line (`:3160`, in C-239, a landing note), and it is not a capture.

**The accessories endpoint cannot have been captured:** no file of `src/Datasec.Suite.Server` names `Oxpd1CheckedAccessoriesEndpoint` (0 files; the control `Oxpd1CheckedAgentEndpoint` is in 3 files).

**The device-capture lane** is written as one paragraph in the kit (THE DEVICE-CAPTURE LANE). It needs:
- a shape-only recorder behind the agent route (a code lane with its own gate);
- then one M577 run after kit B2570B (X237) puts a prompt-drawing server on the VM, with agent `33ece68e` (still registered) and Kam at the printer choosing it once.

Kam's printer, the M577, is on: X228 and X233 reached it on 2026-12-04, and he was at it at 13:32.

## The kit
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2596_SEAT-X248_oxpd1-agents-frame-and-census.md`, 64695 bytes. Its sidecar `.measured` sits beside it. `stamp_check.py <kit>`: **rc 0, 113 claims, 113 measured** (`<d>/stamp_check.out`).
- **Names:** seat X248, lane `b2596-x248`, branch `b2596/x248-oxpd1-agents-census-and-readmes`, STATUS `2026-12-04_B2596_X248_STATUS.md`, pane `Datasec/OXPd2-X248`. The file name keeps "frame-and-census", the path the commission named; the Step-0 copy is named `...census-and-readmes.md`.
- **BASE `c69b8f110e9553fba45bd7fc2bed85f4206295e5`** (MEASURED 22:45:40, the PR 171 squash).
  - Pull request 172 is open (X245, 11 Lab files, none on this lane's lists).
  - The 4 files and the 9 STOP-list files hash equal at `f5cb3f89` and `c69b8f11`.
  - `diff -rq` of the two tarballs shows 6 rows, all Onboarding or Universal Print.
- **Hosted numbers at BASE**, MEASURED from run `47327584014`'s job logs (`<d>/hosted/`):
  - linux and windows: `total: 4862`, skipped 4 / 21, guards 48 / 46 and 49 / 47;
  - rules: `Ran 154 tests`, floor 154, `RULES: clean (1112 files)`.
  - Kit B2593B's FACT 9 total of 4854 is stale; PR 171 added 8.
- **Edits** (`<d>/seat-tools/edits_x248_b2596.py`, sha `950809d5…`):
  - tests group: T1 and T2, kit B2593B's T5 and T6 unchanged;
  - product group: P1 and P2 (B2593B's P5 and P6, unchanged), and P3 (B2593B's P7, re-worded).
  - Dropped: T1 to T4 and P1 to P4 of B2593B.
- **P3 re-word:** the B2593B sentence, plus "The request readers of the Agents library are not held to this rule." This is true at BASE, and no reader changes.
- **Checks run on the edits:**
  - `proto` printed 5 `OLD-count 1` lines, rc 0.
  - A simulated apply equals `proto` on 4 of 4 files. A second apply of each group refused with rc 1.
  - The prior-work control refused with rc 1 at CallbackCredentialTests.cs, and its copies were byte-equal (4 of 4 `cmp`).
  - The Callbacks README and K13 AFTER hashes equal B2593B's (`f2451ded`, `9bdf2d50`), a cross-check.
- **Expected diff:** `x248_b2596_expected.diff` (sha `35e502c8…`), 81 lines, 16 added, 12 removed.
- **Scans of the added lines and a draft message** (180 characters):
  - `words.py` clean (2 files), control 13 of 13;
  - B-number/seat regex 0, both controls 1;
  - `oxpd2` 0 (control 1); non-ASCII 0 (control 1); forbidden calls 0 (control 1);
  - `rawcheck` TOTAL 0, control opener 2 and close 0.
- **Census:** 53 methods and 53 labels before and after, equal by `cmp`; `[InlineData(` 157 → 157; Theory 27 → 27.
- **Mutant:** `mutants_x248_b2596.json` (sha `94567f0b…`) holds one row, `mSecondComparer`, byte-equal to B2593B's row. Its OLD occurs once at BASE and at AFTER; the cells are the 53 labels.

## D-decisions and consequences (Tuesday's)
- D1 and D2 are withdrawn (outcome c). D3, D4 and D5 are as drafted, minus P4.
- **No red-first run is possible.** K13's type census is green at BASE with one implementer. In its place is a "census-escape pair":
  - `mSecondComparer` applied at BASE, where K13 is PREDICTED green (a K13 red there is a FINDING, not a STOP);
  - then the mutant run after the tests group, where K13 must turn red.
- Heavy work is shorter (about 70 minutes). The window default is READY at Step 0 + 150.

## Q-questions for Tuesday (defaults assumed in the kit)
- **Q-B1:** answered (c); S4 restates it in words.
- **Q-B2:** reflection census (unchanged).
- **Q-B3:** scrub order not in this lane (unchanged).
- **Q-B6 (changed default):** G2, since the change is tests and docs only (`model-routing.md:109`). Alternative: G1, because K13 pins the sign-in path's credential comparer. My suggestion is to keep G1 if you want parity with B2593B.
- **Q-B8:** the names above; READY at Step 0 + 150.

## UNMEASURED
- The Agents executable's BASE `Total`.
- Whether the type census compiles and runs green (no build by me).
- `mutants_c3.py --list` and `run` with the new json: NEVER RUN. The `MUTANTS: 1 of 1 …` line is PREDICTED from the tool's form.
- `ci.yml` line pointers and the toolchain versions are RELAYED from B2593B. `ci.yml` is unchanged between the bases (MEASURED).

## Outside the fences (disclosure)
- **The lane-folder scan read file contents** under every `.tools/b*/` folder except the skipped names. It read no `4_Credentials`, `3_Access_Keys` or `Source_Documents` folder and no file whose name looks like a key, certificate, secret or env file. Lab client logs were read only to check their field names.
- The first scan hung on a FIFO and was stopped by TaskStop; nothing was written by it. The empty `<d>/hosted/*.raw` files from a refused first `gh` log fetch were overwritten in place.
- I did not run `mutants_c3.py --list`. Nothing went to `/tmp`, any project folder, Jira, mail or the board. No `cd`. Nothing was deleted.
