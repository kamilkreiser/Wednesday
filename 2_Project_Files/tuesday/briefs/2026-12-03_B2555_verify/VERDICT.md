# VERDICT B2555: G1 read of OXPd seat X231 (kit B2552TA, Q4)

Reviewer: independent read-only G1 (claude-opus-5-5), commissioned by Tuesday s372. First `date`: Thu 3 Dec 2026 19:16:19 AEDT; verify folder made 19:18:30 AEDT (it did not exist before).
Fences kept: no az command of any kind; nothing opened, printed, copied or hashed under any `4_Credentials/` or `3_Access_Keys/`; no secret value printed (all value checks structural or by count); no write except this file; no delete.

Read whole: the commission; the kit `2026-12-03_B2552TA_SEAT-X231_...md` (stamped 19:07); the drafter's report `2026-12-03_B2552T_DRAFTER-REPORT.md`; the seat's STATUS (last line `READY B2552TA-X231: kv oxpd-m577-admin-password MATCH | kv secret-store-key MATCH | R0 sender 1 listener 1 | 4 writes A$0 new`, confirmed). Read in part: the lane copy of `az2552.py` (lines 340-1005, 1208-1226: the entry list, `args_ok`, `secret_value`, `match_answer`, `do_run`, judges, `do_result`) and `dep2339.py` (`spawn`, `env_for`, `mask`, `save`, `read_sp`, `identity_ok`, `run_with_tty_secret`, `proof_on_record`, `CFG`). Every small lane file read whole (attempt-*, beside, gate, ids, ledger, judged/*, BOARD, UNDO, every `.cmd`/`.rc`/`.entry`, every non-empty `.err`).

## Tool pins
- FOUND: lane `gate/az2552.py` sha256 `755454e22c23cf284663da6e981b362beac575e527418213bd7b97e44e64654d` = source `fleet/state/s372/d2552T/seat-tools/az2552.py` = S8. `dep2339.py` `d6b09c23...4c40` and `envsecret.py` `53174619...b9de5` equal in both places and equal THE TOOL/S8.
- HOW: `shasum -a 256` of both folders in one call. TESTED.
- Kit copy `Briefs/2026-12-03_B2552TA_X231_BRIEF.md`: `cmp` with the TUESDAY kit = same; sha256 `d747ad3e...0430` = STATUS Step 0.

## 1. Exactly four writes, once each, nothing else
- FOUND: 26 recorded az command lines (`logs/*.cmd`): 1 `login --service-principal` (agent), 12 pre-call `account show` (`*-id`), and 13 labelled calls: `account show` x3 (acct-1, o-acct-1, acct-after), `keyvault secret list --query [].name` x2 (kv-1, kv-2), `role assignment list --scope <lab-to-site>` x2 (roles-1, roles-2), `group create oxpd2-boundary-probe-x231` x1 (outside, rc 1 AuthorizationFailed), `keyvault secret set ... --file /dev/stdin --encoding utf-8` x2 (kv-admin, kv-storekey, rc 0), `role assignment create` x2 (ra-send, ra-listen, rc 0), `logout` x1. Writes that succeeded: exactly the four kit writes, one call each. No `secret show`, `delete`, `purge`, `vm`, `run-command`, `deploy`, `account set`, `rest`, `--debug`.
- `ledger.json` holds exactly 4 rows (kv-admin, kv-storekey, ra-site-send, ra-site-listen); four `attempt-*.json`, one per write; `judged/result.json` = `4 Azure writes (...)`.
- One version each: `kv-1.out` (before) lists 4 names, neither V-a name; `kv-2.out` lists 6 = 4 + the two new; each set answer's `id` ends in one 32-hex version id. No second set call exists in the logs.
- Every az spawn in the tool goes through `do_run` (pre-call `account show` + the entry, both saved) or `do_login` (saved); `gate_check` spawns only `pgrep` and `tmux`; the judges (`precheck-a`, `kvcheck`, `rolecheck`, `result`) read lane files only (source read). So the 26 `.cmd` files are the complete az record of the tool.
- Timeline (`.rc` mtimes, 19:10:23 to 19:12:11): login, acct-1, outside (refused) and o-acct-1 all before the first write; prea judged before kv-admin; ra-* after kv-2; roles-2 after both ra-*; logout last.
- HOW: `cat` of every `.cmd/.rc/.entry`; per-file `/usr/bin/grep -c -i` for `password`, `--value`, `--secret|client-secret|--password`, ` -p ` with control `az` = 1 in every file (only hit: `password` once in `kv-admin.cmd`, the secret NAME); python json reads. TESTED.
- NOT TESTED: Azure itself (no az allowed): the vault's version list and the scope's live role list were not re-read; I rely on the lane's own answers.

## 2. Secret values or hashes in the lane or STATUS
- FOUND: none.
  - `kv-admin.out` and `kv-storekey.out` key names are `attributes, contentType, id, kid, managed, name, tags`; `"value" in answer` = False for both (the tool's `match_answer` pops it before save).
  - A sweep of all 135 lane files outside `gate/` plus the STATUS: 0 `"value":` keys; 0 64-hex strings other than the four known tool/kit-copy hashes; 0 non-hex 32-character `[A-Za-z0-9_-]` tokens (the store key's shape); 0 `<redacted-secret>` markers (so the tool never had to mask a value). Controls on synthetic strings: each pattern counted 1.
  - Only 32-hex tokens: one per set answer (the version id), as expected.
  - `judged/match-*.json` hold only `{"ok": true, "rc": 0}`: no hash stored. The tool prints a sha256 only for the `azb` source (X232), never for kv-admin/kv-storekey (source line 827-828).
  - `login.out`: 438 bytes, line 1 is exactly `Password: ` (compared in-process, True), then the JSON account list; no echoed secret. `login.err` empty.
  - Tool's own LEAK-CHECK lines (STATUS 55, 64): `the value appears 0 times` with control name count 3, for both secrets.
- The "9 characters" line: see F-1. The kit's Step 5 tells the seat to read the tool's `VALUE: ... <n> characters` line and the tool prints the length by design (`do_run` line 827), so the kit allowed it; the STATUS also restates it in FOR RECORDS (line 141). A length is not the value, but it is a real if small disclosure.
- HOW: python3 -I structural reads (key names, booleans, counts; no value printed). TESTED.
- NOT TESTED: az's own command logs under `4_Credentials/.azure-oxpd2-sp` (fenced off; drafter's UNMEASURED item). The value was never on argv, so argv logging cannot hold it.

## 3. Role rows against the kit
- FOUND (`roles-2.out`, 2 rows, and both `ra-*.out` create answers):
  - Azure Relay Sender, principalId `e961a342-ef0e-4260-834f-38f4bd9880d2`, principalType `ServicePrincipal`, roleDefinitionId `.../26baccc8-eea7-41f1-98f4-1762cc7f685d` (the built-in Relay Sender id), scope `/subscriptions/a6b8fe11-d1b5-4293-8727-b34aba08a705/resourceGroups/oxpd2-dev-rg/providers/Microsoft.Relay/namespaces/oxpd2-mock-relay/hybridConnections/lab-to-site`, assignment `4f00d50c-b6db-4336-995f-2881e75a2c29`, condition None.
  - Azure Relay Listener, principalId `cd0bf5e2-8faf-41d3-94ea-7e68b729c44a`, `ServicePrincipal`, roleDefinitionId `.../26e0b698-aa6d-4085-9386-aadae190014d` (built-in Relay Listener), the same exact scope, assignment `86ecfa29-14c0-47f9-b3e9-ae5d4b5c10dc`, condition None.
  - Scope is the `lab-to-site` hybrid connection exactly: not the namespace, not `lab-to-server`. `roles-1.out` before = `[]`, so these are the only two rows at that scope.
  - The create argv used `--assignee-object-id` (no name lookup) and `--assignee-principal-type ServicePrincipal`, as the kit pins.
- HOW: json read of `roles-2.out`, `ra-send.out`, `ra-listen.out`; string compare with the kit's ids. The role-definition GUIDs are checked against general knowledge of Azure built-ins (not re-read from Azure). TESTED.

## 4. Identity
- FOUND: every labelled call except `acct-after` (kind `after`, by design) has a `-id` pre-call saved, rc 0.
  - Agent mode (`acct-1`, `outside`, `kv-1`, `roles-1`, `kv-admin`, `kv-storekey`, `kv-2`, `logout`): `user.type` servicePrincipal, `user.name` == the login appId `0e657a70-...` (True for all), tenant `ec01829b-...`, subscription `a6b8fe11-...`.
  - Owner mode (`o-acct-1`, `ra-send`, `ra-listen`, `roles-2`): `user.type` user, domain `datasec-rd.com`, the same tenant and subscription.
  - So each kv-* write ran under the agent login and each ra-* write under the owner sign-in. `do_run` refuses to send unless `identity_ok` passes, so a saved write `.cmd` implies `IDENTITY: PASS` for that write.
  - Boundary probe: `outside.rc` = 1; `outside.err` = `(AuthorizationFailed)` for `resourcegroups/write` on `oxpd2-boundary-probe-x231` by the agent SP. Refused as required; it ran before every write (`proof_on_record` gates every non-PRE_PROOF entry).
  - Agent folder logged out: `logout` ran with an agent-mode `-id` (servicePrincipal), rc 0; `acct-after` rc 1, stderr `Please run 'az login' to setup account.`
  - Owner folder not logged out: no logout call in owner mode exists in the logs, and the tool's owner entry list has no `logout` entry at all (source lines 415-421), so the tool cannot log it out.
- HOW: json reads of the 13 `-id`/account outputs (type, domain, booleans; the owner's name was not printed). TESTED from records. NOT TESTED: the owner folder's live state (that would need az or a 4_Credentials read, both fenced).

## 5. UNDO
- FOUND: `UNDO.md` has 4 lines, newest first, matching `ledger.json`. The two `ra-*` lines are correct, runnable `az role assignment delete --assignee-object-id <id> --role '<role>' --scope <exact lab-to-site id>` under the owner sign-in. The role names are quoted, and assignee/role/scope pin exactly one row each, since the scope holds only these two rows. The two `kv-*` lines name the soft-delete or new-version choice and leave it to Tuesday, word for word as the kit's UNDO.
- It does not say that a soft delete leaves the admin password recoverable in the vault until it is purged or its retention ends (F-2). It does not name the assignment ids, though the STATUS does; `--ids <assignment id>` would be the tightest form.
- HOW: read whole, compared with kit lines 59-60 and the tool's `RA`/`KVSET` source. TESTED (text only; nothing run).

## 6. Deviations D-1 to D-6
- D-1 (compound read commands where the kit says one per call): ACCEPTED. Form only. Every az and tool call was single, and the az record above is complete.
- D-2 (CLARIFICATIONS.md not read whole): ACCEPTED. The kit does not require a whole read. The targeted greps and the newest entries cover this kit's names; the PRIOR WORK counts (0 hits, controls 159/637/396) are the kit's actual check.
- D-3 (pane check re-made by `@cockpit_name`): ACCEPTED. It is better than the first check: it uses the same source the tool's gate reads (`az2552.py:606`). `gate.json` records only X230 beside.
- D-4 (STATUS writer helper in the session scratchpad): ACCEPTED. It meets the kit's temp-file plus `os.replace` rule. It is outside the lane and touches only the STATUS, and no `.tmp` is left in Briefs (count 0).
- D-5 (`B2552T-X231` headings in BOARD/UNDO): ACCEPTED as a correct observation. The tool's `write_records` uses the `B2552T-` prefix (source line 730). It is cosmetic and belongs to the tool (F-3).
- D-6 (two extra read-only json reads): ACCEPTED. These are exactly the structural checks this G1 also ran (key names, `"value"` absent, row fields), and no value was read.

## Other checks
- OXPd repository `2_Project_Files`: `git status --porcelain` empty (no repo write). Briefs holds exactly 2 X231 files (BRIEF, STATUS; control: 285 STATUS-named files). No HANDOVER, as expected for a READY.
- STATUS first line still `PROGRESS B2552TA-X231: PENDING`. The kit names only that form and the finish is the last line, which the seat says itself. Not a finding.

## Findings
- F-1 (LOW, kit-sanctioned): the admin password's length (9 characters) is in STATUS (lines 51 and 141), and the tool prints it by design. The kit allowed it (Step 5 asks the seat to read the `<n> characters` line), but a 9-character length narrows a guess and also shows that the M577 admin password is short. Suggest the tool print only `non-empty, printable` for the `envsecret` source, and that the FOR RECORDS line (141) not be copied to the board or records.
- F-2 (LOW, informational): the kv UNDO says "soft delete", but grant row 18 (as amended) says the admin password is "Removed from the vault ... when this grant ends". A soft-deleted secret stays recoverable until it is purged or its retention ends, and purge is refused to agents. Tuesday should know a true removal needs a purge, or acceptance of the retention window.
- F-3 (COSMETIC): the BOARD.md and UNDO.md headings say `B2552T-X231`, not `B2552TA-X231` (tool text; the seat's D-5). Tuesday should post the board lines with the right B-number.

No finding blocks kit X232's stamp: the four writes are exact, once each, under the right identities, at the exact scope, with no value or hash in the lane or the STATUS.

GATE B2555-X231: GO WITH FINDINGS
