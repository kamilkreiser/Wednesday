STARTABLE: YES once Tuesday stamps S1 to S8. S2 must name BASE: `3e53a9da` or a later main that does not touch the lane's paths, with that main's hosted numbers and guard counts. S4 must answer Q1, Q2 and Q3 in words. **Q1's default changed from X110's**, so S4's Q1 answer has to be new: "a" now means admin for all four calls through the admin sender. S8 is runner v3, `df9add82...`.

# B2235 DRAFTER REPORT: seat X119, lane L6 r2, the OXPd 1.x scan job calls (a narrow re-draft of kit X110)

Commission: `tuesday/briefs/2026-11-29_B2235_OXPD-X110-L6-REDRAFT_COMMISSION.md`. Drafter: read-only, Opus, for Tuesday s340. First `date`: Sun 29 Nov 2026 15:11:56 AEDT. Last write clock: 15:34:05 AEDT. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2235/`.

Outputs:
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2235_SEAT-X119_oxpd2-l6-scan-job-calls-r2.md`: 121767 bytes, 321 lines, sha256 `4cce9391...` at 15:34. It has 9 unfilled `____` slots (S1 to S8 and the last line).
- Sidecar `...r2.md.measured`: 255 claims, 255 measured, `stamp_check.py <kit>` rc 0 (`<d>/gen/stampcheck.out`). It was written by `<d>/fill_sidecar.py` over a fixed corpus, plus 20 hand entries (`<d>/manual.json`).
- Seat tools `<d>/seat-tools/` (8 files):
  - Byte-equal to X110's (`cmp`, 5 of 5): `clone.py`, `hosted3.py`, `mutants_c3.py`, `run_step.py`, `words.py`.
  - `heavy.py` is byte-equal to runner v3 `fleet/state/s339/d2232/runner-v3/heavy.py` (`cmp`), sha256 `df9add82...`.
  - `checks_l6.py` is CHANGED, now `9b56b05d...`. Checks 5, 6 and 7 are revised and checks 11 and 12 are new.
  - `commit-message.txt` is CHANGED, now `467b1351...` (324 bytes, 3 lines, subject 266 characters).
- Prototype (never compiled; a reading aid the kit names): `<d>/proto/src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Scan.cs` (658 lines) and `<d>/proto/tests/Datasec.Suite.Adapters.Oxpd1.Tests/ScanTests.cs` (663 lines).
- Prototype mutant rows: `<d>/mut/mutants_l6.json`, sha256 `a0b604c0...`. The seat writes its own rows file.

## BLUF
1. **Most of X110 is kept.** Kept unchanged: the lane, the four-call closed list, the slice, the destination and its secret, the option and argument checks, the body, cells S01, S02, S04 to S06, S08 and S09, and nine of the ten mutants. The kit's section "WHAT CHANGED FROM KIT X110" lists 13 rows (W1 to W13), each with what forced it.
2. **The material change is the sender (W2, Q1, a STOP-CLASS question).** The gate hand-off's first line says to pick the sender and credential explicitly, admin for a write, never the context sender. X110 used `SendGuestAsync`. Re-read at `3e53a9da`, that sender reads the ADMIN PASSWORD SETTING (`Oxpd1Client.cs:151`) and sends it under the user `guest`. That is the B2210 F2 shape which L1x round 2 removed for the context calls.
   - The default is now **admin for all four calls through `SendAdminReadAsync`** (`:129`).
   - The admin sender can end in `NoCredential`, so S07 gains a `no-setting` row and S03 asserts the user word `admin`.
   - Mutant `mAdminUser` becomes `mGuestSender`.
   - Alternatives in Q1: (b) the reads go through `SendGuestAsync`; (c) a new guest sender in `Oxpd1Client.cs`, which widens the lane.
