## Why

The Universal Print registration lane's next step after the registration call is the device token. Its request needs
a transport of its own and a host rule for the device-token endpoint that no source the project holds can name yet, so
this change lands the part that stands on its own: the messages of that request, built and read, with nothing sent.
It also adds three rows that prove the landed registration readers' two `InvalidOperationException` catches and the
cloud device id's end anchor.

## What changed (6 files, all under `src/Datasec.Suite.AdminApi/UniversalPrint/` and `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/`)

- `DeviceTokenMessages.cs` (new): `ChallengeForm`, `ReadChallenge`, `IsNonce`, `BuildAssertion`, `TokenForm`,
  `ReadToken`; the shapes are A3 section 4.2.3's, steps 1 to 3. One JSON reader with the module's two catches.
- `IDeviceAssertionSigner.cs` (new): the caller's RS256 signer; the key never leaves it.
- `PrintRegistrationException.cs`: `SignatureRefused` appended last (the landed kinds keep their numbers); the summary
  names a nonce and a token among what the message never holds.
- `README.md`: the device-token messages section, two rules, three limits; the re-send line now says the Graph
  layer's own rule for a POST decides, and that a submit sent again carries the same request id and body.
- `DeviceTokenMessagesTests.cs` (new): cells D01 to D11, 35 cases, against literals; the signature verified with an
  RSA-2048 key made in the test.
- `PrintRegistrationTests.cs`: six added lines (rows `idsurrogate`, `devicesurrogate`, `devicenewline`); no line removed.

## What proves it

- The AdminApi test executable `Total: 92, Failed: 0` (54 plus 38); the whole solution on current main `total: 3057`,
  `failed: 0`; locked restore and build with 0 warnings; the release guards unchanged (30 and 31 files).
- Thirteen mutants (the form grants, the claim grant, the client id form, the `x5c` base64 form, the signature length,
  the printable rule, the token and expiry bounds, the surrogate catch, and the two landed catches and the end anchor),
  each turning exactly its expected cells red.
- Repository rules, the build tests, the secret scan and the word checks clean.

## Named limits

- How the device-token service answers (member names, `expires_in`'s form) and whether it takes this assertion are not
  measured; every answer in the cells is a literal of the cell.
- Nothing here sends: the transport, the device-token host rule, the signer over the registration material, the issuer
  the device-token holder calls and polling are later work.
- `TokenForm` takes at most 262144 characters; an assertion over a certificate near the reader's 65536-byte bound whose
  base64 is dense in `+` exceeds that (the JSON writer writes each `+` as six characters), and `TokenForm` then refuses
  it with an `ArgumentException`. Issued certificates are far smaller; no landed caller composes the two.
- A signer's own exception leaves `BuildAssertion` as that exception.

Nothing here ran against a printer, a device, a tenant, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
