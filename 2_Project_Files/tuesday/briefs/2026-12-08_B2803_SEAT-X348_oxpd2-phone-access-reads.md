From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail; Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X348 (commission B2803): SEVEN READ-ONLY Graph/Entra reads, under the PRODUCT OWNER's STORED datasec-rd sign-in,: why Microsoft refused his phone sign-in to `OXPd Test Server` (2026-12-07 ~23:56Z). Nothing is changed.** No history.md entry, even at wrap: STATUS only.

Authority (EXPIRING-GRANTS.md top row, the product owner's 2026-12-08 11:26:33 ruling, his label verbatim: *"An agent reads, using my stored sign-in"*; the row's scope verbatim: "The seven reads of plan `tuesday/briefs/2026-12-08_B2801_PHONE-SIGNIN-PLAN.md` section 3 ...; `az account show` must return tenant ec01829b before each; GET only (no az write verb, no PATCH/POST/DELETE); output posted to [the product owner] as the cause and a proposed fix." **The grant is SPENT at your READY or STOPPED. A fix (assigning a user, consent, assignment-required, Conditional Access) is a NEW ruling: you propose it, you never make it.**

Drafted 2026-12-08 (`date` at drafting: 11:31:31 AEDT) for Tuesday s482. Marks: MEASURED (sidecar `.measured`), RELAYED, DERIVED, UNMEASURED. **The drafter ran no az command.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<out>` = `<project>/.tools/b2803-x348` (new; `.tools/` is gitignored, `.gitignore:25`). No `cd`; single-quoted absolute paths; stderr never to /dev/null; never delete. Model **claude-opus-5-5** (`<project>/CLAUDE.md`: every agent on the newest Opus).

## THE FACTS
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`; appId `07ae7bd7-6179-46fa-9a69-b523a9e7b625` "OXPd Test Server"; its service principal id begins `a9f973a1` (X238 STATUS:44, MEASURED). Admin consent AllPrincipals 13 of 13 Graph scopes (X238 STATUS:64, RELAYED); public client flows null -> true 2026-12-07 17:54 (X327, RELAYED).
- **Identity (X327's kit, quoted):** "**Identity: `AZURE_CONFIG_DIR` = `<project>/4_Credentials/.azure`** (`dep2339.py:78` `CFG["owner"]`, MEASURED)" and "**You never run `az login`, a service-principal login or `az logout`.** It is his login, not the lane's: it stays as it is." X327 used it 2026-12-07 17:54 with no prompt (X327 STATUS Step 2, RELAYED). Whether it still holds today: UNMEASURED. NEVER the agent folder `.azure-oxpd2-sp` (it has no Graph rights: X324 STATUS:26 `ERROR: Insufficient privileges to complete the operation.`). You never open, list or print anything in `4_Credentials/`.
- **The test account** is the one account `<briefs>/2026-12-08_B2758B_X332_ANSWER-2.md` line 6 names (1 distinct `@datasec-rd.com` address in that file, MEASURED; file sha256 e6713b4b68fc2dc944ec62864417d0aff0f031438e3777d3496b8d0c7b2d01dd). The same line holds the failure: Correlation Id `feffe944-1be1-4e44-a1db-003cfe150b72`, Timestamp `2026-12-07T23:56:30Z` (the AADSTS900561 page; that the "you don't have permission" page came just before it is Tuesday's reading, RELAYED, unmeasured). The account name goes in no kit, commit or board text; in STATUS write it as "the ANSWER-2 account".
- Candidates (DERIVED, plan B2801 s.3): 50105 not assigned; 53003 Conditional Access; 65001 consent; 50020 not a member.

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot unfilled (four underscores), or the kit's last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- Any `<briefs>/*X348*` file other than this kit's copy and your STATUS; a live pane `Datasec/OXPd2-X348` beside yours; an Azure CLI process (`pgrep -fl ' az '`; read the lines; the macOS `shazameventsd` is not az).
- `<out>` exists.

## THE COMMANDS (every one exactly as written; never run by the drafter)
Each call carries the variable inline: `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure' az ... </dev/null > '<out>/<n>.json' 2> '<out>/<n>.err'; echo "rc $?"`, stdin closed so a prompt fails instead of waiting.
- **A (before EVERY read):** `az account show --query "{tenantId:tenantId,userType:user.type,domainOk:ends_with(user.name,'@datasec-rd.com')}" -o json`. Must give tenantId `ec01829b-fdcb-4503-9834-eb2ffbd99169`, userType `user`, domainOk `true`. Anything else: STOP `owner identity failed <rows>`.
- **R1** `az ad sp show --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --query "{id:id,appRoleAssignmentRequired:appRoleAssignmentRequired,accountEnabled:accountEnabled}" -o json`. Its `id` (must begin `a9f973a1`) is `<sp>` below.
- **R2** `az rest --method get --url "https://graph.microsoft.com/v1.0/servicePrincipals/<sp>/appRoleAssignedTo?\$select=principalType,principalId,principalDisplayName,appRoleId"`
- **R3** `az rest --method get --url "https://graph.microsoft.com/v1.0/oauth2PermissionGrants?\$filter=clientId eq '<sp>'"`
- **R4** `az ad user show --id "<the ANSWER-2 account>" --query "{id:id,accountEnabled:accountEnabled,userType:userType}" -o json` (the address taken by `/usr/bin/grep -o -E '[A-Za-z0-9._-]+@datasec-rd\.com'` on ANSWER-2, `sort -u`: must be one line).
- **R5 (decisive)** `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$filter=appId eq '07ae7bd7-6179-46fa-9a69-b523a9e7b625' and createdDateTime ge 2026-12-07T23:45:00Z and createdDateTime le 2026-12-08T00:00:00Z&\$select=createdDateTime,userPrincipalName,status,conditionalAccessStatus,authenticationProtocol,correlationId,resourceDisplayName,appliedConditionalAccessPolicies"`
- **R6** `az rest --method get --url "https://graph.microsoft.com/v1.0/identity/conditionalAccess/policies?\$select=displayName,state,conditions"`
- **R7** `az rest --method get --url "https://graph.microsoft.com/v1.0/policies/identitySecurityDefaultsEnforcementPolicy"`
- **No other az verb.** `--method` is always `get`. Any az word create/update/delete/add/set/login/logout, or a `--method` other than get, typed or proposed by a tool: STOP `write verb refused`. UNMEASURED: whether the Azure CLI's sign-in carries the Graph rights for R5 (AuditLog.Read.All) and R6 (Policy.Read.All); a 403 there is a RESULT, not a stop.

## THE WORK
0. STATUS `<briefs>/2026-12-08_B2803_X348_STATUS.md`, first line `PROGRESS B2803-X348: PENDING` within 5 minutes (built whole to a temp file, then `os.replace`, at every update); REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`, sha256). Read `<project>/CLAUDE.md` and plan B2801 section 3 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2801_PHONE-SIGNIN-PLAN.md` lines 33-56). PRIOR WORK: any other X348 or B2803 file in `<briefs>`; none expected.
1. `mkdir -p '<out>'`. Then A, R1, A, R2, ... A, R7 in that order, each its own command, clock from `date` in the same command. Per call into STATUS: the command (account written as "the ANSWER-2 account"), rc, bytes of out and err, and the result fields (object ids fine; no address, no IP, no token).
2. **Sign-in gone:** A fails, or any stderr naming `az login`, interactive, MFA, expired, refresh token or device code: STOP at once, last line `STOPPED: NEEDS TUESDAY stored sign-in expired`. You never sign in.
3. **A read refused** (403, `Insufficient privileges`, `Authorization_RequestDenied`, or an AADSTS naming consent or scope, e.g. 65001, while A still passes): record the error line verbatim (no token) and go on to the next read. Never retry under another identity or scope.
4. **R5 reading:** for each row in the window: createdDateTime, `status.errorCode`, `status.failureReason`, conditionalAccessStatus, authenticationProtocol, resourceDisplayName, whether correlationId equals ANSWER-2's, whether userPrincipalName equals the ANSWER-2 account (yes/no only). R5 returning 0 rows or refused: say so; the cause is then DERIVED from R1-R4 and R6-R7 and marked so.
5. Scan `<out>` for `eyJ` (a token) by `/usr/bin/grep -r -c`, control: a planted `eyJx` in a scratch file outside the project FIRES. `pgrep -fl ' az '` after: none left. No `az logout`.

## STATUS sections
Step 0 · PRIOR WORK · CALLS (one row per call) · **FINDINGS**: CAUSE (with the R5 error code, or "R5 refused/empty, DERIVED"), EVIDENCE (the one line that shows it), **PROPOSED FIX** (exactly what would change, on which object, and who would make it: the product owner's click, or an agent under a NEW ruling; never made here) · NOT RUN · FOR TUESDAY (board line: "OXPd test tenant: seven read-only checks under the product owner's stored datasec-rd sign-in; cause <x>; nothing changed; A$0").

**LAST LINE:** `READY B2803-X348: <cause in under 12 words>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>`.

## STANDING LINES
Reads only, one identity, one tenant. No repository write, no Jira, no printer, no relay, no deploy, no message to any human. Beside you may run `Datasec/OXPd2-X347` (Panel/Server code lane; no contact, no shared path). The grant is spent at READY or STOPPED.

## Stamp
- (S1) STAMP: STAMPED 11:34:16 AEDT 2026-12-08 by Tuesday s482. Read whole with the Read tool. Checked at source in the stamp action: X327 kit line 11 holds the identity line as quoted; its 'never run `az login`' line present (count 1); no az process running (pgrep, shazam excluded: 0).
- (S2) CARD AND GRANT ROW: card `datasec-oxpd-phone-access-reads-1208` show: `ruling: choice='a'` (ruled by Tuesday from the product owner's live-board tap at 11:26:33); grant row = the top row of `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md` (added by Tuesday s482 the same hour). Spent at your READY or STOPPED.
- (S3) PANES: LIVE beside you and ALLOWED: `Datasec/OXPd2-X347` (Panel/Server code lane; no shared path, no az). Any other OXPd2 pane: REFUSE.
- (S4) MODEL-AND-LEVEL: claude-opus-5-5, launched at level opus.
- (S5) HARD-STOP: start by 12:04; READY by 13:04; stop 13:34 (AEDT 2026-12-08).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X348 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2803_SEAT-X348_oxpd2-phone-access-reads.md'"`

READ-WHOLE-BY-TUESDAY: DONE 11:34:16 AEDT 2026-12-08 Tuesday s482
