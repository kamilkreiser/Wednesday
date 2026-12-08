From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail; Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X355 (kit B2816): SIX READ-ONLY Graph/Entra reads plus one repository code read, under the PRODUCT OWNER's STORED datasec-rd sign-in: why Microsoft refused tonight's phone sign-in (the ANSWER-2 account of B2813, 2026-12-08 07:40:37Z) to `OXPd Test Server`. Nothing is changed.** No history.md entry, even at wrap: STATUS only.

Authority: card `datasec-oxpd-m577-refusal-signin-log-read-1208`, ruled a from the product owner's live-board tap at 18:48:05, label verbatim: *"An agent reads, using my stored sign-in"*; the card's option detail verbatim: "Read-only calls under your stored datasec-rd sign-in (tonight's sign-in log entry and the app's scope settings); nothing changed; the cause and the fix posted to you." **Spent at your READY or STOPPED. A fix (adding or inviting a user, consent, sign-in audience, assignment) is a NEW ruling: you propose it, you never make it.**

Written 2026-12-08 by Tuesday s483 (`date` before writing: 18:49:00 AEDT). Marks: RELAYED, DERIVED, UNMEASURED. **Tuesday ran no az command for this kit.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<out>` = `<project>/.tools/b2816-x355` (new; `.tools/` is gitignored, RELAYED from kit B2803 line 7). No `cd`; single-quoted absolute paths; stderr never to /dev/null; never delete. Model **claude-opus-5-5**.

## THE FACTS
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`; appId `07ae7bd7-6179-46fa-9a69-b523a9e7b625` "OXPd Test Server" (RELAYED, kit B2803 line 10). This morning's seat X348 read: appRoleAssignmentRequired false, 0 Conditional Access policies, consent 13 scopes; its sign-in log read was REFUSED 400 because v1.0 `signIn` has no `authenticationProtocol` (RELAYED, `<briefs>/2026-12-08_B2803_X348_STATUS.md` lines 31 and 41). **Never select `authenticationProtocol`.**
- **Identity (RELAYED, kit B2803 line 11):** `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure'`, his login. **You never run `az login`, a service-principal login or `az logout`.** Never the folder `.azure-oxpd2-sp`. You never open, list or print anything in `4_Credentials/`. Whether the stored sign-in still holds tonight: UNMEASURED (X348 used it at 11:3x).
- **Tonight's account** is the one address in `<briefs>/2026-12-08_B2813_X353_ANSWER-2.md` matching `/usr/bin/grep -o -E '[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.onmicrosoft\.com'` (Tuesday counted 1 at 18:49; domain `kamildatasecrd.onmicrosoft.com`). The same file's S4 line holds Correlation Id `d0117d60-c7ad-4421-b4d3-742540c0d80f`, Request Id `ba11cd16-e806-4f1d-99a5-59a93c21a000`, Timestamp `2026-12-08T07:40:37Z`; the product owner saw "Your sign-in was successful but you don't have permission to access this resource", then AADSTS900561 after OK. In STATUS write it only as "the ANSWER-2 account"; its domain may be written.
- **The open question (DERIVED, unproven either way):** is that domain a verified domain of tenant ec01829b, and does the account exist there? The predecessor's 18:42 board line withdrew "the account is not in the tenant" as refuted; that withdrawal rests on the account being of the test tenant, which no read has shown. R1 and R2 settle it.

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- The kit's last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- Any `<briefs>/*X355*` file other than this kit's copy and your STATUS; an Azure CLI process (`pgrep -fl ' az '`; read the lines; macOS `shazameventsd` is not az).
- `<out>` exists.

## THE COMMANDS (every one exactly as written)
Each az call carries the variable inline: `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure' az ... </dev/null > '<out>/<n>.json' 2> '<out>/<n>.err'; echo "rc $?"`, stdin closed so a prompt fails instead of waiting.
- **A (before EVERY az read):** `az account show --query "{tenantId:tenantId,userType:user.type,domainOk:ends_with(user.name,'@datasec-rd.com')}" -o json`. Must give tenantId `ec01829b-fdcb-4503-9834-eb2ffbd99169`, userType `user`, domainOk `true`. Anything else: STOP `owner identity failed <rows>`.
- **R1** `az rest --method get --url "https://graph.microsoft.com/v1.0/organization?\$select=id,verifiedDomains"`: is `kamildatasecrd.onmicrosoft.com` among verifiedDomains (yes/no), and which domain is initial.
- **R2** `az ad user show --id "<the ANSWER-2 account>" --query "{id:id,accountEnabled:accountEnabled,userType:userType}" -o json` (a not-found error is a RESULT: record it).
- **R3 (decisive)** `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$filter=correlationId eq 'd0117d60-c7ad-4421-b4d3-742540c0d80f'&\$select=createdDateTime,userPrincipalName,appId,appDisplayName,status,conditionalAccessStatus,correlationId,resourceDisplayName,resourceId,clientAppUsed,isInteractive"`
- **R4** (only if R3 is 0 rows or refused): `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$filter=appId eq '07ae7bd7-6179-46fa-9a69-b523a9e7b625' and createdDateTime ge 2026-12-08T07:30:00Z and createdDateTime le 2026-12-08T07:50:00Z&\$select=createdDateTime,userPrincipalName,status,conditionalAccessStatus,correlationId,resourceDisplayName,resourceId,clientAppUsed"`
- **R5** `az ad app show --id 07ae7bd7-6179-46fa-9a69-b523a9e7b625 --query "{signInAudience:signInAudience,isFallbackPublicClient:isFallbackPublicClient,requiredResourceAccess:requiredResourceAccess}" -o json`
- **R6** `az rest --method get --url "https://graph.microsoft.com/v1.0/policies/authorizationPolicy?\$select=allowInvitesFrom,defaultUserRolePermissions,guestUserRoleId"`
- **C1 (code, no az):** the project folder is not a git repository; read main through seat X352's clone, read verbs only (never fetch, checkout or commit there): `git -C '<project>/.tools/b2811-x352/clone' grep -n -i -E 'devicecode|scope=' 09642cbb70b1854c6f9aeaafee9910fe411f7ac9 -- src` (Tuesday ran it after the 18:49:00 read: rc 0, 146 lines, mostly `src/Datasec.Suite.Identity.Entra/DeviceCode/`). From those files, report the authority URL the device-code start posts to (tenant id, `common` or `organizations`) and the scope string it sends, file:line (`git -C ... show 09642cbb...:<path>` to read a file).
- **No other az verb.** `--method` is always `get`. Any az word create/update/delete/add/set/login/logout, or a `--method` other than get: STOP `write verb refused`. A 403 or `Authorization_RequestDenied` on a read is a RESULT, not a stop (record verbatim, no token, go on).

## THE WORK
0. STATUS `<briefs>/2026-12-08_B2816_X355_STATUS.md`, first line `PROGRESS B2816-X355: PENDING` within 5 minutes (built whole to a temp file, then `os.replace`, at every update); REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`). Read `<project>/CLAUDE.md` and X348's STATUS FINDINGS (lines 40-71). PRIOR WORK: X348 (this morning) and its F2; say what it settled and what it did not.
1. `mkdir -p '<out>'`. Then A, R1, A, R2, A, R3, (A, R4), A, R5, A, R6, then C1, each its own command, clock from `date` in the same command. Per call into STATUS: the command (account written as "the ANSWER-2 account"), rc, bytes of out and err, the result fields (object ids fine; no address other than the domain, no IP, no token).
2. **Sign-in gone:** A fails, or any stderr naming `az login`, interactive, MFA, expired, refresh token or device code: STOP at once, last line `STOPPED: NEEDS TUESDAY stored sign-in expired`. You never sign in.
3. **R3/R4 reading:** for each row: createdDateTime, `status.errorCode`, `status.failureReason`, `status.additionalDetails`, conditionalAccessStatus, appDisplayName, resourceDisplayName, resourceId, clientAppUsed, whether correlationId equals ANSWER-2's, whether userPrincipalName equals the ANSWER-2 account (yes/no only). Look up the errorCode's meaning only from Microsoft's text in the row itself; anything else you add is marked DERIVED.
4. Scan `<out>` for `eyJ` (a token) by `/usr/bin/grep -r -c`, control: a planted `eyJx` in a scratch file outside the project FIRES. `pgrep -fl ' az '` after: none left. No `az logout`.

## STATUS sections
Step 0 · PRIOR WORK · CALLS (one row per call) · **FINDINGS**: CAUSE (with the error code, or "no log row, DERIVED from R1/R2/R5/C1"), EVIDENCE (the one line that shows it), whether X348's withdrawn reading ("the account is not in the tenant") is in fact TRUE or FALSE for tonight's account, **PROPOSED FIX** (exactly what would change, on which object, who would make it: the product owner's click or an agent under a NEW ruling; never made here; prefer a fix that needs no tenant change if one exists, e.g. signing in with an account of the tenant) · NOT RUN · FOR TUESDAY (one board line, plain words).

**LAST LINE:** `READY B2816-X355: <cause in under 12 words>` | `STOPPED: NEEDS TUESDAY <q>`.

## STANDING LINES
Reads only, one identity, one tenant. No repository write, no Jira, no printer, no relay, no deploy, no message to any human. Beside you run `Datasec/OXPd2-X352` (idle, done), `Datasec/OXPd2-X353` (the re-test window, closing; it holds the relay path, not az) and `Datasec/OXPd2-X354` (screens code lane): no contact, no shared path; none of them runs az.

## Stamp
- (S1) STAMP: STAMPED by Tuesday s483 after writing with the Write tool (the whole text is this session's own); facts relayed from kit B2803 and X348's STATUS lines 31, 41, 54 (read at 18:48 by grep, printed in full in the session); the ANSWER-2 domain counted 1 at 18:49:00.
- (S2) CARD: `datasec-oxpd-m577-refusal-signin-log-read-1208` ruled a by Tuesday from the product owner's 18:48:05 tap (`decision_queue.sh rule` printed `ruled: ... -> a`, live board HTTP 200).
- (S3) PANES: live beside you and ALLOWED: `Datasec/OXPd2-X352`, `Datasec/OXPd2-X353`, `Datasec/OXPd2-X354` (cockpit.sh status at 18:49). Any other OXPd2 pane: REFUSE.
- (S4) MODEL-AND-LEVEL: claude-opus-5-5, launched at level opus.
- (S5) HARD-STOP: start by 19:19; READY by 20:04; stop 20:29 (AEDT 2026-12-08).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X355 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2816_SEAT-X355_oxpd2-retest-refusal-reads.md'"`

READ-WHOLE-BY-TUESDAY: DONE 18:50 AEDT 2026-12-08 Tuesday s483
