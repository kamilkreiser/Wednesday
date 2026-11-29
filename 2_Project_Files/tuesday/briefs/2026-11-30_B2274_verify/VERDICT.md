GATE B2274: GO @ f4c2dad on main 07afc5f

Gate G1, OXPd lane N2 ROUND 2 OF 2: gate B2267's M1 to M3 plus I4 and I5 (kit B2270, seat X128; S4: Q1 "a" a folder
of one for the database and Q2 "a" no what-if, IN WORDS; Q3 to Q7 as stamped; ANSWER-1 the two README hashes, read
whole). One Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s343. Clock: first `date` 00:50:42,
last read of the origin 00:58 AEDT 2026-11-30. Grade: 0 Blocker, 0 Major, 0 Minor, 7 Info. This is the last round of
the lane: nothing here is owed to a third round.

Head `f4c2dadf8a3df39d22821607da5339df91107fa6` on `b2270/x128-n2-round2` (matching-refs/heads/b2270: ONE row), ONE
commit, one parent `07afc5fc` (PR 85, = main at every gate read), tree `471202196f6d55a5d43e3d9817bed1fe01af3e4b`
(863 files by `ls-tree -r`), 5 rows all `modified` (deploy/azure/README.md +10 -5, packaging/linux/README.md +16 -9,
backup.sh +9 -3, boot.sh +29 -12, compose.json +1 -1; 65 insertions, 30 deletions); compare main...head: ahead 1,
behind 0. Message = the kit's `commit-message.txt` byte for byte (234 bytes, `cat-file commit` body cmp rc 0).
`.github`, `build`, `src`, `tests`, `contracts` unchanged (`git diff --quiet` rc 0). Open pull requests 0; open
code-scanning alerts 0. Main's own check runs at 07afc5fc: Analyze (actions, csharp, python), linux, rules,
secret-scan, windows, all success.

Measured in scratch `fleet/state/s343/g2274/`: a `git clone --no-hardlinks` of the lane clone (head) and a second at
BASE; `cp -Rc` copies of the lane's `gate/`, `bicep/`, `logs/`, two scratch diffs and `main-compose.json`. The two
runners ran as copies whose ONLY change is the `LANE` line (`diff`: line 22 of bootcheck2270.py, line 19 of
checks2270.py). The seat's `whatif/` copies were moved to `g2274/_quarantine/` and replaced by the gate's OWN two
builds before the checks ran. No write to the project checkout, the lane, X126's lane or GitHub; no az, no login, no
read of `4_Credentials/` contents; HTTP only `gh api -X GET`. Nothing deleted (moves into `g2274/_quarantine/`).
No mail.

## Re-measured by the gate (instrument named; outputs in evidence-runs.txt)

- **Tools** (`shasum -a 256` of the lane copies): the eleven S8 files equal S8 (`apply2270.py` `d3eae2f8...`,
  `whatif2260.py` `38bd53d0...`, `checks2260.py` `54398454...`, `bootcheck2260.py` `fc42a48c...`, ...); the seat's
  runners `bootcheck2270.py` `2bde26bc...`, `checks2270.py` `676e40fe...` (= its STATUS); Bicep CLI `62cd5958...`.
- **THE CHANGE:** the head's five files by `gh api -X GET` raw at f4c2dadf hash `8d6878eb...` boot.sh (280 lines),
  `ee4fea0a...` backup.sh (89), `b63f3d72...` compose.json (40), `7643da6c...` packaging README (154), `1618e9d9...`
  deploy README (111): the kit's three script values and ANSWER-1's two README values, 5 of 5. Independently, the
  frozen `apply2270.py` over GET copies of BASE's five files: `APPLY B2270: OK (19 replacements in 5 files)` and each
  output `cmp`-equal to the head's file (5 of 5). So the head is exactly the tool's output; no hand edit. ANSWER-1's
  reading is right: the kit's two README hashes were not what the frozen tool makes. main.bicep `faa221f7...`,
  cloud-init.yaml `dfe3e726...`, Dockerfile `b062d7be...` equal at BASE and head.
