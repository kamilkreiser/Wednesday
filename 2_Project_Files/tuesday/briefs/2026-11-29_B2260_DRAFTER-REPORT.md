STARTABLE: YES (with two STOP-CLASS questions, Q1 and Q2, that Stamp S4 must answer in words; both defaults are built into the kit)

# B2260 DRAFTER REPORT: lane N2, seat X126, the server VM template and boot (OXPd_2)

Read-only drafter (Opus) for Tuesday s342, commission `tuesday/briefs/2026-11-29_B2259-B2261_OXPD-N1-N2-N3-KITS_COMMISSION.md`, section B2260 only. `DRAFTER_RULES.md` read whole (102 lines). Clocks by `date`: first `Sun 29 Nov 2026 20:48:14 AEDT`; last GitHub read 21:10:49; kit written about 21:05 and edited to 21:12. Scratch `fleet/state/s342/d2260/` (BASE files by GET under `base/`, the seat tools under `seat-tools/`, the scripts under `scripts/`, the evidence files `ev_*.txt`, `az2260-list.txt`, `claims.txt`, `stampcheck.out`).

Kit: `tuesday/briefs/2026-11-29_B2260_SEAT-X126_oxpd2-n2-server-vm-template.md`, 274 lines, 108,760 bytes (under the 120 KB cap). Sidecar `.measured`: 222 claims, 222 measured; `stamp_check.py <kit>` exit 0 (MEASURED, `stampcheck.out`).

## BLUF
1. **The kit is a BUILD kit, not a frozen-file kit.** The seat writes the 7 repository paths (`deploy/azure/main.bicep` and `README.md` changed; `packaging/linux/cloud-init.yaml`, `boot.sh`, `backup.sh`, `compose.json`, `README.md` added) to 14 decisions (D1-D14), a closed list of 8 new resources with pinned `after` values, and one expected NSG `Modify`. It also writes three lane tools to a specification: the judge `whatif2260.py` (derived from the stamped `whatif2189.py`, J1-J10), the static checks `checks2260.py` (S1-S10), and the boot cells `bootcheck2260.py` (B01-B14, run against local fakes under `/bin/bash` 3.2). The tool that holds the login is frozen: `az2260.py` is the drafter's, five exact replacements over the stamped `az2189.py`.
2. **Two findings change the lane plan's outline. Both are STOP-CLASS questions.**
   - **Q1, the outbound path.** The outline (B2258 §3) says "no public IP". The plan it cites, B2169:45, has a Standard public IP on the NIC with every inbound flow denied, priced at A$5.18. Seat X92's `cost2176.py` prices that IP inside the A$116.28 total. A VM with no public IP and no NAT gets out only through default outbound access, and whether the subnet has that is UNMEASURED. Default **a**: the public IP, inbound denied.
   - **Q2, the secrets at boot.** B2169:43 and the outline say the VM copies its secrets "into the local store". The store takes values only through its in-process `Put` (`Secrets/README.md:7`) and has "No Key Vault provider" (`:159`). The tree at `e0419ca0` holds no command that puts a value into it. Default **a**: the boot stages the named vault secrets in a memory folder that the container reads. TLS goes through Kestrel's PEM path settings, with no `Suite:Tls`. The importer is owed to a Server lane, which would be a STOP for N2 if built inside its paths.
3. **P5, the cost, uses seat X92's `cost2176.py` unchanged** (byte-equal, `cmp`). It prices the whole plan, VM B2s, E4, E6, public IP, backups estimate, listeners, PE and zones, from the public retail price list. X92's saved `costs.json` reads 116.28 at 2026-11-27 22:18:27 (MEASURED by program). PREDICTED: `PLAN TOTAL: A$116.28 of A$120 (always on)` if no meter moved.
4. **No new paid resource outside the priced plan. No registry.** Image delivery is the lane plan's Q3 default as Tuesday took it: a `docker save` tarball in an `images` container of the backup storage account, read by the VM identity and verified by sha256 before `docker load`.
5. **The proof:** `bicep build` with 0 warnings, the static checks, and 14 boot cells. Then what-if green: the 11 resources as lane AZ-1 judged them (NOISE N1-N6 kept), the NSG `Modify` on its rules only, and the 8 `Create` rows with pins. Ten mutants follow, one per new resource plus the NSG and the boot data. Last come the inventory and deployment `same` checks, and logout.

