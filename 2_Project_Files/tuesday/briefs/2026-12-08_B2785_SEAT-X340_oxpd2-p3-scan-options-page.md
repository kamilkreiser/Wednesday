From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X340 (kit B2785), lane P3 PART 1 of 2 (page C1, scan options): a per-session draft, the device's own options report, and routes to draw the page, change a setting and reset. Choices are NOT sent to the device (LIMIT).** One commit, gate **G1** round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C2, `fleet/specs/model-routing.md:92`). Fakes only; no records file. Marks: MEASURED (sidecar), DERIVED, RELAYED, PREDICTED. Drafted 03:20 AEDT.

## PLACES
**BASE** = main `892c977a0e3e9ec02adc693a6940a19e7d6019b8` (GET 03:15:22, 0 open PRs) or S2's; `file:line` at that sha. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2785-x340`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s477/d2785/kit-tools`; `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `SV` = `src/Datasec.Suite.Server`, `OP` = `src/Datasec.Suite.Panel/Apps/Common/Options`, `OX` = `src/Datasec.Suite.Adapters.Oxpd1`. Branch `b2785/x340-scan-options-draft`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; by range)
`<tb>/2026-12-07_B2721F_COMMON-OPTION-PAGES-HOST-DESIGN.md` 19-46 and 78-91; `<tb>/2026-12-08_B2783_SWEEP.md` 78-89; `<project>/BACKLOG.md` 2542-2551 (item 324); `<project>/1_Project_Definition/CLARIFICATIONS.md` 3651 (the provisional set) and 3720 (what the M577 lists). Item 324 closes only with P3, P5 and P6.

## THE CODE AT BASE (MEASURED)
- `SV/Panel/PanelRoutes.cs:379` StartScanAsync, `:709` EndSession; `SV/ServerHost.cs:139` starter binding, `:238` ScanResultRoutes.Map.
- Forms: `SV/Panel/ScanResultRoutes.cs`, `SV/Panel/PanelScanOutcomes.cs`. Device calls: `SV/Panel/Oxpd1PanelScanStarter.cs:45-61`. Public: `OX/Oxpd1Scan.cs:457` BasicOptionsProfile, `:378` Supported, `:375` FileTypesByColorMode; defaults expose only FileType `:338`, ColorMode `:341`.
- `OP/ScanOptionsPage.cs:51` Reset (a link); `OP/OptionLayout.cs:58` (all Basic), `:141` PostForm; `OP/OptionViews.cs:123` ScanOptionsView.
- `CommonPageTests.cs:317` (not owned) pins `Apps.Common`'s public types: add none there; `OptionPageTests.cs:341` pins Options' (owned). Labels SQ01-on, O18-on are free.

## LIMIT
`OX/Oxpd1Scan.cs:333`, `:335` are `internal`, visible only to the adapter's tests (`OX/Datasec.Suite.Adapters.Oxpd1.csproj:6`): sending choices needs an adapter method, and any `OX/` path is a STOP. Part 2 (after an adapter lane): starter files, the scan pages' Options links, their tests.

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **Paths** (`CommonPaths.cs`, three apps): `/panel/<app>/scan-options` (GET group, page); `/panel/<app>/scan-option` (GET setting; POST setting, value, key); `/panel/<app>/scan-options/reset` (POST key). No typed value goes into a link.
2. **Draft** `SV/Panel/PanelJobDraft.cs`, per session and app: Done's place, report, choices; opened by cells only (Q-X3); Reset restores the start set; StartScanAsync and EndSession drop it.
3. **Report** `SV/Panel/PanelDeviceOptions.cs` (interface and reader, bound in `ServerHost.cs`): ONE profile read and ONE default read per draft; a failure is 503 TryLater, no page.
4. **Rows** (B2721F line 42): file type, resolution, sides (plexModes), colour, orientation, blank pages (Q-X2). Start: the provisional set where listed, else the public default (file type, colour), else no row (Q4).
5. **Routes** `SV/Panel/ScanOptionRoutes.cs`: ScanResultRoutes' check order; no draft 404; POST without the key 403; an unlisted value 400, draft unchanged; change and reset 303 to the page; Done the draft's place.
6. **Pages:** Reset a `PostForm` with the key; the change page a second render in `ScanOptionsPage.cs`, a POST form per reported value (Q-X1); plain words in `OptionStrings.cs`; `OP/README.md` updated.

