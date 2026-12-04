ADDENDUM-1 to kit B2572 | SEAT-X238 (`2026-12-04_B2572_SEAT-X238_oxpd2-entra-wiring.md`, sha256 `a6ca0f1ddd6c49639e9cfe2a1cdfccfa8f9144d6ab39f5bc9e387efc14ac090e` at drafting). Drafted 2026-12-04 by tool drafter B2572T (read-only, Opus) for Tuesday s377. **This ADDENDUM wins where it and the kit differ.** Marks as in the kit; scratch `<t>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2572T`. **The drafter ran NO az command that reaches Azure, no Graph call, no tenant call, no azbridge, no device call, and wrote nothing in the project folder.** Every line of the tool is NEVER RUN ON AZURE (it has run only against its own fake az).

# THE TOOL (replaces the kit's "THE TOOL (NOT BUILT; Q4)" heading; its entry list stands but for the changes below)

- **Path:** `<t>/seat-tools/az2572.py`, sha256 `0d7f86700c30a3ef2037ee8752de6bd0dae0a2adeb94e8d1e37e39e048a330eb` (MEASURED `shasum -a 256`), 1869 lines. Beside it `<t>/seat-tools/dep2339.py`, sha256 `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40` (the kit's pin; the tool loads it by that pin and exits 4 on any other bytes).
- **Selftest** (MEASURED, `<t>/selftest-final.out`): last line `SELFTEST: 81 of 81 PASS`. **`list`** (MEASURED, `<t>/list.out`): last line `LIST: 40 entries, 6 write entries (redirect, secret-pipe, consent, ra-kv-entra, undo-redirect, undo-credential), 24 refused entries, 0 entries off their form`. **Mutants** (MEASURED, `<t>/mutants-2.out`): `MUTANTS: 28 of 28 KILLED`, the unmutated control `SELFTEST: 81 of 81 PASS`.
- `T` below = `python3 -I -B '<lane>/gate/az2572.py'`.

# STEP 2 (replaces the kit's Step 2)

2. **THE TOOLS.** `mkdir -p '<lane>/gate'`. `cp -n` ONE file per call into `<lane>/gate/`: `<t>/seat-tools/az2572.py`, then `<t>/seat-tools/dep2339.py`. `shasum -a 256` each; each must equal Stamp S8 (at drafting the two sha256 above). Write `<lane>/beside.txt`: the names of the OXPd2 panes Stamp S2 lists as live (for example `Datasec/OXPd2-X236`), one per line, and nothing else; if S2 lists none, an empty file. The tool's gate refuses (exit 7) any OXPd2 pane that is live and not in that file, and refuses `Datasec/OXPd2-X237`, `-X233`, `-X232` and `-X231` whether they are listed or not. Then `T --selftest` (its temp folder under `$TMPDIR`; last line `SELFTEST: 81 of 81 PASS`, else STOP) and `T list` (last line as above) into STATUS.

# CHANGES TO STEPS 3 TO 10 (verbs and judges the built tool takes)

- **Step 3:** `T ids '<lane>'`, `T gate '<lane>'` (`GATE: OPEN ...`), `T login '<lane>'`, `T run agent '<lane>' acct account-show` (`IDENTITY: PASS`), `T run agent '<lane>' outside outside` (`BOUNDARY: REFUSED AS REQUIRED (AuthorizationFailed)`). The gate also refuses a running azbridge process (the kit's REFUSE line, now in the tool).
- **Step 5, `roles-1`:** the tool lists role rows at the **secret's** scope `.../vaults/oxpd2-mock-kv/secrets/entra-client-secret`, NOT the vault's (the kit's THE TOOL said `--scope <vault id>`). Why (MEASURED by reading the installed CLI's own source, azure-cli 2.92.0, `command_modules/role/custom.py` lines 680-702): `role assignment list --scope X` sends `atScope()` (which "excludes role assignments at subscopes") and then keeps only rows whose scope equals X. A list at the vault scope can never show the row change 4 makes.
- **Step 5, `gs-1`:** the query is `{id:id,appId:appId,scopes:oauth2PermissionScopes[].{id:id,value:value}}` (the kit named the scopes only). The id is Graph's service-principal object id, which `consentcheck` matches against a grant's `resourceId`. **`grant-1`** carries `--show-resource-name true`. The `app-show` query is the kit's field list, and it never asks the `hint` field (the exact string is in `<t>/plan.out`).
- **Step 5, `precheck`:** `T precheck '<lane>' app-1 grant-1 gs-1 roles-1 kv-1`. `PRECHECK: PASS` also needs the vault to answer at least one name (control) and graph-scopes to be Microsoft Graph. **If the address is already in the web list, PRECHECK still PASSes and names it `ALREADY there: no write`.** A credential named `x238-mock-server-signin`, the vault name `entra-client-secret` or ANY role row at the secret's scope found before: `PRECHECK: FAIL` and STOP. Only the redirect has an ALREADY path, so the READY line's `role <PASS|ALREADY>` can only read `PASS`.
- **Step 6 when the address was there (ALREADY):** no `redirect` (the tool refuses it, exit 3). Run `T redirectcheck '<lane>' app-1 app-1`, which prints `REDIRECT: ALREADY (the address was there before; no write)`. Step 7's judge then takes `app-1` as its before: `T secretcheck '<lane>' app-1 app-3 kv-1 kv-2 sp`.
- **Step 7, the pipe:** `T run pipe '<lane>' sp secret-pipe` sends FIVE az commands in one process (`<t>/plan.out`): the owner identity, the agent identity, (a) the owner credential reset, the agent identity AGAIN, and (b) the agent vault set with the value on standard input. Its lines on success: `VALUE: MATCH (length equal, sha256 equal; ...)`, `LEAK-CHECK secret-pipe: the value appears 0 times in <n> files (control: the name entra-client-secret appears <m> times)`, `SECRET-PIPE: DONE ...`. Other outcomes:
  - (a) fails: `SECRET-PIPE: FAILED AT (a) rc <n>`, exit 1.
  - (a) made a credential and (b) did not store it: `SECRET-PIPE: HALF (...)`, then `HALF-KEYID: <key id>` (the tool reads it at once under the owner sign-in), exit 10. HALF also covers: the agent identity failing between (a) and (b), an answer that is not JSON, an answer for another appId, and the value found on argv or in the environment (exit 4).
  - Every HALF, FAILED and MISMATCH is a STOP: Step 10 first, then `STOPPED: NEEDS TUESDAY`.
  - The tool sets `AZURE_LOGGING_ENABLE_LOG_FILE=false` for the pipe's two az calls (DERIVED from the CLI's `azlogging.py` `enable_log_file`; it turns off az's own command log, which records argv with each value replaced; NEVER RUN on the real CLI).
- **Order the tool enforces (each a refusal, exit 3, nothing sent):**
  - `redirect` needs PRECHECK PASS.
  - `secret-pipe` needs REDIRECT PASS or ALREADY.
  - `consent` needs SECRET PASS and a `consentcheck` that printed MISSING with every missing name in the required list.
  - `ra-kv-entra` needs SECRET PASS and CONSENT IN PLACE (before, or after the conditional write). So Step 8's `consentcheck` runs BEFORE Step 9, as the kit orders.
  - Each write is recorded as an ATTEMPT before it is sent; a second attempt is refused even after a failure.
- **Step 10:** `T run agent '<lane>' logout logout`, then `T run agent '<lane>' acct-after acct-after` (`LOGGED-OUT: PASS`). There is no bare `T logout` verb. Then `T result '<lane>'` (`RESULT: redirect ... | secret <8>... to 2027-03-04 MATCH leak 0 | consent ... | role PASS | <n> tenant writes ...`).
- **Pinned in the tool, not by the Stamp:** the end date `2027-03-04` and the display name `x238-mock-server-signin` (Q5, Q6 defaults). A Stamp S7 that answers differently needs a rebuilt tool: `STOPPED: NEEDS TUESDAY`.
- **UNDO verbs (Tuesday's; the seat NEVER runs them):**
  - `T undo '<lane>' <label> undo-credential` deletes the key id the lane recorded (secretcheck, or the HALF read), and no other.
  - `T undo '<lane>' <label> undo-redirect` restores precheck's web list. It is **refused when that list was EMPTY**: the CLI's `--web-redirect-uris` takes one value at least (`nargs='+'`, `role/_params.py:69`, MEASURED by reading the source), so the empty-list form is UNMEASURED. The UNDO for an empty before-list stays the Entra admin centre (Authentication, remove the address), as the kit says.
- **Exit codes:**
  - 0: done.
  - 1: a judge FAIL, a MISMATCH, or (a) failed.
  - 2: usage.
  - 3: refused (entry, mode, label, form, order or a second write).
  - 4: a bad file or pin, or the value on argv.
  - 5: identity or boundary proof.
  - 7: the gate is shut.
  - 8: the probe was not refused.
  - 9: a token-shaped string, or the value in an answer or a lane file.
  - 10: HALF.

# A HOLD POINT (Tuesday's call at the Stamp; the product owner's 2026-12-04 word on token custody)

If Stamp S3 says the client secret is HELD, the seat runs Steps 0 to 6 and Step 8's read-only `consentcheck`. It sends no `secret-pipe` and no `ra-kv-entra` (the tool refuses `ra-kv-entra` without SECRET PASS in any case). It runs Step 10 and ends `BLOCKED: secret-pipe held at the Stamp`.

# NOT RUN (by this drafter)

No az call that reaches Azure: only `az <cmd> --help` and `az version`, under a scratch config dir in `<t>/measure/`. Every Azure and Entra line of the tool is NEVER RUN ON AZURE. UNMEASURED:
- the real answer shapes of `ad app show` with the query, `list-grants`, `ad sp show` with the query, and `admin-consent`;
- that the credential reset's answer holds exactly `appId`, `password` and `tenant` (DERIVED from `role/custom.py` lines 2084-2088 and 1138);
- the `endDateTime` the service stores for `--end-date 2027-03-04` (DERIVED: no time zone is read as UTC midnight, lines 2036-2038);
- whether `admin-consent` (it posts to `main.iam.ad.ext.azure.com`, lines 1276-1286) works in this tenant;
- the empty-list redirect UNDO form.

READ-WHOLE-BY-TUESDAY: ____
