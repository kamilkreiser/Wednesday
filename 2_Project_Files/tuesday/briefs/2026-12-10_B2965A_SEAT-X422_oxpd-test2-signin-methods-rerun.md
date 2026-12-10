From Tuesday, Datasec / OXPd_2 lab tenant. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X422 (kit B2965A, a re-run of X414 / kit B2952A): Step 1 reads, READ-ONLY, whether the OXPd agent login may change the lab tenant's sign-in methods policy; if NOT, a hard stop with the click path for the product owner; only if ALLOWED, Step 2 changes two settings for the test user oxpd.test2 only.** No repo, no commit, no PR. **The drafter called no Azure or Graph API: a failure traced to this kit's wording is a STOP question.**

## WHY (marks MEASURED / RELAYED / DERIVED / PREDICTED)
- Who decided: the product owner's 2026-12-09 20:03 ruling (verbatim): "A seat first reads whether our OXPd identity may change the lab tenant's sign-in methods; if yes it changes them for the test user only ...; if no, you get the exact clicks on a card". The fix: "allow third-party authenticator apps and leave it out of the passkey sign-up prompt" (RELAYED).
- Why: seat T01 stopped at 20:00:26: after sign-in the set-up page offered only passkeys (its STATUS line 50, MEASURED).
- Tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`; agent login = service principal appId `0e657a70-d236-4319-8c0e-226d50aa2654`, Azure folder `<project>/4_Credentials/.azure-oxpd2-sp` (X324 STATUS, 2026-12-07, RELAYED). **PREDICTED: NOT ALLOWED**: on 2026-12-07 the same login was refused a Graph read (`ERROR: Insufficient privileges to complete the operation.`, X324 Step 3) and no record gives it a Graph permission.
- Microsoft Learn (RELAYED; URLs in the drafter report B2952): writing the policy or softwareOath needs `Policy.ReadWrite.AuthenticationMethod`; campaign `excludeTargets` accept `targetType` `user`; a Microsoft-managed campaign targets passkeys when users are enabled for them.

## WHY THIS RE-RUN (Tuesday s526; marks as above)
- X414 (kit B2952A) ended `READY B2952A-X414: NOT ALLOWED (no Graph role; policy read refused 403); nothing changed` (its STATUS, MEASURED by Tuesday 09:42). Its lane `<project>/.tools/b2952a-x414` stays untouched (READ ONLY; copy `x414.py` from it as the start of `x422.py` if its sha256 is S4's, then rename labels).
- The product owner then ruled card `datasec-oxpd-test2-signin-clicks-1210` = b, verbatim "Give our OXPd login the right" (09:44:02, live board), and at 11:17:54 sent the test user's Object ID `0c7ecc42-7bda-4392-bac2-27f9ce1de6da` with a screenshot (RELAYED, read by Tuesday) showing app `oxpd2-claude-deploy` with Microsoft Graph `Policy.ReadWrite.AuthenticationMethod`, type Application. **Admin consent status: UNMEASURED** (column hidden in his screenshot): Step 1's `claims` measures it.
- **USER ID:** the agent login has no user-read permission (X414: `get user` 403). So `<user id>` in P1 and P2 = `0c7ecc42-7bda-4392-bac2-27f9ce1de6da` (RELAYED from the product owner). Step 1 still runs `get user`; a 403 there is recorded and is NOT a stop; a 200 whose `id` differs from that value IS a stop.
- **Decision rule unchanged:** ALLOWED needs `roles` to hold `Policy.ReadWrite.AuthenticationMethod` AND `get policy` rc 0. A `roles` still empty = consent not granted: NOT ALLOWED, hard stop, last line `READY B2965A-X422: NOT ALLOWED (consent not granted?); nothing changed`.

## PLACES
`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<lane>` = `<project>/.tools/b2965a-x422` (new); `<gate>` = `<project>/.tools/b2730a-x314/gate` (READ ONLY); `<x324>` = `<project>/.tools/b2747a-x324/x324.py` (READ ONLY). STATUS `<briefs>/2026-12-10_B2965A_X422_STATUS.md`. Launch name `Datasec/OXPd2-X422`. Never `cd`; absolute single-quoted paths; stderr never to /dev/null. `<G>` = `https://graph.microsoft.com/v1.0/`; `<AM>` = `policies/authenticationMethodsPolicy`; `<UPN>` = `oxpd.test2@kamildatasecrd.onmicrosoft.com`.

## REFUSE AT ONCE (Step 0)
A Stamp slot unfilled, or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; `<lane>` exists; a sha256 of `<gate>/dep2339.py` or `<x324>` not S4's; an `az` process (`pgrep -fl ' az '`); a pane S3 does not allow; a pane named `Datasec/OXPd2-X420` or `Datasec/OXPd2-X421` is live (same Azure login folder, or his retest window).

