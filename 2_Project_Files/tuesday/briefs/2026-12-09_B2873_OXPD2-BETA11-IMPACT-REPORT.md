# B2873 report: OXPd 2 SDK Beta 11 impact on Datasec/OXPd_2 (read only)

Analyst for Tuesday, 2026-12-09. Our side: `datasecau/OXPd_2` main at 73d3dd685593605c8370d8a3d187f9ab0d011259, read with `gh api -X GET` (tree, contents, tarball into the scratchpad). The local checkout was NOT usable: it is on `b1764/wp03-ci-skeleton`, its `main` is 7e1a01cf (2026-11-20, "Initial commit"), and `git cat-file -t 73d3dd68` fails. Their side: `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-11/OXPd2_SDK_Beta11_20261711/specifications`. SDK tools, simulator and printer were not touched.

## BLUF

- **Breaks today: nothing found (MEASURED, with the caveat below).** The only OXPd 2 code that runs in our product is the inbound callback handler (`src/Datasec.Suite.Server/Oxpd2/CallbackEndpoint.cs` → `Adapters.Oxpd2/Callbacks/Oxpd2CallbackHandler.cs`). Its B11 request schemas are structurally identical to ours, and B11 still lists `application/json` for every operation. No hand-written code calls any generated outbound client.
- **Needs change: yes, a contract refresh.** All 37 of our input files differ from B11 by hash. Our set is **byte for byte HP's Beta 10** (37 of 37 SHA-256 match `/Volumes/DEV-Working/Datasec/WIP/OXPd2-SDK-Beta-10-20260416/specifications`). One B10 input, `com.hp.ext.types.authentication`, **no longer exists in B11**. So re-generating against B11 breaks the generator's input list and the pinned counts test (`tests/Datasec.Suite.Contracts.Tests/RegenerationTests.cs:129`). The generated USB model would also break at runtime on a B11 device if anything called it (`alternates`, see change 3).
- **Safe:** License Manager (not used), SolutionManager Content-Type renames (we send only `application/json`, which B11 keeps), and agent ordering (nothing depends on it).
- **Needs Kam:** the M577 cannot run OXPd 2 at all, on B10 or B11 (firmware 5.10.0.7, FutureSmart 5, OXPd 1.x), so B11 validation needs the B11 simulator or an FS6 device at 6.40.0.1701 or later. Release notes are UNMEASURED: they are shipped only inside the docs app.

## 1. Which SDK our contracts came from (MEASURED)

