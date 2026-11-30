STARTABLE: YES

# B2352 drafter report: the fixed tool lab2352.py and resume kit SEAT-X150 (lane .tools/b2343-x145, after X145's STOP)

Drafter: read-only toward the project and Azure, Opus, for Tuesday s351. Clocks by `date`: first 20:19:00, last 20:39:02 AEDT Mon 30 Nov 2026. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2352/` (`seat-tools/lab2352.py`; `ev/` every print; `edits/` my scripts and the kit template; `mutants/`; `real/` the scratch lanes with the copied tarball; `azstub/` the stub `azure.cli` module).
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2352_SEAT-X150_oxpd2-lab-principal-resume.md`: 129 lines, sha256 `a7a3c266...6042`. Ten slots are left as four underscores (S1 to S9 and the last line); S4 already quotes kit B2343's stamped S4 whole.
- Sidecar `.measured`: `stamp_check.py` rc 0, 71 claims, 71 measured.

STARTABLE YES carries one condition: **Stamp S4 must answer QR1.** The seat's own pane goes into `beside.txt` because the tool still says `OWN_PANE = "Datasec/OXPd2-X145"`. The commission allowed only F1 to F3 in the tool. Without that line in `beside.txt` the gate SHUTs on the X150 pane.

## BLUF
1. **What macOS did with the real binary: it ran it. Nothing refused.** All of this is MEASURED on a scratch copy of the lane's verified tarball (sha256 `11b6a4c2...5212` before and after the copy):
   - The fixed `unpack` changed the binary's mode `644 -> 744`. Every other file has 0 execute bits. The re-hash read `be57da39...` three times (archive member, before, after), which equals X145's value.
   - `xattr -l` printed nothing on the binary or on the tarball: there is no `com.apple.quarantine`.
   - `codesign --verify` says `valid on disk`, `Signature=adhoc`, `TeamIdentifier=not set`.
   - `spctl --assess` says `rejected` (rc 3), and the binary still ran.
   - `azbrun help` rc 0 (39 lines) and `azbrun version` rc 0 (`Unrecognized option '--version'`). No kill by signal, no process left, and `home/` and `tmp/` were empty afterwards.
   - Under `sandbox-exec` with the network denied, the help output was byte-identical (`cmp` rc 0). The control fired: a loopback `nc -z` was refused in the sandbox (rc 1) and worked outside it (rc 0). **`--help` uses no network.** No xattr fix is needed, so there is no Question on it. If the seat's own run is refused, R5 stops the seat.
2. **The tool `lab2352.py`, sha256 `36b9c557540d3176b9cde48887066d624914450914804a4b4d8686d212639588`, 1578 lines.** It is `lab2343.py` (`45c1829d...`) plus F1, F2, F3 and the selftest cases, each named with line numbers in a header CHANGES block (`ev/diff-2343-2352.txt`). Selftest: `SELFTEST: 119 of 119 PASS` three times. Mutants: `MUTANTS: 43 made of 43, 43 made the selftest FAIL` (the 28 from B2343 unchanged, plus 15 new).
   - **The four mutants the commission names all fail the selftest:**
     - n01: the bit set on every file.
     - n02: the extract and the bit moved before the member checks.
     - n03: no re-hash.
     - n04 and n05: group or other bits set.
   - **First mutant run:** B2343's m18 ("host start not judged") SURVIVED, because F3 also failed that stub. I extended the host-start control to `version` (where F3 does not judge), and the second run killed it. Both runs are in `ev/`.
3. **F2 found more than a false SHUT: the old check could never see a running az.**
   - The az wrapper (read as a file) ends at line 73 with `exec "$PYTHON" -sm azure.cli "$@"`.
   - A stub `azure.cli` run by the real Python 3.14 shows in `ps` as `.../Python.app/Contents/MacOS/Python -sm azure.cli stub-x2352`. That command line contains no `Caskroom/azure-cli`.
   - With the stub and two decoys running, `pgrep -fl 'Caskroom/azure-cli'` printed only the two decoys (a `zsh -c` and a `python3 -c` that merely name the path), not the stub. `lab2352.py azprocs` printed only the stub (exit 7), and printed `AZPROCS: 0` after all three ended (`ev/f2-real-argv.txt`).
   - So every gate or REFUSE line built on that pgrep pattern was blind to a real az. This is DERIVED for real az runs from the wrapper's text and the stub's argv.
4. **F3 (L10).** The scratch extract's two `etc/azbridge/*.yml` files configure no forwarder. Each has 0 forwarder entries (`LocalForward :` and `RemoteForward :` empty, with 2 example lines commented out) and one valued key, `LogLevel : ERROR` (`ev/yml-forwarders.txt`).
   - The real `--help` runs LoadConfig and then prints `You must specify at least one -L or -T forwarder.`, so 0 forwarders were loaded.
   - `azbrun help` now FAILs unless that is the one line beyond the help block. It also FAILs on any line naming a `.yml`, `azbridge_config`, a missing config file, or `Connection string(s) undefined`. Five selftest controls cover this.