## THE TOOL (`<lane>/x422.py`, you write it, under 170 lines)
COPIED from `<x324>`: the dep2339 pin and load, `call` (logs `<lane>/logs/<label>.*`), `acct`, `login`, `logout`, the owner-folder and agent-folder refusals. CHANGED: an AUTHZ refusal of a GET exits 9 as a RESULT (Step 1 goes on).
- `claims`: `az account get-access-token --resource-type ms-graph --output json` run in-process and NEVER through `call` (stdout never saved or printed); decode the payload only; print and save to `<lane>/claims.json` ONLY `tid`, `appid`, `oid`, `idtyp`, `roles` (sorted), `wids` (sorted); drop the token. Prints `RIGHT: ALLOWED` only if `roles` holds `Policy.ReadWrite.AuthenticationMethod`, else `RIGHT: NOT ALLOWED`; and `ROLE-IDS: <matched names>` against: Authentication Policy Administrator `0526716b-113d-4c15-b2c8-68e3c22b9f80`, Global Administrator `62e90394-69f5-4237-9190-012177145e10`, Privileged Authentication Administrator `7be44c8a-adaf-4e2a-84d6-ab2649e08a13` (Learn permissions-reference, RELAYED).
- `get <label> <key>`: `az rest --method get --url <G><path>`, closed keys (`<C>` = `<AM>/authenticationMethodConfigurations`): `policy` = `<AM>`; `oath` = `<C>/softwareOath`; `fido2` = `<C>/fido2`; `msauth` = `<C>/microsoftAuthenticator`; `user` = `users/<UPN>?$select=id,userType,accountEnabled`; `sp-roles` = `servicePrincipals/<oid>/appRoleAssignments`; `sp-member` = `servicePrincipals/<oid>/memberOf?$select=id,displayName,roleTemplateId` (`<oid>` from claims.json). Saved under `<lane>/before/` or `<lane>/after/`.
- `patch-campaign` and `patch-oath` (Step 2 only; each ONCE per lane, an `ATTEMPT-<name>` file written before the send): `az rest --method patch --url <G><path> --headers Content-Type=application/json --body @<lane>/body/<name>.json`. Any other method, URL or key: refused, exit 3.
- `--selftest` (fake az): a synthetic token with the role prints ALLOWED, one without NOT ALLOWED (control); the token in no temp-lane file; each refusal fires; last line `SELFTEST: <n> of <n> PASS`.

## THE WORK
0. STATUS first line `PROGRESS B2965A-X422: PENDING` (temp file then `os.replace`, every update); REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` with `date` in that command.
1. **READ-ONLY rights check.** Make `<lane>/logs` (mode 700); write the tool; `--selftest` PASS. Then `login`; `acct a1`; `claims`; `get` policy, oath, fido2, msauth, user, sp-roles, sp-member (an `acct` before each). Into STATUS EVERY value: each call's rc and bytes; the claims; `policyMigrationState` and the whole `registrationEnforcement`; for oath, fido2, msauth: state, includeTargets, excludeTargets (+ fido2 `isSelfServiceRegistrationAllowed`, msauth `isSoftwareOathEnabled` if present); the user's id, userType, accountEnabled. A refusal is recorded verbatim as the value.
   **Decision:** ALLOWED = `RIGHT: ALLOWED` AND `get policy` rc 0. Otherwise NOT ALLOWED.
   **HARD STOP if NOT ALLOWED:** `logout`; append section CLICKS (copy the block below, with any before-value you read); last line `READY B2965A-X422: NOT ALLOWED (<why in 8 words>); nothing changed`. No Step 2, no retry, no other identity.
2. **Only if ALLOWED: the change, one PATCH per setting.** Before each: GET it again (`before/`), keep the bytes; after each: GET (`after/`) and diff (`lastModifiedDateTime` ignored).
   - **P1 campaign:** if `registrationEnforcement.authenticationMethodsRegistrationCampaign.state` is `disabled`, or `excludeTargets` already holds the user's id: no PATCH, record why. Else body = `{"registrationEnforcement":{"authenticationMethodsRegistrationCampaign": <before object, "@odata" keys removed, excludeTargets + {"id":"<user id>","targetType":"user"}>}}`. Read-back: the ONLY difference is that one exclude entry.
   - **P2 third-party apps:** if `oath.state` is `enabled` and `includeTargets` holds `all_users` or the user's id: no PATCH (Learn says it is on by default; PREDICTED: no PATCH). Else body = `{"@odata.type":"#microsoft.graph.softwareOathAuthenticationMethodConfiguration","state":"enabled","includeTargets": <before includeTargets if state was enabled, else []> + {"targetType":"user","id":"<user id>","isRegistrationRequired":false}}`. Read-back: only state (if it was disabled) and that one target differ.
   - Then fido2 and msauth GET again, equal to before, else STOP. `logout`.
   - **WAY BACK (Tuesday's to run, never the seat's):** P1: PATCH `<AM>` with the saved before campaign object, same wrapper; P2: PATCH softwareOath with the saved before `state` and `includeTargets`. Write both bodies to `<lane>/undo/`; print their paths.
   - Last line `READY B2965A-X422: ALLOWED; campaign <patched|unchanged>; third-party apps <patched|unchanged>; read back yes`.

## CLICKS (copy into STATUS on NOT ALLOWED; one step each)
1. Sign in at https://entra.microsoft.com with the datasec-rd admin account.
2. Entra ID > Authentication methods > Registration campaign > Edit.
3. Leave State as it is. Exclude > Add users and groups > oxpd.test2 > Select > Save.
4. Entra ID > Authentication methods > Third-party software OATH tokens (some portals: Policies > Third-party software OATH tokens). If Enable is on and the target is All users: change nothing. If off: Enable on, Include target: the test user only (if only groups are offered: stop and tell Tuesday) > Save.
5. Do NOT open or change Passkey (FIDO2) or Microsoft Authenticator.
6. Tell Tuesday "done"; changes can take up to 20 minutes to apply.

## STOP CONDITIONS
A PATCH not answering 200/204 (no variant body is ever tried); any other read-back difference; fido2 or msauth changed; the agent login fails; anything needing the owner folder.

## HOLDS
Never disable or edit passkey (FIDO2) or Microsoft Authenticator; no user but oxpd.test2 targeted; never remove an existing target; no role assignment, consent or permission grant; no secret or token printed, saved or on argv (the SP secret only via dep2339's prompt); no write to the user's methods; never the owner folder `.azure`; no message to any human; never delete (quarantine); no history.md entry, even at wrap: STATUS only. PRIOR-WORK CHECK in STATUS: X324 (12-07, refused), T01 (12-09, passkey-only page). STATUS by temp file then `os.replace`.

## LAST LINE
`READY B2965A-X422: ...` (as above) | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <reason>` | at about 75% context `HANDOVER B2965A-X422: next <step> | done <steps>`.

