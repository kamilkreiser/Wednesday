STARTABLE: YES — kit X244 (lane B) is drafted on the BASE you named, its three apply programs are run green on a prototype, its 7 mutants all MATCH, and stamp_check exits 0; it waits only on your stamp and Q-B1 to Q-B6.

# B2586 lane B drafter report (seat X244, the release guard follow-up)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2586B_SEAT-X244_oxpd2-release-guard-pins.md` (50531 bytes, `wc -c`), sidecar `....md.measured` (8210 bytes, 88 claims, 88 measured). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s382/d2586B/` (`<d>`). Drafting clocks by `date`: 18:04:57 to 18:19:53 AEDT 2026-12-04.

## BLUF
- The kit closes the gate's three Minor findings on pull request 167 (VERDICT B2583: M1, M2, M3). It makes no change to any rule of the guard.
  - **K20** pins the zlib read: its text set (a byte from 0x80 up fires; a tab and a CR stay quiet), its check bits and its window bound.
  - **K21** pins the short-file length guards: an empty file and two one-byte files must give `GUARD: clean (3 files)`.
  - **One Limits sentence** says the list of formats is not closed.
- Size: 3 files modified (`build/release_guard.py` docstring only, `build/tests/test_release_followups.py`, the `ci.yml` FLOOR line), with FLOOR 152 -> 154. No .NET file, no heavy slot, no `repo_rules.py` change.
- The guard's code is AST-equal to BASE. So no publish folder can change its verdict, and the kit drops kit X242's false-finding scan (Q-B4).

## Facts re-measured (instrument; control)
- BASE `2e0ddcb1a8efd1f08dc30cc43045848838fe1450`: `gh api -X GET commits/main` at 18:05, pull request 168, one parent. Open pull requests: 0. `matching-refs/heads/b2586`: 0 (control `heads/b25` 28).
- The last commit under `build`/`.github` is `d9d44cbd` (pull request 167). BASE's four lane files hash to kit X242's PREDICTED head values (`shasum -a 256`).
- Tarball: 1112 files. Key-like paths: 0 (`tar -tzf | grep -c -i -E`). It was extracted with those patterns excluded.
- Push run 47285264533: push, attempt 1, success, 4 jobs green. From the three job logs (GET with `--allow-escape-sequences`, `grep -o -E | uniq -c`):
  - `total: 4850` twice on each leg
  - `skipped: 4` linux and `21` windows
  - guards 48/46 linux and 49/47 windows
  - `Ran 152 tests`, `UNIT-TEST FLOOR: ran 152, floor 152`, `RULES: clean (1112 files)`

  These equal the commission's relayed numbers. The `secret-scan` log was not read; its conclusion was.
- Census (`grep -c -E '^[[:space:]]+def test_'`, column-1 0): 4+12+7+19+43+54+13 = 152 = `ci.yml:253` `FLOOR=152`.
- Prototype (`<d>/runall.zsh`, `<d>/runs/runall.out`, every run the whole suite):
  - BASE `Ran 152 OK`
  - after the followups program: `Ran 154 FAILED (failures=1)`, the floor cell alone
  - after the guard program: the same
  - after the ci program: `Ran 154 OK`
  - `LIST: 7 mutants, 1 suites, 5 cells`
  - `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`
  - `Ran 154 OK` again after the mutants
  - `repo_rules.py`: `RULES: clean (1112 files)` on BASE and on the prototype (scratch gits)
  - the ci program printed `REVIEWED_WORKFLOW ... unchanged True`
- Control that the cells, not BASE, kill the mutants: the same 7 rows over a copy of BASE (`<d>/runs/mutants-at-base.out`). Six rows red nothing, which reproduces the gate's five survivors plus a new `mZlibTextNoCR`. `mZlibLenOff` already reds `test_g2_empty_list_warns_and_still_judges_by_the_other_rules` at BASE (and two release-mode cells at head), so its expected set names all four.
- Scans over the 27 added lines: `words.py` `WORDS: clean (1 files)` (`--control` 13 of 13). B/X ids 0, 40/64-hex 0, io words 0, `"""` 0, non-ASCII 0, each with a control that fired.

