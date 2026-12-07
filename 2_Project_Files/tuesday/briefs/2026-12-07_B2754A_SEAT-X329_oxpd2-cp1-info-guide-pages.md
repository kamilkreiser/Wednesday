From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X329 (kit B2754A), lane CP1: host routes for the information page (C5) and app guide (C6) of all five apps; the Server README's TryLater sentence names the confirmation.** One commit. Gate **G1**, round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C2, `fleet/specs/model-routing.md:92`). No printer, `az`, Jira, deploy, mail or records file. Marks: MEASURED (sidecar `.measured`), RELAYED, PREDICTED. Drafted read-only for Tuesday s466.

## PLACES
**BASE** = main `f25abc4c2a6804722478b870312e1abab119fc0d` (MEASURED; 0 open pull requests) or S2's. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2754a-x329`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s466/d2754/kitA-tools` (copy only; `disjoint2754.py` is beside it); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `SV`/`PN` = `src/Datasec.Suite.Server`/`.Panel`, `ST` = `tests/Datasec.Suite.Server.Tests`. Branch `b2754a/x329-common-info-guide`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source)
`<project>/BACKLOG.md` **324** (2540-2546: "three duties of the host, which is not built"; this is part P1, **324 stays open**) and **393** (3075-3081: "omits the confirmation, which answers TryLater too"); design note `<tb>/2026-12-07_B2721F_COMMON-OPTION-PAGES-HOST-DESIGN.md` lines 19-27, 65-71, 84, 103-107.

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **Paths** (new `PN/Apps/Common/CommonPaths.cs`): `/panel/<app>/info` and `/panel/<app>/guide` for `onedrive`, `sharepoint`, `teams`, `mailflow`, `universalprint`.
2. **One handler** (new `SV/Panel/CommonRoutes.cs`), GET only, in the first-list order of `SV/Panel/TeamsRoutes.cs:37-56`: not HTTPS as `PanelRoutes.NotHttps`; no live session 403 SignInAgain; any query 400 General; app off (`session.IsOff`) 403 NotAllowed; Mailflow at Compact 403 NotAllowed (`MailflowRoutes.cs:337-340`). Then `InformationPage.Render` or `AppGuidePage.Render`; Close = its first list.
3. **Version:** `<Version>0.1.0</Version>` in an unconditional PropertyGroup of `SV/Datasec.Suite.Server.csproj`; C5 shows the Server assembly's version to three parts. No other csproj, package or lock change.
4. **Status lines:** one call to the app's first list, bounded 10 s, as its first-list route calls it (own token helper). Any HTTP answer Connected, none NotConnected; normal or 403 Available, 429 or 5xx NotAvailable, none NotChecked; Universal Print NotChecked twice, no call. Switches nothing off, adds no handle. Needs a file outside OWNED PATHS: STOP.
5. **Links:** the five first pages (`BrowsePage`, `SitesPage`, `TeamsListPage`, `MailListPage`, `HeldJobsPage`) draw two header links, class `hb no-c`, labels `CommonText.InfoTitle` / `GuideTitle`, through `ShellPlaces` as `MailListPage.cs:72`.
6. **READMEs:** `SV/README.md:18` reads "the settings page, its confirmation and its change answer TryLater"; one route row per new route family; the Common README names both routes. The phone entry line `SV/ServerHost.cs:202` does not move.