## FACTS RE-MEASURED (instrument named)
- Origin by `gh api -X GET` at 20:49:09 and 21:01:40:
  - main `e0419ca0a8fbab3152d61b56710c32c948ab2896`, tree `11d2d5cb...`, parent `b893a4cc`.
  - Open PRs 1 (82, `b2239/x122-mailflow-slice2`).
  - `matching-refs/heads/b2260` 0 (control: `heads/b22` 15 rows).
  - `.private` true, `.permissions.push` true.
  - Compares against main: b2239 0 of 8 files and b2240 0 of 7 under `deploy/` or `packaging/`. b2245 is now on origin: 2 files (`Oxpd1Scan.cs`, `ScanTests.cs`).
- BASE files by GET (raw) at `e0419ca0`:
  - `deploy/azure/main.bicep`: 272 lines, 7,744 B.
  - `deploy/azure/README.md`: 53 lines, 3,439 B.
  - `packaging/linux/Dockerfile`: 9 lines, 529 B. It is the only file in `packaging/linux/`.
  - `ci.yml`: 218 lines.
  - Server README: 184 lines. Secrets README: 232 lines.
- Pointers, each by `grep -n` or `awk`:
  - `main.bicep:3`, `:49`, `:57`, `:59`, `:145`, `:233`, `:269`-`:272`.
  - `README.md:17`, `:46`.
  - `ci.yml:52`, `:211`, `:218`.
  - Server `README.md:6`, `:89`, `:92`, `:124`, `:134`.
  - Secrets `README.md:7`, `:159`.
  - `Dockerfile:8`.
  - `CLAUDE.md:7`, `:55`, `:58`-`:61`, `:82`, `:83`.
  - `model-routing.md:108`; `models_latest.json:17`.
  - `cost2176.py:70`, selftest at `:140`, 5 checks.
  - `whatif2189.py` 706 lines; `DECLARED` :47, `judge_doc` :200, `do_judge` :290, `apply_edit` :316, `do_build` :323, `selftest` :401.
- X99 evidence:
  - `wi-green.out` sha256 `f899db44...cd800`; `.rc` 0.
  - Changes: 10 NoChange, 3 Modify, 2 Ignore.
  - The NSG's before rules: `allow-out-pe-443`, `allow-out-pe-9400-9599`, `deny-all-inbound`.
  - `defaultOutboundAccess` is absent from both subnets (by program). The subnet keys are listed in D3.
  - `judge-wi-green.txt` last line is the PASS line quoted in J8.
- X92 `costs.json`: read `2026-11-27T22:18:27+11:00`, plan_total 116.28, the units as FACTS 4.
- Toolchain:
  - `az` → 2.92.0; `gitleaks` → 8.30.1.
  - `/bin/bash` 3.2.57; `python3` 3.14.10.
  - No shellcheck, yamllint or Homebrew bash; `import yaml` gives ModuleNotFoundError.
  - Bicep CLI sha256 `62cd5958...` (shasum; not run).
- Machine at 21:02:10:
  - Load 5.47 9.18 13.80.
  - Panes: `tuesday`, `Datasec/OXPd2-R353`, `Datasec/NexusAI-N190`, `Datasec/OXPd2-X124`.
  - No az process (pgrep rc 1, control tmux).
  - Lane `.tools/b2260-x126` absent; X126 in 0 brief file names.
