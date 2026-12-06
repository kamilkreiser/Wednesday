STARTABLE: NO for kit B2717A until the deploy tool `vm2717.py` is built and stamped (Q-2); kit B2717B is startable after its stamp and X307's `KEY MADE` line.

# B2717 DRAFTER REPORT: M577 panel-key enrolment and the STEP2 sheet

Drafted 2026-12-06 by a read-only drafter (Opus) for Tuesday s453. My first `date` printed 13:49:50 AEDT. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s453/d2717/` (`<d>`).

## BLUF
- **READY-PATH: option (b), an operator procedure for this one printer, run by two seats with one tool re-cut.**
  - **X307 (kit B2717A):** makes the panel key. The key is kept in `3_Access_Keys/` and never printed. X307 then brings the VM from `1dd593c6` to main `c1226a92` and adds ONE compose member, `Suite__Devices__0__PanelKeySha256`. That is four Azure writes, in X237's shape.
  - **X308 (kit B2717B):** builds the lab at `c1226a92` and swaps the M577's button: it removes X228's GET button and registers a new `Datasec` button whose post string carries `panelkey=`. The existing writer does this with no code change: `--button-post`. X308 then brings up the azbridge path and dry-runs the STEP2 sheet by following its own steps, as the M577 sends them. It then holds the path for Kam.
- **The one blocker:** `vm2659.py` cannot be reused. Its OLD values, its Entra `cmp` and its lane are all pinned. A tool drafter (B2717T) must re-cut it as `vm2717.py`. The exact delta is in kit B2717A, THE TOOLS.
- **Time to "ready for Kam" (ESTIMATE):** about 2 h 45 min from the tool drafter's launch.
  - Tool about 60 to 75 min, stamps about 15.
  - X307 about 50 min. Part A about 15, upload and writes about 20, boot and reads about 15.
  - X308's lab build and button swap run beside X307. Its dry run takes about 15 min after X307 is READY.
  - If B2717T launches by 14:30, the earliest hour is about 17:15 AEDT.
- **Spend:** about A$0.01/month new (the blob). The device writes and the path cost A$0.

## CENSUS (each fact with its instrument)
| Fact | Value | Instrument |
|---|---|---|
| Identity | tenant `ec01829b-…`, subscription `a6b8fe11-…`, user login | `az account show` under OXPd's `4_Credentials/.azure`, 13:51:47 (MEASURED) |
| VM power | `PowerState/running`, `Standard_B2ls_v2`, no extensions | `az vm get-instance-view`, 13:51:55 (MEASURED) |
| VM code | `datasec-suite-server:1dd593c6d143` | X237 STATUS READY line (RELAYED) |
| No VM write since X237 | 0 events in `oxpd2-dev-rg` from 2026-12-05T12:41Z to 2026-12-06T03:00Z. Control: 12:32 to 12:34Z returned 12 | `az monitor activity-log list`, 13:52:33 (MEASURED) |
| Last deploy | X237 run-commands 12:28 to 12:40Z, `restart/action` 12:33Z on 2026-12-05 | activity log `--offset 20h`, 13:52:25 (MEASURED). Method from X237 STATUS (RELAYED) |
| Holds e373a5ee or later? | **No.** `1dd593c6...c1226a92` is ahead 18, behind 0. `e373a5ee...c1226a92` is ahead 1 | `gh api -X GET compare`, 13:52:48 (MEASURED) |
| Main | `c1226a9236227ce0a6a5dcdc3122cf72c40035db`, 0 open pull requests | `gh api -X GET`, 13:52:48 (MEASURED) |
| Packaging drift | 58 files changed, none under packaging/deploy, no csproj or lock file. `boot.sh` at `c1226a92` = `BOOT_PIN` `dcaece3c…` | gh compare files; `git show | shasum` (MEASURED) |
| Device table | `/etc/datasec-suite/compose.json`, six `Suite__Devices__0__*` members, 16 environment members, no PanelKeySha256. A value changes by a member-add run-command program plus a restart | X232 STATUS:393, X237 CMP (RELAYED) |
| Key rule | 43 base64url characters; SHA-256 of the ASCII key, compared in fixed time | `PanelSignIn.cs:197`, `:262`, `:267`; `PanelDevices.cs:151`-`:157` at `c1226a92` (MEASURED) |
| How the button was last written | X228: lab `oxpd1 write --write RegisterTopLevelButton` through `lab_run_env2.py` (admin password piped by name). Target `/panel/entry`, no post string, id `58ef5f78…` | X228 STATUS B1 (RELAYED) |
| Writer carries `panelkey=`? | **Yes, no code change.** `--button-post` (`Oxpd1Command.cs:409`, `:562`, `:676`; `Oxpd1Writer.cs:914`-`:916`) counts 3 at `c1226a92` and 1dd593c6, and 0 in X228's clone `1f21ed8` | `grep -c -F` (MEASURED; control `--button-id` 7) |
| Leak points | The dry run prints the envelope (`Oxpd1Command.cs:932`), so it must use a synthetic key. The executed run writes `oxpd1-client.log` (body content UNMEASURED). The key sits on the lab's argv for seconds | source read (MEASURED) |
| M577 macro rule | Format string POSTed as `application/x-www-form-urlencoded; charset=utf-8` with `OXPd.UIContextId`. A macro with no value expands empty | HP `common.xsd` 52-60, 315-326; `uiconfiguration.xsd` 358-363 (RELAYED, vendored) |
| Host accepts charset param, ignores UIContextId on entry | yes | `PanelRoutes.cs:758`-`:760`, `:69`-`:99` (MEASURED) |
| Serial | 1 element, 10 characters, sha256 prefix `f50ea2425e34`, never printed | in-process read of `.tools/b2044/logs/r03b-device-info-2004.out` (MEASURED) |
| Path pieces | AZB `be57da39…`, ROOT `650c9e06…`, lab certificate present, name resolves to 192.168.20.220, 2 IPv4 addresses, nothing on 443 | `shasum`, `test -e`, `dscacheutil`, `ifconfig`, `lsof`, 13:57 to 14:05 (MEASURED) |

## OPTIONS
| | (a) code lane for owed (d) | **(b) operator procedure (recommended)** | (c) one seat does all of (b) |
|---|---|---|---|
| What | The server makes the key, stores it under a secret name beside the admin password, and writes the button itself. Code, cells, gate, land, then deploy | The key is made in the seat (file only). Its hash goes into the VM compose. The existing lab writer puts the key into the button | Same as (b), serially in one pane |
| Touches | repo, VM, M577 | VM (4 writes), M577 (2 writes), Mac azbridge | same |
| A$ | about 0.01 | about 0.01 | about 0.01 |
| Admin credentials | yes, from the server's store | yes, X308 U1/B2 read by NAME inside `envsecret.py`/`lab_run_env2.py` | yes |
| To "ready for Kam" | 5 h or more, plus gate rounds (ESTIMATE) | about 2 h 45 min (ESTIMATE) | about 3 h 15 min. One context carries deploy, device and path |

## Q-QUESTIONS (defaults assumed in the kits)
- **Q-1 (STOP):** use path (b). Default: yes.
- **Q-2 (STOP):** a tool drafter B2717T builds `vm2717.py`. Default: yes. The other choice is hand-typed az writes, which are not allowed.
- **Q-3 (STOP):** who makes the key. Default: X307, Step 3.
- **Q-4 (STOP):** where the key lives. Default: `<project>/3_Access_Keys/oxpd2-m577-panel-key.txt`, mode 600.
- Q-5: a gate for X307. Default: none.
- **Q-6 (STOP):** the button swap. Default: unregister X228's `58ef5f78`, which closes its UNDO OWED. Then register a new `Datasec` button that carries the key. The new button stays.
- **Q-7 (STOP):** the hour. Default: dry run, close the path, then open it at the ANSWER-1 hour, for at most 45 min.
- Q-8: the probe's S4 GETs Microsoft's authorize page. Default: yes.
- Q-9: server logs. Default: none read.
- Q-10: the sheet's optional Part B (the X233 agent). Default: offered, not probed.

That is 10 Qs. **STOP-class: Q-1, Q-2, Q-3, Q-4, Q-6, Q-7.**

## THE STEP2 SHEET AND ITS DRY RUN
- **Sheet:** `2026-12-06_B2717_step2-sheet/step_sheet.md`. Part A has 5 steps: press "Datasec", Microsoft, apps, one app, done. Part B, the printer's own Sign In, is optional. It has "things you may meet" (item 383's idle timer, the busy page) and names every dry-run gap.
- **Dry run:** kit B2717B Step 8, by `probe_step2.py`.
  - It POSTs the M577's own body shape: empty token, the real serial, the real key, the charset content-type and a synthetic UIContextId.
  - Control N1: the same press without the key must get 400.
  - It then follows the 302 to Microsoft's page and checks for no AADSTS code.
- **THE GAPS are in kit B2717B and on the sheet:** the M577's token and serial expansion; its browser and its cookie across Microsoft; Kam's sign-in and the callback; the idle timer.

## WHAT I RAN / DID NOT
- **Ran:**
  - read verbs on files; git read verbs in the scratch shallow clone; `gh api -X GET` (commits, compare, pulls) under OXPd's `GH_CONFIG_DIR`.
  - **az read verbs** (`account show`, `vm get-instance-view`, `monitor activity-log list`) under OXPd's `AZURE_CONFIG_DIR`. The commission authorised these explicitly. DRAFTER_RULES fence 4 says "No az", so I am disclosing the conflict here; I made no write.
  - `shasum`, `lsof`, `pgrep`, `ifconfig`, `dscacheutil`, `tmux list-panes`.
  - An in-process read of the device-info file (serial length and hash prefix only).
  - Two tools I built in `<d>/seat-tools/`:
    - `panelkey_x308.py` (sha256 `77286381…`): `SELFTEST: 17 of 17 PASS`; its mutant control gives 14 of 17.
    - `probe_step2.py` (sha256 `9011269c…`): `13 of 13`; its mutant control gives 9 of 13.
    - Both selftests ran with `TMPDIR` set to `<d>/tmp`.
  - `stamp_check.py` on both kits: 54/54 and 42/42 measured, exit 0. Many sidecar lines are marked "reference literal" or "UNMEASURED (worded so)".
- **Not run:** no tunnel, listener, deploy, az write, printer call, HTTP to any host, or mail. Neither tool's network or lab path was run. The key was never made. `vm2717.py` does not exist. HPSM was not touched.
- **Outside the fences (disclosure):** the az reads above. Beyond my kits and this report, I wrote two `.measured` sidecars beside the kits.

## UNMEASURED
- The M577's expansion of an empty token and of its serial.
- Its handling of the 302 and the cookie.
- Whether `oxpd1-client.log` holds the request body.
- The envelope's exact escaping of the post string.
- The tool drafter's real time.
