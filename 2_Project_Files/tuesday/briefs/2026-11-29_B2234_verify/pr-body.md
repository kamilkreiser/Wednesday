## Why

The design gives every device callback a per-device secret, and on OXPd 1.x that secret is the network credentials of
the device's agent registration, which the device presents as HTTP Basic. Nothing checked an OXPd 1.x callback's caller
until now: the authentication agent endpoint answers any caller. This is the first slice of that check, built and tested
against fakes only. Every choice in it is the coordinator's: the credential lives in the agent host project (no new
project, no package, no reference); the carrier is HTTP Basic from the registration's `networkCredentials`, never the
server context id (which HP's demonstration page writes into the panel page); the form (a device key of 1 to 64 ASCII
letters, digits or hyphens; 43 base64url characters of 32 random bytes; only a SHA-256 kept; `Basic` in any letter case,
one space, padded standard base64 of at most 256 characters); one constant-time comparison per check and no cache; a
refusal of 401 with a fixed Sender fault and the challenge `Basic realm="oxpd1-agent"` for the host to send.

## What changed

8 files, all under `src/Datasec.Suite.Adapters.Oxpd1.Agents/` and `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/`
(7 added in the new `Callbacks/` folders; 1 changed: one doc line of `Oxpd1AuthenticationAgent.cs`, the status list of
`Oxpd1AgentReply.Status`, gains the 401). No project file, lock file or package changes.

- `Oxpd1CallbackCredentials.Issue`: checks the key, draws 32 bytes from `RandomNumberGenerator`, writes them as 43
  base64url characters, hands only their SHA-256 to the host's `IOxpd1CallbackHashStore` and returns the credential once
  (`IssuedOxpd1CallbackCredential`, whose `ToString` is a fixed mask).
- `TryVerify`: reads one Authorization value of the form above; the store is read only for a value of that form; exactly
  one `CryptographicOperations.FixedTimeEquals` per call, against a random value drawn once per instance when the value
  is not of the form or the device has nothing stored; true only for the device's current hash. A store failure
  propagates. `Forget` removes the device's hash.
- `Oxpd1CheckedAgentEndpoint.AnswerAsync`: the caller is checked before the body is touched or a handler is chosen. A
  refused caller gets 401, a fixed SOAP 1.2 Sender fault with no addressing header, and `Challenge` for the host's
  `WWW-Authenticate`; a passed caller is answered by the landed `Oxpd1AuthenticationAgentEndpoint` over the handler the
  host's factory gives for that device. A factory that gives null is an `InvalidOperationException`.
- The module README: what each member does, the rules, and the limits.

## What proves it

- Cells K01 to K12 (44 cases) against fakes: the agent test executable `Total: 95, Failed: 0` (51 landed cases
  unchanged); the whole solution `total: 2960`, `failed: 0`, `succeeded: 2956`, `skipped: 4`; `RULES: clean (832 files)`.
- Twelve mutants of the rules each turn their cells red and are undone byte-equal (12 of 12 MATCH).
- Every refused caller in the cells and in further probes reads no byte of the body and asks no handler.
- The branch's push run: linux, windows, secret-scan and rules green; the release guard counts unchanged (28 / 29).

## Named limits

- Against fakes only: whether an OXPd 1.x device sends the Basic value with its first call or only after a 401
  challenge, whether it pads the base64 (an unpadded value is refused here), and what it does with a 401, are not
  measured. Every Authorization value in the cells is an assumption of the cell that builds it.
- The bare `Oxpd1AuthenticationAgentEndpoint` still answers any caller: a host that wires it in place of the checked
  endpoint has no caller check. The host must wire `Oxpd1CheckedAgentEndpoint`, send its `Challenge` as
  `WWW-Authenticate` on a 401 and pass the request's one raw `Authorization` value before any build leaves the lab.
- A device key is matched by its exact text (another letter case is another device); a store that answers with no hash
  or a hash that is not 32 bytes is read as holding none; nothing takes a lock (a check racing an issue or a forget gets
  what the store returns); the password strings made while a value is read are not zeroed (the decoded bytes are).
- A passed caller is bound to its own device's handler, but the key is not yet bound to the call's server context id.
- The store is read on every check of a value of the form (no cache); whether a lookup for an unknown device costs the
  same as one for a known device is the host store's.
- Not built: the store over the server's secret store and its vault, the host wiring and its header, the registration
  that writes the credential to a device and rotates it, the same check in front of the accessories callback.

Nothing here ran against a device, a printer, a vault, a tenant, Azure or any Microsoft host, and no key, certificate or
secret was made or read but the cells' own random passwords at run time. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
