STARTABLE: YES

# B2412 lane B DRAFTER REPORT: kit X174 (OXPd_2, the card path's follow-up of gate B2399, F2 and F3 (b) (c))

Written 2026-12-02 by the read-only drafter (Opus) for Tuesday s357; `date` before the kit printed 04:23:44 AEDT, before this report 04:28:13 AEDT.
- Kit: `2026-12-02_B2412B_SEAT-X174_oxpd2-card-path-followup-b2399.md` (290 lines).
- Sidecar `.measured`: `stamp_check.py <kit>` exits 0 with `99 claims, 99 measured, 0 not measured`.
- Seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412B/seat-tools/`. Scratch is the folder above it.

## BLUF
- **The lane is test-only.** It replaces two landed test files whole: `CardDecodeTests.cs` and `FakeCardReader.cs`, both under `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Accessories/`.
  - No `src/` byte, README, csproj or lock changes.
  - No path falls in lane A's, lane C's or pull request 117's folders. The partition program printed `overlaps total: 0` over the 972-blob tree of `ccaa11e2`, and its planted controls fired.
- **F2: CD13 (`[Theory]`), the gate's HOW shape.** It runs through `CardRig`:
  - the first half at ordinal 1;
  - then an `OwnedAccessoryEvent` callback `ContextRevoked` with the issued credential;
  - then the rest at ordinal 2;
  - and asserts the sink is empty and `Readers` is 0.
  
  The control row `ContextResent` must give the card. Mutant `mHandlerNoObserve` deletes handler `:46`.
- **F3 (b): CD14.** A server context id that differs in letter case only is a second context. Mutant `mContextIgnoreCase` changes decoder `:81`.
- **F3 (c): CD15.** One event finishes two reads through the library's hold-and-drain:
  - tap A half at ordinal 1;
  - tap B whole at ordinal 3;
  - tap A rest at ordinal 2.
  
  The sink must take A, then B. Mutants `mHandlerFirstOnly` (`reads.Take(1)`) and `mHandlerReversed` (`reads.Reverse()`) each change handler `:37`.
- **Size and predictions:** 5 new cases and 4 mutants. Predicted: Agents.Tests `Total: 182` (177 + 5); hosted total S2 + 5.
- **Main moved during drafting.** It went from `a8a07d6a` to `ccaa11e2`, pull request 117, Server paths only. The four lane blobs are equal at both.

## FACTS RE-MEASURED (instrument and control)
- **The origin:**
  - `commits/main` = `ccaa11e2…` (04:20:08), whose parent is `a8a07d6a`.
  - Open pull requests: 0. `matching-refs/heads/b2412`: 0.
  - `compare/a8a07d6a...ccaa11e2`: 9 files, all Server.
  - `compare/c1c65984...ccaa11e2`: 24 files, 0 under Agents (control: 10 under Server).
- **Blobs.** Tree blob ids equal `git hash-object` of the tarball files:
  - CardDecodeTests `39fb7a62`
  - FakeCardReader `b8f4fcb8`
  - handler `71a2b7b5`
  - decoder `6e2db99f`
- **Pointers** (by `grep -n -F` / `sed -n` on the tarball):
  - handler `:46` (Observe) and `:37` (foreach);
  - decoder `:81` (Ordinal) and `:133` (Remove);
  - `CardReadAssembler.cs:446` (Drain);
  - `KeyboardRoutine.cs:64-68` (one read per event);
  - endpoint `:266` (`ReadOwnedAccessory(device, …)`);
  - `FakeCardReader.cs:88-89` (the owned event is always reader 2049:4660, which does not decode). This is why D2 adds `vendor` and `product`.
- **Callers of `OwnedEvent`.** All 10 are in `AccessoriesCallbackTests.cs`. A regex count found 0 calls with a third positional argument (control 1), so the new optional parameters change no landed caller.
- **Census** (indented pattern; column-1 count 0):
  - BASE: Fact 24, Theory 25, InlineData 153, giving 177 cases. That equals the `Total: 177` in seat X166's STATUS, which serves as the control.
  - Head: 25, 27, 157, giving 182 cases.
- **Lane tool on the rig:** dry-run, apply, `CHECK x174: PASS (2 files)`, and diff stat `2 files changed, 107 insertions(+), 5 deletions(-)`. Controls fired: FAIL 2 before the apply, REFUSED 3 on a second apply, and FAIL 2 for BASE..BASE.
- **Mutants on the rig:** `--list` printed `LIST: 4 mutants, 1 suites, 15 cells`. Each row was applied (OLD found once) and undone `equal True`. A repeated apply was refused. `src` diff lines after the undos: 0.
- **Words:** `words.py` printed `WORDS: clean (3 files)` (control 13 of 13). B-number and seat-id scans, underscore-aware: 0 and 0 (control 2). Over the 95 added lines, `Task.Delay`, `Thread.Sleep`, `catch` and `http` each count 0 (control 1).
- **The machine:** dotnet `10.0.404`; load1 4.42 at 04:21; `heavy-slots` `2\n`; 747 GiB free.

## D-DECISIONS (Tuesday's defaults, D1 to D5 in the kit)
- **D1:** CD13 has a `ContextResent` control row.
- **D2:** `FakeCardReader.OwnedEvent` gains optional `vendor` and `product`.
- **D3:** two reads come from one event by hold-and-drain, never by two cards in one event (the keyboard routine stops at Enter).
- **D4:** no README line.
- **D5:** the files are frozen and applied by `x174_lane.py`. That is X172's tool with the same four diff hunks changed.

## F1: DOES EVEN THE SCOPE SENTENCE BELONG TO THE HOST SLICE? (the commission's question)
**Yes, I recommend it does.** The project already records F1 as owed item 258, "a requirement on the host slice" (records pass B2401 STATUS line 340, read by grep). The host slice chooses one decoder per device or per host, and that choice changes the sentence. Writing it now would:
- add a `src/` byte to a test-only G2 lane;
- need a third MANIFEST row;
- likely be rewritten soon after.

If Tuesday wants it now (Q4 alternative), the kit must be re-cut with a README row.

## LANE C RIDING HERE
This kit does not carry lane C. Lane C's folders (`Mailflow`) are disjoint from this lane's, and riding would add a second commit and a third MANIFEST row to a G2 test lane. Tuesday decides at the stamp.

## Q-QUESTIONS FOR TUESDAY (each with a default)
- **Q1:** Opus seat; one G2 gate on Opus 5.5 (sign-in surface); round 1 of 2.
- **Q2:** the `FakeCardReader` change (default), or a second builder inside the test file.
- **Q3:** the CD13 control row `ContextResent` (default).
- **Q4:** no README line (default).
- **Q5:** both live red classes by signature (247, 204). A 204-class red is NEWS: record it and go on. Any Agents.Tests red, or any other red, is a STOP. Every hosted red is a STOP.
- **Q6:** names `X174`, `b2412b-x174`, `b2412b/x174-card-path-followup`. READY at Step 0 + 180, push by Step 0 + 150. X173 and X175 are allowed beside.

## UNMEASURED / NOT RUN
- **NOT COMPILED, and no test was run** (no lock).
  - The kit carries Step 3a COMPILE ONCE: the frozen files, then each mutant's NEW text one at a time, in `<lane>/keep-compile`. It is a separate folder because `mutants_c3.py` refuses an apply when `keep/pre-<name>` exists, which I measured on the rig. A compile error is a STOP question.
  - Constructs not seen compiled in this file: `Assert.Collection` with two block lambdas, and `reads.Reverse()` on `IReadOnlyList` in the mutant text. The mutant runs as `Enumerable.Reverse`; I have not compiled it.
- **That CD15's last event yields two reads in one `Accept` call is DERIVED from reading** `Accept`/`Deliver`/`Drain` and CD02 `reversed`. It was not run.
- **The hosted numbers of `ccaa11e2` were running at drafting.** S2 must name them. a8a07d6a's re-run read 3932 / rules 970 / guards 40 and 41 / unit 121 (attempt 2).
- `hosted3.py`, `clone.py` and `run_step.py` were not run by me; they are byte-equal to kit X172's.

## CHAIN INPUTS
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1 to S8 | Tuesday |
| 1 | `<src>`: five programs, `x174_lane.py`, `files/x174`, `mutants_x174.json`, `message.txt`; `heavy.py` (S8); the origin; S2's blobs and numbers | drafter scratch; Tuesday; GitHub |
| 2 | files at BASE; B2399 VERDICT | Step 1 clone; briefs |
| 3 | the restored clone; `x174_lane.py`; `mutants_c3.py` with rows; empty `<lane>/keep-compile` | Step 1 |
| 4 | green tree; rows; empty `<lane>/keep` | Steps 3, 1 |
| 5 | green tree, every mutant undone | Step 4 |
| 6 | staged tree; `words.py`; message | Steps 5, 1 |
| 7 | commit; `origin/main`; `hosted3.py` | Steps 6, 1 |

## WHAT TUESDAY DECIDES AT THE STAMP
- **S8:** place `<src>/heavy.py` (runner v3 `df9add82…`) and fill S8. I did not copy it. The source copy `fleet/state/s356/d2404/seat-tools/heavy.py` hashes to `df9add82…`.
- **S2:** re-read main.
  - If it moved off `ccaa11e2`, re-check the four blobs (a changed owned blob means a re-cut).
  - Name `ccaa11e2`'s hosted numbers from your run in `fleet/state/s357/main_ccaa11e2/`.
- **S3:** X173 and X175 are allowed beside this seat. There were 0 OXPd panes at drafting.
- **S4:** answer Q1 to Q6, including Q4 (README) and whether C rides here (my default: no).
- Spot-measure at least five sidecar lines, and re-run `stamp_check.py`.

## OUTSIDE-THE-FENCES DISCLOSURE (read these first)
1. **Source_Documents was searched and listed.**
   - To find the backlog item number, I ran `grep -rl -i 'revoke path'` over `<project>/1_Project_Definition`. That search went through `Source_Documents/` recursively, possibly including a key folder of the supplied SDK. It printed only two `Briefs/` paths.
   - Later, by mistake, I ran a top-level `ls` of `<project>/1_Project_Definition/Source_Documents`. It printed two folder names.
   - No file content from either was printed or kept, and nothing was hashed. **This breaks the fence "never read `Source_Documents/`", and the DRAFTER_RULES line on key folders.** Tuesday may want this recorded.
2. **A scratch rig.** I made one scratch git repo (`d2412B/rig`) with a repo-local identity (`drafter rig`, `rig@invalid.example`). It has no remote.
3. **Reads in the project, all read-only:**
   - `.tools/` listing;
   - `.tools/b2390-x166/gate/mutants_x166.json`, and a `shasum` of its `mutants_c3.py`;
   - seat X166's and records seat R373's STATUS (grep);
   - `CLAUDE.md` line 7 and the squash line;
   - `Registers/` listing.
4. **Other reads:**
   - `dotnet --version` was run once. No build, test or lock.
   - `tmux list-panes` was read for pane names only.
   - The tarball of `a8a07d6a`, both trees, and compares and file lists of PRs 111, 112, 113 and 117 were read by `gh api -X GET` under the project `GH_CONFIG_DIR`.
5. **Nothing else.** Nothing was written to the OXPd project. I read nothing from `3_Access_Keys/` and nothing from `4_Credentials/` beyond `GH_CONFIG_DIR`. I sent no mail, published nothing, and wrote no other lane's files.
