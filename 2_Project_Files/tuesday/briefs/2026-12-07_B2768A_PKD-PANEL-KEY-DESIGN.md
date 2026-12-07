# B2768A: PKD design note: panel key enrolment, single-use proof, start bound by device (owed 389, 390, 391; PR 223 Minor-A, C-341)

**Drafter:** design agent B2768 (Opus) for Tuesday, Mon 2026-12-07 ~22:10 AEDT. Read-only. No code, no kit, no Azure, no device.
**Code read at:** OXPd_2 main `3db58c9373fb271efa0d5e91b60f7a2de907354d` by GitHub GET (`gh api ... contents/<path>?ref=<sha>`, OXPd's own `GH_CONFIG_DIR`). The local checkout's HEAD is `6e2629bc` and does not hold this sha (`git cat-file` printed "bad object"). It was not fetched. Every `path:line` below is at 3db58c93. `SV` = `src/Datasec.Suite.Server`.
**HP text read at:** the NAS library copy `.../OXPd/OXPd1-NET-Java/Docs/` (`oxpd-architectural-overview.md`, `oxpd-browser-use-model-and-ui-configuration-service-specification.md`, cited as ARCH and BROWSER) and analysis report C1.

## 0. BLUF

1. **389 (where the key is made and kept):** the server makes it with a new operator verb beside `oxpd1-onboard-agent`. The verb writes it into the button's InitialPostQueryFormatString through the landed onboarding engine. Only its **SHA-256** is kept, in the host's secret store, the way the callback credential's hash is kept today (`SV/Oxpd1/SecretStoreCallbackHashStore.cs:9-18`). The key is never stored on the server. So a reader of the store gets no key, which answers I-1.
2. **390 (single-use proof):** a **server context id cannot do it.** HP returns a server context id only on *callbacks* (ARCH:178-180). The top-level button record has no such field (BROWSER:735-741; `ServerContextId` matches 0 lines of BROWSER, control `browserTarget` matches 1). The button POST does carry a device-made **UIContextId** in a header (BROWSER:792, ARCH:152). The server cannot tell a real one from an invented one without a device call, and which call is safe for that is UNMEASURED. The one proven way to make the proof single-use is to **rotate the key on every press**, at one admin SOAP write per press. Default: do not build single-use now. Measure the header first.
3. **391 + Minor-A (the bound):** both entries prove the device *before* the bound. So the bound can key on the **proven serial** instead of `RemoteIpAddress` (`SV/Oxpd1/PanelSignIn.cs:231`, `SV/Oxpd1/PanelPhoneSignIn.cs:447`). Forwarded addresses stay refused (`SV/ServerHost.cs:117-119`), and the connector delivers every stream from `127.0.0.1` (`deploy/azure/site/azbridge/server.azbridge.yml:7`).
4. **Lanes:** PKD-A (bound and proof via the store) and then PKD-B (the enrolment verb). They run in sequence because they share `SV/ServerHost.cs` and `SV/README.md` (split by section). PKD-M is a read-only measurement at the next printer hour, not a code lane.

## 1. What is there now (measured at 3db58c93)

- **The hash in the table.** `PanelDevice.PanelKeySha256` is at `SV/Panel/PanelDevices.cs:25`. It is read from configuration `Suite:Devices:<i>:PanelKeySha256` at build (`:151-157`). It is optional, and with no hash the device has no sign-in on open (`:22-23`).
- **The check.** `ProvesDevice` is at `SV/Oxpd1/PanelSignIn.cs:259-268`. It takes 43 base64url characters, SHA-256s them and compares in fixed time against the table's hex. It is called by the redirect entry (`SV/Panel/PanelRoutes.cs:95`) and the phone entry (`SV/Oxpd1/PanelPhoneSignIn.cs:429`).
- **The bound, both entries.**
  - Redirect: `caller = context.Connection.RemoteIpAddress` at `PanelSignIn.cs:231`, then `StartTable.TryTake(caller)` at `:232`.
  - Phone: the same at `PanelPhoneSignIn.cs:447-449`, in its own table ("counted apart", `:357`, `:393-394`).
  - Both tables allow 6 per 60 s (`SV/Oxpd1/SignInRoutes.cs:44,47`) and track at most 1024 callers (`PanelSignIn.cs:212`, `PanelPhoneSignIn.cs:389`).
  - The agent's start keys the same way (`SignInRoutes.cs:120-121`). It carries no panel key, so nothing below can key it by device: it is out of scope.
- **Order inside each entry.** The device and its key are proven before the bound. Redirect: `PanelRoutes.cs:92-96`, then `StartAsync`. Phone: `PanelPhoneSignIn.cs:426-431`, then `StartAsync`, where a live binder resumes before the bound (`:441-445`) and only then is the bound taken (`:447-453`).
- **The button writer.**
  - `Oxpd1TopLevelButton.InitialPostQueryFormatString` (`src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Writer.cs:349-358`) takes 1-1024 printable ASCII characters.
  - The only producers of a button register are the lab verb `oxpd1 write --write RegisterTopLevelButton --button-post <format>` (`src/Datasec.Suite.Lab/Commands/Oxpd1/Oxpd1Command.cs:662-677`) and the onboarding engine (`src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs:100`, which takes a `buttons` list).
  - Its one server caller passes `[]` (`SV/Oxpd1/Oxpd1OnboardAgentVerb.cs:279`).
  - So the M577's key reached its button on a lab process's command line (BACKLOG 389 Symptom).
- **The pattern to copy.** `Oxpd1CredentialedOnboarding.OnboardAsync` (`:100-135`) works in this order:
  1. a dry run;
  2. the credential issued only when executing (`:111`);
  3. ONE executed run;
  4. the credential forgotten unless the manifest says Written or MayBeWritten (`:128-135`).

  Its hash store resolves the secret store per call, so a store that cannot open fails that call and not the start (`SecretStoreCallbackHashStore.cs:9-14`).
- **Device facts (HP text).**
  - A register with an existing button id overwrites it (BROWSER:738).
  - A button read in this client returns ids only (`Oxpd1Writer.cs:487-488`), so a read-back cannot confirm which key the device holds.
  - Of the macros, `$DEVICE_SERIAL_NUM$` and `$AUTHUSER_OPAQUEAUTHNTOKEN$` are the ones the entry string uses (`SV/README.md:230-238`; `tests/Datasec.Suite.Lab.Tests/Oxpd1/Oxpd1ButtonPostTests.cs:15`).

## 2. Design and Questions (each with a default)

### 2.1 Key made and kept (389)

- **Made:** by a new server operator verb `oxpd1-enrol-panel-key` with these arguments: `--serial <s> --button-id <uuid> --button-title <t> --button-target <https> [--button-position n] [--rotate] [--execute]`.
  - It runs on the server's machine with the host stopped, as `secret-put` does. The store assumes one process per partition: `src/Datasec.Suite.Secrets/README.md` Limits; `SV/README.md:547`.
  - It makes 32 random bytes and writes them as base64url (43 characters, `PanelSignIn.cs:196-197`).
  - It builds the format string `token=&device=$DEVICE_SERIAL_NUM$&panelkey=<key>`, using the entry's own no-token condition (`PanelRoutes.cs:92`).
  - It registers the button through the onboarding engine: one dry run, then ONE executed run, as `OnboardAsync` does.
  - It prints one line, never the key, the hash or the serial. That is the verb rule at `Oxpd1OnboardAgentVerb.cs:19-20`.
- **Kept:** only the SHA-256, in the host's secret store, under `oxpd1/panel-key-hashes/<sha256-hex of the serial>`. This mirrors `oxpd1/callback-hashes/` (`SecretStoreCallbackHashStore.cs:13-18`).
  - The key itself exists only in the verb's memory, which is cleared after the run, and in the device's button record.
  - Nobody who reads the store gets a key, and no operator ever holds one. That closes the "store of every key" exposure of I-1.
- **Q-PKD-1:** where the check reads the hash.
  - **Default (a):** the store first. The configured `PanelKeySha256` is read only when the store holds no record for that serial, which keeps the M577's hand-placed key working until it is re-enrolled.
  - (b) store only, removing the configuration key now. That breaks the M577 until it is re-enrolled.
  - (c) configuration only: no change, and 389 stays open.
- **Q-PKD-2:** rotation (`--rotate`).
  - **Default (a):** a two-slot record. The verb puts the new hash as `pending` beside `current`, and the check accepts either. It overwrites the button (same id, BROWSER:738).
    - On `Written`, it promotes `pending` to `current` and drops the old one.
    - On `MayBeWritten`, it keeps both and prints an owed line to run it again.
    - A read-back cannot settle which key the device holds (ids only).
  - (b) a single slot. Presses fail between the hash swap and the button write, and a failed write locks the device out.
- **Q-PKD-3:** the `device` field.
  - **Default (a):** `$DEVICE_SERIAL_NUM$`, as the landed entry string uses it.
  - (b) the literal serial from the table.
  - How the M577 expands the macro inside this string is UNMEASURED. The dry run of C-343 pressed the second button, but its string was not read here.
- **Exposure that stays (named, not fixed):**
  - Whoever holds the device's admin password can overwrite the button. Whether HP's `GetTopLevelButtonRecord` or the device's own web pages *show* the format string is UNMEASURED. This client reads ids only.
  - Whether the M577 checks the server's certificate on the first POST is UNMEASURED (BACKLOG 389).

### 2.2 Single-use proof (390)

- **Finding: the BACKLOG premise does not hold.** 390 says a single-use proof "waits on a server context id bound to the device". HP defines server context ids for callback specifications only (ARCH:178-180), and the button record's fields are browserTarget, description, icon, id, requestedPosition and title (BROWSER:735-741). So no server context id reaches the button's POST.
- **What a press does carry:** a device-made UIContextId in the request header (BROWSER:792, "Just as with the normal topLevelButton case ... provided to the URI in the HTTP request header"; ARCH:152).
  - It is fresh per browser invocation, but it is not secret from a forger: any client can invent a header.
  - To use it as proof, the server would have to make one device call that the device rejects unless the id is current (ARCH:152). The candidates found here all have side effects: `EndUserSession` signs out, and Priority-Print-Enter blocks other IPP clients (C1:230). No read-only check was found.
  - That `SV/README.md:240` lists `OXPd.UIContextId` on a form POST as UNMEASURED still stands.
- **Q-PKD-4:** single-use.
  - **Default (a):** do not build single-use now. 2.1 already narrows who can hold the key: the device's admin and anyone they give it to, and never a store reader. At the next printer hour, run PKD-M: record whether the M577's button POST carries `OXPd.UIContextId` and the header's form. Decide (b) or (c) on that record.
  - (b) **per-press rotation:** after each proven start, the server issues a new key and overwrites the button. One admin SOAP write per press, a race between two presses, and a lockout when a write fails, which the two-slot record of Q-PKD-2 softens. This is the only route proven single-use by the text.
  - (c) a **UIContextId check:** needs a side-effect-free device call that validates the id, which no read has found.
- **The coordinator's to note:** 390's "Why deferred" names a value that cannot exist for this path. A records pass should amend it with this note's finding (Tuesday's call; nothing here edits BACKLOG).

