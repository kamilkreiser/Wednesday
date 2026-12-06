From Tuesday (Datasec coordinator seat), Datasec / OXPd_2. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **This is seat X313 (commission B2727, kit B2727A).** The panel's error page for a person who must sign in (`PanelError.SignInAgain`) says "Your session has ended. Sign in again." and has one link, to the apps page. The apps page answers a person with no panel session with the same page and the same link: a circle. **You end the circle:** that one kind of the error page says what to do at the printer and draws no link; every other kind keeps its page byte for byte. One commit: FOUR landed files modified, ONE test file added. The three product files are FROZEN by the drafter (`texts_x313.py`, 8 edits; the drafter did not compile them); the cells are YOURS, written to THE CELLS. Every file, folder and branch of yours carries `X313`, `x313` or `b2727a-x313`; any other `.tools/b*` folder, branch, STATUS or `owner.txt` is NOT yours: never write it, never break its lock. **No history.md entry, even at wrap: STATUS only.**

**Seats share ONE inbox and ONE process table.** Beside you may run seats X309 (the how-to-sign-in page, a fix round), X310 (Universal Print), a records seat (`Datasec/OXPd2-R*`), a gate and any pane Stamp S3 names; none is yours and none shares a file with you (THE PARTITION). You work in YOUR clone only. **You never start azbridge, never touch the M577 or its address, never run `az`, never open a browser; nothing deploys, prints or sends mail; no tenant is called: every cell runs against the landed fakes.** No Jira call. No records file.

