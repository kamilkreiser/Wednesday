## Why

On the server VM, azbridge was running but held no connection to the relay. A read-only diagnosis on the VM found the
running azbridge process had started about one second before the boot wrote its configuration file, so it was running
the file as it stood before the write. azbridge reads its configuration once, at start.

The cause is in `packaging/linux/boot.sh`. Every boot runs `dpkg -i` on the azbridge package. The package's own
maintainer scripts (read on the VM: `prerm` runs `systemctl --no-reload disable --now azbridge.service`, `postinst`
runs `systemctl daemon-reload` and `systemctl enable --now azbridge.service`) stop the service and start it again
inside that `dpkg -i`. Only after that does the boot fetch the `azbridge-config` secret and write the file. The boot
then ran `systemctl enable --now`, which leaves a service that is already running as it is.

## What changed (two commits, landed as one squash; 3 files modified, 1 added)

- `packaging/linux/boot.sh`, `stage_azbridge`, the HTTP 200 branch only (head lines 256 to 259). The one removed line
  is `systemctl enable --now "$SUITE_AZBRIDGE_SERVICE" || fail azbridge "the service did not start"`. In its place:
  two comment lines (256, 257), then `systemctl enable "$SUITE_AZBRIDGE_SERVICE"` (258) and
  `systemctl restart "$SUITE_AZBRIDGE_SERVICE"` (259), each followed by `|| fail azbridge "the service did not start"`.
  `restart` starts a unit that is not running yet and stops and starts one that is (systemd's `systemctl` manual), so
  the process that runs after the boot started after the file was written, whether or not the package started it.
  The config file is still written after `dpkg -i` (line 250, then 252), never before: it is one of the package's
  configuration files, and a first install over a file already at that path would stop at dpkg's conffile question
  with no terminal to answer it (read from dpkg's source; not run on Ubuntu). The `log azbridge ok "installed and
  enabled"` line (260), the `403 | 404` branch (262 to 264) and the `*)` branch (265 to 267) are unchanged.
- `packaging/linux/README.md`, boot step 5 (head lines 96 to 102): the service is enabled and restarted, and why.
- `build/tests/test_boot_azbridge.py` (new, 256 lines, Python standard library only): runs `bash
  packaging/linux/boot.sh` whole under a temporary `SUITE_ROOT` with Python fakes of `systemctl`, `dpkg`, `curl`,
  `sha256sum`, `docker`, `mountpoint`, `chown` and `sleep` first on `PATH` (and fakes of `blkid`, `mount` and
  `mkfs.ext4` that fail if called). The fake `dpkg` follows the maintainer scripts above; the fake `systemctl` records
  the sha256 of the config file each time the service starts. Four cells: a first boot and a later boot (each: the
  running azbridge loaded the file the boot wrote), HTTP 404 (the boot skips azbridge, makes no `systemctl` call of
  its own and goes on), and a `systemctl` failure (exit 1, `failed the service did not start`, no containers line).
  The test opens no network connection, reads no secret and writes only under its own temporary folder, which it
  removes. It makes its fake programs executable for their owner only (`os.chmod(path, 0o700)`, line 186): the
  second commit, after CodeQL's `py/overly-permissive-file` read the first commit's `0o755` as world readable. That
  one line is the second commit's only change; the fakes are run by the user who writes them.
- `.github/workflows/ci.yml` line 245: `FLOOR=117` becomes `FLOOR=121` (the four new cells; the pipeline's rule that a
  new planted control raises the floor in the same commit). Nothing else in the file moves; both fingerprint tests in
  `build/tests/test_pipeline_controls.py` pass unchanged.

## What proves it

- With only the new test and the new floor on `main`, `python3 -I -m unittest discover -s build/tests`: 121 tests,
  2 failures, exactly the first-boot and later-boot cells, each with `the running azbridge started before the boot
  wrote its configuration file`. With the change: 121 tests, OK.
- The fix replaced by `systemctl start`, put back to `enable --now`, the restart line dropped, or the restart moved
  before the config fetch: each turns the two cells red.
- At the head, the branch's push run and this pull request's run: all four jobs green in each; `rules` prints `Ran
  121 tests`, `UNIT-TEST FLOOR: ran 121, floor 121` and `RULES: clean (904 files)`; `linux` and `windows` `total:
  3530`, `failed: 0`. The pull request run's `linux` job stopped at its 480 s test bound on its first attempt, with one
  Server sign-in cell still running (no C# file is in this change), and passed on its second attempt.
- CodeQL at the head: the `python`, `csharp` and `actions` analyses each report 0 results; no open alert.

## Named limits

- The fakes are a model of dpkg, systemd and the package's maintainer scripts. No real dpkg, systemd or azbridge ran
  in any of the checks above. The conffile question is read from dpkg's source, not measured on Ubuntu 24.04.
- No cell fails `systemctl restart` alone after a successful `enable`; both lines carry the same failure text, so the
  journal does not say which of the two failed.
- When the config secret answers 403 or 404 the boot logs `skipped not configured` and leaves azbridge as the package
  left it (running, on the file already at the path). This was so before the change and is unchanged.
- A later azbridge version whose packaged configuration file differs would reach dpkg's conffile question over the
  file the boot wrote. This was so before the change and is unchanged.

## Deploying

Nothing is deployed by merging. The repository's only workflow is `.github/workflows/ci.yml` (252 lines at the
head): it runs on `push` to `main` and `b[0-9]*/**`, on `pull_request` and by hand (lines 3 to 9), with `contents:
read` (lines 11 and 12); its jobs build, test and publish into the runner (`linux`, line 24; `windows`, line 85), scan
for secrets (`secret-scan`, line 114) and run the repository rules and these tests (`rules`, line 231). No line of it
names Azure, Bicep or a deployment, and this change touches only line 245.

`boot.sh` reaches the VM only inside its custom data: `deploy/azure/main.bicep` line 427 loads it into the
cloud-init text, and line 539 sets `customData`. So this fix reaches the VM only through a later deploy or reimage
that boots this script. Until then the VM keeps running the old boot script, and the one restart of the azbridge
service already made on the VM (a single run command, the service only) is what keeps azbridge on its current
configuration; the VM's next boot under the old script brings the stale process back.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

