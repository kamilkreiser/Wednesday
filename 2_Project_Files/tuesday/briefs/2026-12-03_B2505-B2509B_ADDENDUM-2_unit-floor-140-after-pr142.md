# ADDENDUM-2 to seats X204 (kit B2505A), X205 (kit B2505B) and X209 (kit B2509B), from Tuesday s366: OXPd main moved; the unit floor is now 140

**Each of you reads this whole; it binds each of you the same way.** It names three seats because the fact is shared; a line naming another seat is still not yours to act on.

**What moved (read by Tuesday at source):** OXPd `main` is now `81010b55eab9fd7929eb1b08beac888718c3b81d` (pull request 142 landed on `b7608eca`; `compare b7608eca...81010b55`: exactly `.github/workflows/ci.yml`, `build/release_guard.py`, `build/repo_rules.py`, `build/tests/test_oxpd1_edition.py`, `build/tests/test_pipeline_controls.py`, `build/tests/test_release_followups.py`). It changes none of your owned paths and none of your kits' STOP lists for a moved main (`build/**` and `.github/**` are "any other landing: name it and go on"). Its own push run read MAIN GREEN 7 of 7.

**What changes for you (and only this):** PR 142 raised the CI unit floor. At `81010b55`, `.github/workflows/ci.yml:253` reads `FLOOR=140`, and PR 142's own run printed `UNIT-TEST FLOOR: ran 140, floor 140`, `RULES: clean (1021 files)`, linux and windows `total: 4315`. So, after your rebase onto `81010b55` (your kit's SHARED FILES AND MAIN rule, before your first push):
- wherever your kit says `Ran 133 tests`, `--unit 133 --floor 133` or `floor 133`, read **140** (`unittest discover -s build/tests` must print `Ran 140 tests` and `OK`; `hosted3.py ... --unit 140 --floor 140`);
- your `--rules` is the new main's `1021` + your own added files (X204 and X205 add 1: `--rules 1022`; X209 adds 2: `--rules 1023`); your `--total` is `4315` + your new cases (X204 +9 = 4324; X205 +18 = 4333; X209 +36 = 4351). Print the arithmetic in STATUS.
- X209 only: lane X208's new cell K03 now runs on main and reads every `.cs` file of `src/Datasec.Suite.Server/` outside `Oxpd2/`; your ADDENDUM-1 (no added `oxpd2` text there) is exactly what keeps it green. `unittest` after your rebase must print `OK` (a red K03 is `STOPPED: NEEDS TUESDAY K03 <file>:<line>`).

If you already pushed on the old base, push nothing again: end `STOPPED: NEEDS TUESDAY pushed on <sha> before PR 142` and Tuesday decides. Nothing else in any kit changes: no FROZEN name, cell, assertion or mutant row moves. Record this under DEVIATIONS as "by Tuesday's ADDENDUM-2" and name it under ADDENDA READ.
