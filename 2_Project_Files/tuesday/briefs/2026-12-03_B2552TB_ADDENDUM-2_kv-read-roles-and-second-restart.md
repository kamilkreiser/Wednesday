# ADDENDUM-2 to kit B2552TB (seat X232): the two Key Vault read rows the boot needs, and ONE more boot-unit restart

Written 2026-12-03 by tool drafter B2552T for Tuesday s372 (Tuesday's ruling: option a, forward, not the upd2 undo, inside grant rows 16 and 9). The drafter's first `date` for this addendum printed `Thu  3 Dec 2026 20:51:22 AEDT`. **NEVER RUN ON AZURE**: the drafter made no az, device, printer or relay call.

**Governing rule.** This addendum and ADDENDUM-1 govern where they differ from the kit. Kit X232's Steps 8 to 16, its holds, partition and REFUSE checks are unchanged except as written here.

## Why: the 403 (seat X232's STATUS, relaunch sections, read whole)
- **The restart failed.** `boot-restart` (about 20:40 AEDT) answered `RESTART-RC 1`, `BOOT-ACTIVE failed`.
- **What `j1-2` showed:**
  - `INVOCATION 04122008f37e443aa86b990091a44132`
  - `curl: (22) The requested URL returned error: 403` ten times
  - `datasec-suite-boot: secrets: failed secret-store-key not readable after 10 tries (HTTP 403)`
- **What bootcheck said:** `BOOT: FAILED (...)`.
- **The VM as it stood after the failed boot:**
  - The boot env names five secrets, and `compose.json` holds 3 store keys and 6 device keys (`upd2check` PASS).
  - The boot unit stands `failed`.
  - The boot stopped at the secrets stage, before azbridge and `compose up` (DERIVED from boot.sh's order).
  - Whether the containers still run is UNMEASURED.
- **Cause: the VM identity reads vault secrets ONE secret at a time.** The records (RELAYED, `grep -n` over OXPd's Briefs STATUS files) show:
  - `2026-11-30_B2278_X129_STATUS.md:167`: `| R1 | role assignment | Key Vault Secrets User on Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/server-tls-cert-pem, principal e961a342... | 0 |`
  - `:168`: the same, R2 on `secrets/server-tls-key-pem`.
  - `:169`: the same, R3 on `secrets/postgres-password`.
  - `2026-11-30_B2339_X143_STATUS.md:118`: `run owner ra-r9 ra-r9` rc 0, `CMD: az role assignment create --assignee-object-id e961a342-... --assignee-principal-type ServicePrincipal --role Key Vault Secrets User --scope /subscriptions/a6b8fe11-.../resourceGroups/oxpd2-dev-rg/providers/Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/azbridge-config ...`.
  - `:119`: `ROLECHECK r9-list R9: PASS`.
  - No record holds a row on `secret-store-key` or `oxpd-m577-admin-password`. V-a wrote the two secrets, and V-b added their names to `SUITE_SECRET_NAMES` without a read row. Every boot run, the next reboot included, fails at the secrets stage until both rows exist.

## What changed in az2552.py (sha256 `1db7f4e7...`, see THE PROOF)
**Bound to the EXISTING x232 lane, not a new lane** (the drafter's call). These steps continue that lane's own records (`preb`, `upd2`, `match-kv-azb2`, and the ledger of the first run's three writes), and the seat relaunches in that lane.

**Owner mode** is now allowed per lane by a closed list:
- x231: unchanged (`account-show`, `roles-site`, `ra-site-send`, `ra-site-listen`).
- x232: ONLY `account-show`, `roles-kvs`, `roles-kva`, `ra-kv-storekey`, `ra-kv-admin`.

New entries, in run order:

| Entry | Mode | What | Pin / form |
|---|---|---|---|
| `jc` | agent | run-command read: `systemctl is-active datasec-suite-boot.service`, `docker ps -a --format 'CTR {{.Names}} {{.State}} {{.Image}}'`, the count of running containers | script sha256 `bd81030f8e3e151600f19fe6d384cd261b81427e3725c85a46710a48284e0285` |
| `ja` | agent | (existing) the agent route's status, now with ADDENDUM-1's valid-shape synthetic value | unchanged |
| judge `nowcheck <lane> <jc> <ja>` | none | records the VM as it stands. It refuses unless the first run's `kv-azb2`, `upd2`, `boot-restart` are in the ledger and both reads are later than `boot-restart`. | prints `NOW: RECORDED (...)` |
| `roles-kvs`, `roles-kva` | owner | `az role assignment list --scope <exact secret id> --fill-principal-name false` | scope pinned |
| judge `precheck-c <lane> <rkvs> <rkva>` | none | no Secrets User row of the VM yet on either secret | `PRECHECK-C: PASS` |
| `ra-kv-storekey` | owner, WRITE once | `az role assignment create --assignee-object-id e961a342-ef0e-4260-834f-38f4bd9880d2 --assignee-principal-type ServicePrincipal --role Key Vault Secrets User --scope /subscriptions/a6b8fe11-d1b5-4293-8727-b34aba08a705/resourceGroups/oxpd2-dev-rg/providers/Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/secret-store-key` | the form of X129 R1-R3 and X143 R9: by object id and principal type, never by name lookup |
| `ra-kv-admin` | owner, WRITE once | the same, `--scope .../vaults/oxpd2-mock-kv/secrets/oxpd-m577-admin-password` | |
| judge `rolecheck <lane> <label> kv-storekey\|kv-admin` | none | exactly ONE row of that role for that object id at that exact scope | `ROLECHECK <label> kv-...: PASS` |
| `boot-restart-2` | agent, WRITE once | the SAME pinned script as `boot-restart` (`ab602c52...`) | needs `preb`, `upd2`, `now`, `prec` and both kv rolechecks PASSED; `boot-restart-3` is refused by name |

**What the tool refuses (exit 3, nothing sent):**
- Any of the three new writes before the first run's three writes are on record. A selftest case plants passing judge records with an empty ledger, and the tool still refuses.
- A kv row:
  - at the vault scope;
  - at the other secret's scope or the lab-to-site scope;
  - of another role, for example Secrets Officer;
  - for another principal;
  - by `--assignee` (a name lookup).
- A role list at the vault scope.
- `ra-kv-*` in agent mode.
- Owner `roles-site` or `ra-site-send` in x232.
- A second write of any entry.

`bootcheck` now judges against the LAST restart in the ledger. Its wording is unchanged.

## CORRECTION (21:03 AEDT): why Tuesday's re-run of `5df4a9aa` failed x232b, and the fix
Tuesday's re-run put `fleet/state/s372/d2552T/fake/az` first on PATH. That file is the FIRST build's fake: written 18:58, sha256 `483cc913f85f...`, and `grep -c 'HTTP 403'` over it prints 0 against 1 in this build's fake. It holds no per-secret read rows, so the x232b replay could not fail on the 403. The old `fake_az_ok` checked only the marker text `FAKE az for az2552.py`, so it accepted a fake of any build. The drafter's passing runs used fakes written by the same build.

**Fix:** `fake_az_ok` now also requires the fake's bytes to equal this build's `FAKE_AZ` by sha256; otherwise `DRYRUN: REFUSED the az first on PATH is a fake of ANOTHER build ...`. MEASURED: run with `d2552T/fake` first, it now exits rc 4 and creates nothing. A new selftest control covers it, and so does mutant m19.

**Always write a NEW fake with `fakeaz <new folder>` from the build under test.** The stale `d2552T/fake/` is left in place and never deleted.

## THE PROOF (MEASURED; scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2552T/a3/`: the whole set re-run on the final file from a NEW folder with a NEW fake (`a3/fake/az`, sha256 `c78a943daea1...`), 21:02 to 21:03 AEDT)
- **`az2552.py` sha256: see the line `NEW SHA256` at the end of this section.** `dep2339.py` `d6b09c23...` and `envsecret.py` `53174619...` are unchanged.
- `--selftest`: `SELFTEST: 93 of 93 PASS`.
- `list`: `LIST: 43 entries, 10 write entries (kv-admin, kv-storekey, ra-site-send, ra-site-listen, kv-azb2, upd2, boot-restart, ra-kv-storekey, ra-kv-admin, boot-restart-2), 1 probe, 15 refused entries, 0 entries off their form, 6 of 6 read scripts on their pins, 3 of 3 write texts on their pins`.
- `plan x232b`: `PLAN: 44 az commands (3 writes), nothing sent`.
- **The fake now models the per-secret read rows.** It starts with the four existing rows and answers a staged name without a row with the 10 lines of 403 and the `secrets: failed ... (HTTP 403)` line.
- Dryruns:
  - x231 unchanged: `DRYRUN x231 fire: PASS (24 of 24 ...)`, `DRYRUN x231 refuse: PASS (56 of 56 ...)`.
  - x232: `DRYRUN x232 fire: PASS (39 of 39 ...)`, with its world given the two rows the kit assumed. `DRYRUN x232 refuse: PASS (48 of 48 ...)`: the old single "owner mode in x232" refusal became two allow-list refusals.
  - The new sequence `x232b` reproduces the first run's failure (`==== PASS the fake reproduced X232's failure line`) and then runs ADDENDUM-2: `DRYRUN x232b fire: PASS (59 of 59 steps as wanted; NEVER RUN ON AZURE)`, `DRYRUN x232b refuse: PASS (62 of 62 steps as wanted; NEVER RUN ON AZURE)`.
- With the real az first on PATH: rc 4, `DRYRUN: REFUSED the az first on PATH is the REAL az (...)`, and nothing was created.
- Mutants: see `MUTANTS` at the end of this section (19, m19 added by the CORRECTION). The ADDENDUM-2 ones are:
  - m14: a kv read row at the VAULT scope;
  - m15: a second boot-restart-2 allowed;
  - m16: boot-restart-2 without the two read rows;
  - m17: owner mode widened in x232;
  - m18: no first-run gate.

  m3 was rewritten for the new scope check.

## THE NEW EXPECTATIONS
- **NOW** (MEASURED by the seat; not a stop by itself). PREDICTED: `BOOT-UNIT failed`. The containers are UNMEASURED, and `nowcheck` records whatever they are. The agent route PREDICTED: 503 if the old server container still runs without store keys; `000` if it does not run.
  - `NOW: UNREAD` (a read gave no answer): STOP.
  - Anything else is recorded and the seat goes on.
- **PRECHECK-C:** `PRECHECK-C: PASS (no read row yet on either secret)`. A row already there: STOP, never a second.
- **ROLECHECK:** `ROLECHECK rkvs-2c kv-storekey: PASS (...)` and `ROLECHECK rkva-2c kv-admin: PASS (...)`.
- **BOOT** (after `boot-restart-2`): `BOOT: DONE (a new invocation; secrets 5 staged; azbridge enabled; compose up; boot ok done)`.
  - `BOOT: FAILED`: STOP, the VM as it stands. There is no third restart.
  - A 403 again on either name: say so. Role propagation may lag (UNMEASURED); X143's R9 restart precedent is RELAYED.
- **SERVICES** (Step 8): unchanged, `AFTER agent route HTTP 401` and `SERVICES: PASS (...)`.
- **Steps 9 to 16:** unchanged.

## THE RELAUNCH RULE (X232's EXISTING lane `<project>/.tools/b2552tb-x232`)
1. **Wait for Tuesday's ANSWER-2.** It must name the new sha256.
   - Make `<lane>/_quarantine/run2` with mode 700, then `mv -n '<lane>/gate/az2552.py' '<lane>/_quarantine/run2/az2552-83fa8dfb.py'`.
   - `cp` the new tool from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s372/d2552T/seat-tools/az2552.py` to `<lane>/gate/az2552.py`. Its sha256 must equal ANSWER-2's.
   - Run `T list`. It must print `10 write entries` and `0 entries off their form`.
2. **Re-login.**
   - Make `<lane>/_quarantine/run2-login` with mode 700. Move `<lane>/logs/login.rc`, `login.out`, `login.err`, `login.cmd` into it with `mv -n`, one per call.
   - Then `T gate '<lane>'` and `T login '<lane>'`.
   - No boundary probe: run 1's is on record. The drafter's x232b dryrun ran exactly this path.
3. **Records that STAY and are used** (never moved): `ids.json`, `judged/preb.json`, `judged/upd2.json`, `judged/match-kv-azb2.json`, `ledger.json`, `attempt-*.json`, `logs/outside.*`, and every first-run and relaunch log. `judged/boot.json` (FAILED) is overwritten by the new bootcheck.
4. **Labels.** Every label used before is refused, so the new ones carry `c` or are new names. One Bash call each:
   - A2-1: `T run agent '<lane>' acct-1c account-show`.
   - A2-2: `T run agent '<lane>' jc-1c jc`, `T run agent '<lane>' ja-1c ja`, `T nowcheck '<lane>' jc-1c ja-1c`. Copy all three outputs WHOLE into STATUS under `## THE VM BEFORE ADDENDUM-2`.
   - A2-3: `T run owner '<lane>' o-acct-1c account-show`. Then:
     - `IDENTITY: PASS`: go on.
     - `IDENTITY: FAIL`: `NEEDS KAM: one sign-in at the Mac in the OXPd owner folder for two Key Vault read rows`, logout, `BLOCKED: ...`. Never a sign-in by you.

     Then `T run owner '<lane>' rkvs-1c roles-kvs`, `T run owner '<lane>' rkva-1c roles-kva`, `T precheck-c '<lane>' rkvs-1c rkva-1c`.
   - A2-4: `T run owner '<lane>' ra-kvs ra-kv-storekey`, `T run owner '<lane>' ra-kva ra-kv-admin`, `T run owner '<lane>' rkvs-2c roles-kvs`, `T run owner '<lane>' rkva-2c roles-kva`, `T rolecheck '<lane>' rkvs-2c kv-storekey`, `T rolecheck '<lane>' rkva-2c kv-admin`.
   - A2-5: `T run agent '<lane>' boot-restart-2 boot-restart-2`, `T run agent '<lane>' j1-3 j1`, `T bootcheck '<lane>' j1-3`. On `NOT YET`, read again as `j1-4`, `j1-5`, at most 5 reads, 3 minutes apart.
   - Then kit Steps 8 to 13 with the kit's labels (`jv-2`, `jl-2`, `ja-2`, `hs-2`, `jt-ctl`, `ht-2`/`ht-2b`..., `jt-1`, `ht-3`): none of them has been used in this lane.
   - Step 14 uses `logout-c` and `acct-after-c`.
   - Step 15 `T result '<lane>'` prints `RESULT: 6 Azure writes (kv-azb2, upd2, boot-restart, ra-kv-storekey, ra-kv-admin, boot-restart-2), A$0.00/month new; NEVER RUN ON AZURE before this lane`.
5. **STATUS.** Continue the existing STATUS under `## RELAUNCH 2 (ADDENDUM-2)`, built whole and moved into place with `os.replace`.
   - The READY line gains `| kv read rows 2 | restarts 2` before `| 6 writes A$0 new`.
   - Every other last-line form is the kit's.
   - Every REFUSE-AT-ONCE check of the kit applies except "lane exists" and "STATUS already there", as ADDENDUM-1 rule 6 already says. The HARD STOP is as Tuesday re-stamps it.

## BOARD LINES (Tuesday posts; from `<lane>/BOARD.md`)
- `OXPd mock client: role Key Vault Secrets User for the server VM's identity (object id e961a342...) on Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/secret-store-key only, made under the product owner's datasec-rd sign-in by an agent; A$0/month`
- `OXPd mock client: role Key Vault Secrets User for the server VM's identity (object id e961a342...) on Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/oxpd-m577-admin-password only, made under the product owner's datasec-rd sign-in by an agent; A$0/month`
- `OXPd mock client: the server VM's boot unit restarted a second time, after the two Key Vault read rows (ADDENDUM-2); A$0`. Post it only after `BOOT: DONE`.
- **The first run's restart line.** Its words "secrets, azbridge and the server re-read" were not true for that restart, which failed at the secrets stage. Tuesday's wording: "restarted once; the boot failed at the secrets stage (HTTP 403 on secret-store-key)".

## UNDO (NOT run by the seat; Tuesday's)
- [ra-kvs] `az role assignment delete --assignee-object-id e961a342-ef0e-4260-834f-38f4bd9880d2 --role 'Key Vault Secrets User' --scope /subscriptions/a6b8fe11-d1b5-4293-8727-b34aba08a705/resourceGroups/oxpd2-dev-rg/providers/Microsoft.KeyVault/vaults/oxpd2-mock-kv/secrets/secret-store-key` (owner sign-in).
- [ra-kva] the same with `--scope .../secrets/oxpd-m577-admin-password` (owner sign-in).
- [boot-restart-2] none (a restart).
- **Undoing the rows without the [upd2] undo** puts the VM back where it is now: every boot fails at the secrets stage. The order is [upd2]'s undo first, then the rows.

## LESSON (for Tuesday's ledger and DRAFTER_RULES)
**A kit that adds a name to `SUITE_SECRET_NAMES` names the VM identity's read role row for that secret, as a step with its rolecheck, before any boot or restart. On this VM the read rows are per secret (X129 R1-R3, X143 R9), and the boot fails at the first unreadable name.** The B2552 PLAN and this drafter's kit X232 assumed that a secret in the vault was readable by the VM. No step checked it, and no read can check it before the first boot. The tool now carries both rows and refuses the second restart without them.

NEW SHA256: `1db7f4e7fd4a6b10c3d7c9700410a4a835ca6a020c7c3f7cd6fa6f408a7a8a20` (`shasum -a 256` before and after the a3 runs, equal). It supersedes `5df4a9aa...`.
MUTANTS: `MUTANTS: 19 of 19 KILLED` (m19: a fake of another build accepted); the unmutated control prints `SELFTEST: 93 of 93 PASS` (`mutants_az2552.py` sha256 `80429f93...`, output `<d>/a3/mutants.out`).

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s372 21:12 (Read tool, lines 1-149 in one page). Verified by Tuesday from NEW folders with a NEW fake written by THIS build (fakeaz, sha256 c78a943d...): az2552.py sha256 1db7f4e7fd4a6b10c3d7c9700410a4a835ca6a020c7c3f7cd6fa6f408a7a8a20; selftest 93 of 93 PASS; x231 fire 24/24, refuse 56/56; x232 fire 39/39, refuse 48/48; x232b fire 59/59, refuse 62/62; controls: the stale d2552T/fake first -> rc 4 (a fake of ANOTHER build), the real az first -> rc 4. Precedent read at source: X129 STATUS :167-169 (R1-R3 per-secret rows) and X143 STATUS :118 (R9 on secrets/azbridge-config). Tuesday's earlier FAIL of 5df4a9aa was Tuesday's stale fake (CORRECTION, confirmed).
