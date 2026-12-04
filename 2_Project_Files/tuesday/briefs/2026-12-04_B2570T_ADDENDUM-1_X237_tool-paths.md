## ADDENDUM-1 to kit B2570B (seat X237), written by tool drafter B2570T on 2026-12-04: THE TOOL `vm2570.py` IS BUILT. NEVER RUN ON AZURE.
This addendum replaces the words "NOT BUILT" in STARTABLE (2) and in PART B. Where it differs from PART B's tool text, this addendum governs. Each difference is listed under DEVIATIONS and asked as Q-T1 to Q-T6. The seat does not act on this file until Tuesday has folded it into the kit and stamped it.

**NEVER RUN ON AZURE.** Every az line of the tool has run only against the tool's own FAKE az, through `fakeaz`, `dryrun`, `--selftest` and the mutants. The fake runs each run-command script under macOS `/bin/sh` with shims for `sha256sum`, `stat -c`, `chown` (it does nothing), `journalctl`, `docker`, `systemctl`, `date -d` and `curl`. It has never run them on Ubuntu. A FAIL on the real VM that you can trace to the tool's wording is `STOPPED: NEEDS TUESDAY`. It is never yours to amend.

### Where the tool is (Step 2)
Copy each of these with `cp -n`, one per call, into `<lane>/gate/`, then check its sha256 against Stamp S8:
- `vm2570.py`, from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2570T/seat-tools/vm2570.py`. Its sha256 is `98f00fed20bfd09d6ccff737d3ff215172ac09c090faf68277660543b9c8a1c2`.
- `dep2339.py`, from `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s378/d2570T/seat-tools/dep2339.py`. Its sha256 is `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40`. This is a byte copy of the one in `s371/d2548T/seat-tools/`, and both hash to the same value.

The tool loads `dep2339.py` by that pin, and exits 4 if it does not match.

**Stamp S8 values, as the drafter measured them** (Tuesday re-runs each one):
- `python3 -I -B '<lane>/gate/vm2570.py' --selftest`: the last line is `SELFTEST: 202 of 202 PASS`.
- `list`: the last line is `LIST: 30 entries, 3 write entries (up-img, upd, restart), 1 probe, 12 refused entries, 0 entries off their form, 7 of 7 read scripts on their pins, 1 of 1 upd template on its pin`.

### THE COMMANDS (`T` = `python3 -I '<lane>/gate/vm2570.py'`; one Bash call each)
**Step 3 (after A5).** Run `T prep '<lane>' <S2 sha40> <mac>`. It refuses in each of these cases:
- `boot.sh` is not BOOT_PIN `dcaece3c...`;
- the tarball's manifest is not exactly `datasec-suite-server:<sha12>` + `datasec-suite-postgres:16-ce8115080264`;
- `<mac>` is not this Mac's en0;
- `<sha12>` is X226's `86a7a2f13df5`.

**Step 4 (NEW LINE, before `T gate`).** Write `<lane>/beside.txt`, one pane name per line, from Stamp S2's live OXPd2 panes. Leave it EMPTY if there are none. Without the file, the gate prints `GATE: SHUT <lane>/beside.txt is missing`. Kit X226 hit exactly this, recorded in its STATUS `:65`, DV-2.

Then run, in order:
1. `T ids '<lane>'`, then `T gate '<lane>'`, then `T login '<lane>'`.
2. `T run agent '<lane>' acct-1 account-show`, which must print `IDENTITY: PASS`.
3. `T run agent '<lane>' roles roles-rg`.
4. `T run agent '<lane>' outside outside`, which must print `BOUNDARY: REFUSED AS REQUIRED`.

**Step 5.** Run `T run agent '<lane>' <label> <entry>` once for each entry, in this order: `vm-iv`, `blob-list`, `hyco-show`, `jf`, `jz`, `js`, `jp`. Then run `T precheck '<lane>' <jf label> <blob-list label> <js label>`, which must print `PRECHECK: PASS`.

The precheck FAILs in each of these cases, and each one is a STOP before any write:
- the boot script is not BOOT_PIN;
- a key is not X226's value, or not on exactly one line;
- `backups/x237` exists;
- `suite-images-<sha12>.tar` is already listed;
- X226's `suite-images-86a7a2f13df5.tar` is not listed;
- `js` reads `RECORDS absent`, an unreadable record, or a count that differs from its name lines.

The precheck also prints whether the store EQUALS the PREDICTED shape `RECORDS 2`. That line is printed only; it is never a FAIL.

The `jp` BEFORE read is recorded and is never a STOP. `T pagecheck '<lane>' <jp label>` may judge it for the record. On the fake it prints `PAGE /panel/entry http 405 | type  | size 0 | title no (0) | rc 0`, `PAGE /oxpd1/signin http 500 | type  | size 0 | title no (0) | rc 0`, `PAGES-READ: before the restart ...` and `PAGES: FAIL (...)`. Its rc is 1, and that rc 1 is EXPECTED: it is not a STOP.

**Step 6.** Run `T run agent '<lane>' up-img up-img`. It re-hashes the tarball against prep's IMGSHA before it sends anything. Then run one `blob-list` read, then `T blobcheck '<lane>' <label>`, which must print `BLOB: PASS`.

**Step 7.** Run `T run agent '<lane>' upd upd`, then `T updcheck '<lane>' upd`, which must print `UPD: PASS`. The UPD line prints the three after values and `ENV-REST-SHA <before> unchanged`. Exactly one backup, `boot.env`, mode `-rw-------`, sits in `/var/lib/datasec-suite/backups/x237`. The boot script is still BOOT_PIN. A FAIL is a STOP before the restart.

**Step 8.** Run `T run agent '<lane>' restart restart`. Then read `j1` at most 8 times, each time followed by `T bootcheck '<lane>' <j1 label>`:
- `BOOT: DONE` (rc 0): go on.
- `NOT YET` (rc 2): read again.
- `FAILED` (rc 1): STOP.

`bootcheck` prints the `secrets:` line beside its PREDICTED value `ok 5 staged`. It does not judge that line.

**Step 9.** Run these, in order:
1. Read `j5`, `jh` and `jz`, then run `T svccheck '<lane>' <j5> <jh> <jz>`, which must print `SERVICES: PASS`.
2. Read `hyco-show`, then run `T listencheck '<lane>' <label>`, which must print `LISTENER: PASS`.
3. Read `js` again, then run `T storecheck '<lane>' <js label of Step 5> <js label now>`, which must print `STORE: PASS`. The first label must be the one the precheck PASSED on; any other label is refused with exit 4.
4. Read `jp` again, then run `T pagecheck '<lane>' <jp label now>`, which must print `PAGES: PASS`.
5. Optionally, run `T result '<lane>'`.

**Step 10.** Run `T run agent '<lane>' logout logout`, then `T run agent '<lane>' acct-after acct-after`, which must print `LOGGED-OUT: PASS`.

### What the tool refuses (nothing is sent)
Each of these exits 3:
- the 12 refused entries, by name: `dns-a`, `dns-remove`, `deploy`, `vm-create`, `vm-delete`, `blob-delete`, `role-create`, `kv-set`, `account-set`, `restart-2`, `up-img-2`, `upd-2`;
- a second `up-img`, `upd` or `restart`;
- any write before the judge in front of it has PASSED;
- any command path outside the closed list;
- a `--resource-group`, `--subscription`, `--account-name`, `--container-name` or VM name other than the pinned one;
- `--ids` outside `oxpd2-dev-rg`;
- `--overwrite` other than `false`;
- an `upd` or `jp` script that is not the render of its pinned template;
- mode `owner`.

Each of these exits 5:
- an identity that is not the agent service principal, in tenant `ec01829b` and subscription `a6b8fe11`;
- any read before the boundary proof.

Each of these exits 4:
- an Azure state folder other than `<project>/4_Credentials/.azure-oxpd2-sp`;
- the precheck after a write.

The gate also SHUTs (exit 7) while an `azbridge` process runs. Step 11's AZ1 starts only after Step 10, so this does not block the kit's order. It also SHUTs while any of the panes `Datasec/OXPd2-X238`, `-X233`, `-X232`, `-X228` or `-X227` is live.

### DEVIATIONS from PART B's tool text (defaults, asked below)
- **D-T1.** `precheck` takes the `js` label and judges the store BEFORE any write. PART B said only that `storecheck` judges the store.
- **D-T2.** The `upd` script also refuses on the VM, at step 1, when the env's other lines no longer hash to `jf`'s `ENV-REST-SHA`. This is a guard against drift between the read and the write.
- **D-T3.** `jp` sends the synthetic `OXPd.AuthenticationContextId` header (`x237` followed by 28 digits) on `GET /oxpd1/signin` only. `GET /panel/entry` carries a harmless `X-X237-Read: jp` header instead. The X228 button is a GET without the device's context header (RELAYED, kit D5).
- **D-T4.** `jh` and `jp` each leave one `/run/x237-root.XXXXXX` file holding the PUBLIC mock root. `/run` is a memory file system, so each file is gone at the next boot. They are named residue, never deleted. `jp` holds the body in a shell variable only and never writes it to a file.
- **D-T5.** The gate's never-beside list includes the Entra seat X238 (kit B2572). That seat's tool refuses X237 in the same way.
- **D-T6.** `storecheck` and `pagecheck` refuse (exit 4) an after-read taken before the restart.

### Questions with defaults (Tuesday's)
- **Q-T1:** the S8 pin. Default **a**: stamp `98f00fed20bf...` after re-running `--selftest`, `list` and the two dryruns. The two dryruns are `fakeaz <new folder>`, then `dryrun <new folder> fire|refuse <main's boot.sh>`, with the fake first on PATH.
- **Q-T2:** D-T1 and D-T2. Default: keep both. They are STOPs before any write, never after one.
- **Q-T3:** D-T3. Default: accept.
- **Q-T4:** the `beside.txt` line in Step 4. Default: add it.
- **Q-T5:** D-T5. Default: never launch X237 beside X238.
- **Q-T6:** the optional `pagecheck` on the BEFORE read. Default: allowed, and its rc 1 is expected.
