STARTABLE: NO for kit X233 (S-RUN) until seat X232 is relaunched and READY with its G1 read GO, and the amended X228 is READY with `agent skipped` and `agents 0`; the tool's gate enforces both. Its tool `srun2558.py` is built and proven against its own fake az only: NEVER RUN ON AZURE, never run against a real docker or device. The X228 addendum is ready to apply now: 22 OLD/NEW edits, each OLD measured exactly once.

## BLUF
1. **Kit X233** (`2026-12-03_B2558_SEAT-X233_oxpd2-m577-credentialed-onboarding.md`, with its `.measured`) runs S-RUN through a NEW small tool, `srun2558.py`. The tool is sha256 `8a8ad297f5001d9a0141f7379555da4027b74234b2f50644cd4b5f5fb7587e72`, 1602 lines, and loads only `dep2339.py` by its pin (`d6b09c23...`).
   - **Why a new tool and not an `az2552.py` lane:** `az2552.py`'s source changed at 20:26:47 while I was drafting. It is now `6bed253a...`, not Stamp S8's `755454e2...`: an ADDENDUM-1 fixing X232's `ja` control. That pin is still moving.
   - **The order on the VM:** first ONE state read (`jd`). Its F-5 line, whether the database's data folder is on the data disk, is recorded and never a stop. Then:
     - `sput`: stop the server, then `secret-put oxpd1/admin/m577` from the boot's staged vault copy;
     - `od1`: the dry run. This is the agent-list read: it passes only on `Planned ... agent WouldWrite`, and exit 14 means a foreign agent: STOP, never removed;
     - `ox`: `--execute`, ONE `RegisterSignInAgent`;
     - `od2`: the read after. It passes only on `PresentBefore`, exit 10;
     - `srv-start`, then `ja` must read 401.
   - **Runs on this Mac:** R2 (`lab-to-site`) during the verbs, then AZ1 (X227's `<mac>:443` recipe) for **K2**, his Sign In press.
   - **What was run against the fake:**
     - selftest `SELFTEST: 52 of 52 PASS`;
     - `DRYRUN fire: PASS (30 of 30 checks)`;
     - `DRYRUN refuse: PASS (127 of 127 checks)`;
     - the real az first on PATH is refused with exit 4, and nothing is made;
     - mutants `12 of 13 KILLED`. The 13th is equivalent: a second guard refuses the same entry.
2. **The X228 addendum** (`2026-12-03_B2558_X228_ADDENDUM.md`) has 22 OLD/NEW edits. They remove A1 and K2 and add **R-AG**: the lab's own `GetAuthenticationAgentRecords` read, PREDICTED 0, which is S-RUN's independent precondition.
   - The applied copy is `8cec7feb...`, 76 lines.
   - Its new sidecar passes `stamp_check` with 18 of 18 claims measured.
3. **Friday order:** X232 relaunch (tonight) → X227 → X228 amended (**K1**) → S-RUN (**K2**). He still makes two taps, but at **two moments**, about 45 to 75 minutes apart (ESTIMATE). Making them one sitting is Q-B3.

## Facts (instruments; OXPd origin main `86a7a2f13df587f4852a81c0a2300ab05f8b4a54`, open pull requests 0, by `gh api -X GET` at 20:20:24; source read by `git show 86a7a2f1:<path>` in seat X226's clone, whose HEAD is `86a7a2f1`; line numbers by `grep -n`)

### The server's verbs
- **Program.cs:**
  - `if (Oxpd1OnboardAgentVerb.IsVerb(args))` is `Program.cs:7`.
  - It runs the verb at `:9`.
  - The Dockerfile's entry point, `ENTRYPOINT ["dotnet", "Datasec.Suite.Server.dll"]`, is `packaging/linux/Dockerfile:9`.
  - So `docker run <image> <verb>` runs the verb. This is DERIVED.
- **The verb file (`Oxpd1/Oxpd1OnboardAgentVerb.cs`):**
  - It reads environment variables only (`:72`).
  - `secret-put` accepts only names under `oxpd1/admin/` (`:134`) and prints `secret-put: stored <name>` (`:176`).
  - `oxpd1-onboard-agent` takes four options and the `--execute` flag (`:199`).
  - The agent's service is `https://<Suite:HostName>/oxpd1/agents/authentication` (`:261`).
  - The run is over the table entry's serial (`:264`), and its one line is built at `:274`.
  - Exit codes: `Done 0` `:32`, `Usage 2` `:35`, `Failed 8` `:38`, `AgentPresent 10` `:41`, `ForeignAgent 14` `:44`.
- **The exact verb lines**, from the cells at `tests/Datasec.Suite.Server.Tests/Oxpd1OnboardAgentVerbTests.cs` (runs against a fake port; NEVER RUN on a device):
  - `:53` `Onboarded (executed); agent Written; callback credential Kept`
  - `:94` `RefusedForeignAgent (not executed); agent NotTried; ...`
  - `:109` `Planned (not executed); agent PresentBefore; ...`
  - `:124` `Planned (not executed); agent WouldWrite; ...`
  - `:218` `secret-put: stored ...`
- **The server is stopped while a verb runs:** "so the host is stopped while a verb runs" (`src/Datasec.Suite.Server/README.md:416`-`:417`).

### Onboarding and the store
- **Onboarding README:**
  - O2: the CA, agent and button listings are read first (`:68`).
  - O3: any other listed agent gives `RefusedForeignAgent`, "in a dry run too" (`:69`).
  - O7: the listings are read back (`:73`).
  - C2: no credential is given to a listed agent (`:96`).
  - C5: the Kept and Forgotten cases (`:99`).
  - Re-issuing a credential to a listed agent (a rotation) is not built (`:129`).
  - How the device presents Basic is UNMEASURED (`:132`).
  - The heading at `:87` is now "(internal; the server's operator verb)". Kit X228 line 7 still quotes the `7618be4a` heading "no entry point". E3 fixes it.
- **The store:**
  - It keeps `records/<sha256>.record` (`src/Datasec.Suite.Secrets/README.md:54`), with the name in clear (`:57`).
  - The callback hash's name is `oxpd1/callback-hashes/` plus the SHA-256 of the serial (`SecretStoreCallbackHashStore.cs:18`, `:58`).
  - So the hash can be proved by name only. The script prints `SERIAL-HASH-MATCH yes|no` and never the hex.
- **The `ja` control's shape:** Basic must hold a device key (`Oxpd1CallbackCredentials.cs:68`) and a password of exactly 43 base64url characters (`:36`, `:128`; read at `:136`).
  - The tool's synthetic value `x233-synthetic` + 43 characters has that shape, so the route reaches the store.
  - X232's first `ja` had a 19-character password and failed this check. That was its 20:25 STOP (RELAYED, X232 STATUS last line).

### Packaging, the VM and the device
- **Packaging:**
  - compose `user` is `compose.json:6`; `read_only` is `:7`; the two volumes are `:12` and `:13`.
  - The boot's compose project is `datasec-suite` (`boot.sh:272`).
  - `SUITE_HOST_NAME` is `main.bicep:421`.
- **The device's last agent list was empty.** The 2026-11-24 read answered `<GetAuthenticationAgentRecordsResult ... />`, and the test agent was unregistered within about 25 s (`Briefs/2026-11-24_B2044_STATUS.md:117`, `:124`, `:27`; RELAYED).
  - Since then, no STATUS records an executed `RegisterSignInAgent`. The files holding that name are B2011, B2021, B2044, B2048 and B2091, all dated 11-23 to 11-25, out of 284 STATUS files.
- **The admin password's attempt limit:** "Five failed attempts lock the device's admin account" (lab README `:35`). The kit never re-runs a device call that was refused.

### Seat and tool state
- **X232 is STOPPED.** At 20:25:03 it ended `STOPPED: NEEDS TUESDAY precheck-b FAIL at ja-1 (agent route 401, not 503) ...`. It made 0 Azure writes and was logged out (MEASURED, `tail` of its STATUS).
  - Its pane `Datasec/OXPd2-X232` is still live (tmux at 20:46:25). S-RUN's gate refuses while it is.
  - Its lane copy of `az2552.py` is `755454e2...`; the source is now `6bed253a...`, which is ADDENDUM-1 (MEASURED by `shasum` and `diff`).
- **Gate B2557 F-5** is a read owed before X228 relies on stored data (RELAYED, VERDICT). S-RUN's `jd` makes it, but S-RUN uses no database, so it is recorded, not a stop.
- **Grant row 18** (`EXPIRING-GRANTS.md:18`, `awk`) allows the import "into that server's own secret store under oxpd1/admin/m577" and its removal "when this grant ends". No verb deletes a store record (Q-B6).
- **Port 443:**
  - `lsof -nP -iTCP:443 -sTCP:LISTEN` printed nothing, rc 1, at 20:40:37.
  - A scan of today's and yesterday's SEAT kits for `:443` hits X211, X213, X214, X218, X226, X227, X228, X232 and X233. Of these, X227, X228 and X233 each bind `<mac>:443` in turn, never at the same time.
- **Model:** `claude-opus-5-5` (`models_latest.json:17`). G1 is `fleet/specs/model-routing.md:108`. Opus by `<project>/CLAUDE.md:7`.

## The tool's proofs (all against its FAKE az, in `<d>` = `fleet/state/s372/d2558`)
- **The fake.** Its run-command runs each script under macOS `/bin/sh`, with shims for `docker`, `stat`, `findmnt`, `mountpoint`, `ss` and `curl`. The fake docker models the two verbs, the store's records and the device's agent list.
- **Selftest and list:**
  - `selftest-final.out`: `SELFTEST: 52 of 52 PASS`.
  - `list.out`: `LIST: 27 entries, 5 write entries (sput, od1, ox, od2, srv-start), 1 probe, 13 refused entries, 0 entries off their form, 8 of 8 scripts on their pins`.
- **Fire dryrun:** `dryrun-fire3.out`, 30 of 30. The final checks are:
  - the device lists exactly this lane's agent, with its service on `printsuite.mock.datasec-rd.com`;
  - the serial and the admin value are in no saved answer or argv (control: the secret NAME is);
  - BOARD and UNDO name the agent.
- **Refuse dryrun:** `dryrun-refuse3.out`, 127 of 127. Every refusal sends nothing.
  - Order:
    - a read before the boundary probe → 5;
    - `sput` before the state and site judges, `od1` before `sput`, `ox` before `drycheck`, and `srv-start` before `sput` → 3 each;
    - 9 refused entries, a reused label, a second `sput` and a second agent id → 3 each.
  - A foreign agent: `drycheck` exits 1 and says "Never remove an agent without Tuesday". `ox` is then refused, `srv-start` is allowed, and the device and store are unchanged.
  - The disk not mounted: `statecheck` exits 1 and `sput` is refused.
  - F-5 NO: recorded, and `statecheck` still passes.
  - A verb that echoes the serial: the VM's mask replaces it, and `drycheck` fails.
  - A raw serial in the answer: the tool masks it and exits 9.
  - The device dropping the agent: `aftercheck` exits 1.
  - No hash stored: `execcheck` exits 1 and `od2` is refused.
  - A user identity → 5. X228 READY with an agent, or not READY → gate exit 7.
- **Real az:** with the real az first on PATH, `dryrun` exits 4 and no folder is made (`dryrun-realaz2.out`).
- **Mutants** (`mutants.out`, runner `mutants_srun2558.py`): **12 of 13 KILLED**, and the control passes. m13 ("refused entries sent") SURVIVED because it is an equivalent mutant: the next line refuses any kind not in `RUN_KINDS`, which includes `refused`, also with exit 3.
- **Stale files:** `_stale/fake-before-final-FAKE_AZ` and the `_stale/dryrun-*` files predate the last fake change. **At the stamp, make a fresh fake with the stamped tool's `fakeaz <new folder>`.** The old fake fails two of the refuse checks.
- `stamp_check.py <kit>` exits 0: `113 claims, 113 measured`. The sidecar was written by `<d>/tools/fill.py`:
  - most lines count the literal in the fire or refuse output, the list output, the tool source, the `86a7a2f1` texts or the sibling kits;
  - 11 lines were measured by hand (the overrides in fill.py);
  - the rest are prose fragments, which the sidecar names as such.
  - Tuesday should spot-check five.

## The chain (each input exists at BASE or comes from an earlier step)
| Kit X233 step | Inputs | Made by |
|---|---|---|
| 4 `jd`, statecheck | X232's V-b and R1 on the VM; the server on `86a7a2f13df5` | X232 (relaunch), X226 |
| 5 R2 | `<AZB>` and the lab certificate PATH; R0's Listener row | BASE (X145), X231 |
| 6 `sput` | the staged `oxpd-m577-admin-password` (V-a then V-b); records `state`, `site-up` | X231, X232; Steps 4 and 5 |
| 7 `od1` | the store's `oxpd1/admin/m577`; the device entry; 7627 forwarded; `agent.json` | Step 6; X232; Step 5; Step 3 |
| 8 `ox` | record `dry` | Step 7 |
| 9 `od2` | record `exec` | Step 8 |
| 10 `srv-start`, `ja` | `attempt-sput.json`; the mock root's public certificate | Step 6; BASE |
| 12 AZ1, K2 | X227's recipe; DNS `printsuite` → `192.168.20.220` (X226); the agent on the device | X227, X226, Step 8 |

## D-decisions (Tuesday's defaults)
- **D-1:** a new small tool on `dep2339.py`'s pin, not a lane of `az2552.py`. That pin moved during drafting, and the new tool needs none of its writes.
- **D-2:** the agent-list read comes in two layers.
  - X228's R-AG, on the Mac, runs before S-RUN starts.
  - S-RUN's `od1` is the engine's own read, and it must come after `sput`, because the client reads the admin password from the store.
  - So the commission's "(1) the agent list before (2)" is met by R-AG, plus `jd` for the VM.
- **D-3:** the hash is proved by name only. A record's clear name is compared with the device entry on the VM.
- **D-4:** the serial is read on the VM from the server container's own environment and never put on az's argv. That is stronger than X232's Q4.
- **D-5:** F-5 is recorded and not a stop, because S-RUN uses no database.

## Questions for Tuesday (each with its default)
- **Q-B1 (STOP-CLASS): adopt the X228 addendum, R-AG included.** Default: yes. Apply E1 to E22, or adopt the applied copy, then the new sidecar, then stamp. Alternative: no R-AG. S-RUN's REFUSE line would then drop `agents 0`, and `od1` alone reads the list.
- **Q-B2 (STOP-CLASS): kit X233's Q1 to Q3.** Defaults: Q1 a (one-off host-network containers, the server stopped from `sput` to `srv-start`), Q2 a (R-AG and `od1`), Q3 a (keep the agent; undo owed).
- **Q-B3: one sitting or two moments for his taps.** Default: two moments (K1 in X228, K2 in S-RUN). Alternative: both taps at S-RUN's Step 12. AZ1 is up there and the button's target is our server too, so that is one sitting. This needs a small edit of E9 and E12 and of kit X233 Step 12, which I can draft.
- **Q-B4: X232 first.** S-RUN cannot be stamped until X232 is relaunched on the ADDENDUM-1 tool and READY, and its G1 read is GO. Default: if X232 is not READY before his Friday window, X227 and X228 still run Friday, and S-RUN moves to his next window. K2 then waits, and K1 is still measured.
- **Q-B5: the stamp's tool check.** Re-run `--selftest`, `list` and both dryruns with a FRESH `fakeaz` folder first on PATH, and the real-az refusal. Optionally re-run `mutants_srun2558.py` (about 8 minutes). Default: yes, with Stamp S8 set to the sha above.
- **Q-B6: the grant row 18 removal path.** The store has no delete verb, and the hash record cannot be deleted either. Default: a code card after Friday (a `secret-delete` verb under `oxpd1/`, or a records-folder move by root), named in kit X233's UNDO. Not before Friday.

## NEEDS KAM
None as a choice. His hands are needed twice, and both are actions on the card he already ruled ("two taps"):
- K1: tap `Datasec X228` in X228;
- K2: press Sign In in S-RUN.

What changes for him is timing. The two taps are about 45 to 75 minutes apart (ESTIMATE). Tuesday tells him the window must cover both, or offers Q-B3.

## UNMEASURED
- **Never run for real:** every script on Ubuntu, and every docker command (`docker compose ... stop|start server`, `docker run --pull never --network host --read-only --env-file`, `docker exec ... stat`, `docker inspect -f '{{json .Config.Env}}'`).
- **Both verbs on a device:** the M577's answers to the three listings. A CA list over 64 entries, or an entry not in its form, ends `RefusedUnreadable` (Onboarding README Limits).
- **Inside the images:** whether `stat` exists in the database and server images. If not, the F-5 line reads UNMEASURED.
- **The store:** whether `/var/lib/datasec-suite/server` meets its parent-folder rule.
- **Timing:**
  - how long the server takes to answer after `compose start` (the tool allows 5 reads a minute apart);
  - S-RUN's duration (ESTIMATE about 75 to 110 minutes with K2).
- **K2:**
  - whether the M577 uses our agent at Sign In; its sign-in method setting may select another (X228's Q4, moved here);
  - how it presents the callback Basic credential (Onboarding README `:132`).
- **The relay:** azbridge's `-R` form on 0.16.1 (X232 measures it).
- **Billing:** AZ1's cost on `lab-to-server` (ESTIMATE about A$0).
- **Certificates:** the lab principal's certificate ends 2026-12-30 (RELAYED, `CLARIFICATIONS.md:2212`).

## Resource and cost lines for Tuesday's board (from the kit; posted only after each judge PASSES)
- `OXPd mock client: the server container stopped, and the M577 admin password imported from the boot's staged vault copy into the server's own secret store as oxpd1/admin/m577 by one one-off container (the value never printed); A$0`
- `OXPd lab: ONE sign-in agent 'Datasec X233 agent' (id <first 8>...) registered on the M577 by the server's credentialed onboarding, its service https://printsuite.mock.datasec-rd.com/oxpd1/agents/authentication, its callback credential's hash kept in the server's store; A$0`
- `OXPd mock client: the server container started again (compose start); A$0`
- `OXPd lab: azbridge on the lab Mac listened on lab-to-site for <minutes> minutes (A$0.019/h RELAYED), then stopped`
- `OXPd lab: azbridge on the lab Mac forwarded <mac>:443 to lab-to-server for <minutes> minutes for the Sign In press, then stopped; about A$0`
- **New in S-RUN: A$0 a month, plus about A$0.02 once (ESTIMATE).**

## Outside the fences (disclosure)
- **Writes:**
  - In `tuesday/briefs/`: exactly 4 files, all named `2026-12-03_B2558*`: the kit, its `.measured`, the X228 addendum and this report.
  - Scratch only under `fleet/state/s372/d2558/`:
    - `seat-tools/`: `srun2558.py`, plus `dep2339.py` and an `az2552.py` copy, both taken from TUESDAY's `d2552T` folder. The `az2552.py` copy is the drifted `6bed253a`, which is not used and not loaded.
    - `tools/`: `pin.py`, `fill.py`, `fill_x228.py`, `build_addendum.py`.
    - `src86/`: 14 texts from `git show 86a7a2f1`.
    - `fake2/`, plus the dryrun, selftest and mutant runs, `x228-*`, and `_stale/` (moved, never deleted).
  - Nothing was written in any project.
- **Git and GitHub:** git read verbs only (`cat-file`, `rev-parse`, `remote get-url`, `show`, `grep`, `ls-tree`) with `--no-optional-locks`. `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- **No az, device, printer, relay or tenant call.** The only `az` run was the tool's FAKE. The real-az check refused before spawning.
- **Credentials and the serial:** no credential value opened, and no key folder listed. The M577's serial file was never opened by me. The tool reads it only in a seat's real run, to mask it. The dryruns used a synthetic serial file.
- **Also read:** `tmux list-panes`, as a read.
- **One process slip:** one Bash call held a stray `cd` and was refused by the hook before it ran. It was re-issued without it.

DONE B2558: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2558_SEAT-X233_oxpd2-m577-credentialed-onboarding.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2558_SEAT-X233_oxpd2-m577-credentialed-onboarding.md.measured /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2558_X228_ADDENDUM.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2558_DRAFTER-REPORT.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2558/seat-tools/srun2558.py
