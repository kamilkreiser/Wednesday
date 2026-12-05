DONE B2660T: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/d2660T/seat-tools/vm2659.py (sha256 0838a24761cd2049072773d65fe52c624c651cc4f16ae601a9e28aec6da3d86d) | /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2660T_ADDENDUM-1_X237_tool-paths.md

# B2660T DRAFTER REPORT: the tool `vm2659.py` for kit X237 (B2659B), Part B
Tool drafter (read-only, Opus) for Tuesday s426, 2026-12-05 (work from 21:50:07 to 22:50:10 AEDT by `date`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/d2660T`.

## BLUF
`vm2659.py` is built, re-cut from `vm2570.py` on `dep2339.py` by pin. It has 5 writes, each once: up-img, upd (four keys), cmp, restart and sput-entra. The order is enforced, and 17 names are refused. It passes `SELFTEST: 301 of 301 PASS`; `DRYRUN fire: PASS (51 of 51)` and `DRYRUN refuse: PASS (309 of 309)` ran on this build's fake with main's real `boot.sh`; mutants: **59 of 59 KILLED**, with the unmutated control passing. Every az line is NEVER RUN ON AZURE. Kit X237 needs only Stamp S8 and ADDENDUM-1, which gives the tool's path. No step changes. NEEDS KAM: none.

## MAIN AND BASE (re-measured)
- OXPd main has not moved: `gh api -X GET repos/datasecau/OXPd_2/commits/main` under OXPd's GH_CONFIG_DIR at 21:50:27 printed `2e356dc0c4570c70170fd4663e94a055497db1f0 2026-12-05T08:35:51Z`.
- `vm2570.py` sha256 `98f00fed20bfd09d6ccff737d3ff215172ac09c090faf68277660543b9c8a1c2`, equal to the commission's value, so no STOP. On a byte copy (`<d>/base/`) its `--selftest` printed `SELFTEST: 202 of 202 PASS` and its `list` printed `LIST: 30 entries, 3 write entries (up-img, upd, restart), 1 probe, 12 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 1 of 1 upd template on its pin` (`<d>/base-selftest.out`, `<d>/base-list.out`).
- X238 STATUS last line (read 21:50): `READY B2659A-X238: redirect PASS | secret f2269699 to 2027-03-04 in vault entra-client-secret MATCH leak 0 | consent IN PLACE 13 of 13 | role PASS | owner sign-in stored kept | 0 VM writes A$0.00 new | NEXT kit B2659B (X237)`.
- KEPT values, each re-measured:
  - lane `.tools/b2570b-x237`, pane `Datasec/OXPd2-X237`, and the NEVER_BESIDE list (X238 included);
  - OLD image keys;
  - `BOOT_PIN` dcaece3c..., equal to `shasum` of `packaging/linux/boot.sh` at 2e356dc0 (`gh api` raw);
  - the mock root `650c9e06...`, from `shasum` of `.tools/ca-ceremony-20261201/public/root.crt`;
  - `POSTGRES_IMAGE`, RELAYED and unchanged;
  - the `jp` title, `HubStrings.cs:103` and `HubFrame.cs:33` at 2e356dc0;
  - `dep2339.py` d6b09c23...
- Lines the kit cites, each re-checked at 2e356dc0 by `awk NR==n` and equal: `SignInRoutes.cs:137/:141/:142`, `EntraOptions.cs:43/:93`, `PanelRoutes.cs:53/:801`, `ServerHost.cs:196`, server README `:380/:383/:384/:488/:492/:493`.

## THE VERB LINES (D6), quoted from `src/Datasec.Suite.Server/Oxpd1/Oxpd1OnboardAgentVerb.cs` at 2e356dc0
- `:28`: `internal const string SecretPutVerb = "secret-put";`
- `:191`: `Line(output, SecretPutVerb + ": stored " + name);` (exit `Done` = 0, `:46`)
- `:164` and `:181`: `return Refuse(output, SecretPutVerb, "value shape");`
- `:355`: `Line(output, verb + ": refused: " + word);` (exit `Usage` = 2, `:49`)

## THE TOOL (what changed from vm2570)
- **(1) `upd`, four keys.** It writes the image keys plus `SUITE_SECRET_NAMES` (X232's value plus `,entra-client-secret`). The VM-side check covers the four before values, the boot sha, `ENV-REST-SHA` and the line count; `jf` reads the fourth key.
- **(2) `cmp`, written as a program.** It is `python3 -I` on the VM, never a sed:
  - it checks that BOOT_PIN holds, that upd has run, and that compose.json's sha256 still equals jf's read;
  - it backs up with `cp -p` (0600 root) and `cmp -s`;
  - it adds the two members, and refuses if either already exists;
  - it writes a temp file with the source's mode and owner, and a second program judges it (canonical dump of the rest equal, the two ids exact) before `mv`.
  - `cmpcheck` judges from the Mac side: the rest's canonical sha equals jf's, the environment grew by exactly 2, the ids are right, the backup is byte-equal to jf's file and 0600, and the boot env is still updcheck's.
  - **Fixture shape:** main 2e356dc0's `packaging/linux/compose.json` (MEASURED) plus X232's 3 store keys and 6 device keys (RELAYED from srun2558's COMPOSE_X232). Its formatting is deliberately not the VM's.
- **(3) `bootcheck`.** It prints `secrets: ok 6 staged` as PREDICTED. A `secrets: failed` line is FAILED rc 1, a STOP, and a second restart is refused.
- **(4) `sput-entra`.** Before the stop, the script refuses unless:
  - the server runs the pinned image;
  - the staged file is plain;
  - the running server carries both ids and the 3 `Secrets__` keys;
  - the store does not already name the secret.

  It then stops the server, runs ONE `docker run --rm --pull never --network host --read-only` of the running image with `secret-put --name entra/client-secret --from-file /run/secrets/suite/entra-client-secret`, and starts the server again through `back`. `back` is on `trap ... EXIT` and is called explicitly after the verb, so every path runs it. `putcheck` passes only on that one line with rc 0, `START-RC 0`, and the server `running` the new image.
- **(5) `storecheck`.** It passes only when after = before + exactly `entra/client-secret`, with count + 1. The `js` body is X233's plus one branch that prints that name, and the selftest proves the body is otherwise X233's byte for byte.
- **(6) `pagecheck`.** It requires `/panel/entry` 200 | text/html; charset=utf-8 | titled, and `/oxpd1/signin` 302 with exactly one `JP-LOC` whose fields are `https` | `login.microsoftonline.com` | the tenant's authorize path.
  - `jp` strips `?…` and `#…` on the VM before printing.
  - A Location field holding `?#=&` is a FAIL and is shown only as `<withheld>`.
  - Proof the query never prints: in `run-final-fire`, `/usr/bin/grep -c -F` of the planted query value reads 0 in `dryrun-final-fire.out` and 0 files in the lane. Controls: the fake's `served.log` 1, the path 2.
- **(7) Refused by name:** vm2570's 12 plus `cmp-2`, `sput-entra-2`, `kv-show`, `secret-put` and `sput` (17 in all). A sput template naming another secret is refused by content, which the selftest checks with the pin re-measured.
- **Order** (`ORDER` / `WRITE_BEFORE`): precheck → up-img → blobcheck → upd → updcheck → cmp → cmpcheck → restart → bootcheck DONE → sput-entra → putcheck. A write early is exit 3. svccheck and storecheck refuse reads taken before sput-entra.
- **Fake per build.** `fakeaz <d>/fake-final` printed:
  - az `5fc668c1d02c82ce2e74e6a51494c52b6ad081108a889b5c3e18803b9300e34e`;
  - FAKE-BUILD tool `0838a247...`;
  - 9 shims, hashes in `<d>/fakeaz-final.out`.

  The fake models compose.json, `docker inspect/compose stop|start/run secret-put` (stored, `refused: value shape`, `refused: name`, `failed`), the 302 with a query, a 403 on entra-client-secret at boot, and stop or start failures. Controls: a stale vm2570 fake on PATH was refused (`<d>/dryrun-stalefake.out`), and the real az was refused before anything ran (`<d>/dryrun-realaz.out`). Neither sent anything.
- **Must-refuse cases covered** (selftest or refuse dryrun):
  - every refused name;
  - a second up-img, upd, cmp, sput-entra or restart;
  - a wrong tenant, subscription or resource group (including cmp and sput-entra);
  - upd with a differing before value, boot sha or fifth key;
  - cmp when a key exists (the program itself, and the VM file changed after jf);
  - sput-entra before BOOT: DONE;
  - a bootcheck secrets FAIL;
  - the put refused, failed, stop-failed, or the store already holding the secret, with the server running afterwards;
  - pages before (405/500) and the old-after shape (signin 200 titled) reading FAIL.

## MUTANTS
59 of 59 KILLED (`<d>/mutants-2.out`, harness `<d>/mutants_vm2659.py`, exact OLD → NEW in the file).
- The kit's six (plus k2b) are REPIN mutants: the mutated script's pin is rewritten from its own `list`, so only behaviour can kill it. They are: fifth key, cmp replacing the file (with and without its own judge), sput without the stop, sput of another name, no start after a failed put, query printed.
- 28 new-judge mutants (n01 to n28) and 24 carried from vm2570.
- The first run (`mutants-1.out`) had 2 survivors, n05 and n27. A selftest case and a refuse-dryrun world (R11) were added, and the tool was rebuilt.
- Build script: `<d>/build/build_vm2659.py` with parts `p01` to `p09`.

## D-DECISIONS (deviations from the kit's words, each stricter)
- D1: `jf` reads compose.json, and `precheck` FAILs on an existing Entra key or a parse failure. This is a STOP before any write, rather than meeting cmp's refusal after upd.
- D2: the `js` body gains the `entra/client-secret` branch. Without it, X233's body prints the name as `<another name, not printed>` and storecheck could not pass.
- D3: `cmp` rewrites compose.json with indent 2, so the formatting of other members may change; the canonical-dump judge is the kit's, and the backup keeps the original bytes.
- D4: a `secret-put` of another name is refused by two entry names (`secret-put`, `sput`) plus the template content check.
- Kit vs B2573 text (the kit wins and was built):
  - putcheck also requires the server running again;
  - cmpcheck also checks the two ids;
  - pagecheck checks the scheme;
  - the start is inside sput-entra, not B2573's separate `srv-start`;
  - B2573 says the pending sign-in "expires after 10 minutes", the kit says "expires unused"; this has no effect on the tool.

## Q-QUESTIONS FOR TUESDAY (defaults)
- Q1: accept D1 to D4. Default: yes.
- Q2: S8 takes the tool sha `0838a247…` and lines `SELFTEST: 301 of 301 PASS` and the `LIST: 37 entries, …` line from ADDENDUM-1 A1. Default: yes, after Tuesday re-runs them.

## UNMEASURED
- The VM's outbound path to `login.microsoftonline.com` and Graph.
- Whether the M577 browser renders Microsoft's page.
- The VM's compose.json bytes and shape (RELAYED X232).
- `%{redirect_url}` from the VM's curl without `-L` (the fake models it).
- Whether the host starts with the ids but no secret (DERIVED, README `:396`: read at each token request).
- Whether `/oxpd1/signin` builds the address without network access (DERIVED from SignInRoutes).
- The run-command answer cap: the largest fake answer was 1359 bytes (cmp), against a cap of about 4096.

Every az line: NEVER RUN ON AZURE.

## OUTSIDE-THE-FENCES DISCLOSURE
- No az call. The real-az control was refused inside the tool before it spawned az.
- No docker, no HTTP to any host, no write in any project.
- Git and gh were `-X GET` only, under OXPd's GH_CONFIG_DIR.
- One read-only `shasum` of the project's PUBLIC mock-root certificate.
- No credential file opened. No card or ledger read.
- Selftest temp folders were left in `$TMPDIR`.

DONE B2660T: tool sha256 0838a24761cd2049072773d65fe52c624c651cc4f16ae601a9e28aec6da3d86d | SELFTEST: 301 of 301 PASS | mutants 59 of 59 killed | addendum written | NEEDS KAM: none
