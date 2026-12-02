STARTABLE: YES (lane U0 needs no X213 result, no tenant and no printer; BASE `7e2c053c` holds none of its work; its 15 paths overlap no lane of commission B2531, X211 or pull request 149; no csproj, lock file or slnx line is needed. Tuesday fills S1 to S8 and answers Q-A7, the Lab-red question, at the stamp)

# B2531 lane A (seat X214, plan lane U0): Universal Print IPP vocabulary, drafter report

Drafter: read-only, Opus, for Tuesday s368. First `date` printed `Thu  3 Dec 2026 10:21:50 AEDT`; the kit, its sidecar and the prototype check were done by `10:36:27 AEDT`.

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2531A_SEAT-X214_oxpd2-up-ipp-vocabulary.md`, 288 lines, sha256 `a096621b...1c55` at 10:36. It has a `.measured` sidecar of 199 lines. `stamp_check.py` gives rc 0 with 199 claims, all measured. The kit has 9 unfilled slots (S1 to S8 and the last line).
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2531A/`. It holds:
  - `base/`: the BASE tarball, 1027 files.
  - `hosted/`: main's linux, windows and rules logs.
  - `seat-tools/`: 6 tools, `heavy.py` among them.
  - `tools/`: `ippnums.c` and the program built from it, `fixtures.py` and `fill_sidecar.py`.
  - `frozen/`: `fixtures.py` and `infra_fixtures.txt`. The seat reads this folder.
  - `proto/`: a prototype fixture file and a copy with one flipped digit.
  - `sidecar-init.bak`.

## BLUF
- **Main is `7e2c053c` (PR 148).** One pull request is open, #149 (panel docs, 10 Panel files). The kit's BASE rule allows it to land.
- **The lane has 15 files** (11 new, 4 changed), all directly in `src/Datasec.Suite.UniversalPrint/Ipp/` or directly in the root of `tests/Datasec.Suite.UniversalPrint.Tests/`. It touches no csproj or lock file, adds no slnx line and no README. **One G1 gate, round 1 of 2.**
- **What gets built:**
  - Builders for **Fetch-Job, Fetch-Document and Update-Job-Status**. Each names the job by `job-uri` `<base>/printers/<id>/jobs/<n>`, as the Workpath reading A3:194 spells it, plus `output-device-uuid`.
  - A builder for **Print-URI** (adds `IppOperation.PrintUri = 0x0003`). It refuses any `document-uri` that is not an absolute `https` URI.
  - **`IppJobPassword`**: keeps a copy of the octets; its `ToString` is exactly `IppJobPassword(redacted, <enc>)`; its refusal messages carry no value.
  - **`JobPasswordAttributes`**: the two-attribute pair, for lane U3 to add to Print-Job.
  - Four readers, `IppAnswerReader.FetchJob`, `FetchDocument`, `UpdateJobStatus` and `PrintUri`. They fail closed:
    - when the request id differs, or the status is not a success;
    - when the job group is missing or doubled;
    - when `job-id` or `job-state` is missing or out of range;
    - when the answer carries **only half of the password pair**.
- **Tests:**
  - **19 cells, U01 to U19** (13 facts, 6 theories with 35 rows).
  - **7 frozen byte fixtures**, fixed by sha256. They are also fed into the 4 landed `[MemberData]` reader theories, which adds 28 rows.
  - That makes **76 new cases**: the UniversalPrint executable goes from 352 to 428 (PREDICTED; 352 is a census, not a run).
  - **16 mutants**, each decided by its own clause.
  - Hosted prediction: `--total 4477 --rules 1038` (4401 + 76, 1027 + 11).
- **The red proof differs from the X211 form.** This is a vocabulary lane: the new cells call members that do not exist at BASE, so the "red at BASE" proof is a build against BASE's product that must FAIL, and fail only with `error CS` lines that name this lane's new members. The behavioural red proof is the 16 mutants.
- **Not built, each named in the kit:**
  - Update-Document-Status: the Workpath reading has 0 lines on it; the control `update-job-status` has 3.
  - A Print-Job builder: Print-Job is built inline in `PrintJobSender.cs:77-92`, in lane U3's paths (Q-A2).
  - HP's `print-uri-*` attributes.
  - Print-URI over plain http (card K3).

## Facts re-measured (instrument; control)
- **GitHub GETs** (OXPd `GH_CONFIG_DIR`):
  - main `7e2c053c87471b9c8101e32e0d009231b1ac1b3d` at 10:22:02.
  - Open pulls: 1, #149 `b2523c/x212-panel-docs` `d54b0336`, 10 files, all under `src/Datasec.Suite.Panel/` or `tests/Datasec.Suite.Panel.OneDrive.Tests/`.
  - Closed pulls 144 to 148, all merged.
