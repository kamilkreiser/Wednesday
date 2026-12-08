From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail; Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X390 (kit B2872A): read-only Graph reads under the PRODUCT OWNER's STORED datasec-rd sign-in to say WHICH security-defaults rule refused the phone sign-ins (error 530035): the typed-code (device code) block, or MFA registration not finished. Nothing is changed.** No history.md entry, even at wrap: STATUS only.

Authority: the product owner's 2026-12-09 07:26:02 ruling, label verbatim *"An agent reads, using my stored sign-in"*; detail: *"One short seat makes these reads only, under your stored datasec-rd sign-in, nothing changed, and posts which rule blocked the sign-in before the option 3 build is planned."* **Spent at your READY or STOPPED. A fix of any kind (security defaults off, a user's MFA registration, a policy) is a NEW ruling: you may propose one, never make it.**

Marks: MEASURED, DERIVED, RELAYED, UNMEASURED. **The drafter ran no az command and no Graph call for this kit.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<out>` = `<project>/.tools/b2872-x390` (new). No `cd`; single-quoted absolute paths; stderr never to /dev/null; never delete. Model **claude-opus-5-5**.

## THE FACTS (RELAYED from seat X363's STATUS, `<briefs>/2026-12-08_B2822B_X363_STATUS.md`, read it whole)
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`; app `07ae7bd7-6179-46fa-9a69-b523a9e7b625` "OXPd Test Server"; 0 Conditional Access policies (X348).
- App rows with errorCode 530035, failureReason "Access has been blocked by security defaults.": 2026-12-07T23:56:21Z (corr 025bb89c...), 2026-12-08T07:40:20Z (834e2d5b...), 09:56:16Z (b426b03b..., after two 50126 rows). Whose account each is: UNMEASURED.
- The ANSWER-2 account, object `678329ce-fe59-4764-86ef-0827e78d86e2`: accountEnabled true, userType Member.
- Seat X348's read of the security-defaults policy answered 403 "required scopes are missing in the token" (`<briefs>/2026-12-08_B2803_X348_STATUS.md`, row r7). Expect the same; it is a RESULT.
- Microsoft's security-defaults page (learn.microsoft.com/en-us/entra/fundamentals/security-defaults, RELAYED by the drafter 2026-12-09) lists, among its rules, "Requiring all users to register for multifactor authentication" and "Blocking device code flow".
- **Identity:** `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure'`, his login. You never run `az login`, a service-principal login or `az logout`; never the folder `.azure-oxpd2-sp`; you never open, list or print anything in `4_Credentials/`. Whether the stored sign-in still holds: UNMEASURED.
- **Never print or select** `userPrincipalName`, `userDisplayName`, `signInIdentifier`, `ipAddress`, `location`, `deviceDetail`, `userAgent`, `authenticationMethodDetail` (may hold a phone number) or a token. Every read below carries an az `--query` projection, so those fields never reach `<out>`.

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- The kit's last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- Any `<briefs>/*X390*` file other than this kit's copy and your STATUS; an Azure CLI process (`pgrep -fl ' az '`; read the lines; macOS `shazameventsd` is not az).
- `<out>` exists.

