GATE B2267: GO WITH FINDINGS @ 6363a3f on main db0892d

Gate G1, OXPd lane N2 round 1 of 2, the server VM template and its boot (kit B2260, seat X126; S4: Q1 "a" and Q2 "a"
IN WORDS, Q3 to Q15 as stamped; ANSWER-1 to ANSWER-5 read whole in order; reviews B2266 and B2266-2 read whole). One
Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s342. Clock: first `date` 22:51:42, last read of
main 23:02:25 AEDT 2026-11-29.

Head `6363a3fda318c5713a991f05b9f276d37e19f5a0` on `b2260/x126-server-vm-template` (matching-refs ONE row), ONE commit,
one parent `db0892d4` (PR 84, = main at every gate read), tree `beb62d77568fe8f4068a5cce099702afc07fe10c` (gh api GET
and the gate clone agree; 863 files), 7 rows (M `deploy/azure/README.md` +73 -20, M `deploy/azure/main.bicep` +348 -6,
A `packaging/linux/README.md` 147, `backup.sh` 83, `boot.sh` 263, `cloud-init.yaml` 95, `compose.json` 40); message
= the kit's `commit-message.txt` byte for byte (`git cat-file commit` body, cmp rc 0). compare main...head: ahead 1,
behind 0. Open pull requests 0; open code-scanning alerts 0.

Measured 22:51 to 23:02 in scratch `fleet/state/s342/g2267/`: a `git clone --no-hardlinks` of the lane clone at the
head, `cp -Rc` copies of the lane's `gate/`, `logs/`, `whatif/`, `bicep/` and three scratch files. Every program ran
from those copies; the three runners with a fixed `LANE` (`bootcheck2260.py`, `checks2260.py`, `toolmut.py`) ran as
copies whose only change is their path lines (`diff` printed: lines 14-15, 15-16 and 4). No write to the project
checkout, the lane, X99's lane, GitHub or Jira; no az, no login, no read of `4_Credentials/` contents or the login
file; HTTP only `gh api -X GET` and `cost2176.py`'s GETs of the public retail price list. Nothing deleted (two moves
into `g2267/_quarantine/`). No mail.

## Re-measured by the gate (instrument named; outputs in evidence-runs.txt)

- **Tools** (`shasum -a 256` of the lane copies): `az2260.py` `8f80e45a...` (= ANSWER-4 B1), `cost2176.py` `9637dab7...`,
  `skus_b.py` `490df5e3...`, `apply_size.py` `e1f3e49c...` (= ANSWER-2 A2), the seven other S8 files equal to S8;
  `whatif2260.py` `38bd53d0...`, `checks2260.py` `54398454...` (BASE moved to db0892d4 per ANSWER-5), `bootcheck2260.py`
  `fc42a48c...`. Bicep CLI `62cd5958...`, `codesign --verify --strict` rc 0.
- **Build:** `whatif2260.py build` of the head's files into a new gate lane: `BUILD green2: OK (0 warnings)`, `main.json`
  `1b038e5a9fe4445a8df1b61f9a6c97e2adfa848dd2cb98a69d756378a58eb3c4` = the file the seat's `wi-green2` console names as
  what-if's INPUT; `mNsgOutDeny` rebuild `8b8a7dd9...` = its what-if INPUT; `mBootData` builds; `EDITS: 10 of 10 occur
  once`. So the saved what-if answers judge exactly the head's bytes.
- **Static checks** (`checks2260.py green2`, gate copy): `CONTROLS: 37 of 37 FIRED`, `CHECKS: 11 of 11 PASS` (S1 7 rows,
  landed lines outside D1's ranges byte-equal, Dockerfile `b062d7be...`; S6 custom data 30628 chars; S11 the L3 value).
  Independent read of the compiled template: the base64 of `boot.sh`, `backup.sh`, `compose.json` and the cloud-init
  text each occur once as literals; `reference(` 0 in `variables` (5, all in outputs); `listKeys` 0; customData
  `[base64(variables('cloudInit'))]`.
- **Boot cells** (gate copy of `bootcheck2260.py`, /bin/bash 3.2): `CONTROLS: 16 of 16 FIRED`, `BOOT CELLS: 14 of 14 PASS`.
  **Gate probes** beyond B01-B14 (`run/probes.py`, the seat's fakes): `PROBES: 12 of 12 PASS` (blkid rc 0 with no TYPE,
  a foreign file system, rc 4: no mkfs, boot stops; control rc 2 formats once; an unknown key `PATH=`, an `http://`
  vault URI: refused before any network call; `$(...)` and backticks in a value never run; `../` in a secret name
  never fetched; vault 500: one GET, no compose; a multi-line value staged byte-exact and printed nowhere; a missing
  image blob: no `docker load`; P11 the bearer IS a curl argument, 6 calls).
