STARTABLE: YES, once lane PH has landed or is held (4 shared paths, below; Tuesday sets the order)

# DRAFTER REPORT B3037: kit B3037A, seat X459 (Datasec / OXPd_2, lane AC: tap state, 5-minute idle, request timing line)

Drafter B3037 for Tuesday s545. Read only toward OXPd_2. Started at `date` Fri 11 Dec 2026 10:22:00 AEDT; this file was written after `date` 10:37:03 AEDT.
Source: main `bb19c12c819a55b1ef045375f0ac84c43f59e1eb` (#298). I read its sha with `gh api -X GET repos/datasecau/OXPd_2/commits/main` at 10:22:16, then read the code from the `gh api -X GET` tarball at that sha. The local clone was not read. No dotnet run, no build, no test.

## BLUF
- Kit: `2026-12-11_B3037A_SEAT-X459_oxpd-app-card-busy-state-idle-5min-timing-logs.md`, 14091 B (13.8 KiB).
- Sidecar `.measured`: 15 claims, 15 measured. `stamp_check.py <kit>` gives rc 0. In stamp mode, with `STAMP_CHECK_REPO` set to my BASE extract, it also gives rc 0: the read list passes on rule (a), RANGES.
- Read list: 53095 B with CLAUDE.md (40929 B of awk ranges plus 12166 B). That is under 60 KB. With the kit it is 67186 B.
- **Overlap: PH YES, 4 paths. PA NO, 0 paths.**
- The change has three parts:
  1. `PanelSessions.IdleTimeout` goes from 3 to 5 minutes. The broker follows automatically through `PanelPhoneSignIn.cs:798` and `PanelSignIn.cs:391`.
  2. The script gets a click handler (ES5) that adds `is-tapped` to the tapped link and `is-busy` to the body. The stylesheet gets two press rules.
  3. A new middleware, `RequestTiming`, writes one Information line per request: method, route TEMPLATE, status and ms.
- **D1, the important correction to the commission's item (3).** "Request timing logs ON" must NOT mean turning `Microsoft.AspNetCore.Hosting.Diagnostics` back on.
  - `ServerHost.cs:67-78` and `SRM:865-880` hold it at None on purpose. Its lines carry a sign-in callback's code and state in the query, and the scan receiver's path `/jobs/scan/{scan}/{secret}`. Cells S16 and P17 were red without it.
  - HostHardening F05 pins it at None.
  - So the kit adds the host's own line instead. It logs `RoutePattern.RawText` (for example `/jobs/scan/{scan}/{secret}`, `/p/{link}`), never `Request.Path` or the query.
  - The existing secret-absence cells (P17, S16, PanelDevice, PhoneLink and others capture every line at Trace) then cover the new line too. Mutant mPath is predicted to turn P17 red.

## Owned paths (9: 7 M, 2 A)
`M`:
- `src/Datasec.Suite.Server/Panel/PanelSessions.cs`
- `src/Datasec.Suite.Server/ServerHost.cs`
- `src/Datasec.Suite.Server/README.md`
- `src/Datasec.Suite.Panel/PanelAssets.cs`
- `src/Datasec.Suite.Panel/PanelStyle.cs`
- `tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs`
- `tests/Datasec.Suite.Server.Tests/PanelScreenTimeoutCellTests.cs`

`A`:
- `src/Datasec.Suite.Server/RequestTiming.cs`
- `tests/Datasec.Suite.Server.Tests/RequestTimingCellTests.cs`

BASE blobs at bb19c12c (first 10 hex, from `gh api contents` `.sha`): PSS `117c15520f`, SHO `55dbedf9ba`, STC `987bf6cd0f`, SRM `b42d2a4ec5`, PA `42776b6529`, PS `52bfb2737f`, SFT `5cc9b1c15f`. RTM and RTC return 404, so they are absent. The kit leaves the blob values to S2, because PH's landing moves four of them.

## Overlap with PH and PA (path list compare, by program)
The compare was a python `fnmatch` of this lane's 9 paths against each list. The output is copied as printed:
```
PH kit B3035A OWNED (14): overlap 4
    src/Datasec.Suite.Server/README.md
    src/Datasec.Suite.Panel/PanelAssets.cs
    src/Datasec.Suite.Panel/PanelStyle.cs
    tests/Datasec.Suite.Panel.Tests/ShellFrameTests.cs
PH sweep B3034 lane: overlap 4   (same four)
PA kit B3035B OWNED (6): overlap 0
PA sweep B3034 lane: overlap 0
S sweep B3034 (not first wave): overlap 3
    src/Datasec.Suite.Server/Panel/PanelSessions.cs
    tests/Datasec.Suite.Server.Tests/PanelScreenTimeoutCellTests.cs
    tests/Datasec.Suite.Server.Tests/RequestTimingCellTests.cs
```
- Control for the PA zero: a planted `src/Datasec.Suite.Panel/Apps/OneDrive/BrowsePage.cs` matches PA's `Apps/*` glob (True). PA's blob for SFT is not one of its own paths.
- The PH blobs in its REFUSE line (PA `42776b6529`, PS `52bfb2737f`, SRM `b42d2a4ec5`, SFT `5cc9b1c15f`) equal mine, so this is the same file state.
- **This is a real collision, not just a shared file.** Both lanes edit `PanelAssets.Script` (PH for the 466 Cancel greying, this lane for the click handler). Both edit the same F09 pins (`SFT:17` sha256, `:197` bytes, `:198` line feeds). Whichever lands second must recompute F09 and re-apply its Rules by text.
- **Which lane waits (Tuesday decides):**
  - Default: **X459 waits for PH.** PH was drafted first, carries the product owner's 466 ruling and is HEAVY too, and the one heavy slot means they cannot build at the same time anyway.
  - Alternative: X459 goes first if the Sunday printer test needs the tap feedback more than the Cancel greying. PH must then rebase and recompute F09.
  - The kit is written for either order. Its REFUSE checks the 7 blobs against S2, and Step 6's rebase clause handles a conflict with PH on a shared path.
- Lane S (not drafted) will claim `src/Datasec.Suite.Server/Panel/**` and Server.Tests: draft it after this lane lands.

## Facts re-measured with instruments
- **Idle:**
  - `PSS:30` is `FromMinutes(3)`. The slide is at `PSS:99`, the drop at `PSS:133` (awk at BASE).
  - Census of `tests/` for `IdleTimeout`, `FromMinutes(3)`, `FromSeconds(180)`, `three minutes`, `3 min` and a bare 180 (python over src+tests+build+deploy; control: 31 `IdleTimeout` lines).
    - Only `PanelScreenTimeoutCellTests.cs` pins 3 minutes: T01-T04 at lines 21, 27, 43, 66, 76, 81, 87, 93, 101.
    - `PanelTidyCellTests.cs:30,144` and `PanelEndCellTests.cs:94` use `IdleTimeout + 1 s`, so they follow the constant.
    - `Sessions.Tests/RecordCellTests.cs:89` belongs to the broker library.
  - Server.Tests clock advances of 160-329 s (regex): `ScanResultRoutesCellTests.cs:294` advances in 170 s steps while the session stays in use, so it stays green at 300. `PanelPhoneSignInCellTests.cs:543,800` and `PhoneLinkCellTests.cs:251,257` are phone-link lives, not panel sessions.
  - SRM holds 8 lines of `three minutes|three-minute` (282, 364, 377, 892, 893, 894, 895, 896). After Rule 5 it holds 0. Control: `330 seconds` occurs 3 times and stays.
  - Agent-opened sessions rest on 330 s (`AgentHandlers.cs:86`), still above 300.
- **Tap:**
  - `:active` occurs in tests/ on 0 lines (control: PanelStyle 2 lines, 318 and 391).
  - `.is-pressed` is a design-system class (`PS:103`: navy fill, white text). If it were reused on a card, the dark card text would vanish on navy, hence the new names.
  - New script: 1193 B, 33 LF, sha256 `f77fa50e08287b513b54f521e10660766eab5fa2b5ac34f38dcea4753b5f415a`. BASE is 802 B, 22 LF, `3ae92cd6...`, equal to the `SFT:17` pin. I computed these with python over PA's C# literals plus S1-S11.
  - ES5: S1-S11 hold no `let`, `const`, `=>`, `class` as a word, backtick, `...`, async or await, and none of `window.open`, `eval(`, `document.write`, `innerHTML`. These are PageScan.Es5's rules; I read the rules and did not run them. `className` does not match `\bclass\b`.
  - Contrast (PB02's formula, in python): `#0075AD` on `#F1F5F9` is 4.62 (C1 border and outline; at least 3 is needed). `#0075AD` on `#E5F3FA` is 4.47, below 4.5 for the card's blue tag text, so the press keeps the white fill. `#E5F3FA` is one of the nine colours.
  - C1 and C2 selectors name no design-system-only class (`lts`, `rl-b`, `lt-i`, `rl-i` are all absent from DesignSystem, by python). They match no FitSelector exactly (PB12), so GeometryFindings and FitFindings should pass. That is PREDICTED, not run.
- **Timing:**
  - Routes are mapped as constant strings or templates (`SHO:197-254`). `ScanRoutes.Path` is `/jobs/scan/{scan}/{secret}`, and `PhoneLinkRoutes.Path` is `PhoneLinkPage.PathPrefix + "{link}"`, which is `/p/{link}`.
  - The rig (`PanelFakes.cs:476-486`) registers its `SignInClock` as `TimeProvider`, so the cells read `0 ms`; the regex allows `[0-9]+`.
  - `HostRig` logs at Trace (`--Logging:LogLevel:Default=Trace`, `HostRig.cs:112`), and `LogCapture` formats lines as `category level message exception` (`HostRig.cs:488`).
  - Log shape precedent: `ActionRoute.cs:28-30`, `:104-117`.
- `BACKLOG.md` (/usr/bin/grep -i; control: the 498, 499 and 500 headings found):
  - 383 "Panel screen time-outs" (C-323). The commit says "in part".
  - 462: `AgentHandlers` 330 s against the M577's 180 s.
  - 443 and 475: the walk-away and shared-printer vector in the idle window.
  - C-326 (2026-12-06) set 3 minutes. The product owner's words of 2026-12-11 ("at least 3min") make 5 compliant.
  - `request timing` 0, `Hosting.Diagnostics` 0, `:active` 0; `idle` 22 lines, `inactivity` 9.

## D-decisions (the drafter's, in the kit)
- D1: the host's own timing line instead of the framework category (above).
- D2: class names `is-tapped` and `is-busy` instead of `is-pressed`, which is design-system navy.
- D3: the press is a blue border and outline, with the white fill kept (contrast).
- D4: the timing middleware is the first in the pipeline, so a 500 from the exception handler is timed. Its route then reads `(none)`, because the handler clears the endpoint. That is general knowledge, UNMEASURED.
- D5: T05 (sign-out ends the session now) is a new pin, green at BASE. It is red-proved by mNoDrop, because P18 alone stays green under mNoDrop (its 403 comes from the broker refusal).
- D6: no Panel README edit. Its forms line is still true, and that file is PH's.

## Inputs by step (each produced earlier or present at BASE)
- Step 0 needs the stamped kit. Step 1 needs S2's main, the S6 tools and the owned list. Step 2 needs the frozen texts in the kit. Step 3 needs Step 2's build. Step 4 needs Step 3's green tree. Step 6 needs Step 4's commit.
- RTM is created in Step 3, before the cells compile: the red-first build has RTM present and H2 absent.

## Q-questions for Tuesday (each with a default)
- Q1, the order with PH. Default: (a) X459 after PH lands. (b) X459 first, and PH rebases.
- Q2, the walk-away exposure (443, 475) grows from 3 to 5 minutes. The printer's own Inactivity Timeout is 180 s (RELAYED, CLARIFICATIONS:4394). Default: (a) go, record it for the records lane, and ask the product owner to raise the device timeout to 5 minutes or more on Sunday. (b) Hold at 3 and add only the tap state and the timing line.
- Q3, the log level. Information is on by default (no Logging setting is shipped; the lab is a Linux container, `deploy/azure/README.md:19-23`), and nothing turns it off. Default: (a) keep it. (b) Gate it behind a setting.
- Q4, the size. The kit is 14091 B, above 14,000 B but within 14 KiB. Default: (a) accept.

## UNMEASURED
- Nothing was compiled or run: RTM, the cells, the mutants and PB01/PB02/PB11/PB12/R02/R03 against C1 and C2. Every red and total in the kit is PREDICTED.
- Whether WebKit 534 honours `:active`, `document.onclick` with `e.target`/`srcElement`, and `outline-offset`.
- Whether the lab container's console shows the Information line.
- The cause of the 20-30 s wait (B3036); this kit only makes it measurable.
- Whether the M577's own timeout resets on a touch inside the OXPd page.

## Outside the fences
- I wrote only the kit, its `.measured` and this report. The `.measured` was first written by `stamp_check --init` against an earlier, longer draft, then overwritten with the final sidecar. Both are my own output files.
- Scratch: the `gh` tarball extract of bb19c12c, under my session scratchpad (key/pem/certificates excluded at extract).
- `gh` was used only with `-X GET`, under the project's `GH_CONFIG_DIR`.
- No git verb was run in the project repository except `remote get-url`. No cd, no dotnet, no lock, no message, no HPSM-POC.

DRAFTER B3037: DONE
