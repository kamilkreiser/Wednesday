# VERDICT X468 reader A (B3076A): whole lane, OXPd_2 branch b3057a/x468-oxpd-up-registration @ d23589a7861a85d1343c78d9c5fedad1f53e5275

Reader A, Opus. Read only (git --no-optional-locks read verbs on the lane clone; `gh api -X GET` under the project GH_CONFIG_DIR). No test or build run by me: every run below is the seat's, relayed from STATUS and the lane's `logs/`. Clock by `date`: started 19:04:47 AEDT, written 19:07:40 AEDT.

Read whole: the commission B3076 and its shape B3075; the stamped kit B3057A (59 lines, ends READ-WHOLE-BY-TUESDAY: DONE); B3064A TUESDAY-RULINGS (with round-2 P-r2-2); B3057A X468 ANSWER-1; B3057A DRAFTER-REPORT; STATUS (ends `READY B3057A-X468: d23589a7...`); OXPd_2 CLAUDE.md. Every one of the 21 changed files read at the head (the 11 added files whole; the 10 modified files by diff).

## Subject, re-measured by GET (19:05:06 AEDT)
- main = 111a61569bf4e4625b97947ef26a22d304795754 (unmoved). Branch head = d23589a7861a85d1343c78d9c5fedad1f53e5275. compare: ahead 2, behind 0, 21 files.
- check-runs at d23589a7: windows, linux, secret-scan, rules: all `completed success`.
- Commits: da88e7b7 (parent 111a6156) and d23589a7 (parent da88e7b7); both author/committer kamil.kreiser@datasec.com.au (the repo identity), both end in the Co-Authored-By line.

File list (GET) against OWNED PATHS (kit:26): 11 added = the 11 the kit names (AdminApi/UniversalPrint: CloudDeviceTokenIssuer.cs, PrintRegistrationFlow.cs, PrintRegistrationSettings.cs, PrintRegistry.cs, RegistrationKeysSigner.cs; Server/UniversalPrint/UniversalPrintRegisterVerb.cs; tests CloudDeviceTokenIssuerTests.cs, PrintRegistrationFlowTests.cs, PrintRegistryTests.cs, UniversalPrintRegisterVerbTests.cs, SignerTests.cs). 10 modified = ARM, PG, RK, IRegistrationKeys.cs, Registration/README.md, Server csproj, the three lock files, HC. Nothing else. No PARTITION path (lanes B, C, D, PH X455, records) touched; ServerHost.cs and S/Server/README.md untouched. EQUAL.

## 1. Diff against the kit, the rulings and ANSWER-1
Met, each checked in code at the head:
- Verb `universalprint-register --serial --model [--flavours]`, dispatched from Program.cs after the OXPd1 verb; no route, no host service. OFF unless `Enabled` is exactly `on` (`PrintRegistrationSettings.cs:113-120`; absent/empty/`off` = `not enabled` exit 2 before the store is opened, `UniversalPrintRegisterVerb.cs:54-58`; other value = `options`). Default flavours secure,pull,direct (Q5, `:32`). Name base = device table DisplayName + `_Secure|_Pull|_Direct`; serial not in table = `serial`; DisplayName empty = `display name`; serial never sent (Q6, `:134-148`, flow `:184`).
- Fence (302 M4): the verb is the only src file with `new DeviceCodeOptions(` (UV08); Resource on the Graph host = `resource` (`:172`); ServiceBase host must be in AllowedHosts (`PrintRegistrationSettings.cs:158`). I3: handler `AllowAutoRedirect = false, UseCookies = false` (`:99`). 191: both completion endpoints https/443/allowed host before anything is kept (`PrintRegistrationFlow.cs:215`).
- Registry: entry `uprint-registry/<flavour>/<sha256 hex of serial>` with exactly the 7 members; index `uprint-registry/by-id/<id>` with exactly format, flavour, serial_hash; entry put first, then index; index-put failure deletes the entry (`PrintRegistry.cs:177-206`), the flow then deletes the local record and the verb prints `<flavour> failed` (Q9).
- Issuer (Q9, Q10, P-r2-2, ANSWER-1): `TryFind` = index, then entry, then id equality (`PrintRegistry.cs:152-169`); the three cases throw `CloudDeviceTokenIssuerException(NotFound)` before any send; host rule over `ReadAllowedHosts` (absent, empty or rule-breaking = empty list = refuses every address) throws `InvalidArgument` before any send; Enabled not read; the type is `internal sealed`, `RegistrationError Reason`, fixed message per reason, no inner (`CloudDeviceTokenIssuer.cs:20-41`). No `RegistrationKeys.Refusal` factory; RK gains only `SignRs256`.
- Locks (P-r2-7): each of the three diffs holds only the `datasec.suite.adminapi` project entry with its two dependency lines (Graph, UniversalPrint), plus in tests/Server.Tests the one `Datasec.Suite.AdminApi` line under `datasec.suite.server`. Nothing else moved. H12 list gains `"Datasec.Suite.AdminApi"` after `Adapters.Oxpd2` (sorted ordinal), one line.
- Cells: RF01-RF10, RG01-RG07, UV01-UV08 (each `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]`, namespace `Datasec.Suite.Server.Tests.OperatorVerbs`), SG01-SG04, DT01-DT12 = 41, as S4.