### 2.3 Start bound keyed by the device the key proves (391 and Minor-A, both entries)

- **Design:** in both `StartAsync` methods, the caller key becomes `"device:" + serial`, using the serial the proof just passed: `device` at `PanelSignIn.cs:229`, `device.Serial` at `PanelPhoneSignIn.cs:439`. It replaces `RemoteIpAddress` at `:231` and `:447`.
  - The figures stay 6 per 60 s per device (`SignInRoutes.cs:44,47`).
  - `MaxCallers` (1024) becomes a bound on devices. A device table above 1024 should be refused at build, or the table sized to the device count.
  - An unproven request never reaches the bound: it is answered 400 before any Entra work (`PanelRoutes.cs:92-96`; `PanelPhoneSignIn.cs:426-435`). So no per-address bound is lost that guarded anything costly.
  - The global bounds still hold: 32 held starts (`PanelSignInFlow.MaxStarts`, `SV/README.md:267`), and the phone's one start per device (`SV/README.md:285`).
- **Q-PKD-5:** budgets.
  - **Default (a):** separate budgets per entry (redirect and phone), each per device, as the tables are separate today (`PanelPhoneSignIn.cs:393`).
  - (b) one shared per-device budget of 6 across both entries.
- **Q-PKD-6:** keep an address bound beside it?
  - **Default (a):** no. Behind the connector every address is `127.0.0.1`, and the host refuses forwarded headers (`ServerHost.cs:117-119`).
  - (b) keep a per-address bound raised to, say, 60 per minute as a fleet ceiling.
