STARTABLE: YES - kit A (X333, CP2 = B2721F P2) YES; kit B (X334, OXE3 with 397) YES, but the stamp needs answers to Q-B1 and Q-B2; kit C (X335, items 398 and 399) YES once a heavy slot is free. Kit C is disjoint from kit A by program, so it was NOT folded into kit A.

# B2767 drafter report (read-only drafter for Tuesday s471; first `date` 22:04:02 AEDT, last 22:18:00 AEDT, Mon 2026-12-07)

## Per kit
| Kit | Seat | Lane | Items | Heavy or beside | Owned paths | Gate |
|---|---|---|---|---|---|---|
| A `2026-12-07_B2767A_SEAT-X333_oxpd2-cp2-scan-result-page.md` (12861 B) | X333 | CP2 = B2721F lane P2 (page C4, the scan result page) | part of 324, which stays open (note line 91) | HEAVY, 1 slot | 21 (4 A, 12 M, 5 P) | G1 |
| B `2026-12-07_B2767B_SEAT-X334_oxpd2-oxe3-authority-allow-list.md` (13021 B) | X334 | OXE3 | 379 and 397 | HEAVY, 1 slot | 7 (1 A, 5 M, 1 P) | G1 security |
| C `2026-12-07_B2767C_SEAT-X335_oxpd2-pr226-followups-stray-text-names.md` (9408 B) | X335 | PR 226 follow-ups | 398, 399; 400 NOT built (Q-C3) | HEAVY (it builds); waits for a free slot | 4 (4 M) | G2 (G1 if Q-C3 is answered b) |

**Disjointness print** (`python3 -I s471/d2767/disjoint2767.py s471/d2767/tree.txt s471/d2767`, over the GitHub tree of 3db58c93, 1404 entries, not truncated):
```
sizes {'X333': 21, 'X334': 7, 'X335': 4, 'X332': 0}
X333 rows 21 | A 4 M 12 P 5 | A already in tree 0 [] | M/P missing from tree 0 []
X334 rows 7 | A 1 M 5 P 1 | A already in tree 0 [] | M/P missing from tree 0 []
X335 rows 4 | A 0 M 4 P 0 | A already in tree 0 [] | M/P missing from tree 0 []
overlap X333-X334 0 []
overlap X333-X335 0 []
overlap X333-X332 0 []
overlap X334-X335 0 []
overlap X334-X332 0 []
overlap X335-X332 0 []
owed 399 Where files vs X333: ['tests/Datasec.Suite.Panel.Common.Tests/CommonPageTests.cs'] | vs X335: 2
CONTROL self-overlap X333 equals size True
CONTROL a tree path outside every set exists True
CONTROL a known path is in the tree True
```
- Firing controls: `--plant` prints `overlap X333-X334 1 ['src/Datasec.Suite.Identity.Entra/EntraOptions.cs']`. `--c-rename` prints `overlap X333-X335 1 ['tests/Datasec.Suite.Panel.Common.Tests/CommonPageTests.cs']`.
- X332 is the empty set. Kit B2758B says "no commit, no push" and lists "every repository ref" as not its own (`grep -c -F` printed 1 each).

## BLUF
- **Main has not moved.** It is `3db58c9373fb271efa0d5e91b60f7a2de907354d`, read by GET at 22:04:25 and again at 22:18:00. Open PRs: 0. PRs 226 (`3db58c93`) and 225 (`bd13ab89`) are merged.
- **Push run 47803146391** (ci, success). The job logs, fetched with `--allow-escape-sequences`, read:
  - linux: `total: 5552` twice, `skipped: 4`, `GUARD: clean (48 files)` and `(46 files; edition oxpd1)`;
  - windows: `total: 5552`, `skipped: 21`, guards 49 and 47;
  - rules: `RULES: clean (1148 files)`, `Ran 162 tests` and `UNIT-TEST FLOOR: ran 162, floor 162`.
  - All 8 check runs on main read success.
  Each kit's hosted3 line uses these numbers.