## Questions with defaults
Q1 which identity: (a) the OXPd agent login only; never the owner's stored sign-in. Q2 an admin role id but no permission in `roles`: (a) NOT ALLOWED (a role alone for app-only calls is UNMEASURED); no write tried. Q3 GETs other than policy refused: (a) record, go on. Q4 P1 answers 400: (a) STOP, nothing retried.

## LAUNCH (Tuesday)
`WED_USAGE_STOP=100 bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/cockpit/cockpit.sh add Datasec/OXPd2-X422 "BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2965A_SEAT-X422_oxpd-test2-signin-methods-rerun.md'"`

## Stamp
- (S1) STAMP: Tuesday s526, 11:19:06 AEDT 2026-12-10. Kit cut by Tuesday from the stamped X414 kit (B2952A) and read whole with the Read tool. Who decided: card datasec-oxpd-test2-passkey-only-1209 = a (12-09 20:03:53) and card datasec-oxpd-test2-signin-clicks-1210 = b (live board 09:44:02, his words in WHY THIS RE-RUN). **CORRECTION (wins over the frozen text):** WHY line 3's 'PREDICTED: NOT ALLOWED ... no record gives it a Graph permission' is STALE: the product owner's 11:17 screenshot shows the Application permission added; the prediction is now UNKNOWN (consent unmeasured) and Step 1 decides. Refuse conditions read against the state at 11:19:06: `<lane>` absent; no `az` process (pgrep rc 1); no X420/X421 pane (X420 READY 10:13:46, pane closed).
- (S2) Q-ANSWERS (Q1 to Q4): Q1 (a); Q2 (a); Q3 (a); Q4 (a). Tuesday's approval of the drafter defaults (not the product owner's).
- (S3) PANES (tmux list-panes -a -F '#{pane_id} #{@cockpit_name}', 11:19:06): `%0 tuesday`, `%1519`, `%1520` (no cockpit name). Allowed: those, this seat's own pane, and any `Datasec/OXPd2-*` pane other than X420/X421 PROVIDED no `az` process runs. Any other named pane: refuse.
- (S4) TOOLS-SHA (shasum -a 256, 11:19:06): dep2339.py d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40 ; x324.py 3fd505bd5bd5f286ce5eff7452ce2b74a69e0c15227b5b99d5f1555a07d41e5b ; x414.py (X414's lane, READ ONLY, copy as the start of x422.py) beecba738e14d4f7e8764c75c4a8e44f87370b2d5b9945c444a6a3c781921ad0. The x422.py selftest must PASS before any login (its own count; X414's was 51 of 51).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json opus row, checked 2026-12-10 09:33:56), BRIEF_SEAT_LEVEL=opus (identity and tenant-policy write; Kam's 11-21 Opus rule).
- (S6) HARD-STOP: 13:00 AEDT 2026-12-10 (before the default 2pm retest window): at 13:00 whatever the step, `logout`, last line `BLOCKED: hard stop 13:00 at Step <n>`. No PATCH starts after 12:45.

READ-WHOLE-BY-TUESDAY: DONE
