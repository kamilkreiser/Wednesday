# VERDICT B2664 | G1 gate read of seat X237 (kit B2659B, READY 23:42:11), written 23:50 AEDT Sat 2026-12-05

Reviewer: read-only G1 gate (Opus). I ran no az, ssh or docker command and made no Microsoft sign-in. I made no HTTP request. I wrote nothing in OXPd_2: `find <lane> -newer <ref 23:45>` found 0 files, against a control of 7 files in my scratch folder. My only run of the tool was `vm2659.py --selftest` with `python3 -I -B` and TMPDIR set to scratch. It returned rc 0 with last line `SELFTEST: 301 of 301 PASS` (E4). Lane tool sha256 values: vm2659.py `0838a247...3d86d` and dep2339.py `d6b09c23...ad4c40`. Both match S8.

Sources, each read whole with the Read tool: STATUS (137 lines, 21985 B, the counts Tuesday gave), the kit (121 lines), ADDENDUM-1 (31 lines) and ANSWER-1 (sha256 `7870552d...4e48`, equal to the value STATUS cites). From the lane I read BOARD.md, UNDO.md, deviations_x237.md, ledger.json, gate.json, inputs.json, ids.json, beside.txt, all 5 attempt-*.json and all 11 judged/*.json. In vm2659.py I read the judges at :976-:1128 and :1133-:1676.

**How many logs I read (the logs folder has 271 entries).** I read every `.cmd/.entry/.rc/.out/.err` of all 27 run labels whole (about 130 files). I read 14 of the 24 step consoles whole. The other 10 I checked by grep for `IDENTITY: PASS`, `RC 0` and the SECRET-IN-OUTPUT line. I read all 8 small Part A logs whole. The 25 `*-id.out` files hash to one value, 25 of 25, and every `*-id.rc` is 0. For clone, list, selftest, plan, plan2 and x-publish I read the tails and ran counts (x-publish `warning|error` 0, control `Restored` 20).

## Q1: each judge PASS against the log it rests on (each event is shown in the log itself, not only by a file existing)
| Judge | Log | What the log shows |
|---|---|---|
| PRECHECK | jf-1.out, blob-1.out, js-1.out | The boot sha equals BOOT_PIN. Each of the four keys is on 1 line at its D2 before value. `BACKUPS none`, `CMP-PARSE yes`, both Entra keys `absent`. blob-1 lists 86a7… but not 1dd593…. `RECORDS 2` (names match) |
| BLOB | up-img.out (rc 0, `--overwrite false`), blob-2.out | `suite-images-1dd593c6d143.tar` at 278043648 bytes, the same size prep recorded. 86a7… still listed |
| UPD | upd.out | `UPD-OK`. The four after values are each on 1 line. ENV-REST-SHA `99c1b3a4…` and ENV-LINES 14 are unchanged. Backup `boot.env` `-rw------- 0 0 807`. CMP-RAW-SHA has not changed yet |
| CMP | cmp.out | `CMP-OK`. Members 14→16, holding the two ids. REST-CANON is equal before and after (`77d04845…`). The backup's raw sha equals jf's (`ba91565f…`), and CMP-BACKUP-ENTRA is 0 |
| BOOT DONE | restart.out (`Succeeded` 12:32:46→12:33:13Z), j1-2.out | New BOOT-ID `be6339e0…`, not `5636c979…`. The boot printed `image: ok loaded suite-images-1dd593c6d143.tar`, `azbridge: ok installed and enabled`, `containers: ok compose up` and `boot: ok done`. Earlier, j1-1.out had shown only up to `secrets: ok 6 staged` |
| PUT | sput-entra.out | `SERVER-STOPPED yes`, `VERB-RC 0`, `VERB-OUT secret-put: stored entra/client-secret`, `START-RC 0`, `SERVER running datasec-suite-server:1dd593c6d143`, `RECORDS 3` |
| SERVICES | j5-1.out, jh-1.out, jz-2.out | Both CTR lines show running on the expected images. `HEALTH-RC 0`, `HEALTH-BODY ok`. azbridge is active as pid 2320, started at epoch 1796474025, which is 1 s after its config (1796474024) |
| LISTENER | hyco-2.out | `listenerCount 1` at 23:40, 3 minutes after BOOT DONE |
| STORE 3 | js-1.out → js-2.out | The 2 names are kept and `entra/client-secret` is added. `RECORDS 3` |
| PAGES | jp-2.out | `/panel/entry` http 200, `text/html; charset=utf-8`, size 782, title yes. `/oxpd1/signin` http 302, with JP-LOC scheme https, host login.microsoftonline.com and path `/ec01829b-…/oauth2/v2.0/authorize`. No query was printed |
| Boundary probe | outside.err, step4_outside.console | rc 1 with `AuthorizationFailed` on `Microsoft.Resources/subscriptions/resourcegroups/write` for `oxpd2-boundary-probe-x237`, then `BOUNDARY: REFUSED AS REQUIRED` |
| LOGGED-OUT | logout.rc 0, acct-after.err, step12_acct-after.console | `ERROR: Please run 'az login' to setup account.` rc 1, then `LOGGED-OUT: PASS` |
Every PASS has a log. No PASS is missing its log. (Finding F1 covers the judges' own verdict lines.)

## Q2: writes and money (my own count)
The ledger has 5 entries: up-img, upd, cmp, restart, sput-entra. There are 5 attempt files, one per write, at 23:30:51, 23:31:24, 23:32:01, 23:32:46 and 23:37:45, which is the kit's order. The console LEDGER counters run 1 to 5 with no repeat.

All 52 `.cmd` files, grouped by verb:
- 27 account show
- 14 run-command invoke: the 3 writes upd, cmp and sput-entra, plus 11 reads
- 2 blob list, 1 blob upload
- 1 vm restart
- 1 get-instance-view
- 2 resource show
- 1 role assignment list
- 1 group create, which is the probe that was refused
- 1 login and 1 logout

The write-verb grep found only up-img, restart and outside. **No write ran twice, and every write that ran is one the kit names.** The tool's `order_ok` (:984) refuses a second attempt. The money is A$0.01 a month, for the blob only (ESTIMATE). Not tested: an az call made outside the tool would leave no log here. I did not open 4_Credentials, by the limits.

## Q3: DV-1, DV-2, DV-6 and what reached the VM
None of the three changed the image, the env or the secret (E1). The tool prepared imgsha `494ee0e8…2b88`. These all match it:
- The up-img rehash `494ee0e8…2b88` equals prep's value.
- My own rehash of `<lane>/out/suite-images-1dd593c6d143.tar` gives `494ee0e8…2b88` at 278043648 bytes.
- The blob is 278043648 bytes on Azure.
- upd wrote `SUITE_IMAGE_SHA256=494ee0e8…2b88` on the VM.
- boot.sh :238 runs `verify_or_quarantine` against that sha before `docker load`, and j1-2 shows `image: ok loaded`. So the VM loaded exactly these bytes.

The DV-2 tarball's server manifest is `be85ba4b…` with config `b8b2d0ca…`. Both are equal to the manifest and config in docker_build_x237.out. The `--platform` save dropped only the attestation manifest. DV-1, starting Docker Desktop, affects only the Mac. DV-6 changes only beside.txt and the gate, and the gate stayed OPEN only for X281. The secret never touched the Mac.

Not tested: the postgres image id against `ce811508…`, because docker was not allowed. The tag matches, and the db container was not recreated.

## Q4: secret handling (E3, counts only)
- **Entra secret-prefix pattern:** positive control 1, logs 0 of 271, lane files 0, STATUS 0, literal `Q~` 0.
- **Long base64 runs of 40 or more:** positive control (inputs.json) 1. There are 246 runs in 12 files: 201 hex40 git refs, 40 hex64 sha256 values, and 5 that are not hex. The 5 are the Azure action path in outside.err and step4_outside.console (2+2) and the selftest TMPDIR path (1).
- **Tool counter:** `SECRET-IN-OUTPUT: stdout 0, stderr 0` in 24 of 24 consoles. login.cmd states that the secret went to az's own prompt, not argv, and login.out shows only `Password: `.
- **Result:** no secret found, and no Blocker.

## Q5: UNDO.md
UNDO.md is complete for what was written, by Tuesday's default. It covers upd and cmp (the two backups, then one restart), keeps the blob, and lists the store record and the restart with no undo. The store record is owed as a later records item, as in X233's case. The extras the undo leaves are listed in F4 and F5.

## Q6: probe
NOT RUN. STATUS names no URL for the server's pages. It gives only the paths `/panel/entry` and `/oxpd1/signin`, read on the VM against 127.0.0.1. Its one URL is Microsoft's authorize address. I did not guess a URL.

## Findings
- **F1 Minor. The judges' verdict lines are not kept in any log.**
  - FOUND: The PRECHECK, BLOB, UPD, CMP, BOOT, PUT, SERVICES, LISTENER, STORE and PAGES lines are printed to the terminal only. judged/*.json keeps `ok:true` but not the line, so STATUS is the only verbatim copy.
  - TESTED: grep -i -F of each verdict line over logs/*.console and *.out gives 0 files each. Controls: `BOUNDARY: REFUSED AS REQUIRED` 1 and `LOGGED-OUT: PASS` 1, which `do_run` does log. The judged/*.json files agree with every PASS.
  - NOT TESTED: re-running the judges, which this commission does not allow.
  - Effect: the STATUS lines cannot be checked byte for byte. The inputs and outcomes can, and they agree.
- **F2 Info.** `listencheck` has no freshness test (`n>=1`; hyco-1 was also 1 before). This is covered by svccheck's azbridge start, 1 s after its config, and by the read being made 6 minutes after the reboot.
- **F3 Info.** jh-1 and jp-2 each left a mock-root public-cert file (`/run/x237-root.*`) on the VM's memory file system. STATUS mentions only jp-1's. They are gone at the next boot, and they are not secret.
- **F4 Info, not recorded.**
  - The downloaded tarball stays on the VM's data disk, about 278 MB. boot.sh never removes `$DATA/incoming/` (grep for `rm -|prune` finds 0).
  - The VM now holds 3 server images (j5-1).
  - STATUS RESOURCES does not list either.
- **F5 Info.** The undo returns image 86a7… with `entra/client-secret` still in the store. How the old image treats that record is UNMEASURED.
- **F6 Info.** Under DV-1, Docker Desktop was left running on the Mac. It has no VM effect.
- **F7 Info.** No `pagecheck` was run on jp-1 (there is no judged/pages-before.json). The kit made this optional, and the raw jp-1.out matches the PREDICTED 405/500.
- **F8 Info.** j1-2's boot log shows reinstall noise for azbridge: `failed adding user 'azbridge', exit code: 9` (the user exists) and a systemd unit-changed warning. The boot still ends `ok done`, and SERVICES confirms azbridge is active.
- **F9 Info.**
  - STATUS gives the restart at 23:33:27. Azure's endTime is 23:33:13, so 23:33:27 is the seat's own later clock.
  - The step 9 console says 1728 bytes against 1730 on disk. The difference is the `→` in j1-2.out (characters against bytes).

Totals: Blocker 0, Major 0, Minor 1, Info 8. X237's READY is true as written.

GATE B2664-X237: GO WITH FINDINGS
