STARTABLE: YES

# B2361 DRAFTER REPORT (in-session drafter, Opus, READ-ONLY): kit B2349 -> B2361, seat X149, the beside list only

Drafted for Tuesday s351. Clocks by `date`: tool built and measured by `21:06:00 AEDT`, last check `21:07:44 AEDT`. Scratch `<d2361>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s351/d2361` (every print under `<d2361>/ev/`).

## Written
- Tool `<d2361>/seat-tools/open2361.py`: 1176 lines, sha256 `7f4ccb922ce86a4a2328df5514104d46580c2e6011decc2f7bd497900bcd4de5`. Beside it, an unchanged copy of `dep2339.py`, sha256 `d6b09c23fa1fef67ad180ae355ef1367a418074d0c78b4326b1e28a4a5ad4c40` (the same as d2349's copy, by `shasum`).
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2361_SEAT-X149_oxpd2-s4-open.md`: 132 lines, sha256 `cd57d789...`, 10 stamp slots unfilled as designed (`grep -c` printed 10).
- Sidecar `...B2361_SEAT-X149_oxpd2-s4-open.md.measured`. `stamp_check.py` printed `91 claims, 91 measured, 0 not measured`, rc 0.
  - 90 claims are kit B2349's, with the same literal two lines lower. Each was re-run now by `sidecar2349.py`'s own measuring lines, pointed at d2361's tool, selftest, list and mutant prints. All 90 values equal B2349's (compared by program: the only difference was a trailing newline).
  - The 1 new claim is `` `open2361.py run` ``, measured against the new tool.
- Builders, all in `<d2361>`: `mk2361.py` (the tool), `mkkit2361.py` (the kit), `mut2361.py` (the mutants), `sidecar2361.py` (the sidecar).
- Kit B2349 is untouched: its sha256 is still `4de72d16...`. It is superseded and must never be launched.

## The change to the tool (MEASURED `diff`, `<d2361>/ev/diff.txt`: 25 lines, 22 added and 3 removed)
- **The CHANGES header block.** 9 comment lines after the shebang name the differences.
- **`BESIDE_ALLOWED`.** It gains exactly `Datasec/OXPd2-X151` to `-X156`. It is now 3 lines in place of 1.
- **`NEVER_BESIDE`** is unchanged.
- **The selftest's tuple case (old :840-841, now :851-852)** follows the new tuple.
- **4 gate cases added:**
  - OPEN with X151 in `beside.txt` and its pane live.
  - SHUT with X150 listed. The gate printed `beside.txt names a pane this tool never allows beside: Datasec/OXPd2-X150`.
  - SHUT with an unlisted X157 listed and its pane live.
  - SHUT on an unlisted X157 pane.
- **Every other byte is equal to `open2349.py`.** This includes the docstring and the usage text, which still names `open2349.py`, and the lane, pane and markers (`b2349-x149`, `B2349-X149`).
- **`list` is unchanged.** Its output is byte-equal to d2349's (`diff` rc 0).

## Proofs (MEASURED)
- **Selftest:** `SELFTEST: 148 of 148 PASS`, run three times (`<d2361>/ev/selftest-1..3.txt`). There are 4 new cases on top of B2349's 144.
- **Mutants:** `MUTANTS: 34 made of 34, 34 made the selftest FAIL` (`<d2361>/ev/mutants.txt`). These are B2349's 33 unchanged, plus m34: `BESIDE_ALLOWED` widened to any `Datasec/OXPd2-X1` prefix.
  - m34 failed 3 cases (`<d2361>/ev/m34-fails.txt`, `SELFTEST: 145 of 148 PASS`): X145 listed, X150 listed, and X157 listed.
  - m22 now prints `146 of 147`. Removing X145 from `NEVER_BESIDE` removes one loop case.
- **`azprocs`:** `AZPROCS: 0 running az CLI processes of 1066 processes read` (rc 0).

## Each new beside seat confirmed repository-only (read from its kit or commission)
- **X151 (kit B2355).** Its HOLDS say "no az; no device, tenant or host connection". Its containers run `--network none`, and it works in its own clone.
- **X152 (kit B2356).** "**No az, no docker, no ssh** beyond what `git` runs for the origin", and "No az. Nothing deploys."
- **X153 (kit B2358).** It has the same "**No az, no docker, no ssh**" line and "No az. Nothing deploys."
- None of the three kits names `oxpd2-claude-deploy`, `az login` or `az account`: each `grep -c -i` printed 0.
- **X154 to X156 (commission B2359).** Their kits are NOT written yet: at 21:00 the briefs folder had no B2359 SEAT file. The commission scopes them as panel app pages in `Panel/Apps/<App>/**` and tests, with fakes. It requires "the form of the newest stamped OXPd build kit", which carries "No az".
  - This is RELAYED from the commission, not from a kit. When those kits exist, Tuesday checks each one at X149's Stamp S3 before listing it.
- No seat was left out.

## The kit's differences from B2349 (by program: 2 lines inserted, 17 lines changed)
- **10 lines change only the tool's name or folder.** `open2349.py` became `open2361.py` (16 occurrences; 3 deliberate mentions of `open2349.py` remain, in the header note and THE TOOLS). `<src>` moved from d2349 to d2361.
- **The header note** is one line: "REVISION of kit B2349 (never launched): the beside list only". It also says that line 1's "drafter RAN" list belongs to B2349's drafter.
- **THE TOOLS:** the new sha256, 1176 lines, `148 of 148`, 34 mutants and m34. Evidence paths now point to d2361.
- **D6's beside sentence:** "X147, X148, R363 or X151 to X156 (the repository-only seats ...)".
- **The REFUSE line's pane sentence:** "or a name Stamp S3 lists that is not X147, X148, R363 or X151 to X156".
- **Two changes beyond the commission's list, both forced by the tool:**
  - Step 1(b)'s PREDICTED line is now `SELFTEST: 148 of 148 PASS`. Left at 144, it would stop the seat.
  - The Stamp's launch line now names the B2361 kit file. Left as it was, it would launch the superseded B2349.

## For Tuesday (MEASURED at 21:07)
- **X150's STATUS exists and its last line is `READY B2352-X150: ...`.** That counts as ended, so the gate accepts it. It reports "Azure Relay Sender on lab-to-server only (1 row)".
- **X151's last line is `READY B2355-X151: 79297736...`.** The commission said "LIVE now", but X151 has ended. `tmux list-panes` showed 0 OXPd2 panes (only `%0 tuesday`).
- Today the revision matters for X152 to X156, if they run beside X149.

## Not run
- No az of any kind, no gh, no login, no Azure call.
- Nothing read under `3_Access_Keys/` or `4_Credentials/`.
- No project write. No delete.
