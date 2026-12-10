From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X445 (kit B3011A, Lane P): BACKLOG 485, 486 (words), 489, 470, 465 and 239 (README halves).** One commit, gate **G1**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3011 at 087be3f3; equal at 70711e0b)
`SP` = `src/Datasec.Suite.Panel/States/StatePage.cs`, `SPT` = `tests/Datasec.Suite.Panel.Tests/StatePageTests.cs`, `PBT` = `tests/Datasec.Suite.Panel.Tests/PlaybookStyleTests.cs`, `LP` = `src/Datasec.Suite.Panel/LauncherPage.cs`, `HR` = `src/Datasec.Suite.Panel/Hub/README.md`, `PST` = `tests/Datasec.Suite.Panel.Hub.Tests/PhoneSignInPageTests.cs`, `SPR` = `src/Datasec.Suite.Panel/Apps/SharePoint/README.md`, `MR` = `src/Datasec.Suite.Panel/README.md`; READ ONLY: `PS` = `src/Datasec.Suite.Panel/PanelStyle.cs`, `PSP` = `src/Datasec.Suite.Panel/Hub/PhoneSignInPage.cs`, `SH` = `src/Datasec.Suite.Panel/PanelShell.cs`, `HF` = `src/Datasec.Suite.Panel/Hub/HubFrame.cs`, `PR` = `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`, `HOST` = `src/Datasec.Suite.Server/ServerHost.cs`.
- **485** `SP:108` writes `frame rl-on` always, the rail only signed in (`SP:110-113`): signed out keeps `PS:478-479`'s offset. Hub: plain frame (`HF:37`).
- **486** Deliberate: `LP:157` no target, `PR:166` `false`, no job source; PB03 (`PBT:126-170`) pins it. Stale: `LP:54`, `LP:150` (`HOST:238`).
- **489** PB01 (`PBT:50-65`) checks no fit (`PBT:369` skips launcher, rail).
- **470** `PanelAssets.cs:29,33` and `PST:812-813` split on spaces only; emitter `PSP:370-371`.
- **465** `HR:39`, `HR:51` "not served yet"; `HOST:211-218` serve both; `HubPaths.PhoneCode`: 0 routes.
- **239** `SPR:44` "every address" (shell links; `SitesPage.cs:66`); `SPR:46-47` (display-name label).

## RULES (CLOSED; else a STOP question)
1. **485** `SP:108` becomes `b.Append(SignedOut(state) ? "<div class=\"frame\">\n" : "<div class=\"frame rl-on\">\n");`; `SP` Render summary gains T1.
2. **486** `LP:54` is T2 (`///` kept), `LP:150` T3. No code.
3. **465, 239** T4 is `HR:39`, T5 `HR:51`; T6 the first sentence of `SPR:44`; T7 `SPR:46-47`. Reflow to the file's width.
4. **470** `MR` Forms bullet (`MR:68-69`) gains T8. The script is NOT changed.
```
T1 A signed-out state writes the plain frame, as the hub's frame does, so no strip is kept for a rail it does not draw.
T2 host wires no job source yet, so its pick page answers only that the list is unavailable), is shown as not available yet.
T3 /// <summary>The first page of an app the launcher links; null for Universal Print, whose job source the host does not wire yet.</summary>
T4 - The phone sign-in by link, printer side (`PhoneSignInPage`; the host draws it at `HubPaths.Phone` and takes its match and Cancel posts; the code button's post, `HubPaths.PhoneCode`, has no route on the host): waiting for the link
T5 - The phone sign-in by link, phone side (`PhoneLinkPage`; the host serves it at `PhoneLinkPage.PathPrefix` and the link, GET and POST), each in the plain frame with NO script: the
T6 - Paths: every address of this folder's pages is a path under `/panel/sharepoint/` (`SharePointPaths`), but for the shell's links to the apps and the sign-out and the site list's links to the app's information and guide pages (`CommonPaths`).
T7 - Every site, library, folder, item and field is a handle of the host; a site id, a drive id, an item id or a column's own name (`LibraryColumn.Name`) is never rendered; a column's display name is its field's label.
T8 The number match's forms and buttons write their class tokens apart by single spaces, because the script splits class tokens on spaces only.
M1 Panel: signed-out state pages keep no rail strip; launcher and rail fit pinned; texts current
M2 Signed-out state pages write the plain frame, as the sign-in hub does. PB11 fits the
M3 launcher and the rail in each profile; P16 pins single-space classes on the number
M4 match. Launcher, hub, SharePoint and module texts made current. Backlog 485, 486,
M5 489, 470; the README halves of 465 and 239.
```

