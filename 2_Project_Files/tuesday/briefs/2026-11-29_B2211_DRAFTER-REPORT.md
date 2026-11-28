STARTABLE: YES (after Tuesday's stamp of S1 to S8; launch after seat X111 has written `heavy-slots` or with it absent, beside X103 and the wave's other code seats, NEVER beside X110 (L6) or an OX-A pane)

# B2211 DRAFTER REPORT | seat X105 | OXPd lane L1x ROUND 2 OF 2

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2211_SEAT-X105_oxpd2-l1x-context-r2.md` (102 KB, ASCII only) with sidecar `.measured` (206 claims, 206 measured; `stamp_check.py <kit>` exit 0). Seat tools: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s338/d2211/seat-tools/` (13 files, every hash in the kit's THE TOOLS block re-checked by program: 13 of 13 equal). Drafter clocks by `date`: first `Sun 29 Nov 2026 09:22:34 AEDT`, sidecar written `09:48:39`, last check `09:49:24`.

## BLUF
- **The kit modifies four landed files and adds none:** `Oxpd1Client.cs` (a fixed guest password constant `oxpd-guest` and a new internal sender `SendContextGuestAsync` that reads no setting), `Oxpd1Soap.cs` (`ReaderSettings()`; the `MaxCharactersFromEntities = 0` line removed), `Oxpd1Context.cs` (`Finish`, `ReturnedId`, `UndoOf`, `WithoutIds`, the new public `Oxpd1ContextCanceledException`), `ContextTests.cs` (N07 changed, N11 to N15 new: 13 cases).
- **F2 decided by evidence:** "password={anything}" is in NO committed contract file (0 rows over `contracts/`; 4 rows over `src/`, all landed summaries and READMEs); its source is HP's test service specification on the NAS (RELAYED from design B2001 line 24; the NAS is outside both fences). The committed descriptions admit "either guest or device administrator credentials" for all six and call guest "any unauthenticated user". So Tuesday's default (a fixed non-secret value, never the AdminPasswordSetting value) holds, and the value is picked so the client's mask can never change a nonce. That closes F1 at its root.
- **Predicted:** OXPd 1.x executable 172 + 13 = 185; whole solution 2739 + 13 = 2752; rules 807 (unchanged); guards 28 and 29; fifteen mutants (round 1's eight, re-texted where code moved, plus seven new).
- **Heavy runner:** the counting runner B2172 (`89223aca...`), as the commission decided. `heavy-slots` was absent at 09:33, so the runner runs one job at a time until X111 writes it.

## FACTS RE-MEASURED (instrument, control)
- Origin (gh api -X GET, 09:23:31): main `e078e6f60b6bc8061ee7088bd437cbb3d461145d`, one parent `c3e87d6f`, tree `8cd196ac...`. Open PRs 0. `matching-refs/heads/b2211` 0 (control `b2186` 1). Private true, push true.
- The main tarball was unpacked in scratch (807 files); its `git write-tree` = `8cd196acfd8315451d55aad48dca9c92df547c33`, equal to main's tree (the control).
- `hosted3.py` on e078e6f6 at 2739/807/4/21/28/29: PASS. Control `--total 2740`: FAIL 4, rc 1. Leg logs: `succeeded: 2735` on linux, `2718` on windows; `GUARD: clean (28 files)` and `(29 files)`.
- Cell counts at BASE (program, indented patterns): Fact 53, Theory 18, InlineData 119, column-1 0, MemberData 0, so 172 cases (equal to gate B2210's measured 172). The prototype stages Fact 54, Theory 22, InlineData 131.
- `checks_l1x2.py` (new, 10 checks): BASE index 5 of 10 (checks 1, 5, 6, 7, 10 FAIL there, every control FIRED); the prototype staged over BASE 10 of 10.
- `mutants_c3.py --list` over the 15 prototype rows: `LIST: 15 mutants, 1 suites, 15 cells` rc 0. A bad row was refused (`LIST REFUSED: rows mBad`). apply then undo of all 15 over the prototype: 15 of 15 equal (re-run after the last prototype edit).
- `words.py --control`: 13 of 13. `words.py` over the prototype's added lines and the commit message: `WORDS: clean (2 files)`. B-number counts 0 and 0.
- gitleaks 8.30.1: the planted control fired (leaks found 1; the file was moved to `d2211/_quarantine/gl-control/`). The prototype's four files, the message, the rows and three tools then gave `no leaks found` rc 0. The candidate constant line and the cell header line were clean one at a time.
- `base64("guest:oxpd-guest")` = `Z3Vlc3Q6b3hwZC1ndWVzdA==`: it holds `=`, and the value holds `-`. Neither can occur in HP's `[a-zA-Z0-9]` nonce.
- `MaxCharactersFromEntities` in .NET: 0 means no limit and the default is 10000000. Both were MEASURED by gate B2207's instrument (`evidence-probes.txt:120-121`), RELAYED.
- CLARIFICATIONS.md sha256 `04f77946...` and CLAUDE.md `0f1fccc0...` are unchanged since round 1's kit. `guest` occurs 0 times in CLARIFICATIONS (control `C-` 246).
- Who uses what at BASE (`git grep -l`): `Oxpd1ContextCaller`, `Oxpd1ContextCall` and `Oxpd1ContextCatalogue` appear only in `Oxpd1Context.cs` and `ContextTests.cs`. The agent host does not call the class. The same `MaxCharactersFromEntities = 0` line is at `Oxpd1AuthenticationAgent.cs:406` (X106's project).
- Neighbours (09:31 to 09:40): one OXPd pane is live, `Datasec/OXPd2-X103`. The slot-1 lock was held at 09:31 and free at 09:33. Load was 42.59 at 09:32 and 6.50 at 09:40. 828 GiB free. `.tools/b2211-x105` is absent. X105 appears in 0 file names (control X103: 2).

## D-DECISIONS (the drafter's, inside Tuesday's defaults)
- **D-a, the letters:** the commission's "F3 (cancellation)" and "F4 (fault code carrying a context id)" are gate B2210's **F4 INFO** and **F6 INFO**; its F1 and F2 match. The kit uses the commission's letters and names the gate's beside them.
- **D-b, the guest value's form:** `oxpd-guest`. It is not a secret, it holds a non-nonce character, and its Basic form has base64 padding. So the client's existing mask (`Scrub` of the password and the Basic credential) can never turn a context id into `[removed:password]`. N11 pins this property.
- **D-c, the scope of the guest change:** a NEW sender used only by the context caller. The echo's `SendGuestAsync` is untouched, because its only caller (the lab verb) already names a guest-only setting, and changing it would make the lab README (OX-B's path) untrue. See Q1 d.
- **D-d, the cancellation:** a public exception derived from `OperationCanceledException`, carrying `Undo`, in the `GraphCallException` form (internal constructor, fixed message, no inner exception). A pre-send cancellation is a plain OCE with nothing sent.
- **D-e, the entity bound:** remove the `= 0` line instead of setting a small number. .NET's default is measured, while whether predefined entity references count against a small bound is UNMEASURED and could turn a landed answer cell red.
- **D-f, testability:** the masked-id path can no longer be reached end to end (because of D-b), so `Finish` is `internal static` and N13 drives it directly with a masked `Oxpd1ReadResult`. `ReaderSettings()` is extracted so N12 can pin `Prohibit` and the non-zero bound (no behaviour cell can tell 0 from the default under `Prohibit`).
- **D-g, a prototype is handed to the seat:** four files and a rows file, never compiled, at `<src>/prototype/`. The seat owns every line. Expect compile fixes (nullable or xUnit-analyzer warnings) as DEVIATIONS.
- **D-h, N07:** the `no-setting` row is removed (a context call can no longer end `NoCredential`), and N07 now asserts 0 setting reads. N11 covers a setting holding the admin value and one reading null.

## Q-QUESTIONS FOR TUESDAY (each with its default; Q1 and Q2 STOP-CLASS, answered in words at S4)
- **Q1 guest password half (F2):** default **a**, the fixed `oxpd-guest` sent through `SendContextGuestAsync`, no setting read, the echo unchanged. b: an optional `GuestPasswordSetting` in the options. c: the landed AdminPasswordSetting value. d: a plus the echo (the lab README then becomes untrue). Cost of a: whether the M577 accepts it is UNMEASURED (a `Forbidden` at L1d).
- **Q2 cancellation (F3):** default **a**, `Oxpd1ContextCanceledException` carrying the undo after the send, a plain OCE before it. b: a new `Oxpd1Outcome.Canceled` (a shared public enum). c: leave it as a named limit owed to L1.
- **Q3 masked id (F1):** default: the nonce test on the returned (masked) id, else MalformedAnswer with no id and no undo.
- **Q4 fault code (F4):** default: the call's own ids replaced by `[removed:id]`, ignoring case. Alternative: drop the fault code.
- **Q5 entity bound (B2207 F2):** default: remove `= 0`, keep .NET's default, add `ReaderSettings` and N12. Alternative: an explicit small bound.
- **Q6 README:** default unchanged.
- **Q7 record-file ids:** default: still a named limit.
- **Q8 gate and windows:** default: one G1 gate, ROUND 2 OF 2; Opus; READY by Step 0 + 240 and push by Step 0 + 210; pane `Datasec/OXPd2-X105`; about 120 minutes of slot waits.
- **Q9 names:** default `.tools/b2211-x105`, `b2211/x105-oxpd1-context-r2`, `2026-11-29_B2211_X105_*`.
- **Q10 runner:** default the counting runner `89223aca...` (the commission's decision).
- **Q11 mutant set:** default 15 (round 1's 8 plus 7 new). Alternative: the 7 new only.
- **For Tuesday, outside this lane:** (1) the agent host's own `MaxCharactersFromEntities = 0` (`Oxpd1AuthenticationAgent.cs:406`) is not in section 2's list for X106 ("Nothing else in the project changes"), so it stays unless Tuesday adds it there. (2) The writer has the same caller-cancellation form, an OX-A item. (3) Lane L6's kit (X110, section 6) should re-print its anchors in `Oxpd1Client.cs` and `Oxpd1Soap.cs`, both of which this round changes.

## UNMEASURED
- Whether an M577 accepts `guest:oxpd-guest` for any of the six calls (HP's "{anything}" is the Test service's text, RELAYED).
- Whether HttpClient sends anything when handed an already-canceled token (N14 `open-before` and `mPreCancelSends` predict that it throws before sending).
- How the stub's 4 s delay and the 1 s cancel behave on the Windows hosted leg (PREDICTED green; a red on one leg alone is a STOP, never a longer wait).
- Every total, every red cell and every pin-run outcome: PREDICTED and NEVER RUN (no dotnet job by the drafter).
- Whether the xUnit analyzers accept every prototype assert form (the seat fixes any warning).

## CHAIN INPUTS (MEASURED LITERALS rule 4)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp S1-S8 | Tuesday's stamp |
| 1 | `<src>` (13 files, exist), `<repo>` local values (exist), origin BASE, BASE's push run (PASS, measured), `heavy-slots` (absent or 2) | the drafter's scratch; GitHub; X111 |
| 2 | files at BASE, gate folders (exist) | Step 1 clone; Tuesday's briefs |
| 3 | THE CODE, THE CELLS, prototype | the kit; Step 1 copy of `<src>` |
| 4 | the pinned tree, `mutants_c3.py`, the rows file (written in Step 4 before its run) | Steps 3, 1, 4 |
| 5 | the green tree with mutants undone | Step 4 |
| 6 | the staged tree, `checks_l1x2.py`, `words.py`, `commit-message.txt` | Steps 5, 1 |
| 7 | the commit, `origin/main`, `run_step.py`, `hosted3.py` | Step 7(a), fetch, Step 1 |

## STOP-SEVERITY CHECKS RUN ON THE DRAFTER'S PROTOTYPE
- `checks_l1x2.py`: 10 of 10 PASS, every control FIRED.
- `words.py`: clean, control 13 of 13.
- gitleaks: clean, control fired.
- `mutants_c3.py --list` and apply/undo: 15 of 15.
- NEVER RUN: `mutants_c3.py run`, the pin run, the whole solution, `run_step.py`'s neutral scan, and `hosted3.py` on a head. The kit marks each one NEVER RUN or PREDICTED, so a kit-traceable failure is `STOPPED: NEEDS TUESDAY`.

## OUTSIDE-THE-FENCES DISCLOSURE
- **Writes:**
  - The kit, its `.measured` and this report in `tuesday/briefs/`.
  - Everything else is under the scratch `fleet/state/s338/d2211/`: `main.tar.gz`, `main/` and `sim/` (a `git init`, `add` and `write-tree` inside the scratch copy, never in a project repository), `seat-tools/`, `proto/`, `gen/`, `gl/`, `_quarantine/`.
  - A draft sidecar `<kit>.measured.new` sat in the briefs folder for about 2 minutes. It was then moved to `d2211/_quarantine/sidecar-draft/` (not deleted). The final sidecar was written via temp file and `os.replace`.
- **Reads:**
  - Only `ls` and `cat` of `<project>/.tools/` (the lock owner file, `heavy-slots`, the lane), with no write.
  - `tmux list-panes`.
  - `grep` of `0_Brain/daily_tuesday/2026-11-28.md` and `2026-11-29.md` for `guest`.
  - `grep` and `shasum` of the project's CLAUDE.md, CLARIFICATIONS.md and BACKLOG.md.
  - `grep` of the project's Analysis, Design and Review folders for the quote (0 hits).
  - The gates' folders B2207 and B2210, B2172's REPORT, plan r2 (by grep), and B2156 (by grep).
- **Network:** `gh api -X GET` only, under the project's GH_CONFIG_DIR (commits, pulls, matching-refs, repo, tarball, and hosted3.py's run, job and log reads).
- **Not touched:** no lock, no dotnet job, no az, no Jira, no decision_queue call, no NAS, no Source_Documents, no 4_Credentials beyond GH_CONFIG_DIR, no Wednesday or Friday tree.
- **Commission sections read:** plan r2 and B2156 were read by targeted grep (the L1x, L6 and OX-A lines, and every side-by-side line), not page by page: a shortfall against "read WHOLE", disclosed here.
