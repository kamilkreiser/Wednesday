# VERDICT-X490-B (G1 B3123, Reader B, security), OXPd_2 X490 (kit B3111A resuming kit B3105A)

Reader B, Opus, read verbs only. `date` at start: Sat 12 Dec 2026 02:44:23 AEDT; at writing: see last `date` below. No build, no test, no GitHub write, nothing under `!CODING` written, no `4_Credentials/` or `3_Access_Keys/` file opened (GH_CONFIG_DIR passed by path).

## SUBJECT (GET by this reader, 02:44:36)
- Branch `b3105a/x487-oxpd-flow1-serverhost-wiring` = `b68f029c7fcb18d90e807b08773550674e6fd880`. Main = `fc48e96ccb54ed68b75d74865a403fe4208135c8`. compare main...b68f029c: ahead 1, behind 1, 13 files.
- Check-runs on b68f029c: secret-scan, windows, rules, linux: completed success.
- File list (GET), `LC_ALL=C sort` equal to `.tools/b3105a-x487/gate/owned_x487.txt` (diff empty, printed LIST-EQUAL):
  - A src/Datasec.Suite.Server/Oxpd1/CardTapWiring.cs
  - A tests/Datasec.Suite.Server.Tests/Oxpd1CardTapWiringCellTests.cs
  - M src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SecurityActionSignature.cs
  - M src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/README.md
  - M src/Datasec.Suite.Server/Oxpd1/ActionRoute.cs
  - M src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs
  - M src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterCardReaderVerb.cs
  - M src/Datasec.Suite.Server/Oxpd1/Oxpd1RegisterOwnedReaderVerb.cs
  - M src/Datasec.Suite.Server/README.md
  - M src/Datasec.Suite.Server/ServerHost.cs
  - M tests/Datasec.Suite.Server.Tests/AgentRouteCellTests.cs
  - M tests/Datasec.Suite.Server.Tests/Oxpd1RegisterCardReaderVerbTests.cs
  - M tests/Datasec.Suite.Server.Tests/Oxpd1RegisterOwnedReaderVerbTests.cs
- Diff read from the lane clone (`git --no-optional-locks diff 16066f1a b68f029c`, 920+ / 32-), CTW and WRT read whole at b68f029c.
- STATE AT READ: the seat's STATUS first line is `PROGRESS B3111A-X490: PENDING (main moved; redo per Step 7)`; its READY line (about 02:42) is WITHDRAWN by the seat, and there is no READY last line now. The clone holds a LOCAL rebase `a5601945ffe5f329b72b277612374ca75c1c8e62` on `fc48e96c` (not pushed at 02:44:36); round-1 logs moved to `logs/r1/`, the mutant run restarting. Measured by this reader: the 13 owned paths are BYTE-EQUAL between b68f029c and a5601945 (`git diff --quiet ... -- <13 paths>` rc 0); the other 12 changed paths between them are all UniversalPrint (PR 319).

