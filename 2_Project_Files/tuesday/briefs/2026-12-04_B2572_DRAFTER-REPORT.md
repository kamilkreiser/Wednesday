STARTABLE: NO until the tool az2572.py is built (tool drafter B2572T, Q4) and Tuesday stamps; nothing else blocks it (independent of X236 and X237)

# B2572 DRAFTER REPORT (read-only drafter, Opus, for Tuesday s376)

Drafter's first `date`: `Fri  4 Dec 2026 14:17:03 AEDT`; kit finished, `stamp_check.py` rc 0 ("39 claims, 39 measured, 0 not measured") at `14:27:04 AEDT`.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2572_SEAT-X238_oxpd2-entra-wiring.md` (+ `.measured`). Seat **X238**: highest SEAT-X in Tuesday's briefs and OXPd `Briefs/` is 237 (`ls | grep -o -i -E 'SEAT-X[0-9]+|_X[0-9]+_'`, sorted); `matching-refs/heads/x238` 0 rows, `heads/b2572` 0 (control `heads/b25` 24). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s376/d2572/` (cards, main tarball `base/`, `measure1.txt`, `measure2.txt`, `scopes-compare.txt`).

## BLUF
1. **The registration is `OXPd Test Server`, appId `07ae7bd7-6179-46fa-9a69-b523a9e7b625`, objectId `4f03b59d-...`, tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`**, made 2026-11-27 by in-session agent B2164 under the product owner's sign-in in OXPd's `4_Credentials/.azure` (REPORT `:16`, `:3`). Made with 0 redirects and 0 secrets; no later record touches it (search of Tuesday briefs, OXPd Briefs, fleet/state s334-s376 `*.md`: only s334 d2164/d2166 hit; control fired).
2. **Change 3 (consent) is almost certainly already done**: B2164 consented 13 delegated scopes tenant-wide (grant `oXP5qb...`), and main's README "Permissions to grant" list (`:382`-`:394` at `1f21ed82`) is exactly those 13 (program set compare: equal). Card 1202's set is inside it except plain `Files.ReadWrite`, which main never asks (scopes are base + Graph `.default`). Kit: read-only, conditional write (Q3).
3. **Commission deviation: the vault name cannot be `entra/client-secret`.** `boot.sh:70` refuses `/` in a staged secret name; vault names take no `/` either. Kit uses vault name `entra-client-secret`; `entra/client-secret` is the server's STORE name.
4. **A fourth owner write is needed: the VM's Key Vault Secrets User row on that one secret** (X232 boot FAILED 403 without per-secret rows). Put in this kit under grant row 16 (owner-level non-CA role rows) (Q2).
5. **MAJOR: the Microsoft button cannot go live on the VM with main's code.** The server reads its secret from its own store (`SecretClientCredential.cs:13`); the only import verb, `secret-put`, writes only names under `oxpd1/admin/` (`Oxpd1OnboardAgentVerb.cs:29`, `:134`). A build lane must widen the import first. **So the VM settings step belongs in NEITHER this kit nor kit B as drafted.** Once a build lane lands, it rides with kit B if it lands before X237's stamp (the image must hold the widened verb, and X237 already does the one restart). Otherwise it goes in a VM kit after X237. It always runs after X238 READY. The card's "Microsoft button goes live for the Saturday retest" will not happen without that build lane.
6. **Owner sign-in:** the stored sign-in in `<project>/4_Credentials/.azure` worked for X232's owner writes on 12-03 ~21:15 (RELAYED). The kit tries it first and asks the product owner only if it fails (Q1).
7. **Secret pipe:** the tool runs owner `az ad app credential reset --append`, with stdout held in memory, then agent `az keyvault secret set --file /dev/stdin`, in one process. It does an in-process VALUE MATCH and a LEAK-CHECK across the lane, never queries `hint`, and treats a half failure as a STOP.

