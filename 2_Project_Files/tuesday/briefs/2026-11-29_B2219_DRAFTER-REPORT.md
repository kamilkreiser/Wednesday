STARTABLE: YES (after Tuesday's stamp; no ordering dependency inside wave 3: no repository file, no lock, no heavy job, so it may launch beside X111 and the code seats)

# B2219 DRAFTER REPORT | seat X112: create the empty CA key vault `oxpd2-ca-kv` (OXPd, Datasec)

Drafter: read-only, Opus, for Tuesday s338, 2026-11-29 09:23-09:30 AEDT (clocks by `date`). Kit: `tuesday/briefs/2026-11-29_B2219_SEAT-X112_oxpd2-ca-vault-create.md` (106 lines, sha256 `e6384e1c...` at 09:30:15) + `.measured` (15 claims, `stamp_check.py` exit 0).

## BLUF
- The kit does what card `datasec-oxpd-ca-vault-k3-1127` (ruled **a**, `ruled_ts=2026-11-29T09:20:18`, printed by `decision_queue.sh show` into `fleet/state/s338/d2219/card.txt`, 1 id match) allows, and nothing more: ONE `keyvault create` of `oxpd2-ca-kv` in `oxpd2-ca-rg` under the product owner's sign-in folder, Standard, `--enable-rbac-authorization true`, `--retention-days 90`, no purge-protection flag, no network flag; read before (group present with `brief=B2176` and empty; vault absent) and read after (RBAC, 0 access policies, 90 days, purge protection absent, group holds exactly the vault, 0 role rows at vault or group, 0 service-principal rows at any covering scope); one UNDO line; the board line text.
- **X90's tool cannot do this** (az2176.py refuses an owner `keyvault create`; its selftest has that refusal as a row). So the drafter wrote a THIN layer `fleet/state/s338/d2219/seat-tools/az2219.py` (sha256 `50209296...`) that loads X90's `az2176.py` UNCHANGED (sha-pinned `240c32bb...`, exit 4 on any other bytes) and replaces only the owner list (six entries, one write), the owner cost line (`kv` A$0.01), the record headers, and adds a `roles` judge. The identity check before the write, the `AZURE_*` scrub, the fixed `AZURE_CONFIG_DIR`, masking, ledger and one-create rule are X90's own code.
- Design check (commission: "if it says private, stop and ask"): the B2169 v2 design says NOTHING about a private network for the CA vault (below), so no stop; the kit leaves public access at Azure's default and STOPs only if the read-back says `Disabled`.

## Facts re-measured (instrument; control)
1. Card: `decision_queue.sh show datasec-oxpd-ca-vault-k3-1127` rc 0, status ruled, choice `a` "Agent creates the empty vault", detail "under your sign-in, no agent access to it; you still do the ceremony window and passphrase" (09:23:28).
2. X90 READY (its STATUS last line, `tail`): `oxpd2-ca-rg /subscriptions/a6b8fe11-.../resourceGroups/oxpd2-ca-rg`; X90's real Azure answers (lane logs, copied to `fleet/state/s338/d2219/proto/logs/`) pass the kit's Step 2 and Step 3 (a)/(b) EXPECT lines through the kit's own tool (PASS); control `tags.brief==B2219` on the group FAILs.
3. X91 (`b2176-x91`) is STOPPED (Relay networkRuleSets question); it made no vault (no kv log in its lane by `ls | grep -i`). Not this kit's concern; its lane is named NOT-yours.
4. Design B2169 v2: `grep -c -i -F 'oxpd2-ca-kv'` 5 lines; of these, lines also matching `private|public|firewall|networkAcls`: 1 (line 151, "the issuing private key", a key statement). §1 line 43 and §3 require RBAC, no access policies, a group with no agent role. Control: the Relay section does name a private endpoint (line 91), so the scan can find a network statement.
5. CLI 2.92.0 source (read as files, `awk NR==n`; az never run): `keyvault/custom.py:594` refuses an existing vault; `:624-625` RBAC -> `access_policies = []`; `create_vault` (573-668) has 0 matches for `role_assignment|roleassignment|authorization_client` (control `access_policies` 3); `:589`/`:658` public network access None unless given; `keyvault/_params.py:166-168` retention 7-90, default 90; `:130` purge protection "irreversible"; `role/_params.py:328` `scope`, `:334` `include_inherited`.
6. Tool: `az2219.py --selftest` -> `SELFTEST: 49 of 49 PASS` (stub az, temp folder). Mutants (scratch `mut/`): identity check always true 44/49; base sha check off 48/49; roles judge always PASS 46/49; a purge-protection create added to the list 47/49. Every one of the kit's 8 `RUN` lines is accepted by the tool's `find_entry` verbatim (8 of 8); control (name `oxpd2-ca-kvx`) refused.
7. Prior work: `oxpd2-ca-kv` 0/0/0 in history, CLARIFICATIONS, BACKLOG (control `OXPd` 89/200/365); no `b2219*` in `.tools/` (control `b2176`: 2); no X112 pane (`tmux list-panes`: OXPd pane X103 only).
8. Model: `models_latest.json` opus -> `claude-opus-5-5`; OXPd `CLAUDE.md:7` newest Opus.
9. Name scan of the kit (underscore-aware `(?<![A-Za-z])kam(?![a-z])`, i): 0 (control `x_by_kam_x`: 1) after rewording one file-name mention; card id in kit: 0 (control 1).

## D-decisions (drafter's, each Tuesday's to overturn)
- D1 a layer over az2176.py, not an edited copy (keeps X90's reviewed code byte-identical and pins it).
- D2 flags only from X91's vault entry (FLAGCHECK-covered, RELAYED) plus `--scope` on the role list (source-DERIVED, not help-checked: NEVER RUN).
- D3 tag `brief=B2219` and `created_by=agent-under-owner-sign-in` (K3's draft said `brief=B2176`).
- D4 the role read is `--scope <vault id> --include-inherited`, judged by program: any row at vault/group or any service principal = STOP (X90 measured one inherited user Owner and no SP on 11-27).

## Q-questions for Tuesday (defaults assumed in the kit)
- Q1 (STOP-CLASS) identity: default a, his sign-in through `az2219.py run owner` on the 2026-11-29 ruling; alt b he runs K3 part 1 himself.
- Q2 retention days: default 90 (K3 and CLI default); alt 7 (re-stamp of the tool).
- Q3 public network access: default unset (Azure default; ceremony from the Mac; vault empty, RBAC grants no one data rights); STOP only on a `Disabled` read-back. Alt: office-address firewall in a later kit.
- Q4 name taken / soft-deleted elsewhere: default STOP, no other name; alt re-stamp with `oxpd2-ca-kv-ds` after a word to the product owner.
- Q5 names/window: default lane `.tools/b2219-x112`, pane `Datasec/OXPd2-X112`, READY Step 0 + 30 min, Opus, any order in the wave.
- Also for Tuesday (not a kit Q): EXPIRING-GRANTS line 9 still lists `oxpd2-ca-kv` only as NOT granted (the ceremony window); the 09:19 ruling should be added to that row before the stamp so the seat's authority and the grant row agree.

## UNMEASURED / NEVER RUN
- Every Azure answer of Steps 3 (c), 4 and 5: the "not found" wording of `keyvault show`, the vault's field names (`enableRbacAuthorization`, `softDeleteRetentionInDays`, `enablePurgeProtection`, `accessPolicies`, `publicNetworkAccess`, `sku.name`), what ARM sets for public access, whether the name is free globally (K3: empty DNS answer on 11-27, not proof).
- Whether the product owner's sign-in token is still valid (last used 11-27 21:56).
- Whether retention days can change after create.

## Outside the fences (disclosure)
- Wrote, besides the kit, sidecar and this report: `fleet/state/s338/d2219/` (scratch, allowed): `card.txt`, `seat-tools/az2219.py` + an unchanged copy of `az2176.py`, `mut/` (4 mutants + base copy), `proto/logs/` (copies of 6 X90 lane log files: account show with the user masked, group show, resource list). The selftest wrote stub folders under the system temp dir.
- Read X90's lane logs and STATUS (read-only; no credential folder listed or opened; `test -d` only). Read the installed CLI's Python source files. Ran no az, no dotnet, no git, no gh, no Jira; no lock; no `cd`; nothing deleted.
