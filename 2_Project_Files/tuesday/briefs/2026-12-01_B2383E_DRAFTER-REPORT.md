DONE: tun2375.py v3 sha256 582eeafdbfba7690e22ebcd9330c656992b7b11d040269e0e9d7bd998858b5b5

# B2383 LANE E DRAFTER REPORT: tun2375.py v3, the run's TMPDIR made owner-only and its keychains quarantined (gate B2379 F1, rec 2-3)

Drafted 04:44 to 04:57 AEDT Tue 1 Dec 2026 by the in-session drafter (Opus) for Tuesday s354. No az, no azbridge, no network call. No keychain file was opened, hashed or copied. The only `.keychain` files this lane touched were the stub's fake ones (`b'k'` bytes) inside its own selftest temp folder. The s353 copy is unchanged. Writes went only to `fleet/state/s354/d2383E/` and to this report.

## Files (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s354/d2383E/`)

- `seat-tools/tun2375.py` v3, 1402 lines. sha256 `582eeafdbfba7690e22ebcd9330c656992b7b11d040269e0e9d7bd998858b5b5`. Built from v2 `5aa6382a...`, which is 1245 lines.
- `seat-tools/open2363.py` `92ff9603...` and `seat-tools/dep2339.py` `d6b09c23...`: copied unchanged (`cp -n`). The pins are equal (shasum printed).
- `diff-v2-v3.txt`: `diff -u` from v2 to v3, 166 `+` lines and 9 `-` lines (header lines included).
- `selftest-2.txt`: the passing run. `selftest-1-fail-spawncount.txt`: the first run, which failed on one of my own selftest cases (see below). It was moved aside with `mv -n` and never deleted.

## What changed (only in `do_tunnel` and its helpers, plus the selftest; every other entry, refusal and judge is the same as v2)

1. **The TMPDIR is born 700, and the run refuses to start unless it is 700.** `<lane>/home/<label>` and `<lane>/tmp/<label>` are created with `os.makedirs(mode=0o700)` under `os.umask(0o077)`. The previous umask is restored afterwards. New `tmp_check()` uses lstat. It requires a real directory (a link is refused), owned by `geteuid()`, with mode exactly 700. Otherwise the tool prints `REFUSED: the run's TMPDIR <lane>/tmp/<label> <why> ...; nothing started` and exits 4. This happens before the attempt record is written and before anything is spawned. On success it prints `TUNNEL-TMP: ... mode 700; azbridge starts under umask 077`.
2. **azbridge starts under umask 077:** `Popen(..., umask=0o077)`, available since Python 3.9; this machine runs 3.14.10. A keychain is therefore born 600 rather than the 644 that the gate found.
3. **After the run, every `*.keychain` is quarantined.** This happens only once azbridge has ended (`p.poll()` is set and `pgrep` is empty). `keychains_in()` walks the TMPDIR without following links and reads each file's name, mode and size by lstat, never opening it. `quarantine_keychains()` then moves each file with `os.rename` into `<lane>/_quarantine/keychains-tun/<label>/<same relative path>`. Those folders are 700, and each file is set to 600 with chmod, which opens nothing. A name that already exists in the quarantine is never overwritten: the file is not moved.
   - The tool prints one line: `KEYCHAINS <label>: n found in its TMPDIR, n moved to <lane>/_quarantine/keychains-tun/<label>/ (owner-only; never opened, never deleted), n left in TMPDIR; born mode(s) ...; size(s) ...`.
   - `judged/<label>.json` gains `tmp_mode`, `keychains`, `keychains_moved`, `keychains_left`, `keychain_rows` ([name, born mode, size]) and `keychain_fail`.
   - If any keychain is not moved, or one is left behind, or azbridge did not end, the result is `TUNNEL <label>: FAIL (... STOP, never open or delete it)` with exit 1. The token check (exit 9) still comes first.
4. Only `*.keychain` files move. The 0-byte `.fl*` lock files stay in the TMPDIR (a selftest case checks this). The commission asked for `*.keychain` only. Moving the whole run folder, as gate rec 2 described, is the alternative if Tuesday prefers it.
5. Header line `CHANGES v3` (item 6). `MUTANTS` now holds 5 entries: v2's two plus `move-skipped`, `mode-unchecked` and `umask-skipped`.

## Arms run (MEASURED, program-printed)

