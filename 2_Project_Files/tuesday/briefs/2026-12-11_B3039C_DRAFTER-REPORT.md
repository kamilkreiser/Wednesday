STARTABLE: YES

# B3039C drafter report: lane UP4, kit for seat X462 (cloud IPP client with the device token, fakes only)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3039C_SEAT-X462_oxpd-up-cloud-ipp-client.md` (14001 B, by `wc -c`), plus its `.measured` sidecar: 23 claims, 23 measured. `stamp_check.py` gives rc 0 in launch mode and rc 0 in stamp mode (`STAMP_CHECK_REPO` = the drafter's scratch clone at bb19c12c). Drafted Fri 11 Dec 2026 between 10:28:28 and 10:43:39 AEDT (both read with `date`).

## BLUF
- **The lane is cut to its first coherent piece.** The kit covers `CloudIppClient`: one IPP request per call, sent as an HTTPS POST to an allowed host (none by default), with the device token from `CloudDeviceTokenHolder` as a Bearer header.
  - It works through a handler the caller injects, so the library opens no socket.
  - A 401 or 403 invalidates the held token. Nothing is ever resent.
  - It has 9 cells (CX01-CX09, 26 test rows), all against an in-process `FakeCloudHandler`.
  - CX09 is the "no real host" proof. It checks that the client has one public ctor and that it takes an `HttpMessageHandler`. It also scans the UP source and test folders for Microsoft DNS names: 0 at BASE, with a control that fires.