## CELLS AND PREDICTION (each a Theory over Compact, Standard, Large)
**Y14** (`SPT`): a signed-out state: `<div class="frame">` once, `rl-on` 0, `class="rail"` 0; the 10 others `frame rl-on` and rail once. **Y12**: signed-out line 9 is `<div class="frame">`; **Y11** (`SPT:372`) cuts at `<div class="frame`.
**PB11** (`PBT`), px read from `PanelAssets.Stylesheet` (the last rule naming `.p-x <sel>`, else `<sel>`): launcher cols = floor((frame W - `.lts` pad-left) / (`.lts li` W + margin-left)) = 3, 5, 3 (s, c, l); ceil(5/cols) x (margin-top + H) <= frame H - `.cnt` top - bottom. Rail, s and l (`.p-c .rail` none): n = `rl-b` of `SH.Rail("x")` but `rl-so` (6); n x (margin-top + H) <= rail H - `.rl-so` bottom - H; margin-left + W <= `.rail` W. DERIVED: s 352<=380, 312<=452, 54<=64; c 118<=124; l 528<=556, 336<=640, 60<=72.
**P16** (`PST`): on the match page every `class` value of a `form` or `button` matches `^[^\s]+( [^\s]+)*$`.
At BASE **red = Y14, 3 rows only**. Mutants (run, undone, `git diff --quiet`): **mStripKept** Rule 1 undone: Y14 red only; **mTileTall** `PS:446` height 160px to 190px: PB11 Standard red; **mRailTall** `PS:485` height 44px to 80px: PB11 Standard red; **mTabToken** `PSP:371` `ps-num` to `x\tps-num`: P16 3 rows red (P15 may too: print). Else STOP. Totals: Panel.Tests +6, Panel.Hub.Tests +3: **T+9** (PREDICTED); RULES = S2's.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3011a-x445`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3011a/x445-oxpd-panel-follow-ups` (push only it); launch name `Datasec/OXPd2-X445`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x445.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `SP`, `SPT`, `PBT`, `LP`, `HR`, `PST`, `SPR`, `MR`. **Any other path (`PS`, `PSP`, `SH`, PageScan, Server): STOP.**
**PARTITION** (breach = STOP): **X446** (Lane A: `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` + tests), **X447** (Lane F: `build/**`, `ci.yml`), **X444** (OneDrive README), **records seats** (CLARIFICATIONS.md, BACKLOG.md); 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3011a` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x445` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not SP `5bec4853a4`, SPT `4cc699977d`, PBT `ae6dc1a313`, LP `f5d0ef9bab`, HR `7209cf4706`, PST `0c8c224a22`, SPR `d6d731d485`, MR `638ff54922`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3011A_X445_STATUS.md`: `PROGRESS B3011A-X445: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x445.txt` (M1, a blank line, M2-M5, each without its label; sha256 `8faa1c4b08a87fc3`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); Totals of Panel.Tests and Panel.Hub.Tests; 0: STOP.
2. **Tests first.** Y14, PB11, P16, Y11/Y12 edits; compile cells and each mutant (error: STOP q); red as predicted, else STOP.
3. **Rules 1-4.** 0 warnings; Failed 0; Totals = Step 1's + 6, + 3; mStripKept.
4. **Chain:** `git add` the 8; OWNED PATHS by program (plant `PS`: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X445_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+9> --rules <S2> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux <S2> --guard-windows <S2>`. **Main moved**: rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 9, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3011A_X445_HANDOVER.md`, ending `HANDOVER B3011A-X445: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutants, NOT RUN (device, browser); FOR RECORDS at `<sha40>`: 485, 489, 470 met; 486 cause recorded, tile off; 465, 239 README halves met (rest open). **LAST LINE:** `READY B3011A-X445: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` range at BASE (with CLAUDE.md 50496 B): `SP` 74-130, `SPT` 20-45, 285-310, 365-380, 394-427, `PBT` 1-65, 117-130, 341-400, `LP` 44-104, 145-158, `HR` 36-60, `PST` 655-680, 790-827, `SPR` 40-50, `MR` 57-70, `PS` 20-26, 444-447, 474-493, `PSP` 360-373, `SH` 55-85, `HF` 30-40, `PR` 159-168, `HOST` 209-218, 238. Heavy: Panel builds take the slot; whole run last. No device, tenant, Azure or human message; quarantine, never delete; no seat id in the repo or history.md entry.

