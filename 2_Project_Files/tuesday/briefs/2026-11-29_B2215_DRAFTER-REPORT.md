STARTABLE: YES (after Tuesday's stamp: S4 must answer Q1 "a" in words, which moves the slice out of the commission's named folder into the admin API project, and Q2 "a" in words; S2 must name `main` with the six AdminApi files of FACTS 3 unchanged). If Tuesday answers Q1 "b" or "c", the kit is NOT startable and needs a re-draft.

# B2215 DRAFTER REPORT: seat X109, Universal Print slice 1 (the registration call against a fake service)

Commission: `tuesday/briefs/2026-11-29_B2211-B2219_OXPD-WAVE3-KITS_COMMISSION.md`, section 5. Drafter: read-only, Opus, for Tuesday s338. First `date`: Sun 29 Nov 2026 09:22:48 AEDT. Report written after 09:51:33 AEDT (by `date`). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2215/` (below `<d>`).

Outputs:
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2215_SEAT-X109_oxpd2-up-registration-call-slice1.md` (275 lines, sha256 `7ee5cb8f1b659cd4fe7ba8bb992d8d196ba6c4b288c06d099a76b5644c575a6b` at 09:51:33).
- Sidecar: `...SEAT-X109_oxpd2-up-registration-call-slice1.md.measured`. It holds 227 claims, all measured, and `stamp_check.py <kit>` exits 0.
- Seat tools: `<d>/seat-tools/`, 15 files, with their sha256 in the kit's THE TOOLS. They are:
  - six programs (five byte-equal to kit B2200's, plus the counting runner B2172, `89223aca...`);
  - `checks_up.py` (new, 12 checks);
  - `commit-message.txt`;
  - `proto/`, the prototype of the seven new files. No compiler has read it.

## BLUF
1. **The commission's two conditions cannot both hold inside `src/Datasec.Suite.UniversalPrint/`, so the kit places the slice in `src/Datasec.Suite.AdminApi/UniversalPrint/` and makes that Q1 (STOP-CLASS).** I measured three reasons at BASE `e078e6f6`:
   - **The landed cell blocks it.** Cell `SurfaceTests.L03_TheLibraryReferencesNoNetworkIdentityOrLoggingAssemblyAndNoPackage` (`tests/Datasec.Suite.UniversalPrint.Tests/Registration/SurfaceTests.cs:232`, ban list `:234`) asserts that the Universal Print assembly references no `System.Net*` assembly. Every Graph-layer call names `HttpMethod` (`GraphRequest.cs:12`), so a registration client in that assembly turns L03 red.
   - **Eight other lock files would move.** The Universal Print project is referenced by Jobs and Lab, and its entry sits in nine lock files: its own, plus Jobs, Jobs.Transport, Jobs.Tests, Lab, Lab.Tests, Server, Server.Tests and UP.Tests. A Graph reference there rewrites eight lock files that belong to other projects. The precedent is pull request 17, which rewrote Jobs' two lock files.
   - **The admin API project carries none of this.** Only its own test project references it, and it holds only L0's marker and one cell. It is also where the design puts the registration entry point (02:551, 03:288 WP1.11, 03:239 E4.1) and where B2156:111 puts this lane's minimal admin code.
2. **Slice 1 = SUBMIT and POLL, nothing else (Q2).**
   - `PrintRegistrationClient.SubmitAsync` sends one `POST api/v1.0/register` with A3:143's body.
   - `PollAsync` sends one `GET ...?registration_id=` per call: 202 means pending, 200 carries the completion.
   - Both go through `GraphClient.SendAsync`, over a client whose base address is the registration service's (`GraphOptions` takes any https base, `GraphOptions.cs:22`).
   - **There is no admin sign-in.** The Graph layer always sends a Bearer, so a device-code request cannot go through it. Entra's README says "No device code: the device-code grant is not built". **No client id appears anywhere**, which matches 02:1265 ("nothing built on Datasec's registration before the answer") and the product owner's 2026-11-27 ruling on card `datasec-oxpd-universal-print-d4-1127` (a, "Separate test registration"; read by `decision_queue.sh show` into `<d>/card-d4.txt`).
   - The diff is 10 paths (7 A, 3 M), all in the two AdminApi folders. The cells are R01 to R12 (8 Facts, 4 Theories, 45 rows: 53 cases), with ten mutants.
3. **PREDICTED totals:**
   - the AdminApi executable: `Total: 54` (BASE 1);
   - the whole solution: `total: 2792` (2739 + 53), `succeeded: 2788`;
   - `RULES: clean (814 files)`, which the drafter MEASURED over the simulated tree;
   - guards 28 and 29, unchanged, because the Server does not reference AdminApi (`grep -c -i adminapi` printed 0).
4. **The runner is the counting runner B2172**, per the commission. `heavy-slots` = `2\n` is present (sha256 `53c234e5...`, written by X111, whose STATUS read `READY B2218-X111` at 09:47). The kit REFUSES any other content; an absent file is allowed.
5. **The siblings' partitions are stale for X109.** The kits X107, X108 and X110 name X109 with `src/Datasec.Suite.UniversalPrint/**`. None of the five sibling kits I scanned names `AdminApi`, so the partition stays disjoint under Q1 "a" (X106 and X108 were live at 09:47).

## Facts re-measured (instrument; the kit's FACTS hold the full list)
- **main** = `e078e6f60b6bc8061ee7088bd437cbb3d461145d`, tree `8cd196ac...`, parent `c3e87d6f` (`gh api -X GET`, 09:23:25 and again 09:51:33). Open PRs: 0. `matching-refs/heads/b2215`: 0.
- **Scratch repository `<d>/sim`** from the tarball: `HEAD^{tree}` = `8cd196ac...`, 807 files.
- **BASE's push run:** `hosted3.py` PASS at `--total 2739 --rules 807 --guard-linux 28 --guard-windows 29` (`<d>/gen/hosted-main.out`). Control `--total 2740`: `FAIL 4` rc 1.
- **UP test project:** L0 made `tests/Datasec.Suite.UniversalPrint.Tests` (slnx:60). It is not used by this kit, because of Q1.
- **References:** AdminApi is referenced only by its test project (`<d>/gen/refgrep.out`). Its `contents` holds 3 entries per folder; the OneDrive control holds 10.
- **Lock files:** the program over every `packages.lock.json` found the UP entry in 9 lock files. Serilog is absent from the Jobs, Jobs.Transport, Jobs.Tests and UP.Tests locks.
- **Machine at 09:47:28:**
  - load `2.79 5.20 6.63` (09:39: `7.90 13.83 9.30`);
  - 827 GiB free;
  - no slot folder;
  - panes `tuesday`, `Datasec/OXPd2-X108`, `Datasec/OXPd2-X106`, `Datasec/OXPd2-X103`;
  - `<lane>` absent;
  - dotnet `10.0.404`, gitleaks `8.30.1`.
- **Quotes:** `<d>/gen/quotes.out` reports `quotes verbatim: 22 of 22 True`. That covers 02:551/373/744/924/1265, 03:288/239/321/50, A3:145/146/312, plan r2:70/73/88, B2156:53/111, CLAUDE.md:7, the commission's section 5, the card's option text, and Entra's README.

## What I ran (STOP-severity checks, on prototype output)
- **`checks_up.py`:**
  - over BASE's index: `CHECKS: 4 of 12 PASS`, every control FIRED;
  - over the SIMULATED staged tree (`<d>/sim2`, BASE plus the prototype, the frozen csproj, and two simulated lock files merged from BASE's UP, OneDrive and AdminApi locks): `CHECKS: 12 of 12 PASS`.
- **Other tools:**
  - `words.py --control`: 13 of 13. Over `added.txt` and the message: `WORDS: clean (2 files)`.
  - `repo_rules.py` (no `--source-documents`): 807 and 814 files clean.
  - `gitleaks dir` over the prototype: no leaks. Its planted control gave rc 1 and was quarantined.
  - `mutants_c3.py --list`: `LIST: 10 mutants, 1 suites, 12 cells` rc 0. The bad row under UP gave `LIST REFUSED: rows mBad` rc 1. `apply`/`undo` of all ten gave `equal True` ten times, and `git diff --stat` was empty after.
- **NEVER RUN:**
  - any compile of the prototype, any cell, any mutant run;
  - NuGet's real lock files;
  - `checks_up.py` over real code.

  So every total and every mutant's red set is PREDICTED. The likeliest compile frictions are the xunit analyzers and `JsonElement`/`Uri` behaviours. The kit's pin rule routes a kit-caused red to `STOPPED: NEEDS TUESDAY`.

## Chain inputs (each step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, slots S2/S3/S4/S8, `heavy-slots` | Tuesday's stamp; X111 (present) |
| 1 | `<src>` (15 files, exist), `<repo>` local values, origin, BASE push run, L0's six files | scratch; `<repo>`; GitHub; BASE |
| 2 | BASE files; A3, 02, 03 | Step 1 clone; project folders |
| 3 | THE CODE/CELLS + `proto/`; `CSPROJ` in `checks_up.py`; restored clone | kit; `<lane>/gate`; Step 1 |
| 4 | pinned tree; C7; rows file (written in Step 4 before its run) | Steps 3, 4 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree; `checks_up.py`, `words.py`, message | Steps 5, 1 |
| 7 | commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7a; fetch; Step 1 |

## D-decisions (each Tuesday's default as coordinator; the kit's THE DECISIONS)
- **D1:** the admin API project (Q1).
- **D2:** submit and poll only (Q2).
- **D3:** through the Graph layer as it is, over the registration base address. Its 429/503 retry re-sends a POST, which is a named limit.
- **D4:** A3:143's body in its member order. A new `device_id` and a new `client-request-id` per submit. `data` and `transport_key` are base64 of the DER (Q3). `IsText` covers 1 to 256 characters, with no control character, no surrogate, and no edge white space.
- **D5:** the submit rules: the id is `[A-Za-z0-9._~-]` with `\z` (never `$`, per gate B2193 F1 and B2208's note), at most 256; the interval is 1 to 300, default 5.
- **D6:** the poll rules: 202 or 200, otherwise `UnexpectedStatus`. The completion's rules have no host rule on the endpoints (Q4), and `notification_url` is not read.
- **D7:** the local `RegistrationId` ties the call to the registration material. AdminApi references UP for that type only.
- **D8:** new cells only.

## Next Universal Print slices (named; none drafted)
- **S2:** the Printer Administrator's sign-in, by device code or auth code. Its home is Q2 b or c, and its grant is the design's choice (02:551).
- **S3:** the wait loop, bounded (the source app uses 10 minutes, A3:145), plus the attach of the issued certificate (`RegistrationKeys.AttachCertificate`). That needs the real issuer, which is UNMEASURED; until then every certificate is refused.
- **S4:** the device token (A3 section 4.2.3) through `CloudDeviceTokenHolder`'s issuer seam. Plan r2 line 73 puts it on Fri 4 Dec ("UP device token and polling").
- **Later:** the capability report (A3:148), Get-Jobs polling and IPPS (WP4.2), the admin API's endpoints and host line, and removal with the orphan report.

## Questions for Tuesday (each with its default; the kit's Questions)
- **Q1 (STOP-CLASS): placement.**
  - Default **a**: `src/Datasec.Suite.AdminApi/UniversalPrint/`.
  - Alternative b: the UP project, narrowing landed cell L03 and rewriting 8 other lock files.
  - Alternative c: a new project.
- **Q2: scope.**
  - Default **a**: submit and poll only.
  - Alternative b: add device-code sign-in here, outside the Graph layer.
  - Alternative c: put the sign-in in Identity.Entra first.
- **Q3: wire forms.** Default: standard base64 and lower-case `D` ids.
- **Q4: answer bounds.** Default: D5/D6, with no host rule on the endpoints.
- **Q5: gate and launch.**
  - Default: **G1**, because a Printer Administrator token and a signing request leave through this code.
  - Other defaults: no local CodeQL, Opus, READY at Step 0 + 300 minutes, push by Step 0 + 270, pane `Datasec/OXPd2-X109`.
- **Q6: names.** Default: `.tools/b2215-x109`, `b2215/x109-up-registration-call`, `2026-11-29_B2215_X109_*`.
- **Q7: runner.** Default: the counting runner `89223aca...`, with `heavy-slots` = 2.
- **Q8: BASE.** Default: exactly S2, plus the rebase rule.
- **Extra, for Tuesday's planning (no default needed):**
  - The stale X109 lines in the X107, X108 and X110 partitions name UP paths. They are harmless, because no sibling claims AdminApi.
  - The records pass R347 should record the placement.
  - The host lane that wires AdminApi into Server must land after this lane, because the Server lock files gain the AdminApi entry.

## UNMEASURED
- Every behaviour of the registration service that the cells script: statuses, id forms, the interval's type, the base64 forms, the certificate encoding, whether a re-sent submit makes a second printer, and the endpoint hosts.
- .NET behaviours the cells assume:
  - `JsonElement.TryGetInt32` on 2.5;
  - `Convert.TryFromBase64String` on `@@@@`;
  - `Uri.TryCreate("/printers/")` on each OS;
  - `UnescapeDataString(PathAndQuery)`;
  - `MediaTypeHeaderValue.ToString()` giving `application/json; charset=utf-8`.
- Whether the xunit analyzers and `TreatWarningsAsErrors` accept the prototype.
- NuGet's real lock files: the transitive `Microsoft.AspNetCore.App` framework reference through Secrets is expected but not seen.

## Outside-the-fences disclosure
- **Writes:** only `<d>/**` (tarball, extraction, the scratch repositories `sim` and `sim2` with local identity `drafter-scratch`/`scratch@example.test`, proto, seat-tools, gen outputs, mutant keep folders, `_quarantine/`) plus the kit, its `.measured` and this report.
- **Project and origin:**
  - Nothing was written in the project. No lock was taken and no `.tools` file was created.
  - I read X111's and X103's STATUS tails, sibling kits only by `grep -c`, and one card by `decision_queue.sh show <exact id>` into scratch.
  - Toward GitHub I used read verbs only (`gh api -X GET` under the project `GH_CONFIG_DIR`). No az, Jira, mail, device or other host.
- **Commands that are not builds:**
  - `'<project>/.tools/dotnet/dotnet' --version` ran twice. It is a version print, not a build or test job, the same precedent as the X103 drafter.
  - `Source_Documents/`, `4_Credentials/` (beyond `.gh-config`), key folders and the NAS were not opened.
- **Refused or failed commands (none affected anything):**
  - I did not use `cd` and deleted nothing.
  - One `rm -rf` of my own scratch folder was refused by the hook before it ran; nothing was deleted.
  - One `git -C $D/sim init` was refused because the hook cannot expand the variable; I re-ran it with literal scratch paths.
  - One `checks_up.py` run failed at `git diff` (exit 128, BASE given as a commit the scratch repository does not hold). It left an empty `<d>/gen/checks-base` folder, kept as it is.
