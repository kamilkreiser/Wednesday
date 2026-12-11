# VERDICT X479 Reader B (security), commission B3096 (shape B3075 Reader B, plus B3096 'Reader B first jobs')

Reader B, model claude-opus-5-5. Started `date` Fri 11 Dec 2026 22:16:21 AEDT; written Fri 11 Dec 2026 22:19:20 AEDT (`date`).
Read verbs only: `gh api -X GET` (GH_CONFIG_DIR by path) and `git --no-optional-locks show/diff/grep/log` in the lane clone. No build or test was run, and no file under `!CODING` was written. Every run figure below is **RELAYED from STATUS and the lane logs, not re-run**.

## Inputs read
- Commission B3096 and commission B3075, both read whole.
- The stamped kit B3079A, read whole (69 lines, S1-S8, last line `READ-WHOLE-BY-TUESDAY: DONE`).
- CHECK-RECEIPT B3083A, read whole.
- Rulings B3083, read whole. Drafter report B3079, read whole.
- ANSWER-1 (s561) and ANSWER-2 (s562).
- STATUS (last line `READY B3079A-X479: 638ec6f1c09a86b2b10b0ae42b3b1653f92c5bb7`).
- The project's CLAUDE.md.
- REBASE-RECEIPT: not read past its file list. Its S2/S4 content is quoted in the kit's Stamp, which was read whole.

