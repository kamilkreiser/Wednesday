From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question is its last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X442 (kit B3004A, Lane H part 2): BACKLOG 169 (download half), 193, 132, 202 (identity store write), 203, 205, 191, all against fakes.** One commit, gate **G1**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED, drafter B3004 23:07-23:15, 73a0af43 = main 087be3f3's tree; ranked by Server use)
`MF` = `src/Datasec.Suite.OneDrive/MyDriveFiles.cs`, `ODR` = `src/Datasec.Suite.OneDrive/README.md`, `FT` = `tests/Datasec.Suite.OneDrive.Tests/FileTests.cs`, `SB` = `src/Datasec.Suite.SharePoint/SharePointBrowser.cs`, `SPR` = `src/Datasec.Suite.SharePoint/README.md`, `IR` = `src/Datasec.Suite.Identity/README.md`, `ET` = `tests/Datasec.Suite.Identity.Tests/EnrolTests.cs`, `UPR` = `src/Datasec.Suite.AdminApi/UniversalPrint/README.md`, `DT` = `tests/Datasec.Suite.AdminApi.Tests/UniversalPrint/DeviceTokenMessagesTests.cs`; READ ONLY: `MB` = `src/Datasec.Suite.OneDrive/MyDriveBrowser.cs`, `CS` = `src/Datasec.Suite.Identity/CsaStore.cs`, `DM` = `src/Datasec.Suite.AdminApi/UniversalPrint/DeviceTokenMessages.cs`, `PC` = `src/Datasec.Suite.AdminApi/UniversalPrint/PrintRegistrationClient.cs`, `GC` = `src/Datasec.Suite.Graph/GraphClient.cs`, `PR` = `src/Datasec.Suite.Server/Panel/PanelRoutes.cs`.
- **169** The print download (`PR:525`) takes a sizeless item: `MF:180` and `MF:187` test only a given size; F12 row `over` is sizeless (`FT:364-366`). An upload's stored name is not compared (`MF:138-144`); `ODR` is silent.
- **193** (scan, `src/Datasec.Suite.Server/Panel/ScanRoutes.cs:245`) A member named twice is read by its last copy (`SB:294` via `Present`; as `UPR:82-83` measured); `SPR` is silent. `SB:132-133` says "absent or empty" while `SB:158` also skips white space.
- **132** (browse, `PR:223`) `ODR:3-5` ends "Nothing else."; next pages follow four forms (`MB:267-275`). `MB:249-263` bounds no link length; the repeat set is ordinal (`MB:96`, `MB:262-263`).
- **202** `CS:137-140` PATCHes the cards by the default rule: 429 or 503 ends `NotResent` (`GC:509-513`); E08 (`ET:152-165`) pins 400, 403 only; `IR` is silent.
- **203** `PC:48` takes 65536 certificate bytes; `DM:203` writes the certificate's base64, each `+` as `\u002B` (`UPR:88-89`); `DM:254` refuses an assertion over 262144 with `ArgumentException` (`DM:112`).
- **205** `DM:162-163` reads `"00005"` as 5 s; `DM:91-97` never verifies the signature; `DM:91` lets a signer's exception out; `DM:211-227` signs no time or random value; `UPR` names none.
- **191** `PC:82-84` takes any success status of the submit; the poll takes 200 and 202 only (`PC:101-109`).

## RULES (CLOSED; else a STOP question)
1. **169** After `MF:178`: `if (entry.Size is null) { throw new DriveFileException(DriveFileFailure.MalformedItem, status); }`; `MF:187` becomes `if (entry.Size != bytes.Length)`. `MF:151-152`, `MF:157`, `ODR:79-80` say an item with no size is refused before its download address is requested. One `ODR` "Limits of slice 2" bullet: the stored item's name is not compared with the name sent.
2. **193** `SB:132-133` reads "absent, empty or only white space". One `SPR` `## Limits` bullet: an answer naming a member twice is read by its last copy; no rule refuses it.
3. **132** `ODR:5` "Nothing else." becomes "Nothing else: a next page only by the four children forms below." One bullet after `ODR:46`: no next-link length bound of its own; the ordinal repeat check requests once more a link differing only by case, an escaped comma or dollar or an empty query (RELAYED, BACKLOG 132); a query changed every page meets the page bound.
4. **202** One `IR` `## Limits` bullet: the card write answered 429 or 503 is not sent again: `GraphFailed` around the layer's `NotResent`; whether the service acted is UNMEASURED.
5. **203, 205, 191** `UPR` `## Limits` bullets, one each: the two bounds composed (D12); `"00005"` is 5 s; the signature is not verified; a signer's exception leaves as itself; two builds over one completion and nonce sign the same text; any success status of the submit with a readable id is taken.

