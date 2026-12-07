From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X335 (kit B2767C): the follow-ups of PR 226 (CP1). Owed 398: the SharePoint and Teams stray-text checks allow the two link labels only as the first page's header links. Owed 399: three cell summaries say what the cells test. Owed 400 is NOT built (Q-3).** Tests only. One commit. Gate **G2** (G1 if Q-3 is answered (b)), round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`). No printer, `az`, Jira, deploy, mail or records file. Marks: MEASURED (sidecar `.measured`), RELAYED, PREDICTED. Drafted read-only for Tuesday s471 (B2767). **Hard stop 05:30 AEDT Tue 2026-12-08.**

## PLACES
**BASE** = main `3db58c9373fb271efa0d5e91b60f7a2de907354d` (MEASURED) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2767c-x335`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s471/d2767/kitC-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `SP` = `tests/Datasec.Suite.Panel.SharePoint.Tests`, `TM` = `tests/Datasec.Suite.Panel.Teams.Tests`. Branch `b2767c/x335-stray-text-and-names`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source)
`<project>/BACKLOG.md` items **398** (header at 3126), **399** (3133) and **400** (3140). Their Where lines read at BASE (MEASURED):
- `SP/SharePointV2Tests.cs:122`: the SV05 name list holds "Information" and "App guide".
- `TM/TeamsV2Tests.cs:249`: the `Stray` set holds both.
- `SP/SharePointPlacesTests.cs:8-12` (the class summary), `:29` (SR01's summary) and `:34` (its name).
- `TM/TeamsPlacesTests.cs:44` (TP02's summary) and `:49` (its name).

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **398 (Q-1):** before the scan, SV05 and TV05 remove from a page's html exactly ONE copy of that app's header links, as the landed code draws them (`CommonLayout.HeaderLinks(CommonApp.SharePoint)` and `CommonApp.Teams`; internal, and visible to both test projects). They do this only for the first page (SitesPage, TeamsListPage). "Information" and "App guide" leave both allowed sets. Each cell gains a planted row: the text `Information` in a deeper page's body must be reported. The landed `zzq` plant stays.
2. **399 (Q-2):** correct the class summary of `SharePointPlacesTests`, SR01's summary and TP02's summary so that each names what the cell asserts at BASE (read the asserts first). Keep the names SR01, TP02 and P17, recorded as kept on purpose (renaming removes a cell's name; P17's summary was already corrected in PR 226, RELAYED, item 399).
3. **400 (Q-3): not built.** As filed, it is owed to the lane that wires Universal Print's job source, and it stays open. The state page (`HeldJobsPage.RenderListUnavailable`) draws through `StatePage.Render`, and only that page calls it (MEASURED, 1 file).

## OWNED PATHS (a property, then exactly these)
The 4 rows of `<src>/owned_x335.txt` (4 M, 0 A). Never:
- any `src/**` file (a mutant only);
- `tests/Datasec.Suite.Panel.Common.Tests/**` (X333's `CommonPageTests.cs`);
- a deleted or renamed cell;
- a lock file, `.github/**`, `build/**`.
Any other shape is a STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
- A slot is unfilled, or the last line is not `READ-WHOLE-BY-TUESDAY: DONE`.
- A `<src>` file differs from S6.
- `<lane>` exists.
- `matching-refs/heads/b2767c` by `gh api -X GET` has a length other than `0` (control `heads/b27`).
- `gh` is not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`.
- `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`.
- A live `OXPd2` pane that S3 does not allow.

## THE WORK
0. The FIRST line of `<briefs>/2026-12-07_B2767C_X335_STATUS.md` is `PROGRESS B2767C-X335: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Then `cp -n` this kit into `<briefs>` and `cmp` it. Each step ends with `WORKING:` and a `date` clock from the same command.
1. **Setup and PRIOR WORK.**
   - Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`.
   - `cp -Rc '<src>' '<lane>/gate'`, then sha256 each file.
   - `python3 -I '<lane>/gate/clone.py' '<clone>' seat`, then `switch -c` at S2.
   - PRIOR WORK: the `b2767c` refs; `<briefs>` holds no `x335` name.
   - BASE (HEAVY): locked restore, build, and the SharePoint and Teams panel test executables, each `Total:`.
2. **The gap on BASE first** (`<lane>/gate/mutants_c3.py`; rows in `<lane>/scratch/mutants_x335.json`; compile each NEW text once):
   - `mSpInfo` appends a text node `Information` to the body of `src/Datasec.Suite.Panel/Apps/SharePoint/LibrariesPage.cs`; cell `SV05`.
   - `mTmInfo` does the same in `src/Datasec.Suite.Panel/Apps/Teams/ChannelsPage.cs`; cell `TV05`.
   On BASE's tests both must SURVIVE (each prints DIFFER, which is the gap of 398). Record both lines; if either is red already, STOP.
3. **The change** (THE DESIGN 1 and 2). Build to `0 Warning(s)`; both executables green.
4. **Mutants again** on the new tests: the last line is `MUTANTS: 2 of 2 MATCH, 2 of 2 undone equal`. No other mutant: the header links themselves are pinned by the cells of PR 226, which this kit does not change.
5. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2767C seat X335'`: the whole solution `failed: 0`, `repo_rules.py .` 1148, `unittest` 162.
6. **CHECKS:** OWNED PATHS by program, with a control; `gitleaks git --staged` clean; `words.py` on the added lines and the message.
7. **Commit, MAIN MOVED, push, hosted.**
   - ONE commit with `-F '<lane>/gate/commit-message-x335.txt'`, under the configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`). Print `git log --format='%h %ae | %ce' -1`.
   - Fetch main. A landing on an owned path is a STOP; any other landing follows S3.
   - Push by sha, no force; the compare reads ahead 1 behind 0.
   - `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <5552 + new cases> --rules 1148 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. BASE run 47803146391 (MEASURED).
   - A red run is a STOP; never re-run it.
8. **CONTEXT BAND:** about 75%, `<briefs>/2026-12-07_B2767C_X335_HANDOVER.md`.
9. **The LAST LINE is exactly one of:** `READY B2767C-X335: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2767C-X335: next <step> | done <steps>`.

## HEAVY
Use ONE OXPd heavy slot, only through `<lane>/gate/heavy.py`, as X316's kit line 145. Every restore carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`. Reds of classes 247 and 204 (named by signature in X316's kit) are RECORDED locally; every hosted red is a STOP. **Two slots:** if X333 and X334 hold both, `heavy.py` waits up to 30 minutes and then fails. Tuesday launches this seat when a slot is free (S3).

## PARTITION (by program: `s471/d2767/disjoint2767.py` over main's tree)
- X335 against X333: 0 shared files.
- X335 against X334: 0 shared files.
- X335 against X332 (no repository write): 0 shared files.
- Control: Q-2's rename alternative adds `CommonPageTests.cs` (P17's file), and the X333-X335 overlap rises to 1. Under that alternative the rename waits until X333 has landed.

## STANDING LINES AND HOLDS
No message to any human. Never skip a failure. Never delete (MOVE to quarantine). Every count carries a control. No B-number, seat id or name goes in repository text. Write STATUS via a temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. Who can choose a value: no request reaches a test file.

## FOR RECORDS / FOR TUESDAY
398 and 399 are done on landing (399 with its names recorded as kept); 400 stays open. G2 checks: is a landed check now narrower, never wider; are both plants red.

## Questions with defaults
- Q-1: remove exactly the first page's header links before the scan.
- Q-2: summaries corrected, names kept.
- Q-3: 400 is not built. Alternative (b): the state page draws the two links, which changes `src/Datasec.Suite.Panel/States/StatePage.cs` and `HeldJobsPage.cs`; that is a product change and makes the gate G1.
- Q-4: push when green.

## Stamp
- (S1) STAMP: STAMPED 23:40 by Tuesday s473; read whole: this kit (Read tool, 93 lines) and the B2767 drafter report's kit C rows. Source lines printed by Tuesday at BASE by GitHub GET (raw contents at 3db58c93), each matches its sentence: SP/SharePointV2Tests.cs:122 the SV05 name list holds "Information" and "App guide"; TM/TeamsV2Tests.cs:249 the Stray allowed set holds both; SP/SharePointPlacesTests.cs:8-12 the class summary, :29 SR01's summary, :34 its name; TM/TeamsPlacesTests.cs:44 TP02's summary, :49 its name; BACKLOG.md:3126/3133/3140 items 398/399/400 (project root file, read locally); CommonLayout.cs:82 `internal static string HeaderLinks(CommonApp app)`, visible to both test projects (Datasec.Suite.Panel.csproj:5-6 InternalsVisibleTo SharePoint.Tests and Teams.Tests). OUTSIDE THE FRAME (checklist rule 4), each to be recorded in STATUS with how the new cells judge it: (a) a first page that draws the header links TWICE: the second copy must still be reported (remove exactly ONE copy); (b) a deeper page that draws the header links itself: GitHub code search (default-branch index, a representation) lists HeaderLinks callers SitesPage and TeamsListPage only among SharePoint/Teams pages, so a deeper page drawing them is today a defect the cell reports; if the seat MEASURES a deeper page that legitimately draws them, STOP; (c) the label text inside an attribute value rather than a text node: record what the scanner sees, never widen the set for it. Who-decided: Q-1..Q-4 are Tuesday's rulings (S4), not the product owner's.
- (S2) BASE: BASE 3db58c9373fb271efa0d5e91b60f7a2de907354d (origin main by gh api GET at 23:39:50); open PRs 0; matching-refs heads/b2767c 0 (control heads/b27 19); BASE push run 47803146391 total 5552, rules 1148, unit 162, floor 162 (RELAYED from the drafter's GET, not re-read). dotnet --version 10.0.404 (read by Tuesday).
- (S3) PANES AND SLOT (which seat's slot this seat takes): You take the heavy slot X334 released (X334 READY 0508c91f, pane %1803 closed; its gate B2773 is read-only and holds no slot). Allowed beside you: `Datasec/OXPd2-X333` (kit B2767A, CP2 scan result page, owns tests/Datasec.Suite.Panel.Common.Tests/CommonPageTests.cs: never yours; holds the other slot). X334's commit (6 files under src/Datasec.Suite.Identity.Entra, tests/Datasec.Suite.Identity.Entra.Tests, tests/Datasec.Suite.Server.Tests/EntraAuthorityCellTests.cs) may LAND on main while you work: it touches none of your owned paths. If main moves (X334 or X333), rebase your one commit onto the new main, re-derive the hosted totals by GET on the new main's push run (X334's head reported total 5568, rules 1149: do NOT assume, read), pass those to hosted3.py, and record it in DEVIATIONS; a landing on an owned path stays a STOP. Any other OXPd2 pane is a STOP.
- (S4) Q-ANSWERS: Q-1 YES (a): remove exactly ONE copy of the first page's header links before the scan. Q-2 YES (a): summaries corrected, names SR01, TP02, P17 kept (recorded as kept on purpose). Q-3 (a): 400 is NOT built; the gate stays G2. Q-4 YES push when green. All four are the kit's defaults, ruled by Tuesday s473 (not the product owner).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 -- `<project>/CLAUDE.md:7`, routing row C3 -- level opus -- no port used. Weekly gauge at the stamp 7d:74% (statusline at s473's boot).
- (S6) TOOLS-SHA: hashed by Tuesday at the stamp (7 files in `<src>`): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x335.txt 33a021222ef64ce6eaa3ff7a4127409e3d1fe8c9bb88f0d41c481c9c9483cc72; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; owned_x335.txt 8bc2bdb7979eb6272f02d8de3ea4d9727585db510e6157724885072873153601; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea.
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop no later than 05:30 AEDT Tue 2026-12-08): latest start 01:00 AEDT 2026-12-08; push by 04:00; READY by 05:00; hard stop 05:30 AEDT Tue 2026-12-08.

**Launch (Tuesday), after the Stamp and when a heavy slot is free:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X335 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2767C_SEAT-X335_oxpd2-pr226-followups-stray-text-names.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: DONE
