From Tuesday, Datasec / OXPd_2. **STATUS is the channel and the wrap**; a question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Seat X338 (kit B2776): the six Minor findings of the gates on PRs 227 and 228, and one README row.** One commit. Gate **G1 security tier** (items 1-3 touch the sign-in authority check), round 1 of 2. Model `claude-opus-5-5` (`<project>/CLAUDE.md:7`; routing row C3, `fleet/specs/model-routing.md:93`). No printer, `az`, Jira, deploy, mail or records file. Marks: MEASURED (sidecar `.measured`), DERIVED, RELAYED, PREDICTED. Drafted read-only for Tuesday s473 (B2776).

## PLACES
**BASE** = main `7ff83baca69a93b032b0b1769daa669a76bf9b21` (MEASURED; PR 229; 0 open PRs) or S2's. Every `file:line` below is at that sha (MEASURED). `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`2_Project_Files` READ ONLY); `<lane>` = `<project>/.tools/b2776-x338`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s473/d2776/kit-tools` (copy only); `<briefs>` = `<project>/1_Project_Definition/Briefs`; `<tb>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`; `EN` = `src/Datasec.Suite.Identity.Entra`, `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`, `PC` = `src/Datasec.Suite.Panel/Apps/Common`. Branch `b2776/x338-gate-followups`, push only it; Tuesday squash-lands (`<project>/CLAUDE.md:82`). Never `cd`.

## THE AUTHORITY (RELAYED; read at source)
The two gate verdicts: `<tb>/2026-12-07_B2773_verify/VERDICT-X334.md` (F1, F2, F3; PR 227) and `<tb>/2026-12-07_B2774_verify/VERDICT-X333.md` (FOUND 1, 2, 3; PR 228). Not filed in `<project>/BACKLOG.md` (a grep for the findings' words printed 0; control `SV05` 3). Related, not duplicated: item 397 (`BACKLOG.md:3119`, the allow-list, closed by PR 227 in a records pass) and item 306 (`:2398`, a 4xx status read after an unknown piece, in the Graph library's find; this kit does not touch it).

