STARTABLE: YES (seat X339, after the stamp; no wait on any other lane: 0 open PRs, X332 writes no repository path)

# B2780 drafter report: one kit, seat X339, lane PKD-B (Tue 2026-12-08, drafted 02:48-03:00 AEDT for Tuesday s476)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2780_SEAT-X339_oxpd2-pkd-b-enrol-panel-key-verb.md` (21598 B, 103 lines) and its sidecar `.measured` (`stamp_check.py <kit>` rc 0: 31 claims, 31 measured).
- **Tools (`<src>`):** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s476/d2780/kit-tools/` (9 files; full hashes in `s476/d2780/tools_sha256.txt`): clone.py 6dc8394528ea9f94, commit-message-x339.txt eb0bdb0c96354664, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, mutants_c3.py 08e43be70cb1e3e8, mutants_x339_frozen.json f818a8c6ec3e652a, owned_x339_split.txt 9d4486e730810cda, owned_x339.txt e5fec52a9a6ff28c, words.py 1863886bb7e2a421. The five .py files are byte copies of B2776's stamped `<src>` (same first-16 hashes as its S6).

## Seat, lane, items
- **Seat X339, lane PKD-B** (design note B2768A section 2.1 and the PKD-B row of section 3).
- **Items:** owed 389 (the enrolment verb `oxpd1-enrol-panel-key`, with enrolment and two-slot rotation) and gate B2778's two owed cells: **F1** = SO22 in `tests/Datasec.Suite.Server.Tests/SignInOnOpenCellTests.cs` (a malformed key reads no store; red-proofed by frozen mutant `mReadFirst`, which moves the store read above the shape check); **F2** = PD04 in `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs` (the phone entry answers 503 TryLater when the store cannot be read: rows `throws`, a real `SecretStoreException`, and `short31`; red-proofed by frozen mutant `mPhoneStoreFailed`, which deletes the phone's 503 arm).
- **Heavy, not beside:** one OXPd heavy slot. Opus (`claude-opus-5-5`, routing row C3). Gate G1 security tier.
- **Owned paths: 9** (4 A, 5 M), or 8 under Q-B7 (b).

## BLUF
1. Main has NOT moved: `892c977a0e3e9ec02adc693a6940a19e7d6019b8` by GET at 02:48:48, one parent 60fa4c8a, 0 open PRs. Its push run 47855983939 (7 of 7 checks success) reads, from its job logs: linux and windows `total: 5650`, `failed: 0`, skipped 4 / 21, GUARD 48 / 49; rules `RULES: clean (1157 files)`, `Ran 162 tests`, floor 162. Tree blobs 1157 (equals the rules count). The kit's hosted numbers are 5650 + new cases and rules 1161 (4 files added).
2. **The design note's "through the onboarding engine" cannot be built as written (D1, Q-B1).** `Oxpd1OnboardingCatalogue.cs:28` refuses a null agent (every engine run names exactly one agent), and the engine's rule O4 (`ON/README.md:70`) never writes a listed item. So the engine can neither rotate (overwrite the same button id) nor re-key a button the device already lists, and a button-only run would plan an agent write. The kit's default gives the enrolment its own narrow port over `Oxpd1Writer` (one listing, ONE register, one read-back) in the design's own new file, the engine untouched, the `OnboardAsync` shape kept.
3. **`Oxpd1WriteResult.Request` holds the key** (D2). It is the envelope as sent, and its summary (`Oxpd1Writer.cs:577-580`) says only a network credential's password is removed; a button register's envelope carries the format string. The kit forbids keeping, returning, printing or logging it, and names it as a G1 question.
4. **F2 needed a real store failure** (D3). The rig's `MemorySecretStore.Broken` throws `InvalidOperationException`, which the adapter does not catch (gate F5: a 500). So the kit wraps the phone rig's store, inside the owned F2 file, so that panel-key reads throw a real `SecretStoreException` (obtained as PK04 does). The 31-byte row the verdict recommended is the second row.
5. **A design gap found (D4, Q-B3):** after a rotation that ends `Unknown`, the record holds `[current, pending]`, and a re-run cannot add a third slot without risking a lockout. The default refuses a rotation over a held pending slot (exit 12). Settling it (a press with the pending key) is owed and is PKD-A's file: named under FOR TUESDAY.

## The disjointness print (MEASURED; `s476/d2780/disjoint2780.py`, output `s476/d2780/disjoint.txt`, 02:53:47)
```
-- run
tree blobs 1157 | open PRs 0 [] | sizes {'X339': 9, 'OPEN': 0, 'X332': 0}
X339 rows 9 | A 4 M 5 | A already in tree 0 [] | M missing from tree 0 []
overlap X339-OPEN 0 []
overlap X339-X332 0 []
F1 file tests/Datasec.Suite.Server.Tests/SignInOnOpenCellTests.cs | owned True | in tree True | in OPEN False | in X332 False
F2 file tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs | owned True | in tree True | in OPEN False | in X332 False
-- run --plant
overlap X339-OPEN 1 ['tests/Datasec.Suite.Server.Tests/SignInOnOpenCellTests.cs']   (the control FIRED)
-- run split
X339 rows 8 | A 4 M 4 ... overlap X339-OPEN 0 [] | overlap X339-X332 0 []
```
The OPEN set is the union of every open PR's files, read by `gh api -X GET` at run time (0 PRs, so it is empty; the plant shows the comparison is live). X332's set is empty by its kit (B2758B: no repository write; its S4 allows a `Datasec/OXPd2-X<n>` build pane that does not run azbridge, touch the M577 or deploy, and X339 does none of these).

## Read-list bytes (MEASURED; `s476/d2780/readbytes.py`: whole files by size, ranges by the bytes of the named lines at 892c977a)
- The kit itself: 21598.
- THE AUTHORITY, by range, 9811: the design note at 43-71 and 100-112 (5519), the verdict at 22-33 (1832), BACKLOG at 3056-3062 (2460).
- `<project>/CLAUDE.md`, whole: 12166.
- Code read whole, 46942:
  - `Oxpd1OnboardAgentVerb.cs` 16623;
  - `Oxpd1CredentialedOnboarding.cs` 12036;
  - `ON/README.md` 14581;
  - `SecretStorePanelKeyStore.cs` 3702.
- Code read by range, 43778:
  - `PanelSignIn.cs` 284-317;
  - `PanelPhoneSignIn.cs` 420-444;
  - `Oxpd1Writer.cs` 299-360, 452-500, 541-652 and 729-770;
  - `HostRig.cs` 356-423;
  - `SV/README.md` 662-706;
  - `SignInOnOpenCellTests.cs` 1-40 and 440-560;
  - `PanelPhoneSignInCellTests.cs` 1-60, 500-560 and 800-920;
  - `PanelKeyStoreCellTests.cs` 87-104.
- Test forms, whole, 26765: `Oxpd1OnboardAgentVerbTests.cs` 19953 and `OnboardingFakes.cs` 6812.
- The X316 kit at :129 and :145: 1551.

**TOTAL 162611 B (about 162.6 KB)**, under the 250 KB line. Every file above 20 KB is read by a named range. Step 1 tells the seat to read owned files by range (about 60 lines either side of each cited line, `SV/README.md` 655-710) and whole only below 20 KB.

## D-decisions (the drafter's, each open to Tuesday at the stamp)
- D1: the lane's own port (BLUF 2).
- D2: `Request` named as holding the key (BLUF 3).
- D3: F2 through a real `SecretStoreException` (BLUF 4).
- D4: rotation over a pending slot is refused (BLUF 5).
- D5: owned paths go beyond the design note's PKD-B row. Added:
  - the F1 file and the F2 file (the commission's);
  - `src/Datasec.Suite.Onboarding/README.md`, one new section, because the new class is in that module and its README documents every public and internal surface. Q-B7 (b) drops it.
- D6: `Oxpd1OnboardAgentVerb.cs` beyond "IsVerb and dispatch only": the class summary ("two operator verbs" becomes three), and `internal` on four private helpers (`ReadSetting`, `TryOptions`, `Refuse`, `Line`). No body changes (Q-B8).
- D7: `--addressing <2004|2005>` is added to the verb's arguments. The design note omitted it, and the OXPd 1.x client needs it, as the onboard verb's does.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
| Step | Inputs | Made by |
|---|---|---|
| 0 | kit, slots S1-S7, `<src>` | Tuesday at the stamp; `<src>` exists now |
| 1 | `<src>`, S2 sha, `<project>/.tools/dotnet` | BASE / stamp |
| 2 | `mutants_x339_frozen.json` (in `<src>`), clone and BASE build | Step 1 |
| 3 | the clone; predictions file | Step 1; written in Step 3 before the run |
| 4 | the clone at Step 3 | Step 3 |
| 5 | the scratch rows file (frozen 2 + 7 rows) | Step 2 copy; rows appended after Step 4 |
| 6-8 | the commit message (in `<src>`), hosted3.py | `<src>` |

No step needs a file that a later step makes.

## Q-questions for Tuesday (each with a default; the kit holds them)
- **STOP-class (they change who can sign in):**
  - Q-PKD-2: two-slot rotation; `Unknown` keeps both keys valid.
  - Q-B2: a rotation with no store record keeps the table's `PanelKeySha256` as current.
  - Q-B3: a rotation over a held pending slot is refused, exit 12.
  - None of the Qs changes what a store reader can obtain: the store holds hashes only.
- Q-PKD-1: unchanged here. Already ruled a by Tuesday s474 (Q-A1) and landed in PR 231.
- Q-PKD-3: `$DEVICE_SERIAL_NUM$` (a). Not STOP-class: either form proves only the device whose key it holds, and a wrong expansion fails closed.
- Q-B1 (a deviation from the design note, D1): the lane's own port.
- Q-B4: the record is written before the register and restored on `No`.
- Q-B5: the name rule is written out, and pinned by EK01's round trip through `SecretStorePanelKeyStore` and `ProvesDevice`.
- Q-B6: F2 covers the phone entry only.
- Q-B7: include the Onboarding README.
- Q-B8: helpers made internal.
- Q-B9: `--addressing` required; position defaults to 1; exits 11, 12, 13 and 16.
- Q-B10: push when green.

## UNMEASURED / never run
- Nothing was built, compiled or tested by the drafter (no lock, no heavy slot).
  - Both frozen mutants were checked by `mutants_c3.py --list` (rc 0) and their OLD texts counted once each in the tarball files. They were NOT compiled.
  - The kit tells the seat to compile them once, and that a compile error is a STOP question.
  - Their `red NONE` / `DIFFER` on BASE is PREDICTED, from the tool's own line (`mutants_c3.py:137`) and a real X335 line.
- The seven seat-authored mutants and the new cells' case count. So the hosted total is `5650 + new cases`, as in B2772A.
- Device behaviour, all from HP text only:
  - whether a register over a listed id overwrites on the M577 (BROWSER:738);
  - macro expansion inside the format string;
  - whether device pages show the string;
  - certificate checking on the first POST.
- Whether `$DEVICE_SERIAL_NUM$` expands to the table's serial byte for byte.
- CodeQL.

## Outside the fences (disclosure)
- **Writes:**
  - the kit;
  - its `.measured` sidecar;
  - this report;
  - scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s476/d2780/`. That holds `tree.json`/`tree.txt`, `main.tgz` and its extraction `src/` (the `Source_Documents` path was excluded; a search for `*.key`, `*.pem`, `*.pfx` and `certificates` in it found none), `logs/` (three job logs of run 47855983939), `kit-tools/`, `disjoint2780.py`, `disjoint.txt`, `make_frozen.py`, `readbytes.py`, `tools_sha256.txt` and `stamp_check.out`.
  - The kit's sidecar was edited once after `--init`: one line added for a claim that moved a line.
- **Reads, all read-only:**
  - `gh api -X GET` under OXPd_2's own `GH_CONFIG_DIR`: main, open and closed PRs, the tree, the tarball, check runs, three job logs, matching-refs.
  - In `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/`: `CLAUDE.md`, `BACKLOG.md` lines 3056-3062 (plus one grep for the 389-391 headings), `ls` of `1_Project_Definition/Briefs` and `.tools`, one line of X335's STATUS, `dotnet --version` and `heavy-slots`.
- **Not done:** no git command in the project repository, no `cd`, no Jira, no device, no Azure, no HTTP to any hosted or demo host, no mail, no board, no card.
- **Tool use:** `dotnet --version` was invoked once to read the toolchain pin (not a build). The B2753 rule's "each kit 6 to 10 KB" is exceeded: 21.6 KB, in line with the stamped OXPd forms B2772A (20.4 KB) and B2776 (18.3 KB), whose shape the commission orders copied.
