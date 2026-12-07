# B2768B: UPSD design note: the Universal Print auto release store (owed 392)

**Drafter:** design agent B2768 (Opus) for Tuesday, Mon 2026-12-07 ~22:15 AEDT. Read-only. No code, no kit, no Azure, no device.
**Code read at:** OXPd_2 main `3db58c9373fb271efa0d5e91b60f7a2de907354d` by GitHub GET (OXPd's own `GH_CONFIG_DIR`). The local checkout (HEAD `6e2629bc`) does not hold this sha. `SV` = `src/Datasec.Suite.Server`, `PN` = `src/Datasec.Suite.Panel`. Every `path:line` is at 3db58c93.

## 0. BLUF

1. **The line, measured:** `SV/ServerHost.cs:142` `builder.Services.AddSingleton<IPanelAutoRelease, NotWiredAutoRelease>();`. That is the sweep's `:142`; item 392 said `:140`. `NotWiredAutoRelease` throws on every read and write (`SV/Panel/PanelAutoRelease.cs:100-109`).
2. **Where the store lives (default): in the host's own secret store,** the local one the host already opens. It costs no new resource, no Azure and A$0. The product's server runs on the customer's network, so an Azure store would add a cloud dependency the product does not have. The Azure option is named with its cost in §2.1 and is not the default.
3. **The key is the session's own user only.** The broker's held subject is the Entra `oid` the sign-in stated (`src/Datasec.Suite.Sessions/TokenBroker.cs:73,88,398`). It is read by the panel session's handle and device, never from a request value. It is hashed with the configured tenant into the record name.
4. **Failure class:** store failures map to `PanelAutoReleaseException`, which the routes already answer as `503` TryLater. Every other exception is caught in the adapter too, so none becomes the host's `500`.
5. **Link:** a "Your settings" link goes in the pick page's header (`PN/Apps/UniversalPrint/HeldJobsPage.cs:72-76`).
6. **Four uncovered branches:** four cells or rows in `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs`.
7. **Lanes:** UPSD-A (the subject read, Sessions library), then UPSD-B (store, wiring, failure class, cells), then UPSD-C (the link). They split by file and run in that order.

## 1. What is there now (measured)

- **Policy.** `PanelAutoReleasePolicy.Read` (`PanelAutoRelease.cs:45-65`) reads `Suite:UniversalPrint:AutoRelease` as `users`, `on` or `off`. Absent means users choose.
- **Store seam.** `IPanelAutoRelease.ReadAsync(PanelSession, CancellationToken)` returns `bool?` (null when the user never chose). `WriteAsync(PanelSession, bool, CancellationToken)` keeps the choice (`:76-83`). The interface summary already says "keyed by the panel session's own user and never by a value of the request" (`:72`).
- **The session carries no user.** `PanelSession` holds `Id`, `Handle`, `Device` and `FormKey` (`SV/Panel/PanelSessions.cs:166-184`).
  - It is opened at three sites: `SV/Panel/PanelRoutes.cs:119` (token entry), `SV/Oxpd1/PanelSignIn.cs:347` and `SV/Oxpd1/PanelPhoneSignIn.cs:565`.
  - The broker holds the user per live session as `state.SessionUser` (`TokenBroker.cs:398`), set from `grant.ObjectId` at sign-in (`PanelSignIn.cs:332`, `PanelPhoneSignIn.cs:549`, `SV/Oxpd1/AgentHandlers.cs:137`).
  - `ITokenBroker` exposes no read of it (`src/Datasec.Suite.Sessions/ITokenBroker.cs:6-38`).
- **Routes** (`SV/Panel/UniversalPrintRoutes.cs`):
  - `SettingsAsync` `:289-321`.
  - `AutoReleaseConfirmAsync` `:327-359`: a fixed policy is 403 at `:344-348`, and the read at `:350-355` (item 392 named `:346-349` at 89f9a3b5).
  - `AutoReleaseSaveAsync` `:366-436`.
  - `ReadOnAsync` catches only `PanelAutoReleaseException` and the device's give-up (`:452-468`).
  - The write catches the same two (`:417-430`). Any other exception leaves to the host, which is item 392's "host's 500".
- **The secret store.**
  - `ISecretStore` has `Put`/`TryGet`/`Delete`/`ListNames` (`src/Datasec.Suite.Secrets/ISecretStore.cs:9-33`).
  - Names are 1-200 characters of `[a-z0-9._/-]` (Secrets README "Names"). There is one record file per name, and a value holds 1 byte to 1 MiB (README:11, :54).
  - It assumes one process per partition (README Limits).
  - The host resolves it per call in the landed adapters: `SV/Oxpd2/SecretStoreDeviceVault.cs:7-10`, `SV/Oxpd1/SecretStoreCallbackHashStore.cs:9-14`.
- **No database in the server.** `src/Datasec.Suite.Data` (EF, `SuiteDbContext`) exists but is not referenced by `SV/Datasec.Suite.Server.csproj:3-18`. The test VM runs a PostgreSQL image (`deploy/azure/main.bicep:79,416`) that the host does not use.
- **Pick page.** Its header holds the refresh link plus `CommonLayout.HeaderLinks(CommonApp.UniversalPrint)` (`HeldJobsPage.cs:72-76`). CP1 landed that in this very commit. There is no settings link. The settings page's back link to the pick page exists (`PN/Apps/UniversalPrint/UniversalPrintStrings.cs:116`), and `SettingsTitle` reads "Your settings" (`:192`).

## 2. Design and Questions (each with a default)

### 2.1 Where the store lives

- **Q-UPSD-1, default (a): the host's own secret store, same partition.**
  - A new adapter, `SecretStoreAutoRelease : IPanelAutoRelease`, resolves `ISecretStore` per call, as the two landed adapters do.
  - **Record name:** `universalprint/auto-release/<sha256-hex of "<Suite:Entra:TenantId>/<oid>">`, lower-case hex. The store's name rule forbids upper case, and no oid or tenant appears in a name.
  - **Value:** ONE byte, `0x31` for On and `0x30` for Off. Any other value read counts as a store failure (§2.3).
  - **Cost:** A$0. No new resource. The data disk already exists (`main.bicep:474-485`).
  - **Limits to state in the README:**
    - There is one record file per user who ever chose.
    - `ListNames`, `Rewrap` and the maintenance pass open every record, so their cost grows with that count (Secrets README:64-68, :133).
    - A user who never chose has no record.
    - Nothing deletes a record when a user leaves. Q-UPSD-4 covers this.
- **(b) a separate partition** `settings` in the same root. Preferences would then stay out of the secrets' key ring and rotation. But it means a second `LocalSecretStore` instance in the host, and the host's DI registers one (`SV/README.md:508-509`). That is more wiring for no security gain on a bool.
- **(c) Azure Table Storage (test environment only), NOT the default.**
  - It would be a table in the EXISTING storage account `storageAccountName` (`main.bicep:61-64, :574`) in the OXPd test environment, so no new account is needed. Egress to Storage on 443 is already allowed (`main.bicep:176-184`).
  - **Cost estimate:** under A$0.10 a month at test volume. That figure is this drafter's estimate from Azure's public per-GB and per-10k-transaction table prices; no price was fetched, so it is UNMEASURED.
  - **NEEDS THE BOARD LINE** that the 12-03 grant requires ("Each new resource and its cost is posted on the live board as it happens", EXPIRING-GRANTS row "OXPd EMULATED CLIENT ENVIRONMENT", which `grep -n -i` finds at line **12**; the sweep said 13). Tuesday posts it, not a seat.
  - It also needs a storage identity and role for the VM, and an Azure SDK package in the server. Because a customer server would then depend on Azure for a printer preference, it is not proposed.
- **(d) the Suite.Data database:** it is not wired into the server today. That is an L-size lane on its own, so it is only listed.

### 2.2 The key: the session's own user only

- **Q-UPSD-2, default (a): read the subject from the broker.** A new interface `ISessionSubjects` goes in `src/Datasec.Suite.Sessions/`, with one method: `bool TryGetSubject(SessionHandle handle, string deviceSerial, out string? subject)`.
  - `TokenBroker` implements it from its live state (`TokenBroker.cs:398`), with the same handle-and-device match as `GetTokenAsync(SessionHandle, string)` (`ITokenBroker.cs:18`). A missed lookup is false and has the same shape as `SessionNotFound`.
  - Host DI registers the broker singleton as `ISessionSubjects` too.
  - A NEW interface, not a new member on `ITokenBroker`, so no existing fake of `ITokenBroker` breaks.
  - All three entries (`PanelRoutes.cs:119`, `PanelSignIn.cs:347`, `PanelPhoneSignIn.cs:565`) are covered with no edit to them.
- **(b)** add `User` to `PanelSession`, set at `Open`. That edits the two sign-in files, which PKD-A (B2768A) owns, and still needs the broker for the token entry.
- **Rule for the build:** the adapter takes the subject from `ISessionSubjects` with `session.Handle` and `session.Device` only. No form, query, header or cookie value reaches the name. A cell must prove that two sessions of two users on one device keep two values, and that one user on two devices keeps one value.
- **The tenant** in the hash is `Suite:Entra:TenantId` (`SV/README.md:533`), so a deployment moved to another tenant starts from On for every user.

### 2.3 Failure class

- **The adapter maps every failure to `PanelAutoReleaseException`:** `SecretStoreException` of any `SecretStoreError`, a value that is not exactly one byte of `0` or `1`, and a subject lookup that misses. So all of them stay inside the routes' existing `503` TryLater (`UniversalPrintRoutes.cs:464-466, :426-429`).
- `OperationCanceledException` from the request's own token is passed through unchanged, so the routes' give-up branch (`:460-463`, `:422-425`) still answers no page.
- **Q-UPSD-3, default (a): also catch any other exception in the adapter** and rethrow `PanelAutoReleaseException`, with no inner exception, which matches its fixed message rule at `PanelAutoRelease.cs:85-92`. This closes item 392's "a failure of a real store other than the store's own exception would surface as the host's 500".
  - (b) let unknown exceptions reach the host as `500`, as the held-jobs routes do.
- **Nothing is logged** with a subject, a name or a value.

### 2.4 Retention

- **Q-UPSD-4, default (a): no deletion in this lane.** A record is one byte per user. The README names the limit, and an operator `secret-delete` is not built.
- (b) delete the record when the user turns the setting back to On (On is the default), so only Off is stored. The store then holds only users who opted out, and the write path becomes `Delete` for On.

### 2.5 The settings link from the pick page

- One link, "Your settings" (reusing `UniversalPrintText.SettingsTitle`, so no new string to translate), to `UniversalPrintPaths.Settings` (`PN/Apps/UniversalPrint/UniversalPrintPaths.cs:31`). It goes in the pick page's header place, beside the refresh link (`HeldJobsPage.cs:72,76`).
- **Q-UPSD-5, default (a): always drawn.** Under a fixed policy the settings page shows the administrator's value read-only (`UniversalPrintRoutes.cs:305-309`), so the link is never dead.
  - (b) drawn only while users choose. The page would need a new view field and the route would read the policy.
- Whether the header fits at the Compact profile is UNMEASURED. The same open point stands for CP1's links in the sweep §6.
- Whether the pick page's list-unavailable `503` state draws the same header was not read.

### 2.6 The four uncovered branches (from item 392), as cells

All four go in `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs`, using the landed `FakeAutoRelease` (`:1211`, registered at `:1089`).

1. **The change's form over its bound:** `413` with no body, and no read or write (`UniversalPrintRoutes.cs:380-385`). New rows in UP29 (`:730-736`) copy the release's 413 pattern (`:150-153`).
2. **A read or write the device gave up:** the request is aborted during the read on settings, confirm and save, and during the write on save. Each gives no page and no write after the abort (`:460-463`, `:473`, `:422-425`). A new cell UP34.
3. **The confirmation with a stored On:** it offers Off. UP27's rows are only `never` and `off` (`:691-692`); add the row `on`.
4. **An invalid value under a fixed policy:** `400` General, because `auto` is judged (`:394-399`) before the policy (`:402-406`). Add fixed-policy rows to UP29.

**Plus a changed cell:** UP32 (`:796`) asserts the host's own registrations answer 503. When the host wires the real store, UP32 must be rewritten to prove the host now registers `SecretStoreAutoRelease`, and that a temp-folder store keeps a value across two requests.

## 3. Build lanes, split by FILE

| Lane | Owned paths (only these) | Size / gate | Order |
|---|---|---|---|
| **UPSD-A** subject read | NEW `src/Datasec.Suite.Sessions/ISessionSubjects.cs`; `src/Datasec.Suite.Sessions/TokenBroker.cs` (implements it); `src/Datasec.Suite.Sessions/README.md` (one paragraph); NEW `tests/Datasec.Suite.Sessions.Tests/SessionSubjectsTests.cs` (the handle and device must both match; a miss has the shape of `SessionNotFound`) | S / Opus / G1 + security review (it reads a subject) | first |
| **UPSD-B** store, wiring, failure class, cells | NEW `SV/Panel/SecretStoreAutoRelease.cs`; `SV/Panel/PanelAutoRelease.cs` (summary text only; `NotWiredAutoRelease` kept for cells); `SV/ServerHost.cs` (line `:142` only, plus one `ISessionSubjects` registration line); `SV/Panel/UniversalPrintRoutes.cs` (class summary `:43-56` text only); `SV/README.md` (the settings routes `:469-484` and its Limits; the "does not wire" list that 393 fixed); `tests/Datasec.Suite.Server.Tests/PanelUniversalPrintCellTests.cs` (§2.6 plus UP32); NEW `tests/Datasec.Suite.Server.Tests/AutoReleaseStoreCellTests.cs` (name rule, the two-user and two-device keying, value bytes, the failure map) | M / Opus / G1 | after UPSD-A lands |
| **UPSD-C** the link | `PN/Apps/UniversalPrint/HeldJobsPage.cs` (`:72-76`); `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs`; `PN/Apps/UniversalPrint/README.md` | S / Opus / G1 | independent of A and B; can run beside them |

- **Disjointness:** A and B share no file. C shares none with A or B.
- **Contact with PKD (B2768A):** both edit `SV/ServerHost.cs` (B at `:142`; PKD-A near `:103`) and `SV/README.md` (different sections). Run them in sequence, or split by hunk.
- **Contact with B2721F P2:** it also owns `SV/ServerHost.cs` and `SV/README.md`, so the same rule applies.
- **Contact with CP1:** none left. CP1's `HeldJobsPage.cs` change landed in 3db58c93 (its file list holds it), so UPSD-C follows it.
- **Closes:** 392 when B and C have landed. A alone closes nothing.
- **No Azure in any lane** under default (a). Under Q-UPSD-1 (c), a lane is added and the board line comes first.

## FOUND / TESTED / HOW

**FOUND:**
- The unwired store is at `ServerHost.cs:142`.
- The panel session carries no user, while the broker holds it (`TokenBroker.cs:398`) with no public read. That gap is the real blocker of "keyed by the session's own user only", and lane A fills it.
- The local secret store fits a one-byte preference at A$0, with a stated per-record cost.
- CP1 already landed the pick page's header, so the link lane is free.
- The four branches are confirmed uncovered by reading UP25-UP33's rows (`:648-816`): UP27 has no `on` row, UP29 has no 413 row and no fixed-policy row, and no cell aborts the request.
- The grant row is at EXPIRING-GRANTS line 12, not 13.

**TESTED:** nothing was run. No build, no test, no Azure, no device. Claims are reads at the sha.
- Control: `NotWiredAutoRelease` matches 5 lines across `ServerHost.cs`, `PanelAutoRelease.cs`, `UniversalPrintRoutes.cs` and `README.md`, and `ServerHost.cs:142` is the one registration.

**NOT tested or UNMEASURED:**
- The Azure table price.
- Whether the Compact header fits.
- The list-unavailable state's header.
- Store throughput with many users.

**HOW:** `gh api -X GET` (OXPd's own `GH_CONFIG_DIR`), with files copied to the session scratchpad. EXPIRING-GRANTS was read by grep only. Nothing was written outside this file and B2768A. No `cd`.

DESIGN B2768B: DONE