## Questions with defaults
Q1 a cell not writable as CELLS says: (a) STOP q; (b) drop it. Q2 an unpredicted red (P15 under mTabToken aside): (a) STOP q; (b) go on.

## Stamp
- (S1) STAMP: Tuesday s539 at 00:47 (Opus 5.5). Checklist: kit and B3011 report read whole with the Read tool; who-decided grep 0 hits (control STOP 11): Lane P and its scope are Tuesday's (sweep B3010, commission B3011-B3013); BASE re-measured at main 6ca09c66 by gh contents GET: the 8 blobs equal the REFUSE list (PR 293's 9 files are disjoint). Source lines printed at 6ca09c66 by Tuesday: T1 HF:37 plain frame, SP:108 always rl-on, SP:110-113 rail only signed in; T2/T3 LP:52-54 and LP:150 stale against HOST:238-240 (Universal Print Held, Release, Pull mapped) and UPR:14-15 (503 list-unavailable), UPR:59 (no job source wired, still true); T4 HOST:211-216 (Phone, Match, Cancel mapped; PhoneCode 0 in HOST, control PhoneMatch 1); T5 HOST:217-218 PhoneLinkRoutes.Path GET+POST, PhoneLinkPage.PathPrefix "/p/" (PLP:80), the value of PhoneLinkRoutes.Path NOT read by Tuesday: Step 1 re-prints it, a mismatch is a STOP q; T6 SitesPage:66 header links; T8 PanelAssets:29,33 split on single spaces (PSP:371 emits ps-num). State words (not landed, in build, in flight, owed): 0 in the kit. Outside the frame of P16 ("every class value of a form or button"): input elements, other attributes and class values on non-form elements are NOT pinned: a limit, not this lane. Mutants mTileTall, mRailTall, mTabToken edit PS and PSP temporarily: that is NOT an OWNED PATHS breach while each is undone with `git diff --quiet` before the next step; the OWNED PATHS check is on the commit diff. words.py on M1-M5 and T1-T8: the drafter's run, clean, control 13 of 13 (RELAYED); the seat re-runs it at Step 5.
- (S2) BASE (main sha40; hosted Total T; guard counts; rules count): main = 6ca09c66f07b1ead1bec3a23fc2910fdea10f589 (PR 293 squash, parent 70711e0b). Main push run 48557474671, read by Tuesday with hosted3.py: HOSTED PASS; T 6261 both legs; skipped 4 linux / 21 windows; unit ran 162 floor 162; guards 48 linux / 49 windows; rules 1217. So Step 6: --total 6270 --rules 1217 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --guard-linux 48 --guard-windows 49 (T+9 PREDICTED; if Step 3 measures another delta, --total = 6261 + the measured delta, said in STATUS).
- (S3) PANES AND SLOT: no OXPd2 seat pane live at the stamp. Allowed beside: Datasec/OXPd2-X448 (the X447 fix round, build/** and its tests, partition row X447). Any other OXPd2 pane appearing: STOP q. Heavy: heavy.py queues, never a STOP.
- (S4) Q-ANSWERS: report Q1 a (plain frame for signed-out states), Q2 a (486 words only, cause recorded, tile stays off), Q3 a (488 to the Lane S kit), Q4 a (pin single-space classes, script unchanged), Q5 a (472 to a Universal Print lane), Q6 a (280 and 468 stay open). Kit Q1 a (STOP q), Q2 a (STOP q; P15 under mTabToken aside, print it).
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json opus entry) at opus level; Tuesday's standing newest-Opus rule (2026-11-21); 7d gauge 59%.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94, heavy.py df9add82469efad0, hosted3.py 969fe376db2f8823, words.py 1863886bb7e2a421 (Tuesday's shasum at this stamp).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 01:12; push by 03:17; READY by 04:07; hard stop 04:37 (HANDOVER per Step 7).

READ-WHOLE-BY-TUESDAY: DONE
