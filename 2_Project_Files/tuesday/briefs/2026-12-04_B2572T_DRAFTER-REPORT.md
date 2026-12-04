STARTABLE: YES for the tool. az2572.py is built: selftest 81 of 81, mutants 28 of 28 killed, five dryruns PASS against its fake az, NEVER RUN ON AZURE, and Stamp S8 can take its sha256. Kit X238 itself stays NOT cleared to go live, per Tuesday's 14:35 word: see TOKEN CUSTODY for which writes to hold.

# B2572T DRAFTER REPORT (tool drafter, read-only, Opus, for Tuesday s377; commission B2572T)

Drafter's first `date`: `Fri  4 Dec 2026 14:33:20 AEDT`. Final runs `<t>/final-clock.txt`. ADDENDUM checked at `15:00:37 AEDT`. `<t>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2572T`.

## BLUF
1. **The tool:** `<t>/seat-tools/az2572.py`, sha256 `0d7f86700c30a3ef2037ee8752de6bd0dae0a2adeb94e8d1e37e39e048a330eb`. Beside it `dep2339.py` by its pin `d6b09c23...`.
   - Closed list: 6 writes (`redirect`, `secret-pipe`, `consent` conditional, `ra-kv-entra`, and Tuesday's `undo-redirect` and `undo-credential`), 24 entries refused by name, every argv form-checked.
   - The form check is a closed option set per command, each option at most once, pinned values, and pinned `--query` strings that never ask `hint`.
   - Last lines: `SELFTEST: 81 of 81 PASS`; `LIST: 40 entries, 6 write entries (...), 24 refused entries, 0 entries off their form`; `MUTANTS: 28 of 28 KILLED`.
2. **The pipe is one process.**
   - Owner and agent identities are checked first. (a) the owner `credential reset --append` runs, its answer held in memory; the agent identity is checked AGAIN; then (b) the agent `keyvault secret set --file /dev/stdin`.
   - It ends with an in-process VALUE MATCH and a LEAK-CHECK of every file of the lane.
   - Any failure after (a) is `SECRET-PIPE: HALF` (exit 10). The tool reads the new key id at once (`HALF-KEYID:`) and writes it into UNDO.md.
   - Dryrun `half` proves HALF on: the vault write refused, the agent identity flipping between (a) and (b), a garbled answer, and an answer for another appId. It also proves the value never on argv (exit 4).
3. **A correction to kit X238 (ADDENDUM-1 written):** `roles-kv` lists at the SECRET's scope, not the vault's. The installed CLI's `role assignment list --scope` keeps only rows whose scope equals the one given (`role/custom.py:680-702`, azure-cli 2.92.0, read from source), so a vault-scope list can never show change 4's row.
   - The ADDENDUM also fixes: Step 2 (paths, sha, `beside.txt`), the logout verbs, the ALREADY path, the graph-scopes query, the order the tool enforces, and the exit codes.
4. **The empty-list redirect UNDO is refused by the tool.** `--web-redirect-uris` is `nargs='+'` (`role/_params.py:69`), so the empty-list form is UNMEASURED. The UNDO for an empty before-list stays the Entra admin centre, as the kit says. The registration is RELAYED as holding 0 redirects, so this is the expected case.

## TOKEN CUSTODY (Tuesday's 14:35 relay of the product owner's word: "as little interference by us as possible ... we will not store or be able to intercept the tokens")
The sign-in on main is a **confidential client** (authorization code with PKCE; the server redeems the code with ITS client secret, `EntraSignIn.cs:7`, `SecretClientCredential.cs:13`, RELAYED from kit X238). Per write of this tool:
| Write | Lets our server receive user tokens? | Why |
|---|---|---|
| `secret-pipe` (the client secret into the vault) | **YES: this is THE enabling write** | With the secret, the server can redeem a code at Entra's token endpoint and get the user's access token AND (with `offline_access`, consented) a refresh token, which our server then holds. Without it the server cannot redeem anything. |
| `ra-kv-entra` (the VM reads that one secret) | YES, as the delivery of the above | It lets the VM stage the secret at boot. On its own it moves no token, and without `secret-pipe` there is nothing to read. The tool already refuses it without SECRET PASS. |
| `redirect` (the callback address) | **No tokens by itself** | Entra may then send an authorization CODE to our callback. A Web-platform code cannot be redeemed without the client credential (general knowledge, UNMEASURED here), so the code alone is not a usable token. |
| `consent` (conditional; PREDICTED no write: 13 of 13 in place since 2026-11-27) | No: it sets scope, not custody | It decides what a token may DO: Mail.ReadWrite, Files.ReadWrite.All, Sites.ReadWrite.All, offline_access. It is already granted tenant-wide, so whatever token our server ever holds carries all 13. |

**Hold point:** hold `secret-pipe`, and `ra-kv-entra` follows by the tool's order. The seat can still run Steps 0-6 (the redirect) and the read-only consent check, then end `BLOCKED: secret-pipe held at the Stamp` (ADDENDUM-1, "A HOLD POINT"). To hold the redirect too, stop after Step 5 (reads only). For B2574: the tool itself never sees a user token; it holds only the app's client secret, in its memory, once. Server-side custody follows from the confidential-client design on main, not from this tool.

## FACTS RE-MEASURED (instrument)
- **OXPd main** `1f21ed82abcc179ed5009cf50c1edea5c938d76f`, 0 open PRs (`gh api -X GET repos/datasecau/OXPd_2/git/ref/heads/main`, `.../pulls?state=open`, 14:35:54, OXPd's `GH_CONFIG_DIR`).
- **README at that sha** (`<t>/measure/README-1f21ed82.md`, sha256 `0849acfe...`): 13 Delegated rows by program, the same 13 names pinned in the tool. Control: `grep -c -i Delegated` reads 14 (13 rows + the lead sentence).
- **Azure CLI 2.92.0** (`az version` under a scratch config dir). `--help` of 12 commands saved in `<t>/measure/help-*.txt`. The `credential reset` help has `--append` ("Append the new credential instead of overwriting"), `--display-name` and `--end-date`.
- **CLI source read** (local files, no call):
  - the reset returns `appId`, `password` (`custom.py:2084-2088`) and `tenant` (`:1138`); no keyId;
  - `--end-date` without a time zone is UTC (`:2036-2038`);
  - `admin-consent` POSTs to `main.iam.ad.ext.azure.com` (`:1284`);
  - `ad app update --web-redirect-uris` writes only `web.redirectUris` (`_msgrpah/_graph_objects.py:22`);
  - az's command log records argv with values replaced and is switched by `logging.enable_log_file` (`core/azlogging.py:121`, `:157`).
- **ids record** `X112 STATUS:33` names the tenant (1) and the subscription (1). Both OXPd config dirs exist (`ls -d` only). The lane `<project>/.tools/b2572-x238` is absent.

## MUTANTS (`<t>/mutants_az2572.py`, exact OLD/NEW each; `<t>/mutants-2.out`)
28 rows, each KILLED:
- **Identity and proof:** no identity check; no agent re-check before (b); no boundary proof.
- **The value:** the value on argv of (b); MATCH always true; the vault answer's value kept; the reset answer kept whole; the reset's appId and value shape unchecked; LEAK-CHECK blind; a failed vault write not treated as HALF.
- **Forms:** reset without `--append`; the hint (any query) allowed; the role scope unpinned; the vault name unpinned; the end date unpinned; options outside the closed set; closed command paths opened; the redirect list unchecked.
- **Writes and order:** a second write; the attempt not recorded before sending; consent unconditional; the role row without consent in place; redirect when ALREADY.
- **Gate and harness:** no azbridge check; X237 allowed beside; a fake of another build accepted.
- **UNDO:** an empty-list undo-redirect allowed; undo-credential with any key id.

Run 1 (`<t>/mutants-1.out`) killed 22 of 28. The six survivors were fixed before run 2: four by new selftest cases and two by removing a doubled guard so each refusal is tested alone. Run 2 ran on the final sha (the control copy's sha256 starts `0d7f8670`).

## D-DECISIONS
- **D1:** the pipe checks BOTH identities before (a) and the agent again before (b). This makes a HALF from an expired agent login unlikely.
- **D2:** the credential is put on the ledger the moment (a) answers rc 0, before (b), so a crash still leaves its UNDO line.
- **D3:** graph-scopes asks Graph's service-principal object id too, so `consentcheck` matches grants by `resourceId`, not by display name.
- **D4:** form is checked before order, and each dryrun form refusal proves it names `FORM:`. The first build let order refusals mask form refusals.
- **D5:** UNDO verbs are a separate `undo` subcommand, never under `run`, each once, and bound to the lane's recorded key id or before-list.

## Q-QUESTIONS FOR TUESDAY (defaults)
- **Q1:** stamp S8 with sha256 `0d7f8670...` and `SELFTEST: 81 of 81 PASS`, and fold ADDENDUM-1 into the stamp. Default: yes.
- **Q2 (TOKEN CUSTODY):** hold `secret-pipe` (and so `ra-kv-entra`) until B2574 reports. Default: hold, with Steps 0-6 and the consent read allowed if you want the redirect made now. Or hold the whole kit (no tenant write at all). The safer default, if any doubt, is the whole kit.
- **Q3:** the end date and display name are pinned in the tool. A different S7 means a rebuild. Default: keep 2027-03-04 and `x238-mock-server-signin`.

## UNMEASURED / NEVER RUN
- Every Azure and Entra line of the tool is NEVER RUN ON AZURE.
- The real answer shapes of `ad app show` with the query, `list-grants`, `ad sp show` with the query, and `admin-consent` (an internal portal endpoint that may refuse).
- The stored `endDateTime`.
- The empty-list redirect UNDO form.
- That a Web-platform code cannot be redeemed without the secret (general knowledge).
- Whether `az --help` makes any network call (believed not).
- The agent login file was not opened. Its use is RELAYED from X231 and X232.

## NEEDS KAM
None for the tool. **Only if B2574 recommends a design change:** whether our server may hold the client secret at all, which is the token-custody choice that `secret-pipe` makes. Needed before Tuesday stamps X238's Step 7, so no earlier than B2574's report.

## OUTSIDE THE FENCES (disclosure)
- **Reads:**
  - the commission, DRAFTER_RULES, B2572's report and kit, `az2552.py` and `dep2339.py` (s372, read whole or by part), `mutants_az2552.py`, the `stamp_check.py` header;
  - OXPd `CLAUDE.md` (grep) and X112 STATUS line 33;
  - the installed azure-cli source files named above.
- **GitHub:** GETs only.
- **az:** 12 `--help` calls and `az version` under `<t>/measure/azcfg-help-only` (no credentials). **One `az version --help` ran first under the DEFAULT `~/.azure`, before I switched to the scratch dir:** local help text, no login, nothing sent to Azure (DERIVED). The first loop of 12 ran with unsplit words in zsh and printed usage errors, rc 2. No az process was left running (`pgrep` read nothing before the first call).
- **Writes:**
  - only under `<t>/**`: the tool, a copy of `dep2339.py`, the mutant runner, outputs, the fake, the dryruns, `tmp/`, and the stampcheck copy with its `.measured`;
  - the ADDENDUM `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2572T_ADDENDUM-1_X238_tool-paths.md` (`stamp_check` rc 0 on its copy in `<t>/stampcheck/`, 16 of 16 measured);
  - this report.
- **Not touched:** the panes, worktrees and locks of X236 and N218. No delete.

DONE B2572T: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s377/d2572T/seat-tools/az2572.py (sha256 0d7f8670...) | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2572T_ADDENDUM-1_X238_tool-paths.md | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2572T_DRAFTER-REPORT.md
