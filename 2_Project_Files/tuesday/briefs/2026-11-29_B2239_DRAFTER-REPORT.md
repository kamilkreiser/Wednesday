STARTABLE: YES, after Tuesday's stamp (S1 to S8 filled; Q1, Q2 and Q11 answered "a" IN WORDS in S4; S8 = runner v3 `df9add82...`), beside only the panes S3 names. At 17:02 AEDT the live OXPd2 panes were X119 (%695), X121 (%698) and X120 (%701), all disjoint from this lane.

# B2239 DRAFTER REPORT: seat X122, Mailflow slice 2 r2 (kit X115 re-anchored on main 33e3598a)

Read-only drafter (Opus, claude-opus-5-5) for Tuesday s340, commission B2239-B2240, section M (lane M).
- First `date`: `Sun 29 Nov 2026 16:38:42 AEDT`.
- Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s340/d2239/`.
- Kit: `tuesday/briefs/2026-11-29_B2239_SEAT-X122_oxpd2-mailflow-slice2-r2.md` (129478 bytes).
- Sidecar: `.measured` (218 claims, 218 measured). `stamp_check.py` rc 0 at 17:02, output in `<d>/check-final.out`.

## BLUF
1. **A narrow re-draft.** X115's lane, scope, eight owned paths, fix half, D1 to D8 and cells C01 to C16 are KEPT. Every change is in the kit's WHAT CHANGED table (W1 to W13), each with what forced it.
   - The two Mailflow folders at `33e3598a` are byte-equal to `d483f570`'s (`diff -rq` rc 0; 13 of 13 hashes equal).
   - So four of the eight prototype files are X115's byte for byte: `MailReader.cs`, `MailDraft.cs`, `MailTests.cs` and `ComposeFakes.cs`.
2. **`NotResent` is named explicitly (W2).** `IsRefusal` is now `kind is GraphFailure.HttpStatus or GraphFailure.Unauthorized;`, a FROZEN line. `Throttled` is dropped from it.
   - Why: under the landed `ByMethod` rule a POST's 429 or 503 ends `NotResent` (`GraphClient.cs:506` to `:508`) before the `Throttled` bound (`:511` to `:513`). The send can never end `Throttled`, and if it did (under `Allowed`) its outcome would be unknown too.
   - `NotResent` therefore falls to `SendOutcomeUnknown` with the draft kept. It is named in `IsRefusal`'s summary, in `SendAsync`'s summary and second `catch`, in the kinds' doc lines and in the README.
   - The alternative is Q4 b: keep X115's line, where the `Throttled` arm cannot be reached.
3. **New cell C17 and mutant `mNotResentDeleted` (W3).** C17 is a `[Theory]` with rows 429 and 503.
   - Expected: `SendOutcomeUnknown`; the inner exception's `(Kind, StatusCode, Attempts)` equal to `(NotResent, status, 1)`; requests exactly 2; no DELETE.
   - The fake can script it: its answer function returns any status. By reading, no wait runs before the `NotResent` throw.
   - The mutant adds `or GraphFailure.NotResent` to the refusal. C17 then sees a DELETE answered 204 and `SendRefusedDraftDeleted`, and goes red.
   - `mDiscardOnUnknown` and `mNoDiscard` now take the new line as their OLD text. That makes 18 mutants and 33 cells.
4. **D10, R18 and Q5 rewritten (W5).** X115's limit "the layer re-sends a send" is CLOSED for 429 and 503 and STANDS for a 401: after a 401 the send goes once more with a new token, when the session has one.
   - The README's Limits line now says so; "sent again by the layer" is removed.
   - New named limits: R25 (a create that ends `NotResent` may leave a draft the module cannot name) and R26 (a delete sent again and answered 404 gives `SendRefusedDraftKept`).
   - The module passes no `GraphResend` value (check 8).
5. **E3.4 is settled as Q11 (STOP-CLASS).** The default is the commission's: keep the draft and say the mail may have been sent; E3.4 holds for a send the service REFUSED.
   - The README's Slice 2 section gains that sentence.
   - FOR TUESDAY flags it as a design choice for the deviation register (03:233, OQ-6).
6. **PREDICTED results:**
   - Mailflow executable: `Total: 118` (56 + 62).
   - Whole solution: `total: 3081` (3019 + 62), `succeeded: 3077`, `skipped: 4`.
   - `RULES: clean (844 files)`; the simulated tree measured that one.
   - Guards stay 30 / 31 (the Server does not reference Mailflow).
   - About 52 heavy jobs. X115's windows of Step 0 + 300 and + 270 are kept.

## Facts re-measured (instrument; outputs in `<d>/gen/`)
- **Main:** `33e3598a21f15188a191e7b1bf88fa2ef1f697f7`, tree `48237299...`, parent `71c27cdf`.
  - Read by `gh api -X GET` at 16:39:20, 16:47:16 and 17:02:45 AEDT.
  - Open PRs 0. `matching-refs` b2239 0 and b2227 0. No PR from b2239 or b2227 (last 100 read).
  - Contents: Mailflow 8, Mailflow.Tests 5, control OneDrive 10.
  - `compare d483f570...33e3598a`: ahead 6, 46 files.
- **Main's push run:**
  - Tuesday's `fleet/state/s340/main33e3/hosted.out` ended `HOSTED 33e3598a...: PASS` at 3019 / 839 / 30 / 31.
  - My own `hosted3.py` at 16:46 printed the same PASS. Its control `--total 3020` gave FAIL 4, rc 1.
- **Tarball:** 839 files. The scratch repo's tree equals the origin's.
  - The 13 Mailflow files hash equal to kit X115's FACTS 3 (`<d>/gen/facts.out`).
  - Every Graph and Mailflow `file:line` in the kit was printed by `<d>/facts.py`. I spot-re-read lines 489 to 520 of `GraphClient.cs` and corrected one pointer in the kit (`_delay.DelayAsync` is at `:519`).
- **Sources:** CLAUDE.md, CLARIFICATIONS (C-92 last), 02, 03 and A2 each have the same sha256 kit X115 recorded. 03:233 (E3.3, E3.4, OQ-6) was read by `awk`.
- **Machine at 16:47:**
  - Load 10.05; 822 GiB free.
  - `heavy-slots` is `2\n`. Both slot folders were absent.
  - The lane `.tools/b2239-x122` is absent.
  - X122 appears in 1 briefs file (the commission) and in 0 project Briefs files. The scan was underscore-aware; its control fired.
- **Toolchain:**
  - gitleaks `8.30.1` (MEASURED).
  - dotnet `10.0.404`: RELAYED from kit X119's drafter. I ran no dotnet program.
- **My tool runs:**
  - `checks_m3.py`:
    - BASE index: 3 of 12, every control FIRED.
    - Simulated staged tree: 12 of 12.
    - X115's old prototype staged the same way: 8 of 12. Checks 6, 7, 9 and 10 FAIL, which is the real-output control of the changed checks.
  - `words.py --control`: 13 of 13. `words.py` over 1033 added lines and the message: clean.
  - `repo_rules.py` without `--source-documents`: 839 and 844 clean.
  - gitleaks: control rc 1. Scan of 12 files under neutral names rc 0.
  - `mutants_c3.py --list`: `LIST: 18 mutants, 1 suites, 33 cells`. A bad row was refused.
  - Apply and undo: 18 of 18 equal.
  - `make_proto.py` over `33e3598a` regenerates X115's two fix-half files byte-equal.

## D-decisions (all Tuesday's as coordinator)
- D1 to D8 are unchanged in substance, written shorter.
- D9 is rewritten: refusal is `HttpStatus` or `Unauthorized` only; `NotResent` and every other kind keep the draft.
- D10 is rewritten: 429 and 503 are closed by the layer; the 401 re-send is a named limit.

## Q-questions (each with its default)
- **Q1 (STOP-CLASS): scope.** Default a: both halves in one seat.
- **Q2 (STOP-CLASS): received time.** Default a: strict.
- **Q3: draft and address rules.** Default: as D5 and D6.
- **Q4: delete rule.** Default a: delete on `HttpStatus` or `Unauthorized` only.
  - b: X115's line, with `Throttled` kept.
  - c: never delete automatically.
  - d: delete on any failure.
- **Q5: the 401 re-send of the send.** Default: the layer's default rule, named as a limit. Alternative: send under `GraphResend.Never`.
- **Q6: F3.** Default: the README line.
- **Q7: gate and windows.** Default: one G1 gate, Opus, 300 / 270, pane `Datasec/OXPd2-X122`.
- **Q8: names.** Default: the `b2239-x122` names.
- **Q9: runner.** Default: runner v3, `heavy-slots` = 2.
- **Q10: BASE.** Default: BASE = S2 exactly.
- **Q11 (STOP-CLASS, NEW): E3.4 against a kept draft.** Default a: keep the draft and say it may have been sent; E3.4 read as holding for a refused send.
  - b: delete the draft after `NotResent` too.
  - c: ask the product owner (a card).

The ruling quoted as RELAYED in THE AUTHORITY is card `datasec-oxpd-graph-send-429-e33-1129`, ruled a ("No duplicates") at 2026-11-29T13:08:57+11:00. I took it from kit X117's Stamp S4 and the commission. I did not read the card myself: no `decision_queue.sh` was run. The kit names no card id.

## STOP-severity checks added, and whether they ran
- **Check 8, `GraphResend` on 0 lines:** PASS on the prototype, control FIRED.
- **Check 9, the refusal line, `NotResent` named, no `Throttled`:** PASS on the prototype, control FIRED. It FAILs on X115's prototype.
- **Check 10, the README re-send needles:** PASS on the prototype, control FIRED. It FAILs on X115's README.
- **C17 and `mNotResentDeleted`:** NEVER RUN (they need dotnet). The kit makes a failure traceable to its wording a `STOPPED: NEEDS TUESDAY`.

## Chain inputs
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | kit, S2 S3 S4 S8 | Tuesday's stamp |
| 1 | `<src>` (17 files, present), `<repo>` local values, origin BASE, BASE push run, FACTS 3 files | drafter scratch; `<repo>`; GitHub; BASE |
| 2 | BASE files, A2/02/03, gates B2220 and B2238 files | Step 1 clone; project folders; briefs folder |
| 3 | `<lane>/gate/proto/` (8 files) | Step 1 |
| 4 | pinned tree; `mutants_c3.py`, `mutants_m3.json` | Step 3; Step 1 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree; `checks_m3.py`, `words.py`, `commit-message.txt` | Step 5; Step 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7a; fetch; Step 1 |

## UNMEASURED
- **Compilation.** Whether the prototype compiles: its new lines include the C17 tuple `Assert.Equal` with `(GraphFailure, HttpStatusCode?, int)` and the doc `cref`s to `GraphFailure.NotResent`.
- **C17's path.** Whether the layer really ends a 429 or 503 without `Retry-After` as `NotResent` with `Attempts` 1 and no wait. I derived this by reading `:504` to `:508`. Gate B2238's G01 measured `ByMethod` POST, 1 send, `NotResent status 429 attempts 1` (RELAYED).
- **Graph itself.** Every Microsoft Graph behaviour, including whether Graph ever acts on a 401, 429 or 503. No Microsoft page was read.

## Outside the fences (disclosure)
- **A cd slip:** one Bash call held `(cd $N 2>/dev/null; true)`. It was a subshell inside my own scratch; it changed no directory of a later command and no hook refused it, but it goes against "never cd".
- **Writes outside the Write/Edit tools:** I wrote the scratch tools, the prototype edits, `checks_m3.py`, the rows file and the sidecar through python (`os.replace` after building the whole text). The sidecar was edited once by python to put real instruments on five lines. DRAFTER_RULES names the Write/Edit tools; the kit and this report were written with them.
- **Scratch git repos:** `<d>/sim`, `<d>/stage` and `<d>/stage-old` were made with git init, add, commit and clone, all inside `<d>`. The one commit in `<d>/sim` used `-c user.name/-c user.email` with a synthetic `example.test` address. This was not a project repository.
- **Earlier drafts are quarantined, not deleted** (`<d>/_quarantine/`): earlier prototype copies, the first checks tool, sidecar drafts, and the gitleaks control.
- **Kit size:** the kit is 129478 bytes, over the commission's "about 120 KB". Trimming kept every STOP check, frozen line, mutant row and the WHAT CHANGED table; cutting more would have dropped content the seat acts on.
- **Nothing else was touched:**
  - No dotnet, no lock, and no write to the OXPd project folder, its `.tools`, GitHub, Jira, Azure, cards or mail.
  - `gh` was `-X GET` only, under the project `GH_CONFIG_DIR`.
  - Nothing was read from `Source_Documents/`, `4_Credentials/` contents, key folders, the NAS, or WEDNESDAY / FRIDAY trees.
  - `_ledger.md`, `briefs_staged/` and `scoreboard.md` were not read.
  - No port was used.
