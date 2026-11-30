Two commits on `622a8a6f`, three paths. `backend/server.js` gains one rule and one changed answer line in `GET /api/setup/status`; one test file is new (`__tests__/rd1041-setup-status-flags-only-for-roles-without-config-read.test.js`, 22 cells); the counts file moves by 22 tests and 1 suite. No workflow, page, helper, script or existing test file is changed.

## What the route answered before
`GET /api/setup/status` checked no role. Any signed-in session was answered 200 with the whole setup answer: the sign-in tenant and client ids, the security group id, the Log Analytics workspace id, endpoint and table, the managed identity principal id and the storage folder among them. The permission table (`backend/services/capabilities.js`) puts the route under `config.read` and gives that capability to neither `end_user` nor `partner_manager` nor `partner_technician`.

## What it answers now
`setupStatusForRole(req, status)` (new, directly above the route) is applied to the answer the route already builds:
- a session whose stored role holds `config.read` in the table (`admin`, `viewer`, `print_operations`, `finance`, `security`, `executive`, `department_manager`) gets the whole answer, field for field as before;
- a session whose stored role does not (`end_user`, the two partner roles, and any role string the table does not name, including another case of a table role) gets exactly `firstRunComplete`, `logAnalyticsConfigured` and `domainConfigured`, each the value the whole answer holds;
- a caller with no session in the setup window (sign-in not enforced) gets the whole answer as before; with sign-in enforced a request without a session is still refused 401 before the route.

The role is the stored one, read on every request (the sign-in check reads the stored user each time; an empty or missing stored role, and a session with no stored user, already read as `viewer`). The rule copies the shape of the data-source reads' rule (`refuseDataSourceReadForRole`, kept byte for byte), including its treatment of a role the table does not name. Status codes do not change. The dashboard's two setup checks read only the three flags.

## Cells
- Real server, sign-in enforced, one stored user per role of the table: R1 (the three excluded roles: exactly the three flags, no seeded id or folder in the text), R2 (the six allowed non-administrator roles: equal to the administrator's answer), X1 (unnamed role strings `End_User`, `Admin`, `constructor`, a made-up word), X2 (control: empty, missing, no stored user), X3 (one session whose stored role changes viewer, end_user, viewer), X4 (upper-case path, trailing slash, query string), N1 (control: 401 without a session), M1 (control: the administrator's whole answer), O1 (control: the setup window).
- Source: S1. Pages: F1 (the dashboard's two checks read only the three flags), F2 and F3 (the `/setup` page on three flags and on a whole answer), F4 and F5 (the first-run page's configuration load on three flags and on a whole answer).
- Before the change exactly R1, X1, X3, X4 and S1 read red, in both the hosted-runner and local temp-folder shapes; every control read green. After it all 22 read green, and eight neighbouring test files read green.
- Three deliberately broken copies each turn exactly their own cells red: the rule never narrows (R1, X1, X3, X4); only an administrator keeps the whole answer (R2, X2, X3, X4); the no-session pass-through removed (O1).
- The full verify passes: 6798 tests in 429 suites, in the hosted-runner shape and in the local shape (main's 6776 and 428 plus 22 and 1).
- A local CodeQL comparison (javascript, security-extended) reads 29 results at both commits, no new result and none on an added line.

## Named limits (not covered by a cell)
- HEAD requests, the sign-in-unproven mode, a hosted instance, a real identity provider and a real browser.
- The settings page's Log Analytics block: its two target elements are not in `static/settings.html`, so it ends in its own catch for every answer, before and after.
- The first-run page's component check and advanced check read `managedIdentityStatus` and `managedIdentityPrincipalId`; on a three-flag answer they show an empty version and "Not Detected".
- Four other reads that send stored identifiers (`GET /api/log-analytics/diagnostics`, `GET /api/setup/validate-all`, `GET /api/models/active`, `GET /api/service-check`) are not changed here.
- The hosted `build` job of this pull request is the first run of the new cells on a real Linux machine.

## Decision
The roles that get the three flags, and that every other role and the setup window answer as today, follow the product owner's 2026-11-30 option a. Treating a stored role string the table does not name as a role without `config.read` is this change's default, as the data-source reads already treat it.

## Workflows and deploy (read at the head `a755694e`; this branch changes no file under `.github/`)
- `.github/workflows/build.yml` lines 3-9 run the Build workflow on a pull request to `main` and on a push to `main`; its `build` job (line 16) runs `npm run verify -- --maxWorkers=2` (line 93) with `contents: read` (lines 12-13).
- `.github/workflows/deploy-demo.yml` lines 26-32 start a Deploy demo run on a push to `main` unless every changed path matches `**.md`, `docs/**` or `tests/**`; this merge changes `backend/`, `__tests__/` and `scripts/`, so a run starts. Its `build` job runs only if the variable `CI_DEPLOY_ENABLED` is `'true'` (line 53), and its `deploy` job likewise (line 91) and is bound to the environment `demo` (line 95). The variable is not set for the repository, the organisation or the `demo` environment, so both jobs are expected to read skipped. Nothing is deployed.
