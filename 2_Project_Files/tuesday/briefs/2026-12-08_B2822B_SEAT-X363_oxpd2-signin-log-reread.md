From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap** (no mail; Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X363 (kit B2822B): FIVE read-only Graph reads (six if one is refused) under the PRODUCT OWNER's STORED datasec-rd sign-in, AFTER 21:00 AEDT: does Microsoft's sign-in log now hold tonight's refused phone sign-in (2026-12-08 07:40:37Z) to `OXPd Test Server`, and if not, why not. Nothing is changed.** No history.md entry, even at wrap: STATUS only.

**START NOT BEFORE 21:00:00 AEDT 2026-12-08.** Step 0 prints `date`; before 21:00:00 write `WAITING: until 21:00` in STATUS and wait (`sleep` of at most 300 s at a time, `date` after each); no az command before then.

Authority: the product owner's 2026-12-08 19:48:57 ruling, option c "Both", whose read half is option a's detail, verbatim: *"An agent re-reads the sign-in log after about 21:00 under your stored datasec-rd sign-in (read only, nothing changed) and posts the result."* **Spent at your READY or STOPPED. A fix of any kind (user, consent, assignment, audience, policy) is a NEW ruling: you may propose one, never make it.** The re-test half of that ruling is NOT yours.

Marks: MEASURED, DERIVED, RELAYED, UNMEASURED. **The drafter ran no az command for this kit.**

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<briefs>` = `<project>/1_Project_Definition/Briefs`. `<out>` = `<project>/.tools/b2822-x363` (new; `.tools/` is git-ignored). No `cd`; single-quoted absolute paths; stderr never to /dev/null; never delete. Model **claude-opus-5-5**.

## THE FACTS (RELAYED from seat X355's STATUS, `<briefs>/2026-12-08_B2816_X355_STATUS.md`, read whole)
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`; app `07ae7bd7-6179-46fa-9a69-b523a9e7b625` "OXPd Test Server", single-tenant, public client on, assignment not required, 0 Conditional Access policies.
- Tonight's account (call it only "the ANSWER-2 account") is object `678329ce-fe59-4764-86ef-0827e78d86e2`, a user of that tenant; its domain is the tenant's initial domain (X355 STATUS, CALLS row r1). It signed in by passkey.
- The attempt: correlation `d0117d60-c7ad-4421-b4d3-742540c0d80f`, 07:40:37Z. At 18:51-18:52 AEDT (71 minutes later) the v1.0 log read by correlation and the read by app for 07:30-07:50Z each answered 200 with `"value": []`.
- **Never select `authenticationProtocol`** (v1.0 refused it 400, seat X348). Never select or print `userPrincipalName`, an IP address or a token.
- **Identity:** `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure'`, his login. You never run `az login`, a service-principal login or `az logout`; never the folder `.azure-oxpd2-sp`; you never open, list or print anything in `4_Credentials/`. Whether the stored sign-in still holds tonight: UNMEASURED (it held at 18:52).

## REFUSE AT ONCE (Step 0; last line `STOPPED: NEEDS TUESDAY <which>`)
- The kit's last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- Any `<briefs>/*X363*` file other than this kit's copy and your STATUS; an Azure CLI process (`pgrep -fl ' az '`; read the lines; macOS `shazameventsd` is not az).
- `<out>` exists.

## THE COMMANDS (every one exactly as written)
Each az call carries the variable inline: `AZURE_CONFIG_DIR='<project>/4_Credentials/.azure' az ... </dev/null > '<out>/<n>.json' 2> '<out>/<n>.err'; echo "rc $?"`, stdin closed so a prompt fails instead of waiting.
- **A (before EVERY other az call):** `az account show --query "{tenantId:tenantId,userType:user.type,domainOk:ends_with(user.name,'@datasec-rd.com')}" -o json`. Must give tenantId `ec01829b-fdcb-4503-9834-eb2ffbd99169`, userType `user`, domainOk `true` (seat X355 read exactly these at 18:51). Anything else: STOP `owner identity failed <rows>`.
- **R1 (the attempt again):** `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$filter=correlationId eq 'd0117d60-c7ad-4421-b4d3-742540c0d80f'&\$select=createdDateTime,appId,appDisplayName,status,conditionalAccessStatus,correlationId,resourceDisplayName,resourceId,clientAppUsed,isInteractive"`
- **R2 (control: ANY row of the app, ever):** `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$filter=appId eq '07ae7bd7-6179-46fa-9a69-b523a9e7b625'&\$top=5&\$select=createdDateTime,status,correlationId,isInteractive"`
- **R3 (control: ANY row of the tenant):** `az rest --method get --url "https://graph.microsoft.com/v1.0/auditLogs/signIns?\$top=3&\$select=createdDateTime,appDisplayName,status"`. It tells "the log is empty or unreadable for this tenant" from "nothing for this app".
- **R4 (the user's fields by id):** `az rest --method get --url "https://graph.microsoft.com/v1.0/users/678329ce-fe59-4764-86ef-0827e78d86e2?\$select=id,accountEnabled,userType,createdDateTime"`
- **R5 (the beta log, interactive AND non-interactive):** `az rest --method get --url "https://graph.microsoft.com/beta/auditLogs/signIns?\$filter=correlationId eq 'd0117d60-c7ad-4421-b4d3-742540c0d80f' and (signInEventTypes/any(t: t eq 'interactiveUser' or t eq 'nonInteractiveUser'))&\$select=createdDateTime,appId,appDisplayName,status,conditionalAccessStatus,correlationId,resourceDisplayName,clientAppUsed,isInteractive,signInEventTypes"`. The filter form is the drafter's from memory of Microsoft's documentation: UNMEASURED. **Only if R5 answers 400:** **R5b** the same URL with `and (signInEventTypes/...)` taken out; record both.
- **No other az verb.** `--method` is always `get`. Any az word create/update/delete/add/set/patch/login/logout, or a `--method` other than get: STOP `write verb refused`. A 403 or `Authorization_RequestDenied` on a read is a RESULT, not a stop (record it verbatim, no token, go on).

## THE WORK
0. STATUS `<briefs>/2026-12-08_B2822B_X363_STATUS.md`, first line `PROGRESS B2822B-X363: PENDING` within 5 minutes (built whole to a temp file, then `os.replace`, at every update); REFUSE AT ONCE; copy this kit into `<briefs>` (`cp -n`, `cmp`). Read `<project>/CLAUDE.md` and X355's STATUS whole. PRIOR WORK: what X348 and X355 settled and did not. Then the START NOT BEFORE line.
1. `mkdir -p '<out>'`. Then A, R1, A, R2, A, R3, A, R4, A, R5, (A, R5b), each its own command, clock from `date` in the same command. Per call into STATUS: the command, rc, bytes of out and err, the result fields (object ids fine; no address, no IP, no token).
2. **Sign-in gone:** A fails, or any stderr naming `az login`, interactive, MFA, expired, refresh token or device code: STOP at once, last line `STOPPED: NEEDS TUESDAY stored sign-in expired`. You never sign in.
3. **Reading a row (R1, R2, R5):** createdDateTime, `status.errorCode`, `status.failureReason`, `status.additionalDetails`, conditionalAccessStatus, appDisplayName, resourceDisplayName, clientAppUsed, isInteractive, signInEventTypes (R5), whether correlationId equals d0117d60. The errorCode's meaning comes only from Microsoft's text in the row; anything you add is marked DERIVED.
4. Scan `<out>` for `eyJ` (a token) by `/usr/bin/grep -r -c`; control: a planted `eyJx` in a scratch file outside the project FIRES. `pgrep -fl ' az '` after: none left. No `az logout`.

## STATUS sections
Step 0 · PRIOR WORK · CALLS (one row per call) · **FINDINGS**: CAUSE (the error code and Microsoft's reason, if any row now exists for d0117d60; else "no row" and what R2, R3 and R5 each show about WHY there is none), EVIDENCE (the one line that shows it), the user's accountEnabled and userType from R4, **PROPOSED NEXT STEP** (never made here; prefer one that needs no tenant change) · NOT RUN · FOR TUESDAY (one board line in plain words, no id but the error code).

**LAST LINE:** `READY B2822B-X363: <result in under 12 words>` (`tuesday/tools/status_watch.sh:56` matches `"READY B"[0-9]*`) | `STOPPED: NEEDS TUESDAY <q>`.

## STANDING LINES
Reads only, one identity, one tenant. No repository write, no Jira, no printer, no relay, no deploy, no message to any human. Beside you may run OXPd2 code seats (S3): no contact, no shared path; none of them runs az.

## Stamp
- (S1) STAMP: Tuesday s486, 20:41 (date read 20:41:05). Read whole by the Read tool, all 58 lines. Main moved since drafting (PR 243 landed, main 082de15a): this kit names no base sha, no repo file and no state word a landing falsifies; its subject (tonight's 07:40:37Z attempt by the ANSWER-2 account) is unchanged. NOTE: the lab test user was replaced at 20:05 (oxpd.test2, re-test is seat X364); that does NOT change these reads, which are about the earlier attempt.
- (S2) RULING (the product owner's words, printed by Tuesday): decision_queue.sh show datasec-oxpd-signin-refusal-next-step-1208 at 20:41: choice='c' (Both), ruled_ts=2026-12-08T19:48:57; option a detail verbatim: "An agent re-reads the sign-in log after about 21:00 under your stored datasec-rd sign-in (read only, nothing changed) and posts the result." Tuesday posts; the seat never does.
- (S3) PANES: cockpit.sh status at 20:41: Datasec/OXPd2-X364 %1896 (M577 re-test with the product owner at 21:15, azbridge + 443, NO az; its own S4 names X363 as allowed beside) and Datasec/OXPd2-X358 %1893 (code seat, idle at READY). Allowed beside: those two, and a code seat X365 if launched. Neither runs az.
- (S4) MODEL-AND-LEVEL: claude-opus-5-5, BRIEF_SEAT_LEVEL=opus (routing: identity-bearing reads under the owner's sign-in, Opus).
- (S5) HARD-STOP (start not before 21:00; READY by; stop): start not before 21:00:00 AEDT 2026-12-08; READY by 21:45 AEDT; hard stop 22:15 AEDT 2026-12-08 (write STOPPED: NEEDS TUESDAY hard stop and end).

**Launch (Tuesday), after the Stamp, at or after 21:00:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X363 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2822B_SEAT-X363_oxpd2-signin-log-reread.md'"`

READ-WHOLE-BY-TUESDAY: DONE (Tuesday s486, by the Read tool, all 58 lines)