## OWNED PATHS (a property, then at most these)
Files carrying this change or a cell pinning it: the 14 rows of `<src>/owned_x340.txt` (4 A, 10 M). Never: `SV/README.md` (X339's; this part's paragraph is OWED), starter files, scan pages, SharePoint or Teams routes, `PanelSignIn.cs`, `PanelPhoneSignIn.cs`, `Hub/**`, `SV/Oxpd1/**`, `OX/**`, HostRig (use its also hook), lock files, `.github/**`, `build/**`. Any other shape: STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A slot unfilled or the last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` file differs from S6; `<lane>` exists; `matching-refs/heads/b2785` by GET not empty (control `heads/b27` not empty); `<project>/.tools/dotnet/dotnet --version` not 10.0.404 or `heavy-slots` not 2; an OXPd pane S3 does not allow. **Until 11:45 AEDT 2026-12-08** this pane is `Datasec/OXPd2-X340` and never runs `azbridge`, touches the M577 or deploys.

## THE WORK
0. FIRST line of `<briefs>/2026-12-08_B2785_X340_STATUS.md`: `PROGRESS B2785-X340: PENDING`, within 5 minutes; REFUSE AT ONCE; `cp -n` this kit into `<briefs>`, `cmp`. Each step ends `WORKING:` plus a `date` clock.
1. **Setup, PRIOR WORK, BASE.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; copy `<src>` to `<lane>/gate`, sha256 each; `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `switch -c` at S2. PRIOR WORK: `b2785` refs; `git grep -F 'scan-options'` over src and tests empty (control `'scan-result'` not empty); no `x340` name in `<briefs>`. BASE (HEAVY): locked restore, build, Server and Panel.Common executables; a `Total:` of 0 is a STOP.
2. **Cells first, red on BASE:** `tests/Datasec.Suite.Server.Tests/ScanOptionRoutesCellTests.cs` SQ01-on (fake report via HostRig's also hook) and OptionPageTests O18-on: DESIGN 2-6's answers, one read per draft, Q4's start set, the draft gone after a scan start and a sign-out, no posted value echoed in a link. Predictions to `<lane>/scratch/predictions_x340.txt` first.
3. **The part** (DESIGN 1-6). Compile the new files once first (drafter compiled nothing); an error not from your own text is a STOP question. `0 Warning(s)`, both executables green.
4. **Mutants** (`mutants_c3.py`, rows after Step 3): no drop at start; none at end; unlisted value kept; Reset a link; key unchecked; report read twice; failure drawn empty. All MATCH, all undone.
5. **Chain** as `<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`, owner word `'B2785 seat X340'`: add by name; locked restore (lock files equal BASE), build; whole solution `failed: 0`; publishes, `release_guard.py`, `unittest`, `repo_rules.py .`.
6. **CHECKS:** owned paths by program (control); `gitleaks git --staged` (planted control); `words.py` on added lines and message. Local CodeQL: NOT RUN.
7. **Commit, push, hosted.** ONE commit from `<lane>/gate/commit-message-x340.txt`, the repo's configured identity only (never `git -c user.*`, `GIT_AUTHOR_*`, `GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. A landing on an owned path: STOP. Push by sha, no force. `hosted3.py <sha40> '<lane>/logs/hosted' --wait --total <BASE total + new cases> --rules <local count> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (RELAYED from kit B2780 at this sha; BASE total 5650). Red: STOP, never re-run.
8. **CONTEXT BAND:** no new step at ~70%; at ~75% stop safely, write `<briefs>/2026-12-08_B2785_X340_HANDOVER.md`.
9. STATUS: a section per step, PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS, FOR TUESDAY. **LAST LINE:** `READY B2785-X340: <sha40>`, `STOPPED: NEEDS TUESDAY <q>`, `BLOCKED: <reason>` or `HANDOVER B2785-X340: next <step> | done <steps>`.

## HEAVY
ONE OXPd slot via `<lane>/gate/heavy.py`; every restore/build `CI=true`, `--locked-mode`, `-p:NuGetAudit=false`; a restore error other than NU1900 is a STOP. Local classes 247 (a Server.Tests cell at its 120 s bound, CELL-WATCH `step start`) and 204 (a lone red of ContextTests.N08, .N14, ScanTests.S08, .S11, WriteTests.W05, Lab Oxpd1WriteTests.V04) are RECORDED, not a STOP. Any hosted red is a STOP.

## PARTITION (`s477/d2785/disjoint2785.py`)
X339 (kit B2780, 9 rows): 0 shared (control: plant `SV/README.md`, 1, FIRED); 14 rows inside the sweep's 22, 0 on the STOP list. X332 writes no repository.

## STANDING LINES AND HOLDS
No message to any human; never skip a failure; never delete (quarantine); no B-number, seat id or name in repository text; STATUS via temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. **Who else can call this with a value they choose:** a session's holder, by query and form; each value is checked against the report.

## Questions with defaults
- **Q-X0 (STOP-class, scope):** part 1 only (LIMIT). (b) wait for an adapter lane, kit P3 whole.
- Q-X1: change page in `ScanOptionsPage.cs`. (b) a new file.
- Q-X2: original size left out (default not public). (b) first listed size.
- Q-X3: no Options link yet. (b) none.
- Q4 (Tuesday's default): DESIGN 4; the PR says the set reaches the printer only in part 2.

## Stamp
- (S1) STAMP: STAMPED 03:25 AEDT 2026-12-08 by Tuesday s477. Read whole by Tuesday with the Read tool (72 lines, 10062 B: over the 10 KB guide by 62 B, accepted). Tuesday measured at the stamp: main 892c977a by GET at 03:25:04, 0 open PRs; Oxpd1Scan.cs at BASE :333 and :335 'internal', :338 FileType and :341 ColorMode public, :457 BasicOptionsProfile public (the LIMIT's premise holds). Read list 165065 B (drafter's sum, RELAYED, under 250 KB).
- (S2) BASE: 892c977a0e3e9ec02adc693a6940a19e7d6019b8 (GET 03:25:04 by Tuesday).
- (S3) PANES AND SLOT (OXPd panes allowed beside you, and which heavy slot is yours): Allowed beside you: Datasec/OXPd2-X339 (build, kit B2780, holds one heavy slot; 0 shared paths; Tuesday wrote it an ANSWER-1 allowing you), Datasec/OXPd2-X332 (from about 09:30: no repository write, no heavy slot; it runs azbridge and reads the M577, which you never touch) and any Datasec/OXPd2-R<n> records seat. Heavy slot: the one heavy.py grants you (the other is X339's).
- (S4) Q-ANSWERS: Tuesday's rulings (s477): Q-X0 = default, PART 1 ONLY (premise read at BASE as in S1); Q-X1 = default (change page in ScanOptionsPage.cs); Q-X2 = default (original size left out); Q-X3 = default (no Options link yet); Q4 = DESIGN 4 as written, and the PR body says the set reaches the printer only in part 2.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5, level opus (routing row C2).
- (S6) TOOLS-SHA: clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; commit-message-x340.txt d54252a9654af49e5a04b06840384acd04cf5b2dc6c7e4f3148867069875db90; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; mutants_c3.py 08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27; owned_x340.txt f72bc110da7f672b5e2228d49fbb89d13c20dba1fa2b10c57761365f9f368967; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop): latest start 03:55, push-by 06:25, READY-by 06:55, hard stop 07:25 (AEDT 2026-12-08).

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X340 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2785_SEAT-X340_oxpd2-p3-scan-options-page.md'"`. Your commission is THIS file.

READ-WHOLE-BY-TUESDAY: DONE 03:25 by Tuesday s477
