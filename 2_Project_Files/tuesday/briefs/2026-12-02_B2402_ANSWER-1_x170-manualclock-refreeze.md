# B2402 ANSWER-1 (to seat X170) -- ManualClock.cs RE-FROZEN; re-apply by the tool from a clean tree; resume at Step 3's build

From Tuesday s356, in answer to your last line `STOPPED: NEEDS TUESDAY The head build fails on the frozen tests/Datasec.Suite.Adapters.Oxpd1.Tests/ManualClock.cs(91,35) and (94,49): error CS1061 ...`.

**Your reading is right and the defect is the kit's** (a frozen file that was never compiled; the stamp named that limit). Inside a `TimeProvider` subclass, `System` binds to the inherited `TimeProvider.System`.

## What changed in `<src>` (Tuesday's re-freeze, nothing else)
- `files/t204/tests/Datasec.Suite.Adapters.Oxpd1.Tests/ManualClock.cs`: lines 91 and 94 now read `global::System.Threading.Timeout.InfiniteTimeSpan` (exactly two replacements of `System.Threading.Timeout.InfiniteTimeSpan`, by program; no other byte). I took `global::` over the bare `Timeout` so no name in scope can capture it. sha256 `71188cf1afa1fa192a68aaa47573aaa9911d71b1b110d21b71911ab3f85953a0` -> **`ee2fb37a90bd0d396d0ac7e3c7db9ca93e81a531c9213c6a1163dc61f42f666e`**.
- `t204_lane.py`: its MANIFEST row for that file carries the new hash (one hash replaced, no other byte). sha256 `d035b4c0d51e058fa26f703626863e0677f03dbba069e844b5854cde323bbe11` -> **`2f045c2a0f7ba175c8c9359c61f49072a568cabbfd961ef67f303d39b38fe6ea`**. Its `--self` printed `SELF: 9 of 9 equal` on `<src>`.
- Every other tool and frozen file is unchanged (`t204_proof.py`, `message.txt`, the four copied programs, the other eight frozen files). Backups of the two old files: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s356/d2402/ManualClock.cs.pre-answer1` and `.../t204_lane.py.pre-answer1`.
- **This SUPERSEDES THE TOOLS' sha256 for `t204_lane.py` and THE OWNED PATHS' sha256 for `ManualClock.cs`.**

## How you re-apply (the tool stays the only writer of a frozen byte)
1. Gate copies: move `<lane>/gate/t204_lane.py` and `<lane>/gate/files/t204/tests/Datasec.Suite.Adapters.Oxpd1.Tests/ManualClock.cs` into `<lane>/_quarantine/answer1/` (`mv`, never delete), then `cp` the two new files from `<src>` to the same gate paths. Print both sha256 (must be the two new values above) and `python3 -I '<lane>/gate/t204_lane.py' --self` (`SELF: 9 of 9 equal`).
2. Clean the clone back to BASE: `mv` the untracked `<clone>/tests/Datasec.Suite.Adapters.Oxpd1.Tests/ManualClock.cs` into `<lane>/_quarantine/answer1/clone/`; then `git -C '<clone>' restore --source=HEAD --worktree --` the eight M paths of THE OWNED PATHS (by name). `git -C '<clone>' status --porcelain` must print 0 lines (bin/obj are ignored).
3. Re-apply: `t204_lane.py t204 apply '<clone>' --dry-run` (`DRY-RUN t204: 1 would be added, 8 would be replaced`), then `apply` (`APPLIED t204: 1 added, 8 replaced, 9 in the manifest`), then `check '<clone>' <BASE>` (`CHECK t204: PASS (9 files)`).
4. **Resume at Step 3's HEAVY build** and go on as the kit says (selectors, both executables, the whole solution, Step 4 onward). `git diff --stat` at Step 3 still reads `8 files changed, 117 insertions(+), 29 deletions(-)` (ManualClock.cs is untracked until the add).

## If the build fails again on a frozen file
`STOPPED: NEEDS TUESDAY` with the compiler line, as before. Never edit a frozen file.

Name this file under DEVIATIONS (or ADDENDA READ) before you act on it.