- **Order rule for the build:** the bound must stay AFTER the proof and AFTER the phone's resume (`PanelPhoneSignIn.cs:441-445`), so a resumed entry costs no budget, as today.

## 3. Build lanes, split by FILE

| Lane | Items | Owned paths (only these) | Size / gate | Order |
|---|---|---|---|---|
| **PKD-A** | 391, Minor-A, 389 server half (check reads the store) | `SV/Oxpd1/PanelSignIn.cs` (caller key `:231`; `ProvesDevice` reads the store via an interface); `SV/Oxpd1/PanelPhoneSignIn.cs` (caller key `:447`); NEW `SV/Oxpd1/SecretStorePanelKeyStore.cs` (prefix `oxpd1/panel-key-hashes/`, two slots); `SV/Panel/PanelDevices.cs` (summary text: the configuration hash is the fallback); `SV/ServerHost.cs` (ONE registration line beside `:103`); `SV/README.md` (sections: the sign-in on open `:263-276`, phone `:278-290`, device table row `:591`, Limits `:718-727`); tests `tests/Datasec.Suite.Server.Tests/SignInOnOpenCellTests.cs`, `PanelPhoneSignInCellTests.cs` (C12 `:418` becomes per device), NEW `PanelKeyStoreCellTests.cs` | M / Opus / G1 + security review (an auth path) | first |
| **PKD-B** | 389 enrolment and rotation | NEW `SV/Oxpd1/Oxpd1EnrolPanelKeyVerb.cs`; `SV/Oxpd1/Oxpd1OnboardAgentVerb.cs` (`IsVerb` `:67-69` and dispatch only); NEW `src/Datasec.Suite.Onboarding/Oxpd1PanelKeyEnrolment.cs` (dry run, issue, ONE run, keep or forget: the `OnboardAsync` shape); `SV/README.md` (section "Operator verbs" `:640` only); NEW tests `tests/Datasec.Suite.Server.Tests/Oxpd1EnrolPanelKeyVerbTests.cs`, `tests/Datasec.Suite.Onboarding.Tests/PanelKeyEnrolmentTests.cs` | M / Opus / G1 + security review | after PKD-A lands (it uses A's store class) |
| **PKD-M** | 390 measurement | no repository path. One read-only capture at the M577 hour: whether the button POST carries `OXPd.UIContextId`, and the raw `device` value. No device write. | S / Tuesday's printer-hour kit | any time X-seat holds the M577 |

- **Disjointness:** A and B share only `SV/README.md`, split by section. Run them in sequence anyway.
- **Contact with B2721F P2 (queued):** P2 also edits `SV/ServerHost.cs` and `SV/README.md` (B2721F §lanes, line 80). Run PKD-A after P2, or split those two files by hunk.
- **No contact** with UPSD (B2768B), whose files are `UniversalPrintRoutes.cs`, `PanelAutoRelease.cs`, `PanelSessions.cs`, `HeldJobsPage.cs`, `ServerHost.cs` `:142` and the README's Universal Print section. The one shared file is `ServerHost.cs`, and the two touch different lines.
- **Not in any lane:** the agent start's caller key (`SignInRoutes.cs:120`), which has no device proof. Re-enrolling the M577 is a device write: Tuesday's kit, on the 11-27 printer grant, after PKD-B lands.

## FOUND / TESTED / HOW

**FOUND:**
- The proof precedes the bound in both entries, so a device-keyed bound is a two-line change plus its table size.
- A server context id cannot reach a top-level button POST (HP text), so 390's stated blocker is not the route. Per-press rotation is the only text-proven single-use route.
- A hash-only store on the landed callback-credential pattern closes 389's I-1 exposure.
- The landed onboarding engine already takes buttons, and its one server caller passes `[]`.
- Main 3db58c93 is not in the local checkout.

**TESTED:** nothing was run. No build, no test, no device, no host HTTP, no Azure.
- Code claims are reads of the files at the sha via GitHub GET.
- Positive and negative controls: `ServerContextId` matches 0 lines of BROWSER (`grep -i`), and `browserTarget` matches 1. `RemoteIpAddress` matches 3 code lines in SV (`PanelSignIn.cs:231`, `PanelPhoneSignIn.cs:447`, `SignInRoutes.cs:120`).

**NOT tested or UNMEASURED:**
- The M577's header set on a button POST.
- Macro expansion inside this string.
- Whether the device's web pages or HP's record read show the format string.
- Certificate checking on the first POST.
- Microsoft behaviour.

**HOW:** `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`, with files copied to the session scratchpad. HP text was read on the NAS library copy. Nothing was written outside this file and B2768B. No `cd`.

DESIGN B2768A: DONE
