From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. ADDENDUM-1 to kit B2659B (seat X237), drafted by tool drafter B2660T (read-only, Opus) for Tuesday s426. It changes NO step of the kit; it supplies the tool's path, its hashes and the tool's own output lines the kit's Steps 2 and 4 to 12 use. Marks as in the kit. Every literal below was copied from a real run of the tool on the fake az (NEVER RUN ON AZURE), saved under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/d2660T/`.

## A1. Step 2: where the tool comes from (the kit names no source path for `vm2659.py`)
- `vm2659.py`: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/d2660T/seat-tools/vm2659.py`, sha256 `0838a24761cd2049072773d65fe52c624c651cc4f16ae601a9e28aec6da3d86d` (MEASURED `shasum -a 256`; Stamp S8 takes this value).
- `dep2339.py` (the same bytes the kit pins, `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40`): from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2570T/seat-tools/dep2339.py` (MEASURED; a byte copy also sits beside vm2659.py). The tool loads `dep2339.py` from ITS OWN folder by that pin, so both go into `<lane>/gate/`.
- `T --selftest` last line: `SELFTEST: 301 of 301 PASS`. `T list` last line: `LIST: 37 entries, 5 write entries (up-img, upd, cmp, restart, sput-entra), 1 probe, 17 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 3 of 3 write templates on their pins`.
- The selftest needs no lane, no login, no az; it runs the fake az of its own build in a new `$TMPDIR` folder (about 20 s).

## A2. The verbs (as the kit names them; no rename)
`ids`, `gate`, `login`, `prep`, `run agent <lane> <label> <entry>`, `precheck`, `blobcheck`, `updcheck`, `cmpcheck`, `bootcheck`, `putcheck`, `svccheck`, `listencheck`, `storecheck`, `pagecheck`, `result`, `plan`, `fakeaz`, `dryrun`. Write entries: `up-img`, `upd`, `cmp`, `restart`, `sput-entra` (each once). Refused by name (exit 3): vm2570's 12 plus `cmp-2`, `sput-entra-2`, `kv-show`, `secret-put`, `sput`.

## A3. What the tool adds beyond the kit's text (each a STOP before a write; none needs a kit step changed)
- `jf` also reads `/etc/datasec-suite/compose.json` (key names, the two Entra ids if present, canonical sha256 values; never another member's value). `precheck` FAILs when compose.json does not parse to a `services.server.environment` mapping or already holds `Suite__Entra__TenantId` or `Suite__Entra__ClientId`.
- `cmp` refuses ON THE VM unless compose.json's bytes are still the ones `jf` read (sha256) and `upd` has run; it rewrites the file as JSON with indent 2. The bytes of the other members' formatting may change; the judge compares by canonical dump, as the kit says, and the backup keeps the original bytes for the undo.
- `js` is kit X233's body with one branch added: it prints `RECORD-NAME entra/client-secret` by name (X233's body would print `<another name, not printed>`).
- `sput-entra` refuses on the VM, before the stop, when the running server does not carry the two ids (cmp plus the restart did not take), or the store already names `entra/client-secret`.
- `svccheck` and `storecheck` refuse (exit 4) a read taken before `sput-entra`.

## A4. Expected lines (copied from the fire dryrun, `dryrun-final-fire.out`)
- `PRECHECK: PASS (boot script = BOOT_PIN; the VM holds the four before values, no x237 backup; compose.json parses, no Entra key; suite-images-2e356dc0c457.tar absent, suite-images-86a7a2f13df5.tar listed; store RECORDS 2, no entra/client-secret)`
- `CMP: PASS (Suite__Entra__TenantId=ec01829b-fdcb-4503-9834-eb2ffbd99169 and Suite__Entra__ClientId=07ae7bd7-6179-46fa-9a69-b523a9e7b625 added; every other member byte-equal after a canonical dump; the environment +2; backup compose.json 0600)`
- `PUT: PASS (the server stopped; `secret-put: stored entra/client-secret` rc 0; the server running datasec-suite-server:2e356dc0c457 again; the store names it once)`
- `STORE: PASS (RECORDS 2 before, 3 after: the same names plus entra/client-secret)`
- `PAGES: PASS (/panel/entry 200 | text/html; charset=utf-8 | title yes; /oxpd1/signin 302 to https://login.microsoftonline.com/ec01829b-fdcb-4503-9834-eb2ffbd99169/oauth2/v2.0/authorize)`
- `RESULT: server datasec-suite-server:2e356dc0c457 | boot ok done secrets 6 | health ok | listener 1 | store 2 kept + entra/client-secret | entry 200 titled | signin 302 to login.microsoftonline.com | 5 Azure writes (up-img, upd, cmp, restart, sput-entra), A$0.01 new`
The tool's plan prints the kit's work as Steps 4 to 12 (its own numbering; the kit's Step numbers govern).

## A5. UNMEASURED (unchanged from the kit, plus the tool's own)
The VM's outbound path to `login.microsoftonline.com` and Graph; whether the M577 browser renders Microsoft's page; the VM's compose.json bytes and shape (RELAYED from X232: main 2e356dc0's file plus three store keys and six device keys); the VM curl's `%{redirect_url}` on a 302 without `-L` (the fake models it from curl's documented behaviour); whether the host starts with the two ids and no secret in its store (DERIVED: server README `:396`, the secret is read at each token request). Every az line: NEVER RUN ON AZURE.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s428 23:20 AEDT Sat 2026-12-05 (31 lines, Read tool, no cut; part of kit B2659B as its S1 says)
