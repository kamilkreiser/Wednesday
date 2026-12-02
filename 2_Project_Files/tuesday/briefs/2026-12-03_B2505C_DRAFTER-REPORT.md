STARTABLE: YES (once Tuesday stamps S2 with a main that holds pull request 141; until then the kit's Step 1 refuses on purpose)

# B2505C drafter report: lane L6, letter C, seat X206, Teams round 2 (the shell's places)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2505C_SEAT-X206_oxpd2-teams-round2.md` (266 lines), sidecar `.measured` beside it (131 claims, 131 measured; `stamp_check.py <kit>` rc 0). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2505C/` (`<d>`), seat tools `<d>/seat-tools/`. The drafter's first `date` read 03:20:40 AEDT and its last 03:34:00 AEDT, 2026-12-03.

## BLUF
- **Teams round 2 is small. It moves one control:** T2's back link `My teams` goes from the footer into the context, as `ShellPlaces(string.Empty, back, string.Empty)`. T1 and T5 give no place: the approved context of each is the title alone and their `ctx-r` is empty.
- **No header control is written** on any Teams page (MAP-T1, with a source for each control):
  - Search: the Teams module has no search.
  - Refresh: the views carry the next page's cursor but not their own, and the host serves no Teams page at all (Server R07: `/panel/teams/joined` returns a bare 404).
  - More: no menu exists.
- **`TeamsText.AllTeams` is removed.** The back link's label is the approved "My teams", which is the existing `TeamsTitle` text.
- **Every product and test text is frozen as files.** `<d>/seat-tools/frozen/` holds 7 files. They were written by two programs over the tarball of `78e7eeec`, and the seat re-makes them over its clone and compares them with `cmp`. There are 8 new cases (TP01 to TP04), 4 landed cells change (TM02, TM09, TV03, TV07), and there are 7 mutants in 2 suites. Teams `Total: 37 -> 45`, hosted `+8`, rules `+1`.
- **Gate B2503 M-1 is met:**
  - (1) TP04 plants `/panel/../x` in T2's back link inside a real Teams page. It counts the whole planted tag and has a legal-plant control. The mutant `mTpOriginOld` restores the old line 37 in the Teams copy and must turn TP04 red.
  - (2) Step 1 refuses unless the Teams copy's line 37 `cmp`s equal to `StateAction.cs:23`, and CHECK (2) repeats this before the commit.
  - (3) The PARTITION paragraph and HOLDS name line 37 as not the seat's.
- **I-4:** Teams needs no `h3` or `b` tag, so the summary lines 8 to 9 are not touched (Q-T4).

## Facts re-measured (instrument; control)
1. `main` = `8221dd32`. PR 141 is open with head `78e7eeec` (`gh api -X GET`). `compare` reads ahead 1, behind 0, 6 files. PR 141's check-runs: push jobs success, Analyze x3 success, one `CodeQL` row neutral.
2. The Teams copy's line 37 `cmp` `StateAction.cs:23`: rc 0 at `78e7eeec`; rc 1 at `8221dd32` (`differ: char 18, line 1`, the control).
3. THE TEAMS PLACES CHECK (`places_b2505c.py`): 12 of 12 EQUAL (T1, T2, T5 x 4 resolutions), 0 DIFF. Its two controls FIRED.
4. THE CENSUS (`census_b2505c.py`, frame 293 `.cs`):
   - C1 `All teams`: 3 lines (TM02:35, TV07:174, :176).
   - C3 `Classes(...,"ftr-l")`: TV03 :81/:84/:87.
   - C5: TM09 :167/:168.
   - C6 (crumb/btn-q/ctx-*): 0 in Teams. The control is 19 lines in ShellPlacesTests.
   - C8 (Teams pages outside `T/`): 0. The control, a planted Server line, FIRED.
   - The staged-tree prediction (`census_staged.out`) reads C1 0 and C8 0.
5. Frozen texts (`frozen_b2505c.py` via X200's `places_b2493.shell`, which reproduces `FROZEN_NONE` True):
   - `PageChannels` is 1043 bytes, sha256 `e593ae0e...`.
   - `decode_b2505c.py` reads 10 of 10 constants equal, and its `--plant` control FIRED.
6. `make_frozen_b2505c.py`: every edit `OLD occurs 1`, and every `MUTANT-OLD ... 1`, 6 of 6. `mTpOriginOld` applied to the head copy gives `8221dd32`'s copy byte for byte (True).
7. Teams `T/` cells: Fact 15, Theory 5, InlineData 22, so 37 cases, equal to gate B2503's `s5-teams Total: 37` (RELAYED).
8. Other reads:
   - dotnet `10.0.404`.
   - heavy-slots `2\n`.
   - `.private` and `.permissions.push` both `true`.
   - `gh auth status` logged in.
   - load 3.76.
   - `matching-refs/heads/b2505` 0.

## D-decisions (Tuesday's defaults in the kit)
- D1: a new `TeamsLayout.Back`.
- D2: T2 passes `ContextBack`, and More stays alone in `ftr-l`.
- D3: `AllTeams` removed.
- D4: T1 and T5 unchanged.
- D5: README, three edits.
- D6: new `TeamsPlacesTests.cs` and four landed rewrites.
- MAP-T1 and MAP-T2 are added to X200's MAP-1 to MAP-4.

## Chain inputs (each produced earlier or present at BASE)
| Step | Inputs | From |
|---|---|---|
| 0 | the kit, S1 to S8 | Tuesday's stamp |
| 1 | `<src>` (with `census_head.out`), `heavy.py`, origin, S2 | drafter scratch, S8, GitHub |
| 2 | BASE files, prototypes | Step 1 clone, design folder |
| 3 | `places_b2505c.py`, `places.out`, prototypes | Step 1 `<lane>/gate`, design folder |
| 4 | built BASE, `make_*`, `places_b2493.py`, `gate/frozen/`, empty `keep-compile` | Steps 1 and 2 |
| 5 | compiled tree, `mutants_x206.json`, new `keep` | Steps 1 and 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, `census_b2505c.py`, `census_staged.out`, `decode_b2505c.py`, `places_b2505c.py`, `words.py`, message file | Steps 6 and 1, a file written before 7 |
| 8 | commit, `origin/main`, `hosted3.py` | Steps 7 and 1 |

## Q for Tuesday (each with its default)
- **Q-T1 (header Search/Refresh/More):** default: not written. Alternative: a page-one Refresh link. This needs a cross-app consistency check with X204, X205 and X207, which may choose differently (OneDrive has a host route).
- **Q-T2 (AllTeams):** default: removed.
- **Q-T3 (Back helper):** default: in `TeamsLayout`.
- **Q-T4 (summary lines 8 to 9):** default: untouched.
- **Q-T5 (TP04 as a new cell):** default: a new cell, not inside TM10.
- **Q-T6 (T5 title "Scan to Teams" against the approved "Scan to this channel"):** default: unchanged. It is a FINDING for a later text round.
- **Q-S2:** the BASE slot must hold PR 141. If the B2504 re-scan changes PR 141's head by an empty commit, the squash tree is the same and Step 1's `cmp` still decides.

## UNMEASURED / NEVER RUN
- No build, compile, test, mutant run or .NET regex. The 7 frozen C# and markdown files were never compiled; Step 4 compile-first is the first time they are.
- The predicted Teams Total 45 and the mutant red sets are DERIVED.
- `census_staged.out` was run over a scratch tree, not a clone.
- How the panel browser draws `a.btn.btn-q` and the crumb, especially at Compact.
- Whether the sibling lanes pick the same header policy.

## Outside the fences (disclosure)
- One `sed -n 37p` output went to `/tmp/x`: one line of public test source, outside the scratch folder. It was not deleted, because the rules say quarantine and never delete.
- One shell call held a stray no-op `(cd /dev/null 2>/dev/null)` in a subshell. It changed nothing and wrote nothing, but it was a typed `cd` and it sent stderr to /dev/null.
- `mutants_c3.py --list` was invoked to measure the LIST line. It reads the json only. The rules prefer reading usage from the header.
- `<d>/staged/` is a scratch copy of `tests/` with the three frozen test files applied.
- Nothing was written outside `<d>`, the kit, its sidecar and this report.
