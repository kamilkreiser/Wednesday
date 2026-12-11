STARTABLE: YES

# B3045A drafter report: UP4 re-cut, kit for seat X463 (cloud IPP client outside UniversalPrint, L03 kept)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3045A_SEAT-X463_oxpd-up-cloud-ipp-client.md` (15321 B by `wc -c`) plus its `.measured` sidecar (29 claims, 29 measured). `stamp_check.py` rc 0 in launch mode, and rc 0 in stamp mode with `STAMP_CHECK_REPO` set to the drafter's tarball of main 30bdb7c5 (read list 78538 B, under the 153600 B cap). Drafted Fri 11 Dec 2026, 12:40:00 to 12:53:14 AEDT, both printed by `date`.

## BLUF
- **Home chosen: a NEW library, `src/Datasec.Suite.UniversalPrint.Cloud`.** It references UniversalPrint; UniversalPrint references nothing new. The 26 cells stay in UniversalPrint.Tests, which gains one ProjectReference. The repository already uses this shape: Jobs.Transport is the networking sibling of Jobs, and its cells live in Jobs.Tests.
- **L03 stays green, measured.** In the drafter's scratch probe of main 30bdb7c5 plus this layout, UniversalPrint.Tests ran 573 tests, 0 failed. The control fired: the old layout in the same probe gave 573 with 1 failed, `L03: System.Net.Http, System.Net.Primitives`, exactly as seat X462 measured.
- **The rest of the prediction is measured too**, not just predicted:
  - STUB: 26 tests, 25 red.
  - The five mutants: 5, 3, 2, 6 and 1 reds, exactly as in X462's handover.
  - Every build: rc 0, 0 warnings.
  - The repo rules: `RULES: clean (1225 files)`.
  - CX09 scans 93 files; the floor of 85 is kept.
