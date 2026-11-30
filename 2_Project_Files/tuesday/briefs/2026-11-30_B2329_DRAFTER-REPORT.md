# B2329 drafter report (Tuesday s348; commission: the kit for plan B2327 step S3)

Drafter: an in-session agent on claude-opus-5-5. Clocks by `date`: 15:39:09 to about 16:02 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2329/` (`ev/` = every print cited, `base/` = files read by GET at main, `sim/` = main's tarball as a scratch repository (tree `9af704d2...`, equal to the origin's), `applycheck/` = THE CHANGE applied and committed there (never pushed), `build/` = the compiled templates, `deb/` = the azbridge package extracted for reading, `lane-sim/` = the tool's end-to-end build, `mutants/`, `_quarantine/` = superseded prints, among them a first sidecar draft that used the kit's own claim list as evidence, set aside).

## Files
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2329_SEAT-X141_oxpd2-s3-relay-lab-rule.md` (unstamped: 9 slots, S1 to S8 and the last line; a `.pre-stamp` copy beside it)
- Sidecar: the same path plus `.measured`: `stamp_check.py` printed `145 claims, 145 measured, 0 not measured`, rc 0 (72 lines a count over a named evidence file, 17 hand-written measurement lines, 56 the SPECIFIES line for forms the seat's own run prints)
- Tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s348/d2329/seat-tools/`: `apply2329.py` (the frozen edit, sha256 `26f61c8f...d299`, `--selftest` `SELFTEST: 9 of 9 PASS`), `wi2329.py` (egress, build, gate, the read-only az entries, the judge; sha256 `4d51f6c93bf6a04e75892cba7f2db2a84209ebcdd30fd257aecf03abc067f5fa`, `--selftest` `SELFTEST: 49 of 49 PASS`, `list` `LIST: 9 entries, 0 write verbs`), `commit-message.txt`, and byte copies of kit B2324's `hosted3.py`, `clone.py`, `words.py`, `run_step.py`. **Ten mutants each made a selftest FAIL** (`ev/mutants.txt`: 4, 2, 3, 1, 5, 2, 4 (the argv fix reverted), 1, 1, 1 FAIL lines).

## STARTABLE: YES, once stamped
Its Steps 0 to 4 (clone, the edit, the repository's rules, the offline proof) need nothing that is missing and may run now, beside X140. Its Step 5 (the what-if) waits, by the tool's own gate, until X140's STATUS ends and no az process runs (up to 120 minutes, then a STOP). No product-owner action. A$0.

## What it changes
Five paths under `deploy/azure/**`, one commit on `b2329/x141-relay-lab-rule` from main `cac36555`:
- `main.bicep`: the namespace's `publicNetworkAccess` goes from `Disabled` to `Enabled`. One new parameter, `relayAllowedIpAddress` (no default). One new resource, `networkRuleSets/default`: default action `Deny`, trusted services off, ONE IP rule from the parameter. The private endpoint is kept.
- `README.md`: the namespace bullet, the parameters sentence, how a change to the deployed group is checked, the design-change line, and a section "The lab connector".
- Three new files in `site/azbridge/`: a README, `server.azbridge.yml` (the VM: the relay to `127.0.0.1:443`) and `lab.azbridge.yml` (this Mac: `@LAB_CONNECTOR_ADDRESS@:443` to the relay). Printer-to-server only, IPv4, placeholders only, no key.

MEASURED, offline:
- Bicep 0.48.1 compiles BASE to `850c87ca...` (the deployed template) and the change to `fba3d05f...`, each with 0 warnings and lint rc 0.
- The compiled diff is exactly 13 leaves: the template hash, the new parameter, the new rule set, and the namespace's one property.
- `RULES: clean (903 files)`, `Ran 117 tests` `OK`, `WORDS: clean`, and gitleaks clean after a control.
- The tree is `bc65e275...`.

## Model and gate (fleet/specs/model-routing.md)
- Seat: **Opus**, claude-opus-5-5. Rows **C3** (line 93, a security design surface: Opus 1st, Sonnet no) and **C6** (line 96, a deploy's template: Opus 1st). The project binds every agent to the newest Opus (`OXPd_2/CLAUDE.md:7`).
- Gate: **G1** (line 108). There is one Opus read of the commit and the three judge outputs.

## STOP-CLASS questions (each with a default)
1. **Q2: the azbridge direction.** Default a: printer-to-server only, which is the first test's direction. Server-to-printer (`-T` to the M577's 443, 7627 and 631) and the admin connection come in a later kit.
2. **Q3: the what-if waits for X140.** The two seats share the agent login's state folder. X140 logs out at its end, and it refuses its Azure steps while another az process runs.
   - Default a: the seat waits up to 120 minutes, and nothing is pushed before the what-if.
   - Alternative b: no what-if here. The push comes after the offline proof, and the what-if moves to S4's kit.
3. Q1 is Tuesday's decision (option a) and is restated at the stamp. It is not open.

Not STOP-class: Q4 (placeholders, not the deployed names), Q5 (G1), Q6 (names and window).

## What the drafter ran (and did not)
- Ran:
  - `gh api -X GET` only: main, pull requests, refs, the tarball, and `hosted3.py` over main's run (`PASS` at 3530/900; the control at 3531 printed `FAIL 4`).
  - `dig` of this host's public address (OpenDNS and Google agreed: one global IPv4 address, kept only in `ev/egress.txt` and the scratch lane, and masked in every text) and of the namespace's public name (no AAAA).
  - `bsdtar` and `strings` over a scratch extraction of seat X132's azbridge package.
  - The Bicep CLI, `repo_rules.py`, `build/tests`, `words.py`, gitleaks, and the two tools' selftests and mutants.
- Did NOT run: any az command against Azure, any login, or any write in the project, GitHub, Azure, Jira, the board or mail. Nothing under `3_Access_Keys/` or `4_Credentials/` was opened, listed or hashed. `GH_CONFIG_DIR` was used as an environment value only. The tool holds the login file's path as a constant and never opened it here.

## Fence deviation (disclosed)
- At about 15:45 one Bash call ran `az version --output json` to look at the installed CLI's version (it printed `2.92.0`). It is a local command: no login, no Azure call, no state folder named. But the commission said "No `az` at all". Nothing else from az was run.

## What I could not measure (named in the kit as limits)
- That azbridge reads these YAML keys as written, and that it signs in by Entra when no key is given. Both are DERIVED from the package's sample and assembly names (L1).
- Whether Azure stores the bare address or `/32` as `ipMask`. The judge requires the bare address, so a `/32` is a STOP (L2).
- That the private endpoint's traffic bypasses the namespace's IP rule (L4). This is the design's reading of Microsoft's pages, RELAYED. If it is wrong, the VM's listener is refused after S4.
- The namespace's current `networkRuleSets/default`. No one has read it; the seat reads it at Step 5.
- What-if's post-deploy answer for the server's resources. The judge is a difference judge for that reason (D5).
- Whether the lab's WAN address is dynamic (L5).
- Whether macOS lets azbridge bind port 443 on the LAN address unprivileged. That is S4's.
- That two what-if calls a minute apart answer identically on untouched rows (L6 territory). If they do not, the judge FAILs, which is a STOP rather than a false pass.

## For Tuesday at the stamp
- S3 must state X140's last line, and that no other agent-login seat starts while X141's Step 5 runs.
- S4 (the connector deploy) is not drafted. It deploys this template, so it comes after this lane lands. It never runs beside X140 or beside X141's Step 5.

## Revision 16:05 (Tuesday's message: the login secret on argv, found by gate B2330 on az2328.py)
- **The fix:** `wi2329.py` `login` no longer passes `--password`. It runs `az login --service-principal --username <appId> --tenant <tenant> --output json` under a pseudo-terminal (`pty.fork`) and writes the secret, read in-process from the login file, to az's own `Password:` prompt. The secret is on no argv, and the tool refuses if it is in any environment value.
- **The az mechanism relied on** (`az login --help`, CLI 2.92.0, run locally with a scratch `AZURE_CONFIG_DIR` in `<d>/azhelp-cfg`, no login, `ev/az-login-help.txt`): `--password -p : User password or service principal secret. Will prompt if not given.` The installed source shows that the prompt needs a terminal (`ev/az-prompt-source.txt`):
  - `profile/custom.py:193`: `password = prompt_pass('Password: ')`.
  - `:195`: `raise CLIError('Please specify both username and password in non-interactive mode.')`.
  - `knack/prompting.py:26`: `if not sys.stdin.isatty():`.
  - `:58`: `getpass.getpass(msg)`.
  - So a pipe would not work and a pseudo-terminal is needed. No flag was invented. The help names no environment variable for the secret, and `--certificate` would need a new credential on the service principal, so the prompt is the only documented route without a credential change.
- **Red proof:** a new selftest case reads every argv the tool spawned (all calls now go through `spawn` and `run_with_tty_secret`, which record them). The stub az exits 3 on any `--password` and prints the digest of what it read at its prompt. Mutant m7 (the old argv line put back) FAILED 4 cases: login rc 0, the secret on no argv, the prompt digest, and the masking. The fixed tool passes `SELFTEST: 49 of 49 PASS`, and the end-to-end build re-ran OK (`ev/wi-build-e2e-2.txt`).
- **Not measured:** the real az's prompt under a pseudo-terminal. The stub uses Python's `getpass`, which knack calls too. A missing prompt is a named STOP in the kit's Step 5. The secret still passes through the pseudo-terminal and az's own process memory, as with any prompt.
- **Fence:** this revision ran `az login --help` locally, at Tuesday's instruction. Nothing was opened under `3_Access_Keys/` or `4_Credentials/`.
