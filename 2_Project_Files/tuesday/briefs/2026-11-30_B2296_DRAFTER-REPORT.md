STARTABLE: YES (once the stamp answers Q1 and Q2 in words; Q2 is STOP-CLASS)

# B2296 DRAFTER REPORT: lane N6, seat X137 (hygiene: owed items 163 and 161)

Kit: `tuesday/briefs/2026-11-30_B2296_SEAT-X137_oxpd2-n6-hygiene.md` (85,249 bytes at the first `stamp_check` run; the sidecar `.measured` has 210 lines, 0 TODO, and `stamp_check.py <kit>` exits 0). Scratch: `fleet/state/s345/d2296/` (the tools in `seat-tools/`; the base copies, the prototype copies, the generator scripts and their outputs in `base/`, `applycheck*/`, `stage-tests/`, `gen/`; superseded copies moved to `superseded/`, nothing deleted). Clocks by `date`: first read `Mon 30 Nov 2026 07:14:10 AEDT`; last check `07:37:28 AEDT`.

## BLUF
1. **163 is fixed in the lane's own paths.** `CredentialsFile.ReadForEcho` replaces `NameHolding` and opens the credentials file once. It takes the admin-name refusal and the guest value in that one read, and the echo verb's two calls become one. Cell E12 (3 rows, Unix only) feeds a real `mkfifo` pipe once. The cell is PREDICTED red at the base for its `guest` and `other name` rows, and the red is bounded: a reader left waiting in a second open is released, so the run does not hang. Exit codes and texts do not change. One README Limits sentence is added. This meets the item's own closing words.
2. **161 is bounded in the tests only, as commissioned.** `Expect.GetWithin` takes kit B2286's `RawBound` shape, with the folder's own 10 s guard. It throws a `TimeoutException` that names the cell. Cell T16 plants a seam that throws. At the base shape it HANGS until the runner's wall, and after the bound it is green. Its second half pins today's limit: the call stays unfinished until `Dispose`, and the seam's answer is never disposed. **The holder (`src/Datasec.Suite.UniversalPrint/**`) is not owned, so item 161's own closing words are NOT met.** That is Q1.
3. **One frozen two-stage edit tool (`apply2296.py`) changes 7 files: 6 modified and 1 added, +261 -26 lines.** I ran it over three copies; its output and the AFTER hashes were MEASURED. There are 6 frozen mutant rows: `--list` was MEASURED, and apply plus undo gave `equal True` 6 of 6. **No compiler has read the change** (the commission's fence: I ran no dotnet), so the kit uses B2239's COMPILE FIXES rule. Non-frozen lines may be fixed and named; a frozen line that does not build is a STOP.
4. **Hosted base MEASURED.** `hosted3.py` over `ca735b72`'s push run printed PASS with 3408 / 883 / 4 / 21 / 30 / 31; its control with `--rules 837` printed FAIL 1. PREDICTED for the head: 3412 / 884 / 30 / 31.

## Facts re-measured (instrument; control)
- Main `ca735b72b52112065bf39007f09b6273991de23e`, read at 07:15:03 and again at 07:29:54 by `gh api -X GET .../commits/main`. Its tree `dd1a338a...` is equal by GitHub's `commit.tree.sha` and by the scratch clone's `rev-parse`. `ls-tree -r` gives 883 files. Open pull requests: 1 (number 89, head `338f49e8`, open, clean).
- Pull request 89 has 21 files (`pulls/89/files`): 0 under the lane's three folders (control: 18 under Server or Server.Tests). X134 is live (tmux pane `%770 Datasec/OXPd2-X134`).
- The pointers of BACKLOG items 161 and 163 still hold at `ca735b72` (`grep -n`, saved in `gen/pointers.txt`, 24 lines). The local checkout `<repo>` is stale: its HEAD is `6e2629bc` and `cat-file ca735b72` fails.
- `NameHolding` has exactly 2 lines in `src` and `tests` (its definition and its one call), by `git grep -n`. So replacing it is safe.
- The named-pipe precedent is `RingKit.cs:144` (`/usr/bin/mkfifo` via `ProcessStartInfo`). In the base hosted logs, `PipeTests` F05/F06 are skipped on Windows (log lines 376, 379). The 4 Linux skips are other cells (lines 342 to 352). So the pipe cells run on Linux.
- Cell counts come from `gen/cells.py`. Lab tests go from 63/68/289 to 63/69/292; Universal Print tests from 157/40/174 to 158/40/174. Column-1 counts are 0. The control is that Fact plus Theory equals the method count: 131 and 197. MemberData appears only in UP's `IppReaderTests.cs`.
- Scans: `words.py` reports clean over the 261 added lines and the commit message (`--control` 13 of 13). B-numbers, seat ids and dotted addresses: 0 each, with planted controls that fired. `retry` appears once (a doc line); `Thread.Sleep`, `Console.Write`, `Skip =` and `[Fact(Timeout` appear 0 times. Person names and card ids in the kit: 0 (underscore-aware, controls fired).
- `apply2296.py` refusals (`gen/refusals.out`): `code` before `tests` gives rc 3, and a second `tests` or a second `code` gives rc 3. Its outputs on `applycheck` and `applycheck2` are equal, 7 of 7.

## D-decisions (all Tuesday's defaults as coordinator)
- D1: replace `NameHolding`. The read stops at an admin name and continues after the value, so an admin line after the guest line is still refused.
- D2: `EchoCredential` is a plain struct, so no generated `ToString` can print the value.
- D3: a real pipe fed once, with every wait bounded (20 s). On Windows the cell returns early (the lab's own form), so the skip counts do not move.
- D4: `GetWithin` takes the RawBound shape with a 10 s bound. The "planted silent server" of the commission becomes a seam that throws.
- D5: T16 pins today's limit (the LimitAsserted form).
- D6: red first in two stages.
- D7: nothing else changes.

## Q-questions for Tuesday (each with a default)
- **Q1 (161's closing words).** Default a: tests only, and 161 stays open in the records. b: add `CloudDeviceTokenHolder.cs` for the seam-summary sentence only (a re-draft). c: add the `try`/`finally` too (likely G1).
- **Q2 (STOP-CLASS): E12 starts `/usr/bin/mkfifo`.** Default a: yes, by the repository's own precedent. b: no program start, which needs a product test seam (a re-draft).
- Q3: E12's wait. Default 20 s; alternative 10 s.
- Q4: `GetWithin`'s bound. Default 10 s (`Expect.Guard`); alternative 30 s.
- Q5: gate tier. Default G2, as commissioned. The alternative is G1, because `ReadForEcho` rewrites the admin-name refusal, a credential rule.
- Q6: names and window. Defaults: X137, `b2296/x137-hygiene`, READY at Step 0 + 180.

## UNMEASURED / NEVER RUN
- Every compile, test colour and total of the lane, and the mutants run. Whether the analyzers accept the new lines (`TreatWarningsAsErrors`).
- On Linux and macOS, whether a .NET `FileStream` opened for writing on a FIFO works (its open, its `flock`), and whether `File.ReadLines` reads a FIFO on Linux. The device run read one on macOS (RELAYED).
- Which branch of the bound fires, so no mutant row covers it (L3).
- The Universal Print executable's BASE total (it has MemberData rows). The Lab base total, 352, is DERIVED.
- Whether CodeQL flags `ProcessStartInfo` in a test or the new read.

## Chain inputs (every step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S2 to S8 | Tuesday |
| 1 | `<src>` (8 files plus `heavy.py` from Tuesday), `<repo>`'s three local values, origin `main`, its push run | scratch, `<repo>`, GitHub |
| 2 | six landed files at BASE, `ci.yml` | Step 1 clone |
| 3 | `apply2296.py`, the built BASE, `/usr/bin/mkfifo` | Steps 1 and 2, the machine |
| 4 | the green tree, `mutants_c3.py`, `mutants_x137.json` | Steps 1 and 3 |
| 5 | the tree with mutants undone, `run_step.py` | Steps 1 and 4 |
| 6 | the staged tree, `words.py`, the seat's checks script, `commit-message.txt` | Steps 1, 5 and 6 |
| 7 | the commit, `origin/main`, `hosted3.py` | Step 7 (a), MAIN MOVES, Step 1 |

## Outside-the-fences disclosure
- **I twice typed `cd /dev/null` inside a subshell in a Bash call** (a stray `(cd /dev/null 2>/dev/null; true)` and a `$(cd /dev/null ...)` in a no-op loop). Both failed and changed nothing, but the rule is "never type cd". Disclosed here; no file was touched by them.
- I ran `hosted3.py` (GitHub GET only, under the project's `GH_CONFIG_DIR`) twice over `main`'s check runs. It saved the four job logs into my scratch (`hosted-main/`, `hosted-main2/`).
- I read `main`'s blobs through the B2286 drafter's scratch clone (`fleet/state/s344/d2286/clone`) with `git show`, `grep` and `ls-tree` only. Nothing was written there.
- I read the project's `CLAUDE.md`, CLARIFICATIONS C-131 to C-136 and BACKLOG items 152 to 165 and their neighbours (read-only). I also read `tmux list-panes`, `od -c heavy-slots` and a `python3` listing of `.tools`.
- I ran no dotnet, test or lock. I did not write in the project folder or GitHub, made no Jira call, and sent no mail, card or board post. No Azure, tenant, device, `Source_Documents/` or `4_Credentials/` content was touched (only `GH_CONFIG_DIR` was pointed at). No card was read.
