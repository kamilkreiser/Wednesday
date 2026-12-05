TICKS B2706E: 194 open owed | FIXED 4 | OPEN 64 | CANNOT TELL 126 | control 382 = OPEN | main 5ba45756 (unmoved) | INPUT TO R428, NEVER A TICK

# B2706 lane E: owed items fixed at main but not ticked (read-only drafter, no kit)

**Clock:** the drafter's first `date` printed `Sun  6 Dec 2026 10:06:46 AEDT`; the table was built after `10:16:58 AEDT` (both from `date`).
**Output is input to R428 only.** No item is ticked here. R428 rules each FIXED row, and its CAVEAT where one is given.

## 1. Frame, predicate, instruments

- **BASE:** `git ls-remote origin refs/heads/main` (OXPd_2's own checkout, read only) printed `5ba45756fabadd0c7a90c87860b88cab49102cb2`, the commission's BASE. **Main has not moved.** The local checkout is stale (local `origin/main` = `7e1a01cf`, the initial commit; `cat-file` on 5ba45756 failed), so the tree and history were read from GitHub by `gh api -X GET` under OXPd's own `GH_CONFIG_DIR`:
  - Tarball of 5ba45756: 1389 entries. The key-path filter (`certificates/`, `.key`, `.pem`) matched 0. 1132 files were unpacked to scratch with those exclusions anyway. `diff -rq` against the sweep's `d2705/src` printed nothing, so the two trees are equal.
  - `commits?sha=5ba45756`: 208 commits, 0 merges (squash history). Each was fetched by `commits/<sha>` (208 of 208 OK). 2080 file entries in all; 111 carry no patch (large or binary files), so the patch walk could not see inside those.
  - `pulls?state=all`: 210 PRs, 207 merged.
  - Stand-ins for `git log -S` and `-L`, since the local repo cannot run them: `logS.py` counts a literal in the `+` and `-` lines of each commit's patch (the `-S` stand-in). `track.py` walks each named line through every later patch hunk (the `-L` stand-in).
- **BACKLOG:** `<OXPd_2>/BACKLOG.md`, sha256 `5b95ace5...` (the same bytes as the sweep's copy). It was copied to scratch with `cat >`.
- **The count of open items, by program** (`items.py`). An item is a line matching `^(\d+)\. - \[( |x|X)\] ` under `## Owed` (the file's only `## ` heading before line 2999). An item is open when the box holds a space.
  - Result: **384 items, 194 open, 190 ticked.** 194 + 190 = 384. Open items outside `## Owed`: 0.
  - Cross-check: `grep -c '^[0-9]+\. - \[ \]'` printed 194 and `grep -c '^[0-9]+\. - \[[xX]\]'` printed 190. This equals the sweep's `bl.py` (`384 194`).
- **Classes:**
  - **FIXED:** every change the item's own close asks for is present at BASE, with file:line now and the commit or PR that made it (found with the `-S` stand-in).
  - **OPEN:** the asked change is absent at BASE. Either a targeted re-read found it missing (29 items, "manual"), or no commit after the item's last cited read touches any path the item names (35 items, "auto": the named lines are unchanged since the records last read them open).
  - **CANNOT TELL:** the item cannot be settled from the repository tree. Either it is a multi-point record item whose paths changed since (each point needs its own read), or its close lies outside the repo (Azure, VM, the device, Jira, a machine, a decision, a credentials read).
- **How "last cited read" is found:** the item's latest commit, where its text names a sha or a PR number (PR number mapped to its squash commit). Where the text names neither, the discovery date minus one day is used (UTC commit dates against AEDT filing dates, so the window errs wide).

## 2. Totals, with the control

| class | count | of which |
|---|---|---|
| FIXED | **4** | 137, 254, 263, 305 (each with a CAVEAT: a records note kept it open) |
| OPEN | **64** | 29 re-read by hand at BASE, 35 by "named paths untouched since the item's last read" |
| CANNOT TELL | **126** | 85 multi-point record items (84 with paths touched since, 1 with no repo path); 41 with the close outside the repo or not readable by this lane |
| **total** | **194** | equals the open count |

**Control (an item known open: 382), classified OPEN.** Its WHERE re-read at BASE:
- `src/Datasec.Suite.Server/Panel/PanelRoutes.cs:810` still answers `ErrorAsync(context, StatusCodes.Status503ServiceUnavailable, PanelError.General)`.
- `ServerHost.cs:199` maps `HubPaths.Microsoft` to it.
- `SignInPromptPage.cs:18` holds the link.

The program would have printed FIXED had the 503 stub been replaced. It was not.

## 3. The four FIXED, for R428 (each is a proposal, never a tick)

- **137.** The close is "until a bound lands or the cause is found", and the bound has landed.
  - `BoundedAsync` is at `tests/Datasec.Suite.Server.Tests/HostRig.cs:272`. It wraps the host start at `:143` and the stop at `:163`.
  - It was added by `7d652c5f` (PR 59): the `-S` stand-in printed `+3 -0` there, the first commit adding it.
  - Every Server cell has carried a 120 s timeout since `e5322eb4` (PR 97).
  - **CAVEAT:** the records pass of 2026-11-29 read PR 59 and kept 137 open, filing the bound's own limit as owed 164 (which stays CANNOT TELL: its close is a cause found). R428 decides whether 137 closes on its own wording and leaves the hang to 164 and 247.
- **305.** The close names three things:
  - (a) The composition rig's certificate made public-only. `tests/Datasec.Suite.Server.Tests/CompositionRig.cs:93` now reads "Public only (no CopyWithPrivateKey, so no temporary keychain on macOS)", added by `b7757fef` (PR 159): `+1 -0`, the only commit adding it.
  - (b) The fixed-shape makers made once per run, and (c) the keychain count proved. Both are in PR 159 by the records note of 12-04 (2016 keychains made down to 556; 25 left down to 3-4; totals unchanged).
  - That note left (a) "not read". This read closes that gap.
  - Not asked by the close, and unchanged: the host start's own certificate (`src/Datasec.Suite.Server/Composition/StoreCertificate.cs:77`-`:82`, a keyed PKCS#12 import).
  - The test makers' review findings are owed 307, which stays OPEN.
- **254.** Point (1), the refusal sentence, was rewritten by PR 118 (`3df3e75b`):
  - It is now `src/Datasec.Suite.Mailflow/README.md:98` ("is not a 401, 429 or 503 is a refusal here ... as is a 401 that stood"; `+1 -0` in 3df3e75b) and the comment at `MailComposer.cs:228`.
  - Its review read it closed as asked (C-186).
  - Points (2) and (3) are "recorded with no action by the reviewer's reading" (the item's own Why).
  - **CAVEAT:** the 12-02 note kept it open because "its own text names no change as its close". The 500/502/504 rule stays in 212, which is OPEN.
- **263.** Point (2), the optional wording, landed in PR 176 (`565ed30c`):
  - It is now `src/Datasec.Suite.Mailflow/README.md:88` ("or no token: none could be had, or a 401 stood"; `+1 -0` in 565ed30c).
  - Points (1) and (3) are "recorded with no action" (the Why and the 12-05 note).
  - **CAVEAT:** the 12-05 note kept it open. Nothing else is owed by its text.

**Near misses (OPEN, part fixed):**
- 85: summary narrowed by PR 54; the cap is not built.
- 155: lab half done by PR 172; the client half is not built.
- 295: Entra sentences done by PR 184; the Server half is not built.
- 302: README done by PR 184; host wiring M4/I3 not built.
- 313: server part done by PR 191; lab row owed, lane OXL.
- 274: three of four parts done; one start of the edition's host is left.
- 27: pin done; the ship decision is not taken.
- 20: the script is built; the runbook does not name it, and the flagged-message decision is not taken.
- 14: release mode built; no job runs it on the packaged folder.

The records have each of these as "in part" already.

## 4. Sweep marks re-read at source

- **"384 items, 194 owed open" (MEASURED):** holds (§1).
- **"main 5ba45756" (MEASURED):** holds (ls-remote).
- **B5's "A full scan ... was NOT run (UNMEASURED)":** this file is that scan.
- **Sweep MEASURED lines relied on here:**
  - 364: `SharePointRoutes.cs:34`-`:35` "each by a new handle". Re-read here, holds.
  - 267: R07 at `PrintTests.cs:120`. Re-read here, holds: `Assert.Single(stub.Seen)` is at `:131`, with no wait on the stub's signal.
  - 306 and 313: taken from the sweep, not re-read line by line here (marked so in their rows).
- **Sweep's 275 (OPEN by the records' 12-06 note):** the auto class agrees. No commit after PR 206 touches its paths, and the note's reading (five minutes is a chosen bound) stands.

## 5. UNMEASURED and limits of this method

- **What CANNOT TELL is.** It is not "probably fixed": 84 of its 126 are multi-point record items ("The landing of pull request N ... the other record points") whose named folders changed since. Each point would need its own read against its own close. The records passes have been closing these point by point ("Closed in part", "Evidence added").
  - 25 of the 85 multi-point items name a device, tenant or service run as the owner of a point, so they cannot close on code alone.
- **What the auto-OPEN rule assumes.** It reads path changes, not intent. A fix made in a file the item does not name would be missed (a FIXED read as OPEN).
- **Line tracking.** The patch walk loses a line when a commit has no patch (111 file entries); it then says "changed".
- **Outside the repo.** Design documents, the register, the runbook and the launcher are read from the live project folder (they are not in git). No Jira, Azure, VM, device or credentials read was made. 140 and 378's attachment half belong to lane B.
- **Not read:** the decision queue, the records files beyond BACKLOG, X298 and X299's clones (they hold 5ba45756, and were not opened under the in-flight rule), and every `.tools/` seat folder.

## 6. Outside the fences (disclosure)

- Writes: only this file, plus scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s447/d2706e/`. The scratch holds:
  - data: `BACKLOG.md`, `ox.tar.gz`, `tarlist.txt`, `src/`, `commits.tsv`, `c/*.json` (208), `prs.jsonl`
  - programs: `items.py`, `scan.py`, `track.py`, `cond.py`, `pp.py`, `logS.py`, `classify.py`
  - outputs: `items.json`, `scan.json`, `track.json`, `cond.json`, `digest.txt`, `changed27.txt`, `ticks.tsv`, `table.md`
- No `cd`, no build, no test, no az, no mail, no board, no Jira, no decision_queue.
- Two hook refusals, and nothing was written by either:
  - A first call held a `cd`; it was re-issued without one.
  - A `cp` whose source path held an unquoted `!` was read by pathguard as a write into OXPd_2; it was re-issued as `cat '<quoted path>' > scratch`.
- Git in OXPd_2: `ls-remote`, `rev-parse`, `cat-file`, `log`, `for-each-ref`, `remote -v` only, each with `--no-optional-locks`. The `cat-file -e` probe over `.tools/*/clone` touched X298 and X299's object stores read-only, to find a clone holding 5ba45756. The two that do (`b2701a-x298`, `b2702a-x299`) were then left alone.

## 7. The 194 rows

### FIXED (4)

| # | item (title, cut) | evidence at 5ba45756 |
|---|---|---|
| 137 | Tests (landed before pull request 51): a whole-solution `dotnet test` on macOS arm64 can h... | bound landed as the item's own close names ('until a bound lands or the cause is found'): HostRig.cs host start/stop bounded at 60 s (`BoundedAsync`, now `tests/Datasec.Suite.Server.Tests/HostRig.cs:272`, called for the start at `:143` and the stop at `:163`; first added by 7d652c5f, PR 59, -S +3 -0; the item's anchors :108/:171 replaced by that commit by patch walk), and every Server cell 120 s (PR 97, e5322eb4). CAVEAT: the records pass of 2026-11-29 read PR 59 and kept the item open (cause not found; limit filed as owed 164). R428 rules. |
| 254 | The landing of pull request 111 (the Mailflow library: a draft reads each address list onc... | every actionable point done: point (1) (the refusal sentence) rewritten by PR 118 (3df3e75b; `src/Datasec.Suite.Mailflow/README.md:98` 'is not a 401, 429 or 503 is a refusal here ... as is a 401 that stood', -S +1 -0 in 3df3e75b; comment now `MailComposer.cs:228`), read closed as asked by its review (C-186); points (2) and (3) are 'recorded with no action by the reviewer's reading' (the item's own Why). CAVEAT: the 12-02 note kept it open as 'its own text names no change as its close'. R428 rules. |
| 263 | The landing of pull request 118 (the Mailflow library's refusal sentence names the final s... | every actionable point done: point (2) (optional wording) landed by PR 176 (565ed30c; `src/Datasec.Suite.Mailflow/README.md:88` 'or no token: none could be had, or a 401 stood', -S +1 -0 in 565ed30c), and points (1) and (3) are 'recorded with no action' (the item's Why and the 12-05 note). CAVEAT: the 12-05 note kept it open. R428 rules. |
| 305 | Tests on this Mac: the tests' certificate makers create a temporary keychain for each cert... | the close names (a) the composition rig's certificate public-only: `tests/Datasec.Suite.Server.Tests/CompositionRig.cs:93` now reads 'Public only (no CopyWithPrivateKey, so no temporary keychain on macOS)', added by b7757fef (PR 159; patch -S count +1 -0, the only commit adding it); (b) the fixed-shape makers once per run and (c) the keychain count, both in PR 159 by the 12-04 note (2016 -> 556 made, 25 -> 3-4 left, totals unchanged). The 12-04 note left (a) 'not read'; this read closes that gap. Not asked by the close: the host start's certificate (`StoreCertificate.cs:77`-`:82`, keyed PKCS#12 import, unchanged). |

### OPEN (64)

| # | item (title, cut) | evidence at 5ba45756 |
|---|---|---|
| 1 | The bundle tool (HP's SPU) in the pipeline, and a test bundle built with it | `.github/workflows/ci.yml` holds 0 lines matching spu/bundle (control: 'dotnet' 17) |
| 2 | The SHA-256 fingerprint of the real SDK development CA in the deny-list | `build/denylist/dev_ca_sha256.txt` 6 lines, 0 non-comment |
| 10 | The test framework brings a telemetry extension as a transitive package | telemetry still named in 33 of 33 `packages.lock.json` (control xunit 33); no other framework chosen |
| 12 | The repository rules read lines, not YAML | `build/repo_rules.py` imports hashlib, os, re, subprocess, sys only (no YAML parser); its Limits line 69 says 'the checks read lines, not YAML' |
| 14 | The release guard has no release mode | ci.yml calls release_guard.py at :81, :87, :116, :120, none with `--release` |
| 20 | No script in the repository scans a squash message, and a flagged message on `main` could ... | script exists (PR 16); `SETUP_RUNBOOK.md` names `squash_scan` 0 times (control 'squash' 4); the flagged-message decision not taken |
| 21 | The second scan's own checks, its planted count and its speed | ci.yml:216 still tests one sum `-eq 25` (the 12-02 note's open half) |
| 26 | The launcher does not export the dotnet home and package variables, and the runbook's laun... | `Launch_Claude.command` exports DOTNET_ROOT (:45) but holds 0 of DOTNET_CLI_HOME / NUGET_PACKAGES |
| 27 | The published folders hold `.pdb` files and a `web.config`; `actions/setup-dotnet` is pinn... | pin half met (12-05 note); whether .pdb/web.config ship is undecided; no packaging job |
| 28 | The lane branch is still on the origin | `git ls-remote origin` still lists refs/heads/b1764/wp03-ci-skeleton 6e2629bc |
| 37 | The secret store could not list past an unreadable record: closed by pull request 11 for t... | no call of `ListAll(`/`DeleteUnreadable(` under src/ outside `Datasec.Suite.Secrets/` (control: ListAll in LocalSecretStore.cs, ISecretStoreInventory.cs) |
| 39 | The logging deny-list after its landing: the third check's record points, not yet filed | named repo paths 1; no commit after PR 2 (the item's last cited read) touches them |
| 41 | The card decoders after their landing: the second review's record points, not yet filed | named repo paths 1; no commit after PR 3 (the item's last cited read) touches them |
| 42 | The secret store's list-and-remove members after their landing: the readers' open points a... | named repo paths 2; no commit after PR 26 (the item's last cited read) touches them |
| 56 | The Universal Print registration lane's checks, not yet in the runbook, and two wording po... | named repo paths 1; no commit after PR 17 (the item's last cited read) touches them |
| 85 | OXPd 1.x read client: the work after the answer's body (the parse, the mask and the record... | `MaxAttributes/attributes per element` 0 in src/Datasec.Suite.Adapters.Oxpd1 (control MaxAnswerBytes 2+1+3); the named follow-up is not built |
| 152 | Lab tool oxpd1 undo-owed (after pull request 55): a run folder it can list but not enter (... | named repo paths 2; no commit after PR 208 (the item's last cited read) touches them |
| 155 | Lab tool oxpd1 write (after pull request 56): a second `id` inside a record element whose ... | PRs 194 and 207 (the only later commits on the client/lab paths) change 0 mask lines; the client half is not built |
| 159 | Server: a serial's hash is held in memory until the process ends, so a credential re-issue... | `src/Datasec.Suite.Server/README.md:72`-`:74` text was added by PR 57 itself (0ca8c655, the item's own anchor), not since; no design for re-issue landed |
| 174 | The landing of pull request 65 (the Bicep template of the mock client environment's founda... | named repo paths 2; no commit after PR 94 (the item's last cited read) touches them |
| 203 | Universal Print registration: a certificate the completion reader accepts can give a devic... | named repo paths 2; no commit after PR 81 (the item's last cited read) touches them |
| 205 | The landing of pull request 79 (the Universal Print registration's second part: the device... | named repo paths 3; no commit after PR 81 (the item's last cited read) touches them |
| 212 | Mailflow library: the plan's exit E3.4 (a send failure after the draft is made leaves no d... | `DEVIATION-REGISTER_DRAFT.md:42` DEV-24 still describes the old 500/502/504 rule and reads NEEDS APPROVAL |
| 228 | The landing of pull request 92 (the lab echo reads its credentials file once; the token ho... | `tests/Datasec.Suite.Lab.Tests/Oxpd1/LabPipe.cs` changed by no commit after PR 92 (added there, e65aed7d); release still `Task.Run` open (:58-:64) |
| 257 | The landing of pull request 112 (the Teams module refuses a channel message's web address ... | named repo paths 4; no commit after PR 119 (the item's last cited read) touches them |
| 258 | Requirement on the host slice of the card path, before the host wires the card decoder: th... | `Oxpd1CardDecoder` named only in `Oxpd1.Agents/Accessories/` (2 files); no host file calls it |
| 264 | The landing of pull request 119 (the Teams module: cells for DEL and the C1 controls in a ... | named repo paths 2; no commit after PR 119 (the item's last cited read) touches them |
| 265 | The landing of pull request 120 (the OXPd 1.x card path's cells: an owned accessory event ... | named repo paths 1; no commit after PR 120 (the item's last cited read) touches them |
| 267 | Lab tests: the cell `PrintTests.R07` (a printer that never answers ends within the time-ou... | `PrintTests.cs:120` R07 still ends on `Assert.Single(stub.Seen)` at :131 with no wait on the stub's signal |
| 270 | OXPd 1.x client (after pull request 124): the Agents folder's request readers do not apply... | named repo paths 2; no commit after PR 187 (the item's last cited read) touches them |
| 274 | Release guard and the OXPd 1.x edition (after pull request 127): the rule G4 sees a route ... | only PR 208 (release tests) touched the named paths after the 12-05 note; one start of the edition's host is still owed |
| 275 | Mailflow library (after pull request 128): the reconcile sends a second message whenever i... | named repo paths 3; no commit after PR 208 (the item's last cited read) touches them |
| 277 | SharePoint library (after pull request 129): a definite refusal of an upload piece is trea... | named repo paths 2; no commit after PR 157 (the item's last cited read) touches them |
| 280 | Panel shell (after pull request 131): the landed pages take the design system's colours, l... | named repo paths 3; no commit after PR 202 (the item's last cited read) touches them |
| 284 | The next M577 button test (with the device run of first-run row 4, owed item 147): five di... | named repo paths 1; no commit after PR 130 (the item's last cited read) touches them |
| 289 | Server tests: the cell CompositionCellTests.W11 ended at its 120-second bound in three loc... | named repo paths 1; no commit after PR 190 (the item's last cited read) touches them |
| 292 | Lab cell R07 and Server cell W11 (after pull request 139): the load runs did not reproduce... | named repo paths 3; no commit after PR 177 (the item's last cited read) touches them |
| 295 | Server host (after pull requests 143 and 152): the sign-in module says a refresh sends the... | `HostingStartup`/'hosting startup' 0 in src/Datasec.Suite.Server (Server half not built) |
| 302 | Device-code sign-in (after pull request 151): a read buffer is not cleared when a time-out... | `DeviceCodeSignIn` named by no src file outside Identity.Entra: the host wiring (M4, I3) is not built |
| 303 | Universal Print pick page (after pull request 153): a row's Print button also sends every ... | named repo paths 3; no commit after PR 210 (the item's last cited read) touches them |
| 306 | Graph, SharePoint and onboarding libraries (after pull request 157): a status read answere... | sweep B2705 MEASURED `SharePointFiles.cs:209`-`:221` unchanged in kind; lane OXG queued |
| 307 | Tests' certificate makers (after pull request 159): the Lab cell W09's red at the head has... | named repo paths 3; no commit after PR 159 (the item's last cited read) touches them |
| 313 | Panel entry and hub sign-in GETs (after pull request 165): a missing sign-in setting is no... | sweep B2705 MEASURED the lab row still owed (`Oxpd1ButtonPostTests.cs:21`-`:24`); lane OXL queued |
| 314 | Universal Print settings and registration pages (after pull request 166): the policy refus... | named repo paths 2; no commit after 2e356dc0 (the item's last cited read) touches them |
| 323 | Panel PDF protection page (after pull request 180): whether the printer's browser offers t... | named repo paths 2; no commit after PR 182 (the item's last cited read) touches them |
| 324 | Panel common option pages (after pull request 180): three duties of the host, which is not... | named repo paths 3; no commit after PR 182 (the item's last cited read) touches them |
| 349 | OXPd 1.x scan options profile reader (seen at pull request 194): five checks of the reader... | named repo paths 2; no commit after 2e356dc0 (the item's last cited read) touches them |
| 363 | SharePoint scan column values (seen at pull request 200, C-309): values the host accepts t... | named repo paths 1; no commit after PR 200 (the item's last cited read) touches them |
| 364 | SharePoint routes summary (seen at pull request 200, C-309): the scan paragraph says each ... | `SharePointRoutes.cs:34`-`:35` still reads 'each by a new handle' (this read) |
| 365 | SharePoint scan cells (seen at pull request 200, C-309): three branches have no cell: the ... | named repo paths 2; no commit after PR 200 (the item's last cited read) touches them |
| 366 | Universal Print release core texts (seen at pull request 201, C-310): three summaries and ... | named repo paths 2; no commit after PR 201 (the item's last cited read) touches them |
| 367 | Universal Print release, the host's half of owed item 301 (after pull request 201, C-310):... | named repo paths 2; no commit after PR 201 (the item's last cited read) touches them |
| 371 | SharePoint texts cell (seen at pull request 203, C-312): cell SP11 counts the texts, so it... | named repo paths 1; no commit after PR 203 (the item's last cited read) touches them |
| 374 | Mailflow README (seen at pull request 205, C-314): its Limits sentence that no project und... | `src/Datasec.Suite.Mailflow/README.md:162` 'No project under `src/` calls `ReconcileSendAsync` yet'; callers outside Mailflow 0 |
| 375 | Mailflow reconcile (seen at pull request 206, C-315): the restamp of a reference's age whe... | named repo paths 3; no commit after PR 208 (the item's last cited read) touches them |
| 376 | Lab oxpd1 README (seen at pull request 207, C-316): its Limits line on a run folder that c... | named repo paths 3; no commit after PR 208 (the item's last cited read) touches them |
| 377 | Release check cell K25 and its docstring (seen at pull request 208, C-317): no landed row ... | named repo paths 1; no commit after PR 208 (the item's last cited read) touches them |
| 378 | Design documents 02 and 03, the screen requirements matrix and the deviation register (aft... | `DEVIATION-REGISTER_DRAFT.md:33` still cites `02:81` (3 hits) |
| 379 | Device-code sign-in cell DC19 (seen at pull request 209, C-319): the refusal of a read abo... | named repo paths 2; no commit after PR 210 (the item's last cited read) touches them |
| 380 | Universal Print release on the host (seen at pull request 210, C-320): two guards of the r... | named repo paths 3; no commit after PR 210 (the item's last cited read) touches them |
| 381 | Universal Print texts after pull request 210 (C-320): three texts still say the host serve... | named repo paths 3; no commit after PR 210 (the item's last cited read) touches them |
| 382 | Microsoft sign-in from the M577 panel (seen at the printer session of 2026-12-06, C-321): ... | CONTROL: `PanelRoutes.cs:810` still answers 503 PanelError.General; `ServerHost.cs:199` maps it; `SignInPromptPage.cs:18` the link |
| 383 | Panel screen time-outs (the product owner's words of 2026-12-06, C-323): a panel screen ti... | filed after main's last move (PR 210 merged 2026-12-05 21:22Z = 08:22 AEDT 12-06; filed from words of 08:34); main unmoved |
| 384 | Panel entry page (the product owner's words of 2026-12-06, C-322): the page Sign in to thi... | filed after main's last move (as 383); main unmoved |

### CANNOT TELL (126)

| # | item (title, cut) | evidence at 5ba45756 |
|---|---|---|
| 5 | The container image has never been built on this machine | a machine fact (image never built on this machine): not readable from the tree |
| 6 | The Windows leg has never been run on this machine | a machine fact (Windows leg never run on this machine) |
| 8 | A first launch of `Launch_Claude.command` by a person | whether a person has launched the launcher is not in the tree |
| 13 | Whether a newer .NET 10 SDK patch than `10.0.404` exists | needs a lookup of .NET SDK releases (not allowed); global.json still 10.0.404 |
| 15 | No check is required by a repository setting | a repository/organisation setting; not read by this lane |
| 16 | The secret scanner's own limits | a decision on the scanner's limits; no record read |
| 17 | The R5 hash half cannot run on a runner | a runner constraint and a decision; no record read |
| 18 | Whether hosted minutes on this private repository are billed | billing not readable |
| 24 | The workflow language is not analysed by code scanning | an organisation code-scanning setting; not read |
| 25 | The standing review rule for pipeline and build files is not written into the project's ru... | the coordinator's rules file; not read |
| 29 | Four Jira Task texts name no requirement row | Jira task texts; not read by this lane |
| 30 | What no review measured | needs a machine, a capture or a right |
| 31 | Corrections proposed by the two source reads of the evening of 2026-11-20: eight of the ni... | design-document corrections; the documents were not read against the nine points |
| 32 | Two facts from the source read of the SDK folder that bear on work in flight | needs a printer or the simulator |
| 33 | Open points of the first reviews of wave 1 and the four builders' first proposed record li... | multi-point record item; named paths touched since PR 40 by 155 commits (41,42,43,44,45,46,...); each point needs its own read |
| 34 | The local secret store after its landing: the second review's eight Minor findings, the bu... | multi-point record item; named paths touched since PR 24 by 1 commits (26); each point needs its own read |
| 35 | Three record points of the check of the secret store's merge commit, for the kits that fol... | records/process points with no repo path |
| 36 | HP's OXPd 2 contracts and clients after their landing: the review's follow-ups, not yet fi... | multi-point record item; named paths touched since PR 40 by 5 commits (46,57,127,142,d9d44cbd); each point needs its own read |
| 38 | Open questions for the product owner that are not on the master list OXPD2-1 | Jira master-list comments; not read |
| 40 | The print-protocol reader and writer after their landing: the fix round's and the resoluti... | multi-point record item; named paths touched since PR 4 by 12 commits (17,22,28,30,58,e59b171b,...); each point needs its own read |
| 43 | The device registry and state database after their landing: the limits the two readers nam... | multi-point record item; named paths touched since PR 26 by 1 commits (30); each point needs its own read |
| 44 | The device registry and state database after their landing: the fetch record, the runbook ... | runbook/backlog/questions with no repo path |
| 46 | The tolerant reading of printer callbacks after its landing: the readers' records and the ... | multi-point record item; named paths touched since PR 21 by 157 commits (22,23,24,25,26,27,...); each point needs its own read |
| 49 | The job service after its landing: the readers' named limits, text points and open points,... | multi-point record item; named paths touched since PR 15 by 10 commits (17,20,35,130,159,173,...); each point needs its own read |
| 50 | The CI guard follow-ups after their landing: the record items the three rounds' reviews ca... | multi-point record item; named paths touched since PR 16 by 16 commits (19,49,90,95,96,127,...); each point needs its own read |
| 57 | Universal Print registration: what stays open after its landing | needs the service, host wiring or an answer; no path |
| 67 | The landings of pull requests 18 to 25: the other record points of their reviews, not yet ... | multi-point record item; named paths touched since PR 170 by 30 commits (172,173,174,175,176,1bc553cb,...); each point needs its own read |
| 72 | Identity service card store after its landing: what its first slice leaves, and the reader... | multi-point record item; named paths touched since PR 27 by 3 commits (29,32,57); each point needs its own read |
| 73 | The landings of pull requests 26 and 28: the other record points of their reviews, not yet... | multi-point record item with no repo path |
| 76 | The landings of pull requests 29 and 30: the other record points of their reviews, not yet... | multi-point record item; named paths touched since PR 30 by 1 commits (32); each point needs its own read |
| 78 | The landings of pull requests 31 and 32: the other record points of their reviews, not yet... | multi-point record item; named paths touched since PR 32 by 146 commits (33,34,35,36,37,38,...); each point needs its own read |
| 86 | The landings of pull requests 33 to 37: the other record points of their reviews, not yet ... | multi-point record item; named paths touched since PR 40 by 139 commits (41,42,43,44,45,46,...); each point needs its own read |
| 91 | The landings of pull requests 38 to 40: the other record points of their kits and reviews,... | multi-point record item; named paths touched since PR 40 by 8 commits (41,42,48,51,54,75,...); each point needs its own read |
| 97 | The landings of pull requests 41 and 42: the other record points of their kits and reviews... | multi-point record item; named paths touched since PR 42 by 8 commits (47,51,52,53,75,101,...); each point needs its own read |
| 103 | First-run step 3 (the upload and delete of the development CA): HP's committed Certificate... | the open half needs a device TLS run (UNMEASURED by the 12-0x note) |
| 104 | The landing of pull request 43 (HP's OXPd 1.x descriptions for first-run steps 2 to 4): th... | multi-point record item; named paths touched since PR 44 by 8 commits (47,52,53,63,101,109,...); each point needs its own read |
| 105 | The landing of pull request 44 (the lab tool's `oxpd1 write` and `oxpd1 undo-owed`): the o... | multi-point record item; named paths touched since PR 44 by 22 commits (45,47,48,51,52,53,...); each point needs its own read |
| 115 | OP-20, narrowed: the tenant test for an item in My Drive or in a site library that points ... | needs the test tenant |
| 123 | The landing of pull request 46 (the device token client's root rule and chain policy, and ... | multi-point record item; named paths touched since PR 47 by 119 commits (48,50,51,52,53,54,...); each point needs its own read |
| 125 | The landing of pull request 47 (the OXPd 1.x Test service on and off and the panel capture... | multi-point record item; named paths touched since PR 47 by 131 commits (48,50,51,52,53,54,...); each point needs its own read |
| 128 | The landing of pull request 48 (the lab tool's round 2: the three Minor points of owed ite... | multi-point record item; named paths touched since PR 50 by 13 commits (51,52,53,54,55,56,...); each point needs its own read |
| 130 | The landing of pull request 49 (the release guard's certificate forms, two rounds): the ot... | multi-point record item; named paths touched since PR 50 by 13 commits (90,95,96,127,142,147,...); each point needs its own read |
| 132 | The landing of pull request 50 (the OneDrive module's first slice, browse My Drive, two ro... | multi-point record item; named paths touched since PR 50 by 116 commits (51,52,53,54,55,56,...); each point needs its own read |
| 139 | The landing of pull request 51 (the lab tool's `oxpd1 echo`: the Test service's two string... | multi-point record item; named paths touched since PR 51 by 117 commits (52,53,54,55,56,57,...); each point needs its own read |
| 140 | Design documents 02 and 03 (after the product owner's tap of 2026-11-25 10:52, C-85): HP's... | its close is the Word/PDF attached to OXPD2-55 as latest: a Jira attachment list, read by lane B (B2706B), not here |
| 144 | The landing of pull request 52 (the lab tool's CA store writes: first-run row 3 built, not... | multi-point record item; named paths touched since PR 52 by 15 commits (53,54,55,56,75,92,...); each point needs its own read |
| 147 | The landing of pull request 53 (the lab tool's top-level button writes: first-run row 4 bu... | multi-point record item; named paths touched since PR 53 by 12 commits (54,55,56,75,92,101,...); each point needs its own read |
| 151 | The landing of pull request 54 (the OXPd 1.x client readers: XML white space only beside a... | multi-point record item; named paths touched since PR 54 by 7 commits (63,75,101,104,116,124,...); each point needs its own read |
| 154 | The landing of pull request 55 (the lab tool `oxpd1`: unreadable folders named by `undo-ow... | multi-point record item; named paths touched since PR 55 by 8 commits (56,92,116,159,165,172,...); each point needs its own read |
| 158 | The landing of pull request 56 (the lab tool `oxpd1`: a register refuses an agent read hol... | multi-point record item; named paths touched since PR 56 by 7 commits (92,116,159,165,172,194,...); each point needs its own read |
| 160 | The landing of pull request 57 (the other modules' hygiene: the Graph walk's loop judged w... | multi-point record item; named paths touched since PR 57 by 38 commits (59,64,77,78,90,97,...); each point needs its own read |
| 162 | The landing of pull request 58 (the Universal Print registration: a test seam and cell T15... | multi-point record item; named paths touched since PR 59 by 5 commits (92,159,171,179,201); each point needs its own read |
| 164 | Server tests: the bound on each cell's host start and stop (pull request 59) cannot end th... | its close is a cause found; no landed change can show that |
| 165 | The landing of pull request 59 (the Server tests: each cell's host start and stop bounded ... | multi-point record item; named paths touched since PR 59 by 45 commits (64,69,75,77,81,84,...); each point needs its own read |
| 166 | The mock client's Azure foundation, built on 2026-11-27 under the product owner's taps of ... | Azure foundation points; Azure not read |
| 167 | The landing of pull request 60 (twenty empty projects of the next modules and their lines ... | multi-point record item; named paths touched since PR 62 by 129 commits (63,64,66,67,68,69,...); each point needs its own read |
| 169 | The landing of pull request 61 (the OneDrive module's second slice: a file put into a fold... | multi-point record item; named paths touched since PR 62 by 105 commits (63,64,65,67,68,70,...); each point needs its own read |
| 171 | The landing of pull request 62 (the Microsoft sign-in token code): what the host lane must... | multi-point record item; named paths touched since PR 91 by 84 commits (92,93,94,96,98,99,...); each point needs its own read |
| 172 | The landing of pull request 63 (twelve more of HP's OXPd 1.x description files: the authen... | multi-point record item; named paths touched since PR 69 by 11 commits (75,81,84,101,104,109,...); each point needs its own read |
| 173 | The landing of pull request 64 (the server host's composition, part one: the Suite setting... | multi-point record item; named paths touched since PR 69 by 31 commits (77,90,97,105,106,110,...); each point needs its own read |
| 176 | The landing of pull request 66 (the OXPd 1.x agent host's first slice: the authentication ... | multi-point record item; named paths touched since PR 77 by 14 commits (80,81,84,90,101,104,...); each point needs its own read |
| 178 | The landing of pull request 67 (the Teams module's first slice: teams, channels and a chan... | multi-point record item; named paths touched since PR 69 by 4 commits (72,83,112,119); each point needs its own read |
| 180 | The landing of pull request 68 (the SharePoint library's first slice: sites, libraries, co... | multi-point record item; named paths touched since PR 69 by 3 commits (74,129,157); each point needs its own read |
| 183 | The landing of pull request 69 (the OXPd 1.x client's six context calls with the user gues... | multi-point record item; named paths touched since PR 69 by 10 commits (75,81,84,101,104,109,...); each point needs its own read |
| 184 | The landing of pull request 70 (the Mailflow library's first slice: one page of a mail fol... | multi-point record item; named paths touched since PR 72 by 7 commits (82,111,118,128,176,205,...); each point needs its own read |
| 187 | The landing of pull request 71 (the second round of the OXPd 1.x agent host's first slice:... | multi-point record item; named paths touched since PR 72 by 7 commits (76,80,90,107,113,123,...); each point needs its own read |
| 189 | The landing of pull request 72 (the Teams module's second slice, an upload into a channel'... | multi-point record item; named paths touched since PR 72 by 3 commits (83,112,119); each point needs its own read |
| 191 | The landing of pull request 73 (the Universal Print registration call's first slice: a sub... | multi-point record item; named paths touched since PR 81 by 91 commits (82,83,85,86,87,90,...); each point needs its own read |
| 193 | The landing of pull request 74 (the second round of the SharePoint library with the OneDri... | multi-point record item; named paths touched since PR 81 by 91 commits (82,83,85,86,87,90,...); each point needs its own read |
| 194 | The landing of pull request 75 (the second round of the OXPd 1.x context calls: a fixed gu... | multi-point record item; named paths touched since PR 81 by 8 commits (84,101,104,109,116,124,...); each point needs its own read |
| 196 | The landing of pull request 76 (the OXPd 1.x callback credential's first slice: a per-devi... | multi-point record item; named paths touched since PR 90 by 16 commits (105,106,107,110,121,123,...); each point needs its own read |
| 200 | The landing of pull request 77 (the server host's route of the OXPd 1.x authentication age... | multi-point record item; named paths touched since PR 81 by 32 commits (90,97,105,106,110,113,...); each point needs its own read |
| 202 | The landing of pull request 78 (the Graph layer's re-send rule: a request goes again after... | multi-point record item; named paths touched since PR 81 by 2 commits (122,157); each point needs its own read |
| 207 | The landing of pull request 80 (the OXPd 1.x card path's first slice: the accessories call... | multi-point record item; named paths touched since PR 81 by 91 commits (82,83,85,86,87,90,...); each point needs its own read |
| 209 | The landing of pull request 81 (the OXPd 1.x client's scan job calls: the default basic an... | multi-point record item; named paths touched since PR 81 by 5 commits (84,101,116,124,194); each point needs its own read |
| 213 | The landing of pull request 82 (the Mailflow library's second slice: a plain-text draft ma... | multi-point record item; named paths touched since PR 85 by 6 commits (111,118,128,176,205,206); each point needs its own read |
| 215 | The landing of pull request 83 (the Teams module's third slice: one channel message with o... | multi-point record item; named paths touched since PR 85 by 2 commits (112,119); each point needs its own read |
| 217 | The landing of pull request 84 (the OXPd 1.x client's scan job calls, second round: the ca... | multi-point record item; named paths touched since PR 85 by 3 commits (116,124,194); each point needs its own read |
| 219 | Server VM template: what must exist or be measured before the first deploy of the mock cli... | multi-point record item; named paths touched since PR 87 by 2 commits (94,96); each point needs its own read |
| 220 | The landing of pull request 85 (the server of the mock client environment in the Azure tem... | multi-point record item; named paths touched since PR 87 by 2 commits (94,96); each point needs its own read |
| 222 | The landing of pull request 86 (the panel pages' first slice: the launcher, sign-out, an e... | multi-point record item; named paths touched since PR 105 by 34 commits (107,131,132,133,134,135,...); each point needs its own read |
| 223 | The landing of pull request 87 (the server VM lane's second round: the bearer token given ... | multi-point record item; named paths touched since PR 87 by 86 commits (90,91,92,93,94,96,...); each point needs its own read |
| 225 | The landing of pull request 90 (the OXPd 1.x sign-in, its two rounds and the test bounds, ... | multi-point record item; named paths touched since PR 187 by 12 commits (188,189,190,191,192,196,...); each point needs its own read |
| 226 | The product owner's OXPd 1.x Development Feedback v1.1 and his answers to its 15 questions... | multi-point record item; named paths touched since PR 132 by 41 commits (133,134,135,136,137,138,...); each point needs its own read |
| 227 | The landing of pull request 91 (the Microsoft sign-in token code's second round: another u... | multi-point record item; named paths touched since PR 93 by 4 commits (f759b5d6,161,184,209); each point needs its own read |
| 229 | The landing of pull request 93 (the OXPd 1.x onboarding engine's first version, over its o... | multi-point record item; named paths touched since PR 93 by 7 commits (108,115,125,157,159,162,...); each point needs its own read |
| 230 | The mock client server's first deploy on 2026-11-30 (`oxpd2-mock-server-b2278`): two first... | mock server VM points; Azure/VM not read |
| 231 | The mock client server's certificate from the mock certificate authority (2026-11-30): the... | VM/certificate points; not read |
| 232 | The mock client's certificate authority, made on 2026-11-30 in the product owner's ceremon... | certificate authority ceremony points; not read |
| 233 | The landing of pull request 94 (the Relay namespace's public endpoint for one address unde... | multi-point record item; named paths touched since PR 95 by 81 commits (96,98,99,100,101,104,...); each point needs its own read |
| 234 | The landing of pull request 95 (the hosted linux test step bounded at 480 seconds, naming ... | multi-point record item; named paths touched since PR 97 by 10 commits (127,142,147,155,d9d44cbd,169,...); each point needs its own read |
| 235 | Step S4 of the lab connector plan on 2026-11-30 (the Relay rule set written with the publi... | Relay rule set points; Azure not read |
| 236 | The landing of pull request 96 (the server VM's boot restarts azbridge after writing its c... | multi-point record item; named paths touched since PR 96 by 10 commits (127,142,147,155,d9d44cbd,169,...); each point needs its own read |
| 237 | The landing of pull request 97 (every cell of the Server tests carries a 120-second timeou... | multi-point record item; named paths touched since PR 105 by 26 commits (106,110,113,114,117,121,...); each point needs its own read |
| 238 | The landing of pull request 98 (the panel's Teams pages as pure renderers over their own v... | multi-point record item; named paths touched since PR 103 by 7 commits (136,141,146,181,183,198,...); each point needs its own read |
| 239 | The landing of pull request 99 (the panel's SharePoint pages as pure renderers over their ... | multi-point record item; named paths touched since PR 103 by 16 commits (131,137,138,141,145,149,...); each point needs its own read |
| 240 | The lab connector's identity and its azbridge program on the lab Mac (2026-11-30): the pri... | lab Mac connector identity; not read |
| 241 | The mock Relay's public endpoint opened for one address and the server's azbridge restarte... | Relay endpoint points; not read |
| 242 | The landing of pull request 100 (the panel's Mailflow pages as pure renderers over their o... | multi-point record item; named paths touched since PR 103 by 7 commits (134,141,148,181,183,198,...); each point needs its own read |
| 243 | The landing of pull request 101 (the OXPd 1.x writer's network credential, sign-out notifi... | multi-point record item; named paths touched since PR 104 by 6 commits (109,116,124,159,174,194); each point needs its own read |
| 244 | The landing of pull request 103 (cells for the name cut at thirteen places of the Teams, S... | multi-point record item; named paths touched since PR 103 by 5 commits (134,136,137,145,181); each point needs its own read |
| 245 | The landing of pull request 104 (the OXPd 1.x client's scrub of overlapping secret values,... | multi-point record item; named paths touched since PR 104 by 77 commits (105,107,108,109,110,111,...); each point needs its own read |
| 246 | The landing of pull request 105 (the host's panel routes and scan receiver, replacing pull... | multi-point record item; named paths touched since PR 105 by 86 commits (106,107,108,109,110,111,...); each point needs its own read |
| 247 | Server tests, hosted linux: three more cells ended only at the 120-second bound (S12, S21 ... | hosted hang cause; no landed change can show it |
| 248 | The landing of pull request 106 (the Server tests dispose the hosts a refused build or a f... | multi-point record item; named paths touched since PR 106 by 26 commits (110,113,114,117,121,126,...); each point needs its own read |
| 249 | The landing of pull request 107 (cells for the display-name cut at the four places the One... | multi-point record item; named paths touched since PR 107 by 73 commits (108,109,110,111,113,112,...); each point needs its own read |
| 250 | The landing of pull request 108 (the OXPd 1.x onboarding engine's device port bound to the... | multi-point record item; named paths touched since PR 116 by 70 commits (117,118,119,121,122,123,...); each point needs its own read |
| 251 | The landing of pull request 109 (the OXPd 1.x client's call that ends a device's user sess... | multi-point record item; named paths touched since PR 109 by 73 commits (110,111,113,112,116,117,...); each point needs its own read |
| 252 | The landing of pull request 110 (print from OneDrive and the device scan start through a d... | multi-point record item; named paths touched since PR 121 by 23 commits (126,127,139,140,143,c3310cde,...); each point needs its own read |
| 255 | The landing of pull request 113 (the OXPd 1.x card path's second slice: the HID reports of... | multi-point record item; named paths touched since PR 120 by 2 commits (123,174); each point needs its own read |
| 256 | The landing of pull request 114 (the Server cell P24 waits until the aborted scan is forgo... | multi-point record item; named paths touched since PR 114 by 6 commits (117,140,c3310cde,191,1dd593c6,200); each point needs its own read |
| 259 | The landing of pull request 115 (the onboarding binding's cells: a cell per refusal of the... | multi-point record item; named paths touched since PR 115 by 3 commits (125,157,159); each point needs its own read |
| 260 | The landing of pull request 116 (the OXPd 1.x client's call time-out on a clock the cells ... | multi-point record item; named paths touched since PR 116 by 5 commits (124,159,172,174,194); each point needs its own read |
| 261 | The landing of pull request 117 (the Server: a scan the host is receiving or uploading is ... | multi-point record item; named paths touched since PR 117 by 24 commits (121,126,127,139,140,143,...); each point needs its own read |
| 266 | The landing of pull request 121 (the Server's panel sign-out also asks the session's devic... | multi-point record item; named paths touched since PR 121 by 69 commits (122,123,124,125,127,128,...); each point needs its own read |
| 283 | The M577 CA-certificate run (2026-12-02): its record says that trust in the operating syst... | design lines and an owner/date before 2027-01-01; not read |
| 310 | Server operator verbs (after pull request 162): the README and the verbs' summary say no v... | multi-point; named paths touched by PRs 186, 189, 198, 199, 210 after the 12-05 note; each point needs its own read |
| 316 | Two device records kept on the lab M577 after the runs of 2026-12-04: the top-level button... | device records on the M577; device not read |
| 326 | Server cell R08 (seen on a hosted run of pull request 178's head): a candidate flaky cell,... | closes only on a later red sighting's reading |
| 335 | The product owner's action (his ruling of 2026-12-05, C-281): one HP Forma test page on th... | whether the Forma test page ran at a printer session; not in the tree |
| 352 | Table tool of the M577 scan profile run (seen at the read-only run of 2026-12-05, C-301): ... | coordinator tool in use or not; not in the repo |
| 356 | Server store record entra/client-secret (seen at the mock server VM's move to main 1dd593c... | a verb or a recorded design; touched paths none, but the record lives on the VM |
| 357 | VM tool vm2659.py of the mock server VM's move of 2026-12-05: its judges' verdict lines (P... | coordinator VM tool; not in the repo |
| 358 | Mock server VM's data disk (seen at its move of 2026-12-05): the downloaded image tarball,... | VM data disk; not read |
| 359 | Records tool of the records pass of 2026-12-05 (C-302): its selftest saved the answers of ... | files in a records lane's quarantine; not read |
| 360 | Azure CLI's own files after the Microsoft sign-in's client secret was made on 2026-12-05: ... | a credentials read, forbidden to this lane |

LAST READ: Sun  6 Dec 2026 10:17:56 AEDT