| Evidence | Command |
|---|---|
| Commit 5e36d8dca4 (2026-11-21, PR #6): "contracts/oxpd2/hp holds 37 of HP's OXPd 2 Beta 10 specification files, byte for byte" | `gh api -X GET 'repos/datasecau/OXPd_2/commits?path=contracts/oxpd2/inputs.sha256&sha=73d3dd68…'` |
| 37/37 of `contracts/oxpd2/inputs.sha256` match B10 SDK 20260416; 37/37 also verify against our downloaded copies | `shasum -a 256` loop over inputs.sha256 vs the B10 `specifications/<rel>` |
| `x-hp-ext-tool-version` is 2.19.0.202505142133 in all 32 of ours, and 2.21.0.202607170036 in all 35 B11 bundles | `grep -oE '"x-hp-ext-tool-version": "[^"]+"'` |
| Per-service `info.version`, ours → B11: application Beta 14→16, authentication 6→9, copy 3→6, device 7→10, deviceUsage 5→7, jobStatistics 7→9, printJob 5→8, scanJob 10→14, sdkSupport 11→13, security 6→8, solutionDiagnostics 1.1 b2→b4, solutionManager 13→19, supplies 4→6, usbAccessories 13→16, userPolicy Alpha 2→Beta 3, webHook 3→7 | python read of `info.version` on both sides |

## 2. Contract diff, ours (B10) against B11, for every file we hold

Method: python over both trees (operations, media types, schema names, allOf-flattened properties, `required`, enums). **No operation was removed or renamed in any service** (0 PATH-REMOVED, 0 operationId changes).

**Every service:** each JSON request and response gains a versioned vendor media type next to `application/json`. Example: `paths./capabilities.get.responses.200.content` gains `application/com.hp.ext.service.<svc>.version.1.type.capabilities+json`. Of 2,346 (operation, media type) pairs we hold, only 4 are gone in B11:

| Our file : JSON path | Ours | B11 |
|---|---|---|
| solutionManager bundle : `paths./installer/installRemote.post.requestBody.content` | `application/com.hp.ext.types.solutionManager.version.1.type.remoteArchive+json` | `application/com.hp.ext.service.solutionManager.version.1.type.remoteArchive+json` (+ `installRemoteRequest+json`) |
| solutionManager bundle : `paths./installer/installSolution.post.requestBody.content` | `…service.solutionManager.version.1.type.context+json` | `…type.contextContentWritable+json` (+ `installSolutionRequest+json`) |
| authentication serviceTarget : `paths./prompt.get.responses.200.content` | `multipart/mixed`, `text/html` | `text/html` only |
| usbAccessories accessoriesAgentServiceTarget : `paths./registrationPrompt.get.responses.200.content` | `multipart/mixed`, … | `multipart/mixed` dropped |

**Per service (beyond the media types):**

| Service file | Structural differences (ours → B11, `components.schemas.*`) |
|---|---|
| application | 11 schemas removed, 12 added. `message`/`message_create` gain `actionable`, `actionAccessPoint` (uuid), `actionLabel`. `httpAuthorization.oauth` and `*.clientIdentification` added |
| authentication bundle | removed `agentRegistrationReadable`, `capabilitiesType`, `registration`; added 13, including the prompt/session types formerly in `types.authentication` |
| authentication serviceTarget | ours has 0 local schemas (refs `../../../com.hp.ext.types.authentication/…`); B11 has 15 local ones, **identical in structure** to ours once descriptions are stripped |
| types.authentication | **absent in B11.** 16 of 19 schemas moved into `com.hp.ext.service.authentication`; `agentRegistrationReadable`, `capabilitiesType`, `registration` dropped |
| copy | `solutionContext` → `solutionContextDefinition` / `solutionContextEvaluation`; enum `mediaTypeId` value `mtYCoated` → `mtYCCoated` (also in deviceUsage, jobStatistics, scanJob, types.media) |
| jobStatistics | `jobStatisticsAgent` gains `criticalSolution` (newly required), `jobFilters`, `defaultNotificationFilter` |
| printJob | new `POST /printJobAgents/{agentId}/ippTunnel` (`ippRequest`, `printJobAgent_ippTunnel`) |
| scanJob | 35 schemas added. `scanJob.solutionContext` string → `solutionContextEvaluation`. ~30 new `scanOptions`. POST scanJobs adds a 409 response |
| solutionManager | new `POST /configurationManager/import` and `POST /solutions/{solutionId}/configuration/export`; 63 schemas added (OAuth client-credentials grants, `solutionOAuthAgentRegistrationRecord`, `tokenGrantResponse`, notification payloads, `setHomescreenDefaultApplication`), 8 removed (`rebootAction`, `resetAction`, `solutionContent`, …). `solutionId` ↔ `schemas-solutionId` **names swapped** (both string/uuid). Enum `installerOperationState` + `iosCanceled` |
| usbAccessories | new `POST /accessories/{accessoryID}/generic/openForManagement` and `/hid/openForManagement`; enum `registrationKind` + `rkManaged`; **`usbInterface.alternates` object → array** |
| userPolicy | `permissionSet_create.permissions` newly required. `permissions.{displayName,permissionId}` and `userPolicyAgent.{modifiedUserAttributes,policyUpdateTarget}` no longer required |
| webHook | 49 schemas added; `webHook.authType` and `webHook.path` newly required; `webHookTarget.workpath` → `workpathPlatformClientTarget`; `webHookTarget.http` added |
| types.targetTypes | every HTTP target gains `clientIdentification`; `httpAuthorization.oauth` added |
| types.commonTypes / actions / imaging / job | `solutionContext` split as above; `authenticatedAction`; 7 imaging enums; `resourceNotOnline` |

**No structural change (vendor media types only, or wording and generator metadata):** device (enum `alertCategory` +140 values, none removed), deviceUsage, sdkSupport, security, solutionDiagnostics, supplies, the jobStatistics / scanJob / userPolicy / usbAccessories service targets, and the types agentTypes, baseTypes, fax, localizationTypes, network, protocolTypes, security, supply and usage. The jobStatistics target `agent` only moved `required` inside `allOf`. Our runtime reads an unknown enum string as the enum's unrecognized member (`Generated/Runtime/Oxpd2Schema.cs:125`), so the enum additions and the `mtYCoated` rename are tolerated.

## 3. HP's five listed changes mapped to our code

| # | HP change | B11 evidence | Our code | Verdict |
|---|---|---|---|---|
| 1 | Application, Authentication, SolutionManager and USB types and resource paths moved or renamed | `types.authentication` file gone. `com.hp.ext.types.application` (62 mentions in our app bundle), `types.authentication` (5) and `types.solutionManager` (33) appear 0 times in B11's bundles. `solutionId`/`schemas-solutionId` swapped. USB types (`com.hp.ext.types.usb`, 5 schemas) are inlined in both. | HIT (pin): `tests/Datasec.Suite.Contracts.Tests/RegenerationTests.cs:129` pins `com.hp.ext.types.authentication/1/0/openapi.json ~ type ~ 0 ~ 19`; the generator resolves cross-file `$ref`s. Not used at runtime: `grep -rlE 'com\.hp\.ext\.types\.(application\|solutionManager)'` over src+tests = 0 | **Needs change** (contract refresh) |
| 2 | SolutionManager Content-Type values changed (case-sensitive) | Measured: the 2 renamed request media types in section 2. No case-only difference (`CASE-ONLY diffs: []`, lowercased set compare) | Our client sets only `application/json` (`Generated/Runtime/Oxpd2ClientCore.cs:36`), and B11 keeps `application/json` on installRemote and installSolution. `SolutionManagerClient` has 0 callers outside Generated (control: `SecurityClient` found in `tests/…/DeviceCellTests.cs`) | **Safe** |
| 3 | USB interface alternates now an array | `usbInterface.properties.alternates`: ours `{"allOf":[{"$ref":"#/components/schemas/usbAlternateInterface"}]}`, B11 `{"type":"array","items":{"allOf":[…]}}` | HIT: `src/Datasec.Suite.Adapters.Oxpd2/Generated/UsbAccessories/Models.cs:2035` `public required UsbAlternateInterface Alternates` and `Generated/UsbAccessories/Oxpd2Schemas.cs:1340`. Would fail to parse a B11 answer. 0 uses outside Generated; inbound `Targets/UsbAccessories` has no `alternates` | **Needs change** (latent; no caller today) |
| 4 | License Manager ids now 64-bit integers | B11 `com.hp.ext.service.licenseManager` 1.0 (Alpha 3): `licenseId` `type: integer`, path param "unique 64-bit number, a hash of the license name". We hold no licenseManager contract | `grep -rliE 'licenseId\|licenseManager\|featureLicense'` src+tests = 0 (control: `solutionManager` = 4 files) | **Not used** |
| 5 | Agent collection ordering now defined | Agent collections still say "stable … not guaranteed to match any specific attribute" in both. New ordering text is only on sub-collections (creation order: copyJobs, scanJobs, localScans, installerOperations; `sequenceNumber`: jobStatistics jobs; `name`: permissionSets) | `grep -rnE '(Agents\|Members)\b…(\[0\]\|\.First\(\|\.FirstOrDefault\()'` outside Generated = 0 (control: `.First(` hits `Secrets/LocalSecretStore.cs`, `Adapters.Oxpd1/Oxpd1Scan.cs`) | **Not used**; the claim is UNMEASURED for agent collections |

**Inbound Content-Type (checked because of change 2):** our handler accepts only `application/json` (`Callbacks/Oxpd2CallbackHandler.cs:268`, `IsJson`). B11's target specs now also list vendor types. HP's own B11 example server still pins `[Consumes("application/json")]` on `prePromptResult` (`examples/dotnet/OXPd2ExamplesHost/Controllers/AuthenticationAgentController.cs:38`), so the device very likely still sends `application/json`. What a 6.40 device actually sends is UNMEASURED.

## 4. Firmware against the M577 (MEASURED from records; printer not contacted)

- B11 needs firmware 6.40.0.1701-202611012146 (HP notice; simulator folder name matches).
- The M577's records: `OXPd_2/5_Project_History/history.md:526` (OXPd 1.x device info "HP Color LaserJet MFP M577, firmware 2510156_069175") and `:527` ("the printer's firmware 5.10.0.7 read on the device"); `OXPd_2/BACKLOG.md:691` ("HP's firmware readme for it lists FutureSmart 5 only (OXPd 1.x)").
- So the M577 (FS5) hosts neither B10 nor B11 OXPd 2; an FS6 build for it is UNMEASURED and contradicted by the readme record.

## 5. New B11 capabilities relevant to our apps (MEASURED as present in specs; usefulness is judgement)

| Our app | B11 capability |
|---|---|
| Sign-in hub | `postAuthInitiateApplicationLaunchAction` and `authenticatedAction` (launch an app after sign-in); `usbAccessories …/hid/openForManagement` + `rkManaged` (managed card readers); `oauthAuthorization` / `clientIdentification` on every HTTP target |
| OneDrive / SharePoint / Teams (scan to) | scanOptions: `pdfVersion`, `multiFileEnabled`/`multiFileMode`, `maxImagesPerFile`, barcode and blank-page separators, booklet, erase edges, stamps and watermark, autoTone; scanJob 409 on create |
| Mailflow | the same scan options; application message center `actionable` messages with `actionAccessPoint` |
| Universal Print | `POST /printJobAgents/{agentId}/ippTunnel`; `jobStorageOptions.deleteOnRelease`/`deleteOnReboot` |
| Fleet / onboarding | solutionManager configuration import/export, OAuth client-credentials registration, `setHomescreenDefaultApplication`; webHook `authType`; new `action` and `licenseManager` services (Alpha 3) |

## 6. Proposed upgrade plan (kits to draft; no code here)

1. **K1 contracts-B11 refresh:** replace the 37 inputs with B11's. Drop `types.authentication`, add any newly reached type files, rebuild `inputs.sha256`, regenerate `Generated/**`, update `RegenerationTests.cs` counts. Acceptance: contract tests green; generated diff reviewed for the `solutionId` swap.
2. **K2 USB alternates:** confirm the regenerated `UsbInterface.Alternates` is a list; add a tolerant-read test with a B11-shaped `usbInterface`.
3. **K3 inbound media types:** decide whether `IsJson` also accepts `application/com.hp.ext.service.<svc>.version.1.type.<T>+json`. Test both forms.
4. **K4 outbound media-type policy:** keep `application/json` (B11 still offers it); record the choice.
5. **K5 B11 simulator validation:** sign-in callbacks (pre/post prompt, signout), USB registration callback, and the device token flow against `HPExtSim_6.40.0.1701`. Needs a seat allowed to run the simulator.
6. **K6 capability spikes (optional, after K1):** ippTunnel for Universal Print; post-auth app launch for the sign-in hub; new scan options for the scan-to apps.

## 7. Needs Kam

- **OXPd 2 test hardware:** the M577 (FS5, 5.10.0.7) cannot validate B11. Approve simulator runs (K5), or name an FS6 device at 6.40.0.1701 or later.
- **Firmware update on the M577:** not useful for OXPd 2 per the records, unless HP confirms an FS6 build for it (Partner Portal).
- **Partner Portal access:** the B11 release notes and compatibility guide are only inside `documentation/oxpd2-sdk-documentation-0.11.0.{AppImage,exe}`. Reading them needs the docs app run or the Portal copy; release-note claims beyond the specs are UNMEASURED.
- **Contracts in the repo:** K1 replaces HP files kept under the owner's agreement (commit 5e36d8dca4); confirm it covers B11 files.

B2873 REPORT: DONE