Changes no document names (none Blocker or Major):
- A1 (Info) The issuer's exception carries four reasons beyond the two ANSWER-1 names (TokenUnavailable, TokenAnswerRefused, StoreFailed, UnreadableMaterial) and NotFound also for "the material holds no certificate". Needed for the POST and store failures the kit's step list implies; each has a fixed text. The caller maps every throw to TokenUnavailable either way.
- A2 (Info) The verb opens the local secret store as the OXPd1 verb does and has a `secret store` refusal word (same form as `Oxpd1OnboardAgentVerb.cs:104`); an `Enabled` value other than on/off opens the store before refusing `options` (nothing sent; before the sign-in, as the kit requires).
- A3 (Info) Public helpers not named in the kit: `PrintRegistrationFlow.IsAllowedEndpoint`, `PrintRegistry.FlavourWord`, `PrintRegistrationSettings.ReadAllowedHosts`/`IsAllowedHost`; the issuer's constructor takes the setting lookup and the assertion's client id. Implementation shape only.

## 2. Comments, READMEs and commit messages at the head
Program checks over all 3136 added lines and both messages (python `re`): `X4nn` 0 (control `_X468_` fires 1); B-numbers 0; person/seat names 0; non-ASCII 0; no "ruling"/"product owner"/"coordinator" wording (so nothing is attributed to Kam). Spot-checked as true: RK `SignRs256` comment (key bytes cleared by `RegistrationMaterial.Dispose` = `ZeroMemory(Key)`, `RegistrationRecord.cs:301`; key object in `using`); IRegistrationKeys doc (256 bytes for RSA-2048); the flow's and issuer's class docs; the registry README section; settings table rules (GUID not empty, Resource path `/`, ServiceBase https/443/path ending `/`, 0-16 hosts, issuer file 1-65536 B, poll bound 30-3600 default 600); exit codes (Done 0, Usage/refused 2, Failed 8 at `Oxpd1OnboardAgentVerb.cs:49-55`); the Limits lines.
Findings:
- A4 (Minor) `src/Datasec.Suite.AdminApi/UniversalPrint/README.md:101-105` says the issuer's failures "are `CloudDeviceTokenIssuerException` by reason only". Not wholly true: a `RegistrationException` from the signer (`DeviceTokenMessages.cs:91` -> `RegistrationKeys.SignRs256`; the issuer catches only `PrintRegistrationException` and `ArgumentException`, `CloudDeviceTokenIssuer.cs:136-144`) and from `TryGetCertificate` on a store failure (`:115`) leaves unwrapped; an `HttpClient` time-out leaves as `TaskCanceledException`. `RegistrationKeysSigner.cs:8` itself says the material's refusal "leaves as its own RegistrationException". No behaviour harm (the holder, `CloudDeviceTokenHolder.cs:288-293`, maps any throw to TokenUnavailable; `RegistrationException` messages are fixed), but the sentence overclaims. Fix: one README clause, or wrap those two calls.
- A5 (Minor) The refusal ORDER stated at `README.md:24-28` and `UniversalPrintRegisterVerb.cs:102-106` (`... options, host, resource, issuer`) is not the code's: `options` can also follow `host` (unknown `Suite:Graph:Cloud` or no authority preset, `:166-169`) and follow `resource` (`DeviceCodeOptions.Validate`, `:177-186`); and `secret store` (`:71-74`) is not in the list. Every one is still before the sign-in, so the safety claim holds; the order sentence does not.
- A6 (Minor) Commit 1's message: "the three lock files gain that project's entry only". tests/Datasec.Suite.Server.Tests/packages.lock.json also gains the one dependency line under `datasec.suite.server` (allowed by P-r2-7). The squash PR body should say it (draft below does).
- A7 (Minor) `Program.cs:3-4` points to "README.md, Operator verbs" for the new verb; that section (src/Datasec.Suite.Server/README.md, not this lane's) does not list `universalprint-register`. STATUS records it as owed. Carry as a follow-up.

## 3. Gates relayed (seat's runs; I ran none)
| Gate | Kit / S2 / S4 prediction | Seat measured | Source |
|---|---|---|---|
| Whole run local | T+41 = 6380, failed 0 | 6339 -> 6364 (commit 1, +25) -> 6380 (commit 2, +16), failed 0 each | STATUS:12-13, `logs/p2-whole-test.log` (total 6380, failed 0) |
| Hosted, both legs | --total 6380 | linux 6380 skipped 4; windows 6380 skipped 21; run 48740110150 attempt 1 PASS | STATUS:15, `logs/job-linux.log`, `job-windows.log` |
| Rules | 1229 + files added that it scans | 1240 = 1229 + 11, local and hosted | STATUS:13, `logs/job-rules.log` |
| Unit/floor | 168/168 | 168/168 | STATUS:15 |
| Guard (portable) | 48/49 unless explained | 50/51; explained: AdminApi.dll + .pdb | STATUS:14; main run GUARD 48/49, head 50/51 (both by GET / job log) |
| Mutants | mHostRuleOff RF04; mNoBound RF03; mFenceOff UV03; mOffIsOn UV01; mSignerSha1 SG02 (not SG01) | exactly those, each alone in a whole suite run (AdminApi 111/1, 111/1; Server 1299/1, 1299/1; UniversalPrint 577/1); 5 of 5 undone equal | `logs/mt-*.log`, `gate/mutants_p1.json`, `mutants_p2.json` |
| Owned paths | 21 rows, planted ServerHost.cs fires | clean (21); control fired, quarantined | STATUS:12-13 |
| Census after | DeviceCodeOptions src 1 | src 1 (verb), tests 3; AdminApi in csproj 1, in HC 1; uprint-registry 3 | STATUS:18 |
- A8 (Minor, FOR RECORDS) The oxpd1-edition publish guard also grew by 2 and STATUS's GUARD CHANGE line does not say so: main run 48724887849 `GUARD: clean (46 files; edition oxpd1)` linux / 47 windows, head run `GUARD: clean (48 files; edition oxpd1)` / 49 (job logs, read by GET). The AdminApi ProjectReference is unconditional (no `SuiteEdition` condition, unlike Adapters.Oxpd2), and `packages.oxpd1.lock.json` gained it, so the OXPd1 edition now ships the admin API assembly and the verb. Consistent with "Universal Print for all use cases"; record it, and if the OXPd1 edition is not meant to carry the verb that is a later decision.
- A9 (Info) STATUS:10 records one shell command with `cd` into the clone (against the project's no-cd rule), nothing written outside the clone. STATUS:18: the literal census `new PrintRegistrationClient(` reads src 0 because the verb builds it target-typed (`:215`); UV08's needle is the literal `new DeviceCodeOptions(` the kit names, so a target-typed `DeviceCodeOptions x = new(...)` elsewhere would pass it (reader B's to weigh).

## 4. PR BODY

## PR BODY
**OXPd Universal Print: printer registration (operator verb, off by default) and the device-token issuer**

What changed
- New operator verb in the server executable: `universalprint-register --serial <key> --model <text> [--flavours secure,pull,direct]`. It runs in place of the host, has no route, and is OFF unless `Suite:UniversalPrint:Registration:Enabled` is exactly `on`. Every refusal comes before the sign-in and sends nothing. It signs an administrator in once by device code (the only source file that builds the device-code settings; a resource on the Graph host is refused; its handler follows no redirect and keeps no cookie), prints one prompt line (verification address and user code), then registers each flavour as one cloud printer named `<device table display name>_Secure|_Pull|_Direct`. The serial is never sent.
- Admin API project: `PrintRegistrationFlow` (one flavour end to end: submit, polls on the named wait up to a bound, host rule on both completion endpoints, certificate attach under the issuer rule, registry write; any other end deletes the local key record); `PrintRegistry` (one record per serial hash and flavour, one index record per registration id); `PrintRegistrationSettings`; `RegistrationKeysSigner`; `CloudDeviceTokenIssuer` (index -> entry -> id check, host rule on the device-token address from `AllowedHosts`, one challenge, signed assertion, one token request; no retry).
- Registration material: `RegistrationKeys.SignRs256` (RS256 by the stored key; key bytes cleared, key never on the surface).
- Server project references the admin API project. Lock files: the `datasec.suite.adminapi` entry and its two dependency lines in each of the three, plus the one dependency line under `datasec.suite.server` in the Server.Tests lock. HostCellTests H12's reference list gains the project.

Why
- Universal Print for all use cases (the product owner's ask of 2026-12-11) needs a printer registered as cloud printers and a device token per registration. Design choices (default flavours, name base, index record, issuer host rule, issuer exception type) are the coordinator's rulings, not the product owner's. Meets backlog 302 M4 (admin-only device-code fence in code) and I3 (no redirect), 191 for the registration path, 57 in part.

Measured (relayed from the seat's runs)
- 41 new cells (RF01-RF10, RG01-RG07, UV01-UV08, SG01-SG04, DT01-DT12); whole run 6339 -> 6380, failed 0. Hosted run 48740110150: linux and windows total 6380 (skipped 4 / 21), rules clean 1240 files, unit 168 of floor 168, secret-scan clean.
- Mutants, each red exactly as predicted: host rule off -> RF04; poll bound ignored -> RF03; Graph resource allowed -> UV03; absent switch = on -> UV01; SHA-1 for SHA-256 in the signer -> SG02.
- Publish guard: portable 48/49 -> 50/51 and OXPd1 edition 46/47 -> 48/49 (the admin API assembly and its pdb).

NOT RUN
- No tenant, Microsoft sign-in, registration service, device-token service, Universal Print, Graph, Azure, HP device or printer was called; every answer is a fake's, every host under example.test, every GUID synthetic. Whether the service accepts our signing request or assertion, which hosts it names for the device-token endpoint, and the real issuer certificate are UNMEASURED.

FOR RECORDS
- The Server README's "Operator verbs" section does not yet list `universalprint-register` (another lane's file): owed.
- No host container registers `CloudDeviceTokenIssuer` yet.
- The OXPd1 edition now carries the admin API assembly and the verb.
- An all-present run still signs in first (stated limit). A flavour failing after submit leaves any cloud printer the service made (no remote delete; later work).

Not deployed; not wired.

## Verdict
No Blocker, no Major. Minor: A4, A5, A6, A7, A8 (wording and records; none changes behaviour). Info: A1, A2, A3, A9.

VERDICT B3076A: GO
