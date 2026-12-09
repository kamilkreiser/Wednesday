STARTABLE: YES (after the Stamp; stamp_check.py on the kit: 20 claims, 20 measured, rc 0, at 05:4x AEDT 2026-12-10)

# DRAFTER REPORT B2952: kit B2952A, seat X414 (lab test user's sign-in methods)

## BLUF
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2952A_SEAT-X414_oxpd-test2-signin-methods.md` (10159 B, 9.9 KiB) and its `.measured` sidecar (20 of 20 lines filled, rc 0).
- Step 1 is read-only under the OXPd AGENT login (service principal appId 0e657a70-..., folder `.azure-oxpd2-sp`). The right is decided by the token's `roles` claim, read in-process: the token itself is never saved. Step 2 makes at most two PATCHes, and only if the login is ALLOWED: P1 excludes the user from the registration campaign; P2 turns on third-party software OATH for this user, and only if it is not already on for all users.
- PREDICTED: NOT ALLOWED. The same agent login was refused a Graph read on 2026-12-07 (X324: `ERROR: Insufficient privileges to complete the operation.`), and no record gives it a Graph permission. So the likely result is a hard stop, nothing changed, and the CLICKS below go on Kam's card.
- PREDICTED: only P1 is needed. Learn says third-party software OATH tokens "are enabled for sign in by default". The passkey-only page matches a Microsoft-managed (or enabled) campaign that targets passkeys. Both are UNMEASURED for this tenant until Step 1 reads them.

## Grants (asked by the commission; read in EXPIRING-GRANTS.md)
- Line 16, "OXPd EMULATED CLIENT ENVIRONMENT": covers creating Azure resources and test licences in the mock client setup, by the OXPd project's OWN identity. It is about resources. It does NOT plainly cover a TENANT-level policy change. My reading: the 2026-12-09 20:03 ruling on card `datasec-oxpd-test2-passkey-only-1209` (= a) is the authority for this change, and it is bounded: the test user only, and only if the identity may.
- Line 25, "OXPd agents may create services and VMs in `oxpd2-dev-rg`": this one is scoped to the resource group, with Contributor on that group only. It does NOT cover any Entra or tenant policy. It refuses role assignments by name ("role assignments (Owner stays Kam's)").
- Line 18 (the 11-27 Owner-level steps under his datasec-rd sign-in): this lists Relay registration, `oxpd2-ca-rg`, the named role assignments and the vaults "and only those". It does not cover the authentication methods policy. That is why the kit's Q1 default never uses his stored sign-in.

## FOUND (MEASURED by the drafter, 05:33-05:40)
- Card `datasec-oxpd-test2-passkey-only-1209`, read by `decision_queue.sh show` into scratch: choice a, ruled_ts 2026-12-09T20:03:53. Option a detail and BLUF were quoted verbatim into the kit. The card's default: "re-run Thu 10 Dec 19:00".
- T01's STATUS (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s513/t01/STATUS-T01.md`) line 50 is the passkey-only STOP at 20:00:26. Its earlier runs: prompt 88 was denied or timed out (19:05), prompt 69 hit "keep your account secure" (19:49), and prompt 52 reached the wizard (19:58). No T01 STATUS exists in `<OXPd_2>/1_Project_Definition/Briefs/`: the `ls | grep -i -E 'B2914A|T01'` printed nothing. Control: the same ls listed the X411/X412 files.
- X324 STATUS (`<briefs>/2026-12-07_B2747A_X324_STATUS.md`) shows the agent login worked (`IDENTITY: PASS`, tenant ec01829b, servicePrincipal appId 0e657a70-d236-4319-8c0e-226d50aa2654), and that `az ad app show` was refused with "Insufficient privileges".
- sha256 of `dep2339.py` is d6b09c23fa1f... and of `x324.py` is 3fd505bd5bd5..., both equal to X324's records. x324.py has `guard` at :17, `call` :32, `acct` :46, `login` :50 and `logout` :71. dep2339.py has `CFG` at :78 (agent `.azure-oxpd2-sp`, owner `.azure`), `TENANT` :86, `identity_ok` :560 and `run_with_tty_secret` :576.
- `<project>/.tools/b2952a-x414` is absent, and there are 0 X414 files in either briefs folder.
- Seat X413 (kit B2951A, the product owner's passkey test window this morning) is drafted for the same user's sign-in. The kit's REFUSE item makes X414 wait until X413's STATUS is terminal, so the policy does not move during his test.

## Microsoft Learn pages opened (RELAYED; fetched 05:3x)
- https://learn.microsoft.com/en-us/graph/api/authenticationmethodspolicy-get?view=graph-rest-1.0 : `GET /policies/authenticationMethodsPolicy`. App permission is Policy.Read.AuthenticationMethod (least privileged). The example shows `registrationEnforcement.authenticationMethodsRegistrationCampaign` and a SoftwareOath configuration.
- https://learn.microsoft.com/en-us/graph/api/authenticationmethodspolicy-update?view=graph-rest-1.0 : `PATCH /policies/authenticationMethodsPolicy`. Needs Policy.ReadWrite.AuthenticationMethod (delegated also needs at least Authentication Policy Administrator). The body is "only the values for properties to update" (registrationEnforcement). It answers 200.
- https://learn.microsoft.com/en-us/graph/api/resources/authenticationmethodsregistrationcampaign?view=graph-rest-1.0 : `state` takes default / enabled / disabled. `excludeTargets` are "Users and groups ... excluded from being prompted". The campaign is "Only available for passkey (FIDO2) and Microsoft Authenticator".
- https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-registration-campaign : `excludeTargets.targetType` takes user or group. In the Microsoft managed state "Microsoft targets passkey (FIDO2) when included users are enabled for passkeys". The admin centre path is Entra ID > Authentication methods > Registration campaign > Edit.
- https://learn.microsoft.com/en-us/graph/api/softwareoathauthenticationmethodconfiguration-update?view=graph-rest-1.0 : `PATCH .../authenticationMethodConfigurations/softwareOath`. `@odata.type` is required in the body. It answers 204.
- https://learn.microsoft.com/en-us/graph/api/resources/authenticationmethodtarget?view=graph-rest-1.0 : `targetType` takes user or group.
- https://learn.microsoft.com/en-us/graph/api/resources/fido2authenticationmethodconfiguration?view=graph-rest-1.0 and https://learn.microsoft.com/en-us/graph/api/resources/microsoftauthenticatorauthenticationmethodconfiguration?view=graph-rest-1.0 : these give the properties the kit reads. The kit only reads them and compares before with after; it never writes them.
- https://learn.microsoft.com/en-us/entra/identity/authentication/how-to-mfa-manage-oath-tokens : "Third-party software OATH tokens are enabled for sign in by default". The admin centre path is Entra ID > Authentication methods > Third-party software OATH tokens.
- https://learn.microsoft.com/en-us/entra/fundamentals/security-defaults : under security defaults, "Users can also use any non-Microsoft application using OATH TOTP to generate codes".
- https://learn.microsoft.com/en-us/entra/identity/role-based-access-control/permissions-reference : role template ids for Authentication Policy Administrator 0526716b-..., Global Administrator 62e90394-... and Privileged Authentication Administrator 7be44c8a-....

## D-decisions
- D1: "Our OXPd identity" is read as the OXPd AGENT login, the project's own identity. That fits grant line 16 and the X324 precedent. The owner's stored sign-in is never used (Q1).
- D2: The right is decided by the token's `roles` claim plus a policy GET that answers 200, not by a trial write. No PATCH is sent to "test" the right.
- D3: P1 sends the whole campaign object read back, plus one exclude target. Learn's PATCH example sends the whole campaign object, so a partial body might reset fields. This is UNMEASURED: a 400 means STOP, with no variant body tried.
- D4: P2 runs only when needed, and then targets the user, never `all_users`. If the setting was disabled, includeTargets becomes just the user.
- D5: Fido2 and Microsoft Authenticator are read before and after. Any change between the two is a STOP. This is the control for the "never disable passkey" hold.
- D6: On NOT ALLOWED, the seat ends READY (not STOPPED: NEEDS TUESDAY) and nothing is changed. The hard stop is that Step 2 does not run.

## Q for Tuesday (defaults in the kit)
- Q1 identity: (a) the agent login only. (b) Also the owner's stored sign-in: this needs a Stamp line quoting authority for a tenant policy write under his account. None found.
- Q2 a role id without the permission: (a) NOT ALLOWED.
- Q3 the other GETs refused: (a) record them and go on.
- Q4 a 400 on P1: (a) STOP.

## UNMEASURED
- Every live value in the lab tenant (campaign state and targets, softwareOath state, policyMigrationState, the user's object id).
- Whether `az account get-access-token --resource-type ms-graph` runs as written on this machine's az. The drafter ran no az. Fallback: `--resource https://graph.microsoft.com`, which is a STOP question if needed.
- Whether a user `includeTarget` is accepted on softwareOath (the resource page allows `user`).
- Propagation time. Learn's "up to a 20-minute delay" is stated for OATH policy changes.
- The tool x414.py is not written or run by the drafter. Its first selftest is the seat's.

## Outside the fences (disclosure)
- I ran `decision_queue.sh show datasec-oxpd-test2-passkey-only-1209` once, into my scratchpad, and read it through the id. I made WebFetch reads of learn.microsoft.com only. I made no az, Graph, gh or other HTTP call, and opened no file under 4_Credentials or 3_Access_Keys. I wrote only these three files (kit, sidecar, report); `.measured` drafts went to my scratchpad.

## CLICK PATH FOR KAM (fallback card text, Entra admin centre; one step per block)

Step 1. Open https://entra.microsoft.com and sign in with your datasec-rd admin account (the lab tenant).

Step 2. Go to Entra ID > Authentication methods > Registration campaign, and press Edit.

Step 3. Leave State as it is. Under Exclude, press Add users and groups, pick oxpd.test2, press Select, then Save.

Step 4. Go to Entra ID > Authentication methods > Third-party software OATH tokens (on some screens: Policies > Third-party software OATH tokens).

Step 5. If Enable is already on for All users, change nothing here. If it is off, switch Enable on and include only the test user oxpd.test2, then Save. If the screen offers only groups, stop and tell Tuesday.

Step 6. Do not open or change Passkey (FIDO2) or Microsoft Authenticator: your passkey test on this user stays as it is.

Step 7. Tell Tuesday "done". Microsoft can take up to about 20 minutes to apply it, and the agent re-run is set for 19:00 tonight.

DRAFTER B2952: DONE