3. **The other hand-off lines are met by new code, cells and mutants:**
   - End shapes `Finish` / `UndoOf` / `ReturnedJobId` / `WithoutIds`: new cell S13 (the N13 form, a value the mask changed) and mutant `mMaskedAnswered`.
   - Cancellation form: `ThrowIfCancellationRequested`, then the new `Oxpd1ScanCanceledException` (no undo). New cell S11 (the N14 form) and mutants `mPreCancelSends` and `mCancelPlain`.
   - Fault-code rule: ids become `[removed:id]` and the secret becomes `[removed:password]`, ignoring case. New cell S12 (the N15 form) and mutant `mFaultIdKept`.
   - Reader: new check 11, in the form of `checks_l1x2.py` check 10.
   - Guest constant and mask list: the GUEST PASSWORD TEST now covers all four mask texts.
   - Every hand-off line has its landed `file:line`, printed by program, and its kit line in the kit's table "THE HAND-OFF OF GATE B2230".
4. **Gate B2230's owed items stay out of this lane by its paths.**
   - F1 (the cut before the replace) is in `Oxpd1Client.cs:337`, a landed file. This lane inherits it as named limit R13. Q13 asks about widening; the default is no.
   - F5 is in `Oxpd1AuthenticationAgent.cs:407` (the Agents project, lane L1). Q14 defaults to it staying out.
5. **Totals at `3e53a9da`:**
   - OXPd 1.x executable: 185 + 79 = 264.
   - Whole solution: 2973 + 79 = 3052.
   - Rules: 834 files, MEASURED on the simulated tree.
   - Guards: 28 / 29, or 30 / 31 only after pull request 77.
   - Counts: 13 cells (4 Facts, 9 Theories, 75 rows) and 14 mutants.
   - Windows widened to READY at Step 0 + 330 and push by Step 0 + 300 (Q9).

## Facts re-measured (instrument, control)
- **Origin** (`gh api -X GET`, 15:12 and 15:31):
  - main `3e53a9da150e254cf6e326c6f082f2737ddbfc64`, tree `1eafbb7d...`, one parent, pull request 76.
  - Open pull requests 0; `matching-refs/heads/b2235` 0 and `b2216` 0; private true, push true.
  - Pull request 75 is `1707f14ff5c36439dbd8ac596a29cb2719134369`, tree `d42775db...` (the tree gate B2230 measured).
  - `compare e078e6f6...3e53a9da`: ahead 7.
- **Which pull requests changed the module** (pull requests 66 to 76):
  - 66 to 68 landed before `e078e6f6`; 69 is `e078e6f6` itself.
  - Of 70 to 76, ONLY 75 changed the module and its tests. It touched `Oxpd1Client.cs`, `Oxpd1Context.cs`, `Oxpd1Soap.cs` and `ContextTests.cs`.
  - Two instruments agree: `diff -rq` of the `e078e6f6` and `3e53a9da` tarballs, and `commits?path=` for the module, tests and contracts.
  - `contracts/oxpd1`, Logging, `.github`, `build`, the props and the slnx show no difference.
- **The tree:** tarball by sha, indexed in `<d>/sim`. `write-tree` gives `1eafbb7d...`, equal to main's tree; 832 files.
- **Main's push run:** `hosted3.py --total 2973 --rules 832 --guard 28/29` gives PASS rc 0. Two controls fire: `--total 2974` gives FAIL 4 rc 1, and `--guard 30/31` gives FAIL 2 rc 1 (`<d>/gen/hosted-*.out`).
- **OXPd 1.x test counts at BASE:** 54 indented `[Fact`, 22 `[Theory`, 131 `[InlineData`, column-1 0, `MemberData` 0, so 185 cases. That equals gate B2230's pin `Total: 185`.
  - The prefixes are A B C K N T V W, so `S` is free (0 S cells).
  - On the simulated tree: 58, 31 and 206, so 264 cases (`<d>/gen/cells.out`).
- **Anchors:** 107 landed needles over 3e53a9da and 29 prototype needles, each printed by program with its line and count (`<d>/gen/anchors.out`). Every line number in the hand-off matches the drafter's reading at `3e53a9da`.
- **X113's branch** `b2225/x113-l3b-agent-route` (`fe70baec`): `compare` lists 10 files, all under the Server folders. It touches none of this lane's paths.
- **Machine at 15:16 and 15:31:**
  - dotnet 10.0.404, gitleaks 8.30.1, 823 GiB free.
  - Load averages `5.85 8.98 9.94`, then `10.28 10.64 10.40`.
  - `heavy-slots` 2, no lock folders.
  - Panes: `tuesday`, `Datasec/OXPd2-X117` and four unnamed.
  - `.tools/b2235-x119` is absent; X119 and X110 appear in 0 Briefs names (control: X105 appears in 2).