- **Why kit A is P2 (DERIVED from the note's own words, B2721F):**
  - line 85: P2 can start "after P1", and P1 = CP1 has landed;
  - line 86: P3 comes "after P2, and after queue lane OX1";
  - line 80: "run them one at a time".
  OX1 has landed, but P3 still waits for P2.
- **Kit C was not folded.** 399's Where line names `CommonPageTests.cs`, which kit A owns. At kit C's default (Q-C2: correct the summaries, keep the names, as PR 226 did for P17) kit C never touches that file. 400 is not built at its default. So the overlap is 0. The rename alternative fires the overlap, and kit C says that under it the rename waits for X333 to land.
- **Kit B and X332:** the allow-list must hold `login.microsoftonline.com`. X331's READY line reads `signin 302 to login.microsoftonline.com` (`grep -c -F` printed 1). The verification address `https://login.microsoft.com/device` (X326 STATUS, 4 lines) is not an authority, and kit B leaves the verification check and `QrHosts` unchanged (Q-B3). Kit B changes main only, and the deployed server stays at afe5ebfa (C-347, RELAYED).
- `stamp_check.py` exits 0 on all three kits: A 21/21, B 18/18, C 11/11 claims measured. Each kit has 7 Stamp slots, and its last line is `READ-WHOLE-BY-TUESDAY: ____`.

## Facts re-measured (instrument; scratch `s471/d2767/`)
- **379 re-measured** (`measure2.txt`, awk NR== over the tarball of 3db58c93, with the key filter matching 0):
  - the bound check is now `DeviceCodeSignIn.cs:433` (`if (held > bound)`), with the throw at `:435`;
  - DC19 is at `DeviceCodeTests.cs:405`, its overbound bytes at `:413`, and its rig is `maxAnswerBytes: 1024` (`:408`).
  - The sweep's `:435` was the throw line; the check is 2 lines above it.
- **397:**
  - `EntraOptions.cs:29-37` is unchanged since bd13ab89; the presets are at `:91-96`.
  - `DeviceCodeOptions.cs:26` builds an `EntraOptions`.
  - `LibraryWiring.cs:140` reads `Suite:Entra:Authority`, and its catch names the key.
  - 11 test files hold `login.example.test` (control: `example.test` is in 79).
- **Kit A's pointers:** `PanelRoutes.cs:368`/`:424`/`:356`/`:692`; `SharePointRoutes.cs:438`; `TeamsRoutes.cs:260`; `ScanRoutes.cs:53`/`:117`/`:122`; `UploadResultPage.cs:26`; `ServerHost.cs:202`/`:235`/`:240`; `CommonRoutes.cs:55`; `CommonPageTests.cs:103` (P05). Each awk/grep printed 1 (`measure1.txt`).
- **Pinners:** the 303 locations are pinned at `PanelCellTests.cs:350`, `PanelDeviceCellTests.cs:243`, `PanelSharePointScanCellTests.cs:148`, `:437` and `PanelTeamsScanCellTests.cs:88` (grep -n of `Location`).
- **Free labels** (grep over every test `.cs`): `CR01`, `E24`, `DC21` and `EA01` each printed 0 files. Controls: `SV05` and `TV05` printed 1. `RS01` is taken (1), so it was not used.
- **Seats and branches:**
  - X333, X334 and X335 appear 0 times in the Tuesday briefs and the project Briefs (control: X331 appears 2 times);
  - `matching-refs/heads/b2767`, `b2767a` and `b2767b` are each 0 (control `b27`: 18);
  - the lane folders are absent (control `b2754a-x329` exists).
- **Machine:**
  - heavy-slots is `2\n` (od -c);
  - no `wave1-heavy.lock.d*` (0);
  - no OXPd pane is live (`grep -c` printed 0; control `tuesday` printed 1); load average 2.28;
  - `.tools/dotnet/dotnet --version` printed `10.0.404`.
- **Model:** `claude-opus-5-5` (`models_latest.json:17`). Routing rows: C2 at `model-routing.md:92` (A, C) and C3 at `:93` (B, a security design surface). G1 is at `:108` and G2 at `:109`.

## D-decisions (the drafter's)
- **D1. Kit A's design** follows B2721F lines 59-64 and 85. Its defaults:
  - the paths are `/panel/<app>/scan-result`;
  - one outcome per session, keyed by the session's own id, dropped at Done, at the next start and at `EndSession`;
  - the printer's answer is unchanged;
  - two new causes (Refused, StoredFollowUpFailed) and NotSent;
  - the TooManyEntries throw becomes rows plus a count, so P05 changes by design and the kit names it.
  P2's Done is a POST with the key, so that a link never changes a job (324's first duty).
