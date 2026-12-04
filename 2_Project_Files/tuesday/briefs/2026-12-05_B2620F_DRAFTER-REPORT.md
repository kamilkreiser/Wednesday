STARTABLE: yes — kit D (owed 270's frame recorder) is re-pinned to BASE 589f8a12 as kit 2026-12-05_B2620F_SEAT-X264_oxpd1-agent-frame-recorder.md; the frozen change is the same bytes (THE FILES' BASE and AFTER sha256 are B2600D's, equal at the new BASE); what moved is the test-project census (PR 177's 3 cells), the hosted numbers (4948 / 1122 / unit 159) and ci.yml's FLOOR line; stamp_check exit 0; never compiled.

## BLUF
- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2620F_SEAT-X264_oxpd1-agent-frame-recorder.md`, **72162 bytes**, 232 lines, 9 unfilled slots (S1 to S8 and READ-WHOLE). Sidecar `.measured`: **161 claims, 161 measured, `stamp_check.py` rc 0** (run alone, output in `<d>/stampcheck.out`).
- **Seat's reading total about 197 KB:** the kit 72, the frozen files and the edits tool 46, AgentRoute 5, AgentRig 14, CellBoundTests 2, the project CLAUDE.md 12, kit X216's named sections about 25, the partial source reads about 20.
- **Old kit untouched.** The new kit was built by a program (`<d>/tools/make_kit.py`): 54 exact replacements (each OLD counted once before it was replaced) plus 10 name renames over a copy of B2600D's text.
- **Scratch `<d>`:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s401/d2620f/`. Its `seat-tools/` is the seat's `<src>`.
- **The change is unchanged.** It is still one file modified (`SV/Oxpd1/AgentRoute.cs`) and two added (`SV/Oxpd1/AgentFrameRecorder.cs` and `ST/AgentFrameRecorderCellTests.cs`), with 5 mutants. Gate: ONE G1. Lock: one OXPd heavy slot.
- **What moved between `eb63df22` and `589f8a12`** (compare: ahead 8, behind 0, 42 files):
  - none of the lane's 3 paths;
  - none of the 12 rebase-STOP files (18 landed files' sha256 printed at both BASEs; only `ci.yml` differs, by `FLOOR=154` -> `FLOOR=159` at `:253`, the same line count);
  - `ST` gained PR 177's `PanelScanStartDeviceTests.cs`, with cells N26 to N28.
- **What that changes in the kit:**
  - census: labels 185 -> 193, `.cs` files 33 -> 34, `[Fact` 102 -> 108, `[Theory` 83 -> 85, `[InlineData(` 372 -> 390;
  - hosted: total 4948 -> 4972 (PREDICTED), rules 1122 -> 1124, unit and floor 159;
  - the mutant json's `cells` list now holds the 193 labels; its rows are byte-equal to B2600D's;
  - BACKLOG 270 moved from `:2062` to `:2071`.

## ITEMS RE-MEASURED AT 589f8a12 (`gh api -X GET commits/main` at 08:03:01 and 08:10:35, both 589f8a12)
- **Owed 270, first note:** `BACKLOG.md:2071` reads `[ ]`: OPEN. No recorder exists at main: `grep -r -l -E 'AgentFrame|Oxpd1CaptureStream'` over `src` and `tests` found 0 files (control `Oxpd1AgentRoute`: 5 files).
- **Old seat X252 never ran:**
  - Briefs: 0 names match `x252|b2600d|x264|b2620` (control `x25`: 21);
  - `.tools`: 0 names match `x264|b2620` (control `x25`: 9);
  - `matching-refs/heads/b2600d` 0 and `heads/b2620f` 0 (control `heads/b26`: 9).
- **Frozen group at this BASE:**
  - `edits_x264_b2620f.py proto` printed OLD-count 1 and 1, with 2 NEW files. `apply` on a full BASE copy gave AFTER sha256 `e412f5ac` / `1e911f7c` / `dfff7eae`, equal to B2600D's. A second `apply` refused with rc 1.
  - `rawcheck` printed TOTAL 0 (controls 2 and 0).
  - Each mutant's OLD occurs once at AFTER. `--list` printed `LIST: 5 mutants, 1 suites, 193 cells`, rc 0.
- **Added-line checks (913 added lines):**
  - `words.py`: clean (control 13 of 13);
  - B-number, seat-id and `oxpd2` scans: 0, 0 and 0 (controls 2, 2 and 1);
  - non-ASCII bytes, tabs and carriage returns: 0;
  - `gitleaks dir` 8.30.1: no leaks (planted control: 1 leak).
- **Expected diff:** B2600D's `x264_b2620f_expected.diff` is kept byte for byte (sha256 `290c0ac5`). `pmcmp.py` found its `+`/`-` lines equal to this BASE's diff in 3 of 3 files (913 added, 2 removed). A planted one-word change printed `equal False`.
- **Hosted run 47405610484** (push, attempt 1, 7 of 7 check-runs success):
  - linux and windows: total 4948, skipped 4 / 21, failed 0, guards 48 / 46 and 49 / 47;
  - rules: Ran 159, FLOOR 159, `RULES: clean (1122 files)`;
  - Server.Tests ran in 1m 32s 342ms on linux and 2m 11s 205ms on windows.
- **Toolchain and repository:** dotnet `10.0.404` (drive-local), gitleaks `8.30.1`. `.private` true, `.permissions.push` true. `heavy-slots` is `2\n`. The shared checkout does not hold BASE (`cat-file` rc 128).
- **Open pull requests:** 0 at 08:03; 1 at 08:10:36. That one is **183**, X260's branch at `b2554c94`, with 11 files and none of this lane's.

## OWNS INTERSECTION (`<d>/tools/disjoint2620f.py`, output `<d>/disjoint.txt`)
- The lane's 3 paths were checked against:
  - A's Entra globs;
  - B's `build/**` and `.github/**`;
  - C's project file;
  - G's 3 X239 paths (the property of kit B2573: `Oxpd1OnboardAgentVerb.cs`, `SV/README.md`, `ST/SecretPutEntraTests.cs`);
  - X260's 11 paths, re-read from `pulls/183/files`;
  - the records files;
  - the D and E repositories.
- Result: **`pairs 75 overlapping 0`**; `CONTROL overlap fires: True`.
- Shared but not a path: lane G adds a file to the same test project (`ST`) and the same census `CellBoundTests.B01`.
- No sibling B2620 kit existed at drafting, so the partition is checked from this side only.

## QUESTIONS (each with the kit's default)
- **Q-D1 (STOP-CLASS):** the recorder is outside the token question, which is now RULED c. The card shows `choice='c'`, `ruled_ts=2026-12-05T07:31:37`; the commission quotes 07:30:59, presumably Kam's message time. **Recommend: launch.** No alternative is left.
- **Q-D2 (STOP-CLASS, launch order):** launch in the first heavy slot free after lane A (X261) has started, beside at most one other heavy OXPd lane. X260 holds a slot, and A, F and G all want one of 2. **Recommend the default.** Alternative: F before A.
- **Q-D3 (STOP-CLASS):** no Server README line. `SV/README.md` is lane G's; its `:135` and `:595` "writes no log line" sentences stay exact while the switch is off, and a README line is owed. **Recommend the default.** Tuesday may ask lane G to carry the sentence only after F lands.
- **Q-D4:** the switch is read per request, exact ordinal `on`, with no `ServerHost.cs` line. Default.
- **Q-D5:** lengths as well as counts. Default.
- **Q-D6:** ONE G1 gate. Default.
- **Q-D7:** Opus, round 1 of 2. No round is spent, since X252 never ran. Default.
- **Q-D8:** names `X264` / `b2620f-x264`, branch `b2620f/x264-oxpd1-agent-frame-recorder`, pane `Datasec/OXPd2-X264`; READY at Step 0 + 180. Default.
- **Q-S (for the stamp, new):** if S2 re-pins to a `main` that holds lane G's `SecretPutEntraTests.cs`, its labels are not in the mutant json's `cells`. A red of one in the mutant run reads DIFFER, which the seat asks about and does not fix. **Recommend: accept**, because such a red would be a real signal. Alternative: re-generate the json at the stamp.

## UNMEASURED / NOT RUN
- **Never compiled or run.** Neither this drafter nor B2600D's compiled the C# (both new files, both route edits, five mutant NEW texts). The kit's Step 3 compile-first pass is the first measurement.
- The local Server.Tests `Total` at BASE.
- `mutants_c3.py` was run in `--list` mode only.
- The slot member types of `Oxpd1FrameSlot` (sidecar 474b8614 and a20c515b) are RELAYED from B2600D's sidecar over byte-identical files, not re-run.
- The device's real framing; the later device kit stays device-held.

## LESSONS APPLIED (ledger rows 2026-12-04 and 2026-12-05)
- PRIOR-WORK counts carry exact commands and include a Briefs-folder count (the X227 row).
- The new BASE's first 8 hex `589f8a12` hold no `b` plus four digits (the scan1947 trap).
- No `"""` check trap: `rawcheck` already passes a verbatim close.
- Every clock in the kit was printed by `date` or by a GitHub read in the same command.

## OUTSIDE THE FENCES (disclosure)
- **Written:**
  - the kit and its `.measured` sidecar (via `stamp_check.py --init`, then filled by `<d>/tools/fill_sidecar.py`);
  - this report;
  - scratch under `fleet/state/s401/d2620f/`.
- **Read-only verbs used:**
  - GitHub: `gh api -X GET` only, under OXPd_2's `GH_CONFIG_DIR`;
  - the card: `decision_queue.sh show` (a read verb);
  - git in the project: `cat-file -e` and `rev-parse` only.
- **Not done:** no Jira, mail or board; no project-folder write; no build; no `/tmp`.
- **One refused call:** I typed a `cd` once; the hook refused it and nothing ran.

LAST READ: Sat  5 Dec 2026 08:12:58 AEDT
