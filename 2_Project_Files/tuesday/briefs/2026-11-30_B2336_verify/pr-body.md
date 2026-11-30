## Why

The lab connector (the lab's stand-in for the site connector, Microsoft's Azure Relay Bridge, azbridge) runs on the
lab's network, which has no private link to Azure. The Relay namespace allowed no public network access (its private
endpoint only), so the connector could not reach it.

## What changed (5 files: 2 modified, 3 added; one commit; all under `deploy/azure/`)

- `deploy/azure/main.bicep`: the namespace's `publicNetworkAccess` `Disabled` -> `Enabled`; one new parameter
  `relayAllowedIpAddress` (string, no default); one new resource, the namespace's network rule set `default`
  (`publicNetworkAccess` `Enabled`, `defaultAction` `Deny`, `trustedServiceAccessEnabled` `false`, one IP rule:
  `ipMask` = the parameter, `action` `Allow`; no virtual network rule); the header and namespace comments. The private
  endpoint, its private DNS zone and every other resource are unchanged.
- `deploy/azure/README.md`: the namespace bullet, the parameters sentence (the admitted address lives in the
  deployment's parameters file), one paragraph on how a change to the deployed group is checked (two what-if calls,
  before and after, that must differ exactly by the change), a design-change line under "Known differences", and a
  section "The lab connector".
- `deploy/azure/site/azbridge/`: `README.md`, `server.azbridge.yml` (the server VM: the printer-to-server hybrid
  connection to the server's HTTPS port on the VM's loopback address) and `lab.azbridge.yml` (the lab host: one
  address of that host, port 443, to the same hybrid connection). Both IPv4 only. Three placeholders
  (`@RELAY_NAMESPACE@`, `@SERVER_CONNECTION@`, `@LAB_CONNECTOR_ADDRESS@`); no key, no connection string, no
  shared access signature, no lab address, no deployed name.

## What proves it

- The Bicep CLI (0.48.1) compiles the file before the change to the template the group was deployed from and the file
  after it with 0 warnings; the two compiled templates differ by the new parameter, the new rule set and the
  namespace's `publicNetworkAccess`, and nothing else.
- Two read-only what-if calls against the deployed group, with the same parameters, before and after the change: every
  resource but the namespace and its rule set reads the same in both answers; the namespace gains exactly one property
  change (`publicNetworkAccess` `Disabled` -> `Enabled`); the rule set reads `Modify` to the four values above with
  exactly one IP rule. A control template with `defaultAction` `Allow` is told apart from it. The group's resource list
  is the same before and after the calls.
- No address of the lab, no deployed name and no key in any added line or in the message (scans with planted
  controls); gitleaks: no leaks.
- The branch's push checks: `total: 3530` and `failed: 0` on Linux and Windows, `RULES: clean (903 files)`, the
  secret scan clean.

## Named limits

- Nothing here is deployed. In the compiled template the rule set depends on the namespace, so a deployment applies
  the namespace's `publicNetworkAccess` `Enabled` before the rule set; the rule set the namespace holds today allows
  by default with no IP rule. The deployment has to set the rule set to deny first; that order is not in this change.
- Whether Azure stores `ipMask` as the bare address or with `/32` is not measured.
- IPv4 only. The lab's address may change; the connector is then refused until the parameter is updated and the
  template is deployed again. The one admitted address is that of every host behind the lab's network address
  translation.
- That the private endpoint's traffic is not filtered by the IP rules is not measured here.
- How azbridge signs in when no key is given, and whether it reads these files as written, is not measured.
- The namespace keeps the shared access rule Azure creates with it (`RootManageSharedAccessKey`; Listen, Manage and
  Send) and key-based access: once the public endpoint is on, a holder of that key at the admitted address can use it.
- Not built: the server-to-printer direction, the admin connection, the Relay roles per hybrid connection, the
  vault secret `azbridge-config` and the VM's read of it.

## The workflow

Nothing is deployed by merging. The repository's only workflow is `.github/workflows/ci.yml` (blob `41525e77`, the
same blob at main), read at the head, lines 1 to 222: it runs on `push`, `pull_request` and `workflow_dispatch`
(lines 3 to 9) with `contents: read` (lines 11 to 12); its jobs build, test, publish into the runner's own folder and
build a local container image (`linux`, lines 24 to 53), do the same less the image on Windows (`windows`, 55 to 82),
scan for secrets (`secret-scan`, 84 to 199) and run the repository rules (`rules`, 201 to 222). No line names Azure,
Bicep or a deployment.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