## JOB 1: OFF BY DEFAULT (switch absent or off)
- `CTW:56-60`: `configuration[SwitchKey]` null, empty, or exactly `off` (Ordinal) returns `Oxpd1CardTapOptions.Off`; the agent id is not read. Any other value throws `SuiteHostException(InvalidOptions, SwitchKey)` (`CTW:62-65`): a typo fails the build closed, never turns anything on.
- `SH:137-141`: the options singleton; the tap factory yields `Oxpd1CardTap.Off` unless `On: true`. `SH:142-143`: card-report and owned hosts resolve from the tap = `Oxpd1CardReportHost.Off` / `Oxpd1OwnedAccessoryHost.Off` (`CTW:101-102`).
- `CTW:97-103` Off = `Oxpd1ActionSignatureOff` + empty dispatch with `Oxpd1NoOperationActionHandler`: identical to the removed `ACR:32-36` statics; `ACR` (new) only reads `tap.Signature`/`tap.Dispatch`. So the action route behaves byte-for-byte as shipped (WR02 action 200, 0 operations).
- `SH:200`: the eager On build runs only when `cardTap.On`; off, `Oxpd1CardTap.On`, the signer, the HMAC verifier, the key store and the handler are never constructed (the only `new Oxpd1CardTap(` in `src/` is `CTW:175` inside `On`; the internal seam ctor `CTW:106` has no `src/` caller).
- New with the switch off, and why it is not a Blocker: (a) `SH:246` maps `POST /oxpd1/accessories/owned-event` unconditionally; its handler (`OwnedAccessoryRoute.cs:66-72`) on `Off` logs `off 404` and answers 404 before HTTPS, Authorization or any body byte is read: no credential check, no store, no handler runs. Kit SPEC 2 requires the mapping and WR02 asserts it. (b) DI registrations `Oxpd1CardTapOptions`, `Oxpd1CardTap` (Off), `Oxpd1OwnedAccessoryHost` (Off) are new but inert; exactly one `Oxpd1CallbackCredentials` descriptor (`SH:102`; WR02 asserts 1). (c) The two register verbs are in `IsVerb` (`OAV` +2 lines) regardless of the switch: kit SPEC 4 requires it; operator CLI on the server's machine, no route reaches them, plan-only without `--execute`. Each recorded as Info below.

## JOB 2: WHO CHOOSES THE VALUES
- Configuration keys (switch, agent id, `Suite:HostName`): operator only. Refusals name the key only (`CTW:64`, `:69`; WR01 asserts the message equals the fixed key text for every refused row, so no value is in it). `CTW:120`'s ArgumentException text is fixed. `SH:219` replaces any exception of the eager build with the key-only SuiteHostException (the store's own message is dropped).
- Card-report (On): credential is the HANDLER's per-start set (`CTW:137` `handler.CallbackCredentials`), never the host's or the owned set (WR04: host-set credential 401; device B's credential carrying A's server context id leaves A with no card). Mutant mCardReportHostCreds reds WR04 (RELAYED).
- Owned-event (On): its own persisted set over `SecretStoreAccessoryHashStore` (`CTW:124`), not a second registered `Oxpd1CallbackCredentials` (WR02 count 1; WR03: host set's and handler's credential 401). mOwnedHostCreds reds WR03 (RELAYED).
- Action (On): host Basic credential (unchanged `SH:244`) AND the production seam `Oxpd1SecurityActionSignature(HmacVerifier, signer, DeviceClients)` (`CTW:174`); `DeviceClients` is a pass-through to the key store's `TryGetDeviceClient` (`CTW:200-205`). WR09: unsigned with good Basic = 401, no signature header. mSeamOffWhenOn reds WR09 (RELAYED). The fake-seam ctor (`CTW:106`) is internal, test-only.
- Contexts adapter (`CTW:191-197`) passes the device key straight to the owned store's `TryGet`, keyed by the device the credential names (landed CAE/OAC, relayed from prior gates); a caller cannot address another device's context through the new code.
- Callback URI `https://` + `HostName` (`CTW:131`): HostName validated by `SuiteHostOptions` (operator config); mCallbackHost reds WR05 (RELAYED).
- Logs/ToString: the lab sink writes the fixed `OXPd 1.x card tap: reserved` (`CTW:212`), no card, id or device; every new `ToString` is type and on/off only (`CTW:76`, `:188`, `:196`, `:204`, `:216`). WRT asserts no issued password in any log line (diff line ~834). RCV refusals are the fixed words `host name` / `action target` (`RCV:128`, `:134`), never the target.