- **Project sources:** sha256 of `CLAUDE.md`, `BACKLOG.md` and `CLARIFICATIONS.md` equal X110's. C-92 is still the last heading.

## Checks run on my prototype (each STOP-severity check: PASS with its control FIRED)
- **`checks_l6.py` (12 checks):**
  - Over BASE's own index: `CHECKS: 4 of 12 PASS`, every control FIRED.
  - Over the simulated staged tree: `CHECKS: 12 of 12 PASS`, every control FIRED.
  - Over a planted bad staged file (the guest sender, a `MaxCharactersFromEntities` reader setting, the token check removed): `CHECKS: 9 of 12 PASS`, with checks 7, 11 and 12 FAIL. The file was restored and `cmp` is equal.
- **`words.py`:** `--control` gives `CONTROL FIRED: 13 of 13`. Over the message and the two prototype files: `WORDS: clean (3 files)`. The B2xxx count over the same three is 0.
- **`mutants_c3.py`:**
  - `--list` gives `LIST: 14 mutants, 1 suites, 13 cells` rc 0. A bad row gives `LIST REFUSED: rows mBad` rc 1.
  - `apply`/`undo` of all 14 over the simulated tree: 14 applied (each OLD text occurs once), 14 `equal True`, and the file is byte-equal after.
