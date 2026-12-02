STARTABLE: YES (once Tuesday stamps S1-S8 and, by default, re-pins S2 to main `d4b212aa`. That main is BASE `7e2c053c` plus the squash of pull request 149 (panel docs), which touches none of this lane's paths. Q-D0 needs Tuesday's eye first: the product owner's answer 5 of 2026-11-30 says "device code is not built unless a customer's policy needs it". The default reads that answer as about the panel's user sign-in, not the admin registration sign-in.)

# B2531 lane D (U5a, seat X217): device-code admin sign-in, drafter report

Drafter B2531D: read-only, Opus, for Tuesday s368. First `date` was `Thu  3 Dec 2026 10:21:58 AEDT`; last before this report was `10:32:17 AEDT`.

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2531D_SEAT-X217_oxpd2-up-device-code.md` (266 lines), with its `.measured` sidecar beside it. `stamp_check.py` printed `212 claims, 212 measured, 0 not measured` and exited 0. `grep -c -F '____'` on the kit gives 9 (S1-S8 and the last line).

Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2531D/`, holding:
- `base/`: the `7e2c053c` tarball, 1027 files, 0 archive paths matching certificates, keys, `.key` or `.pem`.
- `hosted/`: main's linux, windows and rules job logs.
- `seat-tools/`: 6 tools.
- `docs-read.txt`: the quoted lines of the two public pages.
- `tools/fill_sidecar.py`.

## BLUF
- **The lane:** a new folder `src/Datasec.Suite.Identity.Entra/DeviceCode/` and a new test folder `tests/Datasec.Suite.Identity.Entra.Tests/DeviceCode/`. **9 new files (all `A`), 0 changed. No csproj, lock, slnx or props line is needed.** Both projects pick up subfolders with no `Compile` item; the control is AdminApi's `UniversalPrint/` folder, which compiles the same way. The test project is already in the slnx.
- **Gate:** ONE G1 gate on Opus 5.5, round 1 of 2.
- **Cells:** 15 cells, 37 cases: 10 Facts, and 5 Theories with 27 rows. The Entra executable is predicted to go from `Total: 58` to `95`.
- **Mutants:** 15, each decided by its own cell clause.
- **Hosted prediction:** S2's total + 37 and rules + 9. At `7e2c053c` that is 4438 and 1036; pull request 149 has since landed, so take S2's numbers.
- **Design:**
  - It is a **public client**: no credential and no Authorization header, per A3 `:116` and Microsoft's poll table. So it cannot reuse `EntraTokenClient.PostAsync`, which writes the confidential credential at `:63`. It also cannot reuse `EntraError`, which has no declined or expired member; it gets its own transport and its own `DeviceCodeError`.
  - The scope is exactly `<resource>/.default`.
  - It waits the interval BEFORE every poll. No interval means 5 s, and each `slow_down` adds 5 s (RFC 8628; Microsoft's page lists no `slow_down`).
  - No poll is sent at or past the deadline. The deadline is `expires_in` capped at `MaxWait`, 15 minutes by default.
  - `authorization_declined`, `access_denied`, `expired_token` and any unknown word end the wait. A prompt can be used once.
  - The grant is an `IGraphTokenSource`, the type `PrintRegistrationClient` takes as `adminTokens`. It is valid until expiry, never refreshes, and the token is never read.
- **Partition:** disjoint from X211, which is forbidden Entra paths by its own kit `:30`; from X213; from pull request 149, now landed; and from lanes A, B and C. No overlap, so no STOP.

## Facts re-measured (instrument; control)
- **GitHub GETs** under OXPd's GH_CONFIG_DIR:
  - main was `7e2c053c` at 10:22. At 10:32 it was `d4b212aa` (compare: ahead 1, behind 0; the one commit is #149, 10 panel files).
  - Open pull requests: 0 at 10:32.
  - `matching-refs/heads/b2531`: 0 (control `b25`: 9).
- **Main's push run 46987777940**, attempt 1, all 7 checks success, read from the job logs with `--allow-escape-sequences`:
  - linux: `total: 4401` x2, skipped 4, failed 0, GUARD 40 / 38.
  - windows: `total: 4401` x2, skipped 21, GUARD 41 / 39.
  - rules: `Ran 146 tests`, floor 146, `RULES: clean (1027 files)`.
- **Entra test census:**
  - Indented counts: `[Fact` 16, `[Theory` 7, `[InlineData(` 42, which gives 58 cases. Column 1 reads 0.
  - Labels in use: E01-E22. `DC` is unused.
  - Per-assembly totals are not printed in the hosted log; only `passed (1s 738ms)` is.
- **Pointers**, all by `grep -n`/`awk`/`cat -n` at BASE:
  - `EntraTokenClient.cs:57/63/174`, `EntraOptions.cs:24/42/100/112`, `EntraException.cs:62`, `FormWriter.cs:11`.
  - `GraphToken.cs:13/33` (`Value` is internal; the Graph csproj's only InternalsVisibleTo is Graph.Tests).
  - `IGraphTokenSource.cs:7/12`, `PrintRegistrationClient.cs:76/96`.
  - Entra `README.md:39/116` (the "No device code" lines).
  - `EntraFakes.cs:15/66/97/147/184/327/352`, `EntraTests.cs:586`.
  - `Graph/TimeProviderDelay.cs:4` (internal, so not reusable).
- **Records:**
  - A3 `:114-116` (devicecode endpoint, `{resourceUri}/.default`, public client) and `:120` (the Workpath tid/role checks only log).
  - 02_architecture `:561` (registration: device code or auth code, nothing stored).
  - CLARIFICATIONS `:2010` (answer 5) and `:1588` (device code not built, a coordinator choice).
- **Documented:**
  - Microsoft's page (https://learn.microsoft.com/en-us/entra/identity-platform/v2-oauth2-device-code, ms.date 2025-01-04, updated 2026-06-15): fields, the 15-minute default, grant_type, the four error words (no `slow_down`), and "Don't attempt to validate or read tokens for any API you don't own".
  - RFC 8628: interval default 5, `slow_down` +5 s, `access_denied`, wait before each request.
- **Toolchain and seat state:**
  - dotnet `10.0.404`; heavy-slots `2\n`.
  - `.tools` has 0 `x217|b2531` names (control `x21`: 3).
  - 1 live OXPd2 pane; load at 10:24 was `10.68 14.24 10.56`.
- **Tools:** sha256 of the 6 tools equal X211's list, and heavy.py is `df9add82...` as commissioned.
- **Model:** OXPd `CLAUDE.md:7`; `models_latest.json:17` `claude-opus-5-5`; routing C2 `:92`, G1 `:108`.

## D-decisions (Tuesday's defaults in the kit)
- **D1** `DeviceCodeOptions`: authority, tenant and client are judged by `EntraOptions`, so no tenant alias. The resource is https with path `/`. `Scope` is the origin plus `/.default`. RequestTimeout 30 s, MaxAnswerBytes 65536, MaxWait 15 min.
- **D2** `DeviceCodeSignIn`:
  - `StartAsync`: validates the answer fields; `message` is not read; interval 1..60 or absent.
  - `WaitAsync`: one use; wait, then a deadline check, then poll; the word table; `refresh_token` and `id_token` are not read.
  - Own send: no credential, bounded read, buffers cleared.
- **D3** `DeviceCodePrompt` and **D4** `DeviceCodeGrant : IGraphTokenSource`: both have redacted `ToString`.
- **D5** `DeviceCodeError` (9 members) and `DeviceCodeException`, with fixed messages.
- **D6** `IDeviceCodeDelay` plus a TimeProvider default. This is the one `Task.Delay` the lane adds.
- **D7** the folder README.
- **Red proof:** a stub of `DeviceCodeSignIn` that throws, predicting DC01-13 and DC15 red and DC14 green. This replaces X211's "tests compile against BASE" form, which is impossible for a new module.

## Q-questions for Tuesday (default first)
- **Q-D0:** build it despite the product owner's answer 5? **Default: yes.** His words are about the panel's user sign-in screen; design `02:561` names device code for the admin registration sign-in. Alternative: card him first, which makes U5a, U5b and the device run wait. **This is the one item I would not stamp unread.**
- **Q-D1:** the scope. **Default: only `.default`.** Alternative: add `openid profile offline_access`.
- **Q-D2:** the module README's two stale "No device code" lines. **Default: leave them, since they are outside the plan's owned paths, and name them for records or U5b.** Alternative: add that README to this lane's paths as an `M` row.
- **Q-D3:** a transport failure during the wait. **Default: it ends the wait.** Alternative: the RFC's backoff.
- **Q-D4:** the token's tid. **Default: not read**, per Microsoft's warning. Alternative: parse it and refuse another tenant.
- **Q-D5:** the deadline. **Default: the life is capped at 15 min.** Alternative: Workpath's 90% of the life.
- **Q-D6:** the delay. **Default: its own `IDeviceCodeDelay`.** Alternative: reuse `IGraphDelay`.
- **Q-D7:** the red proof. **Default: the stub.** Alternative: mutants only.
- **Q5:** Opus, ONE G1 gate, round 1 of 2.
- **Q6:** X217, `b2531d-x217`, branch `b2531d/x217-entra-device-code`, pane `Datasec/OXPd2-X217`, READY at Step 0 + 240.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | Source |
|---|---|---|
| 0 | the kit, S1-S8 | Tuesday's stamp |
| 1 | `<src>`; origin; S2 numbers | drafter scratch; GitHub; stamp |
| 2 | files at BASE | Step 1 clone |
| 3 | THE DECISIONS; reading | kit; Step 2 |
| 4 | built BASE; files; stub text; empty keep-compile | Steps 1, 3 |
| 5 | compiled tree; json; empty keep | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; words.py; message file | Steps 6, 1 |
| 8 | commit; origin/main; hosted3.py; S2 | Steps 7, 1; stamp |

## UNMEASURED
- Every Microsoft Entra answer: no tenant was called.
- Whether the registration app has public client flows on (design risk R7).
- The print resource per cloud, and the client id (OQ-9).
- The Entra executable's local total of 58 is DERIVED from the census, not run.
- No C# was compiled, including `Task.Delay(TimeSpan, TimeProvider, CancellationToken)` (GENERAL KNOWLEDGE), the reflection read of `GraphToken.Value`, and every mutant row.
- Mutant MATCH: in particular, `mDeadlineIgnored` reddens DC08 only through the 10 s guard (DERIVED).

## Outside the fences (disclosure)
- **Read beyond the base tree:**
  - project records A3, 02_architecture and CLARIFICATIONS, by grep/sed (no `Source_Documents/`);
  - two public pages fetched read-only (Microsoft Learn and RFC 8628), with no project data sent.
- **Not read:** no card store, `briefs_staged`, scoreboard or ledger.
- **Written:** only the kit, its sidecar, this report and the scratch folder. The kit and sidecar were written with Write/Edit and the sidecar filler. Nothing was written in the project.
- **Not run:** no git write, no clone, no build, no device, tenant, Azure, Jira or browser call.