- `python3 -I -B .../d2383E/seat-tools/tun2375.py --selftest`: rc 0, 04:52:18 to 04:56:22.
  ```
  SELFTEST-UMASK: 022 in the selftest process (set)
  PASS v3: tunnel refused when its new TMPDIR is mode 755 (exit 4), nothing started
  PASS v3: tunnel refused when its new TMPDIR is mode 750 (exit 4)
  PASS v3: tunnel refused when its TMPDIR is a link to a 700 folder (exit 4)
  PASS v3: control: an untouched TMPDIR prints mode 700 and the run starts
  PASS v3: the run's HOME and TMPDIR are both 700
  PASS v3: planted keychains (2) are moved, count printed, run PASSes
  PASS v3: the quarantine holds both by name, each file 600, each folder 700
  PASS v3: the TMPDIR holds no keychain after the run; the lock file stays (only *.keychain moves)
  PASS v3: each keychain was born 600 (azbridge ran under umask 077)
  PASS v3: judged/tun-kc.json records keychains 2, moved 2, left 0, no failure
  PASS v3: no keychain path or byte in the tool's printout or the judged record
  SELFTEST-TMP: /var/folders/1x/t0xjkhzs2p706m7dr36bgk840000gn/T/b2375-tun-selftest-bqk8hymc (left in place; never deleted)
  SELFTEST: 103 of 103 PASS
  MUTANT beside-ignored: rc 1, SELFTEST: 97 of 103 PASS, 6 FAIL line(s) -> KILLED
  MUTANT ban-overridden: rc 1, SELFTEST: 94 of 103 PASS, 9 FAIL line(s) -> KILLED
  MUTANT move-skipped: rc 1, SELFTEST: 98 of 103 PASS, 5 FAIL line(s) -> KILLED
  MUTANT mode-unchecked: rc 1, SELFTEST: 99 of 103 PASS, 4 FAIL line(s) -> KILLED
  MUTANT umask-skipped: rc 1, SELFTEST: 102 of 103 PASS, 1 FAIL line(s) -> KILLED
  MUTANTS: 5 of 5 make the selftest FAIL
  ```
  103 = v2's 91 + 11 new arms + 1 control ("a name already in the quarantine is not overwritten: the run FAILs, the keychain stays in TMPDIR").
- How the stub plants keychains: when `<lane>/stub-keychain` exists, the stub azbridge writes `login-stub.keychain` (25888 bytes), `sub/refresh-stub.keychain` (25900 bytes, standing in for the one-per-token-refresh case in F1) and `.flSTUB01` into its TMPDIR.
- The 755, 750 and link cases change the new TMPDIR through a selftest-only `tmp_hook`. The CLI never passes one. In all three cases the tool did not start azbridge (no new spawned argv) and wrote no judged record.
- The first run (`selftest-1-fail-spawncount.txt`) was 102 of 103. My new control counted every spawned argv, which also includes the `pgrep`. I fixed the case so it counts only the stub's argv (exactly 1). The tool code did not change between the two runs.
- `list`: `LIST: 17 entries (agent 17), 0 write entries, 9 refused entries, 0 write verbs in a read entry, 0 key verbs in any entry, 1 run-command script (vm-l14 sha256 963ea9107546...)`. This equals v2.
- `azprocs`: `AZPROCS: 0 running az CLI processes of 1025 processes read`.

## NEVER RUN (not this lane's)

- A real `tunnel` run (azbridge with the lab credential). Whether .NET's `SecKeychainCreateTemporary` respects the process umask, so that a real keychain is born 600, is PREDICTED only. The stub's file obeys umask, but the Security framework may set its own mode. Either way the tool chmods the file to 600 after the move and records the born mode in `keychain_rows`. The first real run is what measures it.
- That a real keychain sits under TMPDIR (rather than elsewhere) is RELAYED from gate B2379 (4q and F1), not re-measured here.
- `os.rename` assumes `<lane>/tmp` and `<lane>/_quarantine` are on one volume (both are under the lane: DERIVED). If not, the result is a FAIL, and nothing is copied.
- v3 is still tied to the X159 lane (`LANE`, `check_lane`), as v2 is. Pointing it at a new lane is a stamp question for Tuesday.
- Lane F's global-TMPDIR keychains, and destroying any quarantined keychain: these are the product owner's call (gate rec 4). They are not touched here.

## For Tuesday's install or answer

A seat swaps the tool as ANSWER-2 did: `mv -n` `<lane>/gate` to `<lane>/_quarantine/gate-v2/`, then `cp -Rc` this `seat-tools/` folder to `<lane>/gate`. It then checks the three sha256 above and runs `--selftest`, which predicts `SELFTEST: 103 of 103 PASS` and `MUTANTS: 5 of 5`, takes about 4 minutes, and leaves 6 SELFTEST-TMP folders. Future key scans should exclude `_quarantine/keychains-tun/` and `_quarantine/gate-v2/` by name (gate F3), and should list them by name, mode and size only.
