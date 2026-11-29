STARTABLE: YES (after Tuesday's stamp of S1 to S8 and the READ-WHOLE line; Q1 and Q2 are STOP-CLASS and must be answered "a" in words)

# B2237 DRAFTER REPORT | seat X121, lane L8 slice 1, the card path (commission B2236-B2237, section C)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2237_SEAT-X121_oxpd2-l8-card-path-slice1.md` (116873 bytes, under the commission's ~120 KB). Sidecar: the same path plus `.measured` (191 claims, 191 measured; `stamp_check.py <kit>` rc 0, printed `stamp_check: 191 claims, 191 measured, 0 not measured`). Tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2237/seat-tools/` (14 files). Drafter's first `date`: Sun 29 Nov 2026 15:16:01 AEDT; last before this report 15:46:46 AEDT.

## BLUF
- **The slice:** a NEW folder `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/` with `Oxpd1CheckedAccessoriesEndpoint`, which takes HP's OXPd 1.x accessories callbacks (`HidReportEvent`, `OwnedAccessoryEvent`) ONLY behind the landed per-device callback credential of PR 76 (`Oxpd1CallbackCredentials.TryVerify`), reads each against HP's committed `accessories.xsd`, and hands the typed event, carrying the CREDENTIAL's device key, to that device's handler; 202 with an empty body. There is NO unchecked public form (the commission's "checked endpoint, never the bare one" rule, built in by construction and proved by checks 4 and 9). Five files added, none changed; no project, lock or package file; the cards library is not referenced (decode is slice 2).
- **Cells:** C01 to C12, 50 cases (6 Facts, 6 Theories, 44 rows) against a fake card reader (`FakeCardReader.cs`) and the landed `CallbackFakes.cs` helpers. **Mutants:** 11 frozen rows (`mutants_c8.json`). **PREDICTED:** agent test exe `Total: 145` (BASE 95), whole solution 3023 (2973 + 50), RULES 837 (832 + 5), guards 28/29 unchanged (30/31 after X113 lands, measured on the new main).
- **The X113 question:** this slice does NOT depend on X113's route (X113 touches only Server, maps only the bare AGENT endpoint, maps no accessories route). The card path END TO END does: a later L3b slice must map this endpoint and swap X113's bare agent route to `Oxpd1CheckedAgentEndpoint` (FOR RECORDS).
- **The Graph coupling:** none. The agent host references no project; check 12 counts Graph names 0 in the added lines. X117 landing changes nothing for this lane.
- **K3:** RELAYED from plan r2 line 51 ("Reader: K3 ruled a "Yes, by 7 Dec" (17:39)."), not re-asked; no device or reader run in this slice.

## Facts re-measured (instrument, clock)
| Fact | Instrument | Result |
|---|---|---|
| main | `gh api -X GET repos/datasecau/OXPd_2/commits/main` 15:16:42 | `3e53a9da150e254cf6e326c6f082f2737ddbfc64`, tree `1eafbb7d...`, parent `1707f14f...`, PR 76 |
| open PRs, b2237 refs, private, push | `gh api -X GET` | 0, 0, true, true |
| main's push run | `hosted3.py 3e53a9da... --total 2973 --rules 832 ... --guard-linux 28 --guard-windows 29` 15:20:45 | `HOSTED ...: PASS`; control `--total 2974` -> `FAIL 4` rc 1 |
| BASE tree | tarball into scratch, `git rev-parse HEAD^{tree}` of a scratch repo | `1eafbb7d...` equal; 832 files |
| X113 branch | `gh api -X GET compare/main...fe70baec` | ahead 1, behind 2, 10 files, all `src/Datasec.Suite.Server/**` or its tests |
| agent host folders | `checks_c8.py` check 3 over BASE | 15 files, 4 build files |
| BASE agent tests | indented attribute counts (check 7), `MemberData` grep 0; X114 STATUS line 65 (RELAYED) | Fact 11, Theory 11, InlineData 84 -> 95 cases; X114 pin `Total: 95` |
| toolchain | `dotnet --version`, `gitleaks version` 15:21:29 | 10.0.404, 8.30.1 |
| machine | `uptime`, `df -g`, `tmux list-panes -a`, `ls` 15:21:29 | load 23.84 13.29 11.28; 823 GiB free; panes `tuesday`, `Datasec/OXPd2-X117` (+4 unnamed); no lock.d folder; `heavy-slots` = `2\n` (sha256 53c234e5...); `<lane>` absent |
| tools | `cmp` vs `fleet/state/s339/d2231/seat-tools/` | clone.py, hosted3.py, run_step.py, words.py, mutants_c3.py: 5 of 5 equal |
| runner | `shasum -a 256` | `heavy.py` = v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28` (the commission's sha) |
| checks | `checks_c8.py` over BASE index / simulated staged tree | `CHECKS: 4 of 12 PASS` (12 controls FIRED) / `CHECKS: 12 of 12 PASS` |
| mutants | `mutants_c3.py --list`; a bad row; apply+undo x11 | `LIST: 11 mutants, 1 suites, 12 cells` rc 0; `LIST REFUSED: rows mBad` rc 1; 11 applied, 11 `equal True` |
| words | `words.py --control`; over added.txt + commit message | `CONTROL FIRED: 13 of 13`; `WORDS: clean (2 files)` |
| repo rules, unit tests | `build/repo_rules.py` (no `--source-documents`), `unittest discover` over the simulated tree | `RULES: clean (837 files)` with the R5 NOT RUN note; `Ran 117 tests` OK |
| secrets | `gitleaks dir` over 9 neutral files; planted token control | rc 0 `no leaks found`; control rc 1 (moved to scratch `_quarantine/leakctl`) |
| schema proxy | `xmllint --schema accessories.xsd` over 28 fake bodies (libxml2 2.9.13) | 6 valid bodies rc 0; 21 of 22 invalid rc 3; `data-not-base64` validates under libxml2 (named in the kit, O2) |
| name scan of the kit | underscore-aware ban-list regex, control `_by_<name>_` | 0 each, every control 1; card ids 0 |

## D-decisions (Tuesday's defaults, each a Question)
D1 one checked endpoint, no unchecked form, reusing the one landed credential (Q1). D2 the card path uses the checked endpoints only (the later pre-prompt answer through `Oxpd1CheckedAgentEndpoint`). D3 the device is the credential's, never the body's or the address. D4 202, empty body (Q2). D5 values a little stricter than the schema (Q10). D6 the binding's misspelled `IAccessoriesServic/HidReportEvent` action accepted beside the port type's (Q4). D7 an event with no report taken; empty data refused (Q5). D8 new files only; no CodeQL locally.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS)** the slice's shape. Default a: one checked accessories endpoint, no unchecked form, behind the device's one credential, typed events to a per-device handler, no decode, no cards reference.
- **Q2 (STOP-CLASS)** the answer to a taken event. Default a: 202 with an empty body (UNMEASURED how a device treats it).
- Q3 one credential per device serves both the agent and the accessory records. Default yes.
- Q4 the binding's misspelled action. Default accepted.
- Q5 an event with no report. Default taken.
- Q6 gate/level/windows. Default one G1 gate (model-routing.md:108), Opus, READY Step 0 + 240, push by + 210, pane `Datasec/OXPd2-X121`.
- Q7 names. Default `.tools/b2237-x121`, `b2237/x121-l8-card-path`, `2026-11-29_B2237_X121_*` (the commission's).
- Q8 runner. Default v3 `df9add82...`, `heavy-slots` = 2 (the kit's HEAVY pointers are v3's).
- Q9 BASE and launch. Default BASE = S2; beside X117 and gate B2233 (disjoint); never beside an L1 or AZ-1X round (plan r2 line 87).
- Q10 value strictness. Default digits only, the timestamp not parsed.

## Chain inputs (each step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S2/S3/S4/S8, `heavy-slots` | Tuesday's stamp; present |
| 1 | `<src>` 14 files, `<repo>` local values, origin, BASE push run | scratch (exists), repo, GitHub |
| 2 | BASE files; 02, 03, C1, C2, A7 | Step 1 clone; project folders |
| 3 | A4, A5, then A1, A2 | kit + `<lane>/gate/proto` |
| 4 | pinned tree, A3, `mutants_c3.py`, `mutants_c8.json` | Step 3, Step 1 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree, `checks_c8.py`, `words.py`, `commit-message.txt` | Step 5, Step 1 |
| 7 | commit, `origin/main`, `run_step.py`, `hosted3.py` | Step 7a, the fetch, Step 1 |

## STOP-severity checks: what ran on a prototype, what is NEVER RUN
- RAN on the simulated staged tree (prototype): `checks_c8.py` 12 of 12 (controls fired over BASE); `words.py`; `repo_rules.py`; `build/tests`; `gitleaks`; mutants `--list`, `apply`/`undo`. The kit marks each MEASURED with its file.
- NEVER RUN (marked so in the kit; a failure traceable to the kit's wording is `STOPPED: NEEDS TUESDAY`): any compile of the prototype, every cell, every mutant run and its expected reds, .NET's `XmlSchemaSet` result in C01, the hosted run of a head.

## UNMEASURED (named in the kit)
How an OXPd 1.x device frames either callback, presents its network credentials (first call or after a 401), which action text it sends, and how it treats 202/400/401/500. Whether `Convert.FromBase64String` takes a line feed inside the data (O2). The .NET behaviours the cells lean on (`NumberStyles.None` digit parsing, `XmlSchemaSet` over the committed schema) are DERIVED, not run. Whether the build raises an xUnit analyzer warning on any line of the prototype (read for xUnit2013, xUnit1051, CA2208; not compiled).

## Ports
None assigned and none used: the kit's port block is "none"; no cell opens a socket. No `lsof` port scan was needed.

## Outside-the-fences disclosure
- Writes: ONLY the kit, its `.measured` sidecar and this report under `tuesday/briefs/`, and scratch under `fleet/state/s340/d2237/` (a tarball of main, its extraction, a scratch git repository `sim` and its local clone `work` where the prototype was placed and staged, tools, generated outputs, two moved files under its `_quarantine/`: the gitleaks control and the first unpatched sidecar draft). The scratch repositories are the drafter's own (an identity was passed with `-c` only for the scratch `sim` commit, never in a project repository).
- Reads: the project's `CLAUDE.md`, `CLARIFICATIONS.md` (hash and greps), Design 02/03 (by line), Analysis C1, C2, A7 (by line); seat X114's STATUS in the project's `Briefs/` (three greps for its totals); kits B2231, B2226, B2225, gate B2233's FOR-RECORDS and re-commission, the B2232 proposal, the plan r2, `model-routing.md`, `models_latest.json`. Not read: `4_Credentials/` contents (only `GH_CONFIG_DIR` used by `gh`), `Source_Documents/`, `3_Access_Keys/`, any key folder, the NAS library, any card store, Jira.
- GitHub: `gh api -X GET` only (commits, pulls, matching-refs, repo, compare, contents, tarball, and `hosted3.py`'s run and log reads).
- No dotnet job, no lock, no heavy slot, no az, no device, no tenant, no mail, no push, nothing written in the OXPd project folder.
- Two commands were REFUSED by Tuesday's hooks before running (a `git -C $D/sim init` whose variable path the hook could not resolve, and a `cp` through `..`); each was re-issued with an absolute path; nothing was written by the refused forms.