- Tools in `seat-tools/`, 10 files, hashed in the kit:
  - `az2260.py`: `diff` against `az2189.py` is 25c25, 36c36, 45c45,46, 66a68,74, 370c378. `ast.parse` OK. `list` prints `LIST: 26 entries (13 what-if, 13 read, 0 write)`.
  - `pubkey2260.py`: makes a line, `--check` OK; the `ssh-dss` control gives rc 1.
  - `words.py`: `--control 13 of 13`; the commit message (264 B, 3 lines) is clean.
  - `cost2176.py`, `hosted3.py`, `clone.py`, `run_step.py`, `words.py`, `whatif2189.py` and `foundation.parameters.json` (X99's) are each `cmp` equal to their source.

## D-DECISIONS (each a default in the kit; full text in THE DECISIONS)
- **D1:** one template, grown (no module); only 3 landed ranges change.
- **D2:** the VM is B2s, Ubuntu 24.04, Trusted Launch, system identity, E4 OS disk, SSH key only, managed boot diagnostics, no extension.
- **D3:** the outbound path (Q1).
- **D4:** an E6 data disk with `DenyAll`.
- **D5:** a static private NIC with no NSG on it.
- **D6:** the storage account: no shared key, RBAC, TLS1_2, soft delete 7 days, two containers, no immutability.
- **D7:** the outbound rules. Allows to `AzureActiveDirectory`, `AzureKeyVault.AustraliaEast`, `Storage.AustraliaEast` and `Internet` 443 (the Q2-default deviation line), then `deny-all-outbound` 4096.
- **D8:** cloud-init as `#cloud-config` plus JSON, with 4 tokens filled by Bicep `replace()` and `loadFileAsBase64()`.
- **D9:** the secrets (Q2).
- **D10:** images by tarball and digest.
- **D11:** backups by `pg_dumpall` and a bearer PUT.
- **D12:** a JSON compose file: localhost-only port, read-only server, `pull_policy` never.
- **D13:** azbridge by digest, enabled only with a config secret.
- **D14:** the owed list.

## Q-QUESTIONS FOR TUESDAY (each with its default; the kit's Q list is authoritative)
- **Q1 (STOP-CLASS): the outbound path.** Default a: a Standard static public IP with every inbound flow denied (the priced design). The alternatives:
  - b: no public IP, using the subnet's default outbound access, only if the subnet read prints it not false;
  - c: a NAT gateway, by card only.
- **Q2 (STOP-CLASS): the secrets at boot.** Default a: staged in memory, TLS by Kestrel PEM paths, the importer owed. Alternative b: the boot stops after the image load until an importer lands.
- Q3: system-assigned identity (default) vs user-assigned.
- Q4: the storage account on a public endpoint with RBAC and no key (default) vs a service endpoint plus the lab's IP.
- Q5: the D7 list (default; it is Tuesday's lane-plan Q2 answer).
- Q6: JSON bodies for cloud-init and compose (default) vs YAML, which has no parser on this machine.
- Q7: `PIN-ABSENT` fails (default) vs a named limit.
- Q8: the seat writes the judge, the checks and the cells to the spec (default) vs a drafter re-draft.
- Q9: the `db` service now (default; the host has no database start yet) vs later.
- Q10: one template (default) vs a module.
- Q11: B2s, E4, E6 (default) vs no data disk.
- Q12: azbridge by digest (default) vs AZ-3R's own lane.
- Q13: boot diagnostics on (default).
- Q14: one G1 gate, Opus, READY at Step 0 + 300, push by + 270, pane `Datasec/OXPd2-X126`, names `b2260-x126`.
- Q15: launch now, with no az seat beside it.

## CHAIN INPUTS (DRAFTER_RULES "MEASURED LITERALS" item 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday's stamp |
| 1 | `seat-tools/` (10 files, exist), Bicep CLI (exists), `<repo>` local config (core.sshCommand, user.name, user.email present: `git config --get-regexp` printed the three keys), origin, BASE push run | drafter scratch; GitHub |
| 2 | `whatif2189.py` (Step 1 copy), X99 `wi-green.out`/`.rc` (exist) | Step 1; X99 lane |
| 3 | decisions, BASE files in the clone, `pubkey2260.py`, `foundation.parameters.json`, CLI, `whatif2260.py` (Step 2), the public price list | Steps 1-2 |
| 4 | agent login file, the agent's Azure folder (exist per X99, RELAYED) | present |
| 5 | Step 3's green build; Step 4's login | Steps 3-4 |
| 6 | final files, params, login | Steps 3-5 |
| 7 | `inv-before`, `dep-before` | Step 4 |
| 8 | staged tree, final `main.json`, `checks2260.py`, `words.py`, commit message | Steps 1, 3, 5 |
| 9 | the commit, `origin/main`, `run_step.py`, `hosted3.py` | Step 9a, fetch, Step 1 |

## UNMEASURED (and NEVER RUN)
- **NEVER RUN by the drafter** (the commission fences out tests, Bicep and az):
  - `az2260.py --selftest` (PREDICTED 36 of 36, the parent's count);
  - `cost2176.py --selftest` (PREDICTED 5 of 5);
  - every Bicep build, what-if answer, judge line, boot cell and hosted number of this lane.
  - A selftest FAIL of `az2260.py` is a kit fault (`STOPPED: NEEDS TUESDAY`), as the kit says.
- **Azure behaviour:**
  - whether what-if prints `after` for `Create` rows (handled as `PIN-ABSENT` failing, Q7);
  - whether it prints `customData` (handled as named limit L1);
  - `defaultOutboundAccess` on `snet-server`;
  - Trusted Launch on B2s;
  - the service-tag names;
  - provider registration;
  - storage name availability;
  - whether the agent login may read the 5 subscription-scope probes (a refusal is recorded, never worked around).
- **Ubuntu and the VM:** cloud-init's reading of the JSON form; HTTPS from `azure.archive.ubuntu.com`; whether the NSG deny blocks 168.63.129.16 and 169.254.169.254; Docker Compose reading a `.json` file; azbridge's service name, config path and identity sign-in; Kestrel `Certificate:KeyPath` in this repository.
- **Pricing:** the price of managed boot diagnostics (taken inside the backups estimate).
- **Not read whole:** the B2239 kit (read lines 1, 3, the section list and 283-325); B2169 (lines 33, 36-50, 174-196, 216, and the azbridge greps); plan r2 B2174 (grep only); BACKLOG (items 166 and 174 whole, the headings of 165-183); history (grep only); CLARIFICATIONS (C-109 to C-116 whole); the Server and Secrets READMEs (the pointer ranges).
- **Read whole:** the commission, `DRAFTER_RULES.md`, the B2258 lane plan, the B2191 template kit, OXPd `CLAUDE.md`, BASE `main.bicep` and `deploy/azure/README.md`, `az2189.py`, and `whatif2189.py` lines 1-330 (its selftest from line 401 was not read; the seat reads it whole).

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:** only the kit, its `.measured` sidecar (written by `stamp_check.py --init`, then replaced by the drafter's filled copy), this report, and files under `fleet/state/s342/d2260/`. Nothing was written in the project folder, GitHub, Jira, Azure, cards or mail.
- **No az, Bicep, dotnet, test or lock.** The programs the drafter ran:
  - `az2260.py list`, which only prints;
  - `pubkey2260.py`, which is local;
  - `words.py` and `stamp_check.py`;
  - its own scripts (`make_az2260.py`, `fill_measured.py`, `override.py`).
- **Project-folder reads (read only):**
  - `CLAUDE.md`, `CLARIFICATIONS.md` (tail), `BACKLOG.md` (items 166 and 174), and a grep of `history.md`;
  - the saved logs of `.tools/b2191-x99/` and the costs and tool files of `.tools/b2179-x92/`;
  - a listing of `.tools/b2176-x90/`, `.tools/b2205-x104/` and the `.tools/b*` folder names;
  - `git config --get-regexp` on `<repo>` (key names printed, not values);
  - an existence `ls` of `3_Access_Keys/github_deploy_rw` (not opened).
- **Not touched:** `4_Credentials/` beyond pointing `GH_CONFIG_DIR` at it; `Source_Documents/`; the NAS.
- **Tuesday-tree reads:**
  - lines 10 and 20 of `0_Brain/tasks/EXPIRING-GRANTS.md` (these hold card ids; the kit quotes neither id);
  - `models_latest.json` and `model-routing.md:108`;
  - the briefs B2169, B2174, B2191, B2239 and B2258, the planner's scratch `d2258/`, and the s336 tools.
- **No WEDNESDAY or FRIDAY tree, ledger, scoreboard or `briefs_staged` was read.** No `decision_queue.sh` was run.
- **Names:** two quotes in the kit that named the product owner were changed to "[the product owner's]". An underscore-aware scan now counts 0 for each ban-list name, and the `_by_Kam_` control fired.

READ-WHOLE-BY-TUESDAY: ____