## THE RESUME KIT (SEAT-X150)
- It follows B2343's form.
- **Step 0 refuses** in any of these cases:
  - X145's last line does not hash to `2c605c22...f8e`.
  - A `Datasec/OXPd2-X145` pane is live.
  - `gate2`, `unpack.json` or `logs/login.rc` exists.
  - `azprocs` is not 0.
  - Any X145 output it needs (`keys.json`, `fetch.json`, `ids.json`, the tarball, the key file name) is missing.
- **Step 1** runs in this order:
  - `mv -n` of X145's unpacked folder to `_quarantine/azbridge-0.16.1-osx-arm64-x145`;
  - `cp -n` of `beside.txt` to `_quarantine/beside-x145.txt`, then a new `beside.txt` with `Datasec/OXPd2-X150` first;
  - `gate2/` copy, sha256, selftest, `list`, `azprocs`, gate.
- **Step 3** runs `unpack`, `azbrun help` and `azbrun version`, each PREDICTED with the exact lines the scratch run printed.
- **Steps 4 to 6** are X145's text, verbatim.
- READY marker `B2352-X150`. `keygen` and `fetch` are not re-run, and the login is still unused (`logs/login.rc` absent).
- **THE G1 BRIEF covers both runs.** It adds item 8 (X145's quarantine, the `gate/` sha unchanged, the `gate2/` pin) and item 9.

## QUESTIONS FOR TUESDAY (defaults in the kit)
- **Q1 to Q7:** inherited, quoted from B2343's stamped S4.
- **QR1 (stamp condition):** default is the seat's own pane as `beside.txt`'s first line. The alternative is a tool change to `OWN_PANE`.
- **QR2:** names and window.
- **QR3:** a macOS refusal means STOP; the seat makes no attribute or mode change.
- **QR4:** G1 on Opus over both runs.

## FOR TUESDAY (no action taken)
- **The pgrep pattern is widespread.** `grep -r -l -F 'Caskroom/azure-cli'` counts 486 `.py` files under `fleet/state` (mutant copies included) and 31 kit `.md` files under `tuesday/briefs`. Gates that used it (dep2339 and others) could not have seen a running az. This is DERIVED (point 3 above). The F2 rule, or `azprocs`, may be worth porting.
- **X145's 20:14 SHUT** (pid 43695, a Python.app command line holding the Caskroom path) has the shape of a reader, as Tuesday parsed it. The F2 rule would not have SHUT on it.

## OUTSIDE-THE-FENCES DISCLOSURE
- **No az of any kind, no login, no Azure or Entra call, no gh call, no download.**
- **Project reads, all read-only, no writes:**
  - `ls` of the lane; `shasum` and `xattr -l` of the lane's tarball; `xattr -l` of X145's extracted binary in the lane.
  - `grep -c` of the lane's PUBLIC certificate: 1 certificate block, 0 key blocks.
  - `tail`, `wc` and `grep -c` of X145's STATUS; the last lines of the X142, X143 and X144 STATUS files.
  - `ls -A` of `.tools` and `Briefs` (name counts only).
  - `test -e` and `stat -f '%Sp'` of the key file NAME (`-rw-------`). The key file was never opened. Nothing else under `3_Access_Keys/` or `4_Credentials/` was touched.
- **The real binary was run only through the tool's own `do_unpack` and `do_azbrun`.** A harness (`edits/realrun.py`) called them with `real=False`, which skips only the lane-path pin, on SCRATCH lanes. I wrote the scratch lanes' `fetch.json` files myself, from the copied tarball's own sha256 and size. I ran `codesign`, `spctl` and `xattr -l` on the scratch binary. I ran one `sandbox-exec` (network denied) and a loopback `nc -l` / `nc -z` control on 127.0.0.1:54352, which ended by itself.
- **Processes I started:** a stub `azure.cli` (a sleep, no az code) under the real interpreter, plus a `zsh -c` and a `python3 -c` decoy, each about 6 s and each ended by itself. The selftest starts the same kind of stub and decoy.
- **Temp folders left in place, never deleted:** 8 selftest runs (two sets of 3, plus 2 check runs) and 86 mutant runs left `b2352-lab-selftest-*` folders in the system temp (`ls -d | wc -l` printed 94), each holding a throwaway key pair registered nowhere.
- **Files I moved (MOVED, not deleted):**
  - My first `.measured` skeleton (74 TODO lines, written before I fixed short backtick literals that mis-paired the claim parser) went from the briefs folder to `d2352/_quarantine_measured_init1`.
  - My first mutants folder went to `d2352/_old_mutants_run1`.
- **A recursive `grep -l` over `fleet/state` and `tuesday/briefs`** (name counts only) ran into the background. Its third count (`pgrep` in `.py`) is not used here.
- **One `cd` was attempted** inside a compound command. A hook refused it, and nothing in that call ran.
