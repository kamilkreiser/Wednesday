STARTABLE: YES, after the stamp, on three conditions: Stamp S4 answers Q1 "a" and Q2 "a" in words (both STOP-CLASS; any other answer is a re-draft of the frozen lines and cells); no `Datasec/OXPd2-X115` or `Datasec/OXPd2-X116` pane is live at launch (the kit refuses one unless S3 allows it); and Tuesday releases the dead gate job holding heavy slot 1 (`B2224_gate | pid 36769`), which the gate's own landing form already names as Step 0. A held slot does not refuse the kit, it only slows it.

# B2231 DRAFTER REPORT: seat X117, the Graph layer's re-send rule (section 6 of the wave-4 commission)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2231_SEAT-X117_oxpd2-graph-no-resend.md` (113040 bytes; 9 slot lines, S1 to S8 and READ-WHOLE). Sidecar: `...graph-no-resend.md.measured` (228 claims, 228 measured; `stamp_check.py <kit>` exit 0 at 12:58). Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s339/d2231/` (below: `<d>`). Seat tools: `<d>/seat-tools/` (17 files, hashes in the kit's THE TOOLS). Drafter clocks (all from `date`): first 12:29:34 AEDT, last 12:58:21 AEDT.

## BLUF
- **The slice:** a new public enum `GraphResend` (`ByMethod` default, `Allowed`, `Never`) and an optional LAST `GraphRequest` constructor parameter and property `Resend`. On a 429 or 503 a request goes again only if its rule allows it: `Allowed`, or `ByMethod` with an ordinal method name of GET, HEAD, PUT or DELETE. Anything else ends at once as a new last `GraphFailure.NotResent`, carrying the status, the attempt count and the server's readable wait. On a 401 every rule except `Never` keeps the landed one refresh and one more send. Timeouts and transport failures were never retried and still are not. The walk passes `ByMethod`. The upload loop is untouched.
- **Size:** 8 paths (3 A, 5 M), all under `src/Datasec.Suite.Graph/` and `tests/Datasec.Suite.Graph.Tests/`. No project, lock or package file. New cells S01 to S08: 28 cases (5 Facts, 3 Theories with 10 + 7 + 6 rows). One landed cell changes by two frozen lines: `EveryMethodIsRetriedAndEachAttemptBuildsItsOwnContent` becomes `AnAllowedPostIsRetried...` with `resend: GraphResend.Allowed`, and every assertion is kept. Ten frozen mutants. A new layer README.
- **PREDICTED:** total 2855 + 28 = 2883, rules 818 + 3 = 821, guards 28 and 29 unchanged, unit floor 117.
- **Effect on the landed callers** (14 `new GraphRequest(HttpMethod.X` lines outside the layer at d483f570, printed by program into `<d>/gen/callers.txt`):
  - Unchanged: the 9 GETs, the 3 walks and the 3 piece uploads.
  - Changed: the 3 `createUploadSession` POSTs (SharePoint, OneDrive, Teams) and the 2 PATCHes (SharePoint column values, CSA store cards). A 429 or 503 on these now ends `NotResent` instead of being sent again.
  - Each module gets a FOR RECORDS line. The owed `Allowed` opt-ins belong to the modules' own lanes.
  - X109's registration submit (not landed) stops re-sending on 429 or 503 when it lands, which closes its R15 for those statuses.
- **The design tension (Q2, STOP-CLASS):** 03:233 E3.3 says a "Graph throttling test (simulated 429 with `Retry-After`) completes without user-visible failure". Under the default, a 429 on a SEND is not sent again, so the app sees `NotResent`. That is a deviation for sends that the design's register would carry, and it needs the product owner's approval before phase 3 exits (OQ-6). The alternative is to treat 429 as a refusal and send it again for every method. The only support for that reading is Microsoft's throttling guidance, which the drafter recalled but did not fetch, so it stays UNMEASURED.

## Facts re-measured (instrument, control)
1. **Origin** (`gh api -X GET`, 12:46:13 and 12:57:30; `<d>/gen/facts.out`):
   - main = `d483f570ae8b0c9dd7cdad4496c054d41e835e1d`, tree `d8abba33...`, 1 parent `ba673425`.
   - Open PRs 0. `matching-refs/heads/b2231` 0. private and push both true.
   - The local checkout is stale (HEAD 6e2629bc, and `cat-file` cannot find d483f570), so everything was read from origin.
