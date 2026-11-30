GATE B2346: GO WITH FINDINGS @ daca626 on main ee89ecf

# Gate B2346 (G1, Opus, read-only): the OXPd boot azbridge restart fix, kit B2344 lane B, seat X147, round 1 of 2

Commissioned by Tuesday s350. Reads 19:26:33 to 19:34:43 AEDT 2026-11-30 (`date`). gh under the OXPd GH_CONFIG_DIR,
GET only (plus a GET of public `systemd/systemd` main a28ccc33, `man/systemctl.xml`). No PR, comment, merge, re-run,
az, Jira, mail or board. Every run in the scratch `fleet/state/s350/d2346/` (head and base tarballs, the red copy,
mutant copies under `mut/`, tools under `tools/`, prints under `ev/`, hosted logs under `hosted/` and `hosted3/`). The
seat's clone was read only with `git rev-parse` / `config --get` / `status` / `log`. d2345 not touched.

## Inputs, as read

- Read whole: the commission; kit B2344 lane B (132 lines, with its stamp); X147's STATUS (114 lines); the head's
  boot.sh (283 lines), test_boot_azbridge.py (256), the three diffs; X144's STATUS lines for MAINT, J, VERDICT and
  OPTION A; X146's last line; gate B2338's seven files (the form).
- Origin at 19:26:47: main `ee89ecfd`; `b2344` refs 1 (`daca6266`); open PRs 0; private true; compare main...head
  ahead 1, behind 0, one commit, one parent ee89ecfd, 4 files (M ci.yml +1 -1, A test +256, M README +4 -1, M boot.sh
  +4 -1). Head tree 10e0b250, 904 blobs; src and deploy subtrees equal main's.

## THE G1 BRIEF, items (1) to (8)

1. **Owned paths:** `diff -r -q` base vs head tarball: 4 entries, exactly the four paths (3 differ, 1 only in head).
   sha256 at head = AFTER pins 4 of 4 (`b48d4557`, `e7210ec1`, `01d25dae`, `dcaece3c`). ci.yml diff: 1 line out
   (`FLOOR=117`), 1 in (`FLOOR=121`), hunk at 245.
2. **boot.sh diff:** one hunk `@@ -253,7 +253,10 @@`: line 256 out, 4 lines in (2 comments, `enable`, `restart`).
   `log azbridge ok "installed and enabled"` (260), `403 | 404` (262 to 264), `*)` (265 to 267) are context, unchanged.
   The write stays after `dpkg -i` (250 dpkg, 252 fetch_secret).
3. **Red / green, the gate's own:** copy of the ee89ecfd tarball + head's test + head's ci.yml (`diff -r -q` to head:
   only README and boot.sh differ): `Ran 121`, `FAILED (failures=2)`, FAIL 2, ERROR 0, ok 119; the two FAILs are
   `test_a_later_boot_...` and `test_first_boot_...`; the message string 4 hits (2 per cell). Head tarball: `Ran 121`,
   `OK`, ok 121; the 4 new cells, `test_unit_test_floor_equals_the_number_of_planted_controls`,
   `test_rules_job_is_the_reviewed_text`, `test_the_whole_workflow_is_the_reviewed_text` ok. Python 3.14.10, macOS.
4. **Mutants (`tools/mutants.py`, each asserts its one target line):** start, drop, try-restart, reload,
   restart-before-write, enable-now-back: each `FAILED`, the two cells (restart-before-write also the 404 cell: 3).
   Control mutant (a trailing newline): `OK`, 0 red. 6 of 6 red.
5. **One commit, identity:** 1 commit, 1 parent; author and committer email == the seat clone's `config --local
   user.email` True/True (compared in process, never printed; control False); clone HEAD == origin head True; clone
   `status --porcelain` 0 lines. Stored message (314 bytes, 5 lines) == the kit's `commit-message.txt` (`diff` rc 0).
6. **Hosted:** check runs on daca6266: linux, windows, secret-scan, rules each `completed success` (one run,
   46380569252, push). hosted3.py `--total 3530 --rules 904 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor
   121 --hardened-scan --guard-linux 32 --guard-windows 33` -> `HOSTED daca6266...: PASS` rc 0; control `--total 3531`
   -> `FAIL 4` rc 1. rules log: `Ran 121 tests`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (904 files)`,
   4 new cells ok. proof2324.py on the logs: PASS (diagnostic files 30, Finished 30).
7. **The test's reach:** run under `PATH=<trap>:$PATH` with traps for curl, wget, nc, ssh, az, systemctl, dpkg,
   docker, chown, mount, sudo, gh, git: `OK`, trap hits 0 (control: the trap curl run directly, rc 99, 1 hit). Files
   newer than a marker in the head tree 0; left in its TMPDIR 0 (cleanup ran); `~` depth 1 newer 0. Imports of
   socket/urllib/http/requests/ssl 0 (control: 9 import lines). No read of a credentials path (0 hits); the only
   "secret" text is the fake vault's synthetic value.
