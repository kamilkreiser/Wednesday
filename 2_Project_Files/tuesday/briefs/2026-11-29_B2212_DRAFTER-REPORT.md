STARTABLE: YES, after the stamp (S4 answers Q1 in words; S2 re-reads main and the two owned files' sha256) and after seat X111 (section 8, `heavy-slots` = 2) is launched first as the commission orders. `stamp_check.py` exits 0 with 167 of 167 claims measured. The kit does NOT need any other lane to land: its base is today's `main` `e078e6f6`, and the two files it changes have not moved since pull request 66.

# B2212 (seat X106, lane L1 slice 1, fix pass 2 of 2) drafter report

Read-only drafter (Opus) for Tuesday s338. Commission: `tuesday/briefs/2026-11-29_B2211-B2219_OXPD-WAVE3-KITS_COMMISSION.md`, section 2. First `date`: Sun 29 Nov 2026 09:22:29 AEDT. The kit was written from about 09:33, and the sidecar was last written 09:41 (its first line holds the clock `date` printed in the writing process).

Outputs:
- the kit `2026-11-29_B2212_SEAT-X106_oxpd2-l1-agent-auth-r2.md` (239 lines, 9 stamp slots unfilled)
- its `.measured` (167 claim lines plus a clock line)
- this report

Scratch: `fleet/state/s338/d2212/` (below `<d>`). Seat tools: `<d>/seat-tools/` (ten files).

## BLUF
1. **The fix (gate B2207 F1):** the endpoint changes in ONE line. The handler's `catch` filter becomes the gate's own shape, `catch (Exception ex) when (ex is not OperationCanceledException || !cancellationToken.IsCancellationRequested)`, at BASE `Oxpd1AuthenticationAgent.cs:385`. A cancellation the handler throws while the request's own token is not cancelled is now a `Receiver` 500 with the fixed text. Only a cancellation of an aborted request passes to the host. The `AnswerAsync` summary's two lines about cancellation become three. Four lines are added and three removed. Nothing else in the file changes: check 10 of `checks_l1b.py` proves it, and its controls fire.
2. **The cells (gate B2207 F4 and F1):** seven new rows in the landed cells, and no new cell method:
   - G05: `body-text` and `must-understand-1`
   - G06: `value-child` (the context id split by a child element, so that its joined text is a valid nonce) and `server-astral`
   - G07: `handler-timeout` and `request-aborted`
   - G08: `message-astral` (R16's second half)

   The landed G07 row `handler-canceled` **flips its expectation on purpose** (it pinned the very behaviour F1 grades), and G07 is renamed. There is a new helper `SendOn` (the landed `Send` is unchanged, proven by check 10) and a new recorder property `Abort`. The agent executable goes from 44 to 51 cases, PREDICTED.
3. **The edits and the mutant rows are frozen in programs** (decision D4, question Q8):
   - `edits_l1b.py` refuses unless both files hash to the bytes PR 66 landed (18c5887f... is the same file gate B2207's mutants ran over; the test file is 9288e91f...). It writes both files through temp + `os.replace` and checks the after-hashes. Run over a copy of BASE: `EDITS: 2 files written, after sha256 equal True`. A second run over its own output prints `EDITS REFUSED ...` with rc 1 (the control).
   - `mutants_l1b.json` holds 16 rows: the nine of round 1 re-run, the gate's four survivors (its texts), and `mCancelPasses`, `mAbortCaught` and `mSurrogateAllowed`. `--list` prints `LIST: 16 mutants, 1 suites, 9 cells`. Apply and undo of all sixteen over the edited copy: 16 of 16 `undone ... equal True`.
4. **The runner:** the counting runner B2172 (`89223aca...`, Stamp S8), as the commission's HEAVY RUNNER DECISION requires. At drafting `heavy-slots` was absent and no slot was held. Seat X103, which is live on the canonical runner, counts as slot 1.
5. **Round count:** the gate after this commit is round 2 of 2 (round 1: gate B2207 GO WITH FINDINGS, Blocker 0, Major 0, Minor 1, Info 4). A NO GO after it is Tuesday's call.

## Facts re-measured (instrument named)
- **Origin** (`gh api -X GET` under the project `GH_CONFIG_DIR`; 09:23:04, 09:25:31 and 09:38:04 AEDT; `<d>/runs/facts.out`):
  - `main` is `e078e6f60b6bc8061ee7088bd437cbb3d461145d`, tree `8cd196ac...` (PR 69). Open PRs 0.
  - `matching-refs/heads/b22` 0 rows, `b2212` 0 rows. `.private` true, `.permissions.push` true.
  - `commits?path=` over each Agents folder lists exactly `249560b9` (PR 66) and `0ee3b091` (PR 60).
  - Closed PRs 58 to 69 with their squash shas.
- **Tree:** the tarball of `e078e6f6` is 807 files. The simulated BASE `<d>/sim` has tree `8cd196acfd8315451d55aad48dca9c92df547c33`, equal to main's. The landed code file's sha256 is `18c5887f...`, the same value gate B2207's `evidence-mutants.txt` prints for every mutant, so the gate ran over the landed bytes.
- **Landed code anchors** (`grep -n` and `awk` at BASE, `<d>/runs/facts2.out`, `misc.out`):
  - the filter at :385; the summary at :274 to :276; the read loop at :289 to :298, outside the `try`
  - `IsCarriedText` :90-91; the body text test :313; `mustUnderstand` :336; the server rule :459; `Understood` :508; `Leaf` :515
  - `MaxCharactersFromEntities = 0` at :406; the words "no entity expansion" at :395
  - G05 :219, G06 :271, G07 :306, G08 :338, `Send` :414, `Recorder` :477
- **Counts** (checks_l1b check 6): BASE has `[Fact` 3, `[Theory` 7, `[InlineData` 41 (column 1: 0). The edits make it 3, 7, 48.
- **Release guards:** 28 and 29 at `e078e6f6` (from Tuesday's `maine078/hosted.out`, read by the drafter). The Server `.csproj` holds 0 `Oxpd1.Agents` lines (control: `Datasec.Suite.Core` 1), so the guard counts do not move.
- **Machine:** at 09:25:45, load 3.74 and `heavy-slots` absent. At 09:38:04, load 32.63, with panes `tuesday`, `Datasec/OXPd2-X103`, `Datasec/OXPd2-X111` and `Datasec/OXPd2-X112` live. 828 GiB free.
- **Toolchain:** `.tools/dotnet/dotnet --version` printed 10.0.404 (a version print; see the disclosure below), and gitleaks printed 8.30.1.

## What the drafter ran (all in scratch; no build, no test, no lock)
- `gh api -X GET` (origin and tarball).
- A scratch git repository `<d>/sim` (init, add, commit, all inside `<d>`).
- `edits_l1b.py`, twice (over `<d>/sim3`).
- `checks_l1b.py` over the BASE index through a second index file: `CHECKS: 7 of 10 PASS`, with checks 1, 6 and 7 failing as they must and all ten controls FIRED. Over the edits staged: `CHECKS: 10 of 10 PASS`.
- `mutants_c3.py --list` (rc 0) and a bad-row control (`LIST REFUSED: rows mBad`, rc 1).
- `apply` and `undo` of each of the 16 rows.
- `words.py --control` (`13 of 13`) and `words.py` over the added lines and the message (`WORDS: clean (2 files)`).
- `B2[0-9]{3}` and `x106` counts over the same two files: 0 and 0.
- `gitleaks dir`: the planted control gave rc 1 and was moved to `<d>/_quarantine/gl-ctl`. Six files under neutral names gave rc 0, `no leaks found`.
- The project's own `build/repo_rules.py` over `<d>/sim` with the edits (no supplied-source folder): `RULES: clean (807 files)`.
- `stamp_check.py --init`, then `<d>/scripts/fill.py`, then `stamp_check.py`: rc 0, 167 of 167. That is a `grep -c -F` of each literal over the drafter's runs first, then its tools, the gate's files and the commission. 51 lines cite kit B2197 as the source of a command form, and 24 are written by hand in `<d>/scripts/manual.txt`. The kit's sha256 at 09:42:09 is `cff02527...`.

**NEVER RUN:** any compiler over the edits (the seven rows and `SendOn` were compiled by nobody). The kit makes a compile error or an analyzer warning in a line the program wrote a `STOPPED: NEEDS TUESDAY`. Also never run: `mutants_c3.py run`, the pin and green runs, the publish and release guard, the neutral scan, and `hosted3.py` on a head of this lane. Of the mutant texts, five (`mAbortCaught`, `mBodyTextLost`, `mMuOneOnly`, `mLeafChildAllowed`, `mServerCarriedLost`) were built by gate B2207. `mCancelPasses`'s new text is the landed line. `mSurrogateAllowed` (`!char.IsControl(c)`) was built by nobody.

## CHAIN INPUTS (DRAFTER_RULES "MEASURED LITERALS" item 4)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; Stamp S2, S3, S4 (Q1 in words), S8 | Tuesday's stamp |
| 1 | `<src>` 10 files; `<repo>`'s local values; origin; BASE's push run | `<d>/seat-tools/` (exists); `<repo>`; GitHub (`e078e6f6` run exists: `maine078/hosted.out`) |
| 2 | the two owned files at BASE (18c5887f..., 9288e91f...); `edits_l1b.py` | Step 1's clone; Step 1's copy |
| 3 | the edited tree, restored and built | Step 2; Step 1 |
| 4 | the pinned tree; `mutants_c3.py`; `mutants_l1b.json` (frozen) | Step 3; Step 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `checks_l1b.py`, `words.py`, `commit-message.txt` | Step 5; Step 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7(a); the fetch; Step 1 |

## D-decisions (each Tuesday's default as coordinator)
- **D1:** the fix goes in the endpoint, using the gate's one-line shape (Q1, STOP-CLASS).
- **D2:** `handler-canceled` flips; `handler-timeout` and `request-aborted` are added; G07 is renamed. The request token is a linked source given to the new `SendOn`.
- **D3:** the four F4 shapes are pinned as rows of the landed cells, together with R16's message half.
- **D4:** the edits and the rows are frozen in programs.
- **D5:** no new cell method.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS): where the F1 fix goes.**
  - Default **a**: in the endpoint, with the filter above; the landed `handler-canceled` row flips.
  - Alternative **b**: no product change; the owed line stays with lane L3b; 14 mutants and 4 new cases (the kit and `edits_l1b.py` would be re-drafted).
- **Q2: the G07 rows.**
  - Default: flip one row, add two, rename the method.
  - Alternative: keep the name.
- **Q3: gate B2207 F2 in THIS file** (`MaxCharactersFromEntities = 0` at :406, and "no entity expansion" at :395).
  - Default: **NOT in this pass**, as the commission says ("Nothing else in the project changes").
  - Alternative: the same one-line change seat X105 makes to `Oxpd1Soap.cs:104`, so the two copies of the reader match. That is two more changed lines; no cell can pin it.
  - Note: after X105 lands, the two copies differ by that line until a later pass. Tuesday may want the alternative so that both land in the same wave.
- **Q4: R16's two halves.**
  - Default: both (`server-astral` and `message-astral`).
  - Alternative: the server half only.
- **Q5: the gate and the timing.**
  - Default: one G1 gate, round 2 of 2; READY at Step 0 + 210, push by Step 0 + 180; Opus; pane `Datasec/OXPd2-X106`.
  - Alternative: G2 (`model-routing.md:109`, a follow-up whose mechanism a prior gate measured).
- **Q6: names.**
  - Default: `.tools/b2212-x106`, `b2212/x106-l1-agent-auth-r2`, `2026-11-29_B2212_X106_*`.
- **Q7: the runner.**
  - Default: the counting runner, `89223aca` (the commission's decision).
- **Q8: the frozen programs.**
  - Default: the seat runs them.
  - Alternative: the seat edits by hand to the kit's text.

## For Tuesday (outside the seat)
- **Owed lines change for the records pass (seat R347):** gate B2207's owed line to L3b, "catch an `OperationCanceledException` ... when the request was NOT aborted", is discharged when this lands.
- **A new named limit, R7, still owed to L3b:** an exception thrown by the request's BODY STREAM during the read loop (:289 to :298, outside the `try`) passes to the host whatever its type, as at BASE. The gate did not grade it. It is DERIVED from the source, not probed.
- **Partition:** X106 is disjoint from X103 (live), X105, X107, X108, X109, X110, R347, X111 and X112. It is never beside AZ-1X or L8 (plan r2 line 87, measured by `awk NR==87`). None of those is live (the commission says so; the drafter saw no such pane).

## UNMEASURED
- Whether the seven rows and `SendOn` compile cleanly under `TreatWarningsAsErrors`, including the xUnit analyzers (no compiler was run).
- Whether `mSurrogateAllowed`'s new text builds.
- The wall time of 16 mutant builds on two shared slots. The HEAVY budget of about 120 minutes of waits is an estimate.
- How a device frames any call (unchanged from slice 1).

## Outside-the-fences disclosure
- I ran `'<project>/.tools/dotnet/dotnet' --version` twice, as a toolchain version print. It is a dotnet invocation, but not a build, restore or test job, and it took no lock. If Tuesday counts that as a "dotnet job", it broke the letter of the fence; nothing else ran under dotnet.
- I ran the project's `build/repo_rules.py` (a Python file from the downloaded tarball) with `python3 -I` over my scratch copy only. Its supplied-source folder was absent, so the hash half did not run and no key folder was walked.
- `git init`, `add` and `commit` ran only inside `<d>/sim`, a scratch repository. No write went to any project repository, `.tools`, the lock folders, GitHub, Jira, Azure, cards or mail.
- No card was read. No `decision_queue.sh` call was made. No `Source_Documents/`, `4_Credentials/` (other than the GH_CONFIG_DIR) or NAS read happened.
- The tarball extract excluded `*/certificates/*` paths; the count stayed at 807, equal to the repository rules count.
