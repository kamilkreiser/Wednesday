STARTABLE: NO (two things first: Tuesday writes the `.measured` sidecar, below, and stamps S1-S8; `brief_seat.sh` refuses a kit whose stamp_check fails)

# B2872 drafter report (Tuesday s501, Wed 2026-12-09; drafter clocks by `date`: 07:29:44 first, 07:31:46 last)

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2872A_SEAT-X390_oxpd2-secdefaults-which-rule.md`, **9908 bytes** (`wc -c`), sha256 d208e61ef9a7c270d8078665226929e977666d30d425d713787eaa404c560a1a. Last line `READ-WHOLE-BY-TUESDAY: ____` (read by `od -c`). Stamp S1-S8 left as four underscores each.
- **PATH DEVIATION (D1):** the commission named `<OXPd_2>/1_Project_Definition/Briefs/` for the kit. Writing there was REFUSED by `pretooluse_no_cd.sh` / pathguard.py ("belongs to another client or to the other agent's tree"). I did not use `WED_ALLOW_CROSS_TREE=1`; that override is Kam's to give, not a drafter's. The kit is in `tuesday/briefs/`, where the template B2822B also sat. It carries the template's Step 0 line "copy this kit into `<briefs>` (`cp -n`, `cmp`)", and its launch line points at the `tuesday/briefs` path. Nothing was written into the OXPd_2 tree.
- **The question the kit answers:** Microsoft's security-defaults page lists both "Requiring all users to register for multifactor authentication" and "Blocking device code flow" (learn.microsoft.com/en-us/entra/fundamentals/security-defaults, fetched 2026-12-09). The page also says device code flow is blocked by security defaults in new tenants from 2026-07-01. So the typed-code path is a documented candidate on its own. The kit tells the two apart with these MEASURABLE fields:
  - the sign-in row's `authenticationRequirementPolicies[].requirementProvider` (Microsoft's values include `securityDefaults` and `mfaRegistrationRequiredBySecurityDefaults`);
  - `originalTransferMethod` (`deviceCodeFlow`) and `authenticationProtocol` (`deviceCode`), both beta;
  - the user's `isMfaRegistered`.

## Commands, each checked against Microsoft's docs (fetched by WebFetch 2026-12-09)
| call | URL | checked | permission (Microsoft) | note |
|---|---|---|---|---|
| A | `az account show` (template's, unchanged) | n/a (az CLI, as X363 ran it 5 times PASS) | none | RELAYED from X363 |
| S1 | beta `/auditLogs/signIns` `$filter=appId eq ... and createdDateTime ge 2026-12-07T23:00:00Z`, `$top=50`, `$select` incl. `userId,authenticationRequirement,authenticationRequirementPolicies,authenticationDetails` | **YES**: graph/api/signin-list?view=graph-rest-beta (URL, filter on appId `eq` and createdDateTime `ge`); graph/api/resources/signin?view=graph-rest-beta (every selected property exists); graph/api/resources/authenticationrequirementpolicy?view=graph-rest-beta (requirementProvider values); graph/api/resources/authenticationdetail?view=graph-rest-beta (`authenticationMethodDetail` "phone number ... device name", hence excluded) | AuditLog.Read.All; roles Global Reader, Reports Reader, Security Administrator, Security Operator, Security Reader | The doc lists only `$top/$skiptoken/$filter` for list; `$select` worked on v1.0 AND beta for X363 (MEASURED there). Filter combining appId + createdDateTime: UNMEASURED |
| S2 / S2b | beta same filter, `$select=...originalTransferMethod,authenticationProtocol` | **YES** (both on the beta signIn page) | as S1 | v1.0 refused `authenticationProtocol` 400 (X348); beta: UNMEASURED, hence S2b |
| P1 | v1.0 `/policies/identitySecurityDefaultsEnforcementPolicy?$select=id,isEnabled` | **YES**: graph/api/identitysecuritydefaultsenforcementpolicy-get?view=graph-rest-1.0 (URL; `$select` supported) | **Policy.Read.All** | X348 r7 got 403 "required scopes are missing in the token" (grep -c -i in X348 STATUS -> 2). That is the az CLI token's scope, not a role: **expect 403 again** (DERIVED); the kit records it and goes on, never works round it |
| U1-U3 | v1.0 `/reports/authenticationMethods/userRegistrationDetails/{userId}` | **YES**: graph/api/userregistrationdetails-get?view=graph-rest-1.0 (URL; "doesn't support the OData query parameters"); graph/api/authenticationmethodsroot-list-userregistrationdetails?view=graph-rest-1.0 (the list `$filter` has NO `id` property, so a by-id GET, not a filter) | AuditLog.Read.All; roles Reports Reader, Security Reader, Security Administrator, Global Reader | No `$select` allowed, and the response holds `userPrincipalName`/`userDisplayName`, so az `--query` projects them out before the file is written. Microsoft's example wraps the object in `"value"`, hence `(value || @)`; that JMESPath is UNMEASURED, with one fallback form |

## D-decisions
- D1 path (above).
- D2 S1 reads by app and time window, not by correlation id: X363 printed only 8-hex prefixes of 834e2d5b/b426b03b/025bb89c. The window also catches the 21:15 re-test rows, if any.
- D3 every read carries an az `--query` projection, so names, IPs and `authenticationMethodDetail` never reach `<out>`. The `@` scan with its planted control is the backstop.
- D4 S2 is split from S1, so a beta 400 on `authenticationProtocol` cannot lose S1's rows.

## Q-questions for Tuesday (each with a default)
- **Q1 grant scope (needs your read against the grant row):** EXPIRING-GRANTS row 1 says "the refused rows' authentication details ... and the tenant's security-defaults setting". The commission adds (c), the user's MFA registration state, "if a read is permitted". That read is not named in the grant row's words. Default: keep U1-U3 (the commission asks for them; same read class, same identity). If you read the grant narrowly, delete the U line and its steps before the stamp.
- **Q2 how many users for U:** the commission says "that one user". The 530035 rows may belong to two accounts: the ANSWER-2 account, and the lab user replaced at 20:05. Default: each distinct user of the 530035 rows, at most 3, newest first. Narrow it to one in S6 if you want.
- **Q3 hard stop / window:** no time was given. S5 and S8 are yours.

## Sidecar lines for `<kit>.measured` (I could not write it: the commission allows two files; `stamp_check.py` lists 13 claims, 0 measured, rc 1)
```
e3c91f96 | grep -c -F '678329ce-fe59-4764-86ef-0827e78d86e2' <briefs>/2026-12-08_B2822B_X363_STATUS.md -> 1 (its r4 row: accountEnabled true, userType Member)
c0cc3586 | grep -c -i -F 'required scopes are missing in the token' <briefs>/2026-12-08_B2803_X348_STATUS.md -> 2 (row r7, 403)
aecfb9fc | a folder the seat never opens; no expected output; the drafter opened nothing in it
66c2e9e1 | a field the kit forbids selecting; no expected output; absent from every $select in the kit (by reading)
9aab828b | as 66c2e9e1
3fcf824d | as 66c2e9e1
b89dd18e | as 66c2e9e1; Microsoft's authenticationDetail page (beta) says it may hold a phone number or device name
f3129c26 | an instruction (every read has a projection), not an expected output; the kit's P1, S1, S2, U lines each carry --query (by reading)
41183507 | an edit instruction for S2b, not an expected output
426b613c | grep -c -F 'stored sign-in expired' 2026-12-08_B2822B_SEAT-X363 kit -> 1 (same STOP wording, kept)
388ff285 | a scan instruction; the result is the seat's; control planted outside the project must FIRE
539122d1 | as 388ff285
22c9540a | as 388ff285
```

## Facts re-measured (drafter, read verbs only)
- `<out>` `.tools/b2872-x390` absent (ls rc 1, 07:3x). No `*X390*` file in `<briefs>` (`ls | grep -c X390` -> 0).
- X363 STATUS holds `530035` on 11 lines (grep -c -F). Control: a string that is not there, `NOPE-control-xyz`, -> 0.

## UNMEASURED
- Whether the stored sign-in still holds this morning.
- Whether beta accepts `authenticationProtocol` in `$select`, and the appId+createdDateTime filter.
- Whether the owner identity's role covers userRegistrationDetails. Signin reads worked, and those need one of the same reader roles, so DERIVED likely.
- Whether the `(value || @)` JMESPath parses under az.
- Whether a 530035 row carries `authenticationRequirementPolicies` at all (it may be empty for a pre-MFA block).

## Outside the fences
- Writes: these two files only. One write into the OXPd_2 tree was attempted and refused by the hook, so nothing landed there.
- Never ran: az, Graph, a sign-in, stamp_check `--init`.
- Web reads: learn.microsoft.com only, via WebFetch.
- Model row: opus, as the template's S4 (identity-bearing reads under the owner's sign-in); `BRIEF_SEAT_LEVEL=opus` is in the launch line.
- Read: the commission, the template and its `.measured`, the B2822 commission, X363's STATUS, the first lines of the X348 STATUS (grep), DRAFTER_RULES.md, EXPIRING-GRANTS.md (head), the stamp_check.py header, brief_seat.sh lines 21-29, and models_latest.json (opus id `claude-opus-5-5`).

DRAFTER B2872: DONE