2. **BASE push run** (`hosted3.py`, `<d>/gen/hosted-base.out`): `HOSTED d483f570...: PASS` at 2855 / 818 / skipped 4 and 21 / guards 28 and 29 / floor 117. Control at `--total 2856`: FAIL 4, rc 1. This matches the commission's 2855 / 818 / 28 / 29.
3. **Tree:** tarball of d483f570, committed in the scratch repository `<d>/sim`. `HEAD^{tree}` = `d8abba33` equals origin's tree. 818 files.
4. **Graph folders:** 39 files (17 source, 22 tests); no README (the contents API gives 0, with OneDrive control 1). 15 product `.cs` files.
5. **The landed rule's history:**
   - B1832 kit line 71 ("retried, for every method") and its Q5 (default "every method"; alternative GET/HEAD/PUT/DELETE, with E3.3 named as the alternative's cost).
   - Gates B1847 and B1858 never raised it: `grep -c -i -E 'idempot|re-sen|resend|every method'` prints 0 in all four files, while the control `throttl` count in B1847's VERDICT is 11.
   - PR 18, which the commission names, is the Sessions tests' fix (two `tests/Datasec.Suite.Sessions.Tests/` files). It is not a Graph PR. The Graph PRs are 10 and 57 (`commits?path=src/Datasec.Suite.Graph`).
6. **No switch on `GraphFailure`:** `grep -rn 'GraphFailure\.'` over src outside the layer gives 0 (the control inside GraphClient.cs gives 36). No `Enum.GetValues<GraphFailure>` in tests.
7. **Landed cells that touch the rule:**
   - Only `ThrottleTests.cs:82` pins a POST re-send.
   - `RandomConversationTests.cs:34` sends random GET/POST but judges only the end type, leaks and the send bound (read at :130 to :152). It is PREDICTED green, though its seeded stream shifts (D6).
   - App test projects: `grep` for 429/503 outside the Graph tests finds only Server, UniversalPrint and Oxpd2 cells (none through GraphClient). 401 appears only in Entra's two GET cells (E15, E16).
   - X109's AdminApi tests at 7b75c4b6 hold no 401/429/503.
8. **Sibling kits' coupling:** B2227 (X115) and B2229 (X116) both STOP at their rebase if `src/Datasec.Suite.Graph` changed. This is quoted in the kit; B2229 line 165 says the same with `diff --quiet ... src/Datasec.Suite.Graph`. X113 and X114 kits name the Graph folder 0 times.
9. **Design:** E3.3 and E3.4 at 03:233, WP3.8 at 03:310, R15 at 02:967. `idempot|re-?send` occurs 4 times in 02 (all device lines) and 0 times in 03.
10. **Toolchain:** `.tools/dotnet/dotnet --version` 10.0.404, gitleaks 8.30.1, heavy-slots `2\n` with sha256 `53c234e5...`.
11. **Panes and load at 12:57:30:** X113 and X114 live; load `2.96 7.74 9.00`. Slot 1 is held by `B2224_gate | pid 36769` (dead, per the gate's landing form).

## What the drafter RAN on the prototype
- `checks_gr.py` over BASE's index: 4 of 12, every control FIRED. Over the simulated staged tree: 12 of 12.
- `words.py --control`: 13 of 13. `words.py` over added.txt and the commit message: clean (2 files).
- `gitleaks dir` over the prototype: rc 0. Its planted control: rc 1, then quarantined.
- `repo_rules.py` with no supplied-source folder: `RULES: clean (821 files)` and the R5 note.
- The repository's `build/tests`: `Ran 117 tests ... OK`.
- `mutants_c3.py --list`: rc 0, `LIST: 10 mutants, 1 suites, 9 cells`. A bad-row control: `LIST REFUSED: rows mBad`, rc 1.
- `apply` then `undo` of all ten over `<d>/sim`: 10 applied and 10 undone equal, with an empty working diff after.
- **NOT run:** any dotnet job (build, test, mutant run). Every number from a test run is PREDICTED. The frozen mutant texts were checked by reading only (operator precedence and constant or unused warnings), not compiled. Each is written out in full in the kit.

## D-decisions (all Tuesday's as coordinator)
- **D1 (Q1, STOP-CLASS): both the method and the per-request rule.** The method alone would strand the 5 landed POST/PATCH callers. The flag alone would fail open for every new send.
- **D2: the 401 is sent again for every rule except Never.** Grounds: the layer treats a 401 purely as a token refusal (`GraphClient.cs:476` to `:488`, `GraphFailure.cs:6`); RFC 9110 15.5.2 ("not applied"; RELAYED, not fetched); and the project's OXPd 2 device client already does exactly this (its README lines 18 to 20).
- **D3: the new kind `NotResent`, appended last.** Reusing `Throttled` would make Mailflow slice 2's D9 delete the draft of a mail that may have been sent. `NotResent` falls into D9's "any other kind = SendOutcomeUnknown, draft kept".
- **D4:** the walk is `ByMethod`; the upload loop is untouched.
- **D5:** one landed cell, two frozen lines.
- **D6:** the random cell is kept.
- **D7:** a new README.
- **D8:** no build files; CodeQL is not run locally.

## Q-questions for Tuesday (each with its default)
- **Q1 (STOP-CLASS), which requests are safe to send again.** Default **a**: both, `GraphResend` with `ByMethod` as default. Alternatives: **b** the method alone; **c** the flag alone with re-send as the default.
- **Q2 (STOP-CLASS), a 429 on a send against E3.3.** Default **a**: a 429 is handled like a 503, so a POST or PATCH ends `NotResent`. For sends this is an E3.3 deviation needing the product owner's approval before phase 3 exits (OQ-6). Alternatives: **b** a 429 is sent again for every method and only 503 follows the method (rests on unfetched Microsoft guidance; a re-draft); **c** ask the product owner first (a card; hold the lane).
- **Q3, the 401.** Default: sent again unless `Never`. Alternative: not sent again for POST/PATCH under `ByMethod`.
- **Q4, the caller's answer.** Default: `NotResent`. Alternative: `Throttled` with Attempts 1.
- **Q5, the landed cell.** Default: renamed and given `Allowed`. Alternative: keep the name and change the request to a PUT.
- **Q6, gate and timing.** Default: one G1 gate, Opus, READY at Step 0 + 240 and push by Step 0 + 210 (about 37 heavy jobs), pane `Datasec/OXPd2-X117`. Alternative: 300 and 270.
- **Q7, names.** Default: `.tools/b2231-x117`, branch `b2231/x117-graph-no-resend`, `2026-11-29_B2231_X117_*`.
- **Q8, heavy runner.** Default: the counting runner B2172, heavy-slots = 2.
- **Q9, BASE and landing order.** Default: BASE = S2 exactly; not launched beside a live X115 or X116; landed before X115 and X116 launch. Alternative: launch after both have landed.

**Not settled here:** whether E3.3 covers sends; which app lanes give `Allowed`, and when.

## UNMEASURED
- Whether Microsoft Graph ever acts on a request it answers 401, 429 or 503.
- Microsoft's throttling guidance (recalled, not fetched).
- RFC 9110's exact wording (the drafter's reading, not fetched; only section numbers go into code).
- Whether `new HttpMethod("get").Method` keeps the text `get`. This is DERIVED; the kit tells the seat to STOP if S01's `get` row is sent twice.
- Whether a second `createUploadSession` is harmless.
- Every test total and every mutant outcome (PREDICTED).

## Chain inputs (MEASURED LITERALS rule 4)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, stamp slots, heavy-slots | Tuesday's stamp; present |
| 1 | `<src>` (17 files), `<repo>` local values, origin, BASE push run | `<d>/seat-tools` (exists); `<repo>`; GitHub |
| 2 | BASE files; 02, 03 | Step 1 clone; design folder (exists) |
| 3 | C6 and C8 first (red-first build), then C1 to C5 | kit, prototype; Step 1 |
| 4 | pinned tree; C7; `mutants_gr.json` (frozen) | Step 3; `<lane>/gate` from Step 1 |
| 5 | green tree, mutants undone | Step 4 |
| 6 | staged tree; checks, words, commit message | Step 5; Step 1 |
| 7 | commit; `origin/main`; `run_step.py`, `hosted3.py` | Step 7a; the fetch; Step 1 |

## Outside-the-fences disclosure
- **Written:** only the kit, its `.measured`, this report, and scratch under `<d>`. Nothing in the OXPd project, Jira, GitHub, Azure, cards or mail.
- **Scratch repository:** `git init`, `add` and `commit` ran in `<d>/sim`, my own scratch under the TUESDAY tree, with a scratch identity (`-c user.name=drafter -c user.email=drafter@example.test`). That is not a project repository. A hook refused the first attempt because the path was a shell variable; the retry used the literal path in the same scratch.
- **Network:** every read of the project repo or GitHub was a `gh api -X GET` under the project's `GH_CONFIG_DIR`: tarballs of d483f570 and of X109's head 7b75c4b6, commits, PRs, contents, compare, matching-refs, and the BASE check runs and job logs via `hosted3.py`. No other host was contacted; no web fetch.
- **Local programs:** Python ran only over scratch copies: `checks_gr.py`, `words.py`, `repo_rules.py`, the repo's `build/tests` unit tests, `mutants_c3.py` list/apply/undo, and `stamp_check.py`. Plus `gitleaks` over the prototype and a planted control.
- **Not done:** no lock, no dotnet job, no az.
- **Other seats' material read (read only):** the STATUS last lines of X113 and X114 in the project's Briefs folder; kits B2225, B2226, B2227, B2228, B2229, B2215 and B2216, and gate folders B1847, B1858 and B2224. No `decision_queue.sh` call, no ledger, no scoreboard, no WEDNESDAY or FRIDAY tree.
- **Quarantined, not deleted:** earlier sidecars, including one self-referential sidecar built while the claims list sat in the search path; superseded rows and checks outputs; the gitleaks control. All in `<d>/_quarantine/`.