- **D2. Kit B's seam:** a `.test` last label is accepted. The other way, changing 11 test files to a real host, breaks `EntraFakes.cs:12` ("Every host is under example.test"), and under it PanelFakes.cs would overlap X333.
- **D3. Kit C's proof of the gap** is two product mutants that must SURVIVE on BASE's tests and be killed on the new ones. I dropped a third mutant whose expected red set I could not measure (MEASURED LITERALS rule 1).
- **D4. Tools** are under `s471/d2767/kit{A,B,C}-tools/`:
  - `clone.py`, `heavy.py`, `hosted3.py` and `mutants_c3.py` are byte copies of `s466/d2754/kitA-tools` (sha256 6dc83945, df9add82, 969fe376 and 08e43be7, equal to X329's S6);
  - `words.py` is WIDENED (sha256 1863886b): the B1813 copy matched only B1xxx, C-1..C-99 and X1..X99, so `B2767`, `C-346` and `X333` counted 0. `--control` prints `CONTROL FIRED: 13 of 13` with the harmless line at 0. A planted line of B2767, C-346, X333 and s471 printed 4 hits, and `X509` printed 0;
  - commit messages and owned lists are per kit, and all three messages read `WORDS: clean (1 files)`.
  All hashes are in `tools_sha256.txt`.

## Q-questions for Tuesday (defaults in each kit)
- **Q-B1 (STOP-class): the authority set.** Default: the two presets, `login.microsoftonline.com` and `.us`. No Microsoft page was read for this kit.
- **Q-B2 (STOP-class): the `.test` seam.** Default: yes. A G1 security gate may question it. Its reach needs control of the server's DNS and trust store.
- Q-B3: the verification check and `QrHosts` are unchanged.
- Q-A2: Done is a POST with the key.
- Q-C3: 400 is not built. The alternative changes `StatePage.cs`, and the gate becomes G1.
- **Order: A and B take the two heavy slots now, and C takes the first slot that frees.** `heavy.py` waits only 30 minutes, so C must not be launched while both slots are held.
- **Sizes:** A and B are about 13 KB, above the 6-10 KB of the 12-06 lesson; X329's stamped kit was 13.8 KB. I can trim if wanted.

## UNMEASURED
- Nothing was compiled, built or tested (no lock held), and no frozen text exists. Each kit carries the compile-once rule for mutant texts.
- The byte length of `DeviceCodeAnswers.Start(interval: 1)`: it must be under 1025, and the seat prints it.
- Whether `SignInRig`'s `extra` argument can override the authority (last key wins), which decides kit B's P row.
- The hosted totals after each change (the seat derives them).
- Whether the printer's browser draws the waiting page.
- X332's hour (S7 of its kit is unstamped).
- Cards made after 22:18.

## Outside the fences (disclosure)
- I wrote only the three kits, their `.measured` sidecars (by `stamp_check.py --init`, then filled), this report, and files under `fleet/state/s471/d2767/`. Kit A was written with the Write tool; kit B, kit C, this report and the scratch files were written by quoted heredocs or python3.
- No `cd` ran (one call was refused by the hook before it ran, and nothing in it executed).
- No git verb ran in any project repo. Reads went through `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`: commits, pulls, tarball, tree, runs, jobs and logs. One `git ls-remote` to the origin failed "Repository not found" (no key in this shell) and was not retried.
- I made no write in `!CODING`, no Jira call, no HTTP to any host, and no az, ssh or docker call. I ran `decision_queue.sh` in no form, read no `3_Access_Keys`/`4_Credentials` file, and used no Artifact, Docs or mail tool.
- One tool run in `!CODING`: `.tools/dotnet/dotnet --version` (the kit's toolchain pin).