- **Judge** (`whatif2260.py --selftest`): `SELFTEST: 174 of 174 PASS`, 0 FAIL lines. J1 by AST source segments against
  `whatif2189.py`: 22 of 22 named parts EQUAL (`parse_id`, `leaves`, `noise_id`, `NOISE`, `IGNORE_OK`, `PROTECTED`,
  `ALL_PROTECTED`, `PARAMS_PATHS`, `BICEP_SHA256`, `SUB`, `RG`, `DECLARED`, `INVENTORY`, `inventory_rows`, `same_rows`,
  `do_inventory`, `do_same`, `PE_ID`, `jkey`, `classify`, `load_saved`, `name_match`). The seat's 13 tool mutants re-run:
  `TOOL MUTANTS: 13 of 13 lowered the count`, every count equal to the seat's log. Five gate-own mutants (status
  ignored, a row of another group accepted, potentialChanges ignored, a 3-character pin compare, a declared row twice
  accepted): each 173 or 172 of 174 (lowered). J8 over a copy of X99's `wi-green.out` (`f899db44...`):
  `WHATIF wi-green foundation: PASS (declared NoChange 10, NoEffect-only 0, noise-only 3, noise leaves 6, expected rows
  0, ignore listed 2)`; `green` FAIL 9 with E1 `NoChange (want Modify ...)` and EXPECTED-MISSING C1 to C8.
- **The saved Azure answers** (no az): `wi-green2 green2` PASS and the nine mutants PASS, each output `cmp`-equal to the
  seat's judge log (4 compared); each mutant answer judged as `green2` FAILS on exactly 1 line (its pin). **Stronger
  than the pins:** a flatten of every `after` payload, mutant against green2, differs in EXACTLY ONE leaf per mutant,
  the planted one (NSG deny 4096->4000, vmSize B2ls_v2->B2s_v2, IP forwarding, idle 4->5, disk 64->65, shared key,
  soft delete 7->8, the two containers' override), and `wi-green` against `wi-green2`: 0 differences.
- **green2's rows by program:** status Succeeded, no error, 0 potentialChanges, 0 diagnostics; 23 rows: Create 8 (the
  closed list C1-C8, each once), NoChange 9, Modify 4 (the NSG; the endpoint, its zone group and the Relay namespace on
  N1-N6 only), Ignore 2 (both on IGNORE_OK). The NSG's `after` holds exactly 8 rules: `deny-all-inbound` Inbound Deny
  4096; outbound `allow-out-pe-443` 100, `allow-out-pe-9400-9599` 110, `allow-out-entra-443` 120,
  `allow-out-keyvault-443` 130, `allow-out-storage-443` 140, `allow-out-internet-443` 150 (Tcp, from 10.232.0.0/26,
  port 443 but the 9400-9599 rule), `deny-all-outbound` Outbound Deny 4096. VM `after`: no `adminPassword`, one SSH
  key, password sign-in disabled, `SystemAssigned`, TrustedLaunch with secure boot and vTPM, no `userData`, boot
  diagnostics on, customData the 7-asterisk mask (L1). Storage: no shared key, no blob public access, TLS1_2, HTTPS
  only, OAuth default. Disk: Empty, 64, `DenyAll`, public network access Disabled. NIC: no NSG of its own.
- **Group unchanged:** `INVENTORY inv-before / -2 / -3: PASS (11 listed, 11 expected, rc 0)`; `SAME inv-before-3
  inv-after-3: PASS (11 rows and 11 rows)`, `SAME dep-before-3 dep-after-3: PASS (0 rows and 0 rows)`, and across the
  whole session `SAME inv-before inv-after-3` and `dep-before dep-after-3` PASS. **Logouts:** `logout`, `-2`, `-3`, `-4`
  each rc 0 with empty `.out` and `.err`, `logout-4.cmd` `{"args": ["logout"]}`; `acct-after`, `-2`, `-3`, `-4` each rc
  1 with `az login` counted 1. 59 `.rc` files; the only non-zero are the four `acct-after*` (1, expected). Every az
  command line in the lane's consoles (sorted, counted) is a read, what-if or the login/logout: 0 write verbs.
