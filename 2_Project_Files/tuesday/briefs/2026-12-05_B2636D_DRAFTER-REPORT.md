STARTABLE: YES — lane D (OXV) kit for seat X269 is drafted at OXPd main 06cfc211, every line frozen, stamp_check rc 0; QUEUED for the first heavy slot lanes X266/X267 free

# B2636D drafter report (lane D = OXV, seat X269; read-only drafter, Opus)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2636D_SEAT-X269_oxpd2-signin-setting-line-and-scan-no-value-check.md` (72473 bytes, `wc -c`). Sidecar beside it: `.measured`, 152 claims, 152 measured, `stamp_check.py <kit>` rc 0. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s411/d2636d/`.
Seat reading total: about 213 KB (kit 72, edits program 25, expected diff 20, project `CLAUDE.md` 12, kit X216's named sections about 25, BACKLOG items 289/313/321 about 8, the source pages of READ WHOLE item 6: 51 KB by `wc -c` over the exact line ranges).

## 1. Differences from sweep B2630 (my read at source wins)
1. **Main moved** from the sweep's `bc60ff07` to `06cfc211` (PR 188, lane X268): it touched only `.github/workflows/ci.yml` and two `build/tests` files (RELAYED from X267's S2; my tree of 06cfc211 equals B2630's `tree.txt` by `cmp`, 1125 files). None of this lane's paths. The unit count and floor are now 161 (MEASURED from run 47457399500's rules log).
2. **313: the sweep's ticket sentence omits the log line; BACKLOG item 313's "Why deferred" owes it** ("one log line at the catch naming the setting's key and never its value"). I put the line in the kit (Q-D1, STOP-class, default include), because no other lane owns `SignInRoutes.cs`.
3. **313's README half is not OXV's file.** It sits in `src/Datasec.Suite.Server/README.md`, now lane B's (X267). Worse: lane B's frozen README edit rewrites the Limits sentence to "The host's own code writes no log line but the agent route's frame recorder's". With this lane's line, that sentence is untrue again once both land. Owed text named in FOR RECORDS (Q-D6). This is a **new owed item for the records pass**.
4. **289: "make W11 robust under load or record its form": read at source, W11 is already one row per shape** (PR 139, merged 2026-12-03 01:19 AEDT). Its rig's certificate and build steps already sit in CELL-WATCH phases. **Census:** `w11census.py` over the project's STATUS files modified after that merge read 68 of 325 files and found 0 red W11 lines. Those files hold 30 load lines with load1 ≥ 25, and 235 `total:` lines in 49 files. Control: the same pattern over all 325 files found 6. Decision: **no code change** (Q-D3, STOP-class). The seat records W11's rows and load in every whole run. Also, changing `CompositionRig.cs` would STOP X266 and X267, because both name it in their rebase STOP lists.
5. Pointers as the sweep gave them, all MEASURED equal:
   - `SignInRoutes.cs:115` (the catch);
   - `SignInCellTests.cs:421` (S13);
   - `PanelScanStartDeviceTests.cs:163`-`:166` (the predicate; the helper spans `:159`-`:167`);
   - `CompositionCellTests.cs:202` (W11; BACKLOG says `:201` at an older main).
6. **Item 313's last clause** says the catch also takes a present but malformed setting, which the README words as a missing one. The class and method summaries in `SignInRoutes.cs` are now corrected, and the new cell S26 pins that case. The README part is per item 3 above.
7. A side note, not my lane: my OXK rule counts 32 files, against the sweep's 34. My rule is the Panel root `*.cs` and `README.md`, plus `States/**` and `Panel.Tests/**`. I did not reconcile the 2 files; lane E's drafter owns that count.

## 2. BLUF
- 3 files changed, 2 owned files HELD unchanged, 13 frozen edits, 219 added and 13 removed lines.
- **313, server part:**
  - One Warning line under category `Datasec.Suite.Server.Oxpd1.SignIn`. It names the innermost `SuiteHostException`'s key only when that key is one of the six sign-in keys; otherwise it writes `another setting`. It never writes a value.
  - The class and method summaries are corrected.
  - S13 is renamed and now reads the line.
  - New S26 (2 rows): a present setting outside its rule.
  - New S27 (6 rows): a planted flow through `CompositionRig.Also`. Any other exception gives the host's 500; the refusal, plain or wrapped, gives the prompt page; `full` gives 503.
- **321:** a `Forbidden` list that includes the Basic base64 of `admin:`+value. New N29 (4 rows) plants a leaking line and must turn the check red, after a clean control line.
- **289:** recorded, not changed.
- **Predicted:** Server.Tests +12, hosted 4985 -> 4997, rules 1125, unit/floor 161.
- **Mutants:** 5 rows (4 product, 1 test-file in a second suite). `--list` MEASURED `LIST: 5 mutants, 2 suites, 400 cells`.
- G1, Opus C3.

## 3. Facts re-measured (instrument; control)
- Main `06cfc211b38c8382502b0045efb6e6af872fcd1d` (GET `commits/main` 13:34:56). Open PRs 0. 7 check-runs success (13:45:47). Push run 47457399500 job logs:
  - linux and windows: total 4985, skipped 4/21, failed 0, guards 48/49 (46/47);
  - rules: Ran 161, floor 161, RULES clean 1125.
- Seat id X269: 1 file, the commission (`grep -l -i`). Control: X267 has 54 lines.
- `heads/b2636d` 0 and `heads/b2636` 0; control `heads/b26` 14.
- Briefs listing: `x269|b2636d` 0; control `x26` 23.
- `.tools`: `x269|b2636` 0; control `x26` 9.
- `heavy-slots` reads `2\n`. No lock directory exists. load1 8.35 at 13:41.
- dotnet 10.0.404 and gitleaks 8.30.1, by the drive-local paths.
- **Tools:** five tools are copied `cp -n` from X267's seat-tools, and `heavy.py` from s388. All sha256 are equal to X267's THE TOOLS list.
- **Edits program:**
  - `proto` gives 13 × `OLD-count 1` and `GROUP all: 13 edits in 3 files, 0 new files`.
  - The refusal control on an applied copy gives `EDIT E01 ... OLD-count 0` and rc 1.
  - `rawcheck` TOTAL 0. Control: opener 2, verbatim-close 0.
- **Cell counts** (`labels.py`, `grep -c -E` indented):
  - BASE: 197 labels, 110 Fact, 87 Theory, 397 InlineData;
  - AFTER: 200 labels, 110 Fact, 90 Theory, 409 InlineData;
  - column-1 count 0 both.
- **Added-line checks** (`addedchecks.py`, controls fired):
  - forbidden calls 0, ids 0, b+4 digits 0, oxpd2 0, non-ASCII/tabs/CR 0;
  - name scan underscore-aware 0 (each control 1);
  - `words.py` `WORDS: clean (1 files)`, control `CONTROL FIRED: 13 of 13`;
  - gitleaks: `no leaks found`, control `leaks found: 2`.
- **Disjointness** (`disjoint2636d.py`): `pairs 15 overlapping 0`. Compared against X266's 11 paths (2 new), X267's 4, OXK 32, OXP 17 and the records files. Every control prints True.
- **Ruling:** token custody read by `decision_queue.sh show` only: ruled `c`, "Keep the design as written". 299 is not touched; the font is not touched; 212 is not this lane's.

## 4. D-decisions (all Tuesday's defaults)
- **D1:** the line exists.
- **D2:** a closed six-key list; anything else is written as `another setting`.
- **D3:** W11 is recorded, not changed.
- **D4:** S27 goes through `CompositionRig.Also`; S26 goes through `SignInRig` `extra`, where the last argument wins (GENERAL KNOWLEDGE, with a control in the cell).
- **D5:** the encoded admin form is the Basic base64; N29 expects `Xunit.Sdk.XunitException`.
- **D6:** README not in this lane.

## 5. Q-questions for Tuesday (each with its default)
- **Q-D1 STOP-class:** include the one Warning line at the catch. Default **yes**.
- **Q-D2 STOP-class:** the line names a key only from the six sign-in keys, else `another setting`. Default **closed list**.
- **Q-D3 STOP-class:** 289 = no code change; the seat records W11's rows and load. Default **record**. Alternative: cache the certificates, which would STOP X266 and X267 through `CompositionRig.cs`.
- **Q-D4 STOP-class:** S27 through the composition host with a planted flow, not a direct `DefaultHttpContext` call. Default **host**.
- **Q-D5:** the encoded form, N29 with 4 rows, and the test-file mutant in a second suite. Default **yes**.
- **Q-D6:** README text owed to a later change of lane B's file. Default **FOR RECORDS, not this lane**.
- **Q-D7:** one G1 gate.
- **Q-D8:** Opus, round 1 of 2.
- **Q-D9:** names as the kit gives them; READY at Step 0+180; queued behind X266/X267.

## 6. Chain inputs (every input is made by an earlier step or exists at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S8 | Tuesday's stamp |
| 1 | seat-tools, heavy.py, origin, S2 numbers | drafter scratch; S8; GitHub; stamp |
| 2 | files at BASE, edits program, expected diff, BACKLOG items | Step 1 clone; `<src>`; project folder |
| 3 | built BASE, edits, mutants json, empty keep-compile | Steps 1-2 |
| 4 | applied, compiled tree | Step 3 |
| 5 | green tree, new empty keep | Step 4 |
| 6 | tree after mutants, expected diff | Steps 5, 1 |
| 7 | staged tree, words.py, message file | Steps 6, 1 |
| 8 | commit, origin/main, hosted3.py, S2 numbers | Steps 7, 1, stamp |

## 7. UNMEASURED / NEVER RUN
- **Nothing compiled.** Each of these carries a compile risk the seat's compile-first step catches as a STOP question:
  - `Xunit.Sdk.XunitException` (xunit.v3 4.0.3) resolving;
  - the lambda that throws as `Func<EntraSignIn>`;
  - `ReferenceEquals` inside the static class (mutant `mTopOnly`);
  - no analyzer warning on `catch (Exception)` (it mirrors `AgentFrameRecorder.cs:53`).
- **GENERAL KNOWLEDGE, each pinned by an in-cell control:**
  - the last DI registration wins (S27's `starts == 1`);
  - the last command-line argument for a key wins (S26's `IConfiguration[key]` control).
- Whether Microsoft's container wraps a factory exception is UNMEASURED; S27's `wrappedmissing` row covers either way.
- The heavy-time estimate (about 90 min) is DERIVED. The mutant run's MATCH is NEVER RUN. Step 7 checks are NEVER RUN on a staged tree.
- Every hosted and local total is PREDICTED.
- **Not reconciled:** the 2-file OXK count difference in §1 item 7.

## 8. Outside the fences: disclosure
- **Writes:** only the kit, its sidecar, this report and the scratch folder `fleet/state/s411/d2636d/`. Nothing went to `/tmp`; no `cd`.
- **GitHub:** `gh api -X GET` only, under OXPd's own `GH_CONFIG_DIR`. The job logs needed `--allow-escape-sequences`; the colour was stripped. No token was printed.
- **Queue:** `decision_queue.sh show` of one card only; never `list`.
- **Not run:** no build, test, az, docker, ssh, Jira or HTTP to a hosted host. No read of lanes E or F's kits, reports or scratch, nor of `Source_Documents`, `.env` or any key folder.
- **Reads of other drafters' and lanes' material:**
  - X267's kit, tools and sidecar filler: read as FORM only;
  - X266's kit: only its owned-paths and rebase lines.
- **The gitleaks control file** in scratch `leakctl/planted.txt` holds two randomly generated synthetic token-shaped strings (not real credentials) so that the control fires.

LAST READ: Sat  5 Dec 2026 13:53:52 AEDT
