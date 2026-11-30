# FOR RECORDS: gate B2346 (G1), the OXPd boot azbridge restart fix, and its one landing

For the next OXPd records pass. Covers ONE commit landing as ONE squash: kit B2344 (lane B), seat X147, gate B2346
(round 1 of 2 of the class "boot starts azbridge before its config"). It rests on seat X144's diagnosis (kit B2341),
gate B2344G's read of X142, X143 and X144, and seat X146's service restart on the VM (kit B2344F). Every number here
was measured by gate B2346 (Opus, read-only, scratch `fleet/state/s350/d2346/`) unless marked RELAYED. Verdict: the
first line of `VERDICT.md`.

## The chain

- **X144 (kit B2341), RELAYED from its STATUS:** `CAUSE STALE PROCESS`: the running azbridge started about 1 s before
  the boot wrote its configuration file and held 0 connections; lag ruled out (`listenerCount 0` at two reads, 339 s
  apart). Its D2 read the package's maintainer scripts on the VM (`postinst:2 systemctl daemon-reload`, `postinst:3
  systemctl enable --now azbridge.service`, `prerm:2 systemctl --no-reload disable --now azbridge.service`) and its
  journal (`Unpacking azbridge (0.16.1) over (0.16.1)`: dpkg stops and starts azbridge on every boot). OPTION A named
  the repository fix.
- **Gate B2344G, RELAYED (its first line):** `GATE B2344G: GO WITH FINDINGS on S4 X142+X143+X144`.
- **X146 (kit B2344F), RELAYED from its last line:** `RESTART: PASS (pid 2038 -> 3212; started 5795 s after its
  configuration file) | LISTENER: PASS (listenerCount 1 at hyco-a1, 73 s after the restart) | 1 Azure write
  (svc-restart, A$0.00)`. This is the measured proof that a restart after the file makes azbridge listen; it holds only
  until the VM's next boot under the old script.
- **X147 (kit B2344 lane B):** the repository fix, branch `b2344/x147-azbridge-restart-after-config`, head
  `daca6266f2e7b9ce5c0a22c15e64ef7d76574bbf`, pushed once, no pull request. READY 19:25.

## What lands (one squash, head-pinned to daca6266)

- One commit on main `ee89ecfd` (behind 0), tree `10e0b250` (904 files). 4 files: `packaging/linux/boot.sh` (line
  256 `systemctl enable --now` becomes two comments, `systemctl enable` and `systemctl restart`, each with the same
  `fail azbridge "the service did not start"`), `packaging/linux/README.md` (boot step 5), `build/tests/
  test_boot_azbridge.py` (new, 4 cells), `.github/workflows/ci.yml` (`FLOOR=117` -> `FLOOR=121`). Each file's sha256
  equal to the kit's AFTER pin (4 of 4).

## FOR RECORDS (RELAYED from kit B2344, its words)

- After an agent's read-only diagnosis found the server's azbridge running on the configuration as it stood before the
  boot wrote it (the package's own install step starts the service, and the boot's `enable --now` left the running
  service as it was), the boot script was changed to restart azbridge after writing its configuration, on every boot;
  a new test runs the boot against fakes of the package manager and the service manager on a first and a later boot,
  red before the change and green after. Branch `b2344/x147-azbridge-restart-after-config`, head
  `daca6266f2e7b9ce5c0a22c15e64ef7d76574bbf`; not yet landed (the squash sha goes here after landing).

## NOT DEPLOYED

The merge changes the boot script in the repository only. The VM runs the new script only after a later deploy or
reimage (boot.sh is loaded into the VM's custom data at `deploy/azure/main.bicep:427`, set at `:539`). Until then
X146's restart keeps azbridge on the current configuration, and the next VM boot under the old script brings the
stale process back. Custom data after the change: 34,476 of 65,536 characters (gate, with the boot env taken as
1,200 bytes; BASE 33,932).

## Named limits (kit L1 to L5, seat L6, gate items)

- L1: the fakes are a model of dpkg, systemd and the maintainer scripts; no real dpkg, systemd or azbridge ran. The
  conffile question is DERIVED from dpkg's source at its main, not Ubuntu 24.04's.
- L2: that azbridge listens after the boot's restart is INFERRED; RELAYED support: X146's `listenerCount 1` after its
  one service restart (an agent's run command).
- L3: the fix reaches the VM only through a deploy or reimage.
- L4: a new azbridge version whose packaged conffile differs would reach dpkg's question over the boot's file on a
  later boot (unchanged from BASE).
- L5: custom data size as above (computed, not compiled by Bicep).
- L6 / gate m1: enable and restart share one failure text; the journal cannot say which failed. Gate probe: a restart
  that fails alone ends the boot with that line, rc 1, no containers line.
- Gate m2: the README's new sentence states the conffile question as fact; its "What is not measured" list does not
  name it.
- Gate n1 (BASE behaviour, unchanged): on HTTP 403 or 404 the boot logs `skipped not configured` while azbridge keeps
  running as dpkg's postinst left it.

## Checked by the gate (commands and controls in VERDICT.md)

- Red on BASE re-run in the gate's own copy of the ee89ecfd tarball plus the new test and FLOOR: 121 run, 2 FAIL (the
  two named cells), 0 ERROR. Green at the head tarball: 121 OK, both fingerprint cells and the FLOOR cell ok.
- Mutants 6 of 6 red (start, drop, try-restart, reload, restart before the write, enable --now back); control mutant
  (a trailing newline) green.
- Probes: restart failing alone (rc 1, the line); dpkg that does not start the service (green); a later boot where dpkg
  leaves the old process running (green at head, red at BASE); 403 (skip, rc 0).
- Hosted: `HOSTED daca6266...: PASS` at 3530 / 904 / 32 / 33 / unit 121 / floor 121 (control 3531 FAIL 4); proof2324
  PASS.
- The test under a PATH trap (curl, ssh, az, systemctl, dpkg, docker, gh, git and others): 0 hits (control 1); 0
  files written in the tree, 0 left in its TMPDIR.
- Landing texts: words.py 0 in every class but the attribution emoji's 4 non-ASCII bytes in pr-body.md (control 13 of
  13); `build/squash_scan.py` with #96 `SQUASH-SCAN: clean` (control found 2, rc 1).
