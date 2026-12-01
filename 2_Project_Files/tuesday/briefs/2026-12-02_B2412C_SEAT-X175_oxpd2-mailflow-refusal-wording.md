From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is commission B2412, lane C: the wording follow-up of the Mailflow library's G2 gate (B2395, pull request 111, squash `300c825a`), its finding F1 only, as ONE comment-and-README commit.** Every file, folder and branch of yours carries `X175`, `x175` or `b2412-x175`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting; **NEVER RUN** = a STOP-severity check nobody has run on a real output of this lane (a failure you can trace to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend). Drafted 2026-12-02 by a read-only drafter (Opus) for Tuesday s357 (commission B2412, lane C); the drafter's `date` before writing printed `Wed  2 Dec 2026 04:21:03 AEDT`. **A WORDING-ONLY lane: one commit on a NEW branch `b2412/x175-mailflow-refusal-wording` cut from `main` (BASE, Stamp S2), replacing TWO landed files whole: `src/Datasec.Suite.Mailflow/MailComposer.cs` (3 lines of its `///` comment) and `src/Datasec.Suite.Mailflow/README.md` (one sentence, 3 lines become 4). No code line, no test file, no csproj, no lock file changes.** **BASE is PREDICTED:** `main` `ccaa11e278bd0f64c3bcbdf6a255edee5a446430` (pull request 117 landed while the drafter worked; read by `gh api -X GET commits/main` at 04:18:56, MEASURED; open pull requests 0); Stamp S2 re-prints it.