## CELLS AND PREDICTION
**F11** (`FT`) + row `nosize` (a file, an address, no size): MalformedItem, 1 request. **F12** row `over` gets size 5 (`FT:364-366`): still TooLarge, 200, 2 requests (`MF:217-218` runs before `MF:187`). **E13** (`ET`, 429, 503) E08's rig, the PATCH answered that status: `GraphFailed`, inner `GraphCallException` `NotResent`, that status, 5 requests. **D12** (`DT`, rows `plain` = 65535 bytes `(byte)(i * 7)`, `plus` = 65535 bytes of FB EF BE): `BuildAssertion` passes both, `TokenForm` takes `plain`, throws `ArgumentException` on `plus`; `DT:59` says D01 to D12.
At BASE **red = F11 `nosize` only** (print). Mutants (applied, run, undone, `git diff --quiet`): **mSizeOptionalDl** Rule 1 code undone: F11 `nosize` red only; **mAssertionBound** `DM:49` 262144 read 1048576: D12 `plus` red only; **mResendAll** `GC:511` condition read `false`, Identity tests: E13 both rows red, fail or time-out (other reds printed). Else STOP. Totals: OneDrive +1, Identity +2, AdminApi +2: **T+5**; RULES = S2's (no file added).

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3004a-x442`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy the four tools of S6); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3004a/x442-oxpd-graph-modules-h2` (push only it); launch name `Datasec/OXPd2-X442`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x442.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `MF`, `ODR`, `FT`, `SB`, `SPR`, `IR`, `ET`, `UPR`, `DT`. **Any other path (a fake, `DM`, `GC` included): STOP.**
**PARTITION** (breach = STOP): **X437** (in gate: `src/Datasec.Suite.Server/Oxpd1/**`, Server README, `src/Datasec.Suite.Identity.Entra/**`, their tests), **records seats** (CLARIFICATIONS.md, BACKLOG.md), **X440/X441** (lab, no repo writes); 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3004a` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x442` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not MF `6c5f7e361c`, ODR `a2967b9ef8`, FT `7b135e2897`, SB `16b56e8177`, SPR `03411c6763`, IR `5a59c2f341`, ET `f34b19c06d`, UPR `bac7f34f82`, DT `f68955d71d`.

## THE WORK
0. FIRST line of `<briefs>/2026-12-10_B3004A_X442_STATUS.md`: `PROGRESS B3004A-X442: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>` (`date`).
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x442.txt` (subject `OneDrive, SharePoint, Identity, Universal Print: a sizeless download is refused; review limits written down`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or unlanded branch on an owned path: STOP. Re-print WHY lines (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); Totals of the OneDrive, Identity, AdminApi tests; 0: STOP.
2. **Tests first.** Compile cells and each mutant once (error: STOP q); red as predicted, else STOP.
3. **Rules 1-5.** 0 warnings; Failed 0; Totals = Step 1's + 1, + 2, + 2; the mutants.
4. **Chain:** `git add` the 9 by name; OWNED PATHS by program (plant `MB`: fires; quarantine); lock files equal BASE; ONE whole run via `heavy.py`: `failed: 0`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X442_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+5> --rules <S2> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux <S2> --guard-windows <S2>`. **Main moved** (X437 may land first): rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 5, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-10_B3004A_X442_HANDOVER.md`, last line `HANDOVER B3004A-X442: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutants, 247, 204, NOT RUN; FOR RECORDS: the points of Rules 1-5 (169, 193, 132, 202, 203, 205, 191) met at `<sha40>`. **LAST LINE:** `READY B3004A-X442: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` range at BASE: `MF` 92-193, `ODR` 1-22, 36-50, 77-107, `FT` 195-238, 353-378, `SB` 128-160, 285-300, `SPR` 40-50, 98-146, `IR` 51-68, `ET` 150-166, `UPR` 60-100, `DT` 1-60, 176-190, `DM` 40-50, 85-116, 150-170, 195-230, 250-265, `PC` 40-50, 76-115, `MB` 94-111, 249-278, `GC` 505-520, `PR` 520-532. Classes 247, 204: RECORDED in a LOCAL whole run, never a STOP; hosted red: STOP. No Graph, printer, tenant, Azure or human message; quarantine, never delete; no seat id in the repo; no history.md entry.

## Questions with defaults
Q1 169 on the live print path (`PR:525-530`: a sizeless item then answers 503 TryLater, not a print): (a) refuse, as part 1's Q1 for upload; (b) drop Rule 1's code and F11 `nosize`; `ODR` then says a sizeless download item is taken. Q2 a rig that cannot answer a row: (a) STOP q; (b) drop it.

## Stamp
- (S1) STAMP: ____
- (S2) BASE (main sha40; hosted Total T; guard counts; rules count): ____
- (S3) PANES AND SLOT: ____
- (S4) Q-ANSWERS: ____
- (S5) MODEL-AND-LEVEL: ____
- (S6) TOOLS-SHA (`<src>` files): ____
- (S7) HARD-STOP (start, push-by, READY-by, stop): ____

READ-WHOLE-BY-TUESDAY: ____
