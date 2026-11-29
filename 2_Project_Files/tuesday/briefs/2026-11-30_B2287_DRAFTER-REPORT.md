STARTABLE: YES (after Tuesday's stamp of S1 to S9; no STOP-CLASS question is open)

# B2287 DRAFTER REPORT: kit B2278 r2 (Datasec/OXPd_2, seat `Datasec/OXPd2-X129`, the N2 deploy)

Read-only drafter (Opus), commission `2026-11-30_B2287_OXPD-N2-DEPLOY-KIT-REDRAFT_COMMISSION.md` (Tuesday s345). First `date` 07:06:05 AEDT; last tool clock 07:23:22. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s345/d2287`.

## Outputs
| File | Bytes |
|---|---|
| `tuesday/briefs/2026-11-30_B2278_SEAT-X129_oxpd2-n2-deploy-r2.md` (the kit, 237 lines, ASCII, 10 stamp slots) | 57817 |
| `...-r2.md.measured` (`stamp_check.py` 109 claims, 109 measured, exit 0) | 23592 |
| `<d>/seat-tools/az2278.py` sha256 `a32b1aab21cd3433581fed01088c894923769003b0a9fa1487f277f1ffd5036c` | 65311 |
| `<d>/seat-tools/params2278.py` sha256 `6879461bc5f80e018795f1085da071a91d66317202c05259c6fee03d18b9dd72` | 11531 |
| `<d>/seat-tools/{whatif2260,cost2176,pubkey2260}.py` (`cp -n` of `<x126>/gate/`, sha256 equal to r1's values) | 68026 / 10665 / 2090 |
| this report | (this file) |

## BLUF
- **Q1 is ruled** (card `datasec-oxpd-n2-secrets-writer-1130`, choice a, ruled_ts 2026-11-30T06:56:06; read by `decision_queue.sh show <id>` into `<d>/card.txt`, the id once in it). The kit's R7 = Key Vault Secrets Officer, the agent login, scope the vault `oxpd2-mock-kv` only, under the owner sign-in in the same form as R1 to R6, read back by `rolecheck`, printed with its principal masked to the first 8 in STATUS, BOARD.md and the RESOURCE LIST. Its UNDO line is conditional on his word (never run). The kit text cites "the product owner's 2026-11-30 ruling" (no card id, no name: scanned 0, control 1 each).
- **S9 is fillable by program:** X132's `MANIFEST-X132.json` (sha256 `912ac837...d4e5`) and `s9-values.json` (`dbb420aa...4a9e`), both re-hashed equal to X132's STATUS. `params2278.py` reads the values, never retyped. `az2278.py` hashes each artefact against the manifest before its upload.
- **The azbridge Depends gap is closed in the kit without a code change:** Step 9 (before any restart) runs J11 (`dpkg -s` of all 34 names, then `apt-get satisfy --simulate` over the package's Depends string). Only if apt names packages to install does J12 run (`apt-get satisfy -y`, lock timeout 300 s, once). Then J11 must read 0. A failure stops before any boot can reach `boot.sh:250`'s `dpkg -i`. New M8 judges boot 2 and boot 3 (`azbridge: skipped not configured (HTTP 403|404)`, J8 `azbridge ... install ok installed`).
- **Main has not moved:** `ca735b72` (07:06:18 and 07:23:21); `compare ca735b72...main` = identical, 0 files. Open pull request 89 only: 21 files, `src/` 13 and `tests/` 8, `deploy/` and `packaging/` 0.
- **Spend:** existing A$11.81 (RELAYED from r1: the agent login is logged out, 07:09:45) + new A$76.73 (RELAYED from r1: the template is unchanged) = A$88.54 of A$120. R7 adds A$0 (DERIVED).

## Spend table (A$ a month, always on)
| Line | A$ | Instrument |
|---|---|---|
| Existing, both groups (private endpoint, two zones, two vaults, Relay idle, Log Analytics capped, network) | 11.81 | RELAYED from r1 (retail API 02:03:28). Not re-read: `az account show` under `.azure-oxpd2-sp` gave `ERROR: Please run 'az login' to setup account.` rc 1 (MEASURED 07:09:45) |
| VM Standard_B2ls_v2 | 54.75 | RELAYED (r1 MEASURED meter) |
| OS disk E4 / data disk E6 | 4.64 / 9.28 | RELAYED (r1 MEASURED) |
| Public IP Standard static | 5.18 | RELAYED (r1 MEASURED) |
| Storage + boot diagnostics | 2.88 | ESTIMATE (the artefacts are 0.30 GB, MEASURED `ls -l`: about A$0.01 of Hot LRS; boot-diagnostics storage UNMEASURED) |
| NIC; R1 to R7; 3 secrets; J12 inbound packages | 0 / ~0 | DERIVED (no meter for a role assignment or for inbound transfer); egress UNMEASURED |
| **New** | **76.73** | arithmetic |
| **Environment after** | **88.54 of 120** | arithmetic (headroom 31.46; with the lab kit's listeners later: 116.28) |

## r1 to r2 change list (each with its kit line, by `grep -n` over the r2 kit)
1. Status: from NOT STARTABLE to STARTABLE once stamped (`:5`).
2. BASE re-read: unchanged, compare identical, pull request 89 does not touch deploy or packaging paths (BLUF `:16`). S2 is unchanged.
3. R7 ruled: the authority quoted, with the 2026-11-30 addition to grant line 11 (`:29` THE AUTHORITY), the role table row (`:96`), Step 10 with R7's STATUS line (`:111`), RESOURCE LIST row (`:148`), FOR RECORDS and FOR TUESDAY, NOT DECIDED 4, Q1 marked answered.
4. S9 filled from X132's files: FACT 7 (`:60`), the Step 13 uploads hashed against the manifest (`:114`), the S9 slot naming the manifest and values sha256 (`:234`), REFUSE AT ONCE.
5. The azbridge Depends: BLUF 6 (`:21`), FACT 4 network (`:57`), FACT 5 Depends (`:58`), Step 9 (`:110`), M8 (`:134`), the lock limit (`:135`), shapes S-9 to S-11 (`:183`), property P7, Q10 (`:216`).
6. The tools built: THE TOOLS (`:80`). The work moved from typed az arguments to ENTRY names (shorthand `RA <label> <entry>`); Step 1 gains two selftests and `debcheck` (`:102`); Step 2 is `T ids` (`:103`).
7. Spend: R7's line and the existing line marked RELAYED, not re-read (`:39`, `:46`, BLUF 8 `:23`).
8. Window: READY = Step 0 + 210 minutes (r1 had 180), for Step 9 (`:101`, S7).
9. The launch line points at the r2 file (`:235`).
10. J8 now also lists `azbridge`; J10 prints `tpm0: present|absent`; J9 labels its two codes (`imds`, `wireserver`). The steps were renumbered 0 to 20 (r1 had 0 to 19).

## Facts re-measured (instrument)
- Main `ca735b72b52112065bf39007f09b6273991de23e` (`gh api -X GET commits/main`, 07:06:18 and 07:23:21); compare `status=identical ahead=0 behind=0 files=0` (`<d>/ev/gh-reads.txt`); open pull requests 1 (#89, head `338f49e8`; `<d>/pr89-files.txt` 21 lines, `^(deploy|packaging)/` 0, `^src/` 13).
- The seven deploy and packaging files at BASE: `git hash-object` equal to the tree's blob ids; sha256 prefixes equal to r1's (`<d>/base/`).
- `main.bicep:185` `allow-out-internet-443` (priority 150), `:99` the archive comment, `:489` to `:493` the image (Canonical `ubuntu-24_04-lts` `server` `latest`); `cloud-init.yaml:9`, `:17` (`https://azure.archive.ubuntu.com/ubuntu/`), `:21` `package_update`; `boot.sh:250` `dpkg -i`, `:260` the skip line (`grep -n -F`).
- Card: `decision_queue.sh show datasec-oxpd-n2-secrets-writer-1130` rc 0, 13 lines, ruling `choice='a'`. Grant line 11 now carries the 2026-11-30 addition, and line 21 is unchanged (`awk`).
- Project `CLAUDE.md` 89 lines; `:7`, `:59`, `:60`, `:61`, `:82`, `:83` as quoted (`awk`). Model row `model-routing.md:108` G1, `models_latest.json:17` `claude-opus-5-5`.
- `az2278.py debcheck` over X132's package: the manifest's sha256 equal to the pin, the package's sha256 equal to the manifest, `DEBCHECK: EQUAL (34 names in 8 clauses)` (`<d>/debcheck.out`).
- Selftests: `az2278.py --selftest` `SELFTEST: 57 of 57 PASS` (rc 0, stderr 0, run twice; the final sha at 07:18:25). Mutants FIRED: no scan 5 FAIL, no identity 7, no proof 3, no scope rule 2 (`<d>/ev/mutants.txt`). `params2278.py --selftest` `SELFTEST: 15 of 15 PASS`; mutants: zeros allowed 3 FAIL, diff off 1. Both selftests ran only against stubs and synthetic files, plus read-only REAL-input cases: X112 STATUS:33 and X126 STATUS:219 give the same pair; BASE + s9-values give 4 changes, build sha256 `569e77a2...`, and the check PASSES.
- `<d>/demo.py`: ONE run of the tool's own functions in the kit's step order against the stub, with the REAL records, manifest and package (`<d>/demo-run.out`, rc 0, stderr 0). The kit's quoted tool lines were copied from it (`IDS: OK ...`, `BOUNDARY: REFUSED AS REQUIRED (AuthorizationFailed, object id 09f44963...)`, `PRINCIPALS: OK agent 09f44963...`, `ROLECHECK ... PASS`, `ARTEFACT ...`, `LOGGED-OUT: PASS`).
- J1 to J12 each `sh -n` rc 0 (`<d>/ev/sh-n.txt`); `az2278.py list` 52 entries (agent 37, owner 15).
- Lane absent (zsh glob no match); no B2278 file in Briefs (count 0); panes: `%770 Datasec/OXPd2-X134` only (`<d>/ev/reads.txt`).

## D-decisions (the drafter's, each open to Tuesday)
- D1 The seat names ENTRIES, not az arguments. Exact-match of long typed arguments (r1's form) invited typos in run-command scripts. The tool's table is the closed list, `list` prints it whole, and the selftest checks that no entry carries a banned token.
- D2 Identity before EVERY verb, reads included (r1's parents checked only before writes or what-ifs). The boundary proof is a precondition of every entry after the probe, read from the probe's saved stderr.
- D3 Tenant and subscription come from the records at run time (`ids`). The 8-hex prefixes `ec01829b` and `a6b8fe11` are the only fixed parts, as a cross-check.
- D4 The TLS pair is made and written in ONE tool run (`kv-tls`), so the key and the certificate match without the key ever touching disk.
- D5 J11 decides with apt's resolver and not with `dpkg -s` alone: on 24.04, `libgcc1` and `libssl3` are likely provided by renamed packages (DERIVED, UNMEASURED), so `dpkg -s` would read them as "not installed". `dpkg -s` of every name is still printed, as the commission asked.
- D6 J12 only when J11 names packages. Every `Inst` line must belong to the 8 clauses or the seat STOPs.
- D7 The existing spend is a constant in the tool (A$11.81). Step 5's live inventory is the check, and an unlisted billing row STOPs.

## Q-questions for Tuesday (each with its default; none STOP-CLASS)
- Q-A (S4, Q10) J12 installs missing Depends on the VM from its own archive. Default a: yes, as the template's own design (`main.bicep:99`) and cloud-init's `docker.io` already do; nothing is downloaded to the Mac, so `CLAUDE.md:83` is not touched. Alternative b: STOP at J11's output and ask.
- Q-B The existing A$11.81 is RELAYED, not re-read (logged out). Default: proceed on it; Step 5's inventory is the live check. Alternative: have the seat run `cost2176.py` plus an inventory pricing before Step 8 (it already does Step 3).
- Q-C The window grows to 210 minutes. Default: accept.
- Q-D The TLS and Q2 to Q9 answers carry r1's answers file. Default: S4 copies them from `2026-11-30_B2278_TUESDAY-ANSWERS.md` in words.

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | Made by or present at |
|---|---|---|
| 0 | the kit, S1 to S9 | Tuesday's stamp |
| 1 | `<src>` 5 tools; X132 manifest and files | present (MEASURED sha256) |
| 2 | X112 STATUS:33, X126 STATUS:219 | present (the selftest's REAL RECORDS case) |
| 3 | `cost2176.py`; the retail API | Step 1; Microsoft |
| 4 | the login file; `ids.json` | present; Step 2 |
| 5 | the login; the probe's logs | Step 4 |
| 6 | the origin at S2; BASE, s9-values; the Bicep CLI | GitHub; present (MEASURED) |
| 7 to 8 | the built set; `deploy.parameters.json` | Step 6 |
| 9 | the VM (cloud-init done) | Step 8 |
| 10 | `principals.json` agent and vm; the vault and containers; the owner sign-in | Steps 4 and 8; present (owner logged in: UNMEASURED) |
| 11 | R7 | Step 10 |
| 12 | the three secrets | Step 11 |
| 13 | R6; the S9 files | Step 10; Step 1 |
| 14 to 16 | R1 to R5, secrets, blobs, Step 9's Depends | Steps 9 to 13 |
| 17 to 18 | `logs/after.out`; the login | Step 17; Step 4 |

## UNMEASURED (named in the kit)
Every Azure answer (NEVER RUN: neither tool has met the real az). Whether `/dev/stdin` works as az's `--file` on this Mac with a pipe. Which Depends the 24.04 image already holds. apt's exact summary wording on this image. Whether run-command works under the outbound deny (Q5). The dpkg lock at boot. The existing spend live. Whether the owner is logged in. The role-propagation wait. The boot-diagnostics storage price. Egress.

## Outside-the-fences disclosure
- One `az account show` under the agent login's folder (the commission's read verb). It printed only the logged-out error; no other az verb was run.
- `gh api -X GET` only, under the project's `GH_CONFIG_DIR`.
- No file in the project folder or repository was written. Reads: X126, X112, X90 and X132 lanes and STATUS files, project `CLAUDE.md`, the 4_Credentials listing (names and modes only; no content opened).
- The az2278 selftest ran the real `/opt/homebrew/bin/openssl` to make a throwaway self-signed P-256 test pair. The stub captured it in `<d>/selftest-tmp/b2278-az-selftest-*/stdin.log` (selftest scratch, not a credential of any system; never published). Move that folder to `<d>/_quarantine/` if preferred; nothing was deleted.
- No mail, cards, board posts, Artifact or Docs use. No cd.

READ-WHOLE-BY-TUESDAY of this report: not a slot (the kit holds the slots).
