STARTABLE: YES

# B2431 drafter report: seat X182, owed item 247, the five Server test rigs stop running Kestrel's certificate file watcher

Read-only drafter (Opus) for Tuesday s359, commission B2431. Clocks by `date`: first `09:25:20 AEDT`, before writing the kit `09:35:08`, after stamp_check `09:40:31` (Wed 2 Dec 2026). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s359/d2431/`.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2431_SEAT-X182_oxpd2-247-rigs-no-certificate-watch.md` (283 lines). Its `.measured` sidecar is beside it; `stamp_check.py` exits 0 (113 claims, 113 measured; output `stamp_check.out` in scratch). Seat tools: `.../fleet/state/s359/d2431/seat-tools/`.

## BLUF
- **The real form is reload-off for the Kestrel section, MEASURED; the in-memory form is not needed.** The framework is ASP.NET Core `10.0.15` (build `+8e0f8ed2...`, read from the project's own Kestrel dll; no lock file pins it, it is a `FrameworkReference`). Its source at that commit (dotnet/dotnet VMR, `src/aspnetcore/src/Servers/Kestrel/Core/src/KestrelServerOptions.cs:475-488`, `src/DefaultBuilder/src/WebHost.cs:250`, `KestrelConfigurationLoader.cs:439/:505`) makes the watcher only when `reloadOnChange` is true. The web defaults pass true, and a later `Configure(section, reloadOnChange: false)` replaces that loader.
- **A scratch app proved it** (project dotnet, macOS, six runs). With the rigs' argument shape and the rigs' `replace`-seam position:
  - default: `watcher present`, 5 watcher log records;
  - reload-off: `watcher null`, 0 records, https still served from the file certificate.
  - The process-wide AppContext switch also works, but it is rejected (D2: no in-process control row).
- **The kit has 7 frozen files**, all under `tests/Datasec.Suite.Server.Tests/`:
  - the helper `CertificateWatch.Off`;
  - one added line in each of the 5 rigs, the first statement of each `ServerHost.Build` callback;
  - the census cell CW01: 5 rig rows plus a `control` row that turns reload back on.
- **No `src/` byte and no argument list change.** Every path-form cell keeps its arguments.
- **Compiled on a scratch copy:** the head, BASE plus the census file alone (for red-first), and all 6 mutants. Each printed `0 Warning(s) 0 Error(s)`. No project test was RUN.
- **Partition is MEASURED:** 0 overlaps with X178 (pushed `df6a6532`), X179 (`fc124b09`), X180 (`2108b630`) and X181 (kit B2422A paths). The controls fired. No STOP.

## Facts re-measured (instrument)
- Origin main `fdba40d7811ac911dcfb7a8e3bc0e65a2b1a5896` (PR 121), open PRs 0, `matching-refs/heads/b2431` 0 (`gh api -X GET`, 09:25).
- Five `Certificate:Path=` lines at the commission's pointers (`grep -n` at `fdba40d7`).
  - `Certificate__Path` 0; `Certificate:KeyPath` 5 (control).
  - No cell names the path form itself.
  - Path-form USERS through `FileTlsArgs`: W05 `twosources`, W06, W07, W08, W10, W11, A07, HC02 `composition` (kit FACTS 3).
- HC02 (`HostCensusTests.cs:92`, providers at `:96`) is the only cell of the "configuration providers" form. No cell names `reloadConfigOnChange`, `KestrelServerOptions`, `ConfigurationLoader` or `Providers.` (outside the rigs' argument lines and HC02).
- The census, using the indented pattern with column-1 at 0:
  - BASE 288 cases, head 294 (+6).
  - Control: `3c9c112f` gives 277, which equals X177's measured `Total: 277`.
- The five BASE blobs: `git hash-object` form equals `gh api contents .sha`; both A paths read 404.
- Lane tool on a scratch git rig:
  - check before `FAIL 7`
  - `DRY-RUN ... 2 would be added, 5 would be replaced`
  - `APPLIED ... 2 added, 5 replaced`
  - `PASS (7 files)`
  - re-apply `REFUSED 8`
  - check-range `FAIL 7`
  - `5 files changed, 5 insertions(+)`
  - `SELF: 7 of 7 equal`
- Other tools:
  - mutants: `LIST: 6 mutants, 1 suites, 1 cells`, with each apply and undo `equal True`;
  - words: `WORDS: clean (8 files)` and `CONTROL FIRED: 13 of 13`;
  - five tools are `cmp`-equal to X178's, and `census247.py`/`stall_probe.py` are `cmp`-equal to X177's.

## D-decisions (Tuesday's; defaults in the kit)
- D1/Q2: form 1, reload-off per host, through the `replace` seam.
- D2: no AppContext switch.
- D3: `Off` is called first in each callback, so a cell's `also` can override it.
- D4/Q3: the census reads the watcher's own Debug/Trace log lines through the rigs' `LogCapture`. It uses no reflection, because the watcher field is private and `ReloadOnChange` is internal.
- D5/Q4: the cell goes in a new file; HC02 is untouched.
- D6: all files are frozen.

## Q for Tuesday (default in brackets)
- Q1: model and gate [Opus by project `CLAUDE.md:7`, which overrides L6 at `model-routing.md:85`; G2 at `:109` on Opus 5.5].
- Q2: form [reload-off seam].
- Q3: census by log lines [yes].
- Q4: one commit, new cell file [yes].
- Q5: reds [both classes by signature]:
  - 247 at BASE is EXPECTED evidence; at the head it is a STOP.
  - A mutant DIFFER whose only extra red is a 247-class cell is a STOP question.
  - 204 is recorded.
- Q6: names and window [X182; READY at Step 0 + 330; push by Step 0 + 240].
- **For the stamp:** BASE moves when X179/X180 land. S2 must re-print main, the 5 blobs and the hosted numbers. The head expects `--total` = S2 + 6 and `--rules` = S2 + 2.

## UNMEASURED / NOT RUN
- **No test of the project was run by the drafter, so these are PREDICTED:**
  - red-first: 5 rows red, `control` green;
  - head `Total: 294`;
  - the mutants MATCH;
  - 0 CELL-WATCH lines in 12 load rounds.
- The xunit failure wording for CW01 is UNMEASURED.
- The load control's power is limited (DERIVED). At X177's BASE rate of 2/12, 12 clean rounds happen by chance with probability 0.11. The kit says so.
- Linux: the probe and the red-first run are macOS only; hosted linux is the only linux read.
- `heavy-slots` and the hosted numbers for `fdba40d7` were not read by me (RELAYED from X178's S2).
- `hosted3.py`, `census247.py` and `stall_probe.py` were not run.

## Chain inputs
Every step's inputs are produced by an earlier step or exist at BASE (kit table CHAIN INPUTS, Steps 0 to 9). The red-first census file comes from `<lane>/gate` (Step 1). The load control uses the head built at Step 5.

## Outside the fences (disclosure)
- **Reads outside the project:**
  - `curl` GETs of six public dotnet/dotnet source files from `raw.githubusercontent.com` (framework source, not a project host), saved in `scratch/aspnet/`;
  - `strings` on the project's dotnet Kestrel dll (read only).
- **Scratch builds under `.../d2431/` only.** The project's `.tools/dotnet` binary was used. The project's `.tools/nuget-packages` was used as a read-only NuGet fallback folder (empty sources, proxy to 127.0.0.1:9).
  - The first three builds started at load1 4.66, 4.34 and 3.80.
  - The red-first restore and build (about 09:32) had no uptime print of their own. The next print, at 09:35, read 20.35, after they had ended.
- **The scratch probe app** bound 127.0.0.1:0 and GET itself over loopback.
- **openssl made a throwaway synthetic EC key and certificate** in `scratch/probe/cert/` (CN=localhost, 2 days).
- **A scratch git rig** used `init`/`add`/`commit` with `-c user.*` in scratch only. Nothing was written to any project repo or folder.
- **Project reads:**
  - `ls` of `.tools/` and `shared/`;
  - X177 STATUS;
  - kits X178 and X181;
  - project `CLAUDE.md` lines;
  - a `grep` for the BACKLOG item 247 line.
- I did not open `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` beyond `GH_CONFIG_DIR`. I made no Jira call and sent no mail. There was no lock, no heavy slot and no test run.
