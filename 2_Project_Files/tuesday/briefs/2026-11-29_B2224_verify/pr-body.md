## Why

A Universal Print printer is registered from the admin console (through the admin API until the console page exists):
a Printer Administrator signs in once, and for each printer the registration service is sent the printer's signing
request and hands back the device's certificate and endpoints. This change adds the registration call itself, as a
library in the admin API project against a fake service, through the shared Graph layer: submit one printer's
registration, and poll it once per call. The sign-in, the wait loop and the device token are later work. Every choice
in it (the admin API project as its home rather than the Universal Print library, submit and poll only, base64 of the
DER on the wire, the answer rules and bounds, no host rule on the returned endpoints) is the coordinator's.

## What changed

10 files, all under `src/Datasec.Suite.AdminApi/` and `tests/Datasec.Suite.AdminApi.Tests/` (7 added, 3 changed): the
source project file gains two project references (the Graph layer, and the Universal Print registration material for
the local registration id type) and NuGet rewrote the admin API's two lock files to match. No package is added (the
two new lock entries, Serilog and Serilog.Sinks.File, arrive through the Graph reference at the versions and hashes
already locked elsewhere); no other project references the admin API, so no other lock file changes.

- **`PrintRegistrationSubmission`**: the local registration, the printer's name and model (1 to 256 characters, no
  control character, no surrogate, no white space at either end), the signing request and the public key (never
  empty; copied at construction). A refused argument throws before anything is sent. `ToString` is a fixed mask.
- **`PrintRegistrationClient.SubmitAsync`**: ONE `POST api/v1.0/register` through `GraphClient.SendAsync` under the
  caller's admin token source, with a JSON body in the analysis report's member order (`name`, `manufacturer` `HP`,
  `model`, a new `device_id`, `device_type` `printer`, `certificate_request` {`type` `pkcs10`, `data`,
  `transport_key`}) and a new `client-request-id`. The answer is taken only with a `registration_id` of 1 to 256
  ASCII letters, digits and `. _ ~ -`, and an `interval` absent, null or a whole number of seconds from 1 to 300
  (default 5); anything else is `MalformedAnswer`.
- **`PollAsync`**: ONE `GET api/v1.0/register?registration_id=<id>`. 202 is pending; 200 is taken only as a completion
  with a valid `cloud_device_id`, a `certificate` of 1 to 65536 bytes of base64, `print_svc_url` and
  `device_token_url` absolute https of at most 2048 characters with no user info and no fragment, and a printable
  `mcp_svc_resource_id`; `notification_url` is not read; any other success status is `UnexpectedStatus`. A string
  member that is not valid text is `MalformedAnswer`.
- A failed Graph call leaves unwrapped as the layer's own exception. Messages and `ToString` hold kinds, counts and
  waits only. The module never builds an HTTP client or request, never sets a header but `client-request-id`, never
  reads a token's text and holds no client id. The module README states the calls, the rules and the limits.

## What proves it

- Cells R01 to R12 (53 cases) against a fake handler: the admin API test executable `Total: 54, Failed: 0`; the whole
  solution green locally on the head and on this change squashed onto the current main, and on both hosted legs of
  the branch push; release guard unchanged at 28 and 29 files (the server does not reference the admin API).
- Ten mutants of the change each turn their intended cells red (re-run independently on the rebased head: 10 of 10),
  plus fourteen more written independently of the change's author (see the named limits for the ones no cell sees).
- Over 3000 ids the id rule accepts, the poll's address reaches the handler with the id unchanged, one query member,
  no `&` and no `#`; every request goes to the base address's host only, and no request is made to the two returned
  endpoints.
- Secret scan and word scan clean over the added lines and the message.

## Named limits

1. Built and tested against a fake only. How the registration service answers (statuses, id forms, the interval's
   type, the base64 forms, the certificate's encoding) is not measured: every fake answer is an assumption.
2. The Graph layer retries a 429 or a 503 and re-sends the submit with the same request id and the same body (the
   same device id); whether the service then makes a second cloud printer is not measured.
3. The hosts of the two returned endpoints are not bound (any absolute https address without user info is taken).
   Nothing is sent to them in this change; the change that first sends anything there must bind them first.
4. The certificate is handed back as given (no certificate rule until the attach); base64 white space is tolerated.
5. One poll per call: the wait between polls and the bound on the whole wait are the caller's.
6. A member named twice is read by its last copy; a Unicode format character in a name or model is taken and sent
   (JSON-escaped); an `interval` written `5.0` or `5e0` is refused.
7. A submit answered with any success status carrying a valid id is taken (which status the service sends is not
   measured).

## Who decides

The coordinator lands this pull request (squash, pinned to the reviewed head). Nothing ran against a device, a
printer, a tenant, the registration service, Azure, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