- **Main's push run `46987777940`, attempt 1, every job success.** The logs were read with `--allow-escape-sequences`; plain GETs returned 0 bytes.
  - linux: `total: 4401` x2, `skipped: 4`, `failed: 0`, GUARD 40 and 38 (edition oxpd1).
  - windows: `total: 4401`, `skipped: 21`, GUARD 41 and 39.
  - rules: `Ran 146 tests`, `UNIT-TEST FLOOR: ran 146, floor 146`, `RULES: clean (1027 files)`.
  - The UniversalPrint test dll passed in 12.7 s.
- **The tarball:** 1027 files; 0 archive paths match `certificates|/keys/|.key$|.pem$` (control: `README` 37).
- **Registered numbers:** MEASURED by compiling a 10-line C file against the macOS SDK's `cups/ipp.h`, the header the landed `IppTag.cs:5` cites. Output in `<d>/ippnums.txt`:
  - operations: Print-URI 0x0003, Fetch-Document 0x0042, Fetch-Job 0x0043, Update-Document-Status 0x0047, Update-Job-Status 0x0048;
  - statuses: 0x0406, 0x040c, 0x0412, 0x0420;
  - job states 3 to 9; `IPP_TAG_STRING` 0x30.
  - The existing `IppOperation` constants agree with all of them.
- **Fixtures:** `<d>/tools/fixtures.py` is an independent encoder.
  - Control: it reproduces the landed `WireFixtures.GetJobsRequest` byte for byte (`equal True`, 243 bytes). Negative control: against `GetJobsRequestForUser` it gives `equal False`.
  - The 7 frozen fixtures are 241, 265, 411, 308, 385, 109 and 75 bytes.
  - Prototype of Step 7 (4): sha256 extraction from a generated C# fixture file gave 7 of 7 equal; one flipped hex digit gave 6 of 7, so the control fired.
- **BASE census of the UniversalPrint tests** (indented patterns; column-1 counts are 0):
  - `[Fact` 158, `[Theory` 40, `[InlineData(` 174, `[MemberData` 4 x 5 catalogue names. That gives 352 cases (DERIVED). The label `U` is unused.
- **No slnx line is needed:** the test project is already in the slnx at `Datasec.Suite.slnx:63`, and neither csproj has a `Compile` item (8 and 12 lines).
- **`SurfaceTests.cs:234`** bans the `System.Net` reference from the whole assembly. Its L04 walks only the `Registration` namespace (`:14`).
- **`Datasec.Suite.Lab.csproj` references UniversalPrint.** ADDENDUM-3 lists UniversalPrint among its seven projects (`:3`, `:10`), so its Lab-cancellation record does NOT cover this lane. In the kit a Lab red is a STOP unless Q-A7 says otherwise.
- **Environment:**
  - dotnet `10.0.404`; heavy-slots `2\n`.
  - `.tools` holds 0 names matching `x214|b2531` (control: `x21` 3, namely x210, x211, x212).
  - One tmux pane title holds `OXPd2` (%1234, X211).
  - Load at 10:28: `11.92 10.95 9.85`; at 10:36: `11.12 16.01 13.87`.
- **Model and gate:**
  - `models_latest.json:17` is `claude-opus-5-5`; OXPd `CLAUDE.md:7` says newest Opus; routing C2 at `:92`, G1 at `:108`.
  - Landing rule: `CLAUDE.md:82`, squash.
- **Tools:** the six seat-tool sha256 values equal X211's list, and `heavy.py` equals `df9add82...`.

## D-decisions (Tuesday's defaults in the kit)
- **D1:** `PrintUri = 0x0003`.
- **D2:** four status constants (0x0406, 0x040c, 0x0412, 0x0420).
- **D3:** the three job-targeted builders, using `job-uri` joined as given, plus `output-device-uuid`; settings default `new IppRequestSettings()`.
- **D4:** `IppJobStatusUpdate` and `IppJobState` (3 to 9).
- **D5:** Print-URI with `https` only.
- **D6:** `IppJobPassword`: a copy of the octets, 1 to 255 of them, a keyword encryption, the redacted `ToString`, and refusal messages with no value.
- **D7:** `JobPasswordAttributes`.
- **D8:** the four readers, `IppAnswerException` / `IppAnswerFault`, and the `IppFetchedJob` / `IppSubmittedJob` records.
- **D9:** the readers do no match, fetch, retry or logging.
- **D10:** `InfraWireFixtures` with the 7 frozen fixtures, and `FixtureCatalog` gains the 7 names (+14 lines).

