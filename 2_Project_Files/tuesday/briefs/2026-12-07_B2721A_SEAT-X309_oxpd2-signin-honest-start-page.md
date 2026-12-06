From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is seat X309 (commission B2721, kit B2721A = lane SIGN2).** On 2026-12-06 the product owner pressed "Sign in with Microsoft" on the panel's entry page and got "Something went wrong": the button leads to a stub that always answers 503. **You replace that dead end:** the panel entry's GET and the two hub sign-in paths draw ONE honest page that says how to start a sign-in and has no button; the printer's own sign-in route, when the server refuses one of its settings, draws a second honest page that says sign-in is not set up. One commit: TEN landed files modified, none added. The seven product files are FROZEN by the drafter (`texts_x309.py`, 18 edits; the drafter did not compile them); the cells in three test files are YOURS, written to THE CELLS. Every file, folder and branch of yours carries `X309`, `x309` or `b2721a-x309`; any other `.tools/b*` folder, branch, STATUS or `owner.txt` is NOT yours: never write it, never break its lock. **No history.md entry, even at wrap: STATUS only.**

**Seats share ONE inbox and ONE process table.** Beside you may run seats X310 (Universal Print), X311 (release checks and one SharePoint README), X312 (a register), a records seat (`Datasec/OXPd2-R*`) and any pane Stamp S3 names; none is yours and none shares a file with you (THE PARTITION). You work in YOUR clone only. **You never start azbridge, never touch the M577 or its address, never run `az`, never open a browser; nothing deploys, prints or sends mail; no tenant is called: every cell runs against the landed fakes.** No Jira call. No records file. Nothing of the product owner's printer test (kits B2717A and B2717B, its step sheet, the VM): the VM runs the image of main `89f9a3b54745` and a landing does not redeploy it.

Marks: **MEASURED** = printed by the drafter (sidecar `.measured`); **DERIVED** = reading or arithmetic; **RELAYED** = read in another record; **UNMEASURED**; **PREDICTED** = expected, never run; **NEVER RUN** = a STOP-severity check nobody ran on a real output (a failure traced to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend).

Drafted 2026-12-07 by a read-only drafter (Opus) for Tuesday s455. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721a`. **The drafter RAN:** `gh api -X GET` (main, check-runs, pulls, refs, main's push run and its job logs, main's tarball into `<d>/src`); greps; `texts_x309.py` `proto` and its refusal; `mutants_c3.py` `--list`, and `apply` and `undo` of all ten rows on a scratch copy; `checks_x309.py` on a scratch copy; `words.py`; `gitleaks dir`; a merge simulation. **NOT run:** a clone, build, compile, test, lock, commit in a project, push, device, tenant or Azure call.

**BASE is main `89f9a3b54745131e1c96c8a56640d91e522d284e`** (MEASURED by GET at 05:42:22; open pull requests 0; seven check-runs success), or the later `main` Stamp S2 names. You cut ONE branch `b2721a/x309-signin-start-page` from BASE, add ONE commit and push only that branch. Tuesday opens and lands the pull request (`<project>/CLAUDE.md:82`: "Tuesday lands a pull request by SQUASH, pinned to the reviewed head").

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`); `<project>/2_Project_Files` (`<repo>`) is READ ONLY. Lane folder `<lane>` = `<project>/.tools/b2721a-x309`; `<clone>` = `<lane>/clone`. Tools `<src>` = `<d>/seat-tools` (READ and COPY only). `SV` = `src/Datasec.Suite.Server`, `HUB` = `src/Datasec.Suite.Panel/Hub`, `ST` = `tests/Datasec.Suite.Server.Tests`, `HT` = `tests/Datasec.Suite.Panel.Hub.Tests`, `<briefs>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. **You never type `cd`; every path is ABSOLUTE and single-quoted;** `heavy.py`'s 4th argument is always `'<clone>'`. Port block: none.

model: **claude-opus-5-5** (`models_latest.json` line 17; `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus"; routing row C2). Gate: **ONE G1** (a sign-in surface a client tester meets). **NO GO 0 of 2 on this lane's class: round 1 of 2.**

## THE AUTHORITY
- **The product owner's words** (the project's CLARIFICATIONS, verbatim): C-321, at the printer: "when I click sign in with microsoft, I get something went wrong". C-322: "down the line, this screen wont be required as its the default path". C-325: "when you open the app, it automatically triggers sign in." His answer in C-327 keeps BOTH ways, the app's own sign-in and the printer's own.
- **What is Tuesday's, not his:** every D-line, the page's words and every Question's default. The design note of 2026-12-06 (section 3.5) plans this lane: a GET "carries no printer id, so it cannot be bound to a printer; it answers an honest page (how to start: the printer's Sign In, or the app button), never the General error".
- **Owed items:** 382 (its stub part) and 384 (its interim part). **313's server half is NOT in this lane: it is already on main** (pull request 190; PRIOR WORK). You add NO log line.

