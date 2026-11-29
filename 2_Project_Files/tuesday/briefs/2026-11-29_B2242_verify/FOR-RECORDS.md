# FOR RECORDS: gate B2242 (G1), OXPd, Universal Print registration second part (kit B2236, seat X120)

For the records pass. Round 2 of 2 of the registration-call lane for gate B2224's owed rows, round 1 of 2 of the
device-token messages. Every number here was measured by the gate (Opus, read-only, scratch `fleet/state/s340/g2242/`)
unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2236/x120-up-round2` at `3acb300bbe4d47c7788557127dfacbdde3b25209`, ONE commit, one parent `33e3598a`
  (PR 78, the Graph re-send rule), 6 files (3 A, 3 M), all under `src/Datasec.Suite.AdminApi/UniversalPrint/` and
  `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/`; its six blobs are the kit's prototype byte for byte, its
  message the kit's `commit-message.txt` byte for byte. Main is its parent: the squash tree is the head's tree,
  `a0f2a7b9ec7cd267da9f1f843ace234629855354`, 842 files.
- `DeviceTokenMessages` builds and reads the messages of A3 section 4.2.3: the challenge form, the nonce, the RS256
  device assertion (header `alg`, `x5c`; claims `request_nonce`, `grant_type`, `resource`, `client_id`,
  `redirect_uri`, `iss`; base64url parts) signed through a caller's `IDeviceAssertionSigner`, the token form, and the
  device token as a `CloudDeviceToken`. Nothing is sent. `PrintRegistrationFailure.SignatureRefused` appended last.
  Cells D01 to D11 (35 cases) against literals; the signature verified with a key made in the test.
- Gate B2224's F1 and F2 CLOSED: rows R06 `idsurrogate`, R08 `devicesurrogate`, `devicenewline`; mutants
  `mSubmitCatchNarrowed`, `mPollCatchNarrowed`, `mCloudIdEndDollar` turn R06, R08, R08 red (MEASURED by the gate).
- Gate B2238's F1 DISCHARGED: the AdminApi README's line "The Graph layer retries a 429 or a 503 ... and so re-sends a
  submit" is gone (check 10: the replaced phrase 0 lines); its new line ("Whether a submit is sent again after a 401, a
  429 or a 503 is the Graph layer's own rule for a POST ...") is true on main 33e3598a (gate probe G).
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" and Q2 "a" in words; Q3 to Q10 the defaults. Every choice is the
  coordinator's.

## Totals (gate's runs, macOS arm64, on the head = the squash tree)

- AdminApi executable `Total: 92, Failed: 0` (54 + 38). Whole solution `total: 3057`, `failed: 0`, `succeeded: 3053`,
  `skipped: 4` (3019 + 38); `RULES: clean (842 files)` (839 + 3); `Ran 117 tests` OK; `GUARD: clean (30 files)` /
  `(31 files)` (unchanged); `CHECKS: 12 of 12 PASS`; `MUTANTS: 13 of 13 MATCH, 13 of 13 undone equal`.
- Hosted push run of the head re-read: `HOSTED 3acb300b...: PASS` at 3057 / 842 / 30 / 31 (control 3058: FAIL 4).
  Main 33e3598a's push run: PASS at 3019 / 839 / 30 / 31.

## The Graph coupling (kit D7), MEASURED on main 33e3598a

- The registration submit (`PrintRegistrationClient.cs:82`, POST, default `ByMethod`): 429 then 200 and 503 then 200
  each end as `GraphCallException` (exact type, unwrapped) `NotResent`, ONE send; 401 then 200 sends twice after one
  refresh with ONE request id and ONE body and succeeds; 401, 429 then 200 ends `NotResent` after two sends. No AdminApi
  cell scripts a 429 or 503 (`TooManyRequests`, `ServiceUnavailable`, `429`, `503` count 0 in the AdminApi tests;
  control `Forbidden` 2). Nothing in the module names `GraphResend` (0 lines); the submit is not given `Allowed`.

## Owed (findings, each to its own lane)

- **F1 (Minor):** the assertion's possible length exceeds `TokenForm`'s bound. Over a certificate the landed reader
  accepts (up to 65536 bytes), `BuildAssertion` returned 125723 characters for random bytes but 699730 for a
  certificate whose base64 is all `+` (the JSON writer writes each `+` as `+`); `TokenForm` refuses anything over
  262144 with `ArgumentException`. The largest all-`+` certificate that fits: 24512 bytes. Owed to the transport slice
  (the first caller that composes the two): align the bounds or name the limit in the README.
- The landed `Adapters.Oxpd1` cell `ContextTests.N08` (shape `open`) went red once in the gate's first whole run under
  load (`Assert.Single() Failure: The collection was empty`, `ContextTests.cs:354`: a 1 s client timeout against a 3 s
  stub delay, and the stub had recorded no request); green in its executable alone (185 / 0) and in the second whole
  run (3057 / 0) and on both hosted legs. Not this lane's paths. For the Adapters.Oxpd1 lane (X119 live there).

## Not built (the next Universal Print slices, RELAYED from the kit's FOR RECORDS)

The transport of the two device-token POSTs (a caller's `HttpClient`, no Bearer, cookies off as A3:163 says); the host
rule of the device-token endpoint, required before any send there, whose hosts no source names (A3 section 4.2.11
lists none); the signer over the registration material (in `RegistrationKeys`); the issuer the landed
`CloudDeviceTokenHolder` calls; polling (IPP `Get-Jobs` with the device token, and the host rule of `print_svc_url`).

## Named limits carried

- How the device-token service answers and whether it takes this assertion: UNMEASURED (README).
- A member named twice is read by its last copy (MEASURED by the gate for `Nonce` and `access_token`).
- `expires_in` `"00005"` reads as 5 s and the escaped `"5"` as 5 s (MEASURED); `"000001"` is refused.
- A signer's signature is not verified by the module (256 zero bytes are taken, MEASURED); a signer's own exception
  leaves `BuildAssertion` as itself (a `CryptographicException`, MEASURED); RSA PKCS#1 v1.5 is deterministic, so two
  builds over one completion and nonce give the same assertion (MEASURED).
- Nothing here ran against a device, a printer, a tenant, the registration or device-token service, Azure, a
  Microsoft host or HP, and no client id value appears in it.
