STARTABLE: PARTIAL. Lane S (kit X230, the server's verbs) is YES on the stamp (`stamp_check.py` rc 0, 97 of 97 claims measured). Lanes R and V (Azure) are NO until an Azure tool `az2552.py` is built (Q-T1: a tool drafter B2552T tonight) and, for R0's two role rows, his owner sign-in is still valid; S-RUN (the device run) is not drafted.

## BLUF
1. **Option b is smaller than B2548C's verdict said.** The server-to-lab hybrid connection `lab-to-site` already exists, made by X92 for exactly this direction (design v2 `B2169:85`: "server → printer (443/7627/631)"); only two role rows are missing. The server already holds a device table carrying each printer's address, pin and admin-password secret name, plus the store-backed client the panel uses. What is missing in code is only an entry point.
2. **PLAN** (`2026-12-03_B2552_PLAN.md`) has 7 lanes. **R0**: two role rows, under his sign-in. **R1**: the VM's azbridge `LocalForward 127.0.0.1:7627 -> lab-to-site`, by a new version of the `azbridge-config` secret. **R2**: the Mac's `-R lab-to-site:192.168.8.157:7627`. **R3**: one TLS handshake from the VM, judged against the M577 pin. **V-a**: the admin password and a 32-character store key into `oxpd2-mock-kv`, on stdin, MATCH checked in-process. **V-b**: the VM's boot env, `Secrets__*` and one device-table entry; the proof is 401 rather than 503. **S** (kit X230). **S-RUN**. New spend is about A$0.05 for a two-hour listener (ESTIMATE).
3. **KIT X230** (`2026-12-03_B2552S_SEAT-X230_oxpd2-server-onboard-agent-verb.md` + `.measured`) adds two verbs, `secret-put` and `oxpd1-onboard-agent`. It touches 10 paths, adds 20 cases and 9 mutants, with one G1 gate.
4. **Friday:** S can be in X226's image only if it lands before X226's stamp. **X228 should skip its uncredentialed agent** (A1, K2): a listed agent blocks the credentialed run.

## Facts (instruments; OXPd `main` `b7757fef`, re-read at 18:35:09, open pull requests 0, `matching-refs/heads/b2552` 0)
- `main` moved during drafting from `cea60291` to `b7757fef` (pull request 159, X222). The change is 14 files, all under `tests/`. `diff -rq` of the two tarballs' `src/` printed `SRC-EQUAL`.
- **The hybrid connections:** X129's parameters list `lab-to-site`, `lab-to-server` and `lab-admin`. I read them with a masked print of `.tools/b2278-x129/deploy.parameters.json`; key-named values were not printed. Their records:
  - X92 STATUS `:167` `MADE hc-site ... A$0/month until a listener connects (A$0.019/h each then)` (RELAYED).
  - Design v2 `:85`, `:163` and `:266` (MEASURED `grep -n`): VM Sender and lab Listener on `lab-to-site`.
  - C-161 (`CLARIFICATIONS.md:2212`): the lab principal's one role row is Sender on `lab-to-server`.
- **Role writes need his sign-in.** The agent login is barred from role assignments (`EXPIRING-GRANTS.md:26`). Non-CA role assignments are done by an agent under his sign-in (`:16`). Precedent: X143's `owner` mode, `dep2339.py:78`.
- **Server pieces:**
  - The device table: `PanelDevices.cs:16`, `:33`, `:81`.
  - The client from the table, with the password from the store: `Oxpd1PanelScanStarter.cs:44`, `:78`.
  - The callback hash store: `ServerHost.cs:101`, `SecretStoreCallbackHashStore.cs:18`.
  - The pin-only certificate check: `Oxpd1Client.cs:375`.
  - The whole of `Program.cs`: `:5`.
  - The only csproj naming the Onboarding project is its test project (`grep -rl`).
  - IVT census: 34 lines, 0 to a non-test assembly.
- **The store key must be 32 one-byte characters.** The store requires "exactly 32 bytes" (`Secrets/README.md:32`). The boot writes `value.encode("utf-8")` (`boot.sh:44`). With `--encoding base64`, az stores base64 TEXT (installed CLI 2.92.0, `keyvault/_validators.py:89`-`:109`, MEASURED). `--file /dev/stdin` is the measured form for writing a secret (`dep2339.py:214`).
- **Today the VM's store cannot open:** `compose.json` holds `Secrets__` 0 times (control `Suite__HostName` 1). Secret names come from `main.bicep:409`.
- **Records:** C16 is not built (`02_architecture.md:1395`). WP1.11 is "not started" (`03:45`). C-176 requires his word before anything wires the binding (`CLARIFICATIONS.md:2344`). Option b gives that word (card print `<d>/card_datasec-oxpd-lab-credential-issuer-1203.txt`, ruled b at 18:14:19). The window card is ruled a at 18:14:22.
- **X228 conflict:** the credentialed run refuses a listed agent (Onboarding README C2 `:95`). X228's Q2 keeps A1 (kit X228 `:63`).

## D-decisions (Tuesday's defaults; each is a Q in the kit or plan)
- **D-S1:** a server verb, not an admin route.
- **D-S2:** IVT from Onboarding to Server.
- **D-S3:** the agent alone.
- **D-S4:** `secret-put` limited to `oxpd1/admin/`.
- **D-S5:** the seat writes the code and the mutant rows to frozen names, lines and codes. This is new for this seat: the drafter compiled nothing.
- **D-P:** reuse `lab-to-site`.
- **D-P:** a loopback bind on the VM, with a one-off host-network container for S-RUN.

## Questions for Tuesday (each with its default)
- **Q-T1 (STOP-CLASS):** commission B2552T tonight to build `az2552.py` (PLAN section 3: closed entry list, selftest, mutants) and to draft the R and V kits around it. Default: yes.
- **Q-T2:** stamp X230 tonight, so that it can land before X226's stamp. If it lands later, a second image deploy is owed. Default: yes, and hold X226's stamp until X230 lands or until 09:00, whichever comes first.
- **Q-P1 to Q-P8 (PLAN section 4) and Q-S1 to Q-S7 (kit):** the defaults as written there. Q-P8 is X228 on Friday without A1 and K2, with K2 moving to S-RUN.
- **Grant register (`EXPIRING-GRANTS.md:18`):** proposed replacement for the scope cell's sentence "Admin credential only from TUESDAY/4_Credentials/.env by name.":
  > "Admin credential by NAME only: from TUESDAY/4_Credentials/.env and, by Kam's live-board ruling of 2026-12-03 18:14 (card datasec-oxpd-lab-credential-issuer-1203, b "Server issues it, as designed"), as ONE copy in the vault oxpd2-mock-kv (secret `oxpd-m577-admin-password`, written by the OXPd agent login on standard input, never printed), staged to the mock server VM and imported into that server's own secret store under `oxpd1/admin/m577`; nowhere else. Removed from the vault, the VM and the store when this grant ends or he says so."
  Default: amend it before V-a runs.
- **Q-T3:** if his owner sign-in has expired, R0 needs him to sign in once at the Mac. That is a KAM ACTION, not a decision. Default: card it only when the tool's `account-show` in owner mode fails.

## NEEDS KAM
None. Each choice above stays inside his ruling b, his 15:59:23 resource grant and the 11-27 owner-steps and printer grants. A conditional sign-in (Q-T3) is an action. The 192-bit lab store key (Q-P2) is a lab-mock limit; the shipped design is unchanged.

## UNMEASURED
- Whether his owner sign-in is valid.
- Whether the VM's azbridge sender on `lab-to-site` signs in with its managed identity.
- Whether the NSG lets a sender over the private endpoint (`main.bicep:101`, `:137`).
- Whether the Key Vault `set` answer carries the value in CLI 2.92.0.
- Whether the container's `/run/secrets` meets the store's parent-folder rule.
- How the release guard counts change (the Onboarding assembly's files).
- How the M577 presents Basic.
- The M577's current agent list.
- Whether X230's code compiles.
- The lab principal's certificate expires 2026-12-30 (`CLARIFICATIONS.md:2212`).

## Outside the fences
- **Writes:** I made no write in any project. I wrote only these 4 files and scratch under `fleet/state/s372/d2552/`: `base`, `base2`, two tarballs, `seat-tools`, `tools/fill.py`, two card prints and `stampcheck.out`.
- **Git:** `gh api -X GET` only, under OXPd's `GH_CONFIG_DIR`.
- **Other calls:** none to Azure, a device, a printer, the relay or a tenant.
- **Credential:** no value was opened or printed. I read `envsecret.py`'s header only. The X129 parameters were printed with every key-named value masked.
- **Cards:** read by `decision_queue.sh show <id>` into scratch.
- **Sidecar:** of its 97 lines, 66 were filled by a program that counts each literal in its first matching source (`tools/fill.py`). 10 are prose fragments that the scanner picked up. 21 were measured or explained by hand. Tuesday should spot-check five.

DONE B2552: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552_PLAN.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552S_SEAT-X230_oxpd2-server-onboard-agent-verb.md /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552S_SEAT-X230_oxpd2-server-onboard-agent-verb.md.measured /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2552_DRAFTER-REPORT.md
