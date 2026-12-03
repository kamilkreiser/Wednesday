From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail, nothing on the board: Tuesday posts). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Anything the product owner must do or decide is a line `NEEDS KAM: <one sentence>` in STATUS; Tuesday cards it; you never message him.** **Other seats share this machine: a STATUS, a lane folder or an `owner.txt` naming another B-number or seat is NOT yours; read it as a claim only, never write it.** Every file, folder, blob and label of yours carries `X226`, `x226` or `b2547a`. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit; scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2547`); **DERIVED** = source text or arithmetic, not run; **RELAYED** = read in a record, another kit or a seat's STATUS, not re-checked; **UNMEASURED** = nobody has; **PREDICTED** = what this kit expects, never run; **NEVER RUN** = every Azure step of this kit (no route below has ever run against this VM): a FAIL you can trace to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend. Drafted 2026-12-03 by a read-only drafter (Opus) for Tuesday s371 (commission B2547, D1, with its ADDENDUM-1); the drafter's first `date` printed `Thu  3 Dec 2026 15:59:36 AEDT`. **What the drafter RAN:** `gh api -X GET` on the OXPd origin (main, the tree, `deploy/**`, `packaging/linux/**`, five server files, `compare ca735b72...7618be4a`); local reads of seat X129's lane (`deploy.parameters.json` printed with every key-, secret- and password-named value masked, `UNDO.md`), the records, the tools' headers; `shasum`, `grep`, `awk`, `ipconfig`, `lsof`. **The drafter ran NO az command, no login, no docker, no build, and wrote nothing in the project folder.**

# BRIEF B2547A | SEAT-X226: OXPd D1, THE MOCK CLIENT'S SERVER VM BROUGHT TO MAIN: (A) THE SERVER IMAGE BUILT FROM MAIN AT THE STAMP AND SAVED WITH THE SAME POSTGRESQL IMAGE AS A NEW TARBALL (NO AZURE); (B) BY THE OXPd AGENT LOGIN INSIDE `oxpd2-dev-rg`: ONE BLOB UPLOAD (NEW NAME, NO OVERWRITE), ONE RUN-COMMAND THAT BACKS UP AND REPLACES THE BOOT SCRIPT WITH MAIN'S AND THREE KEYS OF THE BOOT ENV, ONE VM RESTART, THE BOOT AND THE LISTENER MEASURED, AND ONE DNS A RECORD `printsuite` -> THE LAB MAC FOR THE PRINTER CHAIN. NO VM RE-CREATE, NO TEMPLATE DEPLOY, NO DELETE, NO ROLE, NO SECRET WRITE, NO REPOSITORY WRITE, NO PRINTER.

**STARTABLE: NO until (1) the tool `vm2547.py` exists with a passing selftest (THE TOOL: NOT BUILT by this drafter; Q1) and (2) Tuesday stamps.** Part A needs no tool beyond THE TOOLS and may start on the stamp alone (Q2).

**Purpose (RELAYED, commission B2547 and analyst B2545 section 3 row D1):** the VM `oxpd2-mock-vm-server` runs the server image `datasec-suite-server:ca735b72b521` (seat X129's `deploy.parameters.json` key `serverImage`, MEASURED by the drafter's masked print) and the boot script of main `ca735b72` (C-151, RELAYED); pull request 96's boot fix is NOT deployed (BACKLOG item 236, C-163, RELAYED), so the next VM boot brings back the stale azbridge process (C-160). Main is now `7618be4a72fc65490a870514d7034c66f4e7b256` (MEASURED `gh api git/ref/heads/main` 16:04): `compare ca735b72...7618be4a` reads ahead 64 and, under `packaging/` and `deploy/`, only `packaging/linux/boot.sh`, `packaging/linux/README.md` and five `deploy/azure/**` files (MEASURED); `packaging/linux/compose.json`, `cloud-init.yaml` and `backup.sh` are unchanged (DERIVED: not in that list). D3 (kit B2547C) needs the server's OXPd 1.x agent route (`src/Datasec.Suite.Server/Oxpd1/AgentRoute.cs:23`, `Path = "/oxpd1/agents/authentication"`, MEASURED by `grep -n` at main), which landed after `ca735b72` (PRs 77 and 90, RELAYED from B2545 section 2). D2 (kit B2547B) needs the printer to resolve `printsuite.mock.datasec-rd.com`.

## WHY THIS ROUTE (D-decisions; each Tuesday's default and a Question at the stamp)
- **D1: no template deploy.** The boot env (`SUITE_IMAGE_BLOB`, `SUITE_IMAGE_SHA256`, `SUITE_SERVER_IMAGE`: `deploy/azure/main.bicep:413` to `:415`) and the boot script reach the VM only as custom data (`main.bicep:539` `customData: base64(cloudInit)`, MEASURED by `grep -n`). Azure documents custom data as set when a VM is provisioned; whether an incremental deploy that changes it on the existing VM is refused or ignored is **UNMEASURED** (the drafter's reading of Microsoft's documentation from memory, not read in this session). So the route is a run-command that replaces the two files on the VM (default **a**), never a redeploy. **b** (the alternative): a new VM by the template (needs the existing VM deleted first: a delete is never this seat's; it would need Tuesday's own kit and word).
- **D2: a new blob name** `suite-images-<sha12>.tar` (`<sha12>` = the first 12 hex of BASE), never `suite-images.tar` again and never `--overwrite`: seat X129's blob stays as the way back.
- **D3: the drift is named, not hidden.** After this kit the VM's custom data still holds main `ca735b72`'s boot text; a reimage or re-create would bring that back. STATUS's FOR RECORDS says so (a named limit owed to the records).
- **D4: the DNS record.** One A record `printsuite` in the public zone `mock.datasec-rd.com` (in `oxpd2-dev-rg`; zone name from X129's parameters key `publicDnsZoneName`, MEASURED) pointing at the lab Mac's printer-network address `<mac>` (`ipconfig getifaddr en0` printed `192.168.20.220` at drafting, MEASURED 16:04), TTL 300. Why: the printer must resolve the name the server's certificate carries (C-155: a server certificate for `printsuite.mock.datasec-rd.com`, RELAYED, `CLARIFICATIONS.md:2164`), and the lab's azbridge listens at `<mac>` (`deploy/azure/site/azbridge/README.md:9` to `:10`: "listens on one address of that host, port 443, where the server name resolves on the lab's network", MEASURED). Named limit: a public DNS name then answers a private RFC 1918 address (no service is reachable from outside; the address is disclosed). Whether the registrar's delegation of `mock.datasec-rd.com` answers: UNMEASURED by the drafter (CL:1812 RELAYED: his name-server records were saved at the registrar); Step 12 measures it.

## THE AUTHORITY (quoted)
- **The product owner, live board 2026-12-03 15:59:23, verbatim:** "you have the authority to spin up any resource necessary for OXPd development and testing in an emulated client environment" (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md:9`, MEASURED by `grep -n -F '15:59'`; its scope column: "by the OXPd project's OWN identity and AZURE_CONFIG_DIR (az account show before every az call; an authorization error is reported, never worked round). Each new resource and its cost is posted on the live board as it happens. NOT covered: production, any real customer, another client's tenant, any other Datasec environment, anything HP sees").
- **The 2026-11-24 group grant** (same file line 26, MEASURED): "OXPd agents may create services and VMs in Azure resource group `oxpd2-dev-rg` (subscription a6b8fe11, tenant ec01829b, HPSM-POC's directory), with full control inside that group"; "Boundary proof first".
- **The project's rules** (`<project>/CLAUDE.md`, MEASURED by `grep -n -F oxpd2-dev-rg`: lines 59, 60, 62): no `az` command without a brief that quotes his word (this section); the agent login only (`4_Credentials/.azure-oxpd2-sp`), never his sign-in.
- **Workspace hard rule 4** (`/Volumes/Datasec_DEV/CLAUDE.md`): confirm the tenant before any `az` command; an authorization error is the boundary working: report it, never work around it, never request broader rights. **Note for Tuesday (not the seat's to settle):** that rule's list of Datasec environments does not name tenant `ec01829b` or subscription `a6b8fe11`; the project's own records do (X112 STATUS line 33, RELAYED via kit B2278 r2 BLUF 2). The seat checks against the project's records; Stamp S1 re-prints the grant row.

## IDENTITY (Step 0 of Part B; a mismatch is a STOP, nothing sent)
`AZURE_CONFIG_DIR='<project>/4_Credentials/.azure-oxpd2-sp'` only (the agent login; the product owner's folder `<project>/4_Credentials/.azure` is never used). Before EVERY az call (the tool does it): `az account show` must print tenant `ec01829b-fdcb-4503-9834-eb2ffbd99169`, subscription `a6b8fe11-d1b5-4293-8727-b34aba08a705` (both pinned in `dep2339.py`, MEASURED by `grep -n`) and `user.type` `servicePrincipal` with the login file's appId (compared in-process, never printed). Any other value, or `Please run 'az login'` after the tool's login: `STOPPED: NEEDS TUESDAY identity mismatch: <field>`. An `AuthorizationFailed` on any write: copy it whole, log out, `STOPPED: NEEDS TUESDAY authorization refused at <label>`; never a retry under another identity.

## THE COST (A$ a month; marked ESTIMATE where not read)
| Item | A$/month | Instrument |
|---|---|---|
| Blob `images/suite-images-<sha12>.tar` (about 0.28 GB: X129's tarball `277564928` bytes, RELAYED from kit B2278 r2 line 114) | about 0.01 | ESTIMATE: Hot LRS 0.0284 per GB-month (RELAYED, kit B2278 r2 THE SPEND, from Microsoft's retail price API at that kit's drafting) |
| A record `printsuite` in the existing zone | about 0 | ESTIMATE: Azure DNS bills per zone and per query; the zone exists (A$0.71, RELAYED B2278 r2); a record has no own meter (DERIVED, not read) |
| run-command, restart | 0 | DERIVED: no meter |
| **New in this kit** | **about A$0.01** | the environment about A$116.29 a month (RELAYED A$116.28, seat X159 READY line) |
The 15:59:23 grant covers spend for this environment; the old A$120 ceiling is Tuesday's reading of the 2026-11-27 row and is not exceeded.

## PART A: THE ARTEFACT (no Azure; THE TOOLS only)
Form: kit B2281 (seat X132, READY 2026-11-30), RELAYED: BLUF 2 and 3 of that kit (`linux/amd64` by `--platform`; the pipeline's own publish line through the project-local SDK behind `heavy.py`).
- A1. `python3 -I '<lane>/gate/clone.py' '<lane>/clone' draft`; `git -C '<lane>/clone' rev-parse HEAD` = Stamp S2 (else `STOPPED: NEEDS TUESDAY main moved: <sha>`).
- A2. Print `.github/workflows/ci.yml` lines naming `dotnet publish`, `release_guard.py` and `docker build` (`/usr/bin/grep -n -i -E 'dotnet publish|release_guard|docker build' ...`; at main `7618be4a` the linux job's are `:79`, `:81`, `:83`, and `:85`/`:87` the `SuiteEdition=oxpd1` publish and guard, MEASURED by `grep -n`); run the `:79` publish line (the full edition, which `packaging/linux/Dockerfile:6` `COPY out/linux/ ./` takes, MEASURED; Q6) THROUGH heavy: `python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2547A seat X226' x-publish '<lane>/clone' CI=true -- dotnet publish src/Datasec.Suite.Server -c Release -r linux-x64 --self-contained false -o out/linux -p:NuGetAudit=false` (one background call waited on to its end; rc 0; a restore error that is not NU1900 is a STOP); then `python3 -I '<lane>/clone/build/release_guard.py' '<lane>/clone/out/linux'` (rc 0).
- A3. `docker build --platform linux/amd64 -f '<lane>/clone/packaging/linux/Dockerfile' -t 'datasec-suite-server:<sha12>' '<lane>/clone'` (rc 0). The base image is the Dockerfile's digest: if `docker image inspect` of it fails, the build pulls it by digest (the one download, B2281's P1 precedent).
- A4. The PostgreSQL image: `docker image inspect datasec-suite-postgres:16-ce8115080264` (X129's `postgresImage`, MEASURED); absent: `docker load -i '<project>/.tools/b2281-x132/out/suite-images.tar'` (no download; it also loads the old server tag, harmless). Then `docker save -o '<lane>/out/suite-images-<sha12>.tar' 'datasec-suite-server:<sha12>' 'datasec-suite-postgres:16-ce8115080264'`; `shasum -a 256` and `stat -f %z` of it into STATUS (`<IMGSHA>`, `<IMGBYTES>`).
- A5. `git -C '<lane>/clone' show HEAD:packaging/linux/boot.sh > '<lane>/out/boot.sh'`; its `git hash-object` equals `git -C '<lane>/clone' rev-parse HEAD:packaging/linux/boot.sh` (print both); `shasum -a 256` (`<BOOTSHA>`); `/usr/bin/grep -c -F 'restart' '<lane>/out/boot.sh'` at least 1 (main `7618be4a`'s prints 2, MEASURED); control: the same count over `<project>/.tools/b2278-x129/clone/packaging/linux/boot.sh` (the old script, `ca735b72`) prints 0 (MEASURED) and its `shasum -a 256` begins `8d6878ebb566089a` against main's `dcaece3cbaf7e772` (MEASURED: they must differ).

## PART B: AZURE (agent login, through `vm2547.py` only; every call ONE Bash call naming an ENTRY)
**THE TOOL (NOT BUILT; Q1).** `vm2547.py` holds a closed list and nothing else, built on `dep2339.py` (sha256 `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40`, MEASURED in `fleet/state/s350/d2344f/seat-tools/` and `s354/d2383E/seat-tools/`, equal) loaded by pin for its pseudo-terminal login (the secret never on argv), `identity_ok`, `save` (masks), `env_for`, `atomic_write`, as `rst2344.py` was. Its own lane `<project>/.tools/b2547a-x226`, its own ledger (each write once). **Reads:** `account-show`; `roles-rg`; `outside` (the boundary probe, refused as required, as B2278 Step 4); `vm-iv` (instance view: `PowerState/running`); `blob-list` (container `images`); `hyco-show` (`lab-to-server`: `listenerCount`); `dns-list` (record sets of `mock.datasec-rd.com`); run-command reads `j1` (the boot unit's journal of this boot), `j5` (compose ps and `docker image ls --format '{{.Repository}}:{{.Tag}}'`), `jh` (`curl -sS --max-time 10 --cacert <root PEM written from the script's own text> --resolve printsuite.mock.datasec-rd.com:443:127.0.0.1 https://printsuite.mock.datasec-rd.com/health`), `jf` (sha256 of `/usr/local/sbin/datasec-suite-boot` and the three keys of `/etc/datasec-suite/boot.env`, never another key's value), `jz` (`systemctl show -p ActiveEnterTimestamp,MainPID azbridge.service` and the config file's mtime). **Writes (each once):** `up-img` (`az storage blob upload --auth-mode login --account-name oxpd2mocksrvbkp --container-name images --name suite-images-<sha12>.tar --file <lane>/out/... ` with NO `--overwrite`; the tool hashes the file against Part A's `<IMGSHA>` first); `upd` (ONE run-command whose script, pinned by sha256 in the tool, (1) checks `jf`'s before values, (2) copies both files to `/var/lib/datasec-suite/backups/x226/` (mode 0600, root), (3) writes the new boot script from base64 in the script with `<BOOTSHA>` checked before it is moved into place (0700 root), (4) rewrites ONLY `SUITE_IMAGE_BLOB`, `SUITE_IMAGE_SHA256`, `SUITE_SERVER_IMAGE` in `boot.env` by a temp file and `mv`, (5) prints `jf` after; nothing else); `restart` (`az vm restart`, once); `dns-a` (`az network dns record-set a add-record --resource-group oxpd2-dev-rg --zone-name mock.datasec-rd.com --record-set-name printsuite --ipv4-address <mac> --ttl 300`, once; refused if `dns-list` shows a `printsuite` set already). Tool selftest against a stub az, mutants (no identity check, no pin on `upd`, overwrite allowed, second write allowed) each FAIL it. **Every az write of the kit is in that list; any other az verb is refused by the tool.**

## THE WORK
0. **Step 0 and STATUS-NOW.** REFUSE checks FIRST. `cp -n` this kit to `<project>/1_Project_Definition/Briefs/2026-12-03_B2547A_X226_BRIEF.md`, `cmp`, sha256, `/usr/bin/grep -c -E '_''_''_''_'` prints 0 (control: `STAMPED` at least 1). STATUS `<project>/1_Project_Definition/Briefs/2026-12-03_B2547A_X226_STATUS.md`: FIRST line `PROGRESS B2547A-X226: PENDING`, written within 5 minutes; `date`; Stamp S3's answers copied in their words; target READY = Step 0 + 180 minutes; HARD STOP = Stamp S6. A `WORKING:` line LAST after each step. STATUS built whole, written to a temp file beside it and `os.replace`d.
1. **PRIOR-WORK CHECK.** `/usr/bin/grep -c -i -F` of `suite-images-`, `B2547A`, `X226`, `printsuite` over `<project>/5_Project_History/history.md`, `BACKLOG.md`, `CLARIFICATIONS.md`, each with control `OXPd` (at least 1); print every hit by `grep -n`. A line saying the VM was moved past `ca735b72` or a `printsuite` record exists: STOP. Also `<lane>` absent (or a HANDOVER names it).
2. **THE TOOLS** copied `cp -n` one per call into `<lane>/gate/`, sha256 against Stamp S8: `clone.py` `6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62`, `heavy.py` `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28` (both from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s358/d2422A/seat-tools/`, MEASURED), `dep2339.py` (above), `vm2547.py` (S8). `<project>/.tools/dotnet/dotnet --version` prints `10.0.404` (RELAYED, kit B2532A line 68). `docker info` rc 0.
3. **Part A**, A1 to A5.
4. **Login and boundary.** `vm2547.py ids`, `gate`, `login`; `run agent <lane> acct-1 account-show` (`IDENTITY: PASS`); `roles roles-rg`; `outside outside` (`BOUNDARY: REFUSED AS REQUIRED`).
5. **Before (reads):** `vm-iv` (running), `blob-list` (PREDICTED rows `suite-images.tar` `277564928` and `azbridge.deb` `25461876`, RELAYED; a `suite-images-<sha12>.tar` already there: STOP), `hyco-show` (record `listenerCount`), `dns-list` (no `printsuite`), `jf` (record the before values; the boot script's sha256 PREDICTED to equal main `ca735b72`'s `packaging/linux/boot.sh`, UNMEASURED: X140, X146 and X159 changed no file, RELAYED), `jz`.
6. **Upload:** `up-img`; `blob-list` again: the new row with `<IMGBYTES>`.
7. **Replace the boot files:** `upd`; its printed after-values: boot script sha256 = `<BOOTSHA>`; `SUITE_IMAGE_BLOB=suite-images-<sha12>.tar`, `SUITE_IMAGE_SHA256=<IMGSHA>`, `SUITE_SERVER_IMAGE=datasec-suite-server:<sha12>`; the backups listed. Anything else: STOP before the restart (the undo is the backups, Tuesday's).
8. **Restart (ONE):** `restart`; then `j1` until a `boot: ok done` or a `failed` line (at most 8 reads, 3 minutes apart). PREDICTED (NEVER RUN): `secrets: ok 3 staged`, `image: ok loaded suite-images-<sha12>.tar`, `azbridge: ok ...` with the restart of pull request 96, `containers: ok compose up`, `boot: ok done`. A `failed` line: STOP, the VM as it stands (never a second restart, never a re-create).
9. **Measure:** `j5` (both containers running; the server image tag `<sha12>`); `jh` prints `ok` (the server's health text, `ServerHost.cs:186`, MEASURED by `grep -n`); `jz` (azbridge started AFTER the config file's mtime); `hyco-show` `listenerCount` at least 1 within 5 minutes of `boot: ok done` (one read a minute, at most 5).
10. **DNS:** `dns-a`; `dns-list` shows `printsuite` A `<mac>` TTL 300.
11. **Logout:** `logout`, `acct-after` (`LOGGED-OUT: PASS`). Every STOP after Step 4 runs this step first.
12. **Resolution (no Azure):** `/usr/bin/dig +short printsuite.mock.datasec-rd.com A` (the Mac's resolver) and `/usr/bin/dig +short printsuite.mock.datasec-rd.com A @1.1.1.1` each print `<mac>` within 10 minutes of Step 10 (one try a minute). Neither: a FINDING `DNS NOT RESOLVING` (the delegation), not a STOP; D2 then waits (FOR TUESDAY).
13. **STATUS sections:** Step 0 | Q-ANSWERS AS STAMPED | PRIOR WORK | THE TOOLS | PART A | LOGIN AND BOUNDARY | BEFORE | UPLOAD | UPD | BOOT | MEASUREMENTS | DNS | LOGOUT | RESOLUTION | RESOURCES AND COST | BOARD LINE | UNDO | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY. **LAST LINE on finish, EXACTLY one of:** `READY B2547A-X226: server datasec-suite-server:<sha12> | boot.sh <BOOTSHA first 12> | boot ok done | health ok | listener <n> | dns printsuite -> <mac> <RESOLVES|NOT RESOLVING> | A$0.01 new` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2547A-X226: next <step> | done <steps>`.
14. **CONTEXT BAND.** About 70%: start no new step; about 75%: stop between two writes, logged out, and write `<project>/1_Project_Definition/Briefs/2026-12-03_B2547A_X226_HANDOVER.md` (done / in hand / next / the ledger / the VM's state / decisions), last line `HANDOVER B2547A-X226: next <step> | done <steps>`.

## BOARD LINE (Tuesday posts it; the seat writes it in STATUS)
`OXPd mock client: blob images/suite-images-<sha12>.tar (about 0.28 GB, about A$0.01/month ESTIMATE) uploaded; the server VM's boot script and three boot keys replaced by one run-command (backups on the VM) and the VM restarted once, now serving main <sha12>; DNS A record printsuite.mock.datasec-rd.com -> <mac> (lab Mac, private address; about A$0 ESTIMATE). Environment about A$116.29/month.`

## UNDO (NOT run by the seat; Tuesday's)
- [dns-a] `az network dns record-set a remove-record ... --record-set-name printsuite --ipv4-address <mac>` (agent login).
- [upd] one run-command copying the two backups from `/var/lib/datasec-suite/backups/x226/` back into place, then one restart.
- [up-img] `az storage blob delete ... --name suite-images-<sha12>.tar` (soft delete 7 days).

## PARTITION
**Yours:** `<project>/.tools/b2547a-x226/**`; `<project>/1_Project_Definition/Briefs/2026-12-03_B2547A_X226_*`; in Azure inside `oxpd2-dev-rg` only: the four writes above. **NOT yours:** every repository path (no commit, no push: Part A builds a clone only); the VM's custom data; secrets, roles, rule sets, the Relay; `oxpd2-ca-rg`; every other lane (X129's and X132's READ only: one `docker load` source). **The other live lanes** (X219 library paths, the B2544 kits: tests, gate minors, records) write the repository or records, never Azure or the VM: no path in common (DERIVED). **Kits B2547B and B2547C** (the device runs) start only after this kit's READY (D2 needs the record and D3 the agent route).

## STANDING LINES AND HOLDS
PRIOR-WORK CHECK (a READY without `## PRIOR WORK` in STATUS is returned). No message to any human; nothing on the board; no Jira. Never skip a failure: name it with its output, never retry a write. **Never delete:** move to `<lane>/_quarantine/`. No `cd`; absolute single-quoted paths (`!` in the path); ONE simple command per call; `/usr/bin/grep -i` with a positive control per count; every clock by `date` in the command that writes it. No `--debug`, `--verbose`, `account set`, `get-access-token`, `rest`, `delete`, `purge`, `keyvault secret show`, role verbs, `deployment group create`. Never open, print, copy or hash a file under `<project>/4_Credentials/` or `<project>/3_Access_Keys/` (the tool reads the login file in-process). Git identity is never overridden (no commit is made). **No history.md entry, even at wrap: STATUS only.** STATUS and a HANDOVER built and encoded whole first, written to a temp file beside the target, then `os.replace`d; never encoded whole as ASCII when they hold non-ASCII bytes. No text that says the product owner decided anything beyond his quoted words.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; before `<lane>` exists)
A stamp slot unfilled (`/usr/bin/grep -c -E '_''_''_''_'` not 0) or the last line not `READ-WHOLE-BY-TUESDAY: DONE ...`; Stamp S3 not answering Q1 to Q3 in words; `vm2547.py` absent or its sha256 not S8's; `<lane>` exists without a HANDOVER; a STATUS already there; an az process running (`/usr/bin/pgrep -fl 'Caskroom/azure-cli'` prints a line); a device seat (B2547B, B2547C) live; Stamp S6 passed.

## Questions with defaults
- **Q1 (STOP-CLASS): the tool.** Default **a**: Tuesday commissions a tool drafter (`B2547T`) tonight to build `vm2547.py` as THE TOOL says, with selftest and mutants, and stamps its sha256 into S8. **b**: the seat runs the az lines itself with `AZURE_CONFIG_DIR` set (rejected by default: the login's secret has no safe path without the pseudo-terminal login).
- **Q2 (STOP-CLASS): Part A first.** Default **a**: Part A may run on the stamp while the tool is built (no Azure); Part B waits for S8. **b**: one launch for both.
- **Q3 (STOP-CLASS): the route and the record.** Default **a**: D1 a (run-command replaces the boot script and three keys; drift named) and D4 (A record `printsuite` -> `<mac>`, TTL 300). **b**: D1 b (a re-create: not this kit). **c**: no DNS record (D2 then needs another way to resolve the name: not drafted).
- Q4: names. Default: lane `<project>/.tools/b2547a-x226`, pane `Datasec/OXPd2-X226`, blob `suite-images-<sha12>.tar`.
- Q6: the edition. Default: the full edition (`ci.yml:79`, `out/linux`, the Dockerfile's input): the mock is a lab environment. Alternative: the `SuiteEdition=oxpd1` edition (`ci.yml:85`, the one that excludes the code under `#if !SUITE_EDITION_OXPD1`, `ServerHost.cs:2`, MEASURED), published into `out/linux` of the clone: closer to what ships to a client (HP's beta library is lab only, `<project>/CLAUDE.md` rules), a build deviation to name.
- Q5: gate. Default: one G1 read of STATUS and the lane after READY (`fleet/specs/model-routing.md:108`, "anything deploying", MEASURED by `grep -n`), before D3 relies on the agent route; D2 may start on READY.

## ADDENDUM-1 (tool drafter B2548T, 2026-12-03): THE TOOL `vm2547.py` IS BUILT; NEVER RUN ON AZURE
This addendum supersedes the words "NOT BUILT" in STARTABLE and in PART B. Where it differs from PART B's tool text, this addendum governs. Each difference is listed under DEVIATIONS below and asked as Q-T1 to Q-T4.

**NEVER RUN ON AZURE.** Every az line of the tool has run only against the tool's own FAKE az: `fakeaz`, `dryrun`, `--selftest`, and the seven mutants. The fake runs each run-command script under macOS `/bin/sh` in a sandbox folder, with shims for `sha256sum`, `stat -c`, `chown`, `journalctl`, `docker`, `systemctl`, `curl` and `date -d`. It does NOT run them on Ubuntu. A FAIL on the real VM that you can trace to the tool is `STOPPED: NEEDS TUESDAY`, never yours to amend.

**Where the tool is.** Source: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2548T/seat-tools/vm2547.py`. Step 2 copies it `cp -n` into `<lane>/gate/`, beside `dep2339.py`. The tool loads `dep2339.py` by its pin `d6b09c23...` and exits 4 if the pin does not match. The tool's own pins are:
- `BOOT_PIN` `dcaece3cbaf7e7724e095801aa9e1be2da0d03817bc3c27f5b674febff5bae0d`: main `7618be4a`'s `packaging/linux/boot.sh`, MEASURED by `shasum -a 256` of the GitHub raw file at 16:13 AEDT.
- The mock root's PUBLIC certificate `<project>/.tools/ca-ceremony-20261201/public/root.crt`, sha256 `650c9e06...` (MEASURED).
- Seat X129's three boot keys, which `upd` requires before it writes:
  - `SUITE_IMAGE_BLOB=suite-images.tar`
  - `SUITE_IMAGE_SHA256=91017ae7...`
  - `SUITE_SERVER_IMAGE=datasec-suite-server:ca735b72b521`

  MEASURED by a masked print of X129's `deploy.parameters.json`.
- Every run-command script, by sha256. `list` prints each one.

**Stamp S8 values (drafter's measurement; Tuesday re-runs them):**
- `vm2547.py` sha256 `ba5c697afe5d2dcd65845979ced84155bdecb5baff9ea81f39692e5ce14b6a0d`.
- `python3 -I vm2547.py --selftest` last line: `SELFTEST: 71 of 71 PASS`.
- `list` last line holds `4 write entries (up-img, upd, restart, dns-a), 1 probe, 11 refused entries, 0 entries off their form, 5 of 5 read scripts on their pins, 1 of 1 upd template on its pin`.

**THE COMMANDS, in THE WORK's order** (`T` = `python3 -I '<lane>/gate/vm2547.py'`; one Bash call each):
- **After Part A, before Step 4 (a new step, D-T1):** `T prep '<lane>' <BASE sha40> <mac>`. It checks four things:
  1. `<lane>/out/boot.sh` matches `BOOT_PIN`.
  2. The manifest of `<lane>/out/suite-images-<sha12>.tar` names exactly `datasec-suite-server:<sha12>` and `datasec-suite-postgres:16-ce8115080264`.
  3. `<mac>` is a private IPv4 address.
  4. `<mac>` equals `ipconfig getifaddr en0` now.

  The tool prints `PREP: OK ...` and records IMGSHA and IMGBYTES. Any refusal exits 4: STOP.
- **Step 4:** `T ids '<lane>'`, then `T gate '<lane>'`, then `T login '<lane>'`. Then:
  - `T run agent '<lane>' acct-1 account-show` prints `IDENTITY: PASS`.
  - `T run agent '<lane>' roles roles-rg`.
  - `T run agent '<lane>' outside outside` prints `BOUNDARY: REFUSED AS REQUIRED`.
- **Step 5:** the reads `vm-iv`, `blob-list`, `hyco-show`, `dns-list`, `jf` and `jz`, each by `T run agent '<lane>' <label> <entry>`. Then `T precheck '<lane>' <jf label> <blob label> <dns label>` must print `PRECHECK: PASS`.
- **Step 6:** `T run agent '<lane>' up-img up-img` re-hashes the tarball against IMGSHA first. A blob-list read follows, then `T blobcheck '<lane>' <label>`, which prints `BLOB: PASS`.
- **Step 7:** `T run agent '<lane>' upd upd`, then `T updcheck '<lane>' upd`, which prints `UPD: PASS`. A FAIL is a STOP before the restart.
- **Step 8:** `T run agent '<lane>' restart restart`. Then up to 8 `j1` reads, each judged by `T bootcheck '<lane>' <j1 label>`:
  - `BOOT: DONE` is rc 0.
  - `BOOT: NOT YET` is rc 2: read again.
  - `BOOT: FAILED` is rc 1: STOP.
- **Step 9:** read `j5`, `jh` and `jz`, then `T svccheck '<lane>' <j5> <jh> <jz>`, which prints `SERVICES: PASS`. Then `hyco-show` reads, each judged by `T listencheck '<lane>' <label>`: `LISTENER: PASS`, or `NOT YET` (rc 2).
- **Step 10:** `T run agent '<lane>' dns-a dns-a`, then a `dns-list` read, then `T dnscheck '<lane>' <label>`, which prints `DNS: PASS`.
- **Step 11:** the `logout` entry and the `acct-after` entry, which prints `LOGGED-OUT: PASS`. Then `T result '<lane>'` prints `RESULT: server ... | dns printsuite -> <mac> | 4 Azure writes (up-img, upd, restart, dns-a), A$0.01 new`.
- **What the tool refuses (exit 3, nothing sent):**
  - Each write a second time.
  - Each write before the judge before it has PASSED.
  - Any command path outside its closed list.
  - Any `--resource-group`, `--subscription`, `--account-name`, `--zone-name` or VM name other than the pinned one.
  - Any `--ids` outside `oxpd2-dev-rg`.
  - `--overwrite` other than `false`.
  - A public `<mac>`.
  - An `upd` script that is not the render of its pinned template.
  - The entries `deploy`, `vm-create`, `vm-delete`, `blob-delete`, `dns-remove`, `role-create`, `kv-set`, `account-set`, `restart-2`, `up-img-2` and `upd-2`, each by name.

**HOW IT WAS PROVEN (no Azure call by the drafter).** Each line is MEASURED, scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2548T/`:
- `plan 7618be4a... 192.168.20.220` prints every az command Part B sends, each with its `account show` first. Last line: `PLAN: 44 az commands (4 writes), nothing sent`.
- `dryrun ... fire` ran with the fake az first on PATH, main's real `boot.sh` and the real mock root. Last line: `DRYRUN fire: PASS (35 of 35 steps as wanted; NEVER RUN ON AZURE)`. The argv log holds 44 lines; each write reached az exactly once.
- `dryrun ... refuse` last line: `DRYRUN refuse: PASS (43 of 43 steps as wanted; NEVER RUN ON AZURE)`. It covers:
  - identity: another tenant, and a user sign-in;
  - the boundary probe answered rc 0, after which every later entry in that lane is refused;
  - `--overwrite true`;
  - an upd template off its pin;
  - a second write;
  - the boot script changed on the VM after `jf`: the script prints `UPD-FAIL step 1` on the VM and nothing moves;
  - a public address;
  - eight refused names.

  Each refusal reached az with nothing it refused.
- `dryrun` with the REAL az first on PATH exits 4 with `DRYRUN: REFUSED the az first on PATH is the REAL az` and creates nothing.
- Seven mutants are each KILLED by the selftest, and the unmutated control passes `71 of 71`:
  - m1 no identity check;
  - m2 no pin on upd;
  - m3 overwrite allowed;
  - m4 second write allowed;
  - m5 another resource group allowed;
  - m6 no boundary proof;
  - m7 no order before writes.

  The runner is `mutants_vm2547.py`; its output is `mutants.out`.

**DEVIATIONS from PART B's tool text** (each is a default, asked below):
- (D-T1) The new `prep` step.
- (D-T2) `--overwrite false` is written explicitly. CLI 2.92.0's `storage blob upload` defaults to False and fails with ResourceExistsError, MEASURED by reading `_params.py` in the installed CLI.
- (D-T3) `dns-a` carries `--if-none-match`, so it creates the record only if it does not exist. Supported by `network dns record-set a add-record` in CLI 2.92.0, MEASURED by reading `_params.py`.
- (D-T4) `upd` runs in this order:
  1. It checks the before values.
  2. It backs up.
  3. It builds BOTH new files beside the live ones and checks them.
  4. It moves both.
  5. It prints the after values.

  The kit's (3) and (4) moved each file in turn. Here a check failing in (4) leaves both files unmoved.
- (D-T5) `jh` writes the mock root's PEM to `mktemp /run/x226-root.XXXXXX` on the VM. `/run` is a memory file system, so the file is gone at the next boot. It is a named residue, never deleted.
- (D-T6) `jz` reads the azbridge configuration path from the boot env key `SUITE_AZBRIDGE_CONFIG_PATH` and never prints its value.
- (D-T7) `dns-a` also needs `BOOT: DONE`, `SERVICES: PASS` and `LISTENER: PASS`, as Steps 8 and 9 already order.

**UNMEASURED:**
- Whether Azure accepts an `upd` script of 18216 characters. Main's `boot.sh` as base64 is 14552 characters.
- Which shell RunShellScript uses. The scripts are POSIX `sh`.
- GNU `stat -c`, `date -d` and `sha256sum` on the VM. They are Ubuntu's, never run by the drafter.
- The `dns-list` answer's key names. The judge accepts `ARecords`/`TTL` in either case.
- Whether the agent holds a data-plane role on `images`. Role R6 is RELAYED from `az2278.py`'s role list; `roles-rg` prints it. An `AuthorizationPermissionMismatch` on `up-img` is a STOP and never a role write.

**Questions with defaults (Tuesday's):**
- Q-T1: the S8 pin. Default **a**: stamp `ba5c697a...` after re-running `--selftest`, `list` and the two dryruns.
- Q-T2: main may move. `prep` refuses any `boot.sh` that is not `BOOT_PIN`, and that means a new tool build. Open PRs 155 and 156 touch no `packaging/` or `deploy/` path: MEASURED by `gh api pulls/N/files` at 16:13, 3 files each. PR 155 changes `.github/workflows/ci.yml`, so A2's line numbers may shift if it lands first. Default: re-read A2's lines at the stamp.
- Q-T3: D-T2 and D-T3 flags. Default: keep both.
- Q-T4: D-T4 order. Default: accept.

## Stamp
- (S1) STAMP (STAMPED, time AEDT, date, by seat; what Tuesday read whole; grant rows 9 and 26 re-printed): STAMPED 19:52 AEDT 2026-12-03 by Tuesday s372. Read whole with the Read tool (lines 1-207, one page), ADDENDUM-1 included. Grant rows re-printed by awk in this session: row 9 (Kam 2026-12-03 15:59:23, the emulated client environment, the OXPd project's OWN identity and AZURE_CONFIG_DIR, az account show before every call, each resource and cost posted) and row 26 (oxpd2-dev-rg, subscription a6b8fe11, tenant ec01829b, full control inside the group). Checked by Tuesday at this stamp: main 86a7a2f1's packaging/linux/boot.sh (GitHub raw) sha256 dcaece3cbaf7e7724e095801aa9e1be2da0d03817bc3c27f5b674febff5bae0d = the tool's BOOT_PIN (Q-T2 holds: no new tool build); compare 7618be4a...main: 55 files, 0 under packaging/ or deploy/; ci.yml at main: :79 the full-edition linux publish, :81 its guard, :83 docker build (unchanged, A2 stands). THE TOOL re-run with the fake az (fake/bin) first on PATH: --selftest 'SELFTEST: 71 of 71 PASS'; list '4 write entries (up-img, upd, restart, dns-a), 1 probe, 11 refused entries, 0 entries off their form, 5 of 5 read scripts on their pins, 1 of 1 upd template on its pin'; dryrun fire 'PASS (35 of 35 ...)', refuse 'PASS (43 of 43 ...)'; plan at 86a7a2f1 '44 az commands (4 writes), nothing sent'. MUST-REFUSE control: the same dryruns with the REAL az first on PATH exited 4 'DRYRUN: REFUSED the az first on PATH is the REAL az'.
- (S2) STATE AT THE STAMP (origin main sha40 = BASE and `<sha12>`; `compare ca735b72...BASE` paths under packaging/ and deploy/; the live OXPd2 panes; no device seat; the lane absent): origin main = BASE = 86a7a2f13df587f4852a81c0a2300ab05f8b4a54, <sha12> = 86a7a2f13df5 (it holds 7618be4a and PRs 155-162, including X230's server verbs secret-put and oxpd1-onboard-agent, which kit X232 and the device run need in this image). compare ca735b72...BASE: ahead 72; under packaging/ and deploy/ exactly deploy/azure/README.md, deploy/azure/main.bicep, deploy/azure/site/azbridge/README.md, lab.azbridge.yml, server.azbridge.yml, packaging/linux/README.md, packaging/linux/boot.sh (compose.json, cloud-init.yaml, backup.sh unchanged). Live OXPd2 panes: none. No device seat (B2547B, B2547C) live. Seat X231 (vault secrets + relay roles) is DONE and logged out of the shared agent folder; seat X232 is NOT started (it waits for YOUR READY). No az process (pgrep rc 1). <lane> absent. docker info rc 0; .tools/dotnet/dotnet --version 10.0.404.
- (S3) Q-ANSWERS (Q1, Q2, Q3 IN WORDS; Q4, Q5): Q1 (in words): default a: the tool vm2547.py was built by drafter B2548T (ADDENDUM-1) and Tuesday stamps its sha256 in S8 after re-running it; you never run az yourself. Q2 (in words): default a: Part A may start at once; Part B uses the tool (S8 is filled, so there is no wait). Q3 (in words): default a: D1 a, ONE run-command replaces the boot script and the three boot keys (drift in custom data named under FOR RECORDS), and D4, ONE A record printsuite -> <mac> TTL 300. Q4 default names (lane .tools/b2547a-x226, pane Datasec/OXPd2-X226, blob suite-images-86a7a2f13df5.tar). Q5 default (one G1 read after READY). Q6 default (the full edition, ci.yml:79). Q-T1 a (S8 below), Q-T2 holds (boot.sh = BOOT_PIN at BASE), Q-T3 keep both flags, Q-T4 accept the D-T4 order.
- (S4) LAUNCH WINDOW (latest start; load1; seats beside): latest start 21:00 AEDT 2026-12-03; load1 read by the waiter (1.57 at this stamp); seats beside: none; ONE waiter.
- (S5) MODEL RECEIPT (`claude-opus-5-5` from `models_latest.json` line 17; Opus by OXPd `CLAUDE.md:7`; `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR` inside the quotes): claude-opus-5-5 (models_latest.json line 17 and line 37 levels.opus) -- routing row G1 for the gate, build/deploy by OXPd CLAUDE.md:7 Opus -- P1 (OXPd first; the printer chain is OXPd's first lane, Kam 15:56) -- 7d gauge 95% at this stamp: launched with WED_USAGE_STOP=100 under learnings/2026-10-20_tuesday-no-90pct-line-two-accounts.md (live; Kam said 10:08 he signs in a new account tomorrow). Launch carries BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes.
- (S6) HARD STOP (READY = Step 0 + 180 min; absolute hard stop; logged out first): READY = Step 0 + 180 min; absolute HARD STOP 02:00 AEDT 2026-12-04 (logged out first: Step 11 before any stop).
- (S7) `<mac>` AT THE STAMP (`ipconfig getifaddr en0`): 192.168.20.220 (ipconfig getifaddr en0, this stamp; equal to the drafter's 16:04 read).
- (S8) TOOLS-SHA (clone.py, heavy.py, dep2339.py, vm2547.py; the tool's selftest last line): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (both fleet/state/s358/d2422A/seat-tools/); dep2339.py d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40; vm2547.py ba5c697afe5d2dcd65845979ced84155bdecb5baff9ea81f39692e5ce14b6a0d (both fleet/state/s371/d2548T/seat-tools/); the tool's selftest last line as Tuesday re-ran it: SELFTEST: 71 of 71 PASS.
**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X226 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2547A_SEAT-X226_oxpd2-vm-server-to-main.md'"` (model `claude-opus-5-5`, `models_latest.json` line 17, MEASURED by `awk NR==17`; Opus by `<project>/CLAUDE.md:7`, MEASURED by `awk NR==7`).

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s372 19:52 (Read tool, lines 1-207 in one page)
