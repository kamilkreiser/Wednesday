STARTABLE: YES (once S1-S8 are stamped; S8, the shared-file ruling, is the one real dependency on the other lanes)

# B3057A drafter report: lane A, Universal Print registration (kit for seat X468)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057A_SEAT-X468_oxpd-up-registration.md` (15053 B) + `.measured` (15 lines). `stamp_check.py <kit>` rc 0 in launch mode, and rc 0 in stamp mode with `STAMP_CHECK_REPO` set to the drafter's tarball of 111a6156 (read list 223697 B over the cap, passes on (a): every file of 15360 B or more is ranged, kit + whole files 27219 B).

## BLUF
1. Main is `111a61569bf4e4625b97947ef26a22d304795754` (GET at 17:03:25 AEDT; matches the commission).
2. The device-code kit B2531D LANDED: pull request 151 (merged 2026-12-03, `b2531d/x217-entra-device-code`), then rounds 161, 184, 209, 227, 248. Lane A builds on it: `DeviceCodeSignIn`/`DeviceCodeGrant` are used as they are; no Entra file is changed.
3. The design puts the admin sign-in and the registration in a NEW OPERATOR VERB of the server executable (`universalprint-register`), OFF by default, with NO change to `ServerHost.cs` and no route. That keeps lane A out of the web host, which lanes B, C and D all need.
4. Lane A OWNS P2 step 6 (the device-token issuer and the signer over the registration keys), as Part 2 of the same branch. Lane B consumes `ICloudDeviceTokenIssuer` (already in the library) and fakes it. Reason: the signer needs the stored private key, which only `RegistrationKeys` can read (no public member returns it), and the issuer needs the registry entry that lane A writes.
5. HEAVY. 11 added files, 5 modified files that only this lane owns, and 5 SHARED files (Server csproj, the three Server lock files, one Server README bullet). Predicted T+36 (Part 1 +24, Part 2 +12). The cell names, totals and mutant reds are PREDICTED from reading. Nothing was compiled or run.

