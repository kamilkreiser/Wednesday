# FOR RECORDS: gate B2336 (G1), OXPd plan B2327 step S3 (the Relay namespace's IP firewall for the lab connector), and its one landing

For the records pass. Covers ONE commit landing as ONE squash: kit B2329, seat X141, gate B2336 (round 1 of 2 of this
class, the first Relay network-rule change; no earlier round). Every number here was measured by gate B2336 (Opus,
read-only, commissioned by Tuesday s349; scratch `fleet/state/s349/d2336/`) unless marked RELAYED. Verdict: see
`VERDICT.md` (first line).

## What lands (one squash, head-pinned to edcf9e33)

- Branch `b2329/x141-relay-lab-rule` at `edcf9e331f8f389ddc2f50458a22df6f8909bd09`, one commit on main `cac36555`
  (behind 0), tree `bc65e275d85b19ef570b83a649f12584dd93c2ef` (903 files; 900 at main).
- 5 files under `deploy/azure/`: M `main.bicep` (+27 -5), M `README.md` (+23 -5), A `site/azbridge/README.md`,
  `server.azbridge.yml`, `lab.azbridge.yml`; 92 insertions, 10 deletions; no other path. Each byte is the frozen
  tool's (`apply2329.py` re-run by the gate over a fresh export of `cac36555`, `cmp` equal on all five).

## FOR RECORDS (RELAYED from kit B2329, its words)

- Design change to the mock client environment's foundation (Tuesday's decision of plan B2327 Q1, inside the product
  owner's rulings of 2026-11-27 on the printer path and the azbridge stand-in): the Relay namespace, first locked to
  its private endpoint, now has its public endpoint on for exactly one address, the lab's egress address, a template
  parameter supplied at deployment, with default deny and no trusted services; the server keeps its private endpoint.
  The lab's azbridge configurations (printer to server only) are in `deploy/azure/site/azbridge/` with placeholders.
  Proved by the compiled template and by what-if against the deployed group; nothing deployed.
- Nothing here ran against a device or a tenant, and no person was signed in. (The seat's three what-if calls and five
  reads ran under the agent login `oxpd2-claude-deploy`, logged out at 16:16:45 with `LOGGED-OUT: PASS`, RELAYED from
  the seat's STATUS; no Azure write, the group's 17 resources the same before and after.)

## NOTHING IS DEPLOYED

The merge deploys nothing: the repository's only workflow (`.github/workflows/ci.yml`, blob `41525e77`, unchanged by
this commit) builds, tests, scans and builds a local image; 0 of its 222 lines name Azure, Bicep or deploy (gate read
at the head). The namespace in Azure still reads `publicNetworkAccess Disabled` and its rule set `defaultAction Allow`,
0 IP rules (the seat's reads at 16:15, RELAYED). Step S4 (a later kit) deploys it.

## The named limits (L1 to L9; L8 and L9 met by the seat; M1 and ask 5 added by this gate)

- L1: azbridge's reading of the two files and its Microsoft Entra sign-in without a key are DERIVED from the package's
  sample and assembly names, never run.
- L2: whether Azure stores `ipMask` as the bare address or with `/32` is UNMEASURED (what-if shows the requested form).
- L3: IPv4 only.
- L4: that the private endpoint is not filtered by the IP rules is the design's reading of Microsoft's pages,
  UNMEASURED.
- L5: the lab's address may be dynamic; when it changes the connector is refused until the parameter is updated and
  deployed (named in `deploy/azure/README.md:89-90`).
- L6: that what-if writes no deployment record is DERIVED; the before and after resource lists matched (17 = 17).
- L7: the server-to-printer direction, the admin connection, the Relay roles per hybrid connection, the secret
  `azbridge-config` and the VM's read of it are not in this commit.
- L8: the rule set `default` already exists with Azure's defaults (`defaultAction Allow`, 0 IP rules), so the deploy
  is a Modify (MEASURED by the seat).
- L9: `RootManageSharedAccessKey` (Listen, Manage, Send) and key-based access stay; once the public endpoint is on, a
  holder of that key at the admitted address can use it. Named in the PR body; NOT named in the README (VERDICT m1).
- M1 (gate): the compiled template orders the rule set after the namespace (`dependsOn`, MEASURED in the seat's
  compiled `main.json`), so a single deploy turns the public endpoint on while the rule set still reads `Allow`, and
  leaves it so if the rule set's write fails (L2 is such a failure). S4 must set the rule set to deny first.
- Ask 5 (gate): no `disableLocalAuth` exists for `Microsoft.Relay/namespaces` in the Bicep CLI 0.48.1 type data at
  `2021-11-01` or `2024-01-01` (BCP037, MEASURED); key access is removed only by removing the authorization rule.
  Whether to do so before S4 opens the endpoint is the product owner's question.

## Checked by the gate (see VERDICT.md for the commands and controls)

- The five files against THE CHANGE (AFTER sha256 and `cmp` to the tool's re-run); no path outside `deploy/azure/`.
- The judge's code, and the real three answers re-judged in-process: green PASS, mAllow PASS, mAllow-as-green FAIL;
  16 planted mutations of the green answer (a second IP rule, `0.0.0.0/0`, `/32`, `/0`, `defaultAction Allow`, rule
  action Deny, trusted services on, a virtual network rule, an extra Create row, failed status: each FAIL; four shapes
  the judge does not see: VERDICT m2).
- No lab value in any added line or the message: the address (full, three octets, the masked form, last three octets,
  first two), the tenant, subscription and app ids, the name prefix, the three hybrid connection names, the zone, the
  lab LAN prefix: 0 each; planted control fired; `git grep` of the address and its first three octets over the head
  tree rc 1.
- The branch's push run: `HOSTED edcf9e33...: PASS` at 3530 / 903 / 32 / 33 (control 3531 FAIL 4).
