STARTABLE: YES (after Tuesday's stamp answers Q1 and Q7, both STOP-class; `stamp_check.py` rc 0, 73 claims, 73 measured)

# B2363 DRAFTER REPORT (in-session drafter, Opus, READ-ONLY): which write opens the mock Relay namespace's public endpoint, and the S4 OPEN kit revised to it (seat X149 round 2)

Drafted for Tuesday s351. Clocks by `date`: first `Mon 30 Nov 2026 21:18:43 AEDT`; tool measured by 21:33:09. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2363` (every print under `<d>/ev/`). Sources read by `gh api -X GET` only: `Azure/azure-rest-api-specs` at commit `1f7b3bc4a5cf19f3752ed70796b1d5d2f334bdea` (files saved in `<d>/ev/spec/`, sha256 in `<d>/ev/spec-sha.txt`), `MicrosoftDocs/azure-docs` at `afb0d6d327663d8ffae16c79d43be778957ea9c0` (`<d>/ev/docs/`), and `datasecau/OXPd_2` `deploy/azure/` at main `e5322eb4ee287fb66f52ccc5c51237c2a09c2684` (`<d>/ev/repo/`). No az, no login, no Azure call, nothing read under `3_Access_Keys/` or `4_Credentials/`, no `cd`, no delete. The lab address was never printed: it was compared in memory only, and every print masks it.

Files written: the kit `2026-11-30_B2363_SEAT-X149_oxpd2-s4-open-r2.md` (140 lines) with its `.measured` sidecar (stamp_check rc 0), this report, and scratch under `<d>/` (tool `seat-tools/open2363.py` + `dep2339.py`, `mut2363.py`, `real2363.py`, `sidecar2363.py`, `scripts/`, `real/`, `ev/`).

## THE QUESTION

### 1. Which property governs public network access for a Relay namespace?

**What the spec shows:** BOTH resources hold a writable `publicNetworkAccess`. The spec never says that one overrides or mirrors the other. Round 1 MEASURED that the namespace's property is not the lever. Microsoft's own Relay template puts the value on the rule set.

- **The rule set's property** (`specification/relay/resource-manager/Microsoft.Relay/Relay/stable/2021-11-01/NetworkRuleSets.json`):
  - `:179` to `:181` `"publicNetworkAccess"`, description "This determines if traffic is allowed over public network. By default it is enabled". The enum (`:182` to `:186`) is Disabled, Enabled, SecuredByPerimeter, with no `default` and no `readOnly`.
  - Its operations are a PUT (`:41`, `:50` `Namespaces_CreateOrUpdateNetworkRuleSet`, `:51` "Create or update NetworkRuleSet for a Namespace.") and a GET (`:90`, `:99` `Namespaces_GetNetworkRuleSet`). **There is no PATCH.**
  - Its properties are `trustedServiceAccessEnabled`, `defaultAction`, `publicNetworkAccess` and `ipRules`. `virtualNetworkRules` is **not** a property: `grep -c -F '"virtualNetworkRules": {'` printed 0, against control `"ipRules": {` 1. Azure's GET still returns it as `[]`.
- **The namespace's property** (`.../2021-11-01/Namespaces.json`):
  - `:773` to `:785` `"publicNetworkAccess"`, "This determines if traffic is allowed over public network. By default it is enabled.", `"default": "Enabled"`.
  - **It is NOT readOnly.** The `readOnly` lines of `RelayNamespaceProperties` are `:735`, `:740`, `:747`, `:753`, `:758` and `:763`: provisioningState, status, createdAt, updatedAt, serviceBusEndpoint and metricId.
  - **No description says it reflects the rule set.**
  - The PATCH (`:307` `"patch"`, `:311` `Namespaces_Update`) carries the description "Creates or updates a namespace. Once created, this namespace's resource manifest is immutable. This operation is idempotent." (`:317`).
- **The same holds in the newer stable versions** 2024-01-01 and 2026-01-01 (`stable/2026-01-01/relay.json`):
  - The rule set's property is at `:2918` to `:2920`: `$ref` PublicNetworkAccess, with the same sentence.
  - The namespace's property is at `:3223` to `:3226`: `"default": "Enabled"`.
  - The TypeSpec source agrees (`models.tsp:400` `publicNetworkAccess?: PublicNetworkAccess = "Enabled";` on the namespace, `:533` `publicNetworkAccess?: PublicNetworkAccess;` on the rule set).
  - Neither file says that one overrides the other.
- **Microsoft's Relay documentation:**
  - `articles/azure-relay/ip-firewall-virtual-networks.md:74` creates the namespace with `"properties": {}`.
  - `:93` and `:101` set `"publicNetworkAccess": "Enabled"` on `Microsoft.Relay/namespaces/networkRuleSets`, together with `defaultAction` Deny and the `ipRules`.
  - `:17` says "The IP firewall rules are applied at the namespace level."
- **For context only** (a sibling provider, not Relay): `articles/service-bus-messaging/service-bus-ip-filtering.md:234` says "API versions **2021-06-01-preview onwards** also introduce a new property named `publicNetworkAccess`. If you set it to `Disabled`, operations are restricted to private links only." Its own template sets the property on both resources (`:116`, `:124`).
- **MEASURED by round 1** (X149 STATUS):
  - Line 71: "the PATCH's OWN answer `logs/open-1.out` already read `properties.publicNetworkAccess Disabled`".
  - Line 170: a namespace PATCH at 2021-11-01 "is accepted (rc 0, stderr empty) and does NOT change the property".
  - Line 97: the rule set held 17 leaves with 0 differing across pre, post and rollback.
- **My conclusion (DERIVED, not proved):** the rule set's `publicNetworkAccess` is the documented lever. The namespace's value probably follows it, as the namespace PATCH's no-op suggests, but that is **UNMEASURED**. The kit judges it at the postcheck (Q2).

### 2. What the template sets, and what the stage holds today

- **The repository at main `e5322eb4`** (`deploy/azure/main.bicep`):
  - `:256` `resource relay 'Microsoft.Relay/namespaces@2021-11-01'` with `:265` `publicNetworkAccess: 'Enabled'`.
  - `:280` `resource relayNetworkRules 'Microsoft.Relay/namespaces/networkRuleSets@2021-11-01'` with `:284` `publicNetworkAccess: 'Enabled'`, `:285` `defaultAction: 'Deny'`, `:286` `trustedServiceAccessEnabled: false`, and `:287` to `:292` ONE `ipRules` entry (`ipMask: relayAllowedIpAddress`, `action: 'Allow'`).
  - The comment at `:255`: "the public endpoint is on, and the namespace's network rule set (below) refuses every address but relayAllowedIpAddress."
- **X142's compiled templates** (read in-process, READ ONLY; `<d>/ev/read.txt`):

  | Resource | green (full) | stage |
  |---|---|---|
  | resource 2, `Microsoft.Relay/namespaces` 2021-11-01 | `{"publicNetworkAccess": "Enabled"}` | `{"publicNetworkAccess": "Disabled"}` |
  | resource 4, `.../networkRuleSets` 2021-11-01 | `defaultAction` Deny, `ipRules` [Allow, the parameter], `publicNetworkAccess` Enabled, `trustedServiceAccessEnabled` false | the same with `publicNetworkAccess` Disabled |

- **The stage holds today** (X149's saved answers, read in-process with the address masked; `<d>/ev/read.txt`):
  - Namespace (`ns-pre` and `ns-rb`): `publicNetworkAccess` Disabled, provisioningState Succeeded, status Active. `updatedAt` reads `2026-11-30T10:14:13.1874664Z` after the round-1 rollback.
  - Rule set (`nrs-pre` and `nrs-rb`): `defaultAction` Deny, one `ipRules` entry (Allow, the lab's address), `publicNetworkAccess` Disabled, `trustedServiceAccessEnabled` false, `virtualNetworkRules` [].
  - The rule set's properties are exactly those five; the read has 18 leaves.

### 3. The ONE write recommended, and why the others are worse

**Recommended:** one PUT of the rule set `networkRuleSets/default` at 2021-11-01:

```
az rest --method put --url <namespace id>/networkRuleSets/default?api-version=2021-11-01 --body @<lane>/body/open.json
```

- **The body** is built in memory from the precheck's own saved rule-set read, re-checked by its sha256. It carries the spec's four properties re-sent as read (`defaultAction` Deny, the one `ipRules` entry, `trustedServiceAccessEnabled` false), with `publicNetworkAccess` alone set to Enabled. `virtualNetworkRules` is not sent because it is not a 2021-11-01 property; it is judged `[]` before and after.
- **The rollback** is the same PUT with the pre-read four exactly.
- **How az sends it** (MEASURED by reading az 2.92.0's files): `az rest` parses the body as JSON and sets `Content-Type: application/json` (`core/util.py:998` to `:1007`). `@file` is read by `_expand_file_prefixed_files` (`core/commands/__init__.py:77` to `:99`). If that file is missing, az falls back to the literal text (`:97` to `:99`), so the tool proves both files exist and are right before sending.
- **Why this form:** it is the only write the API defines on the rule set, and it is the resource Microsoft's Relay template opens. The body re-sends nothing that was not read, and the address never appears on argv.
- **Why the others are worse:**
  - **(a) The namespace PATCH again:** MEASURED a no-op.
  - **(b) A full PUT of the namespace:** the namespace is not the lever. Its PATCH description already reads "Creates or updates a namespace" (Namespaces.json:317), so the spec gives no reason a PUT would act differently. It also re-sends the whole namespace (sku, location, private endpoint connections).
  - **(c) Another api-version:** 2024-01-01 and 2026-01-01 define the same two properties with the same text. No version note suggests different behaviour.
  - **(d) `az resource update --set` on the rule set:** az makes its own GET and PUT. The body is then az's, not the precheck's read, and it carries generic fields. It is refused by the tool.
  - **(e) The full template:** it writes the namespace, the rule set and every other resource at once. It is refused.

**QUESTION FOR TUESDAY (Q7 in the kit, STOP-class): this changes what the ruling's open touches.** Round 1's owned write said "Nothing on the rule set". Round 2's owned write is: **the rule set's `publicNetworkAccess` only, every other rule-set property byte-equal before and after; the namespace is read, never written.** The kit's default is yes. The alternative is to hold the open for the product owner.

**Q2 (the kit's default):** the postcheck JUDGES both resources. PASS needs the rule set Enabled with its other four properties equal to the precheck's, and the namespace Enabled. If the rule set reads Enabled while the namespace stays Disabled, that is a FAIL and the rule set is rolled back, so no half state is left.

## THE KIT AND THE TOOL (MEASURED)

- **The kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2363_SEAT-X149_oxpd2-s4-open-r2.md`. It uses marker B2363-X149, lane `.tools/b2363-x149` and files `2026-11-30_B2363_X149_*`. Round 1's lane stays READ ONLY.
- **The tool:** `<d>/seat-tools/open2363.py`, sha256 `92ff96032b5bbe43954a35926e3b88e0bb7e304586f74075cfb995ad4079b82d` (1366 lines). Beside it is `dep2339.py`, sha256 `d6b09c23...4c40`, unchanged at its pin. The diff against `open2361.py` is in `<d>/ev/diff.txt`.
- **Selftest:** `SELFTEST: 178 of 178 PASS` three times (`<d>/ev/selftest-1.txt` to `-3.txt`, 0 FAIL lines each).
- **list:** `LIST: 18 entries (agent 18), 2 write entries (open, rollback: the rule set PUT only), 9 refused entries, 0 write verbs in a read entry, 0 key verbs in any entry`.
- **azprocs:** `AZPROCS: 0 running az CLI processes of 1031 processes read`.
- **Mutants** (`<d>/ev/mutants.txt`): `MUTANTS: 23 made of 23, 23 made the selftest FAIL`. They include the commission's three:
  - another rule-set field changed in the body: m01, m02, m03, m23;
  - the rollback not restoring exactly: m04, m05, m13;
  - the postcheck reading the namespace only: m06, plus m07, m08 and m09 for each judgment alone.
  - Several mutants end in a traceback rather than a clean FAIL line. All have rc 1.
- **Real-answer proof** (`<d>/ev/realshape.txt`; X149's real answers with the address replaced by a stand-in in memory, "remaining 0"):
  - the precheck PASSes;
  - the open body built from the real `nrs-pre` differs in `['publicNetworkAccess']` alone, and the rollback body in nothing (`[]`);
  - the round-1 post reads FAIL the new postcheck 2 times (both still Disabled);
  - the real `nrs-rb` equals the pre-read under the rbcheck comparator (`True`).
- **The gate now** (`<d>/ev/gatenow.txt`, in-process, real ps and panes): OPEN. Eight seats have ended, including B2349-X149. There is no az process and no OXPd2 pane.
- **Also changed:** `BOARD.md` is now written only by a judge (round 1's FOR TUESDAY 1), and the G1 key scan excludes `<lane>/gate/` (round 1's FOR TUESDAY 4).

## LIMITS OF THIS REPORT

- **UNMEASURED:**
  - whether the Relay provider accepts the rule-set PUT at 2021-11-01;
  - whether the namespace's `publicNetworkAccess` then reads Enabled;
  - whether the lab is admitted (the tunnel kit's job).
- A PUT replaces the rule set whole. For up to 900 s after the precheck, a write by anyone else would be overwritten. The gate keeps every other identity seat away, and the 2021-11-01 rule set defines no ETag (kit L12).
- `virtualNetworkRules` is not sent. If the provider required it, the PUT would fail and be rolled back (kit L15).
