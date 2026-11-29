# FOR RECORDS: gate B2224 (Universal Print registration call, slice 1, round 1 of 2)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **Universal Print registration call, slice 1 (plan B2156 UP row, "the registration call"; WP4.1 through WP1.11's
  admin API project) DONE when the squash lands:** `PrintRegistrationClient.SubmitAsync` sends one printer's
  registration (ONE `POST api/v1.0/register` with the signing request and public key as base64 of the DER, a new
  `device_id` and a new `client-request-id`), `PollAsync` asks for its state once (ONE
  `GET api/v1.0/register?registration_id=<id>`: 202 pending, 200 the completion: cloud device id, certificate bytes,
  print and device-token endpoints, resource id); every call through the shared Graph layer under the caller's admin
  token source; every answer read by the module's rules or the call fails; no text holds a name, a model, an id, an
  address or a certificate byte. Cells R01 to R12 (53 cases) against a fake. Against a fake only: how the registration
  service answers each call is UNMEASURED. (RELAYED from the kit's FOR RECORDS; confirmed by the gate's own runs,
  VERDICT.md.)
- **Q1 "a" (Tuesday's stamp S4, in words): placed in `src/Datasec.Suite.AdminApi/UniversalPrint/`**, not in
  `src/Datasec.Suite.UniversalPrint/`, because (gate re-read at the head) the landed cell
  `SurfaceTests.L03_TheLibraryReferencesNoNetworkIdentityOrLoggingAssemblyAndNoPackage` bans every `System.Net*`
  assembly from the Universal Print library, and a Graph reference there would make NuGet rewrite eight other projects'
  lock files; the admin API is the design's home of the registration sign-in (02:551, 03:288) and is referenced by its
  own test project only. Gate-measured: only the two AdminApi lock files changed; no other project's lock file names
  AdminApi at main d483f570; no package added (Serilog and Serilog.Sinks.File arrive through the Graph reference at the
  versions and hashes already in BASE's lock files). Q2 "a": submit and one poll per call only.
- **D-1 (the seat's deviation), RULED by the gate (VERDICT.md):** both readers also catch `InvalidOperationException`
  and answer `MalformedAnswer`. KEPT: needed (measured), narrow (measured), the same pattern as the landed Graph layer
  (`GraphClient.cs` lines 369 and 718) and the OneDrive, SharePoint, Teams and Mailflow readers. No cell reaches it:
  owed in round 2 as rows of R06 and R08 (a lone surrogate escape in `registration_id` and in a completion member),
  the form of the landed `PagingTests` `*-lone-surrogate` rows.
- **Named limits of this slice (README `## Limits`):** R15, the Graph layer re-sends a submit on 429 or 503 with the
  same `client-request-id` and the same body (`device_id` included; gate-measured), and whether the service makes a
  second cloud printer for it is UNMEASURED; R16, NO host rule on `print_svc_url` and `device_token_url` (Q4):
  **a later slice that SENDS the device's signed assertion or any token to either endpoint MUST add a host rule (the
  per-cloud hosts of A3 section 4.2.11) before it sends anything there**; the certificate is handed back as given (no
  certificate rule until the attach); one poll per call (the wait loop and its bound are later work); a member named
  twice is read by its last copy; a Unicode format character (U+202E, U+200B, U+FEFF) in a name or model is taken and
  sent (JSON-escaped); an `interval` written `5.0` or `5e0` is `MalformedAnswer`; R18, every fake answer is an
  assumption.
- **Not built (later Universal Print slices; RELAYED):** the Printer Administrator's sign-in (device code or auth code;
  its home, this module or the Entra module, whose README says "No device code"), the wait loop between polls and its
  bound (the source app's 10 minutes, A3:145), the attach of the issued certificate (its issuer unknown), the device
  token and its signed assertion, the capability report, the admin API's endpoints, the host wiring (a server reference
  to AdminApi puts AdminApi, Graph and Universal Print entries into the server's two lock files: land it after this
  lane), the removal and the orphan report.
- **For the first service run (spike S13, 03:191, under the product owner's 2026-11-27 "Separate test registration"
  ruling, RELAYED):** measure R18 first: the submit's status and `registration_id` form, the `interval`'s JSON type,
  the base64 form of `certificate`, the hosts of the two endpoints (to write R16's host rule), and whether a re-sent
  submit makes a second cloud printer (R15). The source app retries the submit on 500/502/503/504 and transport errors
  (A3:143); the Graph layer retries 429 and 503 only: which is right is UNMEASURED.
- Nothing here ran against a device, a printer, a tenant, the registration service, Azure, a Microsoft host or HP, and
  no client id appears in it.