## JOB 3: CREDENTIALS
- Response key and device clients are read only from the secret store (`CTW:170-174`); absent response key: the signer throws, `On` disposes it (`CTW:177-181`), the host is disposed and the build refuses by `SwitchKey` (`SH:200-221`; WR08; mNoEagerCheck reds WR08, RELAYED). Nothing secret is logged or echoed in any new line.
- RCV host check (`RCV:116-135`): host name absent or unreadable refuses `host name`; `target.IdnHost` not equal (OrdinalIgnoreCase) to `Suite:HostName` refuses `action target`, before `--addressing` and before any port call or the UNDO lines; the EPK:122-141 form (refusal word differs as the kit says). KS04 `otherhost` exit 2, store untouched; mNoHostCheck reds it (RELAYED).
- ROV (`ROV:238`, `:258`, `:283-291`): `credentialIssued` set right after `Issue`; a later throw prints `OWED unregister-accessory <pair>` (the same pair the UNDO line already printed) then `failed`, exit 8, hash kept: kit Q4 (a). RO11 asserts no password in output.
- F1 (action route's Basic vs runtime token): the code checks the host's Basic set exactly as before (`SH:244`), as the kit's Limits/OUT say. Not a finding.

## JOB 4: FAIL CLOSED
- Bad switch value, bad agent id, `on` without host name: build refused (WR01). On without response key: build refused, host disposed (WR08). Off routes: 404 before any read. Card-report / owned-event 401 on the wrong set. Reserve goes only to the lab sink (no sign-in, L6). ROV throw after issue: hash kept and OWED printed (the kit's choice, L4-related). All as the kit requires; nothing it requires is missing.

## NUMBERS (RELAYED from STATUS and lane logs, not re-run)
S0 1358; red-first 1378/21 = PREDICTED; Step 3 green 1378/0, build 0 warnings; 10 of 10 mutants MATCH their predicted red sets (`logs/r1/x490-mutants-run.txt`, each `restored equal True`); whole run 6611/0 (`logs/x490-whole.log:115-116`), classes 247/204: 0; rules 1310; hosted3 `HOSTED b68f029c...: PASS` rc 0 (`logs/x490-hosted.txt`), T 6611, rules 1310, floor 168. Authorization census 0 (S1 (3)(c)). These are round-1 numbers on b68f029c; the seat is re-running them after the rebase.

## WHO DECIDED
Grep of the diff and commit message for `kam|product owner|ruling|decided`: 0 attributions in product text. The commit is authored by the repo's identity (kamil.kreiser@datasec.com.au), which is authorship, not a ruling. Nothing to print beside a CLARIFICATIONS line.

## FINDINGS
- Blocker: none.
- Major: none.
- Minor M1: `src/Datasec.Suite.Server/Oxpd1/OwnedAccessoryRoute.cs:40-41` (NOT an owned path) still says "It is NOT mapped: no host serves it until a wiring change maps it with On". At b68f029c it IS mapped (`SH:246`), off by default. A security reader trusting it would think the path is unreachable. The kit's census regex (`verb list|registers it yet|No route of the suite`) did not cover this wording. It cannot be fixed in this lane (OWNED is closed), so it goes FOR RECORDS for a follow-on doc fix. It does not block.
- Info I1: switch off, `POST /oxpd1/accessories/owned-event` is newly reachable. It answers 404 before reading anything, but it writes one `off 404` log line per unauthenticated call (log volume). This is the same as card-report's landed off behaviour, and kit SPEC 2 / WR02 require it.
- Info I2: `oxpd1-register-card-reader` and `oxpd1-register-owned-reader` are listed whatever the switch says (kit SPEC 4). They are operator-only, no route reaches them, and they plan only without `--execute`.
- Info I3: `SH:206` `catch (Exception)` maps every eager-build failure (no response key, store I/O) to `SwitchKey` and drops the cause. It fails closed and leaks no value; it only makes diagnosis harder.
- Info I4: L1 replay (static Basic per device, 300 s signature window, no nonce) and L2/L3 stay as the kit's Limits say. They are in SRD Limits and the commit body.
- Info I5: the gated sha b68f029c is about to be superseded by the seat's rebase (local a5601945 on fc48e96c, not pushed at my read; STATUS PENDING, READY withdrawn). The 13 owned paths are byte-equal between the two, so this verdict carries to any rebased head whose 13 owned paths stay byte-equal to b68f029c. Tuesday re-checks that equality and the new hosted run before landing.

VERDICT B3123B: GO
