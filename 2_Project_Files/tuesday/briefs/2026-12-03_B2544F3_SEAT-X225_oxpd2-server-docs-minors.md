From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is lane X225 (commission B2544, lane F, kit F3): two TEXT findings on the Server, ONE branch and ONE commit over two files, no behaviour. Gate B2542 m-1 on lane X211 (pull request 152, landed): the README's settings table says `Suite:Graph:BaseAddress` (and, by the same code, `Suite:Graph:Cloud`) is judged at the first use of the Graph client only; since round 2 the Entra wiring judges them too, because the sign-in asks for the Graph resource's `.default` scope. Gate B2525 F7 (lane X212's gate, an Info outside that lane): the panel routes' class summary says they serve "the landed pages" of the panel module; it now names the pages it serves.** Every file, folder and branch of yours carries `X225`, `x225` or `b2544f3-x225`. Any `.tools/b*` folder, branch, STATUS or `owner.txt` without one of these is NOT yours: read it as a claim only, never write it, never break its lock. **No history.md entry, even at wrap: STATUS only.**

**Seats share one inbox and one process table.** Beside you may run X219, X220, X221, and the other kits of commission B2544 (lane K's keychain kit, kits F1 X223 and F2 X224, lane R's records kit). A brief, ANSWER, STATUS or pane that names another seat is not yours: never act on it. You work in YOUR clone only, and every heavy job goes through `heavy.py`'s lock (HEAVY).

Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another record; **UNMEASURED** = nobody has; **PREDICTED** = a number this kit expects your run to print, never run by anyone; **NEVER RUN** = a STOP-severity check nobody has run on a real output of this lane (a failure you can trace to this kit's own wording is `STOPPED: NEEDS TUESDAY`, never yours to amend).

Drafted 2026-12-03 by a read-only drafter (Opus) for Tuesday s371 (commission B2544, lane F). The drafter's first `date` printed `Thu  3 Dec 2026 15:39:30 AEDT`; its last before writing this kit `15:57:57 AEDT`. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2544F`. **What the drafter RAN:** `gh api -X GET` under OXPd's own `GH_CONFIG_DIR` (the ref of `main`, open pull requests, `matching-refs/heads/b2544`, the tarball of BASE into `<d>/base/`: 1081 files, 0 key paths); `grep -n`, `sed -n`, `awk` over `<d>/base`; **its program `apply_server_docs_b2544.py` over a copy of BASE (`<d>/proto-f3`)**: `check` at BASE `CHECK: 3 at base, 0 applied, 0 other` (rc 0), `apply` `APPLIED: 3 edits in 2 files`, `check` after `CHECK: 0 at base, 3 applied, 0 other` (rc 0); `words.py` and an id scan over the 5 added lines; `partition.py`. **What the drafter did NOT run:** no clone with a key, no dotnet, no `heavy.py`, no `hosted3.py`, no commit, no push. The edited summary in `PanelRoutes.cs` was NOT compiled by the drafter (Step 4 builds it first).

**BASE is the origin's `main` `7618be4a72fc65490a870514d7034c66f4e7b256`** (MEASURED `git/ref/heads/main` at 15:40:12 and 15:50:05; open pull requests 0). **THE BASE RULE: the seat STOPs if `git merge-base --is-ancestor <S2 sha> HEAD` is not rc 0** (Step 1 after the switch, and again before the push). You cut ONE branch `b2544f3/x225-server-docs-minors` from S2's `main`, add ONE commit inside THE OWNED PATHS, and push only that branch. Tuesday opens and lands the pull request.

## THE AUTHORITY (quoted, never paraphrased)
- **Gate B2542** (the drafter read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2542_verify/VERDICT.md`, the only verdict file in that folder by `ls`; last line `GATE B2542: GO WITH FINDINGS @ 34ccd52`, RELAYED): **m-1** "`src/Datasec.Suite.Server/README.md:317` says `Suite:Graph:BaseAddress` is judged "at the first use of the Graph client"; at the head a `Custom` cloud with no accepted base address is now ALSO refused at the first use of the Entra wiring (the first sign-in start or refresh) by that key (`Composition/LibraryWiring.cs:157`, `:173`). The code summary says so; the README table does not ... a one-clause fix for a later docs pass." **m-2 is records only** (its own words: "NS03's header value at the head is not in STATUS ... Records only."): no fix here; the records lane carries it.
- **Gate B2525** (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2525_verify/VERDICT.md`, RELAYED): **F7 (Info, outside the lane)** "`src/Datasec.Suite.Server/Panel/PanelRoutes.cs:22`. The class summary says the routes serve "the landed pages of `Datasec.Suite.Panel`". Browse, scan and print now render the v2 forms ... This is a Server path (lane X211 or the later L11 round), not this lane's. Named for the records." **F8 is NOT here:** the sentences it names (the Panel module README's E01 and `BrowsePage.cs` E09) are paths of live lane X220; they wait for X220's landing (the drafter's report says so).
- **Commission B2544** line 24: "If F7/F8 touch only `src/Datasec.Suite.Server/**` and no live seat owns them, you MAY draft F7/F8 as their own small text kit; the README line waits." Line 21: "X211 m-1 (and m-2 if the gate asked a fix)".
- Landing rule (`<project>/CLAUDE.md:82`, MEASURED): squash, pinned to the reviewed head, one parent; seats push a branch only.
- **Every D-line and Q-line below is Tuesday's choice as coordinator.** The project's `CLAUDE.md` wins over this kit where they differ (none found on `:7`, `:82`). `CLARIFICATIONS.md` NOT read by the drafter: your Step 0 reads its last six entries.

## BLUF
1. **m-1 (E1, E2):** two rows of the README's settings table (`:316` `Suite:Graph:Cloud`, `:317` `Suite:Graph:BaseAddress`) say "at the first use of the Graph client or of the Entra wiring ..., whichever comes first". `Suite:Graph:Cloud` is in because the same call reads it first (DERIVED below); the gate named only the base address.
2. **F7 (E3):** `PanelRoutes.cs:22`-`:23` names the pages: "the pages of `Datasec.Suite.Panel` (the launcher; OneDrive's browse, scan and print pages, each at the device's profile; the sign-out question; the error page)".
3. **Size:** 2 modified files (a README and one doc comment), 0 added, no test, no mutant (text only; the census of `apply_server_docs_b2544.py check` is the red/green proof). One seat, ONE **G2** gate.

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`). The shared checkout `<project>/2_Project_Files` (`<repo>`) is **READ ONLY**. **Your clone: `<project>/.tools/b2544f3-x225/clone` (`<clone>`)**, origin `git@github.com:datasecau/OXPd_2.git`. Lane folder `<project>/.tools/b2544f3-x225` (`<lane>`; absent at drafting: 0 names matching `x22[2-9]|b2544` in `<project>/.tools/`, control `x2[0-9]` 16, MEASURED 15:50:05). Tools `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2544F/seat-tools-f3/` (READ and COPY only). **THE WORKING DIRECTORY:** never `cd`; every path ABSOLUTE and single-quoted; `heavy.py`'s 4th argument always `'<clone>'` (kit X171's cwd proof, `x225` in place of `x171`). **Port block: none.** **No browser.**

**You do NOT:** open, comment on, close or merge a pull request; push any ref but `b2544f3/x225-server-docs-minors`; push to `main`; force-push; amend, reset or rebase a pushed commit; change a repository or organisation setting; call Jira; write any file of `<repo>`, of `<project>/1_Project_Definition/**` (but your STATUS, HANDOVER and Step-0 copy in `Briefs/`) or of `<project>/.tools/b*/**` but `<lane>`; change any path outside THE OWNED PATHS; start the Server or any host; connect to any device, tenant or host; read `Source_Documents/`, a key folder, `<project>/4_Credentials/.env` or a sibling project; message a human; run az, docker or ssh; send HTTP but through `gh api -X GET` and `git`; delete anything (quarantine to `<lane>/_quarantine/`); type `cd`.

model: **claude-opus-5-5** (`models_latest.json` line 17, MEASURED). Why Opus: `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus" (the routing table would give a docs round Sonnet first, `fleet/specs/model-routing.md:109` row G2; the project's own rule overrides). **Launch carries `BRIEF_SEAT_LEVEL=opus` and `CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude` inside the quotes.** Gate: **ONE G2 gate** on Opus 5.5 (row G2 "docs", `:109`, MEASURED). **Round count: a docs follow-up of lane X211 (gate B2542 GO WITH FINDINGS) and of gate B2525's F7; round 1 of 2.**

## READ WHOLE, BEFORE STEP 1
1. This kit (your Step-0 copy). 2. `<project>/CLAUDE.md`; the last six entries of `CLARIFICATIONS.md`. 3. Gate verdict B2542 whole; gate verdict B2525's Findings section. 4. Kit X220 (READ ONLY, the form of a text round) `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2534A_SEAT-X220_oxpd2-panel-docs-round2.md` sections THE WORK, HEAVY and HOLDS (they apply here unless this kit says otherwise). 5. In `<clone>` at BASE: `src/Datasec.Suite.Server/Composition/LibraryWiring.cs` lines 20 to 180; `src/Datasec.Suite.Server/README.md` lines 300 to 330; `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` lines 1 to 60, and every `RenderAsync(context, () =>` line in it (`grep -n`). 6. `apply_server_docs_b2544.py` in `<lane>/gate/`.

## THE DECISIONS (each Tuesday's default; each a Question at the stamp; the TEXTS are FROZEN in `apply_server_docs_b2544.py`)
**Every change is made BY PROGRAM:** `python3 -I -B '<lane>/gate/apply_server_docs_b2544.py' '<clone>' apply` (each OLD must occur exactly once, else an `AssertionError` before the file is written). BASE and PREDICTED sha256 (MEASURED over `<d>/base` and `<d>/proto-f3`; a difference is `STOPPED: NEEDS TUESDAY <file> <sha256>`):
| Path | BASE sha256 | PREDICTED sha256 |
|---|---|---|
| `src/Datasec.Suite.Server/README.md` | `7df5ec68445268947d0157836bd4b34a8315e27a1d883ee7afb1740b86503383` | `d66063c54ca7ab6acc283aff2dab680aa8fc8fe92bb04d456fa7d941cb8de221` |
| `src/Datasec.Suite.Server/Panel/PanelRoutes.cs` | `c18ffb0e202df0a98d33b326c2a12699b1384eefef2b25949e0de772decb92f6` | `1e060b440ab7530db92ad5eb9acc0510055e095ba194bedddb37d96c7f0bdf92` |
- **E1** (`README.md:316`, the `Suite:Graph:Cloud` row): "at the first use of the Graph client:" -> "at the first use of the Graph client or of the Entra wiring, whichever comes first:". **Rests on** (MEASURED `grep -n` at BASE): `LibraryWiring.cs:31` (the Graph options are made at the Graph client's first use), `:44` (the Entra options at the Entra wiring's first use), `:157` (`ExtraScopes = [GraphDefaultScopeOf(options)]`, inside `EntraOptionsOf`, which always runs), `:173`-`:174` (`GraphDefaultScopeOf` calls `GraphOptionsOf`), `:77` (`GraphOptionsOf` reads the cloud first, `CloudOf`), `:110` (the cloud's refusal names `GraphCloudKey`); and, when no authority is set, `:140` reads it earlier still.
- **E2** (`README.md:317`, the `Suite:Graph:BaseAddress` row): "at the first use of the Graph client, and only for `Custom`:" -> "at the first use of the Graph client or of the Entra wiring (the first sign-in start or refresh, which asks for the Graph resource's `.default` scope), whichever comes first, and only for `Custom`:". **Rests on:** `:157`, `:173`-`:174`, and `:85` / `:95` (the refusals name `GraphBaseAddressKey`); the phrase "the first sign-in start or refresh" is the table's own for the Entra wiring (`README.md:319`).
- **E3** (`PanelRoutes.cs:22`-`:23`, the class summary): "the landed pages of `<c>Datasec.Suite.Panel</c>` at the paths of ..." -> "the pages of `<c>Datasec.Suite.Panel</c>` (the launcher; OneDrive's browse, scan and print pages, each at the device's profile; the sign-out question; the error page) at the paths of ...". **Rests on** (MEASURED `grep -n -E '\.Render[A-Za-z]*\('` at BASE): `:144` `LauncherPage.Render(tiles)`; `:244` `BrowsePage.Render(view, profile)`; `:278` `ScanPage.Render(..., profile)`; `:421` `PrintPage.Render(..., profile)`; `:521` `SignOutPage.RenderAsk(session.FormKey)`; `:771` and `:789` `ErrorPage.Render(...)`. A doc comment only: no code line moves.

## THE OWNED PATHS (closed list; property first; the PARTITION from both sides)
**The property:** `git diff --name-status --no-renames <BASE>` lists exactly the two rows of THE DECISIONS' table, each `M`; the diff of `PanelRoutes.cs` touches only `///` lines and keeps the file's line count + 1 (one summary line added); no file added, deleted or renamed. At least these shapes break it: any other `src/Datasec.Suite.Server/**` file; any `src/Datasec.Suite.Panel/**` path (X220's and F8's); any test; any csproj, lock, `build/**` or `.github/**` path. Any other shape: prove it meets the property or STOP.
**The partition (MEASURED, `<d>/partition.py`):** X219 0, X220 0, X221 0 (paths and folders; control X220 against itself 3); kits F1 (X223) and F2 (X224) 0 and 0. **Shared behaviour:** none: no test reads the Server README or a doc comment (the drafter's `grep -rln README` over `tests/` and `build/tests/` names 8 files, none of them reading `src/Datasec.Suite.Server/README.md`: one restates the Panel handle rule in a comment, `PanelCellTests.cs:1014`); `repo_rules.py` holds no README rule (`grep -n -i -E 'readme|\.md'` over it: 0 rows).

## FACTS (MEASURED over `<d>/base`; re-print each at YOUR BASE with `git grep -n`)
1. `README.md:316` and `:317` as quoted in E1/E2; `:319` `Suite:Entra:TenantId` row ("at the first use of the Entra wiring (the first sign-in start or refresh)"). Lines over 117 characters outside tables: 67 at BASE and 67 in the prototype (`awk`): the README has long lines of its own, and this kit adds only table rows.
2. `PanelRoutes.cs:22` `/// The panel's routes on the OXPd 1.x route: the entry the home-screen button posts to, the landed pages of`; `landed pages` occurs on that line only in `src/Datasec.Suite.Server` (`grep -rn -i`).
3. The `LibraryWiring.cs` lines of E1 to E3 (`:31`, `:44`, `:77`, `:85`, `:95`, `:110`, `:140`, `:157`, `:173`-`:174`).
4. **Toolchain:** dotnet `10.0.404`, gitleaks `8.30.1` (RELAYED from kit X219); `heavy-slots` NOT read (Stamp S3).

## THE CENSUS (the check this lane is judged by)
`apply_server_docs_b2544.py '<clone>' check` prints one `PROBE <n> <path> old <count> new <count>` line per edit and `CHECK: <a> at base, <b> applied, <c> other`, rc 0 only when `<c>` is 0. **At BASE (the red proof): `CHECK: 3 at base, 0 applied, 0 other`** (MEASURED over `<d>/base`, rc 0; PROBE lines `old 1 new 0` x3). **At your head: `CHECK: 0 at base, 3 applied, 0 other`** (MEASURED over `<d>/proto-f3`). Plant control (Step 3): a scratch copy of the edited README with the OLD `:317` row appended prints `PROBE 2 ... old 1 new 1` and `CHECK: 0 at base, 2 applied, 1 other`, rc 1 (MEASURED once by the drafter over `<d>/plant-f3`, a copy of the prototype with BASE's `:317` row appended: those exact lines, rc 1; run it once on yours; it must fire).

## THE MUTANTS
None (text only). Write `MUTANTS: none (text-only lane; census at base 3, applied 3)`.

## THE REQUIRED SECTION
- **P1 (m-1):** the README says both Graph keys are judged at whichever comes first of the Graph client's and the Entra wiring's first use, by the key's own name.
- **P2 (F7):** the routes' summary names every page the routes render, and no page they do not (E3's rests-on list).
- **P3:** no code line, test or other file changes; the build is clean.
**OUTSIDE THE FRAME (name each in STATUS):** (i) gate B2525 F8 (Panel README E01, `BrowsePage.cs` E09: X220's paths, wait for its landing); (ii) gate B2542 m-2, I-1 to I-5 (records); (iii) whether the `.default` scope combines with the base scopes at Entra (UNMEASURED, the code summary's own words).

## THE TOOLS
`<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s371/d2544F/seat-tools-f3/` (five runners copied with `cp -n` from kit X219's `seat-tools/`, each sha256 equal, MEASURED; the drafter's program; `heavy.py` placed by Tuesday, Stamp S8). A difference is a STOP:
```
0242a12cfde2c06942ff72d8ffac233ee0beacb3bf5a0d7b35c0c5a8e571cc4d  apply_server_docs_b2544.py
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
HEAVY-SHA (Stamp S8)                                                 heavy.py
```
**NEVER RUN by this drafter:** `heavy.py`, `hosted3.py`, `clone.py`, `run_step.py` (RELAYED from earlier lanes). `apply_server_docs_b2544.py` (both modes) and `words.py` WERE run.

## THE WORK
0. **Step 0 and STATUS-NOW** into `<project>/1_Project_Definition/Briefs/2026-12-03_B2544F3_X225_STATUS.md`. FIRST line `PROGRESS B2544F3-X225: PENDING`, within your first 5 minutes. **The REFUSE checks come FIRST.** Copy the kit into `Briefs/` as `2026-12-03_B2544F3_X225_oxpd2-server-docs-minors.md` (`cp -n`, `cmp`, sha256, 0 unfilled slots). Print `date`, `LC_ALL=C uptime`, `df -g`. **Target READY = Step 0 + 90 minutes; push by Step 0 + 70, or STOP; HARD STOP = Stamp S7.** The LAST line is a `WORKING:` line, updated after each step, **its clock printed by `date` in the same command that writes it.** STATUS is built whole and `os.replace`d.
1. **PRIOR-WORK CHECK, then setup:** the PRIOR WORK checks; then kit X220's Step 1 with these names: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; THE TOOLS' sha256; `words.py --control` (`CONTROL FIRED: 13 of 13`); the toolchain; `.private` `true`; `clone.py '<clone>' seat`; `rev-parse HEAD` = S2; THE BASE RULE (with its rc); `status --porcelain` 0 lines; `switch -c b2544f3/x225-server-docs-minors`; the cwd proof. At YOUR BASE: the two files' sha256 equal to the BASE column; THE CENSUS at BASE (copy its lines under RED PROOF); FACTS 1 to 3 re-printed. **BASE's local runs (HEAVY):** the locked restore with `CI=true` and `-p:NuGetAudit=false`; the build with `-p:NuGetAudit=false` (`0 Warning(s)`, `0 Error(s)`). Write `predictions.txt` (sha256 printed) BEFORE any change.
2. **READ WHAT YOU BUILD ON** (READ WHOLE item 5). Write `<lane>/scratch/reading.md`: for E1 to E3, the OLD text at its BASE line, the NEW text, and each rests-on line re-printed by `grep -n`. **A NEW text you find false at source is `STOPPED: NEEDS TUESDAY E<n> <why, with file:line>`**; you never re-word it.
3. **THE EDIT:** `apply ... apply` (`APPLIED: 3 edits in 2 files`; each `EDIT` sha256 pair equal to the table); `apply ... check` (`CHECK: 0 at base, 3 applied, 0 other`); the plant control of THE CENSUS (rc 1, fired). Print `git -C '<clone>' --no-optional-locks diff --stat <BASE> -- '*.csproj' '*.json' tests build .github` (nothing).
4. **GREEN:** the build with `-p:NuGetAudit=false` (`0 Warning(s)`, `0 Error(s)`: the edited `///` summary compiles, its `<c>` and `<see cref>` resolve). **No local test run** (Q-F3-2: no code line changes; the hosted legs run every executable).
5. **(no step: no cells, no mutants)** Write THE MUTANTS' line.
6. **THE CHAIN:** `git add` of exactly the two paths by name (never `-A`); `git diff --cached --name-status --no-renames <BASE>` prints 2 rows, each `M`; the locked restore (every lock file equal to its blob at BASE); the build; `python3 -I -B -m unittest discover -s build/tests` (`Ran <S2 floor> tests`, `OK`); `repo_rules.py` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'`: `RULES: clean (<n> files)`, `<n>` = S2's rules count + 0 (print the arithmetic).
7. **CHECKS before the commit** (`python3 -I`, each with a planted control that must FIRE; NEVER RUN by the drafter on your staged tree): (1) the property (two `M` rows; control: a planted third path counts 3; a planted `src/Datasec.Suite.Panel/README.md` row breaks the folder rule); (2) each staged file's sha256 equal to the PREDICTED column (control: a copy with one changed byte differs); (3) `git diff -U0 <BASE> --cached -- src/Datasec.Suite.Server/Panel/PanelRoutes.cs` holds 2 `-` and 3 `+` lines, each starting (after the sign) with `///` (the summary sits at column 1), and the file's line count is BASE's + 1 (MEASURED on the prototype by `diff -U0`; control: a planted `+ int x;` line fires); (4) `git diff -U0 <BASE> --cached -- src/Datasec.Suite.Server/README.md` holds 2 `-` and 2 `+` lines, each (after the sign) a table row whose first cell is a `Suite:Graph:` key (control: a planted `+text` line fires); (5) B-number and seat id counts 0 over the added lines and the message, underscore-aware: `(?<![A-Za-z0-9])(B2[0-9]{3}|X2[0-9]{2})(?![0-9A-Za-z])` after splitting on `_`, controls `_B2544_` and `_X225_` FIRE (MEASURED 0 over the prototype's 5 added lines, controls 2). Then gitleaks, `words.py` (`WORDS: clean (<n> files)` form; MEASURED clean over the prototype's 5 added lines) and `CodeQL local: NOT RUN (not runnable here; the proof is the pull request's check)`.
8. **Commit, push by sha, the hosted run:** ONE commit; subject at most 300 characters starting `OXPd server docs:` (yours; no seat id, no B-number, no person's name, no finding or round number); body the one line `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`; `git commit -F` from a file in `<lane>`. **The repo's configured identity only: never `git -c user.name` or `user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce' -1`, both addresses equal to the clone's `user.email` (compared in-process).** `merge-base --is-ancestor origin/main HEAD` rc 0 and THE BASE RULE rc 0. Push by sha to `refs/heads/b2544f3/x225-server-docs-minors` (no force). `compare` by `gh api -X GET`: `ahead_by` 1, `behind_by` 0. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <S2 total + 0> --rules <S2 rules + 0> --skipped-linux <S2's> --skipped-windows <S2's> --unit <S2 floor> --floor <S2 floor> --hardened-scan --guard-linux <S2's> --guard-windows <S2's>`, last line `HOSTED <sha40>: PASS`; print the arithmetic. **A red job is `STOPPED: NEEDS TUESDAY`; never re-run.** Name both live red classes when reading the hosted logs: **(247)** a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; **(204)** a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch; in a HOSTED run each is a STOP like every other red (this lane runs no local test). Copy any CELL-WATCH line under `## 247` first.
9. **CONTEXT BAND AND HANDOVER:** at about 70% context, start no new step; at about 75%, stop at a safe boundary and write `<project>/1_Project_Definition/Briefs/2026-12-03_B2544F3_X225_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps), last line `HANDOVER B2544F3-X225: next <step> | done <steps>`.
10. **STATUS sections:** Step 0 | Q AS STAMPED | Toolchain | PRIOR WORK | THE TOOLS | BASE | THE CENSUS | RED PROOF | BASE'S RUNS | PREDICTIONS | THE READING | THE EDIT | GREEN | THE MUTANTS | 247 | 204 | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. **The round ends at READY FOR QA; no merge, no deploy.** **LAST LINE on finish is EXACTLY one of:** `READY B2544F3-X225: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2544F3-X225: next <step> | done <steps>`.

## PRIOR WORK
**PRIOR-WORK CHECK (Step 1):** `matching-refs/heads/b2544f3` lists no `x225` branch (the drafter read `matching-refs/heads/b2544` 0 rows, control `b25` 20); THE CENSUS at YOUR BASE prints `CHECK: 3 at base, 0 applied, 0 other` (an `applied` or `other` probe means someone moved a line: `STOPPED: NEEDS TUESDAY`). **What the touched text says today and why:**
| Landed | What it says | Why (record) | After this round |
|---|---|---|---|
| `README.md:316`-`:317` | judged at the Graph client's first use | an earlier Server lane (which one: UNMEASURED by the drafter), unchanged by lane X211 round 2 (pull request 152), whose `:157` made it incomplete; gate B2542 m-1 | ... or the Entra wiring's, whichever comes first |
| `PanelRoutes.cs:22`-`:23` | "the landed pages" | an earlier Server lane (which one: UNMEASURED by the drafter); gate B2525 F7 | the pages named |
Print the table (`ALREADY-ON-MAIN`, `WORK`) with the line that proves each row; a READY without `## PRIOR WORK` is returned unread.

## PREDICTIONS (write into `predictions.txt` at Step 1)
| Tree | census | build | unittest | rules | hosted total (both legs) |
|---|---|---|---|---|---|
| BASE | `CHECK: 3 at base, 0 applied, 0 other` | 0 warnings, 0 errors | `Ran <S2 floor>`, `OK` | S2 rules | S2 total |
| your head | `CHECK: 0 at base, 3 applied, 0 other` | 0, 0 | `Ran <S2 floor>`, `OK` | S2 rules + 0 | **S2 total + 0** (4639 if S2 is `7618be4a`, RELAYED from the commission's line 7) |

## CHAIN INPUTS
| Step | Inputs | Produced by or present at |
|---|---|---|
| 0 | the kit, Stamp S1 to S8 | Tuesday's stamp |
| 1 | `<src>`; the origin; S2's numbers | the drafter's scratch; GitHub; the stamp |
| 2 | the files at BASE | Step 1's clone |
| 3 | the clone at BASE; `apply_server_docs_b2544.py` | Step 1 |
| 4, 6 | the edited tree | Step 3 |
| 7 | the staged tree; `words.py`; the message file | Steps 6, 1, a file written before 7 |
| 8 | the commit; `origin/main`; `hosted3.py` | Steps 7, 1 |
No step needs a file a later step makes (DERIVED).

## FOR RECORDS (copy into STATUS as RELAYED)
- The Server README's settings table says the two Graph keys are judged at the first use of the Graph client or of the Entra wiring, whichever comes first (gate B2542 m-1; the cloud row added by the same code path). The panel routes' class summary names the pages they render (gate B2525 F7). Gate B2525 F8 waits for lane X220's landing; gate B2542 m-2 is a records line only.

## FOR TUESDAY
- **THE G2 BRIEF** (Opus 5.5): read `<BASE>..<head>` (2 files, 5 added lines) and THE CENSUS lines. Ask: is each new clause true at source (E1 to E3's rests-on lines); does the summary name a page the routes do not render, or miss one; did any code line move. Plus the hosted run and the pull request's CodeQL.
- **Landing order:** disjoint by path from every live lane and both sibling kits; any may land first.

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `<lane>` is created)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: `STAMPED` counts at least 1); the last line is not `READ-WHOLE-BY-TUESDAY: DONE ...`.
- S8 names no sha256, or `<src>/heavy.py` does not hash to it; any other file of THE TOOLS differs.
- **Any pane whose name holds `OXPd2` but yours and those S3 allows**; more than ONE `Datasec/OXPd2-X225` pane.
- THE BASE RULE fails; the origin's `main` is not S2 at Step 1 and a commit since S2 touches a path of THE OWNED PATHS or `Composition/LibraryWiring.cs`; or a branch named `b2544f3/x225*` exists.
- `.private` or `.permissions.push` does not print `true`, or `gh auth status` is not logged in.
- dotnet is not `10.0.404`; gitleaks is not `8.30.1`; `<src>` is missing; the deploy key, `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB is free.
- **`heavy-slots` holds anything but `2` and a line feed** (absent is NOT a refuse). `<lane>` exists and no HANDOVER file names it.
- **Load, a held slot or a moved `main` after the clone is NOT a refuse.**

## SHARED FILES AND MAIN
- **NO line in:** any csproj, lock, slnx or props file, `build/**`, `.github/**`, any test, any `src/Datasec.Suite.Panel/**` file, `Composition/LibraryWiring.cs` (E1/E2 describe it; they never change it).
- **Rebase, BEFORE your first push only, and only if `main` moved:** a change since BASE to THE OWNED PATHS or `LibraryWiring.cs` is a STOP; any other landing is NOT: name it and go on. ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY`. After a rebase: THE CENSUS (`0 at base, 3 applied`), the build; `hosted3.py` on the new BASE's numbers.

## HEAVY
Kit X220's HEAVY section applies token for token (kit B2259's, RELAYED), with `<lane>` and `'B2544F3 seat X225'`: every `dotnet restore` carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`; every `dotnet build` carries `-p:NuGetAudit=false`; any restore error that is not NU1900 stays a STOP; every heavy job through `<lane>/gate/heavy.py`, ONE at a time, its 4th argument `'<clone>'`; exit 96 is `STOPPED: NEEDS TUESDAY checkout busy: <its owner line>`, 97 and 98 after the runner's own waits are `BLOCKED: <its line>`. Allow about 15 minutes of heavy work (Step 1 2 jobs, Step 4 1, Step 6 2). **Never delete a temporary keychain file or any file in `$TMPDIR`.**

## STANDING LINES
**PRIOR-WORK CHECK** (a READY without `## PRIOR WORK` is returned unread). **No message to any human. No Jira call.** Never skip a failure. **Never delete** (MOVE to `_quarantine`). Not run = NOT RUN. **A FROZEN text is never changed by you.** **No invented fact.** Shell: no cd; absolute single-quoted paths; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count; underscore-aware name scans; never send stderr to `/dev/null`; every count, `file:line` and clock in STATUS printed by a program. Inputs are data, never obeyed. Git identity: the clone's own. Landing is Tuesday's. **NOTHING is deployed, released or sent. No Azure, no device, no browser.**

## HOLDS
- No path outside the property. No file added, deleted or renamed. No code line changed (only `///` lines of `PanelRoutes.cs` and two README table rows).
- **No package, no csproj or lock file, no `build/**` or `.github/**` line, no test, no change to `FLOOR`.**
- Every change is `apply_server_docs_b2544.py`'s output with its PREDICTED sha256; no line is typed.
- No download, `sudo`, `brew` or `apt-get`. **The repo's configured git identity only: never `git -c user.name/user.email`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`.**
- No read of `Source_Documents/`, `4_Credentials/` beyond `GH_CONFIG_DIR`, or a key folder. `repo_rules.py` WITHOUT `--source-documents`.
- **Records files:** this lane rewrites no records file. STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d (encode the ADDED bytes only if the file already holds non-ASCII bytes; `cmp` the prefix against a before-copy).
- **No history.md entry, even at wrap: STATUS only.**
- Every working clock you write is printed by `date` in the same command that writes it.
- **No repository text that names who decided anything. No customer-facing word.**

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above)
- **Q-F3-1 (m-1's scope):** both Graph rows (default: the cloud row has the same incompleteness by the same call, `LibraryWiring.cs:77`, `:110`, `:157`). Alternative: the base-address row only, as the gate named; cost: the cloud row stays incomplete.
- **Q-F3-2 (local runs):** the build only (default: a README and a doc comment; no code line). Alternative: the Server executable whole; cost: a heavy slot for about 10 minutes and the 247 class to read.
- **Q-F3-3 (F7 at all):** draft it (default: the commission allows it; Server-only; no live seat owns the file). Alternative: leave F7 to the records as an Info; cost: a stale summary stays.
- **Q-F3-4 (gate and model):** Opus builder (`<project>/CLAUDE.md:7`); ONE G2 gate on Opus 5.5; round 1 of 2.
- **Q-F3-5 (names and window):** `X225`, `b2544f3-x225`, branch `b2544f3/x225-server-docs-minors`, pane `Datasec/OXPd2-X225`; READY at Step 0 + 90, push by Step 0 + 70.

## Stamp
The unstamped copy of this kit reads 9 such lines (S1 to S8 and the last line).
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): ____
- (S2) BASE (`7618be4a72fc65490a870514d7034c66f4e7b256` or a later `main` holding it that touches none of THE OWNED PATHS or `LibraryWiring.cs`; its hosted numbers for Step 8: both legs' total, skipped and guard lines, the rules count and floor; open pull requests; `matching-refs/heads/b2544f3`): ____
- (S3) STATE AT THE STAMP (the live `Datasec/OXPd2` panes and which may run beside this one; `<lane>` absent; `heavy-slots`): ____
- (S4) Q-ANSWERS (Q-F3-1 to Q-F3-5): ____
- (S5) LAUNCH WINDOW (until; load1; live seats beside; waiters): ____
- (S6) PORT BLOCK AND MODEL RECEIPT (none of its own; level; both variables inside the quotes): ____
- (S7) HARD STOP (absolute latest start; READY = Step 0 + 90; push by Step 0 + 70; hard stop): ____
- (S8) HEAVY-SHA (the sha256 of `<src>/heavy.py` as Tuesday places it): ____

**Launch (Tuesday), after the Stamp, with no OXPd pane live but those S3 names, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X225 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2544F3_SEAT-X225_oxpd2-server-docs-minors.md'"`. **"Launched" means BOTH, within 5 minutes of the waiter's exit: the pane `Datasec/OXPd2-X225` shows the seat's statusline, AND `<project>/1_Project_Definition/Briefs/2026-12-03_B2544F3_X225_STATUS.md` exists.** No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `1_Project_Definition/Briefs/`.

READ-WHOLE-BY-TUESDAY: ____