## THE CODE AT BASE (MEASURED)
- `EN/EntraOptions.cs:22` `ReservedTestSuffix = ".test"`; `:161` the suffix check; `:45` the host check. No `#if`, `DEBUG` or `Conditional` in `EN` (0; control `ReservedTestSuffix` 2).
- `tests/Datasec.Suite.Identity.Entra.Tests/EntraTests.cs:580` E19; rows `seam` `:591`, `bare` `:592`.
- `EN/README.md:80` the DoD/`Custom` sentence (to `:81`); `:82` the seam paragraph (to `:87`). The README has no heading named security: that paragraph is its security note.
- `SV/README.md:550` the `Suite:Entra:Authority` row (it was `:535` before PR 228).
- `src/Datasec.Suite.Graph/GraphClient.cs:285` the retry list (408 in it); `:294` retries spent; `:314` `RetriesSpentKind` gives HttpStatus for any status but 429/503; `:277` a 416 whose retries are spent ends HttpStatus too.
- `SV/Panel/ScanRoutes.cs:169` `CauseOf`; `:174` the HttpStatus-below-500 arm (Refused); `:176` the NotConfirmed arm; callers 2 (control 3).
- `ST/ScanResultRoutesCellTests.cs:139` CR07 (Done's place at `:168`); `:181` CR08 (row `unconfirmed500` at `:213`); `:232` CR09 (pinned line at `:248`); `:408` `StartOf`. `ST/PanelFakes.cs:93` `PieceStatus` (every piece and status read).
- `PC/UploadResultPage.cs:36` the stored count; `:38` the count line; `PC/CommonStrings.cs:157`, `:158` the two count texts; `PC/README.md:17` the count line's words.
- `tests/Datasec.Suite.Panel.Common.Tests/CommonPageTests.cs:80` P03; `:294` P16's `47`; `:376` P20.
- `SV/Panel/PanelRoutes.cs:357` OneDrive's place with `?folder=`; `SV/Panel/SharePointRoutes.cs:436` SharePoint's `&folder=`. No cell pins a Done 303 carrying a folder (the one `Location`+`folder=` hit is N08, a print POST).

## THE DESIGN (Tuesday's defaults; S4 may change them)
1. **The dot (F2).** E19 gains rows `dotless` (`https://eviltest/`) and `latest` (`https://login.example.latest/`). No product change.
2. **The seam in production (F1): RECORD ONLY, no code** (the ruling Q-2 (a) of kit B2767B stands). One sentence closes the `EN/README.md:82` paragraph: the seam is compiled into every build, production included, with no build switch, and only the operator's configuration reaches it. STATUS FOR RECORDS names that line.
3. **DoD/`Custom` (F3).** `EN/README.md:80-81`: a DoD or `Custom` cloud has no preset, so it needs the setting; a setting that names a listed host is accepted (the cloud is not consulted); it is refused only when the setting is absent or names an unlisted host. `SV/README.md:550`, in place on its one line: the host must be one of `EntraOptions.KnownAuthorityHosts`, compared whole, on the default port.
4. **408 and 416 (FOUND 1).** In `CauseOf`, ahead of `:174`: `GraphCallException { Kind: GraphFailure.HttpStatus, StatusCode: HttpStatusCode.RequestTimeout or HttpStatusCode.RequestedRangeNotSatisfiable } => UploadFailure.NotConfirmed`; its summary names both. `GraphClient.cs` unchanged (Q-4). CR08 rows `timeout408` and `range416` (`rig.Graph.PieceStatus`), expected as `unconfirmed500`.
5. **The count line (FOUND 2, Tuesday's ruling).** A file stored with a failed follow-up is counted apart from the failed. Tag rule unchanged. Two new `CommonText` keys, used only when that count is above 0 (the words under FOR TUESDAY). CR09's pinned line changes with it; P16 47 becomes 49; P03 gains two stored rows; P20 gains one render with a stored and an unconfirmed item; `PC/README.md:17` and the page's summary name the new count. Nothing else on the page changes.
6. **Done from a folder (FOUND 3).** CR07 gains two rows, OneDrive and SharePoint each started in a folder: Done's 303 carries the folder handle. The three landed rows and their asserts are kept.

## OWNED PATHS (a property, then exactly these)
The 9 rows of `<src>/owned_x338.txt` (0 A, 9 M). Never: `ST/PanelFakes.cs`, `PanelRoutes.cs`, `SharePointRoutes.cs`, `EntraOptions.cs`, `GraphClient.cs` (a mutant only); a deleted or renamed cell; a lock file; `.github/**`; `build/**`. Any other shape is a STOP.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
- A slot is unfilled, or the last line is not `READ-WHOLE-BY-TUESDAY: DONE`.
- A `<src>` file differs from S6.
- `<lane>` exists.
- `matching-refs/heads/b2776` by `gh api -X GET` has a length other than `0` (control `heads/b27`).
- `gh` is not logged in under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`.
- `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`, or `<project>/.tools/heavy-slots` is not `2`.
- An `OXPd2` pane is live that S3 does not allow.

## THE WORK
0. The FIRST line of `<briefs>/2026-12-08_B2776_X338_STATUS.md` is `PROGRESS B2776-X338: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Then `cp -n` this kit into `<briefs>` and `cmp` it. Each step ends with `WORKING:` and a `date` clock from the same command.
1. **Setup and PRIOR WORK.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`. `cp -Rc '<src>' '<lane>/gate'`, sha256 each file. `python3 -I '<lane>/gate/clone.py' '<clone>' seat`, then `switch -c` at S2. PRIOR WORK: the `b2776` refs; `<briefs>` holds no `x338` name. BASE (HEAVY): locked restore, build, then the Entra, Server and Panel.Common test executables, each `Total:` (a Total of 0 is a STOP).
2. **The gap on BASE first.** `cp '<lane>/gate/mutants_x338_frozen.json' '<lane>/scratch/mutants_x338.json'`; `mutants_c3.py ... --list` exits 0; compile each NEW text once. Run `mSeamDot`, `mOdFolder`, `mSpFolder` on BASE's tests: each line must read `red NONE` and `DIFFER` (the gap). A red already is a STOP.
3. **Red first** (THE DESIGN's cells on BASE's product): CR08 `timeout408` and `range416`, CR09, P03's stored rows, P16 and P20 red; E19's two rows and CR07's two rows green (the product already does it). Write the predictions to `<lane>/scratch/predictions_x338.txt` first. A row that differs is a STOP.
4. **The change** (THE DESIGN 1-6). Build to `0 Warning(s)`; the three executables green.
5. **Mutants** on the new tests. Append, after Step 4, `mTimeoutRefused` (the new `CauseOf` arm removed; expected `ScanResultRoutesCellTests.CR08`) and `mStoredFailed` (the count line built as at BASE; expected `CommonPageTests.P03 CommonPageTests.P20`); compile each NEW text once (a compile error is a STOP question, never your own fix). The last line is `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`.
6. **Chain** in the forms of X316's kit Step 6 (`<tb>/2026-12-07_B2730C_SEAT-X316_oxpd2-server-printer-calls-addressing-2004.md:129`), owner word `'B2776 seat X338'`: the whole solution `failed: 0`, `repo_rules.py .` 1153 (no file added), `unittest` 162.
7. **CHECKS:** OWNED PATHS by program, with a control; `gitleaks git --staged` clean (planted-token control); `words.py` on the added lines and the message. CodeQL local: NOT RUN.
8. **Commit, MAIN MOVED, push, hosted.** ONE commit with `-F '<lane>/gate/commit-message-x338.txt'`, under the repo's configured identity only (never `git -c user.*`, never `GIT_AUTHOR_*`/`GIT_COMMITTER_*`); print `git log --format='%h %ae | %ce' -1`. Fetch main: a landing on an owned path is a STOP; any other landing follows S3. Push by sha, no force; the compare reads ahead 1 behind 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total <5612 + new cases> --rules 1153 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. BASE run 47828944636 read total 5612, rules 1153 (MEASURED from its logs); on another main, re-derive by GET. A red run is a STOP; never re-run it.
9. **CONTEXT BAND:** start no new step at about 70%; at about 75% stop safely and write `<briefs>/2026-12-08_B2776_X338_HANDOVER.md`.
10. STATUS has a section per step, plus PRIOR WORK, 247, 204, DEVIATIONS, NOT RUN, FOR RECORDS and FOR TUESDAY. **The LAST LINE is exactly one of:** `READY B2776-X338: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2776-X338: next <step> | done <steps>`.

## HEAVY
ONE OXPd heavy slot, only through `<lane>/gate/heavy.py`, as X316's kit line 145. Every restore carries `CI=true`, `--locked-mode` and `-p:NuGetAudit=false`; a restore error other than NU1900 is a STOP. Local reds of class 247 (a Server.Tests cell at its 120 s bound with a CELL-WATCH `step start` line) and class 204 (a lone red of `ContextTests.N08`, `.N14`, `ScanTests.S08`, `.S11`, `WriteTests.W05` or Lab `Oxpd1WriteTests.V04`) are RECORDED, not a STOP. Every hosted red is a STOP.

## PARTITION (by program: `s473/d2776/disjoint2776.py` over main's tree at 7ff83bac)
- X338 against X336 (kit B2772A): **1 shared file**, `SV/README.md`. So X338 goes FIRST and lands before X336 is stamped (X336 has not started: no lane); X336 then takes the new main as its BASE. If X336 has started, Q-7 (b) applies.
- X338 against X337 (kit B2772B) and X332 (no repository write): 0 shared files.
- Control: planting X336's `PanelRoutes.cs` raises X338-X336 to 2; Q-7 (b)'s set reads 0.

## STANDING LINES AND HOLDS
No message to any human. Never skip a failure. Never delete (MOVE to quarantine). Every count carries a control. No B-number, seat id or name goes in repository text. Write STATUS via a temp file and `os.replace`. **No history.md entry, even at wrap: STATUS only.** A READY without PRIOR WORK is returned. **Who else can call this with a value they choose:** the authority comes only from the operator's configuration (`SV/Composition/SuiteHostOptions.cs:103`, MEASURED); a Graph status comes from Microsoft's answer; the folder handle is the session's own reference, checked by `FolderOf` before any start. No request reaches a new value. If a step needs one: STOP.

## FOR RECORDS / FOR TUESDAY
- FOR RECORDS: B2773 F1 recorded at `EN/README.md:82` (the line the seat prints); F2, F3, FOUND 1-3 done on landing; X334's owed Server README row done.
- FOR TUESDAY (product words, for the stamp): `Finished: {0} of {1} uploaded, {2} failed, {3} stored with a failed follow-up.` and `Finished: {0} of {1} confirmed as uploaded, {2} failed, {3} not confirmed, {4} stored with a failed follow-up.` CR09 then reads `Finished: 0 of 1 uploaded, 0 failed, 1 stored with a failed follow-up.` Fit on the printer: UNMEASURED.
- G1 checks: is every landed E19 row kept; does any 4xx other than 408 and 416 move; is the tag unchanged.

## Questions with defaults
- Q-1: E19 rows `dotless` and `latest`.
- Q-2: one README sentence; no code.
- Q-4: map 408 and 416 in `CauseOf` only. (b) `RetriesSpentKind` returns a time-out kind for 408 (changes the Graph library for every caller).
- Q-5: two new texts, used only when a stored count is above 0; the words above. (b) one text with all four counts.
- Q-6: two CR07 rows (OneDrive and SharePoint). (b) OneDrive only.
- Q-7: X338 first, with the Server README row. (b) the 8 rows of `owned_x338_split.txt`; the row is owed to X336.
- Q-8: push when green.

## Stamp
- (S1) STAMP: ____
- (S2) BASE: ____
- (S3) PANES AND SLOT (OXPd panes allowed beside you, and which heavy slot is yours): ____
- (S4) Q-ANSWERS (and the product words of FOR TUESDAY): ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA: ____
- (S7) HARD-STOP (latest start, push-by, READY-by, hard stop): ____

**Launch (Tuesday), after the Stamp and when a heavy slot is free:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X338 "WED_USAGE_STOP=100 CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2776_SEAT-X338_oxpd2-gates-227-228-minor-followups.md'"`. Your commission is THIS file (read-only).

READ-WHOLE-BY-TUESDAY: ____
