# VERDICT B2900 on X394R (kit B2890A), G1 round 1 of 2

Reviewer: gate B2900 (Opus, read only). Wed 2026-12-09.
Folder checked empty before writing (`ls -la`: `.` and `..` only).

## Main and head (re-read first)
- GET `commits/main`: `b17d6619474eef5b3a782f92af78e9b5eacb094c`. **Main has not moved.**
- GET branch `b2890a/x394r-contracts-b11-refresh`: `6245848f35068a8c682bfe5a98a2ea82a6de29a3`; the seat clone's `rev-parse HEAD` is the same.
- GET compare `main...branch`: ahead 1, behind 0, 83 files, 1 commit (= Tuesday's GET).

## FOUND

| # | Severity | Where | What | Instrument |
|---|---|---|---|---|
| F1 | Minor (follow-up, not caused by this commit) | `src/Datasec.Suite.Adapters.Oxpd2/Callbacks/Oxpd2CallbackHandler.cs:119`, `:259-271` (`IsJson`) | The hand-written inbound handler accepts only `application/json` (`:268`, OrdinalIgnoreCase, exact) and answers `UnsupportedMediaType` otherwise. On Beta 11, 10 of the 12 inbound operations in `Generated/Targets/Oxpd2InboundCatalogue.cs:12-23` now list a vendor type first (for example `application/com.hp.ext.service.authentication.version.1.type.postPromptResultRequest+json`), still with `application/json`. A Beta 11 device that posts the vendor type would be refused by the handler. The commit does not change the handler and the catalogue is not read by it (grep `InboundCatalogue` outside Generated: tests only), so no behaviour changes today. STATUS 6(b) checked only the outbound `Oxpd2ClientCore.cs:36` and did not name this inbound side. A device-side question for a follow-up kit. | `git show 6245848f:...Oxpd2CallbackHandler.cs`, `git diff` of the catalogue, `git grep -i InboundCatalogue` |
| F2 | Minor (doc accuracy; the kit allowed the number change) | `tests/Datasec.Suite.Contracts.Tests/ClientTests.cs:286` | The comment still says "MEASURED: all 1040 such places are the JSON bodies of 4xx and 5xx answers ... (0 on the inbound surface)". Only the count is re-measured (cell N11 at `:337` passes with 1040). The 4xx/5xx and inbound-0 classification was not re-measured on Beta 11. STATUS FOLLOW-UPS already flags this as UNMEASURED. | diff of the file; STATUS line 69 |
| F3 | Note (LIMIT, recorded by the seat) | `Generated/SolutionManager/SolutionManagerClient.cs:483`, `:500` | `InstallRemoteInstallerAsync` and `InstallSolutionInstallerAsync` take a `JsonElement?` body, where Beta 10 had typed bodies. There are 0 hand-written callers (see Q5). | `git grep` |
| F4 | Note (LIMIT, recorded by the seat) | `Generated/SolutionManager/Models.cs` (`SolutionId` is `string`) | The input's uuid pattern is not carried. This matches S1's corrected 6(a). | STATUS; not re-derived |
| F5 | Note | `Generated/Targets/JobStatistics/Enums.cs:2038-2040` and `Oxpd2Schemas.cs:460` (also in other Enums) | HP's wire value `mtYCoated` was renamed `mtYCCoated` (an enum member was renamed). Hand-written uses of `mtYC*` or `MediaTypeId` outside Generated: 0. | `git grep -i` |
| F6 | Note (reviewer's own deviation) | none | Inside one read command I ran a no-op subshell `(cd <X397 b11-out-after>; true)`. It read nothing, wrote nothing and changed no state, but the commission says "no `cd`". It is recorded here so the gate's own record is complete. | n/a |

No Blocker. No Major.

## TESTED

**(1) OWNED PATHS (TESTED, clean).** `git diff --name-status --no-renames b17d6619 6245848f`, bucketed:
- `contracts/oxpd2/hp/**`: 36 M and 1 D. The D is `com.hp.ext.types.authentication/1/0/openapi.json`.
- `contracts/oxpd2/inputs.sha256`: M.
- `Generated/**`: 41 M, 0 A, 0 D. `.gitattributes` is unchanged.
- In `CT`: RegenerationTests M, InputsTests M, ClientTests M, TolerantReadingTests M.
- Nothing else. BodyReadTests, the generator and GeneratorShapeTests are unchanged (`git diff --quiet` rc 0).

Hand-edited test files, every changed line read:
- ClientTests.cs: `:184` comment 114 -> 118; `:185` literal 114 -> 118 (`* Hostile.Length` kept); `:286` comment 1014 -> 1040; `:337` 1014 -> 1040; `:396` 201 -> 206.
- TolerantReadingTests.cs: `:692` 716 -> 816; `:693` 2117 -> 2376.
- InputsTests.cs: `:215` 37 -> 36; `:254-256` 3819/365/146 -> 4382/403/137.
- RegenerationTests.cs: `:100` "37 inputs" -> "36 inputs"; the types.authentication row is deleted; the 16 Rule 3 rows changed exactly as the kit says; `:173` (now `:172`) 201 -> 206; 16 and 12/10 untouched.

Every change matches S4 and Rule 3, and there are no others.

**(2) Inputs byte-equal (TESTED, all 36, not a sample).** For each of the 36 M files, the sha256 of the blob at `6245848f` was compared three ways:
- against the sha256 of `B11/<path without hp/>`;
- against its own line in `inputs.sha256`.

All three agreed for all 36: 0 bad. Further checks on `inputs.sha256` at HEAD:
- its sha256 is `092ecc6ce80d154356d30c70a69395b6570697c267e5faec4b892daf971f11b0` (= Rule 1);
- it has 36 lines, LF only (0 CR), and a final LF;
- its path order equals BASE's order with the types.authentication line removed (`diff` empty);
- `ls B11 | wc -l` is 35.

**(3) Generated/ equals the landed generator's output (TESTED by equivalence).**
- I listed the 85 committed `.cs` files under Generated at `6245848f` and hashed each blob against `.tools/b2886a-x397/scratch/b11-out-after/<same path>`: 0 differ, and the two file sets are equal.
- The generator at BASE is the landed one: the `Oxpd2Unit.cs` blob at b17d6619 is `f2a28184...` (= X397's head).
- `contracts/oxpd2/generator` is unchanged in the commit.
- I did not run the generator myself (no build is allowed). The STATUS records WROTE 85 and identical by `diff -rq`, and B2898 records the same.

**(4) Rule 3 counts derived (TESTED, independently).**
- I extracted the 36 inputs at HEAD and counted, per input, the path x method operations and `components.schemas`. All 36 rows in RegenerationTests.cs at HEAD match: 0 mismatch.
- The sum of operations over the 16 bundles is 206 (= `:172`/`:173`).
- `:185` is the multiplier 118, not a product. The red message printed 826 = 118 x 7, and the literal is 118.
- The 1040/206/816/2376 pins and InputsTests 4382/403/137 were not re-derived by me. They are proven by the hosted green run on this head, and they equal S4 and Rule 3's pre-run values (derived by B2898 before the seat ran).

**(5) REVIEW 6(a)-(f) and hand-written callers (TESTED by grep at HEAD, with controls).**
- **Removed generated types**, by comparing type declarations at BASE and HEAD (859 -> 953). 19 are removed: ApplicationContent, ApplicationContextContent, ApplicationRuntimeContent, CapabilitiesType, ConfigurationContent, ContextContentReadable, HomescreenContent, I18nAssetContent, InstallerOperationContent, MessageCenterMessageContent, RebootAction, Registration, ResetAction, RuntimeRegistrationRecordContent, RuntimeRegistrationRecordContentRecord, SchemasApplicationAccessPoint, SolutionContent, SolutionModificationRegstrationRecord, WorkpathWebHookTarget.
  - Hand-written uses outside Generated (`src`, `tests`): 0 for 18 of them.
  - `Registration` hits only unrelated names: a local `const int Registration` in Oxpd2CallbackHandler.cs:22, which uses `Targets.UsbAccessories.RegistrationResponse`, and the UniversalPrint `Registration` namespace. None of these hits is the removed `Authentication.Registration`. No hand-written `using ...Generated.(Authentication|SolutionManager|Application|WebHook)` exists.
- **Generated namespaces used by hand-written code**: only `Generated.Runtime`, `Generated.Targets.Authentication` and `Generated.Targets.UsbAccessories`, in Callbacks/*, Device/DeviceTokenHolderOptions.cs and Server.Tests/HostCellTests.cs. Runtime, Targets/Authentication and Targets/UsbAccessories are **unchanged** in the diff. Only Targets/JobStatistics (enum rename, F5) and the catalogue (F1) changed.
- **Server and Panel `src`**: 0 references to Generated.
- **License Manager, USB alternates and SolutionManager media types.** A case-insensitive grep for `licen[cs]eId|licenseManager|Alternates|AlternateInterface|SolutionId|solutionManager` outside Generated (RegenerationTests rows excluded) finds 0. The positive control `UsbCallbackEnvelope` finds 3/2/2. `application/com.hp` outside Generated: 0.
- **Outbound requests.** All 63 B11 bundle request bodies list `application/json` beside a vendor `+json` type (0 without it). In Beta 10, 2 of 58 had a vendor type. So the unchanged `Oxpd2ClientCore` `application/json` stays a declared type. The inbound side is F1.
- 6(d) `Alternates` is `IReadOnlyList<UsbAlternateInterface>` (UsbAccessories/Models.cs:2292), confirmed.
- 6(f) is F3.

**(6) Hosted proof on this head (TESTED by GET).**
- Run 48220485536: ci, push, head 6245848f, completed success, attempt 1. Jobs linux, windows, secret-scan and rules all success.
- Job logs (`--allow-escape-sequences`):
  - linux: `total: 5955` and `failed: 0`; `0 Warning(s)`; GUARD clean 48 and 46 (oxpd1).
  - windows: `total: 5955` and `failed: 0`; `0 Warning(s)`; GUARD clean 49 and 47 (oxpd1).
  - rules: `Ran 162 tests`; `RULES: clean (1172 files)`.
  - secret-scan: the planted control fired (`leaks found: 1`, rc 1); the real scans print `no leaks found`; 593 commits scanned.

**(7) Secrets, non-ASCII, names and identity (TESTED).**
- Added lines outside `contracts/oxpd2/hp`: 6578.
  - Non-ASCII lines: 0 (byte scan; a planted `\xc3\xbc` line counts 1).
  - B-number, seat-id or person-name pattern: 1 hit. It is HP enum wire values (`acCartridgeReseat`, `acPrintheadReseat` hit `seat`), not authored text; the control `B2890A X394R Kam` counts 1.
  - Token or key patterns: 0. Token or key patterns in the added hp input lines: 0.
- Commit 6245848f has one parent (b17d6619). Author and committer are both `Kam Kreiser <kamil.kreiser@datasec.com.au>`. The message is the kit's subject plus one body line, with no B-number, seat id or co-author trailer.

**(8) PRIOR WORK (TESTED, true).**
- GET open pulls: 0.
- `matching-refs/heads/b2890a`: only this branch. `heads/b2882b`: 0 (X394 pushed nothing).
- PR 272: closed, merged, merge sha `326ff88310d9...`. `326ff88` is in BASE's log, under 9a57f35 (#273) and b17d661 (#274), matching S1.

## NOT TESTED
- Build, tests and the generator run myself (forbidden; hosted proof and the X397 output equivalence stand in).
- The 118/1040/816/2376 and 4382/403/137 values by my own program (hosted green only).
- The behaviour of a real Beta 11 device: whether it sends vendor `+json` inbound (F1) or accepts `application/json` outbound.
- CodeQL.
- gitleaks run by me (hosted secret-scan only).
- Kit Stamp claims I did not touch: S3 panes, S6 tool hashes, the 7d gauge.
- The X398 concurrency (no PR open; main unmoved).

## HOW
- GitHub: `gh api -X GET` only, with the commission's `GH_CONFIG_DIR` passed as an env var (never read).
- Git: read-only verbs (`rev-parse`, `diff`, `show`, `ls-tree`, `grep`, `log`) with `git -C` on the seat clone.
- B11 and X397 files: read only.
- Scratch copies of blobs and logs: session scratchpad only.
- Python with `-I` for the counts and byte scans.
- No fetch, checkout, worktree, commit, push, PR, comment or message. Nothing opened under 4_Credentials or 3_Access_Keys. This file is the only write.

GATE B2900-X394R: GO WITH FINDINGS