- **It adds files only:** 6 `A` paths under `src/Datasec.Suite.UniversalPrint/Ipp/` and `tests/Datasec.Suite.UniversalPrint.Tests/Cloud/`. No csproj, lock file, Jobs.Transport or AdminApi change. It shares no path with PH, PA, A2, F, R, X459, UP1 or UP2. The STOP list names all of them.
- **Not in this kit (the rest of the lane, for later kits):**
  1. The real device-token issuer (`ICloudDeviceTokenIssuer` over AdminApi's `DeviceTokenMessages`, plus its transport and its endpoint host rule).
  2. An admin API endpoint over `PrintRegistrationClient`.
  3. Item 302 M4/I3, the host wiring of the device-code sign-in (in Identity.Entra and the Server, so outside UP4's paths).
  4. Any change to `src/Datasec.Suite.Jobs.Transport/**`: the device transport stays pinned and bearer-less, and the cloud client is a separate class.
- **Items:** 191 in part (the host rule for the print service's address). 57 and 302 are untouched. No item is ticked.

## Facts re-measured (instrument; control)
- main = `bb19c12c819a55b1ef045375f0ac84c43f59e1eb`, from `gh api -X GET repos/datasecau/OXPd_2/branches/main` under the project `GH_CONFIG_DIR`, twice. The code was read from the census's read-only scratch clone (HEAD = bb19c12c by `rev-parse`), using read verbs only.
- `CloudIpp` appears in 0 files of src+tests (control `CloudDeviceToken`: 13). `Authorization` appears in 0 files of src/Datasec.Suite.UniversalPrint (control Adapters.Oxpd2: 23). `SocketsHttpHandler|HttpClientHandler|new HttpClient(` appears in 0 files of UP src+tests (control Jobs.Transport: 1). `HostRefused` appears in 0 files (control `AddressRefused`: 3). `FakeCloudHandler` appears in 0 files.
- All six owned paths are absent at BASE (`git cat-file -e`; control `Ipp/IppWriter.cs` present). The BASE blobs are TH c055458ede, RX afcea8f34b, FI 4cbdff05cc, RS e6c2765fc8, UP csproj 43c8428b0b and UP.Tests csproj 478957a9ab.
- Cell-prefix census of UP.Tests (method names `[A-Z]+[0-9]+_`): C, JM, K, L, OL, R, RG, RP, RS, T, U, UM, X. `CX` is unused.
- R1 (Microsoft DNS names) gives 0 over `src/Datasec.Suite.UniversalPrint` + `tests/Datasec.Suite.UniversalPrint.Tests` (control `src/Datasec.Suite.Graph/GraphOptions.cs`: 1). It also gives 0 over the root `global.json`, `Directory.Build.props`, `Directory.Packages.props` and `NuGet.config`. R1 does not match its own text or the split control in source form (python `re`); the joined control matches once.
- There are 85 tracked files with the CX09 extensions under the two folders (`git ls-tree -r`). 17 test files use the `Datasec.Suite.slnx` walk-up. `Directory.Build.props` sets `TreatWarningsAsErrors` true, so the kit's STUB is shaped to avoid CS0162 and CS0414.
- **Drafter probes:** scratch console projects in the session scratchpad, built with the project-local dotnet 10.0.404 and the project's own `DOTNET_ROOT`. These are not a project build, used no lock and ran no project test.
  - System.Uri under rule 4b: all 9 CX02 rows are refused; `https://print.test.invalid/...` and the upper-case host are allowed.
  - `AuthenticationHeaderValue`: `abc`+0x0D and `abc`+0x0A throw `FormatException` when the header is set; 0x20, 0x7F and 0xC3 (ASCII-decoded) are accepted. So step e must run before step f, which the RULES order already does.
  - A compiled copy of `Ipp/*.cs` at bb19c12c: an `IppWriter.ToBytes` / `IppReader.ReadAsync` round trip gives an equal packet (id 1), and a body cut to 5 bytes throws `IppFormatException`, which backs the CX06 row.
- **Frozen texts:**
  - `words.py --control` gives CONTROL FIRED 13 of 13, and `words.py` on the message (M1-M5) and the frozen S/O/E lines gives WORDS: clean.
  - The seat-id regex gives 0 (control `_X462_` 1).
  - Non-ASCII 0; the longest frozen line is 123 characters.
  - The sha256 of the message file (M1, blank, M2-M5, LF) begins `100e894f934af915`.
- Tools `<src>` are the same four as B3030A's S6. sha256: clone.py 6dc83945…, heavy.py df9add82…, hosted3.py 969fe376…, words.py 1863886b…
- `<lane>` is absent. `matching-refs/heads/b3039c` gives 0 (control b3030a: 1). Briefs names with x462 give 0 (control x453: 2). There are no open PRs on the repository (`pulls?state=open`: empty).
- The read list is 45858 B with CLAUDE.md, by `awk` ranges and `wc -c` (stamp_check's ranged mode passes it).

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | kit, Stamp, `<src>` | BASE / Tuesday |
| 1 | M1-M5, clone.py, heavy.py, gh | kit / `<src>` |
| 2 | RULES, CELLS, Step 1 clone | kit / Step 1 |
| 3 | Step 2's files, STUB, mutants, Step 1 Total | Steps 1-2 |
| 4 | Step 3 tree, owned list | Steps 1-3 |
| 5 | message file, added lines | Steps 1, 4 |
| 6 | commit, S2 values, hosted3.py | Steps 4-5 / Stamp |

## D-decisions (the drafter's)
- **D1: one class in `Ipp/` (UniversalPrint), not a change to `HttpIppTransport`.**
  - Why: the device transport pins one printer certificate and opens its own `SocketsHttpHandler`. The cloud path needs the platform chain, a bearer and an injected handler.
  - Effect: `Jobs.Tests` and `Jobs.Transport` stay out, and so does the Server (which reaches UP only through Jobs).
- **D2: no resend on 401/403.** The client invalidates the held token and throws `Unauthorized`. A3:155 (relayed) shows Workpath reads 401/403 as "not registered any more", and resending a release twice is unsafe.
- **D3: host allow-list, empty by default, compared whole (no suffix).** This is the "host rule before any send" that item 191 owes, for the print service's address only.
- **D4: AdminApi left out.**
  - The UP4 commission allows AdminApi in only when no lane-H kit exists. None does: `ls` of briefs for B3034-wave H kits gives 0; positive control: 3 B3035A files exist, and the earlier H kits are B2994B and B3004A of another wave.
  - So I could have included it, but did not, to keep one seat window. That is the next piece.
- **D5: 26 rows predicted**, by counting the CELLS list (1+9+1+5+2+5+1+1+1). PREDICTED: no cell was compiled or run.

## Q-questions for Tuesday (each with a default)
- **Q1 Order and slot.** UP4 is light-to-heavy (UP.Tests only) and disjoint from every other lane. Default: launch it now, in parallel with UP1, dotnet through `heavy.py`.
- **Q2 Next piece.** Default: after X462 lands, a kit for the real `ICloudDeviceTokenIssuer`, which builds on AdminApi's `DeviceTokenMessages` and adds the device_token_url host rule. It would live in `src/Datasec.Suite.AdminApi/UniversalPrint/**` (no lane-H kit holds it today).
- **Q3 Model.** The project CLAUDE.md says every OXPd agent runs on the newest Opus. Default: Opus, `BRIEF_SEAT_LEVEL=opus` inside the launch quotes (the kit carries no launch line, as with B3030A).
- **Q4 Kit size.** It is 14001 B, at the 14 KB cap, after cuts. The PARTITION STOP list and the Q1 red classes take about 2 KB, as the commission and DRAFTER_RULES require. Default: accept.
- **Q5 S2's `--rules`.** If `hosted3`'s rules count counts tracked files, +6 is PREDICTED. Default: Tuesday writes the expected value into S2.
- **Q6 Records.** Default: lane R notes 191's partial met point after landing, from the seat's FOR RECORDS line.

## UNMEASURED
- That Universal Print takes the device token as `Authorization: Bearer` (only the source reading, A3:314 "device bearer", relayed), and the real host name of `print_svc_url`.
- Whether any real answer is 200 `application/ipp`.
- Every cell's compile and result. The mutant reds were predicted by reading against the RULES; the probes back the CX02, CX04 and CX06 rows only.
- The filter flag form of the test exe.
- The hosted totals.

## Outside the fences (disclosure)
- I wrote only my three files: the kit, `.measured` and this report.
- The first `.measured` (written before cuts) was moved to the scratchpad: `/private/tmp/claude-501/s/612115903179/scratchpad/b3039c/old.measured`. It was not deleted.
- The probes and the word files live under `/private/tmp/claude-501/s/612115903179/scratchpad/b3039c/`.
- No write to OXPd_2. No Azure, tenant, Graph, device, board, mail or Jira action. No stamp, launch or message.
- gh calls were `-X GET` only.
- The census's scratch clone was read with read verbs (`show`, `grep`, `ls-tree`, `rev-parse`, `cat-file`) only.

DRAFTER B3039C: DONE