- **Release rules and unit tests:** `repo_rules.py` (no `--source-documents`; no supplied-source folder beside the simulated tree) prints the R5 note and `RULES: clean (834 files)`. `build/tests` gives `Ran 117 tests` OK.
- **gitleaks:** the control token gives rc 1 (moved to quarantine). The two prototype files, the message, the rows, `mutants_c3.py` and `checks_l6.py` give rc 0.
- **xmllint** against the committed `scan.xsd` (byte-equal to `e078e6f6`'s): 9 shapes `validates`, 1 control `fails to validate`.
- **Mask-value program:** 250 synthetic texts, 0 holding the setting value, its admin Basic form, `oxpd-guest` or its guest Basic form. The planted control hits 1.
- **NEVER RUN** (the kit marks each): any dotnet build or test, the pin run, `mutants_c3.py run` (so all 14 frozen red-cell expectations are PREDICTED), `checks_l6.py` over compiled code, and runner v3 on a real job. **The prototype has never been compiled.**

## D-decisions (each Tuesday's as coordinator; each a Q)
- **Kept:** D1 one class over a landed internal sender; D3 a dry run unless `Execute`, an answered start carries its cancel; D4 the slice; D5 https and `networkCredentials`; D6 the destination's fixed parts; D7 option values; D8 argument checks; D9 texts; D10 prefix S.
- **Changed:** D2 is now ADMIN for all four through `SendAdminReadAsync`.
- **New:**
  - D11, the cancellation form: no undo, because a start's cancel needs the job id the answer holds.
  - D12, the fault-code replacement over the client's cut code.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS), CHANGED:** the default is **a: admin for all four via `SendAdminReadAsync`**.
  - b: the reads go through `SendGuestAsync`, which carries the admin password's value under `guest`.
  - c: a new guest sender with `GuestPassword`, which needs a third owned path, `M Oxpd1Client.cs`.
  - d: the context sender, which the hand-off refuses.
- **Q2 (STOP-CLASS), kept:** a, a dry run for all four, and an answered start carries its cancel.
- **Q3 (STOP-CLASS), kept:** a, the secret in `networkCredentials`, https only.
- **Q4 to Q8:** kept as in X110.
- **Q9:** one G1 gate; Opus; 330 / 300; pane `Datasec/OXPd2-X119`.
- **Q10:** the `b2235-x119` names.
- **Q11:** BASE is S2's main.
- **Q12, new:** a, a plain `OperationCanceledException` before the send and `Oxpd1ScanCanceledException` (with `Kind`, no undo) after it. Alternatives: let the sender's exception through, or add an always-null `Undo`.
- **Q13, new (gate F1):** the default replaces ids here over the cut code and leaves the cut owed to the client file. Alternative: widen to `Oxpd1Client.cs` and replace before the cut.
- **Q14, new (gate F5):** stays owed to lane L1.

## Chain inputs (the kit's table)
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit; the Stamp slots S2, S3, S4 and S8 | Tuesday's stamp |
| 1 | `<src>` (8 files); `<repo>`'s local values; the origin; BASE's push run | the drafter's scratch; `<repo>`; GitHub |
| 2 | the files at BASE; the committed descriptions | the clone from Step 1 |
| 3 | THE CODE and THE NEW CELLS; the restored and built clone | the kit; Step 1 |
| 4 | the pinned tree; `mutants_c3.py`; the rows file | Steps 3 and 1; the rows file is written in Step 4 before its run |
| 5 | the green tree | Step 4 |
| 6 | the staged tree; the tools | Steps 5 and 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7 (a); the moved-main fetch; Step 1 |

## UNMEASURED
- How an M577 answers any of the four calls, whether it accepts admin for them, how it presents `networkCredentials` to an HTTPS receiver, its scan revision and its binding.
- Every PREDICTED total, and all 14 mutants' red cells.
- Whether the prototype compiles under `TreatWarningsAsErrors`. One point to watch: `mPreCancelSends`' NEW text `_ = cancellationToken.CanBeCanceled;` was chosen to be warning-free, but no compiler has read it.
- S11's timing (the stub delays 4 s, the token cancels after 1 s). It is the landed N14 form, not run here.
- What the guard counts will be if pull request 77 lands before the stamp. Tuesday's figure in the B2233 re-commission is 30 / 31 (RELAYED).

## For Tuesday's stamp
- **S2:** `3e53a9da`, with total 2973, rules 832, skipped 4 / 21, guards 28 / 29. If pull request 77 has landed by the stamp, use that main and its own push-run numbers; the BASE test (c) and the moved-main rule cover this.
- **S3:** X117 is live on the Graph folders and may run beside this seat. Refuse any OX-A pane or any pane of a lane in this module. `heavy-slots` is 2.
- **S4:** Q1 "a" (admin), Q2 "a", Q3 "a", each in words; Q12 "a".
- **S8:** `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28` (runner v3; Tuesday's adoption run is `fleet/state/s340/v3adopt/v3.out`, 8 of 8).
- **Size:** the kit is 121.8 KB, at the commission's "about 120 KB".

## Outside-the-fences disclosure
- **No write in the OXPd project folder, GitHub, Jira, Azure, cards or mail.** No lock or slot taken, no dotnet build or test job. Never `cd`; nothing deleted.
- **One `dotnet --version` call:** I ran `'<project>/.tools/dotnet/dotnet' --version` once (15:31) to measure the toolchain. It is a version print, not a build or test job, but it does invoke the project's dotnet binary.
- **A refused delete:** one of my commands carried a stray `rm -rf /dev/null`. The no-rm hook refused it before anything ran, and that whole call did not execute. I then re-ran it without that part.
- **Project reads:**
  - `CLAUDE.md` (7 lines by `awk`, and its sha256); the sha256 of `BACKLOG.md` and `CLARIFICATIONS.md`, plus a heading grep of `CLARIFICATIONS.md`.
  - A listing of `1_Project_Definition/Briefs/` and the last 3 lines of `2026-11-29_B2231_X117_STATUS.md`, a live seat's STATUS that I read only.
  - A listing of `.tools/`, and `cat` of `heavy-slots`.
  - `tmux list-panes`.
- **Scratch git:** `git init`/`add`/`commit` ran only in my scratch repository `<d>/sim`, with a scratch-only identity passed by `-c` there. A local `git clone` of it went to `<d>/sim-base`. Everything under TUESDAY.
- **gh api:** `-X GET` only, under the project's `GH_CONFIG_DIR`. Calls: a tarball by sha, commits, compare, pulls, refs, repo flags, and the push-run check runs and job logs through `hosted3.py`.
- **Quarantined, not deleted** (`<d>/_quarantine/`): a `__pycache__` that landed in `seat-tools/`, superseded check outputs, the gitleaks control file, and two superseded sidecar versions.
- **Not read:** `Source_Documents/`, key folders, `4_Credentials/` (except as `GH_CONFIG_DIR`), the NAS library, `fleet/briefs_staged/`, the ledgers, and any non-Datasec project.