## Q-questions for Tuesday (default first)
- **Q-A1:** Update-Document-Status? **Default: no** (the reading names it 0 times).
- **Q-A2:** a Print-Job builder? **Default: no**; U3 owns `PrintJobSender` and gets the password pair from this lane.
- **Q-A3:** the job target? **Default: `job-uri` + `output-device-uuid`.** Which form the service accepts is UNMEASURED.
- **Q-A4:** Print-URI scheme? **Default: `https` only.**
- **Q-A5:** half a password pair? **Default: refuse.** Reading it as "no PIN" could print a held job unattended.
- **Q-A6:** a repeated attribute name? **Default: not refused**, matching the landed `Find` (first of a name).
- **Q-A7:** a Lab cancellation red under load? **Default: STOP**, because ADDENDUM-3 excludes a lane that changes UniversalPrint. Alternative: Tuesday extends ADDENDUM-3 to this lane at the stamp.
- **Q5:** Opus, one G1 gate, round 1 of 2.
- **Q6:** X214, `b2531a-x214`, branch `b2531a/x214-up-ipp-vocabulary`; READY by Step 0 + 240, push by Step 0 + 210.
- **For the stamp:**
  - S2 must re-read main. If #149 or X211 has landed, total and rules move: use the new push run's numbers plus 76 and plus 11.
  - S3: lanes B, C and D of this commission will share the two heavy slots with X211.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | the kit, S1 to S8 | Tuesday's stamp |
| 1 | `<src>` and `heavy.py`, the origin, S2 | drafter's scratch, GitHub, stamp |
| 2 | the files at BASE, `<fx>` | Step 1's clone, drafter's scratch |
| 3 | the decisions, Step 2's reading, `<fx>/infra_fixtures.txt` | kit, Step 2, scratch |
| 4 | the built BASE, the seat's files, the 3 BASE blobs, `keep-compile` and `_quarantine/redproof` (empty) | Steps 1 and 3, `git show` |
| 5 | the compiled tree, the json with its rows undone, `keep` (made in 5) | Steps 3 and 4 |
| 6 | the green tree | Step 5 |
| 7 | the staged tree, `words.py`, `<fx>`, the message file | Steps 6 and 1, scratch, a file written before 7 |
| 8 | the commit, `origin/main`, `hosted3.py`, S2 | Steps 7 and 1, stamp |

No step needs a file that a later step makes.

## UNMEASURED / NEVER RUN
- **The drafter compiled no C# of this lane and ran no cell and no mutant.** The PREDICTED totals and the red-proof error lines are first measured by the seat.
- **What each operation carries is GENERAL KNOWLEDGE.** That covers which attributes each operation takes (RFC 8011 for Print-URI, PWG 5100.18 for the INFRA operations, PWG 5100.11 for the job password); I read no RFC or PWG page.
- **Things only the service or later lanes can show:**
  - whether the print service accepts `job-uri` for Fetch-Document and Update-Job-Status;
  - whether Workpath sends `output-device-uuid` beside `job-uri`;
  - Workpath's charset spelling on these requests.
- **GENERAL KNOWLEDGE that a compile or run will settle:**
  - `Uri.Scheme` lower-cases `HTTPS` (cell U06 measures it);
  - `value.Length < 0` on an `int` raises no warning under TreatWarningsAsErrors (the compile pass measures it);
  - a record's `ToString` prints a member through that member's `ToString` (cell U13 measures it).
- The Step 7 checks were NEVER RUN on a staged tree. Only check (4), the fixture sha256, was prototyped (PASS, control fired).
- `heavy.py`, `hosted3.py`, `clone.py`, `run_step.py`, `mutants_c3.py` and `words.py` were never run by me.
- 106 of the 199 sidecar lines record a literal as "NOT a BASE literal": a NEW name, a value or a command the seat writes, measured absent against a control that fired.

## Outside-the-fences disclosure
- **Read beyond the named sources:**
  - the A3 analysis, sections 4.2.4 to 4.2.8 (records, read-only). I did not open any Workpath source path it cites, nor `Source_Documents/`, nor the NAS library.
  - `grep -n` over `Design/02_architecture.md` and `03_plan...md` for operation names.
  - ADDENDUM-3 (15 lines).
  - X211's drafter report and pre-stamp kit, for the form.
- **Compiled one C program** (`clang`, in scratch only) to print `cups/ipp.h` enum values from the macOS SDK. This was an instrument, not a project build.
- **Written:** only the kit, its sidecar, this report and `fleet/state/s368/d2531A/`.
- **Not done:** no clone with a key, no build, no push; no Jira, mail, tenant, device, Azure or browser call; GitHub GETs only.
- **Hook advisories:** case-sensitive grep warnings only. Each count I report was re-run with `/usr/bin/grep -i` or has a positive control.
- **One zsh slip:** an `echo ####` aborted a compound command (a glob error); I re-ran the reads separately. Nothing was written by it.