## Subject (GET at 22:16:41 AEDT)
- `compare main...638ec6f1`: ahead 1, behind 0, merge base `4d170877da41d66be265dd9cec59d6dc1908be72`.
- main = `4d170877da41d66be265dd9cec59d6dc1908be72`. The branch ref `b3079a/x479-oxpd-flow1-card-trigger-handler` = `638ec6f1c09a86b2b10b0ae42b3b1653f92c5bb7`.
- Files (9 files, the same as the kit's OWNED list: 4 M, 5 A):
  - added 185+ `src/Datasec.Suite.Adapters.Oxpd1.Agents/Action/Oxpd1AccessoryTriggerPayloads.cs`
  - modified 2+ 2- `.../Action/Oxpd1ActionEndpoint.cs`
  - modified 6+ 1- `.../Action/Oxpd1ActionTypes.cs`
  - added 434+ `.../Action/Oxpd1CardTriggerHandler.cs`
  - modified 26+ 5- `.../Action/README.md`
  - added 60+ `.../Security/Oxpd1SecurityActionSignature.cs`
  - modified 3+ 1- `.../Security/README.md`
  - added 548+ `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Action/CardTriggerHandlerTests.cs`
  - added 151+ `tests/.../Security/SecurityActionSignatureTests.cs`
- Check-runs on 638ec6f1 (GET): secret-scan, windows, linux and rules are all `completed success`. There is no CodeQL run on a branch push; CodeQL is read on the PR.
- Lane clone HEAD = 638ec6f1; `git status --short` is empty.

Line numbers below are from `git show 638ec6f1:<path>`. CTH = Oxpd1CardTriggerHandler.cs, ATP = Oxpd1AccessoryTriggerPayloads.cs, SAS = Oxpd1SecurityActionSignature.cs, AEP = Oxpd1ActionEndpoint.cs.

## Job 1: who chooses each input

### Taken from the authenticated credential
- **Device key (action route).** AEP:61 `credentials.TryVerify(request.Authorization, out string device)` sets it, and AEP:170/314 pass it into the trigger as `DeviceKey`.
  - The completion gets it the same way (AEP:208 `ReadCompletion(device, ...)`).
  - With the seam on, the signing client must be the client recorded for that same device before any body is parsed (AEP:101-102, `IsDeviceClient(device, clientId)`), else 401 (AEP:111).
- **Device key (card-report callback).** `Oxpd1CheckedAccessoriesEndpoint.cs:123` `credentials.TryVerify(authorization, out string device)` sets it, and `:260` `new Oxpd1HidReportEvent(device, ...)` builds the event from it.
  - The credential is the handler's own `CallbackCredentials` (CTH:117, :304). It is issued with the device key as the user name.

### Taken from the body
These come from the signed body when the seam is on:
- vendorId, productId, serialNumber, the trigger's serverContextId, eventOrdinal and eventCode (ATP:136-167).
- The callback event's vendor, product, serial, serverContextId, ordinal and reports.
- The completion's actionOperationId and results.

### Can device A act for device B? No.
Every session lookup is keyed by the credential's device key:
- CTH:157 (completion)
- CTH:201 (callback)
- CTH:267/292/305 (owned trigger)
- CTH:346 (HID trigger)

### Can a device act for an accessory it does not own? Only within its own device.
- The accessory context id comes from the host seam, keyed by the credential's device and the body's reader ids: CTH:282 `contexts.TryGet(device, owned.VendorId, owned.ProductId, owned.SerialNumber, out ...)`.
- The reader must be an enabled table row (CTH:280-281).
- A callback must match the session's reader (CTH:202) and its 256-bit server context id (CTH:203).
- A HID trigger must match the session's reader (CTH:347).
- A completion must match the recorded reserve id, a fresh GUID (CTH:168; AEP:314).
- One credential holds one session at most. So the 64-session cap (CTH:293) cannot be filled by one caller.

### Two exceptions, both limited to the caller's own device
- ContextRevoked of any reader drops the device's session (CTH:268-277). This is in Limits, ruling S4-4.
- The HID trigger's own serverContextId is read but not compared. This is kit Q3 (a), also in Limits.

## Job 2: the signature (SAS)
- **What is signed and checked.**
  - `TryVerify` (SAS:42-43) hands method, host, path, query, headers and the exact envelope bytes read (AEP:95, :101) to the BASE `Oxpd1HmacVerifier.TryVerify`.
  - That verifier compares signatures with `FixedTimeEquals` (`Oxpd1HmacVerifier.cs:35`, used at its :96). Every malformed or truncated header or value is the same `return false` (its :115-181), and `clientId` is empty on false (its :103).
- **Binding the client to the device.** `IsDeviceClient` (SAS:46-53) is true only when the host record names a client for the device and the two ids are equal under `CryptographicOperations.FixedTimeEquals` over UTF-8.
  - `FixedTimeEquals` returns early when the lengths differ. That reveals only the length of a client id (22 characters by the core's Issue rule), which is not a secret. Info.
  - A null argument throws `ArgumentNullException`. The endpoint maps any exception from the seam to a fixed Receiver fault (AEP:104-106).
- **Reply signature.** `Sign` = `signer.Sign` (SAS:56) over the reply envelope bytes (AEP:259). If the signer throws, the reply is a fixed-text fault with no reply body (AEP:261-263).
- **Leaks.** None found.
  - `ToString()` gives the type name only (SAS:59; ATP:41, :76; CTH:234, :398, :432). `IssuedOxpd1CallbackCredential.ToString()` = `"IssuedOxpd1CallbackCredential[redacted]"`.
  - Every exception text is fixed: CTH:92, :101, :106, :264, :332.
  - No logger exists in any new file.
  - The lane logs carry no password value (grep `password` over `logs/*`: only the CT16 test name, in `red.log`).

## Job 3: locks and waits
### Lock blocks at 638ec6f1
| Block | What runs inside it |
|---|---|
| CTH:155-175 (completion) | No call out |
| CTH:199-220 (callback) | `decoder.Decode`; the decoder's own lock is nested inside |
| CTH:271-274 (revoke) | `sessions.Remove` only |
| CTH:290-306 (start) | `decoder.Observe` twice, and `CallbackCredentials.Issue` over the private `MemoryHashStore` (`storeSync`) |
| CTH:335-356 (HID) | Expiry loop over at most 64 sessions |

- **The checker's note.** `contexts.TryGet` (CTH:282, the host seam) is outside both the revoke lock (CTH:271-274) and the start lock (CTH:290-306). B3093's observation on e00d1891 holds at 638ec6f1.
- **Sink.** `sink.CardReservedAsync` (CTH:186) is outside the lock.
- **Lock order.** It is always handler `sync` -> decoder `sync` or `storeSync`. Neither inner lock calls back into the handler, so no deadlock is possible. No `await` runs under a lock, and no wait inside a lock is unbounded.
- **A session left open after a refusal.** Two cases, both fail closed and both limited to one device:
  - **(a) Start.** CTH:303-305 issue the credential and write the session before the endpoint writes and signs the reply. If `Sign` throws or the bound is passed, the device gets a 500, and a session plus credential stay that the device never received. Nobody holds that password, the next owned trigger replaces them, and they take one of the 64 slots for that device only.
  - **(b) Reserve.** CTH:354 records the reserve id before the reply. If the reply fails, the id stays until `cardLifetime` (at most 2 min, CTH:362), and cards are dropped in that window (CTH:215).

  Info: limits for the wiring lane.

## Job 4: fail closed
- **No sign-in starts on any refusal, cap or exception path.**
  - The sink runs only after all of these:
    - the seam is on (CTH:149)
    - a session with a reserve exists (CTH:157)
    - the reserve has not expired (CTH:162)
    - the completion id is ordinal-equal to the issued id (CTH:168)
    - a non-fault Reserve result (CTH:178) has one 32-128 alphanumeric `authenticationContextId` (CTH:243-257)
  - The card is taken out before the result is checked (CTH:173-174), so a bad result consumes the card and starts nothing.
  - An unreadable payload throws `InvalidDataException` (CTH:264, :332). The endpoint turns that into a fixed 500 Receiver fault, and nothing in the session changes.
  - The cap returns None before any change (CTH:293-296).
- **Seam off.** Both triggers and completions are no-ops (CTH:132-135, :149-152).
  - `HidReportAsync` is not gated on `On`. No session can exist unless the seam was on, so this is not a gap.
  - If a host turns the seam off while sessions exist, cards may still be held, but nothing reaches the sink. Info.
- **Mutants and whole run (RELAYED).** These are from STATUS and `logs/round3.out` at 4d170877, not re-run:
  - All eight mutant red sets MATCH PREDICTED: mSeamIgnored CT01; mReserveEach CT07; mAnyId CT08, CT15; mAnyContext CT09; mNoExpiry CT10; mNoObserve CT11; mAnyReader CT03 (x2); mBindAny SX03, SX05.
  - CENSUS PASS, and the planted file fails (`FAIL PLANT:7`).
  - RULES clean, 1267 = 1262 + 5.
  - Whole run total 6520 = 6493 + 27, failed 0, skipped 4, warnings 0.
  - Red-first: 26 red, CT14 green, as PREDICTED.
  - Hosted run on 638ec6f1: PASS (STATUS, run 48769757387).
  - Cells that no mutant reds are proved only by red-first, as the kit designs it: CT02, CT04-CT06, CT12-CT14, CT16, CT17, SX01, SX02, SX04. Info.

## KNOWN RECORD DEFECT check (B3096:9)
`git diff 4d170877 638ec6f1` added lines were grepped for `kam|product owner|ruling|ruled|owner|tuesday|decision` and for `18 Dec|Fri 18|Sunday|Christmas`.
- The first pattern has 0 hits.
- The second has one hit: the README Limits line "... is for the post-Christmas security assessment." It names no person and attributes no ruling.

No ruling is quoted or attributed in the diff, so no `decision_queue.sh show` was needed. No misattribution.

## Findings
- **Blocker:** none.
- **Major:** none.
- **Minor M1 (spec reading, security-relevant, not pinned by any cell).** The code replaces a held, unreserved card with a later one:
  - CTH:214-219 `if (card is not null && session.ReserveId is null) { session.Card = card; ... }` runs at every callback card.
  - The kit (kit:16) says "the FIRST read of outcome `Card` is held ... unless a reserve is already issued; other reads are dropped". The code's own summary (CTH:193) reads "first" as per event.
  - Effect: the card that gets reserved is the LAST one posted to the callback before the HID trigger, not the first. Anyone who holds the card-report credential (see Info I3) gets a later-wins race against a real tap.
  - No cell takes two cards before a HID trigger. The seat did not list this among its choices where the spec was silent.
  - For Tuesday to rule which reading the kit meant. It does not block GO: the input is behind a per-device credential and a device-signed trigger, and nothing fails open.
- **Info I1 (wiring lane).** The handler takes its own `IOxpd1ActionSignature` (CTH:81, :132). It must be the SAME instance the endpoint verifies with. A handler given a seam that is on, behind an endpoint whose seam is off, would answer triggers that carry only the Basic credential.
- **Info I2 (wiring lane).** `TriggeredAsync` is synchronous (CTH:137, `Task.FromResult`), so the endpoint's handler bound (AEP:271-276) does not limit it. `contexts.TryGet` (CTH:282) runs before the Task exists, so the host filler must not block. It is outside the lock, so it cannot stall other devices' sessions.
- **Info I3 (wiring lane).** The card-report password travels in clear inside the Action reply (CTH:322). It is signed when the seam is on but not encrypted, so the action route must be served over TLS. The callback URI must be https (CTH:96).
  - `AgentFrameRecorder.cs` records the request-body shape only (its :13-18, :48), not the reply. It does not capture the password today.
- **Info I4.** A password that contains `xmlns` in any letter case makes the signer refuse the body (`Oxpd1ResponseSigner.cs:64`; `Oxpd1SoapBodyNormaliser.cs:85-91`).
  - That gives a 500 and leaves a session behind (Job 3 (a)). It fails closed, and the derived chance is about 1e-6 per start.
  - The seat's STATUS already reports it, with a fix shape (redraw the password).
- **Info I5.** Server context id and reserve id are compared ordinally, not in fixed time (CTH:168, :203). Both are 128-256-bit random values behind the credential, the same as P6 in the receipt.
- **Info I6.** Tests: CT02 checks the password by text occurrence (`Assert.Single(Regex.Matches(body, Regex.Escape(password)))`, `Assert.Contains(password, ...)`, CTT:87-88), as C3 requires. On failure xUnit would print that synthetic, per-run, in-memory password. No lane log holds one.

VERDICT B3096B: GO