## FACTS RE-MEASURED (instrument)
- main `1f21ed82abcc179ed5009cf50c1edea5c938d76f` (`gh api -X GET git/ref/heads/main`, 14:17:03); open PRs 0. Tarball 1352 entries, 0 under certificates/keys/.key/.pem.
- README `:358`/`:359` `Suite:Entra:TenantId`/`ClientId`; `:370` `entra/client-secret`; `:365` `.default`; `:396` "Grant the whole list at once"; Delegated rows 13 (`:382`-`:394`).
- `EntraSignIn.cs:7` confidential client with PKCE (=> Web redirect); `LibraryWiring.cs:54`, `:162`; `SignInRoutes.cs:30`; `EntraOptions.cs:15`.
- `Files.ReadWrite` in `.cs` of src+tests: 0 (control `offline_access` 1).
- compose.json `Suite__Entra` 0, control `Suite__HostName` 1.
- Records greps (history/BACKLOG/CLARIFICATIONS): `signin/callback` 0/1/0 (BACKLOG `:1714`, item 225 at `:1712`); `entra-client-secret`, `entra/client-secret`, `OXPd Test Server`, `07ae7bd7`, `X238`, `B2572` 0/0/0; control `OXPd` 159/637/396.
- Both OXPd config dirs exist (`test -d` only; nothing opened).
- Cards printed by `decision_queue.sh show <id>` into scratch: entra card ruled a at `2026-12-04T14:14:15` (store time; the commission's 14:13:46 is the board time); scopes card ruled a `2026-12-03T08:29:32`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, S1-S8 | the stamp |
| 1 | the three records files | present |
| 2 | az2572.py, dep2339.py | tool drafter B2572T (NOT BUILT); s372/d2552T (present, sha MEASURED) |
| 3-4 | agent login file, owner config dir | present (test -d) |
| 5 | Step 3/4 logins | Steps 3, 4 |
| 6 | app-1 | Step 5 |
| 7 | app-2, kv-1 | Steps 5, 6 |
| 8 | grant-1, gs-1, app-1 | Step 5 |
| 9 | (none beyond the login) | Step 4 |
| 10 | the agent login | Step 3 |
Only az2572.py is made by no step: hence STARTABLE NO.

## PORTS
None. The seat starts no listener and makes no HTTP call.

## CHECKS NOT RUN
Every judge belongs to a tool not built. Every Azure/Entra line is NEVER RUN. The CLI form for an empty redirect list (UNDO) is UNMEASURED.

## D-DECISIONS / Q-QUESTIONS FOR TUESDAY (defaults)
- Q1 owner sign-in: stored first, NEEDS KAM only on FAIL (default a).
- Q2 VM read row in this kit under grant row 16 (default a).
- Q3 consent read-only, conditional write; plain `Files.ReadWrite` not added (default a). If Tuesday reads card 1202 as requiring it, it is option b (a tenant-wide re-grant).
- Q4 commission tool drafter B2572T now for az2572.py (default yes). It can run in parallel with X236/N218: it is a tool, not a seat in OXPd.
- Q5 secret life 90 days, end 2027-03-04.
- Q6 names; Q7 one G1 read after READY (model-routing `:94`, tenant operations).
- Q8 (not in kit): commission a small OXPd build lane: `secret-put` (or a sibling verb) admits exactly `entra/client-secret`, with cells. Fold its VM step into kit B's ADDENDUM and vm2570.py's spec (add the secret name to the boot env, the two `Suite__Entra__*` compose keys, and an `sput` of `entra/client-secret`), or a VM kit after X237. Default: commission it now. Tell the product owner on the board that the button goes live after that lane, not at Saturday's retest unless it lands first.

## NEEDS KAM (for cards; the kit never messages him)
1. **Only if the stored owner sign-in fails at the seat's Step 4:** he signs in once on this Mac: `AZURE_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.azure' az login --tenant ec01829b-fdcb-4503-9834-eb2ffbd99169`. It is used for this kit's four changes only and not logged out. **Needed:** within 30 minutes of the seat's line, inside Stamp S4's window. Drafter's proposal: Fri 2026-12-04, about 30-45 min after launch, which follows the tool build (~1.5 h) and the stamp: roughly 16:30-18:30 AEDT today.
2. **Information, not a decision (Tuesday's board line):** the Microsoft button will not be live at the Saturday 2026-12-05 retest unless the Q8 build lane and its VM step land first. **Needed:** before he sets up the Saturday retest, i.e. today by about 20:00 AEDT.
3. Change 4 (the VM read row) is beyond the card's three changes but is covered by grant row 16. No ask is needed; it is listed on the board as made.

## UNMEASURED
- Whether the registration still has 0 redirects and 0 credentials, and the grant still holds 13 (records only; the seat reads live).
- Whether the stored owner sign-in still yields Graph tokens.
- The Key Vault name rule for `/` (general knowledge); the `credential reset` answer shape; that az's own command log keeps argv only.

## OUTSIDE THE FENCES (disclosure)
- Read-only reads: the commission, DRAFTER_RULES, B2570 report and kit B; two cards via `decision_queue.sh show <id>` into scratch (filtered on the id: 1 hit each); OXPd `CLAUDE.md`, CLARIFICATIONS, BACKLOG, history (grep and slices); OXPd Briefs X130, X231, X232, X233 (grep/slices); Tuesday briefs B2164 commission; fleet/state s334 d2164 and d2166 REPORT/UNDO; s372 d2552T tool headers (sed/grep/sha only, not run); EXPIRING-GRANTS rows 9 and 16; model-routing, models_latest line 17, launch_when_cool header, stamp_check header. GitHub GETs only under OXPd's GH_CONFIG_DIR (main ref, open PRs, README raw, tarball, matching-refs). `tmux list-panes` once (live: tuesday, NexusAI-N218, OXPd2-X236). The live seats' files were not read.
- A records grep reads names from the s334 reports: the product owner's UPN and tenant domain appear in B2164 REPORT. Neither is copied into the kit (name scan: `kamil` 0; `kam` 4, all the `NEEDS KAM` marker; card ids 0).
- One recursive grep over `fleet/state` ran past 120 s in the background. It was stopped by TaskStop in the same turn and re-run bounded (s334-s376, `*.md`, timeout 60).
- Writes: the kit, its `.measured`, this report, scratch under `fleet/state/s376/d2572/`. Nothing else. No az, Graph, tenant, azbridge, device or test-server call.
