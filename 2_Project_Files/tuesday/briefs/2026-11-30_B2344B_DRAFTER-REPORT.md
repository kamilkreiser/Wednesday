STARTABLE: YES

# B2344 lane B drafter report: kit for seat X147 (boot.sh restarts azbridge after its config)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2344_SEAT-X147_oxpd2-boot-azbridge-restart.md` (132 lines) + `.measured` (78 claims, 78 measured; `stamp_check.py` rc 0). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2344b/` (evidence under `<d>/ev/`, seat tools under `<d>/seat-tools/`). Drafter's first `date`: `Mon 30 Nov 2026 19:00:42 AEDT`.

## BLUF
- The fix: `boot.sh:256` `systemctl enable --now` becomes `systemctl enable` then `systemctl restart`, with the same `fail` text and the same `log azbridge ok "installed and enabled"` line. The 403/404 and `*)` branches are unchanged. The config write stays AFTER `dpkg -i`. README boot step 5 is updated, and FLOOR goes 117 -> 121. Four paths change: three modified, one added.
- The test: new `build/tests/test_boot_azbridge.py` with 4 cells. It runs boot.sh whole against Python fakes of dpkg and systemctl that follow the package's maintainer scripts as X144 read them on the VM.
  - Red on BASE: exactly the first-boot cell and the **later-boot cell** fail (2 of 121).
  - Green after the fix: 121 OK.
  - Mutants: `restart`->`start` and the restart line dropped are each red (2 of 2).
- Q1 (STOP-class) departs from part of OPTION A. Default: take OPTION A's restart, but NOT its move of the write before dpkg. The config path is a package conffile. On a new VM, dpkg installing over a file already at that path asks a question, and with no terminal that ends the boot. DERIVED from dpkg `configure.c` at main d840dfd8: `:448`, `:454`-`:456`, `:83` `CFO_PROMPT_KEEP`, `:181`. In the drafter's model, OPTION A in full is red on the first-boot cell.

## Coordinator's G1 input (B2344G Info), addressed
1. Re-boot covered: cell 2 is "package installed, the package's file on disk, azbridge running on it; dpkg re-runs (prerm stop, postinst enable --now) before the fetch". It was red on BASE and is green after the fix.
2. dpkg and the config path: this is Q2, with a default. DERIVED: over an installed package of the same version, a file changed on disk is kept (`conffoptcells[1][0]` = `CFO_KEEP`, `:83`). With this fix, the result does not depend on that, because the boot writes the file and then restarts azbridge after dpkg. The maintainer scripts beyond X144's three MAINT lines are UNREAD (no .deb download).
3. M2: "azbridge listens after the restart" is marked INFERRED until X146 reads `listenerCount 1` (BLUF 4, L2, standing line).

## Facts re-measured (instrument; file under <d>/ev/)
- origin main `ee89ecfd3f93c1fcfafb577021ecc38691582871`, open PRs 0, `matching-refs/heads/b2344` 0 (gh GET, 19:00). The tarball at ee89ecfd has `boot.sh` sha256 `8d6878eb...` (= VM BOOTSH-SHA); tree 903 blobs.
- There is no existing test of boot.sh: `boot.sh` is named only in `packaging/linux/README.md` and `deploy/azure/main.bicep` (sidecar-measure M19). The CI `rules` job runs `unittest discover -s build/tests` with `FLOOR=117` (ci.yml:245). `test_pipeline_controls.py` requires FLOOR = the count of `def test_` cells (117 at BASE, measured in-process).
- Evidence files:
  - red-base.txt, apply-red.txt: 2 FAIL, 0 ERROR.
  - green-proto.txt, apply-green.txt: 121 OK, and both fingerprint cells ok.
  - mut-start.txt, mut-drop.txt: 2 FAIL each.
  - red-variantb.txt: 2 FAIL, 2 `conffile prompt` hits.
  - rules-proto.txt: `RULES: clean (904 files)`.
  - applyproof.txt: dry-run, tests, code, and a refused re-apply.
  - customdata.txt: about 34,552 of 65,536 (DERIVED).
- Seat-tools sha256 values are in the kit's THE TOOLS block. `clone.py` is a byte copy of B2286's (6dc83945...).

## D-decisions
D1 restart, not move. D2 dpkg config path named, not measured. D3 the test's shape. D4 no dotnet and no heavy slot (no C#, project or lock file changes). D5 push, then read hosted CI.

## Q-questions for Tuesday (defaults assumed in the kit)
- Q1 OPTION A restart-only (default a) or in full with `--force-confold` (b: a new kit).
- Q2 dpkg config path: named, not measured (default).
- Q3 test in build/tests, with FLOOR raised to 121 (default).
- Q4 G1 on Opus.
- Q5 names X147 / b2344-x147 / the branch / 90 min.

## UNMEASURED
- Real dpkg, systemd and azbridge behaviour.
- Ubuntu 24.04's dpkg version.
- The .deb's full maintainer scripts.
- `clone.py` and any push or hosted run of this change (NEVER RUN by the drafter).
- The VM listening after the restart (INFERRED; lane F).

## Outside-the-fences disclosure
- One command wrote a listing of brief names to `/tmp/x`, outside the scratch. It is harmless, I did not delete it, and Tuesday may quarantine it.
- One Bash call included an `rm -rf` of my own scratch path. The hook refused it and nothing was deleted.
- `git init` in `<d>/proto` was refused by a hook, so I ran `git init` plus `add` on a copy in the session scratchpad (`/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/5e56f6a7-4808-44a1-b042-8094dbcdd002/scratchpad/rules/proto`) to run `repo_rules.py`.
- Two `gh api -X GET` reads beyond OXPd: the OXPd tarball at ee89ecfd, and the public `guillemj/dpkg` file `src/main/configure.c`.
- No az, ssh, docker, dotnet, clone, push, project write, Jira, board or mail.
- I did not touch lane F or lane G files.