8. **Names / card ids:** gate scan (names, `OXPD[12]-n`, `WED-n`, B2nnn, X1nn, R3nn, s3nn) over the commit message and
   the four files: 0 names, 0 card ids each (controls fire: name 1, card 2). The emails counted in ci.yml (9) are
   `uses: ...@<sha>` lines, 9 at BASE too.

## Ask 2, the fix adversarially

- **systemctl semantics (MEASURED text, `man/systemctl.xml` at systemd main a28ccc33, line 485):** restart: "Stop and
  then start one or more units ... If the units are not running yet, they will be started." `--now` (2740 to 2742):
  with enable "also start" — and start leaves a running unit as it is: the original bug.
- **Probes (`tools/probe_runner.py`, head vs BASE+test):** P1 restart fails alone: head rc 1, `azbridge: failed the
  service did not start`, no containers line (BASE: rc 0, no restart call). P2 dpkg does not start the service (first
  boot): head green (restart = start). P3 a later boot where dpkg leaves the old process running: head green, BASE red.
  P4 HTTP 403: skip, rc 0, azbridge running on the package file.
- **No path leaves azbridge on a config older than the file:** the config is fetched ONCE per boot (line 252, no retry
  loop), so a 404 then a 200 within one boot cannot occur; on 403/404 the file is not written and azbridge runs the file
  that is on disk (dpkg's prerm/postinst cycle restarts it on every boot). A failed enable or restart exits 1 with the
  line logged, before containers. Masked or absent unit: `enable` refuses (systemd's documented masking, line 1237 to
  1240; not run here) -> the same fail line. Ordering deadlock: RELAYED, X144's journal shows postinst's start of
  azbridge completing from inside the boot's oneshot, so a start/restart job from there completes.
- **The fail text:** right for restart; for enable it says "did not start" when the step was enable (m1).

## Findings by severity

No blocker, no major.

- **m1 (minor):** `enable` and `restart` carry the identical `fail azbridge "the service did not start"`; an enable
  failure (unit absent or masked) is logged as a start failure and the journal cannot tell which line failed. Cell 4
  fails at `enable` only; no cell fails `restart` alone (gate probe P1 shows it works). A follow-up, not a block.
- **m2 (minor):** README step 5's new clause "a first install over a file already there stops at dpkg's question" is
  DERIVED from dpkg's main source, stated as fact; the README's own "What is not measured" list (line 132 on) does not
  name it nor the restart's effect on the VM. The boot.sh comment "has already started the service" is true on the
  VM (MAINT lines) and harmless when not (restart starts it).
- **n1 (info, BASE behaviour, unchanged):** on HTTP 403 or 404 the boot logs `skipped not configured` while azbridge
  keeps running as the package left it (probe P4); boot.sh line 5's "enabled only with its config secret" is not what
  happens. Not introduced by this change.
- **n2 (info):** the fake systemctl treats unmodelled verbs (try-restart, reload) as no-ops; the test over-rejects,
  never under-rejects.
- **n3 (process, the gate's own):** one diff ran inside a `(cd /; cat <file>)` process substitution (a subshell, a read
  only); the commission says never cd. No effect on any result.

## Ask 3, the test adversarially

The fakes model what X144 MEASURED: prerm `--no-reload disable --now` on a reinstall, postinst `daemon-reload` then
`enable --now`, the conffile kept over an installed package, written by the package on a first install. Cell 2 is the
journal's `Unpacking ... over (0.16.1)` case. The test cannot pass with the bug present: red on BASE re-run here, and 6
of 6 mutants red. No network, no secret, writes only under its temp (item 7).

## Ask 4

FLOOR 117 -> 121 equals the 4 new cells (`test_unit_test_floor_equals_the_number_of_planted_controls` ok locally and
hosted, `UNIT-TEST FLOOR: ran 121, floor 121`); both fingerprint cells ok at the head, here and hosted.

## Ask 5, the landing texts (this folder)

`landing.txt`, `pr-title.txt` (126 bytes), `pr-body.md`, `squash-subject.txt` (`(#PRNUM)`), `squash-body.txt`,
`FOR-RECORDS.md`. `--min-checks 8` from PR 95's head ae74ed19 (8 distinct names, all success). ci.yml at the head: no
job deploys (0 lines match azure|bicep|deploy|az login|secrets.|environment:, control dotnet 15). words.py over the
four texts: every class 0; `bytes outside printable ASCII` 4 in pr-body.md = the required attribution emoji (control
13 of 13). Gate scan: 0 names, 0 card ids. `build/squash_scan.py` with #96: `SQUASH-SCAN: clean` rc 0 (control found
2, rc 1). Expected merge and squash tree 10e0b250 (DERIVED: head sits on main, behind 0).

## L2 status

That azbridge listens after the boot's own restart stays INFERRED; X146 (RELAYED) measured `listenerCount 1` 73 s after
one service restart, the same act this boot line performs.
