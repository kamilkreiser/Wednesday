STARTABLE: YES, once Tuesday answers Q-E1 (cells only, no product line changes) and Q-E2 (every Entra red is a STOP) in words at S4. Kit B2691A is seat X295, lane OXE2, sweep B2685 row Q1: owed 334 (the four body-read cells) and the rest of 309 (I2, the exception's summary; I5, a Limit for a stream that never ends). It changes four paths (all M) through seven FROZEN edits. It adds 5 test cases and 4 product mutants, with no product behaviour change. Opus C3, one G1 gate, one heavy slot.
MAIN: 68bd66d0e318f2bf0fc7ec1ea61056337bb3e714 (PR 208's squash), 7 of 7 check-runs `completed success` (GET 07:16:40 and 07:25:00). Open PRs: 0. It is NOT moved and NOT red. At 07:12 linux and windows were still in_progress; by 07:16 they were green.
READ LIST: about 146 KB (the kit is 57140 B, plus 89014 B for items 2 to 8 by `readlist.txt`). That is under the 250 KB bound. The kit is under 60 KB. Its sidecar is 36315 B and holds 168 claims, all measured.

# Drafter report B2691A (commission B2691; Tuesday s442, 2026-12-06)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2691A_SEAT-X295_oxpd2-device-code-body-read-cells.md`, with its sidecar `<kit>.measured`.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s442/d2691a/`. The seat tools are in `seat-tools/`.
- **First `date`:** `Sun  6 Dec 2026 07:12:24 AEDT`.
- **Seat id X295 was free:** `ls briefs | /usr/bin/grep -c -i X295` printed 0 (control: X291 printed 3). Neither target file existed.

## Differences from the commission and the sweep (read at source; these come first)
1. **No row-Q1 line moved.** `compare cdd36548...68bd66d0` (ahead 3, behind 0) lists 10 files: Mailflow 6, three READMEs, and `build/tests/test_release_followups.py`. None is in the lane.
   - The 33 lane files are byte-equal to the sweep's copy (`cmp`, 33 of 33).
   - Every row-Q1 pointer was re-measured and holds: DC12 `:259`, DC16 `:333`, DC17 `:351`, DC18 `:378`, the finally `:421`-`:426`, `DeviceCodeException.cs:35`, refresher `:8`-`:9`, Entra README `:53`.
   - `DeviceCodeSignIn` appears in 0 files outside the lane (5 files in the lane folders; the Server has 0 files matching `DeviceCode`).
2. **334 needs no product change.** One `finally` already clears the buffer on every end. The lane is cells plus mutants only. This is Q-E1, STOP-class, and it follows the commission's "no change to sign-in behaviour beyond what a cell proves".
3. **X293 has no pane.** The commission says X293 is live beside. The census at 07:19 and 07:25 (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`) showed only `%0 tuesday`, `%1617 Datasec/OXPd2-X291` and unnamed panes. The kit lets X293 run beside either way.
4. **The gate's suggested wording for I2 is not used.** Gate B2623 suggested "the one failure type this code throws". That is inaccurate: the code also throws `ArgumentNullException` and `ArgumentOutOfRangeException` (`DeviceCodeSignIn.cs:43`-`:44`). A1 names the cancel, an argument or option out of range, and an unnamed type instead (Q-E4).
5. **The THE FORM kits were used together.** I used B2686A (newest) for the header, the pane census, the sized read list and the stamp slots. I used kit B2620A (X261, the same module's landed lane, PR 184) for the frozen-edits form: `apply_x*.py`, `edits_x*.json`, `checks_x*.py` and the frozen mutant json.

## BLUF
- **Edits** (7, frozen in `edits_x295.json`):
  - A1: the exception's summary.
  - A2: one Limit after README `:102`.
  - B1-B4: the fake body gets ends `End` and `Hang`, an optional `atSecondRead` action, a `Released` task completed on dispose, and `HangAsync` (waits by `TaskCompletionSource.Task.WaitAsync`; no `Task.Delay`).
  - C1: the cells DC19 and DC20.
- **Cells:**
  - DC19 has three rows: `end`, `broken`, `overbound` (1025 bytes in one read at bound 1024).
  - DC20 has two rows: `start`, `poll`. The caller's token is cancelled from inside the second read; the cell waits on `Released` before it reads `Written`.
- **Mutants** (each edits `DeviceCodeSignIn.cs` and turns exactly its ROW red):
  - `mNoClearAtNormalEnd`: DC19 `end`;
  - `mNoClearOnTransport`: DC19 `broken`;
  - `mNoClearOverBound`: DC19 `overbound`;
  - `mNoClearOnCallerCancel`: DC20 both rows.
  - `mutants_c3.py` matches by label, so the kit makes the seat check `[FAIL]` rows. A different row set is a STOP.
- **Predicted counts:**
  - Entra executable `Total: 103` -> 108;
  - hosted 5162 -> 5167; rules 1129 (+0); unit and floor 162.
  - READY at Step 0 + 150.

## Facts re-measured (instrument; control)
- **Main and hosted run:** `commits/main` GET. Hosted job logs (`<d>/hosted/`, colour stripped, `grep -o -i`):
  - linux and windows `total: 5162` (2 lines each);
  - skipped 4 / 21, `failed: 0`;
  - guards 48/46 and 49/47;
  - rules `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1129 files)`.
- **Tarball:** 1129 files; 0 key-path names in its listing.
- **BACKLOG:** sha256 `56e2747f...`, which equals the sweep's copy. Item 309 (`:2410`-`:2417`) and item 334 (`:2609`-`:2615`) were read whole with `awk`; both are `[ ]`.
- **Census over `T/`:**
  - BASE: `[Fact` 27, `[Theory` 15, `[InlineData(` 76, column-1 0.
  - Draft: 27, 17, 81.
  - DC methods 18 -> 20; E01 to E23 are present.
- **Hashes:** the BASE and AFTER sha256 of the four files are in THE FILES. The BASE hashes of Fakes, Tests and README equal kit B2620A's AFTER hashes, which is consistent with PR 184 having landed.
- **Proto (a scratch git repository):**
  - `apply_x295.py` gave 7 of 7; a re-run refuses rc 1.
  - `checks_x295.py` gave 6 of 6 PASS; `--control` gave 7 of 7 FIRED.
  - `words.py` printed clean (control 13 of 13); trailing spaces 0 (control 1); non-ASCII 0; maximum added line 137 characters.
- **Disjointness:** `disjoint2691a.py` printed:
  - `pairs 78 overlapping 0`; `28 of 28`;
  - `KIT inside the OXE2 row 4 of 4`; `KIT vs X291 (OXHR2, row H1) overlapping 0`; `KIT vs REC overlapping 0`; `KIT vs every other set overlapping 0`;
  - 3 new controls True, plus the sweep's 6.
- **Machine and toolchain:**
  - `heavy-slots` reads `2\n`; no lock under `.tools`.
  - dotnet 10.0.404, gitleaks 8.30.1.
  - `matching-refs heads/b2691a` 0 (control `b26` 34).
  - The last commit under the lane folders is `4baca52d` (PR 184).
- **Seat tools:**
  - The six reused programs hash equal to kit B2686A's list (`heavy.py` `df9add82`).
  - `apply_x295.py` is `apply_x261.py` with 4 lines of name strings changed (`diff`).
- **stamp_check:**
  - `--selftest` printed `selftest: OK`.
  - `stamp_check <kit>` rc 0: `168 claims, 168 measured, 0 not measured`.
  - Lines were filled by `<d>/tools/fill_sidecar.py` (kit B2686A's, with this corpus); three lines were by hand.

## D-decisions (Tuesday's defaults, in the kit)
- D1: cells only; no product line changes.
- D2: the fake body's two new ends, action and `Released`.
- D3: DC20 waits for the body's disposal before reading the buffer.
- D4: the 309 wording (A1, A2), with no code change.

## Q-questions for Tuesday (8; STOP-class: Q-E1, Q-E2)
- **Q-E1 (STOP), cells only.** Default: yes. There is no product alternative inside this commission.
- **Q-E2 (STOP), Entra reds.** Default: every red of `Datasec.Suite.Identity.Entra.Tests` is a STOP.
- **Q-E3, DC20 waits on `Released`.** Default: yes. The alternative races the abandoned read.
- **Q-E4, A1's wording.** Default: names the three other types. The alternative is the gate's phrase, which is inaccurate.
- **Q-E5, records.** For the records lane: 334 and 309 look done.
- **Q-E6, gate.** Default: G1 (per the commission). G2 is arguable, because the change is tests and docs on a measured mechanism.
- **Q-E7, window.** Default: READY at Step 0 + 150, push by + 130.
- **Q-E8, names.** Default: X295, `b2691a-x295`, pane `Datasec/OXPd2-X295`.

## Chain inputs (every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch; S7; GitHub |
| 2 | BASE files; mutants json | Step 1 clone; `<lane>/gate` |
| 3 | edits json, `apply_x295.py` | Step 1 copy |
| 4 | built BASE; edited files; empty `keep-compile` | Steps 1, 3 |
| 5 | compiled tree; `keep` made here | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree; `checks_x295.py`; `words.py`; message file | Steps 6, 1 |
| 8 | commit; `origin/main`; `hosted3.py`; S2 | Steps 7, 1; stamp |

## UNMEASURED / PREDICTED / NEVER RUN
- **Nothing was compiled, built, tested or mutated.** The frozen C# relies on several things that were never compiled:
  - an `HttpContent.Dispose(bool)` override;
  - the non-generic `TaskCompletionSource`;
  - a method group `caller.Cancel` passed as `Action?`;
  - `buffer = [];` assigned to a `byte[]` local in the mutants.
  - Compile FIRST in the kit makes any compile error a STOP question.
- **DC20's ordering is not proven by a run.** It rests on `HttpResponseMessage.Dispose` disposing its content, after `ReadBoundedAsync`'s `finally` (DERIVED from source and .NET). If `Released` never completes on the green tree, DC20 fails at the 10 s guard, and the kit makes that a STOP.
- **The runner's text for a theory row's argument is UNMEASURED.** The kit asks for the `[FAIL]` rows as printed.
- **I did not read X293's kit (commission B2687).** That it is disjoint rests on sweep B2685's program (DOCSD has no repository path).

## Outside the fences: disclosure
- **Writes:** only the kit, its sidecar, this report, and scratch under `<d>`:
  - `src/` (tarball), `draft/`, `proto/`, `hosted/`, `gen/`, `tools/`, `seat-tools/`;
  - the txt and diff outputs.
- **`git init` and one commit in `<d>/proto`:** this is my own scratch repository with no remote. I made its base commit with `-c user.name=drafter -c user.email=drafter@example.invalid`. It is not a project repository.
- **Hooks:** they refused one command (a `=====` separator, re-run with `----`). Advisories fired on grep forms; none changed a result I relied on.
- **`stamp_check.py --selftest`** writes its own cases under the system temp folder. That is the tool's own behaviour; I wrote nothing to `/tmp`.
- **Reads:**
  - GitHub with `gh api -X GET` under OXPd's `GH_CONFIG_DIR`, including 3 job logs.
  - BACKLOG and `CLAUDE.md` read only.
  - `tmux list-panes` twice; the `.tools` listing and `heavy-slots`.
  - The ledger rows of 12-06 by headline.
  - Gate B2623's VERDICT, by grep.
- **Not done:** no `cd`; no `decision_queue.sh`; no Jira; no build, test, az, ssh or docker; no write in `<project>`.

LAST READ: Sun  6 Dec 2026 07:26:44 AEDT