- **Two builds of the gate's own** (`whatif2260.py build`, the lane's CLI copy, into `g2274/rb/`): `BUILD green: OK (0
  warnings)` from BASE, `main.json` `1b038e5a...` (= X126's green2, the round-1 what-if input, and = the seat's green);
  `BUILD green2: OK (0 warnings)` from the head, `850c87ca...` (= the seat's green2).
- **S12 checked independently** (`run/leafdiff.py`, the gate's flatten, which also counts empty objects and arrays as
  leaves): 384 leaves each side, EXACTLY 4 differ: `metadata._generator.templateHash`, `variables.$fxv#1`, `$fxv#2`,
  `$fxv#3`; `$fxv#1` to `#3` base64-decode to the head's boot.sh, backup.sh, compose.json (sha256 prefixes equal);
  `variables('$fxv#0..3')` and `variables('bootEnv')` are referenced only in `variables.cloudInit`;
  `variables('cloudInit')` only in `resources[14].properties.osProfile.customData`. X126's eleven saved what-if
  answers (wi-green, wi-green2, nine mutants) read by program: the VM row is `Create` with customData `'*******'` and
  no `osDisk.managedDisk` in every one. So S12's claim holds: the template moved only in a value what-if masks, and the
  template hash is not a resource property. No what-if was needed (Q2 "a" stands).
- **Boot cells** (gate copy of `bootcheck2270.py`, /bin/bash 3.2): `CONTROLS: 23 of 23 FIRED`, `BOOT CELLS: 16 of 16
  PASS`, every line equal in kind to the seat's (B10 `events 24, argv-token sum 0, config-bearer sum 6`; B10 c2/c3
  argv-token sums 4 and 2; B12 `argv-token 0, config-bearer 1`; B15 db `['postgres-password']`, server the cert and
  key; B15 c1 db sees the cert and key; B16 c1 FIRED).
- **Static checks** (gate copy of `checks2270.py green2`, over the gate's builds): `CONTROLS: 43 of 43 FIRED`,
  `CHECKS: 14 of 14 PASS`; S6 custom data 33084 characters (limit 65,536); S12 the 4 leaves above; S13 `0 -H
  Authorization lines; 3 token lines in the stdin form`; S14 the four counts 0, 1, 0, 1.
- **Gate probes beyond the cells** (`run/probes.py`, importing the gate copy of the runner and its fakes):
  `PROBES: 31 of 31 PASS`. E1: every fake also counts the plan tokens in its ENVIRONMENT: 0 over a good boot (24
  calls) and a good backup (3 calls); control, a boot copy with `export KV_TOKEN ST_TOKEN`: 27, FIRED. H: nine hostile
  token shapes (space, backslash, percent, single quote, double quote, CR, tab, empty, quote+newline+`url =` line), each
  as the vault token of the boot, the storage token of the boot and the storage token of the backup: 27 of 27 refused
  (exit non-zero naming the token, no secret GET, no image GET, no PUT). J: a JWT-shaped token (`eyJ...` with dots,
  dash, underscore) passes, `argv-token` 0, `config-bearer` 6.
- **Real curl on this Mac** (curl 8.7.1, `--config -` with `--libcurl -` over `file://` only, a synthetic value):
  `header = "Authorization: Bearer <v>"` from standard input becomes the request header; WITHOUT D2's check, a value
  holding `"` + newline + `url = "file:///etc/hosts"` adds a SECOND transfer to that URL carrying the same header.
  So the stdin form is injectable exactly as D2 says, and D2's character class closes it (H above). Ubuntu's curl
  stays UNMEASURED (L2).
- **Chain:** gitleaks control (a token built from two halves and random characters, never printed) rc 1, moved to
  `_quarantine/`; `gitleaks dir <gate clone> --ignore-gitleaks-allow` rc 0; `gitleaks git --log-opts 07afc5fc..HEAD`
  rc 0 (1 commit); `repo_rules.py`: `RULES-NOTE: R5 hash half NOT RUN (no supplied-source folder here)`, `RULES:
  clean (863 files)`; `build/tests`: `Ran 117 tests`, `OK`. Added lines (65): B-numbers 0, seat ids 0, person and
  seat names 0, `approv|ruled|decided` 0, `customer` 0, non-ASCII 0 (control `curl` 15); `words.py` over the added
  lines and the message: `WORDS: clean (2 files)`.
- **Hosted** (`hosted3.py`, gate run, GET only): `HOSTED f4c2dadf...: PASS` at `--total 3316 --rules 863 --guard-linux
  30 --guard-windows 31` (run 46268793396, four jobs attempt 1, no check run beside the four); control `--total 3317`:
  `FAIL 4`, rc 1.

## The runners as code under review

- **The fakes' counting** (bootcheck2270.py:56-73): `argv-token` = the arguments of ANY fake that contain a plan
  token (substring, all fakes, every call); `config-bearer` = curl's `header = "..."` lines from `--config -` whose
  text is exactly `Authorization: Bearer <a plan token>`; any other configuration line logs `bad config line` and
  exits 2; nothing of the configuration text or a token reaches `fake.log` (args masked as before). The fake
  authorises by the headers of both sources, so main's argument form still gets 200s and only the counts tell the
  two apart: the B10 c2/c3 and B12 c3 controls fire on `argv-token` first (the runner demands it for B10). Sound.
- **parse()** made strict (an unknown line stops the runner), with `parse_counts()` on the same regex: a changed line
  form cannot make a count pass on zero events; `len(r["counts"]) > 0` is also required. Sound.
- **B15's mount_view** reads, per compose service, the HOST side (`<root><source>`) of every `/run/` volume, for the
  compose file actually placed in the root; c1 swaps in main's compose (the one control that does not plant in the
  script, stated in the docstring and the diff). It lists top-level names only, which fits flat secret folders. Sound.