- **Cost** (`cost2176.py`, gate run, READ 2026-11-29T22:59:00+11:00): `USED vm_b2ls_v2 ... B2ls v2 | 1 Hour | 0.075`,
  `PLAN TOTAL: A$116.28 of A$120 (always on)`, `PLAN HEADROOM: A$3.72`, `PLAN: UNDER`, rc 0 (= the seat's 22:18:31 and
  B2266's 22:10:10). The template's paid lines match the plan: VM B2ls_v2, OS disk 32 GiB StandardSSD (E4), data 64 GiB
  (E6), one Standard static IP, one Standard_LRS account (inside the A$2.88 estimate with boot diagnostics).
- **Chain:** gitleaks control (a token built from two halves, never printed) rc 1, then moved to `_quarantine/`;
  `gitleaks dir <gate clone> --ignore-gitleaks-allow` rc 0; `gitleaks git --log-opts db0892d4..HEAD` rc 0;
  `repo_rules.py`: `RULES-NOTE: R5 hash half NOT RUN (no supplied-source folder here)`, `RULES: clean (863 files)`;
  `build/tests`: `Ran 117 tests`, `OK`. Added lines (1056): B-numbers 0, seat ids 0, person names 0, `approved|ruled|
  decided` 0, `customer` 0 (control `Ubuntu` 6); `words.py` `WORDS: clean (1 files)`.
- **Hosted** (`hosted3.py`, gate run, GET only): `HOSTED 6363a3fd...: PASS` at `--total 3316 --rules 863 --guard-linux
  30 --guard-windows 31` (run 46258556178, four jobs attempt 1; linux succeeded 3312 skipped 4, windows 3295 / 21);
  control `--total 3317`: `FAIL 4`, rc 1.

## The template against the kit (D1-D14, THE NEW RESOURCES, ANSWER-2/3)

Every D-line holds at the head, read in `main.bicep` and the five packaging files: D1 (header lines 1-5 and the NSG
comment replaced, the three landed rules byte-equal, five rules appended; S1); D2 (vmSize parameter default
`Standard_B2ls_v2` per ANSWER-2; Canonical `ubuntu-24_04-lts` `server` `latest`; TrustedLaunch; OS disk 32 GiB
StandardSSD `Delete`; `computerName` `printsuite`; key-only; `provisionVMAgent`; managed boot diagnostics; NIC `Detach`;
data disk LUN 0 `Attach`; no password, extension, `userData` or `encryptionAtHost`); D3 (Standard, Regional, Static,
IPv4, idle 4, no DNS label); D4; D5 (`10.232.0.4` Static, no forwarding, no accelerated networking, no NIC NSG); D6
(every listed property, both soft deletes 7 days, the two containers' three properties, no immutability); D7 (five
rules exactly, each Tcp from `serverSubnetPrefix` to 443 but the deny; deny last at 4096; no port 80; Internet only by
`allow-out-internet-443`); D8 (the JSON body, four tokens once each, seven `write_files` with D8's modes, three
`runcmd`; the timer's `[Install]` is the seat's DEVIATION 1); D9 (the IMDS URL, `api-version=7.4`, the memory folder,
`0400` files, the three Kestrel keys, no `Suite:Tls`); D10; D11; D12; D13; D14 (README). The 15 parameters of THE
CHANGE are all present; the three outputs carry no secret. C1's pin moved out as L3 with static check S11 (ANSWER-3);
the mask read as L1 and `mBootData` NOT JUDGED (ANSWER-3); `MUTANTS: 9 of 9 MATCH`.

## Security reading (adversarial)

- **Secret into the repository, customData, a log, a process argument or a world-readable file.** Repository: no
  (S7, gitleaks dir and git, the neutral-name scan in the seat's chain and the hosted secret-scan). customData: no; the
  boot env is built from parameters, names and `environment()` only (compiled `bootEnv` read), the SSH key is a public
  key parameter with no default, and the image digests are parameters. Logs: no; every log line prints a step, a status
  code or a name (B04, B10, probe P9). Files: secrets `0400` under a `0700` folder on `/run` (B05); `umask 077` before
  any write; `boot.env` and `compose.json` `0600`. **Process argument: YES, the managed identity's bearer tokens**
  (`boot.sh:130`, `:135`, `backup.sh:82`, probe P11): named in `packaging/linux/README.md:145-147` (Minor M2).
- **Unverified bytes:** no. `docker load` and `dpkg -i` run only after `sha256sum` matches a 64-hex non-zero digest
  (B02, B03, B11, P10); apt packages come from the Ubuntu archive over HTTPS (apt's own signatures, RELAYED); no
  registry, no pull (`pull_policy never`).
- **Formatting a disk that holds data:** no path found. `mkfs.ext4` runs only on blkid rc 2 and only when the data
  folder is not mounted; rc 0 with no TYPE (a partition table), a foreign file system and rc 4 all stop the boot (P1 to
  P3); B06 and B08 hold. Residue: Info I2.
- **An inbound port:** no. The NSG's `after` holds one inbound rule, `deny-all-inbound` 4096, and no inbound allow;
  Azure's inbound defaults sit at 65000 and above (RELAYED, the landed README). The public IP is on a NIC with no NSG of
  its own, inside that subnet. Compose publishes `127.0.0.1:443` only; `db` no ports. Whether an Internet probe is
  refused is the deploy seat's measurement.
- **Storage:** no key (`allowSharedKeyAccess false`), no public blob (`allowBlobPublicAccess false`, containers
  `None`), no plain HTTP (`supportsHttpsTrafficOnly true`, TLS1_2), read in green2's `after`. The public endpoint is
  open to every network (D6, README known difference).
- **Deployment-specific values committed:** none of the kit's list (no parameters file, no compiled JSON, no digest,
  name, key or tag in the 7 files: S7, `git ls-files`). The region names in two service tags are fixed (Info I6).

## Findings

**Blocker:** none. **Major:** none.

**Minor**
- **M1 (README, a false "how it is checked" clause).** `deploy/azure/README.md:59-61` says each new resource's planned
  payload carries its values, among them "the VM (... a StandardSSD OS disk)". What-if's Create payload for the VM
  omits `osDisk.managedDisk` (measured `wi-green`, `wi-green2`; ANSWER-3 L3) and masks the custom data (L1); both are
  checked over the compiled template. Fix in round 2: one sentence naming the OS disk's storage type and the boot text
  as checked over the compiled template, not in what-if's answer.
- **M2 (bearer token on curl's argv).** `boot.sh:130` and `:135`, `backup.sh:82` pass `-H "Authorization: Bearer ..."`
  as an argument; any local process listing on the VM can read a vault or storage token while a call runs (probe P11).
  It is the kit's own B10 shape and a named limit (`packaging/linux/README.md:145-147`); the VM's only user is its
  administrator and the containers run in their own process namespaces (RELAYED). Fix in round 2 or the deploy lane:
  the header from a `0600` file (`-H @file`) or curl's configuration on standard input.
- **M3 (the database container reads every staged secret).** `compose.json:34` mounts the whole
  `/run/datasec-suite/kv` folder into `db`, so PostgreSQL's container (its entrypoint runs as root, RELAYED) can read
  `server-tls-key-pem`. It is the kit's D12 shape. Fix in round 2: mount `postgres-password` alone into `db`.

**Info**
- I1: E1's what-if judgement pins only the two deny rules (J3 as specified); the full 8-rule list is proven by S4 over
  the compiled template and by the gate's read of green2's `after` (above). Round 2 may pin E1's rule names and count.
- I2: blkid's rc 2 also means "no information could be gathered" (its manual, RELAYED, UNMEASURED here). The deploy
  seat's first boot measures blkid on the new empty disk; `blkid -p` with a partition-table check would narrow it.
- I3: the boot unit has no `Restart=`; after `SUITE_RETRIES` x `SUITE_RETRY_SECONDS` (10 x 30 s) of 403/404 it stays
  failed until restarted: the deploy seat writes the roles and secrets before the first boot, or restarts the unit.
- I4: the metadata calls carry no `--noproxy '*'` (Microsoft's managed identity examples use it, RELAYED); no proxy is
  configured on the VM.
- I5: the backup PUT carries no `If-None-Match: *`; a same-second rerun would overwrite (blob soft delete 7 days).
- I6: `AzureKeyVault.AustraliaEast` and `Storage.AustraliaEast` are fixed while `location` is a parameter; in another
  region they name the wrong ranges (the Internet 443 rule masks it). A Marketplace question (kit NOT DECIDED 1).
- I7: `serverPrivateIp` (`10.232.0.4`) is not derived from `serverSubnetPrefix`; image `version: 'latest'` is not
  pinned.
- I8: `deny-all-outbound` also stops UDP 123 and DNS to any resolver but the platform's; a deploy-seat measurement.
- I9: the seat's STATUS first line still reads `PROGRESS B2260-X126: STOPPED at Step 4 ...`; its WRAP section says it
  is superseded and the last line is the READY. A records note.
- I10: the lane's `az2260.py` signs in with the client secret as an `az` argument on the Mac
  (`--password=<from the login file, not shown>` in the consoles). Lane tooling, Tuesday's reviewed tool (B2266), not
  the repository.
- I11: B2266 I4 (the B-series v2 baseline CPU below B2s's, RELAYED) is not a README line; optional.

## Not run by the gate

No az (the saved answers were read). The hosted pull-request run, its merge ref and CodeQL (landing.txt steps 2-3).
No re-price of meters but the plan's (one `cost2176.py` run). Ubuntu, cloud-init, systemd, Docker, the metadata
service, Key Vault, Blob storage and azbridge stay UNMEASURED (L2), as do the platform addresses under the deny.