## OWNED PATHS (a property, then at least these)
Only files carrying CP1's change or a cell that pins it: at least the 31 rows of `<src>/owned_x329.txt` (24 A/M, 3 of them added; 7 P = header pinners, MEASURED to assert a first page's `hdr-r`, changed ONLY where a landed expected text gains the two links, each cell named in STATUS). Never: a deleted cell, `PanelRoutes.cs`, `PanelSessions.cs`, `PanelSignIn.cs`, `PanelPhoneSignIn.cs`, an app route file, `Options/**`, `Hub/**`, a lock file, `.github/**`, `build/**`. Any other shape: prove it meets the property or STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A slot unfilled or no `READ-WHOLE-BY-TUESDAY: DONE` last line; a `<src>` file differs from S6; `<lane>` exists; `matching-refs/heads/b2754a` length not `0` by `gh api -X GET` (control `heads/b27`); `gh` not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`; `<project>/.tools/dotnet/dotnet --version` not `10.0.404`; `<project>/.tools/heavy-slots` not `2`; an `OXPd2` pane S3 does not allow.

## THE WORK
0. FIRST line of `<briefs>/2026-12-07_B2754A_X329_STATUS.md`: `PROGRESS B2754A-X329: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` + a `date` clock from the same command.
1. **Setup, PRIOR WORK.** `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`, sha256; `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `switch -c` the branch at S2. PRIOR WORK: the `b2754a` refs; `git -C '<clone>' --no-optional-locks grep -c -i -F 'CommonApp' HEAD -- src/Datasec.Suite.Server` prints nothing, rc 1 (control: over `src/Datasec.Suite.Panel` prints rows); `<briefs>` held no `x329` name. BASE (HEAVY): locked restore, build, Server and Panel test executables, each `Total:`.
2. **Read** THE AUTHORITY, `TeamsRoutes.cs:37-90`, `ST/PanelFakes.cs`; a source that differs from this kit is a STOP. Predictions to `<lane>/scratch/predictions_x329.txt` (each new cell's red on BASE; totals; rules 1145 + 3 = 1148; guards 48, 46, 49, 47).
3. **Red first on BASE's product.** Cells name paths as literals, never the new constants, so each red is at run time. `ST/CommonRoutesCellTests.cs`, labels `CI01` on (free, MEASURED): every check of DESIGN 2, each page per app and profile (version = the assembly's), each status pair of DESIGN 4 from a fake answer, POST 405, nothing switched off. Page cells: both links with `no-c`. A predicted red that passes, or a `Total:` of 0, is a STOP.
4. **Green.** THE DESIGN; build `0 Warning(s)`; Step 3's reds green; pinners as OWNED PATHS allows.
5. **Mutants** (`<lane>/gate/mutants_c3.py`; your rows in `<lane>/scratch/mutants_x329.json` after Step 4, each NEW text compiled once): `mSession`, `mOff` (each check gone), `mCompact` (`no-c` gone), `mVersion` (another version), each with its cell. Last line `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`.
6. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2754A seat X329'`: `git add` by name; locked restore (lock files equal BASE); build; whole solution `failed: 0`; publishes, `release_guard.py`; `unittest` 162; `repo_rules.py .` 1148.
7. **CHECKS:** OWNED PATHS by program with a control; `gitleaks git --staged` clean (planted-token control); `words.py` on added lines and message; CodeQL local NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.** ONE commit `-F '<lane>/gate/commit-message-x329.txt'`, configured identity only (never `git -c user.*` or `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Fetch main: a landing on an owned path is `STOPPED: NEEDS TUESDAY main moved under <path>`, except seat X328's (`SV/README.md:292-293`): rebase; a conflict is `rebase --abort` and STOP. Push by sha, no force; compare ahead 1 behind 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <BASE total + new cases> --rules 1148 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (BASE run 47762954261: 5406, 1145, MEASURED; another main: re-derive by GET). Red is a STOP; never re-run.
9. **CONTEXT BAND:** at about 75% stop safe; write `<briefs>/2026-12-07_B2754A_X329_HANDOVER.md`.
10. STATUS: a section per step, PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN, FOR TUESDAY. **LAST LINE exactly one of:** `READY B2754A-X329: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2754A-X329: next <step> | done <steps>`.

## HEAVY
ONE OXPd heavy slot via `<lane>/gate/heavy.py` only, as X316's kit line 145; every restore `CI=true`, `--locked-mode`, `-p:NuGetAudit=false`; a restore error not NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05`, Lab `Oxpd1WriteTests.V04`) are RECORDED; every hosted red is a STOP.

## PARTITION (by program)
X330 (kit B2754B, `Adapters.Oxpd1`): 0 shared files. X328 (QR host): 1, `SV/README.md` (its 292-293, yours 18 and the routes); it stops if a CP1 branch is on origin at its Step 0: S3 says when you push. X326 (M577, `<project>/.tools/b2748b-x326`): no repository write; never touch it. Control: a planted Hub path makes the X328 overlap 2.

## STANDING LINES AND HOLDS
No message to any human; never skip a failure; never delete (MOVE to quarantine); counts with a control; no B-number, seat id or name in repository text; STATUS via temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned.

## FOR RECORDS / FOR TUESDAY
393 done on landing; 324 open. G1: BASE..head whole; a skipped check; can the probe switch an app off or show a token; a landed cell weakened.

## Questions with defaults (none STOP-class)
Q-1 fold 393: yes. Q-2 DESIGN 4; (b) no probe, NotChecked. Q-3 `0.1.0`. Q-4 links on every page the five draw; (b) first page only. Q-5 push after X328 lands.

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole): ____
- (S2) BASE (40 hex; its push run's total, rules, unit, floor; open pull requests; `matching-refs/heads/b2754a`): ____
- (S3) PANES (OXPd panes allowed beside you; when you may push; heavy-slots): ____
- (S4) Q-ANSWERS (Q-1 to Q-5): ____
- (S5) MODEL-AND-LEVEL (model id, routing row, level; port block): ____
- (S6) TOOLS-SHA (sha256 of each file in `<src>`): ____
- (S7) HARD-STOP (latest start; push by; READY by; hard stop): ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X329 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2754A_SEAT-X329_oxpd2-cp1-info-guide-pages.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: ____
