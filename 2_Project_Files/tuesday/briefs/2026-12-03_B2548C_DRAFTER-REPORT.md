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

## RE-EXAMINED (after Tuesday's message, 2026-12-03 16:3x; cards read by `decision_queue.sh show <id>` into the session scratchpad)
**My earlier premise, "the Azure server cannot reach the printer", had no source. It is withdrawn.** The correct statement: no server-to-printer path is configured today, but every part of one is either built or measured.

**1. Can the design's path work in the lab?** In the design, the server issues and keeps the credential (`02_architecture.md:367` C4, `:378` C15). The hops from the VM's server to the M577:
| Hop | State | Source |
|---|---|---|
| The server calls OXPd 1.x from code (an engine caller in the Server) | **NOT BUILT.** The Server references neither Onboarding nor the lab (B01; FACT 1). | MEASURED (csproj reads) |
| Server on VM -> azbridge on VM (`-L` to a server-to-lab hybrid connection) | **NOT CONFIGURED**: "Only the printer-to-server direction is configured here" | MEASURED, `deploy/azure/site/azbridge/README.md:3`-`:4` |
| Azure Relay, VM -> Mac, carrying TLS | MEASURED in the OTHER direction only: `lab-to-server`, TLS handshake through it, 2963 bytes | RELAYED, X159 STATUS (`2026-12-01_B2375_X159_STATUS.md:131`, `:150`). **UNMEASURED server-to-lab.** The card says "Not measured yet: Azure Relay's delay and encryption on the callback". |
| Mac -> M577 `:7627` through a plain forwarder, TLS end to end, OXPd accepted | MEASURED | RELAYED, card datasec-oxpd-printer-callback-measured-1127 (ruled a), X88 STATUS (`2026-11-27_B2171_SEAT-X88_STATUS.md:29`, `:141`, `:167`) |
| The printer's admin password reachable by the server | **NOT so today.** The 11-27 printer grant says "Admin credential only from TUESDAY/4_Credentials/.env by name" (`EXPIRING-GRANTS.md:18`). | MEASURED (`grep -o`) |
| The server's store holds the hash | **NOT so today** (G-A) | MEASURED (`compose.json` 0 `Secrets__`) |

**Verdict:** the design path can work in the lab, but it costs more than kit X229:
- a second hybrid connection and both azbridge ends (Azure, inside the 15:59 grant);
- a Server-side caller of `Oxpd1CredentialedOnboarding`. That is a G1 lane in `src/Datasec.Suite.Server/`, and it needs an admin surface the server lacks (C16 is not built), or a server verb run on the VM;
- the M577 admin password moved into the vault, against the grant's ".env by name";
- G-A.

The lab path (X229) needs X229, G-A and G-B. **Default unchanged: the lab path now, the design path later.**

**2. Should G-A use oxpd2-mock-kv? Yes, for the store's KEY.**
- Card datasec-oxpd-n2-secrets-writer-1130 is ruled a: the agent login holds Key Vault Secrets Officer on oxpd2-mock-kv only, delivered by X129.
- The secret store has no Key Vault provider (`src/Datasec.Suite.Secrets/README.md:159`, MEASURED). So the store stays local, and its 32-byte key comes from the vault.
- Revised G-A:
  - a vault secret `secret-store-key`, written by the agent login;
  - added to boot.sh's closed list of staged names (`packaging/linux/README.md:90`) and staged read-only into `/run/datasec-suite/kv`, mounted at `/run/secrets/suite`;
  - in `compose.json`, `Secrets__KeyFilePath` set to that staged file, `Secrets__RootFolder` under `/var/lib/datasec-suite/server`, and `Secrets__Partition` set.
  - The key never sits on the data disk.
- Revised G-B: the lab writes the hash as a vault secret in oxpd2-mock-kv (allowed by the same ruling), and the server puts it into its store at start. That import is server code and is not built.

**3. NEEDS KAM, redone. The old line is withdrawn.** It stays as a question, with its premise now sourced:
NEEDS KAM (default a): (a) For the lab M577 only, the lab Mac issues the callback credential, and only its hash goes into oxpd2-mock-kv for the Azure test server. (b) Alternatively, the server issues it as the design says: this needs a new Relay connection from the server to the lab, which is buildable but UNMEASURED, and the M577 admin password moved into the vault, which today lives only in the coordinator's `.env` by his 11-27 grant.
Question: For the lab printer, should the Mac issue the credential and send only its hash to the vault (a), or should the server issue it with the printer's admin password moved into Azure (b)?

**Kit change (wording only; no decision, path, cell or mutant changed):** in THE AUTHORITY's "What this lane can and cannot give X228" bullet, I replaced the clause `the VM's server cannot reach the printer to issue one itself (the lab's azbridge carries lab-to-server only, kit X227's recipe, RELAYED),` with a sourced statement. It now says no server-to-printer path is configured (`deploy/azure/site/azbridge/README.md:3`-`:4`), the M577 accepts OXPd calls through a forwarder (X88, RELAYED), and the leg is buildable but not built or measured. Before-copies are in `fleet/state/s371/d2548C/_quarantine_2026-12-03/`. `stamp_check.py` still rc 0 (96 of 96).

DONE B2548C: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_SEAT-X229_oxpd2-lab-credentialed-register.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_SEAT-X229_oxpd2-lab-credentialed-register.md.measured /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2548C_DRAFTER-REPORT.md
