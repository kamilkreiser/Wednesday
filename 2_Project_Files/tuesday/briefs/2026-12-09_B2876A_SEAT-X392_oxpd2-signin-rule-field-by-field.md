From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail; Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X392 (kit B2876A): the same app sign-in rows seat X390 read, re-read ONE FIELD PER QUERY under the PRODUCT OWNER's STORED datasec-rd sign-in, to name WHICH security-defaults rule refused the phone sign-ins (error 530035): the device-code block, or MFA registration not finished. Nothing is changed.** No history.md entry, even at wrap: STATUS only.

Authority: the product owner's 2026-12-09 07:58:16 ruling on card `datasec-oxpd-signin-rule-narrow-read-1209`, label verbatim *"Yes, one narrower read"*; detail: *"One short seat re-reads the same app sign-in rows, a field at a time, under your stored sign-in; read only; posts which rule it was."* **Spent at your READY or STOPPED. A fix of any kind (security defaults off, a user's MFA registration, a policy) is a NEW ruling: you may propose one, never make it.**

Marks: MEASURED, DERIVED, RELAYED, UNMEASURED. **Tuesday wrote this kit from B2872A; nobody ran its queries.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<out>` = `<project>/.tools/b2876-x392` (new). No `cd`; single-quoted absolute paths; stderr never to /dev/null; never delete. Model **claude-opus-5-5**.

## THE FACTS (MEASURED by seat X390, `<briefs>/2026-12-09_B2872A_X390_STATUS.md`, read it whole)
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`; app `07ae7bd7-6179-46fa-9a69-b523a9e7b625` "OXPd Test Server".
- X390's S2 (beta signIns, the filter below, `$select=createdDateTime,correlationId,originalTransferMethod,authenticationProtocol`) answered 200 with 5 rows; the three 530035 rows (corr 025bb89c, 834e2d5b, b426b03b at 09:56:16Z) carry `originalTransferMethod` deviceCodeFlow.
- X390's S1 (the same filter, a `$select` of 11 fields) answered **400 "Unsupported Query."** So the filter is accepted; WHICH selected field Graph refused is UNMEASURED. That is what you find, one field per query.
- **Identity:** `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure'`, his login. Never `az login`, a service-principal login or `az logout`; never the folder `.azure-oxpd2-sp`; never open, list or print anything in `4_Credentials/`.
- **Never select or print** `userPrincipalName`, `userDisplayName`, `signInIdentifier`, `ipAddress`, `location`, `deviceDetail`, `userAgent`, `authenticationMethodDetail` (may hold a phone number) or a token.

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- The kit's last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- Any `<briefs>/*X392*` file other than this kit's copy and your STATUS; an Azure CLI process (`pgrep -fl ' az '`; read the lines).
- `<out>` exists.

## THE COMMANDS (every one exactly as written)
Each az call: `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure' az ... </dev/null > '<out>/<n>.json' 2> '<out>/<n>.err'; echo "rc $?"`, stdin closed. `<URL>` = `https://graph.microsoft.com/beta/auditLogs/signIns?\$filter=appId eq '07ae7bd7-6179-46fa-9a69-b523a9e7b625' and createdDateTime ge 2026-12-07T23:00:00Z&\$top=50`.
- **A (before EVERY other az call):** `az account show --query "{tenantId:tenantId,userType:user.type,domainOk:ends_with(user.name,'@datasec-rd.com')}" -o json`. Must give tenantId `ec01829b-fdcb-4503-9834-eb2ffbd99169`, userType `user`, domainOk `true`; else STOP `owner identity failed <rows>`.
- **F1 the rule's provider:** `az rest --method get --url "<URL>&\$select=createdDateTime,correlationId,authenticationRequirementPolicies" --query "value[].{t:createdDateTime,corr:correlationId,reqBy:authenticationRequirementPolicies}"`
- **F2:** same, `\$select=createdDateTime,correlationId,authenticationRequirement`, `--query "value[].{t:createdDateTime,corr:correlationId,req:authenticationRequirement}"`
- **F3:** same, `\$select=createdDateTime,correlationId,status`, `--query "value[].{t:createdDateTime,corr:correlationId,err:status.errorCode,reason:status.failureReason,more:status.additionalDetails}"`
- **F4:** same, `\$select=createdDateTime,correlationId,authenticationDetails`, `--query "value[].{t:createdDateTime,corr:correlationId,steps:authenticationDetails[].{at:authenticationStepDateTime,method:authenticationMethod,step:authenticationStepRequirement,ok:succeeded,why:authenticationStepResultDetail}}"`
- **F5:** same, `\$select=createdDateTime,correlationId,clientAppUsed,isInteractive`, `--query "value[].{t:createdDateTime,corr:correlationId,client:clientAppUsed,inter:isInteractive}"`
- **F6:** same, `\$select=createdDateTime,correlationId,userId`, `--query "value[].{t:createdDateTime,corr:correlationId,user:userId}"`
- A 400 or 403 on any F is a RESULT: record its code and message verbatim and go on to the next. **No other az verb**; `--method` is always `get`; any create/update/delete/add/set/patch/login/logout, `--resource` or a second client: STOP `write verb refused`. No query without `--query`. No user read, no policy read.

