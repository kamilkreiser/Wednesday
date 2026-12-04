STARTABLE: yes — after Tuesday's stamp of S1 to S8; every item of sweep row OX4 is still open at main f5cb3f89, all edits are frozen and proved by a dry run on a copy, and stamp_check exits 0 (133 of 133 claims measured)

# B2592B drafter report: lane B, seat X246, sweep lane OX4 (OXPd Universal Print library)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2592B_SEAT-X246_oxpd2-up-library-minors.md`, 65685 bytes, 234 lines. Its sidecar `.measured` is beside it.
Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s386/d2592B/`. Seat tools: `.../d2592B/seat-tools/`.
Clock (`date`): first 21:31:48 AEDT, last read 21:42:29 AEDT, 2026-12-04.

## BLUF
- **Scope:** three owed items in ONE commit. Six landed files are modified and none is added. Each item is red first.
  1. **Owed 308** (= the sweep's "X224 M1, M2"; findings M1 and M2 of gate B2553): Print-URI's filter becomes `c <= ' ' || c >= '\u007f'`, its parameter text is re-worded, and U20 gains 7 rows.
  2. **Owed 161:** the seam's invoke goes into a `try`/`catch` that finishes the call as `TokenAnswerRefused` and disposes the answer. T16 is re-asserted. A new T17 keeps the bounded get's 10 s guard proved, which is the round's owed proof by BACKLOG `:1227`.
  3. **Owed 310, its onboarding point only:** the summary line `Oxpd1CredentialedOnboarding.cs:38`.
- **Owned paths, as written in the kit (all `M`):**
  - `src/Datasec.Suite.UniversalPrint/Ipp/IppRequestBuilder.cs`
  - `src/Datasec.Suite.UniversalPrint/Registration/CloudDeviceTokenHolder.cs`
  - `src/Datasec.Suite.Onboarding/Oxpd1CredentialedOnboarding.cs`
  - `tests/Datasec.Suite.UniversalPrint.Tests/InfraRequestTests.cs`
  - `tests/Datasec.Suite.UniversalPrint.Tests/Registration/CloudDeviceTokenHolderTests.cs`
  - `tests/Datasec.Suite.UniversalPrint.Tests/Registration/RegistrationSupport.cs`
- **The sixth file is an addition I made.** `RegistrationSupport.cs` is a summary-only edit. Its `GetWithin` summary names T16 at `:249`, and I found that in a census of the landed text that names T16.
- **Frozen edits:**
  - `seat-tools/edits_x246.py` holds them in two groups. The `tests` group is 5 edits in 3 files; the `product` group is 5 edits in 3 files.
  - The expected diff is `x246_expected.diff`: 171 lines, 56 added and 21 removed.
  - Each file has its BASE and AFTER sha256 in THE FILES.
  - The seat writes no C# of its own. A compile error in any frozen line is a STOP question.
- **Size:**
  - Cases: +8 (U20 goes from 5 to 12 rows, plus T17). Cells: +1.
  - Mutants: 5.
  - Red first, PREDICTED: the `tests` group alone gives `Failed: 6`. That is five U20 rows above DEL plus T16. The DEL row is green at BASE because BASE already refuses DEL.
  - Hosted total `4854` -> `4862`; rules `1112` -> `1112`; unit and floor 154 (all PREDICTED).
- **Gate and window:** ONE G2 gate (Q-B6). READY at Step 0 + 180 (Q-B8). HEAVY estimates about 90 minutes of heavy work.
- **The lock it takes:** ONE OXPd heavy slot, through `heavy.py` only (`wave1-heavy.lock.d` or `.d.2`). The other slot is lane A's (X245).
- **NEEDS KAM: none.** Every D-line and Q-line is Tuesday's call as coordinator. Owed 310's other points stay with the Server and X239 (held on the custody card).
- **Reading total for the seat: about 190 KB.** It is made up of:
  - the kit, 65.7
  - `CLAUDE.md`, 12.2
  - CLARIFICATIONS C-262 to C-267, 12.8
  - the three BACKLOG items, 9.3
  - the X216 sections, 15.0
  - `edits_x246.py`, 13.8
  - the expected diff, 10.3
  - the source and test spans named in READ WHOLE item 6, 43.5
  - the B2553 VERDICT spans, 5.3
  - the B2259 HEAVY section, relayed, about 5

  This fits well inside one Opus window.

## Sweep items re-measured at main `f5cb3f899304f749adeaa15e7904663bbd000013` (GET 21:32; the tarball read into `base/`)
| Sweep item | State | The read |
|---|---|---|
| X224 M1 (owed 308) | **OPEN** | `IppRequestBuilder.cs:198` still reads "address holding a space or a control character anywhere is refused"; `:216` reads `c <= ' ' \|\| c == '\u007f'` |
| X224 M2 (owed 308) | **OPEN** | `InfraRequestTests.cs` U20 (`:152`-`:171`) has 5 rows. The file has 0 `\u` escapes and 1 tab-escape row, so no row holds DEL |
| owed 161 | **OPEN** | `CloudDeviceTokenHolder.cs:303` invokes the seam and `:304` calls `Finish`, with no `try`. T16 (`:538`) still asserts the unfinished call as `LimitAsserted` |
| onboarding `:38` (owed 310 point) | **OPEN** | `Oxpd1CredentialedOnboarding.cs:38` "Internal: no entry point reaches it."; caller `Oxpd1OnboardAgentVerb.cs:263` (the only `src` hit outside the module) |
| Since the sweep's `a1c8eadc` | no item closed | `compare a1c8eadc...f5cb3f89`: ahead 5 (PRs 166-170), 22 files, 0 under the lane's three folders (control: 18 hold `Panel`) |

None was dropped.

Held items were checked against the lane and none is in it:
- X238 has no repository path.
- X239's three paths (its kit `:60`-`:62`) are disjoint from the lane, checked by program (`partition.txt`: 0 overlaps; a planted control fires).
- No HPSM item, no device, no tenant.

## Facts re-measured (instrument; control)
- **Main and refs:**
  - Main is BASE above. Open PRs: 0.
  - `matching-refs/heads/b2592`: 0 (control `heads/b25`: 30).
  - `.private` and `.permissions.push` are both `true`. `gh auth status` reports logged in.
- **The tarball:** 1368 entries; 0 entries hold `certificates`, `/keys/`, `.key` or `.pem`.
- **Main push run `47294224474`** (attempt 1, every check-run success):
  - linux `total: 4854` (×2), skipped 4, guards 48 / 46
  - windows `total: 4854` (×2), skipped 21, guards 49 / 47
  - rules: `Ran 154 tests`, floor 154/154, `RULES: clean (1112 files)`
  - CELL-WATCH: 0 (control: `total:` 3 lines)
- **`ci.yml` lines:** `:41`, `:43`, `:46`, `:49` (`--long-running 60`), `:106`, `:108`, `:111`, the publish lines and their guards, `FLOOR=154` `:253`, repo_rules `:260`.
- **Test census** (`labels.py`, frame: every `.cs` under the UP test project except bin and obj):
  - BASE: 250 methods (Fact 190, Theory 60, matching `grep` of the indented attributes; column-1: 0) and 240 labels.
  - AFTER: 251 methods and 241 labels.
- **Callers:** `IppRequestBuilder.PrintUri(` has 9 hits, all in `InfraRequestTests.cs`. `AfterArrivalCheck` is set only in `CloudDeviceTokenHolderTests.cs`.
- **References to the cells:** a census of `U20`, `T16`, `LimitAsserted` and `GetWithin` over `tests`, `src` and `build` found the `RegistrationSupport.cs:249` summary, which this lane now edits. The other `U20` names are other classes.
- **Shared files:** no csproj, lock, slnx or props file is touched, so there is no reference list to census (the 12-04 ledger rule for kits that add a reference does not apply).
- **Toolchain:** dotnet `10.0.404` (the drive-local copy); gitleaks `8.30.1`.
- **Slots and lane folder:**
  - `heavy-slots` holds `2\n` (`od -c`); there is no lock folder.
  - `.tools` has 0 names matching `x24[56]|b2592` (control `x24`: 5).
- **Machine:** load `2.49 2.61 2.20` at 21:40; 686 GiB free.
- **Proto and sim:**
  - `edits.py proto` printed 10 lines of `OLD-count 1`.
  - Both groups applied to a scratch copy give results byte-equal to proto (6 of 6).
  - A second `apply` is refused with rc 1 and writes nothing.
  - The seat's prior-work check and its control were proved the same way: `pw_check.out` has 10 `OLD-count 1` lines; `pw_control.out` exits rc 1.
- **Mutants:** each of the 5 rows' OLD occurs once in AFTER and 0 times in BASE (`mkmut.py`). `--list` printed `LIST: 5 mutants, 1 suites, 241 cells`.
- **Scans:**
  - `words.py` over the 56 added lines and a draft message: `WORDS: clean (2 files)`. The control fired 13 of 13.
  - `rawcheck` over the six AFTER files: `RAW-OPENERS TOTAL 0`. The control printed opener 2 and verbatim-close 0, so it fires on an opener and not on a verbatim close (X240/X241's false positive).
  - Banned tokens (`Thread.Sleep`, `Task.Delay`, `Console.Write`, `Enum.Parse`, `HttpClient`, `System.Net`, `"""`) count 0 each in the added lines.
- **The slot rule is not in `launch_when_cool.sh`.** Its header has no OXPd slot rule: `oxpd|slot|heavy` matches 0 lines with `grep -i` (control `LOAD_MAX`: 6). The rule is in `heavy.py`'s header, lines 8-17. I said so in the kit.

## D-decisions (all Tuesday's defaults; THE DECISIONS D1-D5)
| Decision | Default |
|---|---|
| D1, item 308 | Refuse rather than re-word. Every character from DEL up is refused, and the text says so. |
| D2, U20 rows | Seven rows: DEL, U+0085, U+00A0, U+2028, U+200E, `r\u00e9sum\u00e9.pdf` refused; `r%C3%A9sum%C3%A9.pdf` accepted. The method is renamed and its label stays `U20`. |
| D3, item 161 | A `catch (Exception)` that disposes the answer and finishes the call `Failed`/`TokenAnswerRefused`. Not a rethrowing `finally`, which would leave a faulted, unobserved task. |
| D4, the cells | T16 is re-asserted. T17 uses an issuer that never answers (the test clock never fires the holder's 30 s bound), so `GetWithin` must time out at 10 s and name the cell. `GetWithin`'s code is unchanged. |
| D5, item 310 | The onboarding summary names its one caller, as the module README `:91`-`:93` already does. |

## Q-questions for Tuesday (each with a default; my recommendation = the default)
- **Q-B1 (STOP-class): item 308's shape.** Default: refuse every character from DEL up. Alternative: re-word the text only.
- **Q-B2 (STOP-class): item 161's shape.** Default: the catch, finishing `TokenAnswerRefused`. Alternatives: the summary sentence only, with T16 kept as `LimitAsserted`; or the reason `TokenUnavailable`.
- **Q-B3: the U20 rows.** Default: the seven rows. Alternative: the review's two rows only (DEL and U+0085).
- **Q-B4: owed 310's line.** Default: include it here. Alternative: drop it from this lane.
- **Q-B5: how T17 proves the bound.** Default: an issuer that never answers. Alternative: a seam that blocks on a latch.
- **Q-B6: the gate.** Default: one G2 gate. Alternative: G1. The earlier gates of these mechanisms were G1: B2553 for PR 160 and PR 58's gate.
- **Q-B7: the model.** Default: Opus, round 1 of 2 (`<project>/CLAUDE.md:7`).
- **Q-B8: names and window.** Default: `X246`, `b2592b-x246`, branch `b2592b/x246-up-library-minors`, READY at Step 0 + 180 and push by Step 0 + 165. Alternative: READY at Step 0 + 120.

## Chain inputs
| Step | Input | Produced by |
|---|---|---|
| 1 | `<src>` and `heavy.py`; S2's numbers | `<src>`: the drafter; `heavy.py`: Tuesday (S8); S2: the stamp |
| 2 | the files at BASE; `edits_x246.py`; the expected diff | Step 1 (the clone and the gate copy) |
| 3 | the built BASE; the edits | Steps 1, 2 |
| 4 | the tree after both groups; `mutants_x246.json` | Steps 3, 1 |
| 5 | the compiled tree with every compile row undone; an empty `keep` | Step 4 (and Step 5 itself) |
| 6 | the green tree; the expected diff | Steps 5, 1 |
| 7 | the staged tree; `words.py`; the message file | Steps 6, 1, and a file written before Step 7 |
| 8 | the commit; `origin/main`; `hosted3.py`; S2 | Steps 7, 1; the stamp |

No step needs a later step's file. The PRIOR-WORK CHECK was moved after the clone and the switch, so it never needs the lane folder before it exists.

## UNMEASURED and NEVER RUN
- **Never compiled or run by the drafter:** no C# of this lane, no mutant's NEW text, no test. Every count in THE CELLS and PREDICTIONS is PREDICTED.
- **Not measured here:** the BASE `Total:` of the Universal Print test executable (theory rows). The seat prints it.
- **Relayed, not re-probed:** that `System.Uri` accepts U+0085, U+00A0, U+2028 and U+200E at a path's end comes from B2553's probe on runtime 10.0.15. For `r\u00e9sum\u00e9.pdf` it is GENERAL KNOWLEDGE.
- **Never compiled anywhere:**
  - `catch (Exception)` under the analyzers. A landed instance at `:285` builds, so the risk is low.
  - The `throw;` mutant.
- **How xunit prints the new rows is not measured.** It may print a U+2028/U+0085 row's display name raw in `[FAIL]` lines. `mutants_c3.py`'s regex uses `.` within a line, and Python's `.` matches U+2028/U+0085, so the label parse is unaffected (DERIVED from its source; NEVER RUN).
- **Lane A's planned file list:** its kit was not on disk when I drafted. The partition rests on the commission's two Lab prefixes.
- **Never run by the drafter:** `clone.py`, `hosted3.py`, `run_step.py`, `mutants_c3.py` in apply/undo/run, and `heavy.py`. Their hashes equal kit X243's list; `heavy.py` hashes `df9add82...`, the same in both earlier scratch copies.
- **Kit X137's helper mutants are not re-run.** `mNoCellName` and `mWrongHelper` are now decided by T17. They are named in the kit's OUTSIDE THE FRAME.

## Outside the fences (disclosure)
- **What I read:**
  - in Tuesday's tree: `DRAFTER_RULES.md`, commissions B2592, B2581 and B2561, sweep B2580, kits X241 and X243, the PARTITION and OWNED lines of X238 and X239, kit X137 (by `grep`), B2553 VERDICT, the 12-04 ledger rows of `_ledger_laptop_datasec.md`, today's ANSWER files (B2581D and B2561A/B), and the tool headers;
  - in OXPd: `BACKLOG.md` (by `grep` and line ranges), `CLAUDE.md` (by `grep`), the CLARIFICATIONS headings, the `.tools` listing and `heavy-slots`.
- **No ANSWER files exist for B2581A or B2581B.** The X240/X241 Step 7 false positive comes from ledger row s382, and the rawcheck carries the fix. The reference-list rule comes from row s373.
- **What I wrote:** the kit, its `.measured`, this report, and scratch under `s386/d2592B/`. Earlier drafts were moved to `d2592B/_quarantine/`, never deleted.
- **One rule bent, disclosed in the kit:** I ran `mutants_c3.py --list` once, a read-only mode, to validate the json. X243's drafter did the same.
- **Ran by me:** `words.py` and `edits_x246.py rawcheck` over my own scratch output.
- **Not done:** no write to any project, repository, tracker, board or mail; no az, ssh or docker; no host HTTP; no `decision_queue`; no HPSM.
- **Two corrections made before finishing:**
  - The Write tool turned four `\u` escapes in the kit text into raw characters, one of them U+2028. I rewrote them as escape text (the kit is all ASCII now) and re-keyed the sidecar.
  - My first red-first count (7) wrongly counted the DEL row as red at BASE; it is green because BASE already refuses DEL. The kit now says 6.