## WHAT MAIN DOES TODAY, AND WHY THESE WORDS (MEASURED at BASE by `grep -n`)
| Who | What main does | The page must say |
|---|---|---|
| A person whose app button posts the printer's serial and its panel key | `EntryAsync` (`SV/Panel/PanelRoutes.cs:69`, the key check `:95`) starts Microsoft sign-in at once; this page is never drawn | "If the button is set up for sign-in, Microsoft sign-in opens by itself." |
| A person whose app button holds no post string | The browser sends a GET (`SV/ServerHost.cs:200`) and lands HERE; pressing the button again lands here again | "If the app button opens this page": the button is not set up; ask the administrator |
| A person who signs in by the printer's own sign-in first, where it uses our agent | The button then posts a token the server knows and the apps open | "you can sign in there first, then press the app button" |
| A plain browser on a computer or a phone | No panel key and no printer header, so no route starts a sign-in (`EntryAsync`; `SV/Oxpd1/SignInRoutes.cs:111` refuses a start without the printer's header) | "You can sign in to these apps only at a printer" |
| A person in the printer's own sign-in, on a server that refuses a sign-in setting | `SignInRoutes.cs:139`-`:140` logs the key's name and draws the SAME prompt page, whose button starts nothing | NOT "press the app button" (that fails too: `SV/Oxpd1/PanelSignIn.cs:243` answers TryLater): sign-in is not set up; ask the administrator |
How the M577 opens these addresses is UNMEASURED.

## THE DECISIONS (Tuesday's; the product text is frozen in `texts_x309.py`; read it whole as `x309_texts.diff`)
- **D1:** `SignInPromptPage` gains two public renderers, `RenderStart(PanelProfile)` and `RenderNotSetUp(PanelProfile)`: fixed text in the hub frame, no method, no link, no form, an empty footer. They are forms of the landed page, so no type, file or project reference is added and the Panel README's sentence (the host serves "the sign-in hub's prompt") stays true. Twelve texts go into `HUB/HubStrings.cs`; **`PanelStrings.cs` is not touched.** The landed `Render` and its button do not change; the host no longer draws it.
- **D2:** `PanelRoutes.SignInPrompt` is replaced by `SignInStart` and `SignInNotSetUp` (each at Standard). `EntryPageAsync` AND `MicrosoftPageAsync` answer `200` with `SignInStart`. `ServerHost.cs` does not change (`:200`-`:202`).
- **D3:** the refused-setting catch of `SignInRoutes.StartAsync` draws `SignInNotSetUp`. Its status (`200`), its one Warning line and everything else of the route are unchanged.
- **D4:** the summaries and the two READMEs (`HUB/README.md`, `SV/README.md`) say what the code now does.
- **NOT built (each a STOP, not a widening):** a redirect to Microsoft from any GET; a change to what an app page answers with no session (`403` SignInAgain stays); skipping the entry page (384's "down the line").

## THE FILES (MEASURED; AFTER = the output of `texts_x309.py proto`)
| Path | BASE sha256 | AFTER sha256 | Lines |
|---|---|---|---|
| `HUB/SignInPromptPage.cs` | `358ea4aaf07cab7c0bf1d00cbe093562adab4691b4de175087e0a79e2250a042` | `0e0b1f554dec56994ea13732a610fa0fb4eebbd01246d6ffc6b5c6256aa57570` | 56 -> 88 |
| `HUB/HubStrings.cs` | `e71936701b1f412d8b0877df4b07f32bc661565404d39e3a7b5b50474d5707fd` | `3bfec1168c4a5ad1fee39d4d17630af701da88d0e818216b844a6b88c3f41f1b` | 135 -> 183 |
| `HUB/HubPaths.cs` | `bec8a88e4c0d83d2a8fd0ecadaa8a8a160492bfc4483615cd0d4d22e642c35c9` | `5860edf53308fd11e0714309ee42984740a82706f0d68200f0f55b74cfd481d0` | 25 -> 25 |
| `HUB/README.md` | `dadc2aeb6c6fe6024e41870bb70649465729abd22aeb5f02618b9dd288d197df` | `ebe12b812a9e74eece66edc9c091558131e3d2217630b3e42a2d930e6b94e423` | 58 -> 61 |
| `SV/Panel/PanelRoutes.cs` | `266d97107aeafd8b3dc0096cebc6bb70202119d9e9ca97da8075f822fefb643b` | `aa34a708fd729398705b73da3fa47154ba7b621b52356007bd1501fb8dc1e27c` | 866 -> 868 |
| `SV/Oxpd1/SignInRoutes.cs` | `ea19c129eb2273742fd2e2da84981826acabd5c44d93df851f863ba7c7251d45` | `983fb3cead63cb5083f7d4966f2ed23ad83ee120366ef393493899e024365dbe` | 450 -> 450 |
| `SV/README.md` | `fee0014c264340591d447063d4c70d24eb69ff6aed7a33cb1e41b95cd6de646b` | `0a481bdf9357d866da44bb5e910260d06bb61fdfd491374128391d3253c323ae` | 786 -> 789 |
| `HT/HubPageTests.cs`, `ST/PanelEntryPageCellTests.cs`, `ST/SignInCellTests.cs` | at BASE | yours (THE CELLS) | |
A BASE hash that differs at your BASE is `STOPPED: NEEDS TUESDAY base moved under <path>`. An AFTER hash that differs after `apply` is a STOP.
**THE OWNED PATHS, as a property:** `git diff --name-status --no-renames <BASE>` lists exactly these ten paths, each `M`. Any other path or any `A`, `D` or `R` row breaks it; any other shape: prove it meets the property or STOP. **STOP list (at least these):** `SV/ServerHost.cs`, `SV/Panel/PanelSessions.cs`, `SV/Panel/PanelDevices.cs`, `SV/Panel/PanelAutoRelease.cs`, `SV/Oxpd1/PanelSignIn.cs`, `src/Datasec.Suite.Panel/PanelStrings.cs`, every app route file, `EntryAsync` and `LiveSessionAsync` of `PanelRoutes.cs`, any csproj, lock file, slnx, props, `build/**`, `.github/**`, `deploy/**`.

## THE CELLS (labels and properties frozen; the C# is yours; every value synthetic)
**Every page compare is against the PANEL's own renderer** (`SignInPromptPage.RenderStart(PanelProfile.Standard)`, `SignInPromptPage.RenderNotSetUp(PanelProfile.Standard)`), never against `PanelRoutes.SignInStart()` or `SignInNotSetUp()`: a compare with the host's own member would pass whatever the host draws.
1. **`ST/SignInCellTests.cs`:** only the three compares of `PanelRoutes.SignInPrompt().Html` (`:431` S13, `:876` S26, `:959` S27) change, each to the `RenderNotSetUp` compare. No label or other line changes.
2. **`ST/PanelEntryPageCellTests.cs`:** the class summary says what the cells now pin. Every server cell carries `Timeout = HostRig.CellTimeoutMilliseconds`.

| Cell | Rows | Property |
|---|---|---|
| E01 (changed, renamed after its label) | its 2 rows | `200`, the page headers and body by `AssertPageAnswerAsync` against `RenderStart`; `<title>How to sign in</title>` once; `/panel/hub/microsoft` 0 times; `Sign in with Microsoft` 0 times |
| E03 (changed, renamed after its label) | Fact | GET `/panel/hub/microsoft`: the same page with `200`; `<title>Something went wrong</title>` 0 times |
| E06 (new, the browser's walk) | Theory: `/panel/entry`, `/panel/hub/sign-in`, `/panel/hub/microsoft` | GET with no OXPd header and no cookie: `200`, equal to `RenderStart`; the cell's link reading (the `href` of every `<a ` tag) finds 0 links, and `<form` 0. **Control in the same cell:** the same reading over the landed `SignInPromptPage.Render(new SignInPromptView(false, false, true), PanelProfile.Standard)` finds exactly ONE link, `/panel/hub/microsoft` (the one pressed at the printer); that link, followed the same way, answers `200` equal to `RenderStart` |
| E07 (new, nothing of the caller) | the same 3 paths | GET with the query `token`, `device` and `panelkey`, an `OXPd.AuthenticationContextId` header, an `OXPd.UIContextId` header and a `__Host-dspanel` cookie, each a different value starting `SYNTHETIC` (the context id of the nonce rule: letters and digits, 32 or more): the answer is byte-equal to `RenderStart`, by `AssertPageAnswerAsync` (no cookie set, no panel session); the host's `PanelSignInFlow` and `Oxpd1SignInFlow` each count 0; no line of `rig.Logs.Lines` that starts `Datasec.` holds any of the planted values. Control: `rig.Logs.Lines` is not empty |

3. **`HT/HubPageTests.cs`:** `Pages(profile)` gains `RenderStart(profile)` and `RenderNotSetUp(profile)` at its end (14 pages become 16, its summary too), so H01, H07, H15 and H17 cover them; H07's `42` scanned becomes `48`; H16's `30` keys becomes `42` (its summary too); H17's eight types stay eight. New cells, each `cnt` compared whole by `Inner(html, "cnt")` with the texts written out in the cell (never read from `HubStrings`), the title once in `<title>` and once in `<h1 class="ttl">`, both footer places empty, 0 `<a ` tags:

| Cell | Rows | Property |
|---|---|---|
| H19 | Theory: Standard, Large | `RenderStart`, title `How to sign in`: three cards in order (Sign-in does not start on this page, two lines; If the app button opens this page; Not at a printer?) |
| H20 | Fact, Compact | `RenderStart`: ONE card, its heading and its two Compact lines |
| H21 | Theory: Compact, Standard, Large | `RenderNotSetUp`, title `Sign in to this printer`: ONE card, heading and one line |
| H22 | Fact | `(PanelProfile)9` is refused by both renderers (`ArgumentOutOfRangeException`) |

The markup of a card is `<div class="card"><p class="sect">HEADING</p><p class="tx">LINE</p>...</div>`, the cards inside `<div class="pad">...</div>` and a line feed (T02). **13 new test cases (DERIVED): server 6 (E06 3, E07 3), hub 7 (2 + 1 + 3 + 1).** Labels E06, E07, H19 to H22 are free in their two classes (MEASURED).

## THE MUTANTS (rows FROZEN whole in `<src>/mutants_x309.json`; never write or edit a row)
Ten rows, two suites (MEASURED: `LIST: 10 mutants, 2 suites, 56 cells`; each OLD counts 1 in the AFTER files; all ten applied and undone equal on a scratch copy). A row MATCHES when its expected cells are red and no red lies outside its suite's cells (`PanelEntryPageCellTests` E01 to E07 and `SignInCellTests` S01 to S27; `HubPageTests` H01 to H22).
| Row | The edit | Red at least (PREDICTED) |
|---|---|---|
| `mMicrosoftGeneral` | the hub's Microsoft path answers 503 General again | E03 E06 E07 |
| `mEntryNotSetUp` | the entry's GET draws the not-set-up page | E01 E07 |
| `mStartOldPrompt` | the how-to-start page is the old prompt with its button | E01 E03 E06 |
| `mReadsQuery` | the entry's GET reads the query's `device` | E07 |
| `mRefusedSaysStart` | the refused setting draws how to start | S13 S26 S27 |
| `mNotSetUpOldPrompt` | the refused setting draws the old prompt | S13 S26 S27 |
| `mStartLink` | the how-to-start page gains the Microsoft button | H19 H20 |
| `mNoAgainCard` | the card "If the app button opens this page" is gone | H19 |
| `mCompactFull` | Compact draws the three cards | H20 |
| `mNotSetUpTitle` | the not-set-up page takes the other title | H21 |
A row that does not compile, or a DIFFER, is `STOPPED: NEEDS TUESDAY <name> <its MUTANT line>`; never re-run a row on your own.

## THE REQUIRED SECTION
- **R1 (nothing of the caller, no log):** no added code line of `src` reads the request (query, header, cookie) or calls a log (`checks_x309.py` (4)). The landed Warning line of the refused setting is unchanged and names a setting's KEY or `another setting`, never a value (S13, S26, S27).
- **R2 (public surface):** the added lines of `src/**/*.cs` that start `public` or `protected` are EXACTLY the two of D1 (the host is not a friend of the Panel assembly). Any third is a STOP.
- **R3 (the STOP members):** `git diff -U0 <BASE> -- SV/Panel/PanelRoutes.cs` shows hunks only at BASE line 26 and lines 803 to 820 (MEASURED on the drafter's output); print its `@@` lines.
- **R4 (no regression):** every other landed cell of the solution stays green.
**OUTSIDE THE FRAME (name each in STATUS; no cell):** (i) a printer whose own Microsoft sign-in is not our agent: its token is refused with SignInAgain, and the page's sentence about the printer's sign-in does not help that person; (ii) a button that posts the printer's serial but no key, or a wrong one: it never reaches this page (`400` SignInAgain); (iii) the sign-in on open on a server that refuses a setting: `503` TryLater, in `PanelSignIn.cs`, not changed; (iv) how the page looks and fits on the M577 (DERIVED from the stylesheet only: about 290 of the 380 px of the Standard content area).

## THE CONTROLS
- **Compile FIRST (the drafter compiled nothing):** after the texts and your cells, build the solution once; then for EACH row: `mutants_c3.py '<lane>/gate/mutants_x309.json' '<clone>' '<lane>/keep-compile' apply <name>`, ONE heavy job building that suite's test project (`-c Release --no-restore -p:NuGetAudit=false`), then `undo <name>` (`equal True`, also after a failed build). **A compile or analyzer error in a FROZEN text or a row's NEW is `STOPPED: NEEDS TUESDAY <the compiler's line>`, never your fix;** one in your cells is yours. Print `COMPILE PASS: 11 of 11 built, 10 of 10 undone equal`.
- **Selectors: NONE.** Print every run's `Total:` and `Failed:` lines; a total of 0, or none, is a STOP.
- **Reds of other cells, by signature, RECORDED in a LOCAL whole run, never a STOP:** **(247)** a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; **(204)** a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch; and the Lab-under-load, W11 and keychain classes of kit B2686A line 130 (R3). **EVERY red of `PanelEntryPageCellTests`, `SignInCellTests`, `SignInOnOpenCellTests` or `HubPageTests` outside the mutant runs is a STOP, and EVERY red of the hosted run.**

## THE TOOLS (`<src>`; sha256 MEASURED; a difference is a STOP)
```
73a4f8fb598d119cd27726f9ebad77f21d375ec08891d1dcb6278846f92f3455  checks_x309.py
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
55c370127864a0a7a3afb83efdab65e789e6612c67d9feea19dfadc28fe604b5  commit-message-x309.txt
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
55f3095c31eee8d1dcc72d5f350d8f6e95d8b67f2ed9b41e4b4c0007247d90c9  mainmoved_x309.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
6e3600bc3c3b2422c4ebd4d0d1dc081a0f66937b0909c72cef22d386a69d2326  mutants_x309.json
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
9f8405f52076df1f582cef2c716c54dadb8ad149e6ba2c34e45e0841afd781e1  texts_x309.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
50cfaa50cdaaf8f2d65511e7b22a60e05ccfaa99ed41d907bc18acc7691c9fb0  x309_texts.diff
```
`checks_x309.py` ran on the drafter's scratch copy (the texts applied, one comment line in each test file, all staged): `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; with a public line planted in `ServerHost.cs`, checks (1), (3) and (4) FAIL (MEASURED). On YOUR tree it is NEVER RUN. `clone.py`, `heavy.py`, `hosted3.py` and the `run` verb of `mutants_c3.py` were not run by the drafter; they ran in seat X305's lane (RELAYED).

## THE READ LIST (bytes MEASURED, `<d>/readlist.txt`)
| # | What | Bytes |
|---|---|---|
| R1 | this kit, whole | about 38 KB |
| R2 | `<project>/CLAUDE.md`, whole | 12166 |
| R3 | `<briefs>/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md` 244-246 (HEAVY); `<briefs>/2026-12-06_B2686A_SEAT-X291_oxpd2-up-pick-and-release-host.md` 130 and 211; `<briefs>/2026-12-06_B2695A_SEAT-X296_oxpd2-up-pick-and-release-host-resume.md` 91 (the chain's command forms) | 7363 |
| R4 | `<src>`: `texts_x309.py` 1-10, `mutants_c3.py` 1-36, `checks_x309.py` 1-11, `mutants_x309.json` whole | 9830 |
| R5 | `<src>/x309_texts.diff`, whole (the product change) | 23339 |
| R6 | `<clone>` at BASE: `HUB/SignInPromptPage.cs` and `HUB/HubFrame.cs` whole; `SV/Panel/PanelRoutes.cs` 62-131, 795-866 | 13494 |
| R7 | `<clone>` at BASE, whole: `HT/HubPageTests.cs`, `ST/PanelEntryPageCellTests.cs` | 32519 |
| R8 | `<clone>` at BASE: `ST/SignInCellTests.cs` 417-452, 858-965; `ST/PanelFakes.cs` 384-450, 517-570; `ST/HostRig.cs` 445-495; `ST/SignInOnOpenCellTests.cs` 1-60 | 20290 |
**R2 to R8: 119001 B; with this kit about 157 KB.** Logs by `grep` and `tail` only. NOT on your list: any other kit or STATUS; `Source_Documents/`.

## REFUSE AT ONCE (Step 0, BEFORE `<lane>` is created; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_'` over your Step-0 copy prints anything but 0 (a correctly stamped copy prints 0 and passes); or its last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- S7 is not the sha256 of `<src>/heavy.py`, or any file of THE TOOLS differs.
- The pane census (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, names never titles) shows a pane whose name holds `OXPd2` that is neither yours nor allowed by S3, or more than ONE `Datasec/OXPd2-X309`. Control: it lists yours once.
- `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2721a --jq length` is not `0` (control: the same over `heads/b27` is not `0`; a `b2721b` or `b2721c` branch is a sibling's, never a hit).
- `<lane>` exists and no HANDOVER file of yours names it.
- `gh` (under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`) is not logged in, or the repository's `.private` or `.permissions.push` is not `true`; `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`; `gitleaks version` is not `8.30.1`; `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB free; `<project>/.tools/heavy-slots` holds anything but `2` and a line feed.
- **Load, a held slot or a moved `main` is NOT a refuse.**

## THE WORK
0. **Step 0.** FIRST line of `<project>/1_Project_Definition/Briefs/2026-12-07_B2721A_X309_STATUS.md` is `PROGRESS B2721A-X309: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Copy this kit into `Briefs/` as `2026-12-07_B2721A_X309_oxpd2-signin-honest-start-page.md` (`cp -n`, `cmp`, sha256). Print `date`, `LC_ALL=C uptime`, `df -g`. STATUS is built whole by a helper of yours (`<lane>/scratch/status_x309.py`, once `<lane>` exists), encoded, written to a temp file beside the target, then `os.replace`d; its LAST line after each step is a `WORKING:` line with the clock printed by `date` in the same command and the statusline's context figure.
1. **Setup.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; THE TOOLS' sha256 (12 of 12); `words.py --control`; `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `git -C '<clone>' switch -c b2721a/x309-signin-start-page <S2>`; `rev-parse HEAD` = S2; `status --porcelain` 0 lines; the seven BASE hashes (7 of 7). **PRIOR WORK, each with its control:** (a) the `b2721a` refs of REFUSE; (b) `git -C '<clone>' --no-optional-locks grep -c -F 'RenderStart' HEAD -- src` prints nothing, rc 1 (control `SignInPromptPage` prints rows); (c) 313's server half IS on main: `LogRefusedSetting` 2 lines of `SV/Oxpd1/SignInRoutes.cs`, `Task S27_` 1 line of `ST/SignInCellTests.cs` (MEASURED: `:139`, `:173`; `:903`); (d) `Briefs/` held no `x309` or `b2721a` name before your STATUS. If (b) finds the work done: `STOPPED: NEEDS TUESDAY already on main: <what>`. **BASE's local runs (HEAVY):** the locked restore, the build (`0 Warning(s)`, `0 Error(s)`), the Server.Tests and the Hub.Tests executables whole; record each `Total:`. Write `<lane>/scratch/predictions.txt` before any change.
2. **Read** R5 to R8. A source that differs from this kit is `STOPPED: NEEDS TUESDAY source differs: <what>`.
3. **APPLY THE TEXTS:** `python3 -I -B '<lane>/gate/texts_x309.py' apply '<clone>'`, last line `GROUP texts: 18 edits in 7 files, 0 new files`; the seven AFTER hashes (7 of 7). A second run refuses with rc 1 at `EDIT T01` (`OLD-count 0`) and writes nothing.
4. **WRITE THE CELLS, then COMPILE FIRST** (THE CONTROLS). Print R3's `@@` lines.
5. **GREEN** (HEAVY): the Server.Tests executable `'<clone>/ST/bin/Release/net10.0/Datasec.Suite.Server.Tests' -noColor` (`TIMEOUT=1200`), BASE's total + 6; the Hub.Tests executable (same form), BASE's + 7; the whole solution `dotnet test -c Release --no-build` (`TIMEOUT=1800`, one background call, `{ date; LC_ALL=C uptime; }` into `<lane>/logs/s5-solution.load`), `failed: 0`.
6. **THE MUTANTS:** `mkdir '<lane>/keep'`; ONE background call `python3 -I '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x309.json' '<clone>' '<lane>/keep' run '<lane>' 'B2721A seat X309'`, last line `MUTANTS: 10 of 10 MATCH, 10 of 10 undone equal` (PREDICTED). Copy the ten `MUTANT` lines into STATUS, each with one expected cell's failing assertion from `<lane>/logs/mt-<name>.log` (a status, a body compare or a count, never a time-out). Then the solution build, both executables once more (`Failed: 0`) and the seven AFTER hashes again.
7. **THE CHAIN** (R3's command forms, with your lane, label and owner word): `git add` of exactly the ten paths by name; the locked restore (`CI=true`, `--locked-mode`, `-p:NuGetAudit=false`), every lock file equal to its blob at BASE; the build; the whole solution; the four `dotnet publish` lines of `ci.yml` into `<lane>/out/<leg>` and `release_guard.py` on each as `ci.yml` calls it (PREDICTED 48, 46 oxpd1, 49, 47 oxpd1 files: no file is added); `unittest discover -s build/tests` (`Ran 162 tests`, `OK`); `repo_rules.py .` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'` (PREDICTED `RULES: clean (1135 files)`).
8. **CHECKS:** `python3 -I '<lane>/gate/checks_x309.py' '<lane>' '<lane>/gate/commit-message-x309.txt' <BASE sha40>`, last line `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; `gitleaks git --staged '<clone>'` (`no leaks found`; control: `gitleaks dir` over `<lane>/scratch/leakctl_x309` with one planted synthetic `ghp_` token finds 1, then MOVE the folder to `<lane>/_quarantine/`); `words.py` over your added lines and the message (`WORDS: clean (2 files)`); `CodeQL local: NOT RUN (the proof is the pull request's check)`.
9. **Commit, MAIN MOVED, push, the hosted run.** ONE commit, `git -C '<clone>' commit -F '<lane>/gate/commit-message-x309.txt'` (frozen). **The repo's configured identity only: never `git -c user.name/user.email`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`;** print `git log --format='%h %ae | %ce' -1` and compare both addresses with the clone's `user.email` in-process.
   **MAIN MOVED:** `git -C '<clone>' fetch origin main`. If it is BASE, go on. Else `python3 -I '<lane>/gate/mainmoved_x309.py' '<clone>' <BASE> origin/main`: **rc 0 (hits 0, the control FIRED) allows a rebase without a STOP** (expected: the landings of X310, X311 and other disjoint lanes; name each pull request); **any hit is `STOPPED: NEEDS TUESDAY main moved under <path>`** (a printer fix round: THE PARTITION). `git rebase origin/main`; ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY rebase conflict: <paths>`. After it, with the new main as BASE: the identity print, `checks_x309.py`, the locked restore, the build, both executables, the whole solution, `unittest`, `repo_rules.py`; no mutant and no publish re-run.
   **Push by sha:** `merge-base --is-ancestor origin/main HEAD` rc 0; `git -C '<clone>' push origin <sha40>:refs/heads/b2721a/x309-signin-start-page` (no force; `${H}` with braces in zsh); `compare` GET `main...<sha40>`: `ahead_by` 1, `behind_by` 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total 5314 --rules 1135 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (5301 + 13; 1135 + 0). If `main` moved, re-derive every number from THAT main's own push run by GET (total + 13, rules + 0, its own unit and floor: X311 may change them) and print the arithmetic. Last line PREDICTED `HOSTED <sha40>: PASS`. **A red hosted job is `STOPPED: NEEDS TUESDAY`; never re-run.**
10. **CONTEXT BAND:** at about 70% start no new step; at about 75% stop at a safe boundary (files whole, processes ended by pid, no slot held, every mutant undone, no rebase in progress) and write `<project>/1_Project_Definition/Briefs/2026-12-07_B2721A_X309_HANDOVER.md` (done / in hand with `status --porcelain` and the ten files' sha256 / next / processes left / decisions a successor keeps), last line `HANDOVER B2721A-X309: next <step> | done <steps>`.
11. **STATUS sections:** Step 0 | Q AS STAMPED | PRIOR WORK | THE TOOLS | BASE'S RUNS | PREDICTIONS | APPLY THE TEXTS | WRITE | COMPILE FIRST | GREEN | THE MUTANTS | 247 | 204 | RED OUTSIDE THE LANE | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | MAIN MOVED | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. A READY without `## PRIOR WORK` is returned unread. **LAST LINE on finish is EXACTLY one of:** `READY B2721A-X309: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2721A-X309: next <step> | done <steps>`.

## PREDICTIONS (DERIVED)
| Run | BASE | Your head |
|---|---|---|
| Server.Tests executable | 764 (RELAYED, seat X305's last local run) | 770 |
| Hub.Tests executable | 43 (DERIVED from the source's cells) | 50 |
| Solution and both hosted legs | 5301 (MEASURED, main's push run 47604428501) | 5314 |
| Rules / unit / floor | 1135 / 162 / 162 (MEASURED) | the same |

## CHAIN INPUTS
Step 0: this kit, the stamp. 1: `<src>`, the origin, S2. 2: the clone (1). 3: `gate/texts_x309.py` (1). 4: the texts (3), `gate/mutants_x309.json` (1), `keep-compile` made here. 5: the built tree (4). 6: the green tree (5), `keep` made here. 7: the tree after the mutants (6). 8: the staged tree (7), `gate/checks_x309.py` and the message (1), the added-lines file made here. 9: the commit, `gate/mainmoved_x309.py` and `gate/hosted3.py` (1). No step needs a file a later step makes.

## THE PARTITION (from both sides)
- **The wave:** the ten paths share 0 files with UPX (X310), OXR6 and SPRD (X311), DOCSD3 (X312) and every queued lane (MEASURED, `<d>/disjoint.txt`, its control fired).
- **A printer fix round, by member** (if the product owner's test at the M577 shows the sign-in on open failing): that round owns `EntryAsync` with its summary (`PanelRoutes.cs` BASE lines 62 to 131), `SV/Oxpd1/PanelSignIn.cs`, `SV/Panel/PanelDevices.cs`, `ST/SignInOnOpenCellTests.cs` and the README's sign-in-on-open bullet (BASE lines 254 to 268). This lane owns, of the shared files, `SignInStart`, `SignInNotSetUp`, `EntryPageAsync`, `MicrosoftPageAsync` and one class-summary line (BASE lines 26 and 803 to 820), and README BASE lines 34 to 36, 189 to 190 and 241 to 245. **MEASURED by a merge simulation:** a change of every line of `EntryAsync`, or of the README bullet, merges with this lane without a conflict; **a change of README line 33 (the `POST /panel/entry` row) or 246 conflicts, because it touches a line next to this lane's.** So such a round leaves README lines 33 and 246 alone until this lane lands, or it lands first and Tuesday answers your `main moved under` STOP.

## HEAVY
**ONE OXPd heavy slot, through `<lane>/gate/heavy.py` only**; kit B2259 lines 244-246 and kit B2686A line 211 (R3) apply with `<lane>` and the owner word `'B2721A seat X309'`. A job is `python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2721A seat X309' <label> '<clone>' [K=V ...] -- <command>`; one at a time, a new label each. Every `dotnet restore` carries `CI=true` before `--`, `--locked-mode` and `-p:NuGetAudit=false`; every build and publish carries `-p:NuGetAudit=false`; a restore error that is not NU1900 is a STOP. `ORPHAN` lines are ended by pid only; exit 96 is `STOPPED: NEEDS TUESDAY checkout busy: <its owner line>`, 97 and 98 are `BLOCKED: <its line>`. The two slots are shared (X310 takes one): a wait is normal. Print `LC_ALL=C uptime` with `date` before each job. About 70 minutes of heavy work (DERIVED from X304's and X305's job lengths).

## STANDING LINES AND HOLDS
No message to any human, no mail, no Jira call. Never skip a failure. **Never delete** (MOVE to `<lane>/_quarantine/`); never touch a temporary keychain file or any file in `$TMPDIR`. Not run = NOT RUN. **A frozen text, cell label, mutant row, hash or message is never changed by you; the seven product files change ONLY by `texts_x309.py`.** Every count with a positive control by `/usr/bin/grep -i`; name scans underscore-aware (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); never send stderr to `/dev/null`. No B-number, seat id, person's name or who-decided in repository text. No raw string literal, sleep, console or file write in your cells. No package, csproj, lock file, `InternalsVisibleTo` or `FLOOR` change. Your programs never sit inside `<clone>`. No download, `sudo`, `brew` or `apt-get`. No token, key, code or user name is stored, logged or printed; every planted value starts `SYNTHETIC`. This lane writes no records file; STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d. Every working clock is printed by `date` in the same command. **No history.md entry, even at wrap: STATUS only. NOTHING is deployed, released, printed or sent.**

## FOR RECORDS (copy into STATUS as RELAYED)
- **382: NOT ticked** (it stays open until the sign-in is proved at the printer). Its stub part is met: the hub's Microsoft path answers the how-to-start page (E03, E06).
- **384: NOT ticked** ("down the line"). Its interim part is met: the entry's GET is honest and offers no button.
- **313: nothing new.** Its server half landed with pull request 190 (the records note of 2026-12-05 under the item says so); only its lab row is open.
- Pages of the landed prompt that draw a method are served by no route now.

## FOR TUESDAY
- **THE G1 BRIEF (round 1 of 2):** read `<BASE>..<head>` whole (10 files) and the ten `MUTANT` lines. Ask: is each sentence of the two pages true of main for each person of WHAT MAIN DOES TODAY; does any served page still link to a step that starts nothing; does any value of the caller reach a page, a cookie, a session, a start or a log line of the host (E07); does the refused setting still log one key and never a value; are `EntryAsync` and `PanelSignIn.cs` byte-equal; are there exactly two new public members. Plus the hosted run and CodeQL.
- **After a deploy of this landing** the entry's page is titled `How to sign in`: a later printer kit or step sheet that looks for "Sign in to this printer" on it must change its words. The sheet of the coming test is right as it is (the VM's image does not change).

## Questions with defaults (none is STOP-class; every default is already built above)
- **Q-1 (the words):** as T04 freezes them (default). Alternative: your wording, then the texts, hashes and H19 to H21 are re-frozen by a drafter.
- **Q-2 (the second page):** a refused sign-in setting draws its own page (default, D3): the how-to-start page would send that person to a button that fails for the same reason. Alternative: one page for both.
- **Q-3 (the hub's Microsoft path):** `200` with the how-to-start page (default). Alternative: the same page with `503`.
- **Q-4 (app pages with no session):** unchanged, `403` SignInAgain (default): a GET carries no printer id and no panel key, so it cannot start a bound sign-in.
- **Q-5 (skipping the entry page, 384):** not built (default).
- **Q-6 (before or after the printer test):** run now, a fix round partitioned by member (default, THE PARTITION). Alternative: hold the launch until the test.
- **Q-7 (window):** READY by Step 0 + 180 minutes, push by + 150 (default).

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 06:16 AEDT by Tuesday s456. Read whole: this kit and its drafter report. Re-printed at source (main 89f9a3b5's tree): PanelRoutes.cs 62-131 and 800-822, SignInRoutes.cs 107-176, PanelSignIn.cs 234-248, ServerHost.cs 198-203, HubFrame.cs 15-50, every added and removed line of x309_texts.diff, C-321, C-322, C-325 and C-327. stamp_check 67 of 67. The frozen C# and the mutant rows were NEVER COMPILED, and checks_x309.py was never run on a seat's tree: a failure traced to this kit's wording or to a frozen text is STOPPED: NEEDS TUESDAY with the tool's own line, never yours to amend. A compile error in your own cells is yours to fix. 313's server half is confirmed on main (the call at SignInRoutes.cs:139, the method at :173, cell S27 at SignInCellTests.cs:903).
- (S2) BASE (40 hex; its push run's total, rules, unit and floor for Step 9; open pull requests; `matching-refs/heads/b2721a`): 89f9a3b54745131e1c96c8a56640d91e522d284e, main read by GET by s456, unchanged since the drafting base; 7 of 7 check-runs success; open pull requests 0; matching-refs/heads/b2721a 0 (control heads/b27 8). Step 9 numbers as the drafter read them from push run 47604428501: total 5301, rules 1135, unit 162, floor 162. If main moves, Step 9's re-derivation rule applies.
- (S3) PANES (the live panes by cockpit name; which may run beside this one; `<lane>` absent; `heavy-slots`; free slots): live at the stamp: tuesday and two unnamed shells, no OXPd2 pane. ALLOWED beside you, now or later: Datasec/OXPd2-X310, Datasec/OXPd2-X311, Datasec/OXPd2-X312, Datasec/OXPd2-R430 and an OXPd2 gate pane; none shares a file with you. The folder .tools/b2721d-x312 is X312's, finished: leave it. Your lane folder is absent; heavy-slots reads 2; no lock folder is present, both slots free.
- (S4) Q-ANSWERS (Q-1 to Q-7): all are Tuesday's answers, not the product owner's. Q-1 the words as frozen. Q-2 yes, the second page: that route calls the member this lane removes, and it draws the same dead button, so it belongs to this lane; the list of places is now CLOSED, and any further place that draws a dead button is listed in STATUS and not changed. Q-3 200. Q-4 unchanged. Q-5 not built. Q-6 run now; the printer test uses the VM's image of 89f9a3b5, which this landing does not change. Q-7 as written, with S6's clock.
- (S5) MODEL-AND-LEVEL (model id, routing row, level; both variables inside the quotes; port block none): claude-opus-5-5, routing row C2 and the project's CLAUDE.md line 7, level opus; both variables inside the quotes of the launch line; port block none.
- (S6) HARD-STOP (absolute latest start; READY; push by; hard stop): latest start 08:00; READY by Step 0 + 180 minutes; push by Step 0 + 150 minutes; HARD STOP 11:30 on 2026-12-07 (write a HANDOVER at a safe boundary).
- (S7) HEAVY-SHA (the sha256 of `<src>/heavy.py`): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28

**Launch (Tuesday), after the Stamp, only when a heavy slot is free, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X309 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2721A_SEAT-X309_oxpd2-signin-honest-start-page.md'"`. **"Launched" means BOTH within 5 minutes of the waiter's exit: the pane shows the seat's statusline AND the STATUS file exists.** **Your commission is THIS file (read-only);** Step 0 copies it unchanged.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s456 06:16