## THE WORK
0. STATUS `<briefs>/2026-12-09_B2876A_X392_STATUS.md`, first line `PROGRESS B2876A-X392: PENDING` within 5 minutes (temp file then `os.replace`, every update). REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`). Read `<project>/CLAUDE.md` and X390's STATUS whole.
1. `mkdir -p '<out>'`. Then A, F1, A, F2, A, F3, A, F4, A, F5, A, F6, each its own command, clock from `date` in the same command. Per call into STATUS: the command name, rc, bytes of out and err, the result fields (object ids fine; no name, no IP, no token).
2. **Sign-in gone:** A fails, or stderr names `az login`, interactive, MFA, expired, refresh token or device code: STOP, last line `STOPPED: NEEDS TUESDAY stored sign-in expired`. You never sign in.
3. **Which rule:** for each 530035 row (match by correlationId and time): `reqBy[].requirementProvider` (Microsoft's values include `securityDefaults` and `mfaRegistrationRequiredBySecurityDefaults`), `req`, `client`, the steps and `why`, beside X390's `deviceCodeFlow`. Reading (DERIVED from Microsoft's security-defaults page): device-code transfer with no MFA-registration provider = **the device-code block**; `mfaRegistrationRequiredBySecurityDefaults` = **MFA registration not finished**; both, or neither = say so. Name which fields Graph refused, if any.
4. Scan `<out>` for `eyJ` and `@` by `/usr/bin/grep -r -c`; control: plant `eyJx` and `a@b` in a scratch file outside the project, both must FIRE. A hit in `<out>`: never print the line; report file and count. `pgrep -fl ' az '` after: none left. No `az logout`.

## STATUS sections
Step 0 · PRIOR WORK (X390 settled / did not) · CALLS (one row per call) · **FINDINGS**: RULE (device-code block / MFA registration / both / UNMEASURED) with per-row deciding fields; REFUSED FIELDS; EVIDENCE (one line); **PROPOSED NEXT STEP** (never made here) · NOT RUN · FOR TUESDAY (one board line in plain words, no id).

**LAST LINE:** `READY B2876A-X392: <result in under 12 words>` | `STOPPED: NEEDS TUESDAY <q>`.

## STANDING LINES
Reads only, one identity, one tenant. No repository write, no Jira, no printer, no relay, no deploy, no message to any human. Other OXPd2 seats: no contact, no shared path. No history.md entry, even at wrap: STATUS only.

## Stamp
- (S1) STAMP: Tuesday s502, 08:00. Kit written by Tuesday from the stamped B2872A (same identity, tenant, app, filter, refusals and scan), its one query split into F1..F6, one field group each, because X390's S2 (same filter) answered 200 and its S1 (11 fields) answered 400. Read whole (head printed, body written in this session). stamp_check 13 of 13. <out> .tools/b2876-x392 absent (ls rc 1); 0 X392 files in <briefs>.
- (S2) RULING: the product owner's words, printed by Tuesday from decision_queue.sh show datasec-oxpd-signin-rule-narrow-read-1209: choice='a' (Yes, one narrower read), ruled_ts 2026-12-09T07:58:51; option a detail verbatim in the Authority line above. Tuesday posts; the seat never does.
- (S3) PANES: tmux read by Tuesday s502: coordinator %0 and seat Datasec/OXPd2-X386 (%1995, a code seat on secret-put tests; runs no az). Allowed beside: X386 and any later OXPd code seat; none runs az.
- (S4) MODEL-AND-LEVEL: claude-opus-5-5, BRIEF_SEAT_LEVEL=opus (identity-bearing reads under the owner's sign-in).
- (S5) HARD-STOP: start at launch; READY within 45 minutes of the seat's own Step 0 clock; hard stop 60 minutes after it: write STOPPED: NEEDS TUESDAY hard stop and end.
- (S6) GRANT: EXPIRING-GRANTS.md row 9 (TUESDAY: ONE OXPd seat (kit B2876A, seat X392) may re-read ... ONE FIELD PER QUERY), an EVENT grant, SPENT at this seat's READY or STOPPED.

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X392 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2876A_SEAT-X392_oxpd2-signin-rule-field-by-field.md'"`

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s502, written by Tuesday; head lines 1-8 printed whole)