- **Owned paths: 11.** Added (`A`): 4 `.cs` files, the csproj, the new lock file and 2 test files. Changed (`M`): `Datasec.Suite.slnx`, the UniversalPrint.Tests csproj and its lock file. Every result is pinned by sha256 in RULE 3.
- **No STOP collision.** X459, UP2 (X461) and PH (X455) own no slnx, csproj or lock file; the kits name none of them, with a positive control.
- **No change to SurfaceTests.cs, and no exemption** (Tuesday's ruling).

## Placement evidence (three homes measured)
| | (i) NEW `UniversalPrint.Cloud` (CHOSEN) | (ii) EXISTING AdminApi (`src/Datasec.Suite.AdminApi/UniversalPrint/`) | (iii) EXISTING Jobs.Transport |
|---|---|---|---|
| Can reference UniversalPrint without a cycle | yes, by its own ProjectReference | yes, it already references it (its csproj) | only transitively, through Jobs (its csproj names Jobs only) |
| Its own reference guard | none: no test reads its assembly (table below) | none: 0 `GetReferencedAssemblies` in AdminApi.Tests (10 such files repo-wide is the control) | none on its own assembly. Jobs L04 (`RulesTests.cs:233`) and J04 (`SenderTests.cs:86`) read the Jobs assembly |
| Library-side project-file change | new csproj, new lock file, one slnx line | none | none (transitive), or one csproj line |
| Where the cells go | UniversalPrint.Tests unchanged except E3, plus one ProjectReference. The lock file gains +6 lines: one project entry, no package | UniversalPrint.Tests referencing AdminApi: lock file +35 lines, pulling Graph, Logging, **Serilog and Serilog.Sinks.File** into the test lock (probe). The alternative, AdminApi.Tests, needs copies of FakeIssuer (166 lines), TestClock (220) and parts of RegistrationSupport (301) | Jobs.Tests, which needs the same copies. UniversalPrint.Tests referencing Jobs.Transport would pull AspNetCore through Jobs |
| Design fit | a network sibling of a no-network library. `JR:4-5` says Jobs.Transport "is its own assembly because the job library references no network code" | the admin API is the registration flow (its README). The cloud IPP client is the device's runtime path, and the Server does not reference AdminApi: H12 (`HostCellTests.cs:255`) holds the Server's references as a closed list | its README (`JR:4-5`) says it "references the job library only", and it is the device's pinned-certificate path |
| Future Server wiring | adds `UniversalPrint.Cloud` to the Server csproj and to H12's list | adds AdminApi to H12, with Graph and the rest already there | none (Jobs.Transport is already in H12) |

Why (i): it is the only home that is honest about its references, leaves every existing guard's meaning as it is, and keeps the cells verbatim with the internal helpers. It costs three project-file edits whose results are pinned by sha256. Its one disadvantage: the later Server wiring has to extend H12's closed list. (iii) avoids that, but only by leaning on a transitive reference against Jobs.Transport's own README.

### Reference and surface guards, each beside the rule that places a type (grep over `tests/` and `build/` at 30bdb7c5: `GetReferencedAssemblies|banned|no network|L0[0-9]_`, case-insensitive. Every hit was read; the hits that are only cell names, such as Logging L01-L09 and Panel.Hub L01-L08, guard no reference)
| Guard (file:line) | What it reads | Rule that places a type in the layout | Effect |
|---|---|---|---|
| UP `SurfaceTests.cs:232-250` L03 | `typeof(RegistrationKeys).Assembly` references (`:235`) and the UniversalPrint csproj text (`:248`, no PackageReference) | RULES 2/E1: all four types leave `<U>`. The UniversalPrint csproj is untouched (not owned) | green, 573/0 (probe); `grep -a -c System.Net.Http` UniversalPrint.dll 0, Cloud.dll 1 |
| UP `SurfaceTests.cs` L02 (`:185`), L04 (`:254`) | the visible members and statics of namespace `Datasec.Suite.UniversalPrint.Registration` (`:14`) in the UniversalPrint assembly | the new types are in namespace `.Cloud`, in another assembly | green (probe) |
| Jobs `RulesTests.cs:233-239` L04, `SenderTests.cs:86-93` J04 | the Jobs assembly | no type placed in Jobs | untouched |
| SignIn `LimitTests.cs:44-52`, Sessions `TextCellTests.cs:151-166`, Identity `LimitTests.cs:44-52`, Graph `BoundaryTests.cs:56-59`, Cards `NoLoggingReferenceTests.cs`, Contracts `ClientTests.cs:408`, Oxpd2 `TextCellTests.cs:149-151` | their own libraries' assemblies (SignInActor, TokenBroker, CsaStore, GraphClient, CardReadAssembler, Oxpd2Json, DeviceTokenHolder) | no type placed there | untouched |
| Lab `BoundaryTests.cs:28-36` B02 | every `src/**/*.csproj` must not name `Datasec.Suite.Lab` | the new csproj (P1-P8) | `grep -c -i Datasec.Suite.Lab` on it gives 0 (control: the Lab csproj gives 1) |
| Server `HostCellTests.cs:255-263` H12 | the Server csproj's references, as a closed list | Server not touched; `<C>` is not referenced by Server | untouched |
| `build/repo_rules.py` R2 | project and lock files under `src/` must not name OXPd2Lib | `CP`, `CL` | `grep -c -i oxpd2lib` gives 0 on all 6 `<C>` files; `RULES: clean (1225 files)` |
| CI `ci.yml:79-120` publish plus release_guard | the Server publish folders | `<C>` is no Server reference | guard counts unchanged (PREDICTED, see UNMEASURED) |

### L03 reads the library, not the test assembly (from its code)
`SF:235`: `var names = typeof(RegistrationKeys).Assembly.GetReferencedAssemblies()`. `RegistrationKeys` is a UniversalPrint type, so the reference list is the UniversalPrint library's. `SF:248` reads only `src/Datasec.Suite.UniversalPrint/Datasec.Suite.UniversalPrint.csproj`. So the test assembly's new references (the Cloud project, and System.Net.Http through FakeCloudHandler) are not seen. This is proved in practice by the 573/0 probe run, with the old-layout control red.

## Facts re-measured (instrument; control)
- main is `30bdb7c5f146853fc1ee1117ec3f13cc67b02f54`, read twice by `gh api -X GET repos/datasecau/OXPd_2/branches/main` under the project `GH_CONFIG_DIR` (12:40 and 12:50). Its check runs (`commits/<sha>/check-runs`): linux, windows, secret-scan and rules all succeeded, and so did the 3 Analyze runs. Compare 1b9ae8c5...30bdb7c5: 5 files, all `modified`, all under Adapters.Oxpd1.Agents, so the tracked count stays 1217 (`git/trees?recursive=1` blobs: 1217; tarball `find -type f`: 1217). Open PRs: none. `matching-refs/heads/b3045a` 0 and `heads/b3039c` 0 (control `heads/b3037a` 1). The `<lane>` path is absent. Briefs names with x463: 0 (control x462: 4).
- Source was read from the main tarball (`gh api -X GET .../tarball/30bdb7c5`) in the scratchpad, never from the project tree.
- **`<K>` and MUT:** the six keep files' sha256 equal the HANDOVER table, all 6. `mut.py` sha256 is `bcad8445...`. They were copied to the scratchpad and never written in place.
- **BASE blobs** (contents GET `.sha`): SF 8ed565ab56, SX 0fe26e4d57, TP 478957a9ab, TL 24be47de11, UP csproj 43c8428b0b, FakeIssuer 4cbdff05cc, TH c055458ede, RX afcea8f34b, RS e6c2765fc8. A GET of `src/Datasec.Suite.UniversalPrint.Cloud` gives 404.
- **Probe environment:** everything under `/private/tmp/claude-501/s/274960605286/scratchpad/b3045a/probe/`.
  - dotnet: `<project>/.tools/dotnet/dotnet` (10.0.404).
  - Scratch `DOTNET_CLI_HOME`, `HOME` and `NUGET_PACKAGES`. The project cache `<project>/.tools/nuget-packages` was used only as a read-only `RestoreFallbackFolders`.
  - A closed proxy (127.0.0.1:9), node reuse off, and `-p:NuGetAudit=false`.
  - The heavy lock was not held at 12:43 (no `wave1-heavy.lock.d`); load1 was 1.29 to 9.64 during the probe.
  - Only UniversalPrint.Tests (and its three libraries) were built and run, plus restores of the solution. No project test outside UniversalPrint.Tests was run.
- **Probe results:**
  - Locked restore of the BASE copy: rc 0.
  - Layout before the lock write: `NU1004` on TP, rc 1. Plain restore: rc 0; `diff -rq` against BASE shows only SX, TP, TL and the two new folders; the other 59 lock files are byte-equal. After that, locked restore: rc 0.
  - Release build: rc 0, `0 Warning(s)`, `0 Error(s)`.
  - Whole run: 573/0; BASE copy 547/0; old layout 573/1 (L03).
  - Class run (`-class`): 26/0. L03 alone (`-method`): 1/0.
  - STUB 26/25. Mutants mAnyHost 5, mNoBearer 3, mNoInvalidate 2, mAnyByte 6, mAnyRequestId 1, with the failing row names equal to the handover's. Each mutant built rc 0 with 0 warnings and was restored by `cmp`.
- **Kit fidelity:** a program read the kit's fenced block back and compared it with the probe:
  - P1-P8 equal the csproj.
  - L1/L2 sit at CT lines 31-32, after a blank line and two lines below the `.runsettings` line.
  - P9 is directly below the UniversalPrint line in SX, and P10 directly below it in TP.
  - M1-M7 equal the commit message (509 B, sha256 `6f597b58d8868cea...`).
  - Each E/F anchor line matches once in its file (`grep -c -F`, 10 anchors, each 1).
  - The longest C# line is 140, already present in the keep file; L2 is 131.
- **Checks on the frozen text** (the `<src>` `words.py`, sha256 `1863886bb7e2a421`; `--control` gives `CONTROL FIRED: 13 of 13`):
  - The message plus the added lines of the 9 non-lock files: `WORDS: clean (2 files)`.
  - Including the new lock file: 2 seat-id hits (`linux-x64`, `win-x64`). The kit therefore excludes the lock files from `words.py` and pins them by sha256.
  - `X4[0-9]{2}`: 0 (control `_X463_` 1). Non-ASCII: 0. R1: 0 (control 1). The `SocketsHttpHandler|HttpClientHandler|new HttpClient\(` pattern: 0 over the added lines (control `HttpIppTransport.cs` 1).
- **Namespace convention:** a python walk of `src/` and `tests/` found 912 files whose namespace starts with their project name and 8 that do not, all of them `tests/*/PageScan.cs` (`Datasec.Suite.Panel.Scanning`). In `src/`: 0 that do not.
- **Csproj convention:** 26 of the 26 `src` csproj files carry an `InternalsVisibleTo` (`grep -l` gives 26; control `ls` gives 26).
- **The kit text itself:** person names 0 (underscore-aware; control `_by_Kam_` fires), card ids 0, non-ASCII 0.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Produced by |
|---|---|---|
| 0 | kit, Stamp, `<src>`, `<K>`, MUT | BASE / Tuesday / seat X462 (on disk) |
| 1 | M1-M7, `<src>` tools, MUT, gh | kit / `<src>` / `<old>` |
| 2 | `<K>` files, E1-E3, F1-F3 (P-lines), Step 1 clone | kit / Step 1 |
| 3 | Step 2 tree, `<lane>/keep/CC.step2`, `<lane>/mut.py` | Steps 1-2 |
| 4 | Step 3 builds, Step 1 Total | Steps 1-3 |
| 5 | Step 4 tree, owned list | Steps 1-4 |
| 6 | message file, added lines | Steps 1, 5 |
| 7 | commit, S2 values, hosted3.py | Steps 5-6 / Stamp |

## D-decisions (the drafter's)
- **D1: the home is a new library, `Datasec.Suite.UniversalPrint.Cloud`.** Evidence is in the table above. The name follows the commission's example and the tests' `Cloud/` folder (see Q2).
- **D2: all four library files move. None stays in UniversalPrint.**
  - `CloudIppException`'s constructor is `internal` (`CloudIppException.cs:9`) and only the client calls it. Keeping it in UniversalPrint would need an `InternalsVisibleTo` from UniversalPrint to Cloud, which is a change to the UniversalPrint csproj (the file L03 reads) and widens UniversalPrint's internals.
  - `CloudIppError`'s summary names `CloudIppClient`.
  - `CloudIppClientOptions` is meaningful only to the client.
  - Keeping all four types in one assembly keeps the exception and the enum next to their only producer.
- **D3: namespace `Datasec.Suite.UniversalPrint.Cloud` (E1), with one `using ...Ipp;` added to CC (E2) and one `using ...Cloud;` added to CT (E3).** It follows the src convention, which every src file follows. This is a change to the keep text, listed here. With namespace `.Ipp` kept, the six files would have been verbatim, but the src convention would have its first exception.
- **D4: CX09 also scans `<C>` (E3, a `ScannedFolders` field; an inline array would be 150 characters, over 140).** Without it, CX09 would no longer scan the client's own source for a hard-coded Microsoft host. The `>= 85` floor is kept verbatim; the new scope is 93.
- **D5: the cells stay in UniversalPrint.Tests (TP references CP).** This is Jobs.Tests' pattern for Jobs.Transport, and it means no copy of FakeIssuer, TestClock, Bench or Expect. The alternative, a new test project, needs about 400+ copied lines that were never compiled, plus its own csproj, lock file and slnx line.
- **D6: the new csproj mirrors Jobs.Transport's.** It has one ProjectReference, plus `InternalsVisibleTo` for UniversalPrint.Tests (26 of 26 src projects carry one; the cells use public members only, so it is convention, not need). It has no README, as Cards, Core and Logging have none at their root.
- **D7: the lock files are written by a plain `dotnet restore`, never by hand.** That is how they are produced here: the restore writes them, `.editorconfig` exempts them from the final newline, and CI then restores `--locked-mode`. Both results are pinned by sha256 (`CL fe1fb83e...`, `TL 147c7d32...`).
- **D8: words.py excludes the two lock files.** The `linux-x64`/`win-x64` pair counts as seat ids (2 measured hits). The sha256 pins in RULE 3 judge those two files instead.
- **D9: the commit message is rewritten (M1-M7)** to name the new library and why it exists. It passes `words.py` clean.

## Q-questions for Tuesday (each with a default)
- **Q1 Placement stamp.** Default: (i), the new library, as drafted. If (iii) Jobs.Transport is preferred for the cheaper future Server wiring, it needs a re-cut (cells in Jobs.Tests with copied helpers, and a README conflict).
- **Q2 Name.** Default: `Datasec.Suite.UniversalPrint.Cloud`. `.Transport` would mirror `Jobs.Transport` exactly; it changes RULE 2/3 and every sha256, so a re-probe would be needed.
- **Q3 README for the new library.** Default: none in this commit; it can come with the Server wiring kit.
- **Q4 Model.** Default: Opus, `BRIEF_SEAT_LEVEL=opus`. Reasons: model-routing.md line 93 (C3, security surface: bearer token and host allow-list), the project CLAUDE.md (every OXPd agent runs on the newest Opus), and models_latest.json `levels.opus` = `claude-opus-5-5`.
- **Q5 Hosted values (S2).** Default: Tuesday reads main 30bdb7c5's own push run for T, guards, skipped and unit/floor. The kit already writes `--rules 1225` (measured) and `--total T+26`.
- **Q6 Kit size.** 15321 B, over B3039C's 14 KB, because of the sha256 pins and the guard rows. Default: accept.

## UNMEASURED
- The hosted totals and guard counts at 30bdb7c5 (S2 is Tuesday's to fill). That the Server publish and the release-guard counts are unchanged is PREDICTED from the Server csproj being untouched; it was not run.
- The probe ran `-c Release` with the in-process runner (`-class`, `-method`). The seat's `dotnet test --project ... --filter-class` form is RELAYED from X462. The seat's Debug build through heavy.py was not run by the drafter.
- The whole-solution build and any test project other than UniversalPrint.Tests were not run, locally or hosted. Linux and Windows were not run (the probe was macOS arm64).
- Everything about the print service itself, as in B3039C: the Bearer form, the real host, the real answers.

## Outside the fences (disclosure)
- I wrote only my three files: the kit, `.measured` and this report.
- The kit's first sidecar was moved to `/private/tmp/claude-501/s/274960605286/scratchpad/b3045a/first.measured`, not deleted, after a wording fix changed its claim set.
- One edit went through a temporary file beside the kit (`<kit>.tmp`) and `os.replace`; no `.tmp` is left.
- All probes, logs, the tarball, the re-cut program (`tools/recut.py`) and the message file are under `/private/tmp/claude-501/s/274960605286/scratchpad/b3045a/`. The `git init` was in a scratch copy (`probe/repo4`) only.
- No write under `!CODING`: `<K>`, `mut.py` and the project cache were read only. The cache was a read-only restore fallback; `NUGET_PACKAGES` pointed to the scratchpad.
- No dotnet was run in the project tree. gh calls were `-X GET` only. No Azure, tenant, Graph, device, board, mail or Jira action. No stamp, launch or message.
- Two hook refusals during drafting, neither of which executed anything: a `$VAR/..` copy and an `rm -rf` through a variable; both were redone with literal scratch paths. A `git init` through a variable was refused once, then run with a literal scratch path.

DRAFTER B3045A: DONE
