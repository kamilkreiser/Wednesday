From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane B of commission B2390 (the next startable OXPd lanes after wave B2388: the Mailflow library's hygiene); lane A (the card path, seat X166), lane C (the Teams library, seat X168), lane D (records, seat R371) and every seat of wave B2388 (X162, X163, X164, X165, R370) are NOT yours.** Every file, folder and branch of yours carries `X167`, `x167` or `b2390-x167`; any `.tools/b*` folder, branch, STATUS or `owner.txt` without it is NOT yours: read it as a claim only, never write it, never break its lock. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone in your setting. Drafted 2026-12-01 by a read-only drafter (Sonnet) for Tuesday s355 (commission B2390, lane B); the drafter's last `date` before writing printed `Tue 1 Dec 2026 18:49:20 AEDT`. **A CODE-AND-TEST lane in one library: one commit on a NEW branch `b2390/x167-mailflow-hygiene` cut from `main` (BASE, Stamp S2): ONE new test file (4 cells, 21 test rows) in `tests/Datasec.Suite.Mailflow.Tests/` and three edits in `src/Datasec.Suite.Mailflow/` (`MailDraft.cs`: the constructor reads each address list once and a lone surrogate is refused; `MailComposer.cs`: one XML comment; `README.md`: three paragraphs). No public member is added, removed or renamed; no signature changes.** **BASE is PREDICTED:** `main` `21764321695af27d50539d0b32dceed20dce7e28` (PR 106 squash), read by `gh api -X GET commits/main` at drafting (MEASURED, the drafter's own command, `Tue 1 Dec 2026 18:49:20 AEDT`; open pull requests 0); Stamp S2 re-prints it.

## BLUF
1. **Two behaviour fixes and one honest marking, all inside the Mailflow library, each with a cell and a mutant.**
   - **Owed item 210 (fix):** `MailDraft`'s constructor checked the caller's address lists through `Count` and one enumeration, then copied them with a second one. It now takes ONE copy of each list first (`Snapshot`) and every check and the kept lists are of that copy. Cell H01 (6 rows): a list that reads differently from its second enumeration on (a line feed on the address, or 60 addresses) changes nothing; the list is enumerated exactly once and the draft and its create request hold the first read.
   - **Owed item 211 (fix):** a lone surrogate in a subject or a body passed the text check and was sent as U+FFFD. It is now refused like a control character (`ArgumentException`, the argument's name). Cell H02 (9 rows) pins nine refused shapes; cell H03 pins that a whole pair is taken, at the start of a text and at its end, and reaches the request as written.
   - **Owed item 212 (NOT a rule change; marked and pinned):** the rule as built (a send answered with any final non-success status deletes its draft, a 500, 502 or 504 among them) is NOT changed, because the item itself says the choice is the product owner's before phase 3 exits and cell C10 (landed) pins the 500 row. The comment of `IsRefusal` and the README say so, and cell H04 (5 rows: 408, 409, 412, 502, 504) pins what is built. See Q2.
2. **The product owner's answer 11 (plain text) needs NO new cell and no code change:** the body is already sent as `contentType` `Text` (`MailComposer.cs:136`) and landed cells C01 and C03 pin it. This lane proves that with ONE mutant (`mBodyNotText`: the word changed to `html`; expected red C01 and C03) and marks the README's limit line (the shipped app's body form is UNMEASURED). The answer says the plain text is "recorded as a deviation": **the project's deviation register draft holds no row for it** (MEASURED, see FACTS 7): that is a records matter, not this lane's (Q4).
3. **Seven frozen mutants** (one edit each, undone by the tool) and the one-command tools of kits B2374B and B2388B (`mutants_c3.py`, `hosted3.py`, `words.py`, `clone.py`, `run_step.py`, byte for byte) plus `mailflow_lane.py` (kit X163's `onedrive_lane.py` shape: 3 `M` rows and 1 `A` row).
4. **Predicted hosted head:** total 3788 (main's 3767 + 21), rules 949 (948 + 1 new tracked file), everything else equal to BASE's (DERIVED; the drafter ran no build, see NOT RUN). The Mailflow test executable: `Total: 118` at BASE, `Total: 139` at your head (DERIVED, FACTS 5).
5. **Nothing here needs a licence decision** (the HTML body, the sanitiser and the print converter are NOT built here; commission B2390 and plan B2156 D8).

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY** (stale; read the origin). **Your clone: `<project>/.tools/b2390-x167/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`, branch `b2390/x167-mailflow-hygiene` cut at Step 1. Lane folder `<project>/.tools/b2390-x167` (`<lane>`; absent at drafting: `ls '<project>/.tools/'` printed no name holding `x167`, control: 6 names hold `x16` and a digit, MEASURED). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390B/seat-tools/` (READ and COPY only). `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390B/` (the drafter's scratch, READ only: `owned_blobs.txt`, `disjoint_out.txt`, `facts.out`, `port_check.py`). **Port block: none.** No cell binds a socket: the fake handler answers in process (MEASURED `grep -n -F` at `ComposeFakes.cs:12`: "no network, no socket").

**You do NOT** open, comment on or merge a pull request; push any ref but `b2390/x167-mailflow-hygiene`; push to `main`; force-push (no `--force`, no +, no `--force-with-lease`); amend, reset or rebase a PUSHED commit; change a repository or organisation setting; call Jira; write any file of `<repo>` or of any `<project>/.tools/b*/**` but `<lane>`; write `heavy-slots` or a lock folder but through the runner; change ANY path outside THE OWNED PATHS; write any byte of the four frozen files by hand (only `mailflow_lane.py` writes them; only `mutants_c3.py` edits a product file for a mutant and undoes it); change a landed test file (`ComposeTests.cs`, `ComposeFakes.cs`, `MailTests.cs`, `MailFakes.cs`, `SkeletonTests.cs`), a csproj or a lock file; add a package, a `ProjectReference` or a project; touch `src/Datasec.Suite.Graph/**` (the layer's status rule is read, never changed), any other file of `src/Datasec.Suite.Mailflow/` (`MailReader.cs`, `MailComposeException.cs`, `MailMessageSummary.cs`, `MailPage.cs`, `MailReadException.cs`, `AssemblyMarker.cs`, the csproj, the lock file), `src/Datasec.Suite.Panel/**` (its Mailflow README names the library, and is not yours), `src/Datasec.Suite.Server/**` and `tests/Datasec.Suite.Server.Tests/**` (seat X162), `src/Datasec.Suite.Teams/**` (lane C), `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` (seats X163 and X166), `contracts/**`, the slnx, the props, `.github/**`, `build/**`, `packaging/**`, `deploy/**`; connect to any tenant, mailbox, host or device; read anything under `Source_Documents/`, any key folder, the NAS library, `<project>/4_Credentials/.env` or a sibling project; write the project's records; message a human. **No az, no docker, no ssh** beyond what `git` runs for the origin. **No HTTP to any host**, but `gh api -X GET` under the project `GH_CONFIG_DIR` and `git` clone, fetch and push to the origin. Never delete (quarantine to `<lane>/_quarantine/`). Never type cd. **Every name, address and id in the cells is SYNTHETIC (hosts under `example.test`).** **No mail is sent: a send in a cell is only a request the fake records.**

model: **claude-opus-5-5** (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json` line 17, MEASURED `sed -n 17p`; the Sonnet id is `claude-sonnet-5-5` at line 23). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (MEASURED `sed -n 7p`); the commission's "(Sonnet)" beside this lane is read as the DRAFTER's model, and its own line says "The seat runs on Opus" (RELAYED). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE gate, G2** (`fleet/specs/model-routing.md:109`, row G2 "tests-only, spec-only, docs, config/CI, tooling, and follow-ups whose mechanism a prior gate already measured", MEASURED `grep -n -i`: the three behaviour changes are the follow-ups of a gate that measured them, owed items 210 to 212; the draft's checks guard what is sent to Microsoft Graph and hold no sign-in surface) (Q3). **Round count: this lane is new (PRIOR WORK); this is round 1 of 2.**

## READ WHOLE, BEFORE STEP 1 (long files in pages of at most 100 lines)
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`. 3. `<project>/1_Project_Definition/CLARIFICATIONS.md`, at least its last six entries whole and entry C-143 (line 1986) whole. 4. `<project>/BACKLOG.md` items 210, 211, 212 and 213 whole (lines 1575 to 1603 at drafting). 5. The headers of THE TOOLS (`sed -n 1,40p`), and `mailflow_lane.py` WHOLE. 6. In `<clone>` at BASE, whole: every file of `src/Datasec.Suite.Mailflow/` (`MailDraft.cs`, `MailComposer.cs`, `MailComposeException.cs`, `MailReader.cs` lines 1 to 80 and `IsMailId`, `README.md`, the csproj); `tests/Datasec.Suite.Mailflow.Tests/ComposeTests.cs`, `ComposeFakes.cs`, `MailFakes.cs` (the `MailSynthetic`, `MailTokens` and `MailGuard` types); `src/Datasec.Suite.Graph/GraphClient.cs` lines 440 to 530 (the status rule the refusal reads; READ ONLY). 7. The four frozen files (`<lane>/gate/files/mf/**`), whole, BEFORE Step 3. 8. The forms (READ ONLY, for the mechanics of Steps 1, 5 and 7 and the HEAVY section): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2388B_SEAT-X163_oxpd2-onedrive-cut-cells-agents-wording.md` and `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2374B_SEAT-X158_oxpd2-panel-page-cells.md`.
**NOT on your list:** any other seat's STATUS; any other lane's branch or clone; the NAS library.

## THE AUTHORITY (quoted, never paraphrased; each line printed by a program from its source at drafting)
- **The lane and every default** are the coordinator's: commission B2390 lane B (RELAYED): "the project's owed items 210, 211 and 212 and the product owner's answer 11 on plain text ... Nothing that needs a licence decision (the converter, B2156 D8)."
- **Owed item 210** (`BACKLOG.md:1575`, MEASURED), whole title and its two lines that decide the lane:
  > 210. - [ ] Mailflow library: the draft's constructor checks the caller's address lists and then copies them again, so a list that reads differently the second time puts addresses the module refuses into the create request
  >     - Where: `src/Datasec.Suite.Mailflow/MailDraft.cs:45` (the count), `:51` (the check of each address) and `:74` to `:76` (the copies), at main 07afc5fc, by this pass's read
  >     - Symptom: Measured by the reader of the review of pull request 82 with a probe (a list whose first enumeration yields one good address and whose later ones yield another value; macOS arm64, relayed): a draft was made each time and its create sent ONE request carrying the unchecked value, an address ending in a line feed, a name form with the address in angle brackets, or 60 addresses against the bound of 50; the same holds for a list another thread changes while the constructor runs. Graded Minor, not blocking: the lists come from the in-process caller, the panel lane, not built yet, and the Graph layer still pins the origin, the token and the path
  >     - Why deferred: owed to the Mailflow module's next slice, before any panel caller exists: copy each list first, then check and count the copies and keep them, with a C04 row on a list that changes after one read; this item stays open until that lands
  >     - Source: the reader of the review of pull request 82, 2026-11-29 (gate G1, round 1 of 2 of its lane, GO WITH FINDINGS at 4ecaf23): its finding F1 (Minor)
  >     - Jira: none (searched before filing: `MailDraft` in 0 issues of Jira OXPD2, by this pass)
  >     - Discovered: 2026-11-29 by the reader of the review of the Mailflow library's second slice
- **Owed item 211** (`BACKLOG.md:1582`, MEASURED):
  > 211. - [ ] Mailflow library: a lone surrogate in a draft's subject or body passes the text check and is sent as the replacement character, so the draft Graph would store differs from the draft the caller made
  >     - Where: the text check at `src/Datasec.Suite.Mailflow/MailDraft.cs:114` to `:126`, at main 07afc5fc, by this pass's read
  >     - Symptom: Measured by the reader of the review of pull request 82 with a probe (macOS arm64, relayed): a subject holding a lone high surrogate or a body holding a lone low surrogate is taken, the platform's JSON writer does not throw, the request leaves and its JSON holds the replacement character U+FFFD in place of the surrogate; the check refuses only characters below U+0020 and U+007F. The characters U+2028, U+0085 and U+202E are taken and sent escaped, the kit's named shape (Info). Graded Minor, not blocking
  >     - Why deferred: owed to the Mailflow module's next slice: refuse a surrogate that is not part of a pair, as a control character is refused, with C04 rows for a high and a low surrogate; this item stays open until that lands
  >     - Source: the reader of the review of pull request 82, 2026-11-29 (gate G1, round 1 of 2 of its lane, GO WITH FINDINGS at 4ecaf23): its finding F2 (Minor)
  >     - Jira: none (searched before filing: `MailComposer` in 0 issues of Jira OXPD2, by this pass)
  >     - Discovered: 2026-11-29 by the reader of the review of the Mailflow library's second slice
- **Owed item 212** (`BACKLOG.md:1589`, MEASURED):
  > 212. - [ ] Mailflow library: the plan's exit E3.4 (a send failure after the draft is made leaves no draft) is built with a deviation, the draft kept after a send that may have gone, and a send answered 500, 502 or 504 deletes its draft although such a send may have gone; neither is in the deviation register or approved
  >     - Where: the refusal rule at `src/Datasec.Suite.Mailflow/MailComposer.cs:124` to `:125` (a status failure or no token), against the plan's exit E3.4 (`1_Project_Definition/Design/03_plan-of-attack-and-build.md` line 233), at main 07afc5fc, by this pass's read
  >     - Symptom: As built under the coordinator's choice at the kit's stamp (relayed): the draft is deleted after a refused send, a final status that is not a success and is not sent again, or no token; it is kept after a send that may have gone (not sent again after a 429 or a 503, a time-out, a failure below HTTP, or an answer over the body bound), each ending as an outcome unknown that says the mail may have been sent. Measured by the reader of the review of pull request 82 with probes and cells (macOS arm64, relayed): the code does exactly this; and a send answered 500, 502 or 504 (and 408, 409, 412 or 307) ends with its draft deleted after ONE delete, although HTTP does not say whether a 500, 502 or 504 send went (RFC 9110 section 15.6, the reader's citation), so under the rule as built a deleted draft can follow a mail that went. The choice is built on his tap of no duplicates (C-125), its context and not its approval. Graded Minor as a question for the deviation line, not a build defect
  >     - Why deferred: owed to the deviation register (a row for E3.4 as built, with the 5xx case, under OQ-6) and to his approval before phase 3 exits, the coordinator's to bring to him; the alternative for a later slice reads 500, 502 and 504 as outcome unknown; this item stays open until the row is approved or the rule changes
  >     - Source: the kit's record and the reader's record of the review of pull request 82, 2026-11-29 (gate G1, round 1 of 2 of its lane, GO WITH FINDINGS at 4ecaf23): its notes for the records (the E3.4 deviation line), its finding F3 (Minor) and its Info I1
  >     - Jira: none (searched before filing: `SendRefusedDraftDeleted` in 0 issues of Jira OXPD2, by this pass)
  >     - Discovered: 2026-11-29 by the kit of the Mailflow library's second slice and the reader of its review
- **The product owner's answer 11** (`CLARIFICATIONS.md:2022`, inside entry C-143 which starts at line 1986; his tap of 2026-11-30, MEASURED `grep -n -F`), verbatim:
  > 11, Mail body: plain or rich text: plain text, recorded as a deviation until the Workpath team says what the shipped app sends.
  Read, for item 212, with entry C-125 (line 1756) on the same send (RELAYED, its reading: the exit reads "a throttled send surfaces a retry-able failure", so that a 429 never makes a duplicate).
- **The module's own rules** (`src/Datasec.Suite.Mailflow/README.md`, MEASURED): its Rules section (`:40`) holds "A draft (`MailDraft`) is checked when it is made, so nothing is ever sent for a draft that breaks a rule" and the new-mail send bullet; its Limits section holds (`:116`) "The body is plain text only". `MailDraft.cs:9` and `:10` "A draft that breaks a rule is never made, so no request is ever sent for it."
- **Landing rule** (`<project>/CLAUDE.md:82`, MEASURED `grep -n -i squash`): Tuesday lands by SQUASH, pinned to the reviewed head. Seats push a branch only.
- **No invented facts; no tool download** (`<project>/CLAUDE.md`, RELAYED). **Every choice inside this lane (D1 to D8, Q1 to Q7) is Tuesday's as coordinator, none the product owner's.**

## THE DECISIONS OF THIS COMMIT (each Tuesday's default; each a Question at the stamp)
- **D1: one copy per list, taken first (item 210).** A private `Snapshot` (one `foreach` into a new `List<string>`) runs on each of the three lists straight after the null checks; the count rule, the duplicate and address rules and `To`, `Cc` and `Bcc` all use the copies. The public properties keep their type (`IReadOnlyList<string>`) and are built from the copies with the collection expression the file already used, so they stay the compiler's read-only wrapper. Order of the throws is unchanged: null arguments first (`ArgumentNullException`), then the empty To, the total bound, each address, the subject, the body; every other throw is the exact type `ArgumentException` as before.
- **D2: the surrogate rule is per code unit and stateless (item 211).** `IsLoneSurrogate(text, index)`: a high surrogate whose next unit is not a low one, or a low surrogate whose previous unit is not a high one. Both the subject and the body use it (one `IsText`), and the lengths still count UTF-16 units as before (`Length`). A whole pair is taken (the replacement character the item measured appears only for a lone half).
- **D3: item 212 is marked, not changed (Q2).** The rule as built stays; `IsRefusal`'s comment and the README say what the item says (a 500, 502 or 504 send ends with its draft deleted though HTTP does not say whether such a send went, RFC 9110 section 15.6, the item's own citation, RELAYED) and that the rule for those three is not settled; cell H04 pins the five statuses the layer sends through the same branch (408, 409, 412, 502, 504; the 500 is C10's). **The item's 307 is NOT pinned** (the layer's reading of a 3xx answer is UNMEASURED here; OUTSIDE THE FRAME).
- **D4: answer 11 has no code change (Q4).** Proved by mutant `mBodyNotText`; the README's limit line marks the shipped app's body form UNMEASURED.
- **D5: a new test file, a new class `MailHygieneTests` (cells `H01` to `H04`), and one helper type `ChangingList` in the same file; no landed test line changes.**
- **D6: the four files are frozen whole** (`M` rows of `mailflow_lane.py`: the BASE blob id is checked before the write), so no seat judgement enters the code, the comments or the README.
- **D7: no new public member, no `InternalsVisibleTo` change, no csproj or lock change.** `Snapshot` and `IsLoneSurrogate` are private static.
- **D8: the cells use the landed rig only** (`ComposeRig`, `ComposeSynthetic`, `MailSynthetic`, `MailGuard`); no landed helper changes.

## THE OWNED PATHS (closed list, by PROPERTY first; the PARTITION from both sides)
**The property.** In `<clone>`, the diff `BASE..HEAD` (`git diff --name-status --no-renames`) holds exactly 4 rows: 3 `M` and 1 `A`, every path one of `mailflow_lane.py`'s MANIFEST paths and every byte equal to its MANIFEST sha256: **`python3 -I '<lane>/gate/mailflow_lane.py' mf check '<clone>' <BASE>` prints `CHECK mf: PASS (4 files)`** (MEASURED on the drafter's rig, see THE TOOLS). No file is deleted or renamed; no project file, lock file or shared file changes. All four paths lie inside the two folders of plan B2388D row 5 (`src/Datasec.Suite.Mailflow/**` and `tests/Datasec.Suite.Mailflow.Tests/**`).
| Path | Status | What | sha256 of the frozen file |
|---|---|---|---|
| `src/Datasec.Suite.Mailflow/MailComposer.cs` | M | the comment of `IsRefusal` (no statement changes) (blob at BASE `d5b4704a732fce6de06882aa1960a2576bebe2ab`) | `75b2d5e8d0dbab36fcf4ede13cfa5ae281119c208ff97e622a34a298d89d622a` |
| `src/Datasec.Suite.Mailflow/MailDraft.cs` | M | the constructor takes one copy of each list; the surrogate rule and its helper; the class comment (blob at BASE `13de99d4382920172d84805cc2ccb658de98812c`) | `6ec115567b8f43caf4dd58e3481b88e465dcd04e44b397610954f9616d06905d` |
| `src/Datasec.Suite.Mailflow/README.md` | M | the draft bullet, the new-mail send bullet and the plain-text limit (blob at BASE `41a1f266bab50b3f3ca0655daef827ca066580f3`) | `e3938b274c5afb94abc2e8991e2f925e1cd7bc982bc08fbebd0d86439a7cb269` |
| `tests/Datasec.Suite.Mailflow.Tests/MailHygieneTests.cs` | A | H01 to H04 (21 test rows) and the helper type `ChangingList` (absent at BASE) | `e58143c51388145ed179d40cd82685697ce35db01b02b1ac2af584fbbfb3d136` |

**NOT yours:** every other path, among them the 7 landed files of the Mailflow test folder and the 8 other files of the library (blob ids at BASE in `<d>/owned_blobs.txt`, 18 rows in all, MEASURED over the recursive tree; Stamp S2 re-prints them).
**The partition from both sides** (MEASURED by `<d>/tools/disjoint.py` over the 1192-entry tree of `21764321`, `<d>/disjoint_out.txt`: `pairs 35; overlaps total: 0`; five planted controls FIRED, each 1):
- **The five live seats of wave B2388** (X162 Server folders; X163 three paths in the OneDrive tests and the Agents `Callbacks/`; X164 Onboarding folders; X165 `Adapters.Oxpd1` folders; R370 records only): 0 shared paths with the Mailflow folders.
- **Lane A of commission B2390** (seat X166: `Adapters.Oxpd1.Agents/Accessories/**` and that project's csproj and lock files): 0. **Lane C** (seat X168: `Teams/**` and `Teams.Tests/**`): 0. The drafter proved the Mailflow and Teams folders disjoint in the same program run.
- **Other readers of the library** (MEASURED `git grep -l` of `MailDraft|MailComposer|IsRefusal` over `tests`, `src`, `build`, `.github` at `21764321`): only the library, its own tests and the Panel's Mailflow README; **no other project compiles against `MailDraft`** (the Panel names the library in a README only). Constructor call sites: 5, all in `ComposeTests.cs` (MEASURED `grep -n -E 'new MailDraft\('`; `ComposeFakes.cs` builds its drafts through `ComposeSynthetic.Whole`).
- The shared files (slnx, props, `.github/**`, `build/**`, `contracts/**`, every other `src/**` file, the other test projects): 0.

## SHARED FILES AND MAIN
- **NO line in:** `Datasec.Suite.slnx` (it already lists the Mailflow test project), `Directory.Packages.props`, `Directory.Build.props`, `NuGet.config`, `global.json`, `.gitignore`, the root `README.md`, `.github/**`, `build/**`, `contracts/**`, `packaging/**`, `deploy/**`, any other file under `src/`.
- **BASE is `main` as Stamp S2 names it.** At Step 1, print the blob ids of every file under `src/Datasec.Suite.Mailflow` and `tests/Datasec.Suite.Mailflow.Tests` (`git ls-tree -r <BASE> -- ...`): **18 rows at the predicted BASE (11 and 7), none a new MANIFEST path**; they must equal S2's list, and the three `M` rows' blob ids must equal the table above, or STOP.
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE in `src/Datasec.Suite.Mailflow/**`, `tests/Datasec.Suite.Mailflow.Tests/**`, `src/Datasec.Suite.Graph/**` (the refusal rule and H04 read its status handling), `Directory.Build.props`, `Directory.Packages.props` or `global.json` is a STOP before the rebase. A landing that touches only the Server, Onboarding, `Adapters.Oxpd1`, `Adapters.Oxpd1.Agents`, OneDrive panel tests, Teams folders, or records is NOT such a change: name it and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: Steps 3 and 5 again, `check` against the new BASE, and `hosted3.py` on the new BASE.
- **The CI predicates that judge you** (`.github/workflows/ci.yml` at `21764321`, MEASURED `grep -n -i`; re-print at YOUR BASE): restore `dotnet restore --locked-mode` (`:41`, `:102`); build `dotnet build -c Release --no-restore` (`:43`, `:104`); the test step `dotnet test -c Release --no-build` (`:49` linux with a diagnostic bound, `:107` windows); the two `dotnet publish src/Datasec.Suite.Server` lines (`:79`, `:110`) each followed by `release_guard.py` (`:81`, `:112`); `FLOOR=121` (`:245`); `python3 -I build/repo_rules.py .` (`:252`). **Every project is built with `TreatWarningsAsErrors` true** (`Directory.Build.props`, MEASURED `cat`): a compiler warning in a frozen file is a build failure, `STOPPED: NEEDS TUESDAY` with the exact line (never edit a frozen file). **The hosted numbers of `main` `21764321`** (MEASURED by Tuesday's `hosted3.py`, last lines of `fleet/state/s354/main_21764321/hosted3.out`, re-read by the drafter: `HOSTED 21764321695af27d50539d0b32dceed20dce7e28: PASS`): `total: 3767` on both legs, `succeeded: 3763` (linux) and `3746` (windows), `skipped: 4` and `skipped: 21`, `GUARD: clean (34 files)` and `(35 files)`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (948 files)`. **Your head's numbers (PREDICTED):** total = S2's total + 21, succeeded + 21 on both legs, rules = S2's rules + 1, unit, floor, skipped and both guard counts unchanged (no assembly, no publish file; the Mailflow library is not among the Server's publish files, DERIVED: no project of the Server references it, MEASURED `git grep` above).

## FACTS (re-print each at YOUR BASE)
1. **The origin** (MEASURED `gh api -X GET`, `Tue 1 Dec 2026 18:49:20 AEDT`): `commits/main` = `21764321695af27d50539d0b32dceed20dce7e28`; open pull requests 0; `matching-refs/heads/b2390` 0 rows; the last commit touching `src/Datasec.Suite.Mailflow` is `3f9d411a` (2026-11-29), touching `src/Datasec.Suite.Graph` `33e3598a` (2026-11-29). `MailHygieneTests` and `ChangingList` occur in 0 files of `tests`, `src` (a `git grep -c` over the depth-1 scratch clone of `21764321`; control: `class ComposeRig` 1 file).
2. **The pointers of the frozen edits at BASE** (MEASURED `grep -n -F`, `<d>/facts.out`): `MailDraft.cs:45` the total bound, `:51` the address loop, `:74` and `:76` the three copies (`To`, `Cc`, `Bcc`), `:114` `IsText`, `:116` its `foreach`; `MailComposer.cs:94` the refusal catch, `:124` and `:125` `IsRefusal`, `:136` the content type; `README.md:67` the draft bullet, `:78` the new-mail send bullet, `:116` the plain-text limit. The items 210 to 212 cite `:45`, `:51`, `:74` to `:76`, `:114` to `:126` and `:124` to `:125` "at main 07afc5fc": all still hold at `21764321` (the library's files were not changed since, DERIVED: last commit `3f9d411a`).
3. **The landed cells that pin the OLD answers** (MEASURED, `git grep` over every `.cs` file of `tests/`, 260 files): `MailDraft` is constructed in `ComposeTests.cs` only, 5 sites. Cells that touch what the frozen code changes: **C04** (21 shapes, each the exact type `ArgumentException`: noto, toomany, duplicate, nullentry, empty, noat, twoat, space, angle, comma, semicolon, lf, nodot, dotstart, long, locallong, quote, subjectcontrol, subjectlong, bodylong, bodynul), **C16** (null arguments: `ArgumentNullException` before any request), **C02** (the 50-address bound and the order of the lists), **C03** (non-ASCII, markup and line-break texts sent as written, `contentType` `Text`), **C01**, **C10** (a refused send, 500 among them, deletes its draft), **C13**, **C15**. **THE NEW CODE keeps every one of their answers** (DERIVED by reading each shape against D1 and D2: a null entry is copied by `Snapshot` and refused by `IsMailAddress` as before; an empty To is refused after the copies; no landed text holds a surrogate). **A red of a landed cell is a STOP.** No test reads a README or a doc comment: `README` occurs in test files only in 4 files, none in the Mailflow test folder (MEASURED, `git grep -c -i README`: 0 hits in `tests/Datasec.Suite.Mailflow.Tests`; control: 4 files in `tests`).
4. **The behaviour as measured by others** (RELAYED from items 210 and 211, the reader of the review of pull request 82; macOS arm64): a list read differently the second time puts addresses the module refuses into the create request; a lone surrogate reaches the request as U+FFFD; a send answered 500, 502 or 504 (and 408, 409, 412 or 307) ends with its draft deleted after ONE delete. **This lane's cells re-measure the first two by their mutants (red) and the status rows by reading the layer** (`GraphClient.cs:523`, `throw Fail(GraphFailure.HttpStatus, answer.Status, attempts)` for every final status that is not 401, 429 or 503; DERIVED): H04's five rows are DERIVED to go green on BASE, NEVER RUN by the drafter.
5. **The cell census** (MEASURED, indented patterns, per file): `ComposeTests.cs` Fact 10, Theory 7, InlineData 44; `MailTests.cs` Fact 9, Theory 7, InlineData 54; `SkeletonTests.cs` Fact 1; the frozen `MailHygieneTests.cs` Fact 1, Theory 3, InlineData 20; column-1 `[` lines 0 in all four. So the Mailflow executable prints `Total: 118` at BASE (DERIVED: 10 + 9 + 1 facts + 44 + 54 rows) and `Total: 139` at your head (DERIVED: 118 + 1 + 20; xunit counts each InlineData row; PREDICTED, never run).
6. **Toolchain by PATH:** `<project>/.tools/dotnet/dotnet` `10.0.404` (MEASURED `--version`; `global.json` pins `10.0.404` with `rollForward` `disable`, MEASURED `cat`). gitleaks `8.30.1` and local CodeQL NOT runnable here: RELAYED from kit B2359 FACTS 5. The test framework is xunit.v3 (the csproj's one `PackageReference`, MEASURED by reading).
7. **What the records hold on answer 11** (MEASURED `/usr/bin/grep -n -i -E 'plain.?text|mail body|E3\.4'` over `1_Project_Definition/Registers/DEVIATION-REGISTER_DRAFT.md`: 2 hits, DEV-05 (the body converted to PDF, a different matter) and DEV-10 (refresh tokens in plain text, a different matter); control: the file holds `body` 4 times): no row records "plain text" for the mail body, and none records exit E3.4. `BACKLOG.md` item 212 says the E3.4 row is owed. **Neither is written by this lane** (records are lanes C and D's and the coordinator's; Q4).
8. **The machine at drafting** (MEASURED `18:49  up 11 days,  8:14, 7 users, load averages: 6.71 11.55 10.45`): `heavy-slots` holds `2` and a line feed (`od -c`); five wave-B2388 panes are live (X162, X163, X164, X165, R370), each may hold or wait for a heavy slot (which one does: UNMEASURED).

## PRIOR WORK (read by the drafter)
| Where | What it gives | Kept or not |
|---|---|---|
| Pull request 82 (`3f9d411a`) and its review | the compose slice and items 210 to 212 | READ only; behaviour of the three owed points changes as D1 to D3 say |
| Kit X163 (`2026-12-01_B2388B_...`) and kit B2374B | the form: frozen files, an apply and check tool, the mutants tool, the hosted reader | the form and five tools copied byte for byte |
| Landed cells C01 to C17, M01 to M16 | the answers THE NEW CODE keeps | no landed line changes |
**PRIOR-WORK CHECK (Step 1):**
- `matching-refs/heads/b2390` must list no `b2390/x167` branch; no pull request from one.
- `git -C '<clone>' grep -c -F 'MailHygieneTests' HEAD -- tests` finds nothing, rc 1 (control: `git grep -c -F 'ComposeRig' HEAD -- tests` at least 1).
- `git -C '<clone>' ls-tree -r HEAD -- tests/Datasec.Suite.Mailflow.Tests/MailHygieneTests.cs` prints nothing.
Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row.

## THE CODE (FROZEN: `<lane>/gate/files/mf/**`; applied only by `mailflow_lane.py`)
The three changed files as `diff -u` of BASE's blob against the frozen file (MEASURED `diff -u` at drafting; on the drafter's rig `git diff --stat` printed `3 files changed, 55 insertions(+), 17 deletions(-)`; the seat's `check` pins the bytes). The frozen files hold printable ASCII only (MEASURED `words.py`: bytes outside printable ASCII 0 in each).
**`MailDraft.cs`**
```diff
--- a/src/Datasec.Suite.Mailflow/MailDraft.cs
+++ b/src/Datasec.Suite.Mailflow/MailDraft.cs
@@ -6,9 +6,10 @@
 /// <summary>
 /// A new message as the user wrote it, checked when it is made: the To, Cc and Bcc addresses (each by
 /// <see cref="IsMailAddress"/>, at least one To, at most <see cref="MaxRecipients"/> in all, none listed twice in any
-/// case), a subject and a plain-text body (each by its bound and its character rule). A draft that breaks a rule is
-/// never made, so no request is ever sent for it. These rules are this module's own: which addresses, lengths and
-/// characters Microsoft Graph takes is UNMEASURED.
+/// case), a subject and a plain-text body (each by its bound and its character rule, a lone surrogate refused). Each
+/// of the three address lists is read ONCE, into a copy this type keeps, and every check is of that copy. A draft that
+/// breaks a rule is never made, so no request is ever sent for it. These rules are this module's own: which addresses,
+/// lengths and characters Microsoft Graph takes is UNMEASURED.
 /// </summary>
 public sealed partial class MailDraft
 {
@@ -37,18 +38,21 @@
         ArgumentNullException.ThrowIfNull(bcc);
         ArgumentNullException.ThrowIfNull(subject);
         ArgumentNullException.ThrowIfNull(body);
-        if (to.Count == 0)
+        IReadOnlyList<string> toList = Snapshot(to);
+        IReadOnlyList<string> ccList = Snapshot(cc);
+        IReadOnlyList<string> bccList = Snapshot(bcc);
+        if (toList.Count == 0)
         {
             throw new ArgumentException("A draft needs at least one To address.", nameof(to));
         }
 
-        if (to.Count + cc.Count + bcc.Count > MaxRecipients)
+        if (toList.Count + ccList.Count + bccList.Count > MaxRecipients)
         {
             throw new ArgumentException("A draft holds more addresses than this module takes.", nameof(to));
         }
 
         HashSet<string> seen = new(StringComparer.OrdinalIgnoreCase);
-        foreach (string address in to.Concat(cc).Concat(bcc))
+        foreach (string address in toList.Concat(ccList).Concat(bccList))
         {
             if (!IsMailAddress(address))
             {
@@ -71,9 +75,9 @@
             throw new ArgumentException("The body is not one this module takes.", nameof(body));
         }
 
-        To = [.. to];
-        Cc = [.. cc];
-        Bcc = [.. bcc];
+        To = [.. toList];
+        Cc = [.. ccList];
+        Bcc = [.. bccList];
         Subject = subject;
         Body = body;
     }
@@ -110,11 +114,29 @@
     [GeneratedRegex("^[A-Za-z0-9_%+'-]+(\\.[A-Za-z0-9_%+'-]+)*@[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?(\\.[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?)+\\z", RegexOptions.CultureInvariant)]
     private static partial Regex Address();
 
-    /// <summary>No character below U+0020 and no U+007F; the body (<paramref name="lines"/>) may also hold a tab, a line feed and a carriage return.</summary>
+    /// <summary>One read of a list the caller gave: every later check and read is of this copy, so a list that reads differently the next time changes nothing.</summary>
+    private static List<string> Snapshot(IReadOnlyList<string> list)
+    {
+        List<string> copy = [];
+        foreach (string address in list)
+        {
+            copy.Add(address);
+        }
+
+        return copy;
+    }
+
+    /// <summary>No character below U+0020, no U+007F and no lone surrogate; the body (<paramref name="lines"/>) may also hold a tab, a line feed and a carriage return.</summary>
     private static bool IsText(string text, bool lines)
     {
-        foreach (char c in text)
+        for (int i = 0; i < text.Length; i++)
         {
+            char c = text[i];
+            if (IsLoneSurrogate(text, i))
+            {
+                return false;
+            }
+
             bool allowed = lines && (c is '\t' or '\n' or '\r');
             if ((c < ' ' && !allowed) || c == '\x7F')
             {
@@ -124,6 +146,14 @@
 
         return true;
     }
+
+    /// <summary>A high surrogate not followed by a low one, or a low surrogate not preceded by a high one: half of a pair, which a JSON writer would send as U+FFFD.</summary>
+    private static bool IsLoneSurrogate(string text, int index)
+    {
+        char c = text[index];
+        return (char.IsHighSurrogate(c) && !(index + 1 < text.Length && char.IsLowSurrogate(text[index + 1])))
+            || (char.IsLowSurrogate(c) && !(index > 0 && char.IsHighSurrogate(text[index - 1])));
+    }
 }
 
 /// <summary>
```
**`MailComposer.cs`** (the comment only; no statement changes)
```diff
--- a/src/Datasec.Suite.Mailflow/MailComposer.cs
+++ b/src/Datasec.Suite.Mailflow/MailComposer.cs
@@ -119,7 +119,10 @@
     /// is not a success and is not retried, or no token (none could be had, or a 401 stood). Every other kind leaves
     /// the outcome unknown: <see cref="GraphFailure.NotResent"/> (a 429 or 503 on the send: sent once, and whether the
     /// service acted is not known), a throttle of any kind, a time-out, a failure below HTTP, an answer over the body
-    /// bound. That Microsoft Graph sends nothing on a refusal status is UNMEASURED.
+    /// bound. That Microsoft Graph sends nothing on a refusal status is UNMEASURED. As built, every final status that is
+    /// not a success is a refusal, so a send answered 500, 502 or 504, after which HTTP does not say whether the send
+    /// went (RFC 9110 section 15.6), ends with its draft deleted: that this is the rule wanted for those three is not
+    /// settled.
     /// </summary>
     internal static bool IsRefusal(GraphFailure kind) =>
         kind is GraphFailure.HttpStatus or GraphFailure.Unauthorized;
```
**`README.md`**
```diff
--- a/src/Datasec.Suite.Mailflow/README.md
+++ b/src/Datasec.Suite.Mailflow/README.md
@@ -66,8 +66,10 @@
   and the same messages path, and the page it brings is read by the same rules under the layer's body bound.
 - **A draft** (`MailDraft`) is checked when it is made, so nothing is ever sent for a draft that breaks a rule: at
   least one To address; at most 50 addresses in To, Cc and Bcc together; no address listed twice (in any case); a
-  subject of at most 255 characters with no character below U+0020 and no U+007F; a body of at most 32768 characters
-  with the same rule but for tab, line feed and carriage return. Any other draft is `ArgumentException`.
+  subject of at most 255 characters with no character below U+0020, no U+007F and no lone surrogate (a high surrogate
+  not followed by a low one, or a low one not preceded by a high one); a body of at most 32768 characters with the same
+  rule but for tab, line feed and carriage return. Each of the three address lists is read once, into a copy the draft
+  keeps, and every check is of that copy. Any other draft is `ArgumentException`.
 - **An address of a draft** is at most 254 characters with ONE `@`: before it 1 to 64 characters, ASCII letters,
   digits and `_ % + ' -` in parts joined by single dots; after it two or more labels of ASCII letters, digits and inner
   hyphens joined by single dots; nothing after the last label, a line feed included. No name, no angle brackets, no
@@ -81,7 +83,9 @@
   or 503 on the send, which the Graph layer does not send again (`NotResent`: sent once, and whether the service
   acted is not known; it carries the server's wait when that was readable), a time-out, a failure below HTTP, an
   answer over the body bound. A cancellation by the caller leaves as a cancellation and keeps the draft. The send's
-  own Graph failure is the inner exception.
+  own Graph failure is the inner exception. Every final status that is not a success is a refusal here, a 500, 502 or
+  504 among them, after which HTTP does not say whether the send went (RFC 9110 section 15.6): its draft is deleted.
+  That this is the rule wanted for those three is not settled.
 - **No user text.** A failure's text names its kind (and, for a read, the message number) only; the `ToString` of a
   page, a cursor, a message, a recipient, a draft or a draft reference holds counts and states only, never a subject, a
   body, a name, an address, an id or a page's address.
@@ -113,6 +117,7 @@
   call is sent once more with a new token, when the session has one. Whether Graph ever acts on a request it
   answered 401, 429 or 503 is UNMEASURED.
 - A create answer that names no id this module takes leaves a draft this module cannot name or delete.
-- The body is plain text only; no attachment, no HTML body, no reply, no forward and no draft list is built here, and a
-  reference cannot be made for a draft this module did not create in the same process.
+- The body is plain text only (`contentType` `Text`); which body form the shipped source app sends is UNMEASURED, so
+  plain text stands until that is known. No attachment, no HTML body, no reply, no forward and no draft list is built
+  here, and a reference cannot be made for a draft this module did not create in the same process.
 - Nothing here marks a message read or opens a body or an attachment.
```
Why each sentence says what it says: "read ONCE" is D1; "a lone surrogate refused" is D2 (item 211's own wording "refuse a surrogate that is not part of a pair"); "this is the rule wanted for those three is not settled" is item 212's "this item stays open until the row is approved or the rule changes" without naming who decides (the repository text names no one); "RFC 9110 section 15.6" is item 212's own citation (RELAYED); "which body form the shipped source app sends is UNMEASURED" is answer 11's "until the Workpath team says what the shipped app sends" without the third party's name (not a fact of this project's repository text).

## THE NEW CELLS (FROZEN in `files/mf/tests/Datasec.Suite.Mailflow.Tests/MailHygieneTests.cs`)
| Cell | Arrangement | Asserts (at least) | Rows |
|---|---|---|---|
| `MailHygieneTests.H01` | a draft whose To, Cc or Bcc list is a `ChangingList` (first enumeration: the one synthetic address; later: a line-feed address or 60 addresses), the other lists ordinary | the list is enumerated exactly once; the draft's list and the create request's `toRecipients`, `ccRecipients` or `bccRecipients` hold exactly the first read; every address of the draft passes `IsMailAddress` | 6 (3 lists x 2 shapes) |
| `MailHygieneTests.H02` | a subject or a body holding half a pair: a lone high, a lone low, a high at the end, a low at the start, a reversed pair, two highs before a low, a high before two lows | the exact type `ArgumentException`, its `ParamName` the argument's name | 9 |
| `MailHygieneTests.H03` | a subject that starts with a whole pair and a body that ends with one | the draft is made and the create request's `subject` and `body.content` equal the texts | 1 (a Fact) |
| `MailHygieneTests.H04` | a new-mail send whose send call is answered 408, 409, 412, 502 or 504 | `SendRefusedDraftDeleted`; the inner exception `HttpStatus` with that status and 1 attempt; exactly 3 requests, the third ONE DELETE of the draft | 5 |

**Every expected value was checked by the drafter against a Python port of the surrogate rule** (`<d>/port_check.py`: `PORT: 0 mismatches`; the nine refused shapes of H02 and the accepted shapes of H03 and the landed texts; control: a lone high is refused, fired) **and by reading each assertion against the landed fakes**. **That is the drafter's reading in a second language, not the C# compiler: no build was run (NOT RUN).** The compile and the green run are YOUR Step 3. **The file stays ASCII: it writes each surrogate as a `\uXXXX` escape (a lone half as one escape; a pair as two escapes in a row); a tool or an editor that turns two escapes into the character breaks the lone-half cells' sense: never open it for writing; only `mailflow_lane.py` writes it.** The file, whole:
```
using System.Collections;
using System.Net;
using System.Text.Json.Nodes;
using Datasec.Suite.Graph;
using Xunit;

namespace Datasec.Suite.Mailflow.Tests;

/// <summary>A list that reads one way the first time it is enumerated and another way every time after (its count and its items included).</summary>
internal sealed class ChangingList : IReadOnlyList<string>
{
    private readonly string[] _first;
    private readonly string[] _later;
    private int _enumerations;

    internal ChangingList(string[] first, string[] later)
    {
        _first = first;
        _later = later;
    }

    /// <summary>How many times the list was enumerated.</summary>
    internal int Enumerations => Volatile.Read(ref _enumerations);

    public int Count => Current.Length;

    public string this[int index] => Current[index];

    private string[] Current => Enumerations == 0 ? _first : _later;

    public IEnumerator<string> GetEnumerator()
    {
        string[] shown = Current;
        Interlocked.Increment(ref _enumerations);
        return ((IEnumerable<string>)shown).GetEnumerator();
    }

    IEnumerator IEnumerable.GetEnumerator() => GetEnumerator();
}

/// <summary>The draft reads each address list once and refuses half of a surrogate pair; a send answered 502 or 504 is a refusal as built.</summary>
public class MailHygieneTests
{
    /// <summary>A list that reads differently the second time changes nothing: each list is enumerated once, and the draft, and the request made from it, hold what that one read gave.</summary>
    [Theory]
    [InlineData("to", "linefeed")]
    [InlineData("to", "sixty")]
    [InlineData("cc", "linefeed")]
    [InlineData("cc", "sixty")]
    [InlineData("bcc", "linefeed")]
    [InlineData("bcc", "sixty")]
    public async Task H01_each_address_list_is_read_once_and_the_draft_keeps_that_read(string which, string later)
    {
        string first = which switch
        {
            "to" => ComposeSynthetic.ToWord,
            "cc" => ComposeSynthetic.CcWord,
            "bcc" => ComposeSynthetic.BccWord,
            _ => throw new ArgumentOutOfRangeException(nameof(which)),
        };
        string[] replacement = later == "linefeed" ? ["x@mail.example.test\n"] : [.. Enumerable.Range(1, 60).Select(ComposeSynthetic.Numbered)];
        ChangingList changing = new([first], replacement);
        IReadOnlyList<string> to = new[] { ComposeSynthetic.ToWord };
        IReadOnlyList<string> cc = Array.Empty<string>();
        IReadOnlyList<string> bcc = Array.Empty<string>();
        switch (which)
        {
            case "to": to = changing; break;
            case "cc": cc = changing; break;
            default: bcc = changing; break;
        }

        MailDraft draft = new(to, cc, bcc, ComposeSynthetic.SubjectWord, ComposeSynthetic.BodyWord);
        IReadOnlyList<string> kept = which switch
        {
            "to" => draft.To,
            "cc" => draft.Cc,
            _ => draft.Bcc,
        };
        Assert.Equal(1, changing.Enumerations);
        Assert.Equal(new[] { first }, kept.ToArray());
        Assert.All(draft.To.Concat(draft.Cc).Concat(draft.Bcc), a => Assert.True(MailDraft.IsMailAddress(a)));

        using CancellationTokenSource guard = MailGuard.TenSeconds();
        using ComposeRig rig = new((_, _) => ComposeSynthetic.Created(ComposeSynthetic.DraftId));
        await rig.Composer.CreateDraftAsync(draft, rig.Tokens, guard.Token);
        JsonObject body = JsonNode.Parse(Assert.Single(rig.Graph.Seen).Body)!.AsObject();
        Assert.Equal(new[] { first }, ComposeSynthetic.Addresses(body, which + "Recipients").ToArray());
        Assert.Equal(1, changing.Enumerations);
    }

    /// <summary>Half of a surrogate pair in the subject or the body is refused as a control character is: the exact type ArgumentException, naming that argument.</summary>
    [Theory]
    [InlineData("subject", "high")]
    [InlineData("subject", "low")]
    [InlineData("subject", "highatend")]
    [InlineData("subject", "lowatstart")]
    [InlineData("body", "high")]
    [InlineData("body", "low")]
    [InlineData("body", "reversed")]
    [InlineData("body", "twohighs")]
    [InlineData("body", "twolows")]
    public void H02_half_of_a_surrogate_pair_in_the_subject_or_the_body_is_refused(string field, string shape)
    {
        string odd = shape switch
        {
            "high" => "a\uD83Db",
            "low" => "a\uDE00b",
            "highatend" => "a\uD83D",
            "lowatstart" => "\uDE00b",
            "reversed" => "a\uDE00\uD83Db",
            "twohighs" => "a\uD83D\uD83D\uDE00b",
            "twolows" => "a\uD83D\uDE00\uDE00b",
            _ => throw new ArgumentOutOfRangeException(nameof(shape)),
        };
        string subject = field == "subject" ? odd : ComposeSynthetic.SubjectWord;
        string text = field == "body" ? odd : ComposeSynthetic.BodyWord;
        ArgumentException error = Assert.Throws<ArgumentException>(() => new MailDraft([ComposeSynthetic.ToWord], [], [], subject, text));
        Assert.Equal(field, error.ParamName);
    }

    /// <summary>A whole pair is taken, at the start or at the end of the text, and reaches the request as written.</summary>
    [Fact]
    public async Task H03_a_whole_surrogate_pair_is_taken_and_sent_as_written()
    {
        const string pair = "\uD83D\uDE00";
        string subject = pair + "s";
        string text = "x" + pair + pair;
        using CancellationTokenSource guard = MailGuard.TenSeconds();
        using ComposeRig rig = new((_, _) => ComposeSynthetic.Created(ComposeSynthetic.DraftId));
        await rig.Composer.CreateDraftAsync(new MailDraft([ComposeSynthetic.ToWord], [], [], subject, text), rig.Tokens, guard.Token);
        JsonObject body = JsonNode.Parse(Assert.Single(rig.Graph.Seen).Body)!.AsObject();
        Assert.Equal(subject, body["subject"]!.GetValue<string>());
        Assert.Equal(text, body["body"]!["content"]!.GetValue<string>());
    }

    /// <summary>The refusal rule as built: a send answered 408, 409, 412, 502 or 504 is a refusal, so its draft is deleted with ONE DELETE (the rule for 502 and 504 is not settled; this pins what is built).</summary>
    [Theory]
    [InlineData(408)]
    [InlineData(409)]
    [InlineData(412)]
    [InlineData(502)]
    [InlineData(504)]
    public async Task H04_a_send_answered_with_these_statuses_is_a_refusal_as_built(int status)
    {
        using CancellationTokenSource guard = MailGuard.TenSeconds();
        using ComposeRig rig = new((index, _) => index switch
        {
            0 => ComposeSynthetic.Created(ComposeSynthetic.DraftId),
            1 => MailSynthetic.Json("{}", (HttpStatusCode)status),
            _ => ComposeSynthetic.Empty(HttpStatusCode.NoContent),
        });
        Exception? error = await Record.ExceptionAsync(() => rig.Composer.SendAsync(ComposeSynthetic.Whole(), rig.Tokens, guard.Token));
        MailComposeException failure = Assert.IsType<MailComposeException>(error);
        Assert.Equal(MailComposeFailure.SendRefusedDraftDeleted, failure.Kind);
        GraphCallException send = Assert.IsType<GraphCallException>(failure.InnerException);
        Assert.Equal((GraphFailure.HttpStatus, (HttpStatusCode?)status, 1), (send.Kind, send.StatusCode, send.Attempts));
        List<ComposeRecorded> seen = rig.Graph.Seen;
        Assert.Equal(3, seen.Count);
        Assert.Equal((HttpMethod.Delete, "/v1.0/me/messages/SYNTHETICDRAFT0001"), (seen[2].Method, seen[2].Address.PathAndQuery));
    }
}
```
**Counts:** `Datasec.Suite.Mailflow.Tests  Total: 139, Errors: 0, Failed: 0` (PREDICTED, FACTS 5). Write `<lane>/scratch/cells.txt` at Step 3 (indented `[Fact`, `[Theory`, `[InlineData` per test file, BASE's and yours; column-1 0).

## THE MUTANTS (FROZEN: `<lane>/gate/rows_mailflow.json`, sha256 in THE TOOLS; never edited, never copied into `<clone>`)
One suite `mf` (the landed Mailflow suite plus H01 to H04: 38 cell labels). Each row is ONE edit of a product file whose OLD text occurs once in its FROZEN file (MEASURED: a program counted 1 in each of the two files after the frozen edit; `mutants_c3.py` `apply` and `undo` RAN on the drafter's rig, a git repository holding the three BASE blobs and `ComposeTests.cs` with the frozen files applied: 7 applies, `undone: ... equal True` 7 times, `check` printed `CHECK mf: PASS (4 files)` after; `--list` printed last `LIST: 7 mutants, 1 suites, 38 cells`).
| Name | Site (frozen file) | What it undoes | Expected red (at least) | Drafter's red |
|---|---|---|---|---|
| `mToListReadAgain` | `MailDraft.cs` | the To list is used as given, so it is read again | H01 | DERIVED, NOT RUN |
| `mCcListReadAgain` | `MailDraft.cs` | the same for Cc | H01 | DERIVED, NOT RUN |
| `mBccListReadAgain` | `MailDraft.cs` | the same for Bcc | H01 | DERIVED, NOT RUN |
| `mLoneSurrogateTaken` | `MailDraft.cs` | the lone-surrogate refusal never fires | H02 | DERIVED, NOT RUN |
| `mWholePairRefused` | `MailDraft.cs` | a high surrogate before a low one counts as lone | H03 | DERIVED, NOT RUN |
| `mRefusalOnlyUnauthorized` | `MailComposer.cs` | a final non-success status is no longer a refusal | C10, H04 | DERIVED, NOT RUN |
| `mBodyNotText` | `MailComposer.cs` | the body goes as `html` (answer 11's plain text) | C01, C03 | DERIVED, NOT RUN |

**The run's last line must read `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`** (PREDICTED; no mutant of this rows file has been built by anyone). Why each red is DERIVED: H01 reads the list once and compares the draft and the request with the first read, so a list used as given is enumerated again by the constructor (its checks, then its copy) and the copy differs from the first read; H02 asserts the refusal of each half; H03 asserts that a whole pair is taken; C10 and H04 need a send answered with a status to end `SendRefusedDraftDeleted`; C01 and C03 assert `Text`. **A mutant that does not MATCH is `STOPPED: NEEDS TUESDAY <name> <reds>`;** you change no row and no cell. (Other landed cells may turn red under a mutant only if they are in the suite's 38 labels: "at least these, nothing outside the suite".) **Not a mutant (named limit):** there is no row for the snapshot's use inside the checks (a draft checked on the first read and built from the copy is the same as the frozen code when no list changes; the H01 shapes reach it only through the kept lists and the enumeration count).

## THE REQUIRED SECTION: what is each property handed that is NOT the tested shape?
**The properties:**
- (P1) each of the three address lists is enumerated once by the constructor, and what the draft holds and sends is that one read;
- (P2) a subject or body holding half of a surrogate pair is refused by the exact type `ArgumentException` naming the argument, and a whole pair, at either end of a text, is taken and sent as written;
- (P3) the refusal rule as built (every final non-success status deletes the draft) is unchanged, marked in its comment and README as unsettled for 500, 502 and 504, and pinned for five more statuses;
- (P4) the body is sent as `Text` (answer 11), pinned by landed cells and shown by a mutant;
- (P5) no landed cell changes or turns red, no public member changes, and no file outside THE OWNED PATHS changes.

**At least these shapes;** any other you meet: name it in STATUS with its cell or a named limit; add no cell.
**OUTSIDE THE FRAME (name each in STATUS BY READING, or UNMEASURED; no new cell):**
- (i) a list that throws while it is enumerated: `Snapshot` lets the exception leave the constructor (DERIVED by reading; no draft is made);
- (ii) an endless or very large list: the copy is not bounded (a cell for it would loop under the mutant; the old code had the same cost after its count check); UNMEASURED;
- (iii) a list changed by another thread DURING its one enumeration: that is the list's own contract; the copy is what was yielded;
- (iv) the 307 and any other 3xx answer to a send: the item names 307; the layer's reading of it is UNMEASURED here, so H04 pins none;
- (v) whether Microsoft Graph treats a send answered 500, 502 or 504 as sent: UNMEASURED (the item's RFC citation is general);
- (vi) a surrogate pair inside an ADDRESS: `IsMailAddress` takes ASCII only, so it never reaches the surrogate rule;
- (vii) how Microsoft Graph or a mail client shows a pair: UNMEASURED;
- (viii) a tenant run, a real mailbox, a real send: none exists.

**Platform:** no cell returns early on any platform. **ONE hosted leg red alone is `STOPPED: NEEDS TUESDAY <leg> red alone on <cell>`.**

## THE CONTROLS
- **Green on BASE (Step 3):** the Mailflow test executable `Total: 139`, `Failed: 0` (PREDICTED); the whole solution `failed: 0` (PREDICTED). A compile error or a red new cell on THE FROZEN CODE is `STOPPED: NEEDS TUESDAY <cell> <message>` (the files were never compiled by the drafter, so a compile error is possibly the kit's: say exactly what the compiler printed; **never edit a frozen file**).
- **Red under the mutants (Step 4):** each new cell, and C10 C01 C03, red under its row (THE MUTANTS). This is the lane's red proof for the three behaviours.
- **A red of a landed cell outside THE MUTANTS' expected sets is a STOP.**
- **Selectors: NONE.** Every run is the whole solution or the test executable whole (`'<clone>/tests/Datasec.Suite.Mailflow.Tests/bin/Release/net10.0/Datasec.Suite.Mailflow.Tests' -noColor`, through `heavy.py`, its `Total:` line printed). **A `Total:` of 0, or none, is a STOP.**

## THE TOOLS (`<src>`: copy, check, run unchanged)
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s355/d2390B/seat-tools/`. Five programs were copied by the drafter from kit X163's tool folder (`cp -n`; the same five sha256 as that kit lists, MEASURED `shasum -a 256`); `heavy.py` is the runner v3 (Stamp S8); `mailflow_lane.py`, `files/mf/`, `rows_mailflow.json` and `message.txt` are the drafter's. Their sha256 (a difference is a STOP):
```
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
b3e595d68ef5ac03d3db6b16205a59b883cce7a47c32c697a13e31318caa1889  mailflow_lane.py
f3222cd24b0769c5732c477b350cf0d795baf6a597b5c507601935c0d0a35be5  rows_mailflow.json
1d4bd835fad10d88452834e0b9900a84cfb9ca4cb49e57a69d8a5eefa05fb52b  message.txt
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**`mailflow_lane.py --self` must print last `SELF: 4 of 4 equal`** (MEASURED): it hashes every frozen file of `files/mf/` against the MANIFEST inside it, so its own sha256 pins every byte you apply. **Each tool's real-input path, as the drafter RAN it (MEASURED, on a scratch git repository `<d>/rig` holding the three BASE blobs of the three `M` paths and the landed `ComposeTests.cs`, committed once, its own identity):**
- `mailflow_lane.py mf apply ... --dry-run` printed `DRY-RUN mf: 1 would be added, 3 would be replaced`; the apply printed `APPLIED mf: 1 added, 3 replaced, 4 in the manifest`; `check` printed `CHECK mf: PASS (4 files)`; `git diff --stat` then listed the 3 `M` files (55 insertions, 17 deletions) and `status --porcelain` the `??` file.
- Its controls FIRED: `check` BEFORE the apply printed `CHECK mf: FAIL 4`; a second `apply` printed `APPLY mf: REFUSED 5`; one byte appended to a frozen text printed `CHECK mf: FAIL 1`; `check-range <BASE> <BASE>` printed `CHECK mf: FAIL 4`.
- `mutants_c3.py`: `--list`, `apply` and `undo` RAN on the rig (7 applies, 7 undone, equal, after each `apply` the file hash changed and after each `undo` it returned); its `run` verb was NOT run by the drafter, and RAN on real input in kit B2374B's lane (RELAYED: gate B2380 read that lane's `mutants-run.out` whole: each red set equal to its expected set, every undo equal).
- `words.py --control` printed `CONTROL FIRED: 13 of 13` (MEASURED); `words.py` over the 4 frozen files and the frozen commit message printed `WORDS: clean (5 files)` (MEASURED).
- `hosted3.py`, `clone.py` and `run_step.py`: NEVER RUN by this drafter; each ran in kit B2374B's lane and in kit X163's (RELAYED: gate B2380 read the four hosted job logs of that lane's head).
- **The lane's working-directory form:** every tool above takes ABSOLUTE paths (`<clone>`, `<lane>`, `<src>`), none reads a relative path. The only relative paths are the ones `heavy.py` and `mutants_c3.py` hand to `dotnet` (a csproj under `tests/...`, `src/Datasec.Suite.Server`, `out/...`) and to `python3 -I build/...`: they resolve against heavy.py's fourth argument, the working folder, which for EVERY job of this lane is `<clone>` (never `<lane>`, never `<repo>`).

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-01_B2390_X167_STATUS.md`.
   - FIRST line `PROGRESS B2390-X167: PENDING`, written within your first 5 minutes.
   - **The REFUSE checks come FIRST.**
   - Copy the kit into `Briefs/` as `2026-12-01_B2390_X167_oxpd2-mailflow-hygiene.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots).
   - Print `date`, `LC_ALL=C uptime` and `df -g`.
   - **Target READY = Step 0 + 210 minutes; the branch push by Step 0 + 180, or STOP; HARD STOP = Stamp S7.**
   - The LAST line is a `WORKING:` line, updated after each step. STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup** (kit X163 Step 1's form, with these names):
   - `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. Then `cp -Rc '<src>' '<lane>/gate'`, and the sha256 values of THE TOOLS (with S8's): STOP unless all are equal. `mailflow_lane.py --self`: `SELF: 4 of 4 equal`, or STOP.
   - `words.py --control`: its last line must start `CONTROL FIRED: 13 of 13`.
   - The toolchain (FACTS 6). `gh api -X GET repos/datasecau/OXPd_2 --jq .private` must print `true`.
   - `clone.py '<clone>' seat`: three `equals the checkout's: True`. `rev-parse HEAD` must equal S2. `status --porcelain` 0 lines.
   - **The Mailflow folders' blob ids (18 rows) must equal S2's list, and the three `M` paths' blob ids must equal the OWNED PATHS table, or STOP.**
   - `switch -c b2390/x167-mailflow-hygiene`.
   - **BASE's hosted run:** `hosted3.py` with S2's numbers; its last line must be `HOSTED <BASE>: PASS`, or STOP (Tuesday's own run of `21764321` is in S2; read it, and run your own only if S2's BASE differs).
   - **BASE's local runs (HEAVY):** the locked restore with `CI=true` (rc 0, then 0 porcelain lines); the build (`0 Warning(s)`, `0 Error(s)`); the Mailflow test executable whole: `Total: 118` (DERIVED).
   - Write `predictions.txt` (sha256 printed) BEFORE any change: `CHECK mf: PASS (4 files)`; `Total: 139` with `Failed: 0`; `failed: 0`; `7 of 7` MATCH; `RULES: clean (<S2 rules + 1> files)`; `HOSTED <sha40>: PASS`.
2. **READ WHAT YOU BUILD ON** (READ WHOLE items 6 to 8). Write `<lane>/scratch/reading.md`: each FACTS-2 pointer at YOUR BASE by `grep -n -F` (a pointer not found is a STOP; a moved line is followed and named); each mutant row's OLD text by `grep -c -F` in its frozen file under `<lane>/gate/files/mf/` (must be 1; Step 3 repeats it in `<clone>`); the `ci.yml` restore, test, publish and `FLOOR=` lines; FACTS 3's census re-run by your own program over `tests/` (every `.cs` file naming `MailDraft`, `MailComposer` or `IsRefusal`). **If the source differs from this kit, follow the source and say so under DEVIATIONS.**
3. **GREEN ON THE FROZEN CODE.**
   - `mailflow_lane.py mf apply '<clone>' --dry-run`: last line `DRY-RUN mf: 1 would be added, 3 would be replaced`.
   - `mailflow_lane.py mf apply '<clone>'`: last line `APPLIED mf: 1 added, 3 replaced, 4 in the manifest`.
   - `git diff --stat` lists exactly the 3 `M` paths (55 insertions, 17 deletions) and `git status --porcelain` lists exactly the 3 `M` rows and the `??` row.
   - HEAVY build (`0 Warning(s)`, `0 Error(s)`). The Mailflow executable whole: `Total: 139`, `Failed: 0`. The whole solution `failed: 0` with `TIMEOUT=1800` (a hang in `Server.Tests` is not this lane's: `STOPPED: NEEDS TUESDAY Server.Tests hang <cell>`, never a re-run).
   - Write `cells.txt`.
4. **RED UNDER THE MUTANTS:**
   - Print the sha256 of `<lane>/gate/rows_mailflow.json` into STATUS and `predictions.txt` (it must equal THE TOOLS').
   - `mutants_c3.py '<lane>/gate/rows_mailflow.json' --list`: last line `LIST: 7 mutants, 1 suites, 38 cells`, or STOP.
   - One `run` call (`mutants_c3.py '<lane>/gate/rows_mailflow.json' '<clone>' '<lane>/keep' run '<lane>' 'B2390 seat X167'`). Its last line must read `MUTANTS: 7 of 7 MATCH, 7 of 7 undone equal`.
   - Then `mailflow_lane.py mf check '<clone>' <BASE>`: `CHECK mf: PASS (4 files)`; `git diff --stat` unchanged from Step 3; the build and the Mailflow executable once more, `Failed: 0`.
5. **THE CHAIN as the runner runs it** (kit X163 Step 5's form):
   - `git add` of exactly the 4 MANIFEST paths (by name, never `-A`); `git diff --cached --name-status <BASE>` prints 3 `M` rows and 1 `A` row.
   - The locked `--force` restore with `CI=true`, every lock file equal to its hash at BASE (`git diff --stat -- '*.json'` prints nothing).
   - Build; the whole solution `failed: 0`; the two `dotnet publish` lines of `ci.yml` into `<lane>/out/{linux,windows}`.
   - `release_guard.py` on each; print both `GUARD:` lines and the file list's difference against a publish of BASE: **no difference** (DERIVED: no project of the Server references the Mailflow library); any difference is a STOP.
   - `unittest discover -s build/tests` (`Ran <S2's unit> tests`, `OK`).
   - `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<S2's rules + 1> files)`.
6. **CHECKS before the commit:**
   - (1) `mailflow_lane.py mf check '<clone>' <BASE>`: `CHECK mf: PASS (4 files)` (re-fire one control: `mf check-range '<clone>' <BASE> <BASE>` must print `CHECK mf: FAIL 4`, every MANIFEST path missing).
   - (2) every cell label of THE NEW CELLS (`H01_`, `H02_`, `H03_`, `H04_`) by `grep -n -F` in its file (a label not found is a STOP); the file holds no byte outside printable ASCII and line feed (`words.py` prints it: 0) and each lone-half escape is still an escape (`/usr/bin/grep -c -F 'twohighs' '<clone>/tests/Datasec.Suite.Mailflow.Tests/MailHygieneTests.cs'` prints 1).
   - (3) `words.py` over the 4 added or changed files and the commit message: `WORDS: clean (5 files)`.
   - (4) B-number (`B2[0-9]{3}`) and three-digit seat id (`X1[0-9]{2}`) counts 0 over the four files and the commit message, underscore-aware: pattern `(?<![A-Za-z0-9])(B2[0-9]{3}|X1[0-9]{2})(?![0-9A-Za-z])` after splitting on `_` first; controls `_B2390_` and `_X167_` FIRE.
   - Then the scanner (gitleaks, kit B2259 Step 6 (b)) and `CodeQL local: NOT RUN`.
7. **Commit, push by sha, the hosted run** (kit X163 Step 7, its names changed):
   - ONE commit with EXACTLY the message in `<lane>/gate/message.txt` (sha256 in THE TOOLS; `git commit -F`; `words.py` clean over it, MEASURED; its subject is 203 characters, MEASURED `len`). Its text, whole:
     ```
OXPd Mailflow library: a draft reads each address list once and refuses half of a surrogate pair; the send's 5xx refusal rule and the plain-text body are marked as built, with cells for the rule as built

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
     ```
   - `git log --format='%h %ae | %ce'` shows ONE row whose two addresses equal the clone's `user.email` (compared in-process); the repo's own identity only, never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.
   - The neutral scan; `merge-base --is-ancestor origin/main HEAD` rc 0.
   - Push by sha to `refs/heads/b2390/x167-mailflow-hygiene` (no force). Read back by `gh api -X GET`: `ahead_by` 1, `behind_by` 0.
   - `hosted3.py <sha40> ... --wait` with S2's numbers moved by this lane (`--total <S2 + 21>`, `--rules <S2 + 1>`, the rest S2's), last line `HOSTED <sha40>: PASS`. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.**
8. **CONTEXT BAND AND HANDOVER:** at about 70% context, start no new step. At about 75%, stop at a safe boundary (files whole, processes stopped by pid, ports free) and write `<project>/1_Project_Definition/Briefs/2026-12-01_B2390_X167_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2390-X167: next <step> | done <steps>`.
9. **STATUS sections:** Step 0 | Toolchain | BLUF | PRIOR WORK | THE TOOLS | BASE | BASE'S RUNS | PREDICTIONS | THE READING | GREEN ON THE FROZEN CODE | THE NEW CELLS (every label by `grep -n`) | THE MUTANTS | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **LAST LINE on finish is EXACTLY one of:** `READY B2390-X167: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2390-X167: next <step> | done <steps>`.

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S2 to S8 | Tuesday's stamp |
| 1 | `<src>` (five programs, `mailflow_lane.py`, `files/mf/`, the rows file, `message.txt`, `heavy.py`); the origin; BASE's push run; S2's blob list | the drafter's scratch; Tuesday (S8); GitHub |
| 2 | the files at BASE; the frozen files in `<lane>/gate/files/mf/` | Step 1's clone and copy |
| 3 | the clone restored and built; `mailflow_lane.py` | Step 1 |
| 4 | the green tree; `mutants_c3.py` and the rows file | Steps 3, 1 |
| 5 | the green tree, mutants undone | Step 4 |
| 6 | the staged tree; `words.py`; the message | Steps 5, 1, this kit |
| 7 | the commit; `origin/main`; `run_step.py`, `hosted3.py` | Steps 6, 1 |

## FOR RECORDS (copy into STATUS as RELAYED; no text of yours in any project file)
- Mailflow library: a draft now reads each of its three address lists once and keeps and sends that read (owed item 210 closed by the cell that counts one enumeration per list); a lone half of a surrogate pair in a subject or body is refused like a control character and a whole pair is taken and sent as written (owed item 211 closed). Nine refused shapes and one accepted shape are pinned.
- **Owed item 212 stays OPEN:** the refusal rule is unchanged (a send answered with a final non-success status deletes its draft); its comment and README now say the rule for a 500, 502 or 504 is not settled; five more statuses (408, 409, 412, 502, 504) are pinned as built beside the landed 500. The deviation register row for exit E3.4 is still owed (the register draft holds none).
- Answer 11 (plain text): the body is sent as `Text`, pinned by landed cells C01 and C03 and shown by a mutant; the README marks the shipped app's body form UNMEASURED. **The deviation register draft holds no row for the plain-text body** (MEASURED): the records lane's.
- **Still open, not this lane's:** the 307 and other 3xx answers to a send; Graph's real behaviour on a send (no tenant run); the HTML body, its sanitiser and the print converter.

## FOR TUESDAY
- **THE GATE BRIEF** (G2, round 1 of 2; Tuesday commissions it): read `<BASE>..<head>` whole (1 added test file, 2 code-and-comment files, 1 README), the rows file and each mutant's reds, and `mailflow_lane.py check`'s line. Ask:
  - whether the constructor enumerates each list exactly once and uses only the copies afterwards (read `MailDraft.cs` constructor against H01 and the two list mutants), and whether a draft's public lists are still read-only;
  - whether `IsLoneSurrogate` is right for every position (start, end, adjacent halves, a pair inside a longer text), and whether H02's nine rows and H03 hold the boundary;
  - whether the comment and README on the 5xx rule say only what the item says and what is unsettled, and name no one;
  - whether any landed cell changed or any public member moved (the diff holds one new test file and comment, private-helper and constructor changes only);
  - whether a cell could pass with the fix gone (H01's first-read comparison and enumeration count; H02's exact type).
  Plus the hosted run on both legs. CodeQL: the pull request's own run.
- **Landing order:** no shared path with any other lane or seat; lands alone, in any order after BASE (rebase needs only the paths named in SHARED FILES AND MAIN).

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1). The last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it. `<src>/mailflow_lane.py`, `<src>/rows_mailflow.json` or `<src>/message.txt` does not hash to THE TOOLS'.
- Stamp S2 does not name a `main` sha40, or S2's `main` does not hold `src/Datasec.Suite.Mailflow/MailDraft.cs`, or holds `MailHygieneTests.cs`, or any `M` path's blob differs from the OWNED PATHS table.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows.** Also more than ONE `Datasec/OXPd2-X167` pane.
- The origin's `main` is not S2 at Step 1, or a branch named `b2390/x167*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse).
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## HEAVY
Kit B2259's HEAVY section applies **token for token** (RELAYED; read it there: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md`, section `## HEAVY` at line 244, MEASURED `sed -n 244p`), with its names changed to `<lane>` and `'B2390 seat X167'`, and ONE change: **this lane has NO unlocked restore; every restore carries `CI=true`** (no lock file changes). In short:
- every heavy job goes through `<lane>/gate/heavy.py`, in the foreground, ONE at a time, under runner v3 (S8), its working folder `<clone>` (THE TOOLS: the working-directory form); a job is `python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2390 seat X167' <label> '<clone>' [K=V ...] -- dotnet <arguments>` (or a test executable's absolute path and `-noColor`), a new label for every job;
- `ORPHAN` lines are ended by pid only;
- allow 30 minutes of waits a job and about 120 in all (about 30 jobs, DERIVED: Step 1 4, Step 3 4, Step 4 14 + 2, Step 5 5; four to five seats share the two slots);
- one simple command per shell call;
- a long run (the whole solution, the mutants, `hosted3.py --wait`) is ONE background call.

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call. No person signed in anywhere: every name in a cell is synthetic. No mail is sent.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **Source beats this kit for pointers and counts; a FROZEN byte, a cell's assertion, a frozen sentence or a mutant row is never changed by you.** **No invented fact:** every statement about Microsoft Graph, .NET, HTTP or the browser carries its source or UNMEASURED ("the fake answers ..." is an assumption, never "Graph answers ..."). Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no spend, no printer, no tenant, no mailbox.**

## HOLDS
- No path outside the property. No file deleted or renamed. No landed test line changed. **No public member added, removed or renamed; no signature changed.**
- **No package. No `ProjectReference`. No line in the slnx, `.gitignore` or `ci.yml`. No file under `build/**`, `contracts/**`, `deploy/**` or `packaging/**`, or in any folder named in "You do NOT". No `InternalsVisibleTo` added. No change to `FLOOR`.**
- No test `Timeout`, retry, platform condition or environment switch. No socket. No reflection.
- A mutant is never committed. The rows file never sits inside `<clone>`.
- No download, `sudo`, `brew` or `apt-get`. **No test selector.** No git identity override.
- No real or real-looking address, id, name or token.
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, a key folder or the NAS library.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- No az, docker or ssh of your own.
- **No repository text that names who decided anything. No customer-facing word. No third party's name in a repository file.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q1: the seat's model.** Default: Opus (`<project>/CLAUDE.md:7`). Alternative: Sonnet (the commission's lane label); cost: it runs against the project's own model line unless Tuesday overrides it, and the launch line changes to `BRIEF_SEAT_LEVEL=sonnet`.
- **Q2 (STOP-CLASS for the product owner's matter): item 212.** Default: the refusal rule is NOT changed; only marked and pinned (D3). The rule that a send answered 500, 502 or 504 deletes its draft is built on his tap of no duplicates and the item says the choice and the deviation row are his before phase 3 exits. Alternative: change `IsRefusal` so 500, 502 and 504 end as an outcome unknown with the draft kept (the item's own "alternative for a later slice"); cost: it needs his word first (a card), landed cell C10's 500 row and H04 change, and a second kit. Do not stamp the alternative without his word.
- **Q3: the gate.** Default: ONE G2 gate (the code is the follow-up of a gate that measured it; no sign-in surface). Alternative: G1 (the draft's checks guard what a user's text sends to a mailbox); cost: a second reader and a re-draft of the gate brief.
- **Q4: answer 11 and the register.** Default: no code, a README marking, one mutant; the missing deviation-register row for the plain-text body and the E3.4 row go to the records lane or to Tuesday's own list (MEASURED: the register draft holds neither). Alternative: this lane records them; cost: it breaks the "no records file" hold and needs the records lane's tool.
- **Q5: new file and class (D5).** Default: yes. Alternative: append H01 to H04 to the landed `ComposeTests.cs`; cost: a landed file changes and C-numbers move.
- **Q6: scope of the 5xx pin.** Default: five statuses, none 3xx (D3). Alternative: also 307 (the item names it); cost: the layer's 3xx handling is read by the seat first, and the cell may be red on BASE (then STOP).
- **Q7: names and window.**
  - Default: `X167`, `b2390-x167`, `b2390/x167-mailflow-hygiene`, pane `Datasec/OXPd2-X167`.
  - READY at Step 0 + 210, push by Step 0 + 180, one gate round 1 of 2. It may run beside every live seat and lane A and lane C (no shared path; they share the two heavy slots).

## NOT DECIDED BY THIS KIT (for Tuesday)
1. Whether lane A's and lane C's kits (seats X166, X168) own any of the four paths (compare at the stamp; the drafter proved the folders disjoint from the plan's rows).
2. The panel's Mailflow screens (the product owner's Gate B) and any HTML body.

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 18:51 AEDT 2026-12-01 by Tuesday s355: the kit read whole (Read tool, lines 1-659 in two pages); re-printed at source by gh api -X GET raw at 21764321 (command printed 18:50:54): MailDraft.cs:45 'if (to.Count + cc.Count + bcc.Count > MaxRecipients)', :51 'foreach (string address in to.Concat(cc).Concat(bcc))', :74 'To = [.. to];', :76 'Bcc = [.. bcc];', :114 'private static bool IsText(string text, bool lines)', :116 'foreach (char c in text)'; MailComposer.cs:94 the refusal catch, :124-:125 IsRefusal 'kind is GraphFailure.HttpStatus or GraphFailure.Unauthorized;', :136 'writer.WriteString("contentType", "Text");'; README.md:67 the draft bullet, :78 the new-mail send bullet, :116 'The body is plain text only; ...'. Each of the 7 mutant rows' OLD text counted 1 in its frozen file by a python3 -I program.
- (S2) BASE (the origin's `main` sha40 at the stamp; its hosted numbers for Step 1 (`--total`, `--rules`, skipped, `--unit`, `--floor`, guards; RELAYED for `21764321`: 3767, 948, 4, 21, 121, 121, 34, 35); the blob ids of the Mailflow source and test folders at BASE (18 at the predicted BASE, `<d>/owned_blobs.txt`) and of the three `M` paths; open pull requests; `matching-refs/heads/b2390`; the FACTS-2 pointers and each mutant OLD text count re-printed at BASE): main 21764321695af27d50539d0b32dceed20dce7e28 (gh api commits/main 18:50:54); hosted numbers for Step 1 RELAYED from Tuesday's hosted3.py of 21764321 (PASS): --total 3767, --rules 948, skipped 4 linux and 21 windows, --unit 121, --floor 121, guards 34 and 35. The Mailflow source and test folders hold 18 blobs at BASE, each sha present in <d>/owned_blobs.txt, MailHygieneTests.cs absent; M paths MailComposer.cs d5b4704a732fce6de06882aa1960a2576bebe2ab, MailDraft.cs 13de99d4382920172d84805cc2ccb658de98812c, README.md 41a1f266bab50b3f3ca0655daef827ca066580f3 (all equal the OWNED PATHS table). Open pull requests 0; matching-refs/heads/b2390 0 rows.
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; the slot folders; `heavy-slots`): live Datasec/OXPd2 panes, each allowed beside this one: X162 (%976, Server folders), X163 (%979, OneDrive test file and two Callbacks texts), X164 (%973, Onboarding), X165 (%970, Adapters.Oxpd1), R370 (%982, records, READY and idle) and R371 (%985, records only); none owns a Mailflow path (the drafter's disjoint.py, 35 pairs, 0 overlaps). Lane A's kit (X166) owns Agents Accessories paths and waits for X162; lane C (X168, Teams folders) is disjoint by the same program run. <lane> .tools/b2390-x167 absent (ls of .tools/b2390* shows only b2390d-r371); heavy-slots reads '2' and a line feed (od -c).
- (S4) Q-ANSWERS (Q1 to Q7): Q1 Opus; Q2 the default: the refusal rule is NOT changed, only marked and pinned (the 500/502/504 rule is the product owner's to rule before phase 3 exits; no alternative is stamped); Q3 ONE G2 gate, round 1 of 2; Q4 the default: the deviation-register rows (plain-text body, E3.4) are NOT this lane's, Tuesday keeps them as an owed records item; Q5 yes, a new file and class; Q6 five statuses, no 3xx; Q7 names and window as written. All Tuesday's calls as coordinator, none the product owner's.
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): from the first final line of X163 or X165 (a heavy slot freeing) until 21:00 AEDT 2026-12-01 (the latest start); load1 7.98 at the stamp; live build seats beside: X162, X163, X164, X165; one waiter (launch_when_cool.sh) for this launch.
- (S6) PORT BLOCK AND MODEL RECEIPT (no port: no socket; level; both variables inside the quotes): no port (no socket: the fake handler answers in process); model claude-opus-5-5, level opus; CLAUDE_CONFIG_DIR and BRIEF_SEAT_LEVEL inside the quotes as the kit's launch line.
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 210; push by Step 0 + 180; hard stop Step 0 + 240): latest start 21:00 AEDT 2026-12-01; HARD STOP 00:51 AEDT 2026-12-02 (stamp plus 6 hours, printed by date -v+360M; the kit's Step 0 + 240 also applies, whichever comes first).
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it; runner v3 `df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28`, RELAYED from kit X163 S8): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28: <src>/heavy.py was already placed by the drafter (Tuesday's cp -n returned 1 for an existing file) and hashes to runner v3 (shasum -a 256 at the stamp); the other eight tool hashes equal THE TOOLS.

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 allows, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X167 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-01_B2390B_SEAT-X167_oxpd2-mailflow-hygiene.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X167` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-01_B2390_X167_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s355 at 18:51 (Read tool, whole kit)
