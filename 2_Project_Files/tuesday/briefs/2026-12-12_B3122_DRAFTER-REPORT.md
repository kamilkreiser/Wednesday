STARTABLE: YES, lane PNL (kit B3122A, seat X496): 2 comment lines in Datasec.Suite.Panel.Tests close BACKLOG 497 and 500; 0 path and 0 test-project overlap with X490, T1, C1, RG, LAB and ONB by program (planted control fired 5); main fc48e96c measured

# B3122 drafter report: kit B3122A, seat X496, lane PNL (Panel.Tests summaries), Tuesday s569, Sat 2026-12-12 02:36-02:40 AEDT

## Outputs
- Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3122A_SEAT-X496_oxpd-pnl-panel-summaries.md` (13077 B). Stamp slots S1-S8 and `READ-WHOLE-BY-TUESDAY: ____` are left empty.
- Sidecar: `...oxpd-pnl-panel-summaries.md.measured` (3965 B, 25 lines). `stamp_check.py` reports 25 claims, 25 measured. It exits 0 in launch mode, and in stamp mode with `STAMP_CHECK_REPO` set to the drafter's tarball extract of fc48e96c. The read list totals 78736 B (~19.7k tokens), under the 153600 B cap.

## FOUND
- Main: `fc48e96ccb54ed68b75d74865a403fe4208135c8` (GET 02:36:21; PR 319 merged). Open PRs: 0. `matching-refs/heads/b3122a`: 0 (control `heads/b3050a`: 1).
- 497: `PST:339` still reads "PB12 pins the stylesheet free of @media, !important, longhands and bounds on them." PB12 bans only the 7 `FitLonghands` names (`PST:44`), and only on `FitSelectors` (`PST:42`, `:628`).
- 500: `SFT:226` still reads "a page links every app again". The cell's control (`SFT:241-244`) counts only the Teams link.
- Both stale phrases occur in exactly 1 file each across all `.cs` and `.md` files at main, so there is no second place to fix.
- SPEC: SPEC 1 rewrites `PST:339` as 2 lines naming what PB12 bans and where. SPEC 2 makes the gate's own fix to `SFT:226` ("links Teams again").
- Blobs, BASE -> FINAL. BASE was measured by GET and by hash-object, and the two agree:
  - `PST`: 59ee4c2154... -> ce8d0d08d8ac46dc185e17393707ebcc289ca71b
  - `SFT`: 69fe911a4b... -> ab6a30416ab2f0229e0c9b88f94e38dfab6986e1
- Checks on the edit:
  - The comment-only program found 0 non-comment lines; its control fired 2.
  - Censuses: stale phrases 1 -> 0, new phrases 0 -> 1.
  - `words.py` over the 3 added lines and the subject: clean (control 13 of 13). Non-ASCII: 0.
- Test projects: only `Datasec.Suite.Panel.Tests` is edited and built. No `src/` change, so nothing else rebuilds. The only other csproj that names it is `src/Datasec.Suite.Panel/Datasec.Suite.Panel.csproj:3`, as InternalsVisibleTo.

## FOR TUESDAY
- **Hosted totals:** if PNL lands first, X490's hosted totals do not move. A comment-only lane adds 0 to `--total`, 0 to `--rules` (no file added) and 0 to `--unit`/`--floor` (no python cell).
- **Main's T is UNMEASURED by this drafter.** Main fc48e96c's push run 48814560579, read by hosted3.py without `--wait` at 02:38 and 02:40:
  - rules job OK: `RULES: clean (1315 files)`, `Ran 168 tests`, `UNIT-TEST FLOOR: ran 168, floor 168`.
  - secret-scan OK.
  - linux and windows were still in progress both times, so T was not read.
  - S2's 6614 is relayed from kit B3114A's PR 319 head run, not measured here. Tuesday reads T at the stamp.
- **L2 (outside both BACKLOG items):** PB12's own summary (`PST:381`, "the stylesheet holds nothing PB11's reader cannot read") claims more than its check covers. `FitFindings` does not look for a padding or border on the tile's content box, or for a selector of more classes, which `PST:337-338` names as unread shapes. Default Q2 (a): leave it out of this lane and give it to a records seat as a new BACKLOG line.
- **Q1 deviation from the gate's literal fix:** the default (a) does not use the gate's literal "the longhands it reads". PB11's reader reads shorthand sides, not a longhand (`PST:337` "Its reader does not read a longhand"). SPEC 1 therefore names the three side longhands and the four bounds. Option (b) keeps the gate's literal words if Tuesday prefers it.
- **Fold into T1:** sweep B3117 said PNL "could be folded into T1". Default Q3 (a) keeps it as its own seat: kit B3114A already has its blobs and owned list, and the projects are disjoint.

## TESTED / HOW
Instruments:
- GET with `GH_CONFIG_DIR` set to the project's own, read only: branches/main, pulls?state=open, matching-refs, contents sha of the two files, and the tarball of fc48e96c.
- `python3 -I` over the tarball:
  - `tl.py`: printed every cited line.
  - census: phrase counts across the repo.
  - `apply.py`: anchored replace with count asserted 1, then hash-object, line lengths, and the comment-only diff.
  - `partition.py`: overlap check with planted controls.
  - a reader's model of `FitFindings`, for the margin-bottom claim. It is a model, not a compiled run.
- `/usr/bin/grep -c -i`, each with a control.
- `words.py`; `hosted3.py` without `--wait`; `stamp_check.py`, in both modes.

Partition sets:
- X490: `owned_x487.txt`, sha256 `eafc074a...ce651f`, read only.
- T1 and C1: taken from their kits' PLACES.
- RG, LAB and ONB: taken from sweep B3117, because their kits did not exist at 02:37 (ls). If those kits widen OWNED, Tuesday re-runs the partition at the stamp.

Writes: the kit, its `.measured` sidecar and this report, plus scratch files under `/private/tmp/claude-501/s/874197235935/scratchpad/b3122/`. Nothing written under `!CODING`. No git write, no Jira, no mail, no message to anyone.

## DROPPED / UNMEASURED
- Dropped: nothing. Both items are kept.
- UNMEASURED:
  - main's hosted T (the run was in progress).
  - `S0p`, the Panel.Tests total (the seat prints it).
  - the MSBuild summary text.
  - the margin-bottom pass, which rests on a reader's model only.
- Measured, for the record: the dotnet version printed 10.0.404 from the project's `.tools/dotnet` (`--version`, read only).

DRAFT B3122: DONE
