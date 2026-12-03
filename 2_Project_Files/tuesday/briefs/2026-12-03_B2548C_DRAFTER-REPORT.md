STARTABLE: NO until lane X219's pull request lands (the kit owns X219's `src/Datasec.Suite.Onboarding/README.md`: stamp after X219 lands); then YES. Kit X229 is drafted; `stamp_check.py` rc 0 (96 claims, 96 measured).

## BLUF
1. **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_SEAT-X229_oxpd2-lab-credentialed-register.md` (+ `.measured`). The lab's `oxpd1 write ... --write RegisterSignInAgent --callback-device-key <key> --execute` runs the landed `Oxpd1CredentialedOnboarding` for the agent alone. The engine's dry run comes first. Only when no sign-in agent is listed does it issue a credential, register the agent carrying it, and read back. The hash is kept owner-only in the run folder and never printed. The add is entered in the lab's undo list.
2. **Size:** 11 paths (2 added, 9 modified, including 2 lock files). It adds 13 cases and 12 mutants (exact OLD/NEW in `mutants_x229.json`). It needs one G1 gate on Opus.
3. **It does NOT, by itself, stop X228's calls being refused.** Two more pieces are needed (G-A and G-B below). The commission's goal needs all three.

## Facts re-measured (instruments)
- **Main:** `7618be4a` (`gh api git/ref`, 16:13). X219's head `e5b8d5da` is ahead_by 1 and behind_by 0, and touches `Onboarding/Oxpd1CredentialedOnboarding.cs`, `README.md` and `CredentialedOnboardingTests.cs` (`compare`). **Intersection with this kit: `src/Datasec.Suite.Onboarding/README.md`.** I printed the X219 partition with `grep -o` over every 12-03 SEAT kit.
- **The landed run is unreachable:** it is `internal` (`Oxpd1CredentialedOnboarding.cs:35`). The only grant is to `Onboarding.Tests` (csproj `:3`), and QC09 pins the types non-public.
- **The lab's B02 cell would go red on any grant line** (`BoundaryTests.cs:28`: any `src` csproj but the lab's that names `Datasec.Suite.Lab`). So the kit narrows B02 by program and adds B04 (Q-C2).
- **The VM's server cannot open its secret store:** `compose.json` holds 0 `Secrets__` keys (control `Suite__HostName` 1), and `deploy/` and `packaging/` hold 0 files with them. `ServerHost.cs:82` reads `Secrets`, and `LocalSecretStore.cs:68` refuses a blank root. So a well-formed Basic value would get 503 (`AgentRoute.cs:16`-`:17`, DERIVED).
- The engine marks every row `NotTried` before it reads (`Oxpd1Onboarder.cs:44`) and returns RefusedForeignAgent at `:56`. The undo list counts an entry as owed when `Applied != No` (`LabFiles.cs:505`).
- **Prototype:** both apply programs ran over a copy of BASE and over BASE plus X219's README. Every OLD text occurs once, and the 8 sha256 values are in the kit. `mutants_c3.py --list`: `LIST: 12 mutants, 1 suites, 7 cells`. **No build, compile, test or restore was run.** The kit's Compile FIRST step makes a compile error a STOP.

## D-decisions (Tuesday's defaults; each is a Q in the kit)
- **D1:** add `InternalsVisibleTo Datasec.Suite.Lab`. This is the first grant to a non-test assembly (all 33 existing grants name `.Tests`, by `grep`).
- **D2:** the lab references Onboarding.
- **D3:** add the flag.
- **D4:** a new file with the run, the undo port and the hash store.
- **D5:** an `UndoList.Enter` overload.
- **D6:** README updates.
- **D7:** B02 narrowed, and B04 added.
- **D8:** cells CR01 to CR07.

## Questions for Tuesday (each with its default)
- **Q-C0 (stop-class):** Is gate B2392 F5's "needs his word" met for a lab flag? Default: yes. The lane writes to no device, and the device run falls under his 2026-11-27 M577 grant, which names sign-in agents.
- **Q-C1:** Should the grant go to the lab tool by `InternalsVisibleTo`? Default: yes. The alternatives are a `public` run type, or the lab re-composing the public parts.
- **Q-C2:** May the landed cell B02 change? Default: yes, by program.
- **Q-C3:** Should the run cover the agent alone? Default: yes.
- **Q-C4:** Should the hash stay in the run folder only? Default: yes.
- **Q-C5:** Exit code 14 for ForeignAgent? Default: yes.
- **X228 interaction:** X228's default Q2 keeps an agent with no credential on the M577. A later credentialed run would then end `RefusedForeignAgent` (exit 14). Default: X228 takes its Q1 b (hold D3 for this flag), or the credentialed run first undoes X228's A1.
- **G-A (a packaging lane, not drafted):** give the VM's server a working local secret store. That means `Secrets__RootFolder`, `Secrets__Partition` and `Secrets__KeyFilePath` in `compose.json`, plus a key file on the data disk made at boot. It is in `oxpd2-dev-rg`, under his 15:59:23 grant. Default: commission it with X226's next deploy.
- **G-B (a server lane, not drafted):** carry the lab's hash into that store. Default: a Server executable verb that `Put`s one hash under `oxpd1/callback-hashes/`, run on the VM by run-command. The hash is a verifier, not a credential.

## NEEDS KAM
NEEDS KAM (default yes): for the lab M577 only, the callback credential is issued on the lab Mac, and only its hash is carried to the Azure test server. The design has the server issue and keep it (`02_architecture.md:367` C4, `:378` C15), but the Azure server cannot reach the printer. Default: yes for the lab printer; the shipped design stays as written.
Question: May the lab Mac issue the M577's callback credential and send only its hash to the Azure test server?

## UNMEASURED
- Whether the M577 sends the Basic credential, and when.
- The exact masked form of `networkCredentials` in the client log. CR01 marks it PREDICTED.
- Whether the frozen C# compiles under `TreatWarningsAsErrors`.
- Whether `Oxpd1Stub` answers the CA and button reads with the plan fields CR01 needs. The kit says to stop rather than edit the stub, which X222 owns.

## Outside the fences
- I made no write in any project. I used git and `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- I wrote only this report, the kit, its sidecar, and scratch under `fleet/state/s371/d2548C/`: `base`, `proto`, `proto219`, `seat-tools`, and a `_quarantine_2026-12-03` holding the first sidecar skeleton.
- No Azure, device or tenant call. No credential was read or printed.

DONE B2548C: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_SEAT-X229_oxpd2-lab-credentialed-register.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_SEAT-X229_oxpd2-lab-credentialed-register.md.measured /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_DRAFTER-REPORT.md