- **checks2270.py**: S1 now demands blob equality of main.bicep and cloud-init.yaml (stricter than the landed range
  rule); S8 refuses a db source on, under or above `kv`; S9 demands `--noproxy '*'` on every metadata curl; S13's
  token-line rule; S14 whitespace-collapsed needles; S12 as above. Info I6 below on S12's flatten.
- The seat's two diffs (`scratch/bootcheck-diff.txt` 385 lines, `checks-diff.txt` 225 lines) are `cmp`-equal to the
  gate's own `diff` of the lane copies.

## Round-1 findings: discharged or not

- **M1 (the README's what-if clause): DISCHARGED.** deploy/azure/README.md drops "a StandardSSD OS disk" from the VM's
  planned-payload list and adds: "What-if's planned payload for the VM's create carries no managed-disk settings for
  the OS disk and shows the custom data masked, so the OS disk's StandardSSD storage type and the boot text (...) are
  checked over the compiled template, not in what-if's answer." Both facts re-measured by the gate over the eleven
  saved answers; S11 and S6 are the compiled-template checks it names.
- **M2 (no bearer token as a process argument): DISCHARGED**, with L2 left as named. (a) Faked programs: argv-token 0
  on every event of the boot and the backup (B10, B12), and the controls with main's lines turn red on it. (b) Unfaked
  programs: the token flows through `get_token`'s `t` and `KV_TOKEN`/`ST_TOKEN` only; the gate's listing of every
  line that names them (boot.sh 119, 123, 126, 138, 144, 194, 236; backup.sh 62, 66, 69, 87, 88) shows only bash
  builtins (`case`, `printf -v`, `printf` on the left of a pipe) and `get_token` calls; S13 holds that rule. (c)
  Environment: neither script exports anything (no `export`, `declare -x` or `set -a`; the two units carry no
  `Environment=`), and gate probe E1 measured 0 tokens in every fake's environment with a control that fires. (d)
  `--config -` CAN take options from a token (measured on macOS curl above); D2's class `[A-Za-z0-9._-]`, checked
  in `get_token` before `printf -v` in BOTH scripts, refuses every shape that could end the quoted value or the line
  (B16 and the gate's 27 hostile probes). What stays: Ubuntu's curl reading `header =` from `--config -` (L2, the
  deploy seat's first Key Vault 200).
- **M3 (`db` reads no secret but its password): DISCHARGED.** `db` mounts `/run/datasec-suite/db` (root `0700`) and
  its data folder only; the boot stages `postgres-password` there alone (`0400`, `0:0`) and the TLS files into `kv/`
  (B04, B05, B15 over a real run against the fakes; S8 statically). **Q1's folder of one against the literal
  single-file mount: the reason is sound,** and there is a second one the kit did not use: (i) Docker's short bind
  form creates a missing source as a folder (RELAYED, Docker's documentation, UNMEASURED here), after which the
  boot's `os.replace` of a file onto it would fail; (ii) a single-file bind holds the file's inode, so the boot's
  `os.replace` on a re-run (B08 restages every secret) would leave the container reading the OLD file (Docker bind
  mount semantics, RELAYED, UNMEASURED here). A folder survives both. The deviation meets the finding's property.
- **I4 (`--noproxy '*'`): DISCHARGED** on both metadata calls (B10's md_ok, S9 with its control).
- **I5 (`If-None-Match: *`): DISCHARGED** in the PUT (B12 with its control c4); Blob storage's answer UNMEASURED (the
  deploy seat's).

## Security reading (adversarial)

- **A secret into the repository, customData, a log, a process argument or a world-readable file.** Repository: no
  (S7, gitleaks dir and git, words, the hosted secret-scan with its planted controls). customData: no; the three
  changed leaves are the scripts and compose file themselves, which hold names, never values. Logs: no (B04, B10's
  leak predicate; the fake log masks every bearer). Process arguments: no (M2 above). World-readable: no (secrets
  `0400` under `0700` folders; `umask 077`; the db folder root-only).
- **Unverified bytes:** no change; B02, B03, B11 hold.
- **A disk formatted that holds data:** the disk step is byte-unchanged (stage_disk outside the diff); B06, B08 hold.
- **An inbound port:** no template change (S12); S4 inbound only `deny-all-inbound`; compose ports unchanged
  (`127.0.0.1:443:8443`, db none).
- **A storage key or public blob:** no template change; S5 holds; the PUT still uses the bearer, no `sig=`, no key.
- **A committed deployment-specific value:** none (S7; no parameters file or compiled JSON in the tree).
- **S12's "no what-if needed":** true from the gate's own two builds (above).

## Findings

**Blocker:** none. **Major:** none. **Minor:** none.

**Info**
- I1: An in-place upgrade of a running VM WITHOUT a reboot would leave the old boot's `kv/postgres-password` in the
  server's folder (gate probe R: main's boot then the round's over one root: server sees `postgres-password` and the
  TLS files). No VM exists (nothing was ever deployed) and `/run` is a memory file system, so a first deploy or any
  reboot starts clean; a records line for any later in-place update.
- I2: packaging/linux/README.md's backup paragraph says `If-None-Match: *` means "a blob of the same name is never
  overwritten" without a source mark; the same README's last paragraph names Blob storage's answer as measured by the
  first boot. Consistent as a whole; a later README edit may mark the sentence.
- I3: deploy/azure/README.md's re-wrapped paragraph leaves a short line ("connection names, the DNS"); cosmetic, the
  frozen tool's text.
- I4: B16 exercises only the boot's vault token; the boot's storage token and the backup's (same `get_token` text,
  replacements B2 and K2) are covered by the gate's probes H, not by a cell.
- I5: The fake curl does not model curl's quoted-string escapes (the seat's named limit); the gate's real-curl read
  above shows the injection shape and D2 forbids every escape character.
- I6: checks2270.py's `flat()` (and checks2260's) yields no leaf for an empty object or array, so S12 would not see a
  property change to or from `{}` / `[]`; the gate's own flatten counts them and finds the same 4 leaves here.
- I7: The kit's two README prototype hashes were the drafter's quarantined proto-1 (ANSWER-1, Tuesday's); the frozen
  tool's output was checked by the gate against BASE and is the head.

## Not run by the gate

No az, no what-if (none is needed: S12 above). The pull request's own run on its merge ref and CodeQL (landing.txt
steps 2-3). Ubuntu's bash and curl, Docker (the db folder at a reboot), the PostgreSQL image reading a root-owned
`0400` password file (Q4), the metadata service, Key Vault and Blob storage (`If-None-Match: *`) stay UNMEASURED (L2):
the deploy seat's first boot.