Marks: **MEASURED** = printed by the drafter (sidecar `.measured`); **DERIVED** = reading or arithmetic; **RELAYED** = read in another record; **UNMEASURED**; **PREDICTED** = expected, never run; **NEVER RUN** = a STOP-severity check nobody ran on a real output (a failure traced to this kit's wording is `STOPPED: NEEDS TUESDAY`, never yours to amend).

Drafted 2026-12-07 by a read-only drafter (Opus) for Tuesday s459. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s459/d2727a`. **The drafter RAN:** `gh api -X GET` (main, check-runs, pulls, refs, two compares, main's push run and its job logs, main's tarball into `<d>/src`); greps and a census program; `texts_x313.py` `proto` and its refusal; `mutants_c3.py` `--list`, and `apply` and `undo` of all eight rows on a scratch copy; `checks_x313.py` on a scratch copy; `mainmoved_x313.py` over the heads of X309 and X310; `words.py`; `gitleaks dir`. **NOT run:** a clone, build, compile, test, lock, commit in a project, push, device, tenant or Azure call.

**BASE is main `4e0ea1800986f5d3d95365d1e0824f6043361d3b`** (MEASURED by GET; open pull requests 0; seven check-runs success), or the later `main` Stamp S2 names. You cut ONE branch `b2727a/x313-signin-again-page` from BASE, add ONE commit and push only that branch. Tuesday opens and lands the pull request (`<project>/CLAUDE.md:82`: "Tuesday lands a pull request by SQUASH, pinned to the reviewed head").

Project root `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (`<project>`); `<project>/2_Project_Files` (`<repo>`) is READ ONLY. Lane folder `<lane>` = `<project>/.tools/b2727a-x313`; `<clone>` = `<lane>/clone`. Tools `<src>` = `<d>/seat-tools` (READ and COPY only). `SV` = `src/Datasec.Suite.Server`, `PN` = `src/Datasec.Suite.Panel`, `ST` = `tests/Datasec.Suite.Server.Tests`, `PT` = `tests/Datasec.Suite.Panel.Tests`, `<briefs>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. **You never type `cd`; every path is ABSOLUTE and single-quoted;** `heavy.py`'s 4th argument is always `'<clone>'`. Port block: none.

model: **claude-opus-5-5** (`models_latest.json` line 17; `<project>/CLAUDE.md:7` "every agent on this project runs on the newest Opus"; routing row C2). Gate: **ONE G1** (a sign-in surface a client tester meets). **NO GO 0 of 2 on this lane's class: round 1 of 2.**

## THE AUTHORITY
- **Where it comes from:** finding M-2 (Minor) of the gate on X309's branch, read again at source by the drafter. The finding and this lane are Tuesday's, not the product owner's word. It has no owed item yet (FOR RECORDS).
- **The product owner's words that bear on it** (the project's CLARIFICATIONS): C-321 and C-322, the dead end he pressed at the printer on 2026-12-06; C-207, his approval of the v2 screens for build. Those screens hold a "Session expired" state, ST-06: "Your session ended. Sign in again to go on.", with a "Sign in" button. The same design page says of its words: "Example wording, synthetic; the real text of each state is written with the build and checked on a device." The host does not serve that state page; it serves the older error page. **Every D-line, every word of the page and every Question's default is Tuesday's, not his** (Q-1).

## WHO GETS THIS PAGE, AND WHAT THE APP BUTTON THEN DOES (MEASURED: 30 call sites in `SV`, by program; the last two columns DERIVED from the code)
| Who (call sites) | Can a live panel session be held? | What pressing the app button does |
|---|---|---|
| A page or form of the apps with no live session: never signed in, idle for 330 s, or the broker refused (23 sites that ask `LiveSessionAsync` or `SessionOf`) | No, for the request as sent | With the printer's key and nobody signed in at the printer: Microsoft sign-in starts |
| The session ended while a scan started (`SV/Panel/PanelRoutes.cs:386`, `:420`) | No | The same |
| The button posted no usable token and no right key (`:103`, `400`) | Yes, an earlier one: the entry reads no session cookie | The same page again: only an administrator can mend the button |
| The button posted a token the broker refuses (`:115`, `403`): another sign-in is active at the printer, or our own has ended on the server | Yes, an earlier one | The same page again while that person stays signed in at the printer, because a token that is not empty skips the start. After a sign-out there the token is empty and sign-in starts |
| Microsoft sign-in cancelled, refused, or returned without the starting browser's cookie (`SV/Oxpd1/PanelSignIn.cs:301`, `:310`, `:321`) | Yes, an earlier one | Sign-in starts again |
| A browser on a computer or a phone | No | There is no button; the page says "At the printer" |

**So:** today's link works only for a person of rows 3 to 5 who still holds an earlier live session. For that person the app button works as the row says, and the earlier session is not ended by the page (cell SA03). What a printer puts in the token with nobody signed in, or under another sign-in, is UNMEASURED.

## THE DECISIONS (Tuesday's; the product text is frozen in `texts_x313.py`; read it whole as `x313_texts.diff`)
- **D1:** `ErrorPage.Render` draws, for `SignInAgain` only, three more lines in place of the link. The whole text, in order: "You need to sign in to use the apps." / "At the printer, go to the home screen and press the app button." / "If this page opens again and you are signed in at the printer, sign out there, then press the app button again." / "If it still opens, ask your administrator." The reference line, when one is given, stays after the first. The second sentence is the first sentence of X309's page, word for word. **No sentence says that sign-in opens by itself.** "Your session has ended" goes: it is false for a cancelled sign-in, a button without its key and a plain browser.
- **D2:** the title stays `Something went wrong`, and the statuses, headers, routes and call sites stay as they are.
- **D3:** one page for every profile. `ErrorPage` takes no profile, and the host serves it as a `.v1` page at Compact, Standard and Large alike. At Compact (480 x 272, 40 px kept for the printer's bar) the page needs about 216 of 232 px (DERIVED from the stylesheet at 9 px a letter).
- **D4:** three keys join the end of `PanelText` (31 become 34); the summaries and the module README say what the code now does.
- **NOT built (each a STOP, not a widening):** a link or button that starts a sign-in; a link shown only to a person with a live session; a change of any route, status or cookie; the ST-06 state page; a change of any other error kind.

## THE FILES (MEASURED; AFTER = the output of `texts_x313.py proto`)
| Path | BASE sha256 | AFTER sha256 | Lines |
|---|---|---|---|
| `PN/ErrorPage.cs` | `efbfb8de0ecff9b260374bda0bbe023643fc3e11716d49d21f1bead94606bcdf` | `302b4d0326841a31d2082cc0432167705422c1e6484dded5253fa998c7b54fb6` | 53 -> 71 |
| `PN/PanelStrings.cs` | `347a27ae157efcbec49db45dd171458fad98449045122ab4dac0b9c6788ffc99` | `ffbb43cd3a2936cbd749aaa1fb6dc58aa0f0c007594048af26b40faa8e630405` | 170 -> 185 |
| `PN/README.md` | `2c0e9719038917631b91a393e6b60be275be6366c4a94b06217dd47c70423522` | `842ff6e638e617225f79b2b6162bfd808f50b27d29dd4a145e72a401f6ded8b6` | 105 -> 107 |
| `PT/ShellPageTests.cs` | at BASE | yours (THE CELLS) | |
| `ST/SignInAgainPageCellTests.cs` | absent | yours, ADDED (THE CELLS) | |

A BASE hash that differs at your BASE is `STOPPED: NEEDS TUESDAY base moved under <path>`. An AFTER hash that differs after `apply` is a STOP.
**THE OWNED PATHS, as a property:** `git diff --name-status --no-renames <BASE>` lists exactly these five paths, four `M` and one `A`. Any other path or any `D` or `R` row breaks it; any other shape: prove it meets the property or STOP. **STOP list (at least these):** everything under `SV`, `PN/Hub`, `PN/States`, `PN/Apps`; `PanelFrame.cs`, `PanelHtml.cs`, `PanelPaths.cs`, `PanelStyle.cs`; every landed test file but `ShellPageTests.cs`; any csproj, lock file, slnx, props, `build/**`, `.github/**`, `deploy/**`.

## THE CELLS (labels and properties frozen; the C# is yours; every value synthetic; every expected text written out in the cell, never read from `PanelStrings`)
**1. `PT/ShellPageTests.cs`:** S07 loses its `SignInAgain` row (its summary says the four kinds that keep the link); S09's two `31` become `34`. New:

| Cell | Rows | Property |
|---|---|---|
| S11 | Theory: reference null, `R1` | `SignInAgain`: everything between `<h1>Something went wrong</h1>` with its line feed and the `<script` tag equals, whole, the four lines of D1, each `<p>LINE</p>` and a line feed, with `<p>Reference: R1</p>` second when given; the title once in `<title>`; 0 `<a ` and 0 `<form` |
| S12 | Theory: `NotFound`, `NotAllowed`, `TryLater`, `General` | the WHOLE markup, with no reference and with `R1`, equals today's page written out in the cell (frame, text, reference line, `<p><a href="/panel/apps">Apps</a></p>`). **Run S12 once on BASE's product files, before the texts are applied: it must be green there** (Step 3) |

**2. `ST/SignInAgainPageCellTests.cs`** (new; class `SignInAgainPageCellTests`, namespace `Datasec.Suite.Server.Tests`; every cell carries `Timeout = HostRig.CellTimeoutMilliseconds`): over `SignInRig` with ONE held device and its panel key, in the form of `SignInOnOpenCellTests` (copy the private helpers you need; that file is not changed). A "press" is the button's POST to `/panel/entry` with an empty token, the device and its right key. "As the person" means with the cookies that person's browser holds, and no others. The link reading is the `href` of every `<a ` tag.

| Cell | Rows | Property |
|---|---|---|
| SA01, the walk of a person with no session | Theory of 6: `nokey` (POST with no key, `400`), `wrongkey` (one character changed, `400`), `refusedtoken` (a token the broker does not know, with the right key, `403`), `cancelled` (a press, then the callback with the binder and `error=access_denied`, `403`), `idle` (a finished sign-in, the clock moved 331 s, GET `/panel/apps` with its cookie, `403`), `browser` (GET `/panel/apps` with no cookie, `403`) | The status; `PanelSessions` counts 0. **FIRST every link of the page is followed as the person, and no followed body equals the page; THEN** the page has 0 links and 0 `<form`, and holds each of D1's four lines once. **Control in the same cell:** the same reading over `ErrorPage.Render(PanelError.NotAllowed, null)` finds exactly ONE link, `/panel/apps`, and that link, followed as the same person, answers `403` with a body equal to the page (the circle the old link closed) |
| SA02, the step works | Theory of 4: `cancelled`, `idle`, `refusedtoken`, `nokey` | After the page: `cancelled` and `idle`: a press answers `302` to `SignInValues.AuthorizeAddress`. `refusedtoken`: the same POST again answers `403` with the same page (line 3's reason), then a press (the printer signed out: an empty token) answers `302`. `nokey`: the same POST again answers `400` with the same page (line 4's reason), and `PanelSignInFlow` counts 0 |
| SA03, a person who still holds a session | Fact | A finished sign-in; a second press; its callback cancelled: `403`, the page, 0 links; `PanelSessions` still counts 1; GET `/panel/apps` with the first cookie answers `200`; one more press answers `302` |

**16 more test cases (DERIVED): Panel.Tests 5 (S07 -1, S11 +2, S12 +4), Server.Tests 11 (6 + 4 + 1).** The labels S11, S12 (in `ShellPageTests`) and SA01 to SA03 are free (MEASURED). Every landed server cell that meets this page compares it with `ErrorPage.Render` itself, so none changes (MEASURED, census of the 20 test lines that name the kind: only `ShellPageTests.cs:88` pins the words).

## THE MUTANTS (rows FROZEN whole in `<src>/mutants_x313.json`; never write or edit a row)
Eight rows, two suites (MEASURED: `LIST: 8 mutants, 2 suites, 15 cells`; all eight applied and undone equal on a scratch copy). A row MATCHES when its expected cells are red and no red lies outside its suite's cells (`SignInAgainPageCellTests` SA01 to SA03; `ShellPageTests` S01 to S12).
| Row | The edit | Red at least (PREDICTED) |
|---|---|---|
| `mTodaysLink` | today's page layout: the link to the apps, no steps | SA01 SA03 |
| `mSignOutLink` | the steps, and a link to the sign-out page, which answers this person with the same page | SA01 SA03 |
| `mLinkBack` | the steps, and the link to the apps | S11 |
| `mNoStep` | the app button's line is gone | S11 |
| `mNoSignOut` | the sign-out line is gone | S11 |
| `mNoAdministrator` | the administrator's line is gone | S11 |
| `mOldWords` | "Your session has ended. Sign in again." is back | S11 |
| `mOtherKind` | TryLater loses its link and draws the steps | S07 S12 |

**In `mTodaysLink` and `mSignOutLink`, SA01's failing assertion must be the followed-body compare, not the count of links:** copy it into STATUS. A row that does not compile, or a DIFFER, is `STOPPED: NEEDS TUESDAY <name> <its MUTANT line>`; never re-run a row on your own.

## THE REQUIRED SECTION
- **R1 (nothing of the caller, no log):** no added code line of `src` reads the request or calls a log (`checks_x313.py` (4)).
- **R2 (public surface):** 0 added lines of `src/**/*.cs` start `public` or `protected`. The three new members of the public enum `PanelText` start with neither and are D4's; a fourth is a STOP.
- **R3 (the other kinds):** S12 green on BASE's product files and on yours.
- **R4 (no regression):** every other landed cell of the solution stays green.

**OUTSIDE THE FRAME (name each in STATUS; no cell):** (i) a printer that lets nobody press the button without its own sign-in, where that sign-in is not our agent: after the sign-out the printer asks for it again, and that person ends at "ask your administrator"; (ii) the other error kinds keep their link: a person with no session who follows it lands on this page, where the walk ends; (iii) more than 6 starts in a minute, a full table or a refused setting: TryLater, not this page; (iv) how the page looks and fits on the M577; (v) the callback's answers outside the panel branch (a start past its 10 minutes is the agent callback's `400`), not this page.

## THE CONTROLS
- **Compile FIRST (the drafter compiled nothing):** after the texts and your cells, build the solution once; then for EACH row: `mutants_c3.py '<lane>/gate/mutants_x313.json' '<clone>' '<lane>/keep-compile' apply <name>`, ONE heavy job building that suite's test project (`-c Release --no-restore -p:NuGetAudit=false`), then `undo <name>` (`equal True`, also after a failed build). **A compile or analyzer error in a FROZEN text or a row's NEW is `STOPPED: NEEDS TUESDAY <the compiler's line>`, never your fix;** one in your cells is yours. Print `COMPILE PASS: 9 of 9 built, 8 of 8 undone equal`.
- **Selectors: NONE.** Print every run's `Total:` and `Failed:` lines; a total of 0, or none, is a STOP.
- **Reds of other cells, by signature, RECORDED in a LOCAL whole run, never a STOP:** **(247)** a `Datasec.Suite.Server.Tests` cell ending at its 120 s bound with a CELL-WATCH `step start` line; **(204)** a red ALONE of `ContextTests.N08`, `ContextTests.N14`, `ScanTests.S08`, `ScanTests.S11`, `WriteTests.W05` (`Datasec.Suite.Adapters.Oxpd1.Tests`) or the Lab cell `Oxpd1WriteTests.V04`, with `Assert.Single() Failure: The collection was empty` or a `TimedOut`/`Answered` mismatch; and the Lab-under-load, W11 and keychain classes of kit B2686A line 130 (R3 of the read list). **EVERY red of `SignInAgainPageCellTests`, `SignInOnOpenCellTests`, `PanelEntryPageCellTests` or `Datasec.Suite.Panel.Tests` outside the mutant runs is a STOP, and EVERY red of the hosted run.**

## THE TOOLS (`<src>`; sha256 MEASURED; a difference is a STOP)
```
4ba99ddb101b57da98b10785f2f3decbb8e779a342d0043792bc1383aafa0869  checks_x313.py
6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62  clone.py
6c3a071f3f91e99289580a084896fdc2a027a184b892d6701c504a425cbfb1a4  commit-message-x313.txt
df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28  heavy.py
969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce  hosted3.py
cfffd8b90abb012950a576dcccbb4163cef7172adffbe8dab1ebe0342c36df8d  mainmoved_x313.py
08e43be70cb1e3e83c400c181500df3e44407759872ed6009d4236b8f6f4ec27  mutants_c3.py
761ce3be4c80bd8346d50849ba6fb07444d925e16be1b435ac6e1889d9a963a9  mutants_x313.json
ee3228031095bfdf0a4cc3db69df5ed8a15e00bf647538dadfc78e9318ba1278  run_step.py
cbe75e9842f82585b78b0d0b16f9fc09e79814a83aa38817f6b903019f87ef6d  texts_x313.py
6f932dc5fd9d0f7bb92173f592142e575c196f0a42fe646f7786e1798417cdeb  words.py
8543ab7c0d69d2b2a4701022eff839e8e3c39c532986a65cdeeabd62faed9702  x313_texts.diff
```
`checks_x313.py` ran on the drafter's scratch copy (the texts applied, one placeholder line in each test file, all staged): `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; with a public line planted in `ServerHost.cs`, checks (1), (3) and (4) FAIL (MEASURED). On YOUR tree it is NEVER RUN. `clone.py`, `heavy.py`, `hosted3.py` and the `run` verb of `mutants_c3.py` were not run by the drafter; they ran in seat X309's lane (RELAYED).

## THE READ LIST (bytes MEASURED)
| # | What | Bytes |
|---|---|---|
| R1 | this kit, whole | about 35 KB |
| R2 | `<project>/CLAUDE.md`, whole | 12166 |
| R3 | `<briefs>/2026-11-29_B2259_SEAT-X125_oxpd2-n1-signin-route.md` 244-246 (HEAVY); `<briefs>/2026-12-06_B2686A_SEAT-X291_oxpd2-up-pick-and-release-host.md` 130 and 211; `<briefs>/2026-12-06_B2695A_SEAT-X296_oxpd2-up-pick-and-release-host-resume.md` 91 (the chain's command forms) | 7363 |
| R4 | `<src>`: `texts_x313.py` 1-9, `mutants_c3.py` 1-36, `checks_x313.py` 1-9, `mainmoved_x313.py` 1-9, `mutants_x313.json` whole | 8193 |
| R5 | `<src>/x313_texts.diff`, whole (the product change) | 5110 |
| R6 | `<clone>` at BASE: `PN/ErrorPage.cs` and `PN/PanelFrame.cs` whole; `SV/Panel/PanelRoutes.cs` 62-162, 632-686; `SV/Oxpd1/PanelSignIn.cs` 292-324 | 13321 |
| R7 | `<clone>` at BASE, whole: `PT/ShellPageTests.cs` | 9745 |
| R8 | `<clone>` at BASE: `ST/SignInOnOpenCellTests.cs` 1-235, 442-540; `ST/SignInFakes.cs` 22-60, 366-442 | 24089 |

**R2 to R8: 79987 B; with this kit about 115 KB.** Logs by `grep` and `tail` only. NOT on your list: any other kit or STATUS; `Source_Documents/`.

## REFUSE AT ONCE (Step 0, BEFORE `<lane>` is created; last line `STOPPED: NEEDS TUESDAY <which>`)
- A stamp slot is unfilled: `/usr/bin/grep -c -E '_''_''_''_'` over your Step-0 copy prints anything but 0 (a correctly stamped copy prints 0 and passes); or its last line does not start `READ-WHOLE-BY-TUESDAY: DONE`.
- S7 is not the sha256 of `<src>/heavy.py`, or any file of THE TOOLS differs.
- The pane census (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'`, names never titles) shows a pane whose name holds `OXPd2` that is neither yours nor allowed by S3, or more than ONE `Datasec/OXPd2-X313`. Control: it lists yours once.
- `gh api -X GET repos/datasecau/OXPd_2/git/matching-refs/heads/b2727a --jq length` is not `0` (control: the same over `heads/b27` is not `0`).
- `<lane>` exists and no HANDOVER file of yours names it.
- `gh` (under `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'`) is not logged in, or the repository's `.private` or `.permissions.push` is not `true`; `<project>/.tools/dotnet/dotnet --version` is not `10.0.404`; `gitleaks version` is not `8.30.1`; `core.sshCommand`, `user.name` or `user.email` is missing in `<repo>`; less than 25 GiB free; `<project>/.tools/heavy-slots` holds anything but `2` and a line feed.
- **Load, a held slot or a moved `main` is NOT a refuse.**

## THE WORK
0. **Step 0.** FIRST line of `<project>/1_Project_Definition/Briefs/2026-12-07_B2727A_X313_STATUS.md` is `PROGRESS B2727A-X313: PENDING`, within 5 minutes. Then REFUSE AT ONCE. Copy this kit into `Briefs/` as `2026-12-07_B2727A_X313_oxpd2-signin-again-page-no-loop.md` (`cp -n`, `cmp`, sha256). Print `date`, `LC_ALL=C uptime`, `df -g`. STATUS is built whole by a helper of yours (`<lane>/scratch/status_x313.py`, once `<lane>` exists), encoded, written to a temp file beside the target, then `os.replace`d; its LAST line after each step is a `WORKING:` line with the clock printed by `date` in the same command and the statusline's context figure.
1. **Setup.** Make `<lane>/{logs,scratch,_quarantine/locks,dotnet-home}`; `cp -Rc '<src>' '<lane>/gate'`; THE TOOLS' sha256 (12 of 12); `words.py --control`; `python3 -I '<lane>/gate/clone.py' '<clone>' seat`; `git -C '<clone>' switch -c b2727a/x313-signin-again-page <S2>`; `rev-parse HEAD` = S2; `status --porcelain` 0 lines; the three BASE hashes (3 of 3). **PRIOR WORK, each with its control:** (a) the `b2727a` refs of REFUSE; (b) `git -C '<clone>' --no-optional-locks grep -c -F 'ErrorSignInStep' HEAD -- src` prints nothing, rc 1 (control `ErrorSignInAgain` prints rows); (c) `Briefs/` held no `x313` or `b2727a` name before your STATUS. If (b) finds the work done: `STOPPED: NEEDS TUESDAY already on main: <what>`. **BASE's local runs (HEAVY):** the locked restore, the build (`0 Warning(s)`, `0 Error(s)`), the Server.Tests and the Panel.Tests executables whole; record each `Total:`. Write `<lane>/scratch/predictions.txt` before any change.
2. **Read** R5 to R8. A source that differs from this kit is `STOPPED: NEEDS TUESDAY source differs: <what>`.
3. **S12 ON BASE, then APPLY THE TEXTS.** Write S12 into `ShellPageTests.cs`, build Panel.Tests, run its executable: BASE's total + 4, `Failed: 0` (a red is your S12, or a kit fact that is wrong: STOP on the second). Then `python3 -I -B '<lane>/gate/texts_x313.py' apply '<clone>'`, last line `GROUP texts: 8 edits in 3 files, 0 new files`; the three AFTER hashes (3 of 3). A second run refuses with rc 1 at `EDIT T01` (`OLD-count 0`) and writes nothing.
4. **WRITE THE OTHER CELLS, then COMPILE FIRST** (THE CONTROLS).
5. **GREEN** (HEAVY): the Server.Tests executable `'<clone>/ST/bin/Release/net10.0/Datasec.Suite.Server.Tests' -noColor` (`TIMEOUT=1200`), BASE's total + 11; the Panel.Tests executable (same form), BASE's + 5; the whole solution `dotnet test -c Release --no-build` (`TIMEOUT=1800`, one background call, `{ date; LC_ALL=C uptime; }` into `<lane>/logs/s5-solution.load`), `failed: 0`.
6. **THE MUTANTS:** `mkdir '<lane>/keep'`; ONE background call `python3 -I '<lane>/gate/mutants_c3.py' '<lane>/gate/mutants_x313.json' '<clone>' '<lane>/keep' run '<lane>' 'B2727A seat X313'`, last line `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal` (PREDICTED). Copy the eight `MUTANT` lines into STATUS, each with one expected cell's failing assertion from `<lane>/logs/mt-<name>.log` (never a time-out). Then the solution build, both executables once more (`Failed: 0`) and the three AFTER hashes again.
7. **THE CHAIN** (R3's command forms, with your lane, label and owner word): `git add` of exactly the five paths by name; the locked restore (`CI=true`, `--locked-mode`, `-p:NuGetAudit=false`), every lock file equal to its blob at BASE; the build; the whole solution; the four `dotnet publish` lines of `ci.yml` into `<lane>/out/<leg>` and `release_guard.py` on each as `ci.yml` calls it (PREDICTED 48, 46 oxpd1, 49, 47 oxpd1 files: no product file is added); `unittest discover -s build/tests` (`Ran 162 tests`, `OK`); `repo_rules.py .` WITHOUT `--source-documents`, after `test ! -e '<lane>/1_Project_Definition'` (PREDICTED `RULES: clean (1136 files)`: one test file more).
8. **CHECKS** (after the chain ends): `python3 -I '<lane>/gate/checks_x313.py' '<lane>' '<lane>/gate/commit-message-x313.txt' <BASE sha40>`, last line `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`; `gitleaks git --staged '<clone>'` (`no leaks found`; control: `gitleaks dir` over `<lane>/scratch/leakctl_x313` with one planted synthetic `ghp_` token finds 1, then MOVE the folder to `<lane>/_quarantine/`); `words.py` over your added lines and the message (`WORDS: clean (2 files)`); `CodeQL local: NOT RUN (the proof is the pull request's check)`.
9. **Commit, MAIN MOVED, push, the hosted run.** ONE commit, `git -C '<clone>' commit -F '<lane>/gate/commit-message-x313.txt'` (frozen). **The repo's configured identity only: never `git -c user.name/user.email`, never `GIT_AUTHOR_*` / `GIT_COMMITTER_*`;** print `git log --format='%h %ae | %ce' -1` and compare both addresses with the clone's `user.email` in-process.
   **MAIN MOVED:** `git -C '<clone>' fetch origin main`. If it is BASE, go on. Else `python3 -I '<lane>/gate/mainmoved_x313.py' '<clone>' <BASE> origin/main`: **rc 0 (hits 0, five members of `PanelRoutes.cs` equal, the controls FIRED) allows a rebase without a STOP** (expected: the landings of X309 and X310; name each pull request); **any hit or a changed member is `STOPPED: NEEDS TUESDAY main moved under <path or member>`.** `git rebase origin/main`; ANY conflict is `rebase --abort` and `STOPPED: NEEDS TUESDAY rebase conflict: <paths>`. After it, with the new main as BASE: the identity print, `checks_x313.py`, the locked restore, the build, both executables, the whole solution, `unittest`, `repo_rules.py`; no mutant and no publish re-run.
   **Push by sha:** `merge-base --is-ancestor origin/main HEAD` rc 0; `git -C '<clone>' push origin <sha40>:refs/heads/b2727a/x313-signin-again-page` (no force; `${H}` with braces in zsh); `compare` GET `main...<sha40>`: `ahead_by` 1, `behind_by` 0. `python3 -I '<lane>/gate/hosted3.py' <sha40> '<lane>/logs/hosted' --wait --total 5317 --rules 1136 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49` (5301 + 16; 1135 + 1). If `main` moved, re-derive every number from THAT main's own push run by GET (total + 16, rules + 1, its own unit, floor, skips and guards) and print the arithmetic. Last line PREDICTED `HOSTED <sha40>: PASS`. **A red hosted job is `STOPPED: NEEDS TUESDAY`; never re-run.**
10. **CONTEXT BAND:** at about 70% start no new step; at about 75% stop at a safe boundary (files whole, processes ended by pid, no slot held, every mutant undone, no rebase in progress) and write `<project>/1_Project_Definition/Briefs/2026-12-07_B2727A_X313_HANDOVER.md` (done / in hand with `status --porcelain` and the five files' sha256 / next / processes left / decisions a successor keeps), last line `HANDOVER B2727A-X313: next <step> | done <steps>`.
11. **STATUS sections:** Step 0 | Q AS STAMPED | PRIOR WORK | THE TOOLS | BASE'S RUNS | PREDICTIONS | S12 ON BASE | APPLY THE TEXTS | WRITE | COMPILE FIRST | GREEN | THE MUTANTS | 247 | 204 | RED OUTSIDE THE LANE | THE REQUIRED SECTION | OUTSIDE THE FRAME | THE CHAIN | CHECKS | MAIN MOVED | COMMIT AND PUSH | HOSTED RUN | DEVIATIONS | NOT RUN | FOR RECORDS | FOR TUESDAY | Commits. A READY without `## PRIOR WORK` is returned unread. **LAST LINE on finish is EXACTLY one of:** `READY B2727A-X313: <sha40>` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2727A-X313: next <step> | done <steps>`.

## PREDICTIONS (DERIVED)
| Run | BASE | Your head |
|---|---|---|
| Server.Tests executable | 764 (RELAYED, X309's run at main's parent; the landing since changed no C#) | 775 |
| Panel.Tests executable | UNMEASURED: your Step 1 reads it | BASE's + 5 |
| Solution and both hosted legs | 5301 (MEASURED, main's push run 47694426235) | 5317 |
| Rules / unit / floor | 1135 / 162 / 162 (MEASURED) | 1136 / 162 / 162 |

## CHAIN INPUTS
Step 0: this kit, the stamp. 1: `<src>`, the origin, S2. 2: the clone (1). 3: the built BASE (1), `gate/texts_x313.py` (1). 4: the texts (3), `gate/mutants_x313.json` (1), `keep-compile` made here. 5: the built tree (4). 6: the green tree (5), `keep` made here. 7: the tree after the mutants (6). 8: the staged tree (7), `gate/checks_x313.py` and the message (1), the added-lines file made here. 9: the commit, `gate/mainmoved_x313.py` and `gate/hosted3.py` (1). No step needs a file a later step makes.

## THE PARTITION (from both sides)
- **X309** (branch `b2721a/x309-signin-start-page`, ten files) and **X310** (branch `b2721b/x310-up-repeated-job`, six files) share 0 files with your five (MEASURED by compare GET; `mainmoved_x313.py` over each head: hits 0, members equal 5 of 5, controls FIRED). Either may land first, as far as your lane goes.
- **From X309's side your landing is NOT free:** its own main-moved program lists `ErrorPage.cs` as a file it builds on, so your landing before its landing would stop it. Tuesday lands X309 first. You do not wait for it: you push when you are ready.
- **A printer fix round** would own `EntryAsync`, `PanelSignIn.cs`, `PanelDevices.cs` and `SignInOnOpenCellTests.cs`: you touch none of them, and its landing is a STOP by your main-moved program where your cells stand on it.

## HEAVY
**ONE OXPd heavy slot, through `<lane>/gate/heavy.py` only**; kit B2259 lines 244-246 and kit B2686A line 211 (R3) apply with `<lane>` and the owner word `'B2727A seat X313'`. A job is `python3 -I '<lane>/gate/heavy.py' '<lane>' 'B2727A seat X313' <label> '<clone>' [K=V ...] -- <command>`; one at a time, a new label each. Every `dotnet restore` carries `CI=true` before `--`, `--locked-mode` and `-p:NuGetAudit=false`; every build and publish carries `-p:NuGetAudit=false`; a restore error that is not NU1900 is a STOP. `ORPHAN` lines are ended by pid only; exit 96 is `STOPPED: NEEDS TUESDAY checkout busy: <its owner line>`, 97 and 98 are `BLOCKED: <its line>`. The two slots are shared (X309 takes one): a wait is normal. Print `LC_ALL=C uptime` with `date` before each job. About 60 minutes of heavy work (DERIVED from X309's job lengths).

## STANDING LINES AND HOLDS
No message to any human, no mail, no Jira call. Never skip a failure. **Never delete** (MOVE to `<lane>/_quarantine/`); never touch a temporary keychain file or any file in `$TMPDIR`. Not run = NOT RUN. **A frozen text, cell label, mutant row, hash or message is never changed by you; the three product files change ONLY by `texts_x313.py`.** Every count with a positive control by `/usr/bin/grep -i`; name scans underscore-aware (`(?<![A-Za-z])<name>(?![a-z])`, control `_by_<name>_`); never send stderr to `/dev/null`. No B-number, seat id, person's name or who-decided in repository text. No raw string literal, sleep, console or file write in your cells. No package, csproj, lock file, `InternalsVisibleTo` or `FLOOR` change. Your programs never sit inside `<clone>`. No download, `sudo`, `brew` or `apt-get`. No token, key, code or user name is stored, logged or printed; every planted value is synthetic. This lane writes no records file; STATUS and a HANDOVER are built whole, ENCODED whole, written to a temp file beside the target, then `os.replace`d. Every working clock is printed by `date` in the same command. **No history.md entry, even at wrap: STATUS only. NOTHING is deployed, released, printed or sent.**

## FOR RECORDS (copy into STATUS as RELAYED)
- **A new owed item is due** (none exists for this defect; the BACKLOG's highest number read at drafting is 393): the "sign in again" error page led a person with no session back to itself; found by the gate on X309's branch; closed by this lane's landing, or left open with its landing named.
- 382 and 384: NOT ticked by this lane.
- The States README line "The landed `ErrorPage` and `SignOutPage` are unchanged and remain the pages the host serves" speaks of that folder's own landing; its word "unchanged" is now loose. Not changed here.
- The "Session expired" state (ST-06) is still drawn by its folder and served by no route.

## FOR TUESDAY
- **THE G1 BRIEF (round 1 of 2):** read `<BASE>..<head>` whole (5 files) and the eight `MUTANT` lines. Ask: is each of the four sentences true, and does one of them give a working step, for each row of WHO GETS THIS PAGE; does any link of the page lead back to it; does SA01 follow the links before it counts them; are the other four kinds byte-equal (S12 on BASE and on the head); is everything under `src/Datasec.Suite.Server` byte-equal. Plus the hosted run and CodeQL.
- **A landing does not reach the printer by itself:** the test server runs the image of main `89f9a3b54745` (RELAYED). For the product owner's retest to meet this page, the server needs a new image after the landing; that is not in this lane.

## Questions with defaults (none is STOP-class; every default is already built above)
- **Q-1 (the words against the approved design):** D1's four lines on the landed error page (default). The approved ST-06 screen says "Your session ended. Sign in again to go on." and draws a "Sign in" button; its own note calls the words an example, and no GET can start a sign-in, so that button would be a second dead end. Alternative: hold the lane and ask the product owner for the words.
- **Q-2 (the design):** no link for anybody (default). Alternative (a): keep the link only for a person whose session is live; it needs `PanelRoutes.cs` and `PanelSignIn.cs`, so it starts after X309's landing. Alternative (b): draw X309's how-to-sign-in page here; its card "The button is not set up for sign-in on this printer" is false for a person whose token was refused.
- **Q-3 (the title):** `Something went wrong` stays (default, the smallest change). Alternative: `How to sign in`, X309's title; then the texts, hashes and S11 are re-frozen by a drafter.
- **Q-4 (order):** start now, land after X309 (default, THE PARTITION).
- **Q-5 (window):** READY by Step 0 + 170 minutes, push by + 140 (default).

## Stamp
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 07:38 AEDT 2026-12-07 by Tuesday s459. Read whole: this kit, the drafter report, the added and removed lines of x313_texts.diff, the commit message. Checked by program: THE TOOLS 12 of 12, the three BASE hashes 3 of 3 at main by GET, stamp_check 55 of 55.
- (S2) BASE (40 hex; its push run's total, rules, unit and floor for Step 9; open pull requests; `matching-refs/heads/b2727a`): 4e0ea1800986f5d3d95365d1e0824f6043361d3b. Its push run 47694426235 (the drafter's read): total 5301, rules 1135, unit 162, floor 162. Open pull requests: ONE, 218 (X310's head 0412658f), which may land while you build: an expected MAIN MOVED. matching-refs/heads/b2727a: 0.
- (S3) PANES (the live panes by cockpit name; which may run beside this one; `<lane>` absent; `heavy-slots`; free slots): Datasec/OXPd2-X309 (fix round, takes one heavy slot), Datasec/OXPd2-X310 (finished, idle, may close at any time), Datasec/NexusAI-N223 (another project). All may run beside you, and so may an OXPd records seat (Datasec/OXPd2-R431). <lane> absent; heavy-slots 2.
- (S4) Q-ANSWERS (Q-1 to Q-5): Q-1 default: D1's four lines, Tuesday's words, not the product owner's. Q-2 default. Q-3 default. Q-4 default: start now; Tuesday lands X309 first. Q-5 default.
- (S5) MODEL-AND-LEVEL (model id, routing row, level; both variables inside the quotes; port block none): claude-opus-5-5, routing row C2 and the project's CLAUDE.md line 7, level opus; both variables inside the quotes; port block none.
- (S6) HARD-STOP (absolute latest start; READY; push by; hard stop): latest start 08:30; push by Step 0 + 140 minutes; READY by Step 0 + 170 minutes; HARD STOP Mon 2026-12-07 12:00 AEDT.
- (S7) HEAVY-SHA (the sha256 of `<src>/heavy.py`): df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28

**Launch (Tuesday), after the Stamp, only when a heavy slot is free, level and account inside the quotes:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X313 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2727A_SEAT-X313_oxpd2-signin-again-page-no-loop.md'"`. **"Launched" means BOTH within 5 minutes of the waiter's exit: the pane shows the seat's statusline AND the STATUS file exists.** **Your commission is THIS file (read-only);** Step 0 copies it unchanged.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s459 07:38