## Facts re-measured (instrument, at 111a6156, from a `gh api -X GET` tarball in the scratchpad; 3 blobs cross-checked equal to the `contents` sha)
- Merged PRs: `gh pr list --state merged --search "device code"` gave 20 rows, including 151 (the admin device code) and 223/274 (the phone user sign-in). Open PRs: 0.
- `new DeviceCodeOptions(` src 0, tests 3. `new DeviceCodeSignIn(` src 1 (`DeviceCodeUserSignIn.cs:49`, the user path's internal ctor). `new PrintRegistrationClient(` src 0, tests 2. `Datasec.Suite.AdminApi` in the Server csproj 0 (control: Identity.Entra 1). It is in the Server lock files 0 times (control: `datasec.suite.universalprint` 2), so adding the reference changes `S/Server/packages.lock.json`, `packages.oxpd1.lock.json` and `T/Server.Tests/packages.lock.json`.
- `uprint-registry` 0 (control `"uprint/"` 1). `Suite:UniversalPrint:` keys in src: `AutoRelease`, `LabHeldJobs` only.
- Store name rule: 1 to 200 of `a-z 0-9 . _ - /` (`S/Secrets/README.md:46`). The registry name fits.
- Device table: `PanelDevice` has `DisplayName` and `Location` but no model (`S/Server/Panel/PanelDevices.cs:16,33,36`), so the verb takes `--model`.
- UP library surface cell L03 refuses network assemblies (`SurfaceTests.cs:232`). The signer is crypto only, so it fits. L02 checks the public surface for key types, so `SignRs256` returns `byte[]` only.
- Paths absent at BASE: all 11 to be added (5 of 5 in AdminApi, `S/Server/UniversalPrint/` absent). Paths present: the 13 named M or shared files, blob prefixes in the kit.
- `<lane>` `.tools/b3057a-x468` absent (control b3050a-x466 present). `matching-refs/heads/b3057a` 0 (control b3050a 1). `x468` names in Briefs 0 (control x466 2). dotnet 10.0.404.
- Model: `models_latest.json` levels.opus = `claude-opus-5-5`. model-routing.md line 67 covers an auth/security surface (design never local). The commission says Opus, and the project CLAUDE.md says newest Opus.

## Rulings read (decision_queue.sh show, each to a scratch file; id-filter hit 1 each)
- `datasec-oxpd-universal-print-d4-1127` = a (separate test registration in the test tenant). The kit puts tenant, client id and resource in settings only.
- `datasec-oxpd-device-code-admin-registration-1203` = a (device code for the admin registration sign-in only). The verb is the one call site, and a cell pins it. Meets owed 302 M4.
- `datasec-oxpd-cancel-during-redeem-1210` = a (phone Cancel greyed). This is PH X455's item, and lane A touches no phone path.
- CLARIFICATIONS: C-14 (q17 "As assumed": three printers, same names, console sign-in), C-120 (registration lives in the admin API project; host rule owed), C-234 (device-code ruling), C-245 (PR 151 landing; M4/I3 to the host wiring's review), C-393 (cloud code against fakes; consent asked only when ready).

## D-decisions (the drafter's; Tuesday's to stamp)
- D1 The operator verb is the "server console". The admin console page does not exist. Design 02 line 561 says "through the admin API until the console page exists", and the existing verbs set the pattern.
- D2 Setting section `Suite:UniversalPrint:Registration`, Enabled off by default. Every refusal comes before the sign-in.
- D3 Registry = one secret-store record per (serial, flavour), with no serial in clear in the name. Its read side is lane B's input.
- D4 A failure after keys exist deletes only the LOCAL key record. A cloud printer that the service may have made is not removed (orphan report = later work, named NOT RUN).
- D5 The verb prints the verification address and user code once. This is the one stated exception to the verbs' never-a-value rule.

## Q-questions for Tuesday (each with a default)
- Q1 Does lane A own P2 step 6? Default (a): yes, Part 2 of this kit, and lane B fakes `ICloudDeviceTokenIssuer`. (b) Lane B owns it.
- Q2 Which flavours by default? Default (a): all three (`secure,pull,direct`), per C-14 (three printers, same names). (b) Secure and Pull only until lane D lands.
- Q3 Which base name goes to Microsoft? Default (a): the device table's `DisplayName`, required (refused `display name` when absent), so no serial is sent. (b) The serial.
- Q4 Batch over all devices in one sign-in? Default (a): no, one serial per run (one sign-in for its flavours); batch is later. (b) `--all`.
- Q5 Shared files (S8): Server csproj + 3 lock files collide with lane B, which will add `UniversalPrint.Cloud`. Default (a): lane A owns them and lands first, and B rebases. (b) B owns them and A waits. The Server README bullet is PH X455's file. Default: A adds one bullet under line 734 only after PH lands, else STOP q.

## UNMEASURED
Every Microsoft answer (registration, device token, Entra). The real issuer certificate (BACKLOG 57). Whether the service accepts our CSR. Whether a cloud printer is made on a re-sent submit. All cell names, totals, mutant reds and the compile of the new code. The size of Part 2 relative to one window.

## Kit size
15053 B, over the 6-10 KB aim. Two parts and three lanes' partition did not fit in 10 KB without losing the STOP list. Tuesday may split Part 2 into its own kit.

## Outside-the-fences disclosure
Read-only throughout. Read: OXPd_2 main by GET tarball (in the scratchpad, not under `!CODING`); the project CLAUDE.md, CLARIFICATIONS (grep + ranges), BACKLOG (items 57, 191, 302), design 02 (grep + ranges), the PH kit B3035A (header and partition lines); three cards by `show <id>`. Wrote only the kit, its `.measured` and this report (plus scratch files). No Azure, tenant, Graph, device, board or message action. No `decision_queue.sh list`. No dotnet run. No `cd`.

DRAFTER B3057A: DONE
