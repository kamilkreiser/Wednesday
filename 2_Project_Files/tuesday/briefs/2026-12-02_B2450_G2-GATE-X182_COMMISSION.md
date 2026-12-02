# COMMISSION B2450 (Tuesday s361, 2026-12-02): G2 review of OXPd seat X182 (owed item 247: the test rigs load Kestrel with reload-on-change off; a census cell)

**You are an independent, READ-ONLY reviewer.** Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2450_verify/` (make it). Write two files there plus your scratch:
- `VERDICT.md`. Its LAST line is exactly `GATE B2450: <GO|GO WITH FINDINGS|NO GO> @ <first 7 hex of the head>`.
- `landing.txt`. It holds the PR title, base, head and a PR body in the form of the project's recent landings. Every CI or deploy sentence in it is taken from workflow lines you read at the head. It ends with the landing command `gh pr merge <n> --squash --match-head-commit <sha40>`.

Fences:
- No write in the project folder, on GitHub or on Jira (GETs only).
- No `cd`. Quote every path (it holds a `!`).
- Never read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/`. Every recursive search under the project carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`.
- No device contact, no Azure call.

Every finding carries FOUND, TESTED (its scope, and what you did NOT test) and HOW (the command, a positive control and a negative control). Severity is Blocker, Major, Minor or Info. Time box: about 60 minutes. Model: Opus (project `CLAUDE.md:7`, every agent on this project runs on the newest Opus). Tier G2 (`fleet/specs/model-routing.md` row G2): a tests-only change. This is round 1 of 2.

- Repo `datasecau/OXPd_2`; `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` for `gh api -X GET` only.
- Head: branch `b2431/x182-rigs-no-certificate-watch` = `0b6d96daf4b86f572ad2cd4bcc44d19400194a8c`, one commit on `eb3a3efcfdcaa5023b5ddb279b13367b1002a9e2`. Origin main is now `41a465f8c46001e39118b97ffcdba54fb92aa157`: pull request 125 landed X181's six Onboarding paths on top of eb3a3ef. Re-read both heads yourself. The head has 7 files, all under `tests/Datasec.Suite.Server.Tests/`:
  - 5 modified: `AgentRig.cs`, `CompositionRig.cs`, `HostRig.cs`, `PanelFakes.cs`, `SignInFakes.cs`;
  - 2 added: `CertificateWatch.cs`, `CertificateWatchCensusTests.cs`.
- The kit is the acceptance. Read it whole, with its two ANSWER files:
  - `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2431_SEAT-X182_oxpd2-247-rigs-no-certificate-watch.md`. Its THE GATE BRIEF is at line 219.
  - `..._B2431_ANSWER-1_x182-mutant-247-red.md`
  - `..._B2431_ANSWER-2_x182-lab-r07-red.md`
- The seat's STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-02_B2431_X182_STATUS.md`. Its FOR TUESDAY names what the gate reads. Its lane folder is `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2431-x182/`, which holds the logs; read it, never write it.

## What you do
1. **Diff.** Get the head, eb3a3ef and main 41a465f8 by `gh api -X GET .../tarball/<sha>` into your scratch. Diff eb3a3ef..head: exactly the 7 paths; any other path is a finding. Read every added line whole. Then check that main 41a465f8 changed no path under `tests/Datasec.Suite.Server.Tests/` or `src/Datasec.Suite.Server/` since eb3a3ef (`compare`).
2. **THE GATE BRIEF's questions** (kit line 219), each answered from the code:
   - Is any host in the test tree built without a rig, and so still watches? (`ServerHost.Build(` under `tests/`, at the head.)
   - Is any cell's `also` registered BEFORE `Off`?
   - Can the census be green with the watcher on? (The control row; red first.)
   - Did any path-form cell change colour?
   - Did any `src/` byte change?
3. **Run it** in scratch with the project's own toolchain (`'/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/dotnet/dotnet'`, 10.0.404):
   - Restore locked, with `-p:NuGetAudit=false`, offline from the machine cache. If the offline restore cannot complete, say so and read instead of running.
   - Run the Server test project at the head (count, Failed 0, CELL-WATCH lines) and the new census cell against eb3a3ef's rigs (red first: expect the five rig rows red, `Actual: 5`).
   - Run at least two of the kit's mutants in scratch.
   - Heavy rule: the project's heavy slots, read in the kit's HEAVY lines. One job at a time; load1 under 24. Seat X183 (OXPd) runs heavy jobs beside you: a slot wait is normal; never touch its lock.
4. **The two accepted deviations.** Read and judge, in your own words, whether each acceptance stands. Cite the log lines.
   - ANSWER-1: mutant `mSignInRigWatched`, red on CW01 plus a 247-class stall of `SignInCellTests.S13`.
   - ANSWER-2: the Lab red `PrintTests.R07` outside the lane.
5. **Hosted CI.** List the check runs on the head. Read `.github/workflows/ci.yml` at the head: what a PR runs (the OXPd repo expects 8 checks: CodeQL, Analyze x3, linux, rules, secret-scan, windows) and whether anything deploys on merge. Those lines go into landing.txt.

Name anything the seat did that its kit did not allow, and anything the kit asked for that is missing.