## D-decisions taken in drafting (all Tuesday's to overrule)
- **D-a:** the kit adds new cells rather than editing K17, so every landed cell stays byte-equal (Q-B1).
- **D-b:** K21 filters on lines that start with `GUARD: `. My first draft compared every line and failed on the `GUARD-WARN:` line the empty test deny-list prints (MEASURED).
- **D-c:** the K20 heads are written as `bytes((0x78, 0x9D, 0, 1))`. My first draft used `\x78`/`\x88` escapes, and `words.py` reads them as seat ids (2 false hits, MEASURED). The frozen text reads clean.
- **D-d:** the mutant runner is kit X242's `run_mut_b2581c.py`, unchanged (sha256 equal). The other five runners are copied by `cp -n` and match by `cmp`.
- **D-e:** the false-positive `"""` check is written into Step 7 check (11) as the commission asks. It counts only a `"""` that opens a C# raw string in an added `.cs` line, which is 0 by construction here.

## Questions for Tuesday (each with its default)
- **Q-B1:** new cells K20 and K21, FLOOR 152 -> 154 (**default**). The alternative is the gate's wording: rows inside K17 plus K20, FLOOR -> 153. That changes a landed cell.
- **Q-B2:** M3 as one Limits sentence, no new rule (**default**). The alternative is to add magics for the named formats. That widens the guard and means a new round.
- **Q-B3:** gate Info I4 (the short docstring line `:44`-`:45`) does not ride (**default**, because the commission's lane B row names only the three Minors). The alternative is to reflow it, which needs a new PREDICTED sha256.
- **Q-B4:** no false-finding scan (**default**: the code is AST-equal). The alternative is kit X242's Step 3 scan, about 10 minutes.
- **Q-B5:** ONE G1 gate on Opus 5.5, round 2 of 2 on the class (**default**).
- **Q-B6:** names `X244`, `b2586b-x244`, branch `b2586b/x244-release-guard-pins`, READY at Step 0 + 90, push by Step 0 + 75 (**default**).

## Chain inputs (each input made by an earlier step or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp | Tuesday |
| 1 | `<src>`, origin, S2 numbers | my scratch, GitHub, stamp |
| 2 | files at BASE | Step 1 clone |
| 4 | clone at BASE, 3 programs | Step 1 |
| 5 | green tree, mutants json, runner | Steps 1, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, BASE blobs, words.py, message file | Steps 6, 1, written before 7 |
| 8 | commit, origin/main, hosted3.py | Steps 7, 1 |

## UNMEASURED / NOT RUN
- No clone, commit, push, `hosted3.py`, `clone.py`, `run_step.py`, gitleaks, CodeQL, dotnet or heavy job.
- The Step 7 checks have not been run on a staged tree: they are marked NEVER RUN in the kit.
- Not re-measured: X239's HOLDS line (RELAYED from kit X242) and `test_pipeline_controls.py` lines 8-11 (RELAYED; the file is byte-equal).
- Pane census: 0 OXPd lines of 3 panes, with no positive control.
- The magic bytes of the formats D3 names are GENERAL KNOWLEDGE. What I measured is only that the guard checks none of them (0 each, control `CD001` 3).
- Not read: `CLARIFICATIONS.md` and `BACKLOG.md` (the seat reads them at Step 0).

## Outside the fences
None. I wrote only the kit, its `.measured`, this report, and files under `<d>`. In `<d>` I created and ran `git init` in two scratch copies (`basecopy`, `proto`) to run `repo_rules.py`, and moved one superseded prototype to `<d>/_quarantine/proto-1`. I made no write to any project repo, no Jira, mail or HTTP call (GitHub GETs only), and read no key folder.
