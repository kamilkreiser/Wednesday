STARTABLE: YES

# B2344 lane F DRAFTER REPORT: kit for seat X146 (one azbridge SERVICE restart on oxpd2-mock-vm-server, then the listener proved)

Drafter: read-only, Opus, for Tuesday s350. First `date` `Mon 30 Nov 2026 19:00:13 AEDT`; last `Mon 30 Nov 2026 19:15:32 AEDT`.
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2344_SEAT-X146_oxpd2-azbridge-restart.md` (134 lines, `wc -l`), sidecar `.measured` (121 claims, 121 measured, `stamp_check.py` rc 0, `<d>/ev/stamp_check.txt`). Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s350/d2344f/`.

## BLUF
- New tool `<d>/seat-tools/rst2344.py` (sha256 `8cea11732675d4cbd5608b72daee38c34d125c1769639a83dc3fd24058cd2d4f`) loads `diag2341.py` (`fa5998ce...601f`) by pin, which loads `dep2339.py` (`d6b09c23...4c40`) by pin; both copied byte-identical (`cp -n`, sha256 equal to X144's `gate/` copies). Neither edited.
- ONE write entry `svc-restart`: a run-command whose script must be byte-equal to `systemctl restart azbridge.service 2>&1; printf 'RESTART-RC %s\n' "$?"` (70 characters, sha256 `d743326b1806...`) AND pass a structural guard (exactly one systemctl write, verb restart, unit azbridge.service, no option, nothing beside it but diag2341's read guard plus extra families). Sent only after `precheck` PASS; an attempt record is written before sending; a second attempt exits 3.
- `SELFTEST: 184 of 184 PASS` three times (`<d>/ev/selftest-1..3.txt`), through `run` against a stub az. `MUTANTS: 36 made of 36, 36 made the selftest FAIL` (`<d>/ev/mutants.txt`, harness `<d>/harness/mutate.py`). 39 planted write scripts (other units, verbs, options, two writes, reboot, service(8), systemd-run, kill, rm, redirect, sed -i, bash -c) each refused with the reason of the one check meant to catch it, so each check is red-proved on its own.
- Gate: X140 to X144 ended; X145's STATUS absent or ended; `beside.txt` may hold only `Datasec/OXPd2-R363`; `Datasec/OXPd2-X145` refused even if listed (selftest controls; mutants 15 to 18).
- Real-file proofs over X144's lane (read only, copies in `<d>/reallane`): `IMPORT: OK 2 files from X144's lane (read only), 2 by pin`; `IDS: OK ...`; real `GATE: OPEN (...)`; X144's real d2s-1/d4n-1/hyco-1 command files equal this tool's (3 of 3); `PRECHECK d2s-1: PASS (STALE STATE AS X144 READ IT: ...)`; `NET d4n-1: PASS`; `X144-UNCHANGED 4 of 4` (`<d>/ev/real.txt`).

## Facts re-measured (instrument in brackets)
- X144 STATUS 295 lines (`wc -l`); `:76` MAINPID 2038, `:78` STARTED-EPOCH 1796021207, `:79` CONF-EPOCH 1796021208, `:94` the unit `azbridge.service`, `:177` 0 connections, `:209` OPTION C, `:212` VERDICT, `:295` READY (`awk NR==n`, `<d>/ev/measure.txt`).
- X144 `judged/vm.json` sha256 `1d943209...` and `verdict.json` `ec6cbaee...` (`shasum`); pinned in the tool.
- origin main `ee89ecfd3f93c1fcfafb577021ecc38691582871`, open PRs 0 (`gh api -X GET`, 19:10); `boot_main.sh` sha256 `8d6878eb...` (= diag2341's BOOTSH pin), lines 250/252/256 dpkg -i / fetch_secret / enable --now (`awk`).
- Grant row 23 scope sentence present (`awk NR==23 | grep -c -F` 1). Model line 17 `claude-opus-5-5`; routing C3 93, C6 96, G1 108 (`awk`).
- Prior work: `B2344`, `X146`, `rst2344`, `svc-restart` 0 in history.md and CLARIFICATIONS.md (controls `OXPd` 121 / 299).
- `ls .tools`: `x146|b2344` 0, `x144|b2341` 1. Panes (19:10:20): only `%0 tuesday`. `bash -n` of j6 and the restart script: `SYNTAX: 2 of 2`.

## Chain inputs
Printed in the kit (CHAIN INPUTS table): every step's inputs exist at BASE (X144's lane and STATUS, the tools, the record line) or come from an earlier step (pre.json -> restart -> post.json -> listencheck -> result).

## D-decisions (kit THE DECISIONS)
D1 service only, one attempt; D2 precheck by X144's own d2s; D3 postcheck on the VM's clocks; D4 listener window (<=3 reads, first >=60 s, 120 s apart, last <=600 s); D5 journal always; D6 gate; D7 which FAILs STOP; D8 import by pin.

## Questions for Tuesday (each with a default, stamped as S4)
- Q1 the write: default OPTION C as pinned, no retry.
- Q2 no boundary probe: default none (X143's proof on record).
- Q3 window: default 3 reads / 600 s.
- Q4 beside: default only R363; X147 (lane B, branch push only) is NOT on the tool's allow-list, so X147 runs before or after X146, never beside. Alternative needs a re-drafted tool.
- Q5 G1 Opus; names X146 / `.tools/b2344-x146` / pane `Datasec/OXPd2-X146`; READY at Step 0 + 60 min.

## Findings / UNMEASURED
1. **pgrep catches Tuesday's own az.** At 19:10:20 `pgrep -fl 'Caskroom/azure-cli'` printed ONE line: an az telemetry process under `TUESDAY/4_Credentials/.azure`. The gate (diag/dep form) treats any az process as SHUT. The kit makes that a bounded wait (15 min), not a refuse. Tuesday's own az use while X146 runs will hold its gate shut.
2. **L4: the fix lasts only until the next boot.** Every boot reinstalls the package and recreates the race until X147's boot.sh change is deployed. FOR TUESDAY says so.
3. NEVER RUN: every Azure entry, the restart on the VM, the j6 output, and postcheck/listencheck/jcheck on real answers. PREDICTED `JOURNAL` Stopping count 2 is DERIVED from X144's journal.
4. The A$116.28 environment figure is dep2339's constant (RELAYED). It was not re-read.
5. `dep.atomic_write` names its temp files `*.tmp-x143` in the new lane. This only affects names and is inherited unedited.
6. The diag2341 read guard does not name `service`, `systemd-run` or `bash -c`. rst2344 adds those families for its NEW scripts only (j6, the restart). diag's d2s and d4n are sent unchanged, as X144 sent them.

## Outside-the-fences disclosure
None. No az, no Azure, no login, no run-command, no download, no cd, no delete. Nothing was read under `4_Credentials/` or `3_Access_Keys/` except `GH_CONFIG_DIR` used by `gh api -X GET`. X144's lane was only read: 4 files were re-hashed unchanged, and copies were made into `<d>/reallane`. Lane B and G folders were not touched. Writes went only to `<d>/**`, the kit, its `.measured` and this report. The selftest and mutant runs left temp folders under `/var/folders/.../T/b2344-rst-selftest-*`. They were left in place by design.

## ADDENDUM (Tuesday's Q4 answer received mid-draft: X147 allowed beside)
- rst2344.py re-drafted. `BESIDE_ALLOWED` is now `Datasec/OXPd2-R363` and `Datasec/OXPd2-X147`; X145 is still refused even if listed.
- New sha256 `6c904fe9cdeab80501666a4ad8ff10f4a7f80f320df266ca2d3a95e5976589dd`. The earlier `8cea1173...` is superseded.
- New selftest cases: X148 planted in beside.txt is refused; X145 listed beside X147 is refused; X147 alone opens the gate.
- `SELFTEST: 186 of 186 PASS` three times. `MUTANTS: 36 made of 36, 36 made the selftest FAIL`. The old mutant run was moved to `<d>/mutants-v1`.
- Kit updated: D6, Q4 default, S3, the Step 0 beside rule, the partition line, the sha256 list and the selftest count. `stamp_check` reads 123 of 123 measured, rc 0.
- Finding 1 is withdrawn: Tuesday runs no az while X146 is live, and D6 now says so.
