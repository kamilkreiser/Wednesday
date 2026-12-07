STARTABLE: kit A (X329, CP1) YES, heavy, but it pushes only after X328 has landed or passed its Step 0 (they share one file) | kit B (X330, OX1) YES, heavy, can start now

# B2754 drafter report (read-only drafter for Tuesday s466; first `date` 18:35:39, last 18:51:22 AEDT, Mon 2026-12-07)

## BLUF
- Kit A `2026-12-07_B2754A_SEAT-X329_oxpd2-cp1-info-guide-pages.md` (10585 B). Sidecar: 15 of 15 measured, and `stamp_check.py` exits 0.
- Kit B `2026-12-07_B2754B_SEAT-X330_oxpd2-ox1-scan-profile-cells-mask-mark.md` (11049 B). Sidecar: 14 of 14 measured, and `stamp_check.py` exits 0.
- **Both kits are over the 10 KB cap**, by 0.3 KiB and 0.8 KiB. I cut them three times. What remains is the authority quotes, the 247/204 signatures, the hosted line and the launch line.
- Tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s466/d2754/kitA-tools` and `kitB-tools`. Each holds byte copies of the X316 seat tools: clone.py, heavy.py, hosted3.py, mutants_c3.py and words.py, whose sha256 are equal to s461/d2730c. Each also holds a commit message. Kit A adds `owned_x329.txt` (31 rows). Kit B adds `mutants_x330.json` (6 frozen rows).
- Disjointness program: `.../d2754/disjoint2754.py`. Its outputs are `disjoint.txt`, `disjoint_widened.txt` and `disjoint_plant.txt`.

## Facts I re-measured (each with its instrument)
- **Main is still f25abc4c.** `ls-remote` printed `f25abc4c2a6804722478b870312e1abab119fc0d` at 18:3x. Open pull requests: 0 (GET). `matching-refs/heads/b2754` reads 0; the control `heads/b27` reads 15.
- **Main's push run** is run 47762954261 (GET). Both legs print `total: 5406`. Linux `skipped: 4`, Windows `skipped: 21`. The four guard lines read 48, 46, 49 and 47 files. Rules read `RULES: clean (1145 files)`, plus `Ran 162 tests` and `floor 162`. Logs are in `d2754/logs/`.
- **The sweep's code copy matches main.** `d2752/src` is blob-equal to main's tree GET for 267 of 267 files under Server, Panel, Adapters.Oxpd1 and their tests (`git hash-object`; `d2754/blobcheck.txt`). Control: a planted text differs. Every `file:line` in the kits was printed from that copy by `awk`/`grep -n`.
- **The BACKLOG items are quoted from source.** BACKLOG sha256 starts `21af5065c1d3b22e`, as the sweep read it. Item 324 is at 2540-2546, 393 at 3075-3081, 349 at 2739-2745, 155 at 1186-1193 and 270 at 2085-2093. The design note B2721F has sha256 `7c00f85f...`.

## D-decisions and findings (for Tuesday)
- **D1. The sweep's CP1 owned set (24 files) is too narrow.**
  - Seven landed panel test files pin a first page's header text: `TeamsPlacesTests.cs:15,:35`, `SharePointPlacesTests.cs:20,:38` and `OneDriveOriginTests.cs:18,:41`. Header assertions also appear in `MailflowShellTests`, `MailflowPlacesTests`, `TeamsV2Tests` and `SharePointV2Tests` (grep census of `hdr`, `hb` and `no-c`).
  - Adding the two links will redden those cells.
  - Kit A widens OWNED PATHS as a property. These seven may change only where an expected text gains the two links, and each such cell must be named.
- **D2. CP1 and X328 are not disjoint by file.**
  - Kit B2753A line 22 owns `src/Datasec.Suite.Server/README.md`, and so does CP1.
  - The program printed `overlap X329-X328 1`, and the plant control raised it to 2.
  - The hunks are far apart: CP1 touches line 18 and the route table, X328 touches 292-293.
  - X328 stops if a CP1 branch is on origin at its Step 0. So kit A's default (Q-5) is to push after X328 lands, and its MAIN MOVED step lets exactly X328's landing rebase. X330 and X326 share 0 files with everything.
- **D3. The 349 name check needs extra rows.**
  - A swapped pair (fileTypes before colorMode) cannot kill a mutant that removes the name check at `:305`. That pair is refused anyway, because `ValueOf` of an element with children is null.
  - So kit B adds `pair-renamed` and `pair-attr` and splits `:305` into two mutants: six frozen rows in all.
  - `mutants_c3.py --list` printed `LIST: 6 mutants, 1 suites, 4 cells`, and each OLD text occurs once (`grep -c -F` printed 1 for each).
  - **None of the NEW texts has been compiled.**
- **D4. The 155 mark is text.** It is the replacement text plus `[removed:children]`, not an element or attribute.
  - An added name could collide with the device's own attribute, and `XElement.Add` would throw.
  - Cost: `Oxpd1Soap.Holds` searches the serialised copy, so a password that is a substring of the mark is refused. Today the same is already true of the placeholder text (Q-1 says so).
- **D5. 270 is recorded, not reordered.** Replacing ids before the scrub could leave part of a secret that contains an id. The README Limits sentence and cell O03 pin the safe half.
- **D6. Version is 0.1.0, read from the assembly to three parts.** The informational version would carry a `+sha` and fail `InformationView`'s rule (`CommonViews.cs:150`).

## Questions for Tuesday (each has a default; S4 slots)
- **Kit A:**
  - Q-1: fold 393 in (default yes).
  - Q-2: the status probe as in the design's 4 (default); alternative b is no probe.
  - Q-3: the version is `0.1.0`.
  - Q-4: the links go on every page the five pages draw.
  - Q-5: push after X328 lands.
- **Kit B:**
  - Q-1: the mark is text.
  - Q-2: 270 is recorded.
  - Q-3: start beside X329.

## Lock, partition and controls
- Both kits use ONE heavy slot through heavy.py. `heavy-slots` = 2 (sweep).
- X328 is also heavy, and X326 may take a slot for its lab steps. Waits are normal.
- Partition by program at f25abc4c:
  - Sizes: X329 31 (widened), X330 33, X328 4, X326 0.
  - Overlaps: X329-X330 0, X329-X328 1 (`SV/README.md`), X330-X328 0, every X326 pair 0.
  - Named files missing from the tree: 0. New files already in the tree: 0.
  - Controls: B expands non-empty (True); self-overlap equals size (True); a path outside every set exists (True); the planted Hub path raises the overlap to 2 (FIRED).
- B2755 (records R434) is a records seat and not a repository lane. It was not read.

## Chain inputs (every input exists at BASE or comes from an earlier step)
- **Kit A:**
  - Step 0 needs the kit and the stamp.
  - Step 1 needs `<src>`, the origin and S2.
  - Steps 2 and 3 need the clone (1).
  - Step 4 needs the cells (3).
  - Step 5 needs the green tree (4) and the seat's own json (5).
  - Step 6 needs the tree (5).
  - Step 7 needs the staged tree (6), plus `words.py` and the message (1).
  - Step 8 needs the commit and `hosted3.py` (1).
- **Kit B:** the same, except that Step 5 needs `gate/mutants_x330.json` (1), copied into scratch and given one row.

## UNMEASURED / never run
- No clone, build, test, mutant run, gitleaks run or compile was done.
- Every new total, the 7 of 7 and 4 of 4 mutant matches, and the rules count of 1148 for kit A are PREDICTED.
- Not checked: whether the five pages' header fits the two links at Standard and Large size, and whether the Graph services can be called from `CommonRoutes` without editing an app route file. Kit A stops if they cannot.
- Whether any Lab or Server cell pins a masked text with element children: the census found none (Lab MaskingTests checks only that a marker is absent). PREDICTED, not run.
- Panes and the live heavy-slot state were not read by me. They are S3's.

## Outside the fences (disclosure)
- Writes went only to the two kits, their sidecars, this report and `fleet/state/s466/d2754/`.
- GitHub calls were GETs only, under OXPd's `GH_CONFIG_DIR`. That covered refs, pulls, runs, job logs (fetched with `--allow-escape-sequences` into scratch) and the tree.
- There was no Jira call, no `cd`, no key folder and no secret read.
- I read the B2753A kit (X328) and B2753's `kitA` scratch listing for the partition only.
- I ran `git log -1` in TUESDAY's own repository once, to show the identity line's shape. The addresses were masked.
