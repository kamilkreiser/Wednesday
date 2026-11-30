Four commits on `11735f9b`, eight paths. Two backend services change (`backend/services/scimProvisioning.js`, `backend/services/cspReport.js`) and `backend/server.js` mounts one new error handler. Two test files are new (`__tests__/rd1050-scim-refused-body-audit.test.js`, 15 cells; `__tests__/rd1049-csp-data-authority-form-refused.test.js`, 9 cells). Two existing test files change: three header comment lines of `__tests__/rd759-796-csp-intake-edges-and-typed-fields.test.js` (no cell) and one pinned number in `__tests__/rd994-audit-field-guard.test.js`. The counts file moves by 24 tests and 2 suites. No workflow, page, script or helper is changed, and nothing is deployed.

## RD-1050: a refused SCIM token with a body a parser refuses writes `scim_auth_failed`
Two JSON parsers sit ahead of the SCIM router's token check: the global `express.json` (application/json, 50 MB) and the `/scim/v2` mount's own parser (application/json and application/scim+json, 5 MB). A request either of them refused (malformed JSON, a body over the limit, an unsupported charset) was answered by the final error handler before the router ran, so a wrong token sent with such a body left no audit entry.

`createScimRefusedBodyAudit` (new, `backend/services/scimProvisioning.js`) is mounted on `/scim/v2` after the router. When the error is one of the body parsers' request refusals (`charset.unsupported`, `encoding.unsupported`, `entity.parse.failed`, `entity.too.large`, `entity.verify.failed`, `parameters.too.many`, `request.aborted`, `request.size.invalid`) and the request carries no valid token, it writes the token check's own `scim_auth_failed` entry with the same three keys (path, method, ip) and no token material, then passes the error on. The status and body the client receives are unchanged (400, 413 and 415 read as before). A valid token, an error that is not a parser refusal, or a failure to read the settings writes nothing. The token comparison is the module's own `tokenMatches`.

`rd994-audit-field-guard` C3 counts every `auditLog(` line in `backend/server.js`. The new mount passes `auditLog` through its own wrapper, a fourth indirect call site, so C3's pinned `other` moves from 3 to 4; direct calls stay 42.

## RD-1049: a data: address that keeps an at-sign is refused in the authority form too
`stripQueryAndFragment` refused a data: address keeping an "@" only when it parsed with no host, because the refusal sat below the host branch. The refusal line now runs above the host branch (moved byte for byte), and the branch for a value `new URL` cannot parse ends with the same refusal. The parsed-host form, an upper-case scheme, a port out of range, an empty host after a userinfo and an unparseable host are now all refused (null), and a second pass changes nothing. Every other value comes back as before; no non-data: value can change, since the moved check is false for any other scheme. The comment above the refusal and the stale header of the rd759-796 test file now say what the code does.

## Cells
- rd1050 (15): R1 to R4 drive a stand-in built as the server builds it (both parsers, the router, the new handler) with the four refusal shapes; T1 checks the keys and that no token text is in the entries; N1 to N3 are controls (valid token with a malformed body, wrong token with a good body, a normal create); U1 to U4 call the handler directly; H1 to H3 use the real server and read the rows back through the administrator's audit export (H3 a control).
- rd1049 (9): A1 to A4 the forms, A5 and K1 controls, I1 a second pass, S1 the source order, W1 the earlier header's wording.
- Before the change exactly R1 to R4, T1, U1 to U4, H1, H2 (rd1050) and A1 to A4, I1, S1, W1 (rd1049) read red, in both the hosted-runner and local temp-folder shapes; every control read green. After it all 24 read green, and nine neighbouring SCIM and CSP test files read green.
- Five deliberately broken copies each turn exactly their own cells red: the entry never written; the handler replaced by a three-argument function; the entry written for a valid token too; the parsed-host refusal moved back below the host branch; the unparsed-branch refusal removed.
- The full verify passes: 6744 tests in 427 suites, in the hosted-runner shape and in the local shape (main's 6720 and 425 plus 24 and 2).
- A local CodeQL comparison (javascript, security-extended) reads 29 results at both commits, no new result and none on an added line.

## Choices made for this change
- RD-1050 takes the error-handler shape rather than moving the token check ahead of the parser: the global parser would also have to be taken off `/scim/v2`, which changes the parser every route uses.
- The handler reads the path through a local name, so the existing source count that pins `path: requestPath(req)` in this module still reads 2.
- The audit census in rd994 counts the new wrapper rather than the router and the handler sharing one wrapper, so a new indirect audit path stays visible to it.

## Named limits (nothing is refused for these)
- Parser-refused requests are still answered before the SCIM rate limiter and are not counted by it.
- No cell sends a body over the global 50 MB limit; it is refused with the same error type and handled by the same code.
- The production setting of the final error handler changes its words, not its status; no cell reads the words.
- A data: address whose only "@" is `%40` is kept (pinned by an existing cell). An "@" that only ends a userinfo in the authority (`data://u:p@h/x`) is removed with the userinfo, as before, not refused.
- A `blob:` address wrapping a data: address that keeps an "@" comes back as the text `blob:null` (the inner value is refused; the at-sign text is not kept). The same output already existed for `blob:data:text/plain,u:p@h`.
- The hosted `build` job of this pull request is the first run of the new cells on a real Linux machine.

## Deploy
None. The merge touches `backend/**`, `__tests__/` and `scripts/`, which the Deploy demo workflow does not ignore, so a run starts on the push. Its jobs are expected to read skipped because the switch variable is not set.