## THE COMMANDS (every one exactly as written)
Each az call: `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure' az ... </dev/null > '<out>/<n>.json' 2> '<out>/<n>.err'; echo "rc $?"`, stdin closed.
- **A (before EVERY other az call):** `az account show --query "{tenantId:tenantId,userType:user.type,domainOk:ends_with(user.name,'@datasec-rd.com')}" -o json`. Must give tenantId `ec01829b-fdcb-4503-9834-eb2ffbd99169`, userType `user`, domainOk `true`. Anything else: STOP `owner identity failed <rows>`.
- **S1 (a: the app's rows since the morning, with how each was decided):** `az rest --method get --url "https://graph.microsoft.com/beta/auditLogs/signIns?\$filter=appId eq '07ae7bd7-6179-46fa-9a69-b523a9e7b625' and createdDateTime ge 2026-12-07T23:00:00Z&\$top=50&\$select=createdDateTime,correlationId,userId,status,conditionalAccessStatus,authenticationRequirement,authenticationRequirementPolicies,authenticationDetails,clientAppUsed,isInteractive,signInEventTypes" --query "{next:\"@odata.nextLink\"!=null,rows:value[].{t:createdDateTime,corr:correlationId,user:userId,err:status.errorCode,reason:status.failureReason,more:status.additionalDetails,ca:conditionalAccessStatus,req:authenticationRequirement,reqBy:authenticationRequirementPolicies,client:clientAppUsed,inter:isInteractive,types:signInEventTypes,steps:authenticationDetails[].{at:authenticationStepDateTime,method:authenticationMethod,step:authenticationStepRequirement,ok:succeeded,why:authenticationStepResultDetail}}}"`
- **S2 (a: the grant used, beta only):** the same URL with `&\$select=createdDateTime,correlationId,originalTransferMethod,authenticationProtocol` and `--query "value[].{t:createdDateTime,corr:correlationId,transfer:originalTransferMethod,proto:authenticationProtocol}"`. v1.0 refused `authenticationProtocol` (X348, 400); on beta: UNMEASURED. **Only if S2 answers 400:** **S2b** the same with `,authenticationProtocol` and `proto:authenticationProtocol` taken out; record both.
- **P1 (b: security defaults):** `az rest --method get --url "https://graph.microsoft.com/v1.0/policies/identitySecurityDefaultsEnforcementPolicy?\$select=id,isEnabled" --query "{id:id,isEnabled:isEnabled}"`. A 403 is a RESULT: record its error code and message verbatim, then go on.
- **No user read (removed at the stamp by Tuesday):** the product owner's ruling names two reads, the refused rows' authentication details and the tenant's security-defaults setting. A read of any user's MFA registration state (`/reports/authenticationMethods/...`) is outside it and is NOT run. The rows' own `requirementProvider` still tells the two rules apart.
- **No other az verb.** `--method` is always `get`. Any az word create/update/delete/add/set/patch/login/logout, a `--method` other than get, `--resource`, or a second client: STOP `write verb refused`. A 403 or `Authorization_RequestDenied` is a RESULT, never worked round.

## THE WORK
0. STATUS `<briefs>/2026-12-09_B2872A_X390_STATUS.md`, first line `PROGRESS B2872A-X390: PENDING` within 5 minutes (built whole to a temp file, then `os.replace`, at every update). REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`). Read `<project>/CLAUDE.md` and X363's STATUS whole. PRIOR WORK: what X348, X355 and X363 settled and did not.
1. `mkdir -p '<out>'`. Then A, S1, A, S2, (A, S2b), A, P1, each its own command, clock from `date` in the same command. Per call into STATUS: the command, rc, bytes of out and err, the result fields (object ids fine; no name, no IP, no token).
2. **Sign-in gone:** A fails, or any stderr naming `az login`, interactive, MFA, expired, refresh token or device code: STOP at once, last line `STOPPED: NEEDS TUESDAY stored sign-in expired`. You never sign in.
3. **Which rule (each answer MEASURED or UNMEASURED, with its call):** for each 530035 row: `reqBy[].requirementProvider` (Microsoft's values include `securityDefaults` and `mfaRegistrationRequiredBySecurityDefaults`), `transfer` (`deviceCodeFlow`?), `proto` (`deviceCode`?), `client`, the steps and `why`. Reading: a device-code transfer or protocol with no MFA-registration provider = **the device-code block**; `mfaRegistrationRequiredBySecurityDefaults` with no device-code mark = **MFA registration not finished**; both, or neither = say so. That reading is DERIVED from Microsoft's page; only the field values are MEASURED.
4. Scan `<out>` for `eyJ` (a token) and `@` (a name) by `/usr/bin/grep -r -c`; control: plant `eyJx` and `a@b` in a scratch file outside the project, both FIRE. A hit in `<out>`: never print the line; report the file and count. `pgrep -fl ' az '` after: none left. No `az logout`.

## STATUS sections
Step 0 · PRIOR WORK · CALLS (one row per call) · **FINDINGS**: RULE (device-code block / MFA registration / both / UNMEASURED), per 530035 row its time, user id, the deciding fields; SECURITY DEFAULTS isEnabled (or the 403); EVIDENCE (the one line that shows it); **PROPOSED NEXT STEP** (never made here; prefer one that needs no tenant change) · NOT RUN · FOR TUESDAY (one board line in plain words, no id).

**LAST LINE:** `READY B2872A-X390: <result in under 12 words>` | `STOPPED: NEEDS TUESDAY <q>`.

## STANDING LINES
PRIOR-WORK CHECK. Reads only, one identity, one tenant. No repository write, no Jira, no printer, no relay, no deploy, no message to any human. Other OXPd2 seats: no contact, no shared path.

## Stamp
- (S1) STAMP: Tuesday s502, 07:49. Read whole by the Read tool (60 lines before the edit). BODY NARROWED BY TUESDAY at the stamp (s501's Q1 ruling, DELTA 2344 item 2a): the drafter's U1..U3 user read (MFA registration state) is REMOVED, because the product owner's card names only two reads; the line now says no user read is run. Q2 is moot with it. Checklist: who-decided grep 3 hits, the card read by decision_queue.sh show (Datasec/OXPd, choice a, ruled 2026-12-09T07:26:20); no base sha, repo file or landing-falsifiable state word in the kit (OXPd main moved to ebfddddb by PR 266, a README line only: no effect); stamp_check 14 of 14 measured (sidecar re-measured by Tuesday, not copied). Outside the frame: az stderr (.err files) may name the account; the Step 4 scan covers every file in <out>, and STATUS carries no name by the kit's rule.
- (S2) RULING: the product owner's words, printed by Tuesday from decision_queue.sh show datasec-oxpd-security-defaults-which-rule-read-1208: choice='a' (An agent reads, using my stored sign-in), ruled_ts=2026-12-09T07:26:20; option a detail verbatim: "One short seat makes these reads only, under your stored datasec-rd sign-in, nothing changed, and posts which rule blocked the sign-in before the option 3 build is planned." Tuesday posts; the seat never does.
- (S3) PANES: cockpit.sh status read by Tuesday s502: only the coordinator pane tuesday %0 is alive; no OXPd2 seat pane. pgrep for an az process printed nothing. Allowed beside: later OXPd code seats (X380, X386, X388, X389), none of which runs az.
- (S4) MODEL-AND-LEVEL: claude-opus-5-5, BRIEF_SEAT_LEVEL=opus (routing: identity-bearing reads under the owner's sign-in, Opus).
- (S5) HARD-STOP: start at launch; READY within 45 minutes of the seat's own Step 0 clock; hard stop 60 minutes after that clock: write STOPPED: NEEDS TUESDAY hard stop and end.
- (S6) GRANT: EXPIRING-GRANTS.md row 9 (TUESDAY: ONE OXPd seat may run under Kam's STORED datasec-rd sign-in to READ which security-defaults rule blocked the phone sign-in ... reads only, NO change), an EVENT grant, SPENT at this seat's READY or STOPPED. Two reads only: the refused rows' authentication details (S1, S2/S2b) and the security-defaults setting (P1).
- (S7) PRIOR STATUS FILES: ls of <briefs> filtered on X390 printed 0 lines (Tuesday s502); <out> .tools/b2872-x390 absent (ls rc 1).
- (S8) LAUNCH WINDOW: now, at Tuesday's launch after this stamp; no printer, no human.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X390 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2872A_SEAT-X390_oxpd2-secdefaults-which-rule.md'"`

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s502, by the Read tool, whole, then narrowed by four edits named in S1)