## BLUF
1. **The finding (gate B2395 F1, Info, RELAYED; re-read by the drafter at BASE):** the comment above `IsRefusal` (`MailComposer.cs:122-125`) and the README's new-mail-send bullet (`README.md:86-88`) say every final status that is not a success is a refusal. That is not what is built: on the send, a 429 or 503 ends as `NotResent` (`GraphClient.cs:508`) and keeps the draft (cell C17, `ComposeTests.cs:398`), and only the layer's `HttpStatus` kind (`GraphClient.cs:523`: any final status but 401, 429 and 503) and `Unauthorized` (a 401 that stood, `GraphClient.cs:495`) are refusals (`MailComposer.cs:128`).
2. **The change (FROZEN, wording only):** both texts now say "every final status that is not a success and is not a 401, 429 or 503 is a refusal" (the gate's HOW wording, verbatim), and add "as is a 401 that stood" so that the sentence cannot be read as a 401 keeping its draft: a 401 that stood deletes the draft as built (cell C10 row 401, `ComposeTests.cs:249`). The 500/502/504 clause and the "not settled" clause stay word for word. **No code changes** (`x175_commentonly.py` proves it, THE RED PROOF).
3. **No cell (census by program, FACTS 4):** no file under `tests/`, `build/` or `.github/` holds any of the changed sentence's fragments or names the two files; no landed cell reads either text. The behaviour the corrected sentence states is already pinned by landed cells C10, C17 and H04 (RELAYED from gate B2395 and its mutants).
4. **Size (MEASURED on the drafter's rig):** `2 files changed, 7 insertions(+), 6 deletions(-)`. **Predicted hosted head:** every number equal to S2's (no cell, no file added; DERIVED).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2412-x175/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2412/x175-mailflow-refusal-wording` cut at Step 1. Lane folder `<project>/.tools/b2412-x175` (`<lane>`; absent at drafting: a listing of `<project>/.tools/` held 0 names with `x175` or `b2412`, MEASURED). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412C/seat-tools/` (READ and COPY only). **Port block: none** (no rig of this lane binds a port; the Mailflow cells use a fake Graph in process, RELAYED from the README's Limits).

**You do NOT** open, comment on or merge a pull request; push any ref but `b2412/x175-mailflow-refusal-wording`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of a frozen file by hand (only `x175_lane.py` writes them); change any code line of any file; change a test file, a csproj, a `packages.lock.json`, `MailDraft.cs`, `MailComposeException.cs` or any `src/Datasec.Suite.Graph/**` file; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Teams/**` or `tests/Datasec.Suite.Teams.Tests/**` (lane A, seat X173), `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` or `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/**` (lane B, seat X174), `src/Datasec.Suite.Server/**`, `tests/Datasec.Suite.Server.Tests/**`, `src/Datasec.Suite.Adapters.Oxpd1/**`, `contracts/**`, the slnx, the props, `global.json`, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any printer, device, tenant, mailbox or host; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd.

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `grep -n`). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`) and the commission's "Seat runs on Opus". **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, spec-only, docs, ... and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`; the commission names G2 for lane C). **Round count: this lane is new (PRIOR WORK); round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, its last six entries whole. 4. The headers of THE TOOLS (`sed -n 1,40p`), and `x175_lane.py` and `x175_commentonly.py` WHOLE. 5. In `<clone>` at BASE: `src/Datasec.Suite.Mailflow/MailComposer.cs` lines 76 to 130; `src/Datasec.Suite.Mailflow/README.md` lines 77 to 120; `src/Datasec.Suite.Graph/GraphClient.cs` lines 52 to 60 and 460 to 525; `src/Datasec.Suite.Graph/GraphRequest.cs` lines 1 to 30; `tests/Datasec.Suite.Mailflow.Tests/ComposeTests.cs` lines 245 to 270 and 393 to 420; `tests/Datasec.Suite.Mailflow.Tests/MailHygieneTests.cs` lines 135 to 170. 6. The frozen files' diff against BASE (`diff -u`, THE CHANGED FILES), BEFORE Step 3. 7. Gate B2395's verdict (READ ONLY): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2395_verify/VERDICT.md`, its F1 and FOR-RECORDS.
**NOT on your list:** any other kit; any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased)
- **The lane** is the coordinator's: commission B2412, lane C (RELAYED): "F1 (Info) only: the comment at `MailComposer.cs:122-125` and README lines 86-88 (re-read at BASE) say every final non-success status is a refusal, while 401, 429 and 503 keep the draft. Correct both texts to the review's HOW wording; no code change; a cell only if a landed cell pins the comment or README text (census by program)."
- **Gate B2395 F1's HOW** (RELAYED, `VERDICT.md` line 16, MEASURED `grep -n`): "add \"not retried\" to the new sentence, for example \"every final status that is not a success and is not a 401, 429 or 503\". Not blocking, and the code is right."
- **What is built** (MEASURED `grep -n -F` at BASE): `MailComposer.cs:128` `kind is GraphFailure.HttpStatus or GraphFailure.Unauthorized;`; `GraphClient.cs:489` the 401 branch, `:495` a 401 that stands ends `Unauthorized`; `:504` the 429/503 branch, `:508` `NotResent` when the request may not be sent again; `:523` every other final status ends `HttpStatus`; `GraphClient.cs:85` a POST is not sent again after a throttle under the default rule (`GraphRequest.cs:14`, `resend = GraphResend.ByMethod`).
- **Note on the commission's words (DERIVED, for Tuesday; it does not change this lane):** a 401 does NOT keep the draft. A send answered 401 twice ends `Unauthorized`, which `IsRefusal` counts, so its draft is deleted: cell C10's row `401` (`ComposeTests.cs:249`, `:253`) pins that. Only 429 and 503 keep it (cell C17, `ComposeTests.cs:396` to `:398`). The gate's HOW wording names the `HttpStatus` kind exactly; this lane keeps it verbatim and adds "as is a 401 that stood" (D1).
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **Every choice inside this lane (D1 to D4, Q1 to Q6) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1 (Q2): the gate's wording verbatim, plus the 401 clause.** "every final status that is not a success and is not a 401, 429 or 503 is a refusal" (the comment adds the kind's cref, `GraphFailure.HttpStatus`; the README names it `HttpStatus`), then "as is a 401 that stood". The rest of each sentence (500, 502 or 504; RFC 9110 section 15.6; "not settled") is kept word for word.
- **D2 (Q3): no cell, no mutant.** The census (FACTS 4) finds no landed cell that reads either text, so the commission's condition for a cell is not met; no behaviour changes, so no mutant can turn anything red. The red proof is `x175_commentonly.py` (every changed line of a `.cs` file is a `///` line, and the code lines are equal to BASE's), with its planted controls.
- **D3: the files are frozen whole** (two `M` rows of `x175_lane.py`: each BASE blob id is checked before the write), so no seat judgement enters the text.
- **D4 (Q4): a lane of its own** (seat X175), not a commit inside lane A's or B's kit. The commission allows riding when the lane is under a dozen lines (it is: 7 inserted, 6 removed); this kit is ready and disjoint, so the default keeps it separate. Tuesday decides at the stamp.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 2 rows, both `M`, both under `src/Datasec.Suite.Mailflow/`, their bytes equal to their MANIFEST sha256: **`python3 -I '<lane>/gate/x175_lane.py' x175 check '<clone>' <BASE>` prints `CHECK x175: PASS (2 files)`** (MEASURED on the drafter's rig, THE TOOLS), AND `python3 -I '<lane>/gate/x175_commentonly.py' check '<clone>' <BASE>` prints `COMMENT-ONLY: PASS (1 cs files, 6 changed lines, all ///; code lines equal)` (MEASURED on the rig). No file is added, deleted or renamed. At least these shapes break the property: any test path, any code line, any lock file, any csproj, a third file. Any other shape: prove it meets the property or STOP.
| Path | Status | blob at BASE | sha256 of the frozen file |
|---|---|---|---|
| `src/Datasec.Suite.Mailflow/MailComposer.cs` | M | `405321e0664220678ecee7fb57b5d5089b779c08` | `96d6b508cd25073646cfd1d1a2d2ffd757a44a6717f240a2fb1a6aa5a57ca023` |
| `src/Datasec.Suite.Mailflow/README.md` | M | `67832fc954ae33ff2ac4ec1b4ec19f5b8e0e53c1` | `b9a045d809fa6728789caab77894f1ede35741658a39bc76139aecdc92bf3a0e` |

**The BASE blobs are pull request 111's head bytes** (MEASURED: their sha256 at BASE begin `75b2d5e8` and `e3938b27`, the frozen values gate B2395 names for these two files): no change since that landing.
**The partition from both sides** (MEASURED by a program over the recursive tree of `ccaa11e2`, `truncated False`, 972 blobs; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412C/tools/partition.py`, output `partition_out.txt` beside it; each lane's folders read from its landing pull request's file list, as the commission says):
- **Lane C (this seat)** owns `src/Datasec.Suite.Mailflow/` and `tests/Datasec.Suite.Mailflow.Tests/` (from `pulls/111/files`; 19 blobs at BASE); it CHANGES only the two files above.
- **Lane A, seat X173** (from `pulls/112/files`: `src/Datasec.Suite.Teams/`, `tests/Datasec.Suite.Teams.Tests/`): folder overlap 0, blob overlap 0, changed-path overlap 0; control: a planted `src/Datasec.Suite.Teams/Planted.cs` counts 1. **Allowed beside.**
- **Lane B, seat X174** (from `pulls/113/files`: the `Adapters.Oxpd1.Agents` folders and, by that list, a Server path): overlap 0, 0, 0; control: a planted `src/Datasec.Suite.Adapters.Oxpd1.Agents/Planted.cs` counts 1. **Allowed beside.**
- **Pull request 117** (landed as `ccaa11e2`, Server paths only): overlap 0, 0, 0; control 1. **The not-owned set** (Server, Server.Tests, Adapters.Oxpd1, slnx, props, `global.json`, `.github`, `build`, `contracts`, `packaging`, `deploy`): changed paths in it 0 (control: a planted `build/Planted.py` counts 1). Changed lock or project files 0. The program printed `overlaps total: 0`.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx`, `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, any README but `src/Datasec.Suite.Mailflow/README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any test file, any lock file, any csproj, any code line.
- **BASE is `main` as Stamp S2 names it.** At Step 1, the blobs of the two owned files at BASE must equal the OWNED PATHS table's, or STOP (`STOPPED: NEEDS TUESDAY <path> moved`).
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Mailflow/**`, `tests/Datasec.Suite.Mailflow.Tests/**` or `src/Datasec.Suite.Graph/GraphClient.cs` is a STOP (the sentence's facts may have moved). Any other landing (lane A's Teams paths, lane B's Agents paths, Server paths): name it in STATUS and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: `check` and `commentonly check` against the new BASE, Step 3's build again, `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `ccaa11e2`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step (`:49` linux, `dotnet test -c Release --no-build` under a `timeout` bound with diagnostics; `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **The rules job reads EVERY tracked file** (`repo_rules.py` judges `git ls-files`, its docstring line 1, MEASURED), so it judges both changed files whatever their paths; the secret scan reads every commit. **The hosted numbers of BASE `ccaa11e2`: UNMEASURED at drafting** (Stamp S2 gives them). For reference only, `a8a07d6a`'s jobs (RELAYED: `fleet/state/s357/main_a8a07d6a_r2/hosted3.out`, every job `success` on attempt 2; that tool's last line read `FAIL 4` on the attempt numbers): `total: 3932` both legs, `succeeded: 3928` and `3911`, `skipped: 4` and `21`, `GUARD: clean (40 files)` and `(41 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (970 files)`. **Your head's numbers (PREDICTED):** all equal to S2's.

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, 04:15 to 04:19): `commits/main` was `a8a07d6ae524bfa9e234987a8051c14c19929432` at 04:15:08 and `ccaa11e278bd0f64c3bcbdf6a255edee5a446430` at 04:18:56 (pull request 117 merged; `compare/a8a07d6a...ccaa11e2`: ahead 1, 9 files, all under the two Server folders); open pull requests 0; the recursive tree of `ccaa11e2` holds 972 blobs; `matching-refs/heads/b2412` 0 rows; no `.tools/*x175*` folder; pull request 111 merged as `300c825abcbd34640adb65365094582ae95918e7` (head `d16e9d41`), its 4 files under the lane's two folders. Repository `.private` and `.permissions.push` both `true`. The seat id `X175` occurs in 0 of 5277 kit, brief and STATUS files of November and December outside this commission's own files (underscore-aware program; control `X172` in 29).
2. **The two texts at BASE** (MEASURED `grep -n -F` over the tarball of `ccaa11e2`): `MailComposer.cs:122` begins the sentence (`As built, every final status that is`), `:123` to `:125` carry the rest, `:128` the statement; `README.md:86` (`Every final status that is not a success is a refusal here`) to `:88`; the README's first refusal sentence at `:80` to `:81` (`success and is not retried, or no token`) stays. The same imprecise sentence occurs in exactly these 2 files of the tree (MEASURED: a case-insensitive search of the whole tree for `not a success is a refusal` and `not a success is a refusal here` lists `MailComposer.cs:123` and `README.md:86` only; control: the phrase `final status that is not a success` is found in 4 files of `src/Datasec.Suite.Mailflow` and `src/Datasec.Suite.Graph`: `README.md:86` (this lane's sentence) and three already precise, each "and is not retried": `MailComposeException.cs:15`, `GraphFailure.cs:12`, `GraphClient.cs:57`).
3. **The behaviour the sentence states, pinned by landed cells** (MEASURED `grep -n` at `ccaa11e2`): C10 `ComposeTests.cs:253` (rows 400, 401, 403, 404, 500: draft deleted); C17 `ComposeTests.cs:398` (rows 429, 503: draft kept, no DELETE); H04 `MailHygieneTests.cs:144` (rows 408, 409, 412, 502, 504 at `:139` to `:143`: deleted); C13 `ComposeTests.cs:317`. Their mutants ran in pull request 111's lane (RELAYED: gate B2395, `MUTANTS: 7 of 7 MATCH`).
4. **The census (D2)** (MEASURED `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412C/tools/census.py` over the tarball of `ccaa11e2`, output `census_out.txt`): frame 349 files under `tests/`, `build/` and `.github/`; each of six fragments of the changed sentences and the names `Mailflow/README`, `Suite.Mailflow/README`, `MailComposer.cs`: 0 files, but `its draft is deleted`: 1 file, `MailHygieneTests.cs:137`, a test's own `///` summary (not a read of either text); files that read a file AND name both a README and Mailflow: 0. Controls: all 6 fragments found in the two source files (6 of 6); a planted reader line counts 1 on each test. **So no landed cell pins the text: no cell is added.**
5. **The cell counts** (MEASURED, indented pattern; column-1 count 0 in each file): `tests/Datasec.Suite.Mailflow.Tests/` at `ccaa11e2`: `[Fact`+`[Theory` 17 (ComposeTests), 4 (MailHygieneTests), 16 (MailTests), 1 (SkeletonTests); `[InlineData` 44, 20, 54, 0. **This lane changes no test file, so the Mailflow.Tests executable prints the same `Total:` at BASE and at the head** (the number is UNMEASURED locally; Step 1 prints it).
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`). gitleaks `8.30.1` and local CodeQL NOT runnable: RELAYED from kit B2359 FACTS 5. `Directory.Build.props:6` holds `TreatWarningsAsErrors` `true` (MEASURED `grep -n`): a bad cref in the new comment would fail the build, which Step 3's build proves.
7. **The machine at drafting** (MEASURED 04:20): `LC_ALL=C uptime` load averages `1.44 2.13 3.73`; `heavy-slots` holds `2` and a line feed (`od -c`); 747 GiB free (`df -g`).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Pull request 111 (squash `300c825a`), the two texts as landed | the sentence to correct | READ; only the sentence changes, by the frozen files |
| Gate B2395 F1 (HOW) and FOR-RECORDS | the gap and the wording | closed by this lane |
| Kit X172 (B2404) | the form, the lane tool and four tools | `x172_lane.py` reshaped as `x175_lane.py`; four tools byte for byte |
| Kit X169 (B2398) | the red-proof form for a lane whose red cannot come from a cell mutant | reshaped as `x175_commentonly.py` (a proof run, never a commit) |

**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2412` must list no `b2412/x175` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'is not a 401, 429 or 503' HEAD -- src/Datasec.Suite.Mailflow` finds nothing, rc 1 (control: `git grep -c -F 'not a success is a refusal' HEAD -- src/Datasec.Suite.Mailflow` prints 1 for each of the two files).

Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE
**None.** No code line changes; `MailComposer.cs` changes in its `///` comment only.

## THE CHANGED FILES (FROZEN in `<src>/files/x175/src/Datasec.Suite.Mailflow/`)
Each is BASE's blob with edits only (MEASURED `diff -u` at drafting, `frozen.diff` in the drafter's scratch); on the rig `git diff --stat` printed `2 files changed, 7 insertions(+), 6 deletions(-)`:
```
--- MailComposer.cs (BASE)   +++ MailComposer.cs (frozen)
@@ -120,9 +120,9 @@
     /// bound. That Microsoft Graph sends nothing on a refusal status is UNMEASURED. As built, every final status that is
-    /// not a success is a refusal, so a send answered 500, 502 or 504, after which HTTP does not say whether the send
-    /// went (RFC 9110 section 15.6), ends with its draft deleted: that this is the rule wanted for those three is not
-    /// settled.
+    /// not a success and is not a 401, 429 or 503 is a refusal (<see cref="GraphFailure.HttpStatus"/>), as is a 401
+    /// that stood; so a send answered 500, 502 or 504, after which HTTP does not say whether the send went (RFC 9110
+    /// section 15.6), ends with its draft deleted: that this is the rule wanted for those three is not settled.
     /// </summary>
--- README.md (BASE)   +++ README.md (frozen)
@@ -83,9 +83,10 @@
-  own Graph failure is the inner exception. Every final status that is not a success is a refusal here, a 500, 502 or
-  504 among them, after which HTTP does not say whether the send went (RFC 9110 section 15.6): its draft is deleted.
-  That this is the rule wanted for those three is not settled.
+  own Graph failure is the inner exception. As built, every final status that is not a success and is not a 401, 429
+  or 503 is a refusal here (`HttpStatus`), as is a 401 that stood (the "no token" above). So a send answered 500, 502
+  or 504, after which HTTP does not say whether the send went (RFC 9110 section 15.6), has its draft deleted. That
+  this is the rule wanted for those three is not settled.
```
(Context lines shortened here; the frozen files are the authority.) Every changed line is at most 118 characters (MEASURED `awk length`; the neighbours run to 120). Both frozen files hold 0 bytes outside printable ASCII and line feed (MEASURED by the drafter's writer and `words.py`). **No build was run by the drafter (NOT RUN):** the compile (the new cref) is YOUR Step 3; a compile error is `STOPPED: NEEDS TUESDAY <the compiler's line>` (never edit a frozen file). `words.py` over the two frozen files, their added lines and the message printed `WORDS: clean (4 files)` (MEASURED).

## THE RED PROOF (in place of mutants; FROZEN in `x175_commentonly.py`, whose sha256 is in THE TOOLS; never copied into `<clone>`)
A wording lane changes no behaviour, so no cell can be turned red by it and no mutant is frozen (D2). What this lane must prove instead is that its `.cs` change is comment-only, and that the proof can fail:
| Run | Expected | Drafter's run (rig) |
|---|---|---|
| `x175_commentonly.py check '<clone>' <BASE>` after the apply | `COMMENT-ONLY: PASS (1 cs files, 6 changed lines, all ///; code lines equal)` | MEASURED, before and after a rig commit |
| `x175_commentonly.py check` BEFORE the apply (no `.cs` in the diff) | `COMMENT-ONLY: FAIL 1` | MEASURED |
| `x175_commentonly.py control '<clone>' <BASE>` after the apply (two planted code edits, in memory: a statement appended to a code line, a statement line inserted under a `///` line; each must fail both judgements) | `CONTROL FIRED: 4 of 4` | MEASURED |

**The behaviour side is covered by landed cells and their landed mutants** (FACTS 3, RELAYED): this lane neither runs nor changes them; Step 3 and Step 5 run them green.

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) the comment above `IsRefusal` and the README's send bullet state the refusal rule as built: `HttpStatus` (any final status but 401, 429, 503) and a 401 that stood are refusals; a 429 or 503 on the send keeps the draft;
- (P2) the 500/502/504 clause and its "not settled" stay word for word (the open item stays open);
- (P3) no code line, no test, no lock and no file outside THE OWNED PATHS changes.

**At least these shapes;** any other you meet: name it in STATUS with a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) owed item 212 (whether 500, 502 and 504 should keep the draft): a product question, unchanged here;
- (ii) the commission's "401 keeps the draft" wording: not what is built (THE AUTHORITY's note); FOR TUESDAY;
- (iii) gate B2395 F2 and F3 (Info, "HOW: none"): not this lane's;
- (iv) how Microsoft Graph treats any of these statuses: UNMEASURED (the README's Limits say so);
- (v) the 307 and other 3xx answers to a send: unpinned (RELAYED from gate B2395).

**Platform:** no cell is added. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Green on BASE and at the head (Steps 1, 3):** the Mailflow.Tests executable whole `Failed: 0`, its `Total:` equal at BASE and at the head (UNMEASURED number); the whole solution `failed: 0` (Step 5). A red Mailflow cell is a STOP; other reds are judged under Q5.
- **The proof can fail:** THE RED PROOF's planted controls (4 of 4) and its no-`.cs` FAIL; `x175_lane.py`'s controls (THE TOOLS).
- **Selectors: NONE.** Print every run's `Total:` line; a total of 0 is a STOP.

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412C/seat-tools/`. Four programs were copied by the drafter from kit X172's tools (`cp -n`; the same sha256 as those, MEASURED `shasum -a 256`); `x175_lane.py` is kit X172's `x172_lane.py` with its docstring usage lines and MANIFEST changed (MEASURED `diff`: hunks `2,3c2,3`, `5,8c5,8`, `10c10`, `31,33c31,33` only); `x175_commentonly.py`, `files/x175/` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
0db625196a67ecb31d71eae39617c6d93eba0cf45b5fb85c85618505b2ea84e4  x175_lane.py
46bb0fef1d5e4291edb0fa6e16486c6a6996994aeb8ea4902b220d8bc0430127  x175_commentonly.py
c261303d02085a2780727fc11a31f900a1f3d4e240f8263a53b5e535cc2923f0  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`x175_lane.py --self` must print last `SELF: 2 of 2 equal`** (MEASURED). **Each tool's real-input path, as the drafter RAN it** (MEASURED, on a scratch git repository `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2412C/rig` holding BASE's blobs of the two owned files, committed once; log `lane_runs.txt` beside it):
- `x175_lane.py x175 apply ... --dry-run` printed `DRY-RUN x175: 0 would be added, 2 would be replaced`; the apply printed `APPLIED x175: 0 added, 2 replaced, 2 in the manifest`; `check` printed `CHECK x175: PASS (2 files)`, before and after a rig commit; `check-range` of the rig's BASE against that commit printed `CHECK x175: PASS (2 files)`.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK x175: FAIL 2`; a second `apply` printed `APPLY x175: REFUSED 3`; `check-range` of BASE against BASE printed `CHECK x175: FAIL 2`.
- `x175_commentonly.py`: THE RED PROOF's three rows, as listed there.
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit X169's and X172's lanes (RELAYED).
- **The working-directory form:** every tool takes ABSOLUTE paths; the only relative paths are the ones `heavy.py` hands to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, which for EVERY job of this lane is `<clone>`.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-02_B2412C_X175_STATUS.md`.
   - FIRST line `PROGRESS B2412C-X175: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-02_B2412C_X175_oxpd2-mailflow-refusal-wording.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 150 minutes; the branch push by Step 0 + 120, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step, **its clock printed by `date` in the same command that writes it.** STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup:**
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `x175_lane.py --self`: `SELF: 2 of 2 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`, or STOP.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The blobs of the two owned files at BASE must equal the OWNED PATHS table's, or STOP.**
   - `switch -c b2412/x175-mailflow-refusal-wording`.
   - **BASE's hosted run:** S2 names it; run your own `hosted3.py` only if S2's BASE differs.
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the Mailflow.Tests executable whole (`<clone>/tests/Datasec.Suite.Mailflow.Tests/bin/Release/net10.0/Datasec.Suite.Mailflow.Tests -noColor`; print its `Total:` and `Failed:`).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK x175: PASS (2 files)`; `COMMENT-ONLY: PASS (1 cs files, 6 changed lines, all ///; code lines equal)`; the Mailflow.Tests `Total:` equal to BASE's with `Failed: 0`; `failed: 0`; `RULES: clean (<S2's rules> files)`; `HOSTED <sha40>: PASS` with every number S2's.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 5 to 7). Write `<lane>/scratch/reading.md`: each FACTS-2 and FACTS-3 pointer and THE AUTHORITY's `GraphClient.cs` lines at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); the `ci.yml` lines. **If the source differs from this kit (for example, a 401 that stands no longer ends `Unauthorized`), STOP: the frozen sentence would then be wrong** (`STOPPED: NEEDS TUESDAY <the line>`).
3. **APPLY AND GREEN AT THE HEAD.**
   - `x175_lane.py x175 apply '<clone>' --dry-run`: last line `DRY-RUN x175: 0 would be added, 2 would be replaced`.
   - `x175_lane.py x175 apply '<clone>'`: last line `APPLIED x175: 0 added, 2 replaced, 2 in the manifest`.
   - `git diff --stat` prints `2 files changed, 7 insertions(+), 6 deletions(-)`; `git status --porcelain` lists exactly the two `M` rows.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`: this is the compile of the new cref). The Mailflow.Tests executable whole: `Failed: 0`, `Total:` equal to Step 1's.
4. **THE RED PROOF:** `x175_commentonly.py check '<clone>' <BASE>` (last line as THE RED PROOF's first row) and `x175_commentonly.py control '<clone>' <BASE>` (last line `CONTROL FIRED: 4 of 4`). Copy both whole into STATUS. A FAIL or fewer than 4 FIRED is a STOP.
5. **THE CHAIN as the runner runs it** (kit X172 Step 5's form):
   - `git add` of exactly the two MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 2 `M` rows.
   - The locked restore with `CI=true`, every lock file equal to its blob at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0` (ONE background call, `TIMEOUT=1800`); the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines; they must equal S2's counts (DERIVED: no file is added).
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules> files)`.
6. **CHECKS before the commit:**
   - (1) `x175_lane.py x175 check '<clone>' <BASE>`: `CHECK x175: PASS (2 files)` (re-fire one control: `x175 check-range '<clone>' <BASE> <BASE>` must print `CHECK x175: FAIL 2`); `x175_commentonly.py check` once more, PASS.
   - (2) `/usr/bin/grep -c -F 'is not a 401, 429 or 503' '<clone>/src/Datasec.Suite.Mailflow/MailComposer.cs'` prints 1, and the same over `README.md` prints 0 (its line breaks before `429`; the README is checked by its sha256 in (1)); control: the same count over BASE's blob of `MailComposer.cs` by `git show <BASE>:<path>` prints 0.
   - (3) `words.py` over the two changed files, the added lines of `git diff <BASE>` and the commit message: `WORDS: clean (4 files)`.
   - (4) B-number (`B2[0-9]{3}`) and seat id (`X1[0-9]{2}`) counts 0 over the added lines and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2412_` and `_X175_` FIRE (the drafter's run: 0, 0, control 2, MEASURED).
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit X172 Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; its subject is 189 characters, MEASURED `len`). Its text, whole:
     ```
Mailflow library: the refusal sentence of the composer's comment and the README names the final statuses it covers (not a 401, 429 or 503; a 401 that stood is a refusal too); no code change

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE new row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2412/x175-mailflow-refusal-wording` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with every S2 number unchanged, last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER** (kit B2259 Step 8): at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-02_B2412C_X175_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2412C-X175: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | GREEN AT THE HEAD | THE CHANGED FILES (each changed line by `grep -n`) | THE RED PROOF | THE REQUIRED SECTION | OUTSIDE THE FRAME | PRE-EXISTING REDS (owed items 247 and 204) | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2412C-X175: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2412C-X175: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (four programs, `x175_lane.py`, `x175_commentonly.py`, `files/x175/`, `message.txt`, `heavy.py`); the origin; S2's numbers and blobs | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the gate verdict | Step 1's clone; the briefs folder |
| 3 | the clone restored and built; `x175_lane.py` | Step 1 |
| 4 | the applied tree; `x175_commentonly.py` | Steps 3, 1 |
| 5 | the green applied tree | Steps 3, 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1 |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Mailflow library: the comment above the refusal rule and the README's send bullet now state the rule as built: a final status that is not a success and is not a 401, 429 or 503 is a refusal, as is a 401 that stood; a 429 or 503 on the send keeps the draft. No code changed. The rule for a send answered 500, 502 or 504 is still marked not settled (owed item 212 stays open).

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (2 files, 13 changed lines) and the two `x175_commentonly.py` lines, and `x175_lane.py check`'s line. Ask:
  - whether the new sentence matches `IsRefusal` and `GraphClient.cs`'s 401, 429/503 and final branches at the head, for the send (a POST under the default rule);
  - whether any code line, test, lock or other file changed;
  - whether the 500/502/504 and "not settled" clauses are unchanged.

  Plus the hosted run on both legs. CodeQL: the pull request's own run.
- **Landing order:** no shared path with lanes A and B or any open pull request; lands alone, in any order after BASE.
- **The commission's "401 keeps the draft"** is not what is built (THE AUTHORITY's note): nothing to do in this lane; Tuesday may wish to correct the record of gate B2395 F1 if it was carried in that form.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/x175_lane.py`, `<src>/x175_commentonly.py` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's blobs differ from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X175` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2412/x175*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY`), with its names changed to `<lane>` and `'B2412C seat X175'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>`;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 90 in all (about 10 jobs, DERIVED: Step 1 3, Step 3 2, Step 5 5);
- one simple command per shell call;
- a long run (the whole solution, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No mailbox, tenant or real send.** **No history.md entry, even at wrap: STATUS only.** **Every WORKING clock from `date` in the same command.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte is never changed by you.** **No invented fact:** every statement about Microsoft Graph, HTTP or .NET carries its source or UNMEASURED. Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant.**

## HOLDS
- No path outside the property. No file added, deleted or renamed. No code line changed. No test file changed.
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`. No change to `FLOOR`.**
- No download, `sudo`, `brew` or `apt-get`. **No selector: every run that counts for READY is the executable whole or the whole solution.** No git identity override.
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word.**
- **No history.md entry, even at wrap: STATUS only.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: the seat's model and gate.** Default: Opus (project `CLAUDE.md:7`; the commission), ONE G2 gate, round 1 of 2. Alternative: no gate (G3; a wording change of 13 lines); cost: nobody checks the sentence against the code at the head.
- **Q2: the wording (D1).** Default: the gate's HOW wording verbatim plus "as is a 401 that stood". Alternatives: (a) the HOW wording alone; cost: the sentence can be read as a 401 keeping its draft, which cell C10 row 401 contradicts; (b) the commission's "401, 429 and 503 keep the draft"; cost: wrong as built (`GraphClient.cs:495`, `MailComposer.cs:128`, C10 row 401).
- **Q3: no cell, no mutant (D2).** Default: none, by the census (FACTS 4); the comment-only proof stands in. Alternative: a cell that reads the README sentence; cost: a test that pins prose, which no landed cell does.
- **Q4: a lane of its own (D4).** Default: seat X175 on this kit. Alternative: ride inside lane A's or B's kit as a separate commit (the two files, `x175_lane.py` and `x175_commentonly.py` added to that kit by an addendum); saves one clone, one build chain and one hosted run; cost: that kit's gate must also read the Mailflow sentence, and an addendum to a kit stamped by another drafter. The folders stay disjoint either way.
- **Q5: a red of ANOTHER cell in a LOCAL whole run (Steps 1, 3, 5).** Default (kit X172's ANSWER-1 rule, as the commission amends it): RECORDED under `PRE-EXISTING REDS`, with the cell, the message line verbatim, the run label, load1 and a clock printed by `date` in the same command, never a STOP alone, for these two classes: **(247)** a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; **(204)** a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch. **A 204-class red is NEWS now** (pull request 116 landed the clock seam meant to end it): record it, name it under FOR TUESDAY, and go on. ANY red in `Datasec.Suite.Mailflow.Tests`, and any other red: a STOP. On the HOSTED run every red is a STOP. Never re-run to clear a red. Alternative: every red is a STOP.
- **Q6: names and window.** Default: `X175`, `b2412-x175`, `b2412/x175-mailflow-refusal-wording`, pane `Datasec/OXPd2-X175`; READY at Step 0 + 150, push by Step 0 + 120. It may run beside X173 and X174 (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Owed item 212 (the 500/502/504 rule): unchanged; a product question.
2. Whether this lane rides inside lane A's or B's kit (Q4).

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 04:26 AEDT 2026-12-02 by Tuesday s357. Kit read whole by the Read tool (one call, 289 lines). Re-printed at BASE ccaa11e2 by gh api -X GET contents (raw): MailComposer.cs 120-128 (the sentence 122-125 and `kind is GraphFailure.HttpStatus or GraphFailure.Unauthorized;` at 128); GraphClient.cs 489-496 (a second 401 throws GraphFailure.Unauthorized), 504-509 (429 or 503 throws GraphFailure.NotResent when not resendable), 520-524 (`throw Fail(GraphFailure.HttpStatus, ...)`); ComposeTests.cs 245-254 (C10 InlineData 400, 401, 403, 404, 500: a refused send deletes its draft) and 393-399 (C17 rows 429, 503 keep it); README.md 84-88. Every behaviour sentence of THE AUTHORITY and BLUF 1-2 matches. stamp_check.py rc 0 (79 claims, 79 measured). Tool sha256 re-printed equal for x175_lane.py, x175_commentonly.py, message.txt. The commission's '401 keeps the draft' was Tuesday's error; the kit's correction is accepted.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards); the blob ids of the two owned files; open pull requests; `matching-refs/heads/b2412`; the FACTS-2 pointers re-printed at BASE): main ccaa11e278bd0f64c3bcbdf6a255edee5a446430 (gh api -X GET commits/main, re-read at the stamp). Hosted numbers (fleet/state/s357/main_ccaa11e2/hosted3.out, `HOSTED ccaa11e2...: PASS`, hosted rc=0, attempt 1): --total 3956 (both legs) --rules 972 --skipped-linux 4 --skipped-windows 21 --unit 121 --floor 121 --guard-linux 40 --guard-windows 41. Blobs at BASE: MailComposer.cs 405321e0664220678ecee7fb57b5d5089b779c08, README.md 67832fc954ae33ff2ac4ec1b4ec19f5b8e0e53c1 (both equal the OWNED PATHS table). Open pull requests 0. matching-refs/heads/b2412: 0. FACTS-2 pointers as in S1.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one: X173 and X174 by name; `<lane>` absent; `heavy-slots`): Panes (tmux list-panes -a with @cockpit_name): %0 tuesday, %375 and %376 unnamed; no Datasec/OXPd2 pane live. X173 (Datasec/OXPd2-X173) and X174 (Datasec/OXPd2-X174) MAY run beside this seat (disjoint folders, kit's partition). <lane> absent (no .tools/*x175* match). heavy-slots holds `2` and a line feed (od -c).
- (S4) Q-ANSWERS (Q1 to Q6): Q1 default (Opus, one G2 gate, round 1 of 2). Q2 default (the gate's HOW wording verbatim plus 'as is a 401 that stood'; source read above). Q3 default (no cell, no mutant; the comment-only proof). Q4 default (its own seat X175). Q5 default as written (247 and 204 classes recorded; a 204-class red is NEWS; any Mailflow red or other red a STOP; any hosted red a STOP). Q6 default.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): Launch now through launch_when_cool.sh (load1 2.67 at the stamp, uptime); no live OXPd seat beside it yet; X173 and X174 may join later. Window until 09:00 AEDT 2026-12-02.
- (S6) PORT BLOCK AND MODEL RECEIPT (none; level; both variables inside the quotes): No port block. model: claude-opus-5-5 -- project CLAUDE.md:7 Opus row -- P1 OXPd -- gauge 7d:14% (statusline at boot). BRIEF_SEAT_LEVEL=opus and CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude inside the quotes of the launch line.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 150; push by Step 0 + 120; hard stop Step 0 + 180): Absolute latest start 09:00 AEDT 2026-12-02. READY = Step 0 + 150 minutes; push by Step 0 + 120; hard stop Step 0 + 180.
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit X172's S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28 (runner v3, copied by Tuesday with cp -n from fleet/state/s356/d2404/seat-tools/heavy.py into <src>/heavy.py and re-hashed there).

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X175 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2412C_SEAT-X175_oxpd2-mailflow-refusal-wording.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X175` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-02_B2412C_X175_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s357 04:26 AEDT 2026-12-02
