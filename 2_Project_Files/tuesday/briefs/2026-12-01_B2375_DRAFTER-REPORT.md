STARTABLE: YES (after Tuesday's stamp answers Q1 and Q2, both STOP-class; `stamp_check.py` rc 0, 84 claims, 84 measured)

# B2375 DRAFTER REPORT (in-session drafter, Opus, READ-ONLY): the TUNNEL kit, seat X159 (L1 by one TLS round trip through azbridge under the lab principal; an L14 probe from the server VM's public IP)

Drafted for Tuesday s353. Clocks by `date`: first `Tue  1 Dec 2026 01:28:46 AEDT` (scratch made), facts at `01:45:53`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s353/d2375/` (`seat-tools/` the three tool files; `scripts/real2375.py`, `mut2375.py`, `sidecar2375.py`; `mutants/`; `ev/` every print). No az, no login, no azbridge run, no Azure or Relay call, nothing opened under `3_Access_Keys/` or `4_Credentials/`, no `cd`, no delete, no write in the project, its lanes or GitHub.

Files written: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2375_SEAT-X159_oxpd2-tunnel-l1.md`, its sidecar `.measured` (84 lines), this report, and the scratch above.

## WHAT THE SEAT DOES
1. **envcheck, egress, ids** (no Azure). `egress` re-runs X142's two `dig` reads and needs both equal to the listed lab address. Exit 8 means `BLOCKED`.
2. **login (agent), the pre reads, `pre`.** The rule set must be equal to X149's post read, Enabled, and the server's `listenerCount` at least 1.
3. **Three tunnels, each one `tun2375.py tunnel` call:**
   - `tun-nocred`: no `AZURE_*` variables. Expected 0 bytes.
   - `tun-pos`: the lab principal through `-L 127.0.0.1:52375:lab-to-server`, one TLS ClientHello. Expected: a TLS record back.
   - `tun-scope`: the lab principal to `lab-admin`, which has no role row. Expected 0 bytes.

   Then `l1` judges all three.
4. **L14 probe.** `anon` sends one anonymous upgrade request from this Mac. `pip-show` reads the VM's public IP, which must not be the lab's. `vm-l14` sends the same request from the VM through one pinned run-command, sha256 `963ea9107546...`. `l14` then prints MEASURED, NOT SHOWN or FAIL.
5. **post reads and `state`** (unchanged since `pre`), then `result`, logout and `acct-after`.

**0 Azure writes. The endpoint stays as gate B2366 recorded it.**

## EXTERNAL FACTS THE KIT RELIES ON

**MEASURED by me** (instrument in brackets):
- **The lab principal's local records:**
  - The key file `3_Access_Keys/oxpd2-lab-connector-x145.pem` is `-rw-------` [stat; never opened].
  - X145's lane `cred.json` ends `2026-12-30T09:15:11Z` [python json].
  - `app.json` appId is `81d0ea73-...`.
  - `scope.json` ends `/hybridconnections/lab-to-server`.
- **The azbridge binary:** `-rwxr--r--`, sha256 `be57da39...6cb` [ls, shasum], equal to X150's `unpack.json`.
- **Its help text** (X150's saved printout, read): it lists `-L|--local-forward <LOCAL_FORWARD>`, `[hostname:]port[/port_name]:relay_name`, `-e|--endpoint-uri` and `-o|--option`. The only credential options are key, signature and connection-string ones, and none is used.
- **This Mac:** `/usr/local/bin/az`, `/etc/azbridge` and the lanes `b2375`/`x159` are all absent [test -e rc 1; ls | grep -c 0]. No azbridge process is running [pgrep rc 1]. `/usr/bin/dig` is present.
- **The far end's configuration** (X143's lane copy, sha256 `77f4c9fe...`, 0 key-like lines): `RemoteForward lab-to-server -> 127.0.0.1:443`, with no PortName.
- **The endpoint as of X149's post reads** (in-process, `<d>/ev/realshape.txt`): `PRE: PASS`, listenerCount 1. The address was printed masked only; "address printed whole False".
- **The tool's read entries:** their command lines equal X149's saved `.cmd` files byte for byte (4 of 4 True).
- **The run-command script:** `bash -n` rc 0, 763 characters.
- **The X144 run-command answer shape:** parsed by `vm_message` (True).
- **The tool:** `tun2375.py` sha256 `3a64ac40...6c5f`.
  - `--selftest` printed `SELFTEST: 73 of 73 PASS` four times (`ev/selftest-0..3`).
  - `list`: `LIST: 17 entries (agent 17), 0 write entries, 9 refused entries, 0 write verbs in a read entry, 0 key verbs in any entry, 1 run-command script`.
  - `azprocs`: 0 of 1085.
  - Mutants: `MUTANTS: 18 made of 18, 18 made the selftest FAIL` (`ev/mutants.txt`). A first run (`ev/mutants-run1.txt`, folder moved to `_old_mutants_run1`) had 3 survivors (scope control bytes, tunnel without `pre`, `state` ignoring a changed sha); three selftest controls were added, then all 18 were red.
  - `open2363.py` and `dep2339.py` are byte-equal to their pins (`92ff9603...`, `d6b09c23...`).

**DERIVED, each checked against an answer an earlier seat saved** (ledger s335, s351):
- **Sign-in path.** azbridge's sender signs in by `DefaultAzureCredential`, which tries EnvironmentCredential first (`TcpLocalForwardBridge.cs:37-39`, `Host.cs:43,47`; Azure.Identity 1.14.2 `DefaultAzureCredential.cs:22`, `EnvironmentCredential.cs:32,110`).
  - Checked against: X146's saved journal. The same chain signed the server's listener in by managed identity (`RemoteForwardBridgeOnline`, listenerCount 1).
- **Bytes back mean the Relay was crossed.** Bytes reach the local socket only after the far end's `1,0,0` reply (`TcpLocalForwardBridge.cs:215-249`), so any byte back crossed the Relay.
  - Checked against: no saved answer exists (no sender ever ran). The kit's two 0-byte controls are the live check.
- **Port name.** A numeric port name selects the far end's single forwarder (`RemoteForwardBridge.cs:198-200`; `Config.cs:649`).
  - Checked against: X143's config text (one RemoteForward). Not run.
- **A non-lab vantage exists without new infrastructure.** The VM has a Standard public IP for outbound and an Internet-443 rule (template lines 3-4, rule `allow-out-internet-443`). Its own DNS answers the private endpoint.
  - Checked against: X146's saved `10.232.0.68:443` connection.
  - Checked against: X144's four saved run-command answers (the agent login may run read-only scripts, rc 0).
- **`lab-admin` exists.** Checked against: 4 saved X143 what-if files naming `hybridConnections/lab-admin`. It is RELAYED that it was deployed.
- **Spend A$0.** No resource and no write.

**NEVER RUN** (STOP-severity; first real answer at the seat):
- azbridge as a forwarder.
- EnvironmentCredential with this PEM (B2343's report already listed the key-then-certificate order as UNMEASURED).
- Whether the server answers TLS on 127.0.0.1:443 now.
- The Relay's answer to an anonymous upgrade request, from the lab address or from the VM.
- Cloudflare DNS over HTTPS from the VM.
- Every az entry of this tool against Azure.
- azbridge's log lines at `LogLevel:INFO` for a local forwarder (recorded, never judged).

## WHY THIS L14 FORM (commission item 1c)
**This Mac cannot present a non-lab address.** Its only egress is the listed address (X142's reads; the seat re-measures it). Doing so would need new infrastructure: a VPN, a container or a VM.

- **The cheapest honest form is the EXISTING server VM's public IP.** It costs A$0 and is one run-command under the agent login, inside `oxpd2-dev-rg`, which X144 already did four times.
- **What it compares:** the same anonymous request (no token, no key) answered for the lab address and for the VM's address.
- **How it is judged:**
  - MEASURED only if the VM gets 401 or 403 and the answer differs from the lab's.
  - NOT SHOWN, so L14 stays DERIVED, if the answers are equal, there is no answer, or DNS gave a private address.
  - FAIL and STOP on a 2xx or 101.
- **Alternatives (Q2):**
  - b: no probe.
  - c: a GitHub-hosted runner. That needs a workflow, which is a repository write under the PR rules, so it is a kit of its own.

## STAMP SLOTS (S1 to S9 and the last line, as four underscores)
S1 stamp, S2 base, S3 panes / ended lines / azprocs / pgrep azbridge / no other identity seat, S4 Q1-Q7 in words, S5 window, S6 port and model, S7 hard stop, S8 the three sha256s plus Tuesday's own selftest, S9 egress at the stamp (Tuesday's `dig` compared in-process, printed masked), last line READ-WHOLE-BY-TUESDAY.

## WHAT KAM WOULD HAVE TO DO
**Nothing for this kit.**
- Every step runs under the agent login inside `oxpd2-dev-rg` (grant line 24) or the lab principal on this Mac (X150's).
- No role, no spend, no tenant write.
- Only Kam can rule to close the endpoint (gate B2366 I4). This kit leaves it open, as the commission says.
- If `egress` prints exit 8 (this Mac's address changed), the seat is BLOCKED. A new address rule is a rule-set write, which is Tuesday's next kit, not this one.

## QUESTIONS FOR TUESDAY (defaults in the kit)
- **Q1 (STOP):** the L1 round trip and its controls.
- **Q2 (STOP):** the L14 form (the VM run-command).
- **Q3:** run the binary in place, by sha256.
- **Q4:** port 127.0.0.1:52375.
- **Q5:** G1 on Opus.
- **Q6:** the names.
- **Q7:** on an L1 FAIL, STOP with no re-run.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Lab address.** I read X142's parameter file and X149's `nrs-post.out` in-process only. The address printed masked (`157.211.44.x`), which is how X149's READY line already shows it.
- **Key file.** One `stat -f '%Sp'` of the lab key file (metadata) and one `ls | grep -c` of the name. It was never opened.
- **What the selftest and mutants started.** Stub azbridge processes (Python, loopback only, each ended by the tool) and a loopback stub far end.
  - They left `b2375-tun-selftest-*` temp folders (each holds a placeholder "key" text, not a key), plus one `b2375-real-*`. All are left in place, never deleted.
  - Mutant copies are under `<d>/mutants/`.
- **Two greps I started earlier went to the background.** One was a recursive grep of `.tools` for `RemoteForward`; the other a grep of the briefs folder for `B2327`. Both are read-only, and neither result is used.
- **The sidecar matches literals generically.** It is generated by `scripts/sidecar2375.py`: each line is a `grep -c -F` of the literal in a real file. 12 instruction-form literals are measured by their parts (the tool's usage line and its selftest case).
