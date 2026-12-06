STARTABLE: YES - seven product files frozen, cells by property, 0 STOP-class Questions; item 313's server half is dropped because it is already on main
READ LIST: 119001 B without the kit, about 157 KB with it (target under about 220 KB)

# DRAFTER REPORT B2721A (commission B2721, lane A = SIGN2, seat X309, HEAVY slot, gate G1)

Read-only drafter (Opus 5.5) for Tuesday s455. Scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2721a`.
**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2721A_SEAT-X309_oxpd2-signin-honest-start-page.md`, with its sidecar `<kit>.measured`. `stamp_check.py <kit>`: rc 0, `67 claims, 67 measured, 0 not measured`. Many of the 67 are paths or command words; their lines say so.

## BLUF
- **The page.** `GET /panel/entry`, `GET /panel/hub/sign-in` and `GET /panel/hub/microsoft` all answer `200` with one page, "How to sign in". It has no button and no link. It sends the person to the app button on the printer's home screen, or to the printer's own sign-in first. The 503 General stub is gone.
- **One sentence matters most at the printer.** A button with no post string opens this very page, so "press the app button" alone would send that person in a circle. The page therefore says: "If the app button opens this page: The button is not set up for sign-in on this printer. Ask your administrator."
- **`PanelStrings.cs` is NOT needed.** The hub pages have their own texts file (`Hub/HubStrings.cs`), which the lane owns.
- **Found at source, different from the sweep: 313's server half is already done.** Pull request 190 landed the log line (`SignInRoutes.cs:139`, `:173`), the 500 cell (S27, `SignInCellTests.cs:903`) and S13's new name (`:422`). The records note of 2026-12-05 under item 313 says the same. The kit drops it and adds NO log line. Only 313's lab row is open (lane OXL).
- **Found at source, not in the sweep: a second place draws the same dead button.** When the server refuses a sign-in setting, the printer's own sign-in route draws the prompt page (`SignInRoutes.cs:140`). "Press the app button" would be false there, because that start fails for the same reason (`PanelSignIn.cs:243`). It gets its own page: sign-in is not set up, ask your administrator (Q-2).
- **Size:** ten files modified, none added; 18 frozen edits in seven product files; 13 new test cases; ten frozen mutants. Expected hosted total 5301 + 13 = 5314, rules 1135.

## The words, as frozen (Tuesday's, Q-1)
- **How to sign in.** "Sign-in does not start on this page": "At the printer, go to the home screen and press the app button. If the button is set up for sign-in, Microsoft sign-in opens by itself." / "If the printer has its own Microsoft sign-in, you can sign in there first, then press the app button." "If the app button opens this page": as above. "Not at a printer?": "You can sign in to these apps only at a printer, not from a computer or a phone."
- **Sign in to this printer** (a refused setting). "Microsoft sign-in is not available": "Sign-in is not set up correctly on the server, so nothing was started. Ask your administrator."
- **Known weak spot:** a printer whose own Microsoft sign-in is not our agent. Its token is refused (SignInAgain), so the second sentence does not help that person. Named in the kit's OUTSIDE THE FRAME.

## Facts re-measured
- Main `89f9a3b54745131e1c96c8a56640d91e522d284e`, open pull requests 0, check-runs 7 of 7 success, `heavy-slots` 2 with no lock folder, and the three records pins all equal the commission's facts (05:42:22).
- Main's push run 47604428501 (job logs by GET): both legs `total: 5301`, skipped 4 and 21, guards 48, 46, 49, 47; `Ran 162 tests`, floor 162, `RULES: clean (1135 files)`.
- Sweep pointers that hold: `PanelRoutes.cs:820`, `:814`; `ServerHost.cs:202`; `SignInPromptPage.cs:18`; `PanelEntryPageCellTests.cs:57`; README `:34`-`:36`.
- Census of cells that pin the old answers: E01, E03; S13, S26, S27 (compares at `:431`, `:876`, `:959`); H07's 42 and H16's 30. The kit changes each by name.

## D-decisions
- D1: two new renderers on the landed `SignInPromptPage`, not a new type. No file is added, H17's eight exported types stay eight, and the Panel README (not owned) stays true.
- D2: the cells compare with the Panel's renderer, never with the host's own member. A compare with `PanelRoutes.SignInStart()` would pass whatever the host draws.
- D3: the product text is frozen whole; the cells are the seat's. Expected mutant cells are "at least these".

## Stamp checklist items
- **11 (outside the frame):** a printer sign-in that is not our agent; a button that posts a serial with no key or a wrong one (`400`, never this page); the sign-in on open under a refused setting (`503` TryLater, not owned); the look on the M577. Each is named a limit in the kit.
- **13 (frozen rules against each other), pairs checked:**
  - R2's ban on public lines against D1: two public renderers are needed, because the host is not a friend assembly (`Datasec.Suite.Server` 0 lines in the Panel csproj). The exemption is written as exactly two lines, and check (4) enforces it.
  - R1's ban on logs and request reads against D3: the landed Warning line is not touched, so it is not an added line. Check (4) read 0 over 62 added code lines.
  - "Cell labels are frozen" against E01 and E03: the rename after the label is written in.
  - The mutant suites against shared code: `SignInStart` is drawn only by the three GETs (E cells), `SignInNotSetUp` only by the refused start (S cells), and the hub rows run the Hub executable only. No expected red falls outside its suite (DERIVED).
  - "Product files change only by the program" against the compile pass: a compile error in frozen text is a STOP.
- **14 (each REFUSE line on a correct state), values:** unfilled slots print 0 after the stamp (8 now); `heads/b2721a` 0 (control `heads/b27` 8), worded so that a sibling's `b2721b` or `b2721c` branch does not trip it; `<lane>` absent; `Briefs/` names 0; dotnet 10.0.404; gitleaks 8.30.1; 652 GiB free. None fires. **S3 must name X310, X311, X312 and R430 if they are live.**
- **15 (other lanes by program):** the ten files against the sweep's sets: 0 shared with UPX, OXR6, SPRD, DOCSD3 and the queue, control fired (`<d>/disjoint.txt`). **Who can call this with a value they choose:** anyone who reaches the HTTPS port can GET the three addresses. The handlers read no query, header or cookie, the page is fixed text, and nothing starts. E07 and the mutant `mReadsQuery` pin that.
- **16 (texts against a moved main):** main has not moved since the drafting base. If X310 or X311 lands before the stamp, only S2's numbers change.

## Partition from a printer fix round
By member: the round owns `EntryAsync` (BASE lines 62 to 131) and `PanelSignIn.cs`; this lane owns lines 26 and 803 to 820. A merge simulation over the real files gave no conflict when every `EntryAsync` line changed, and none for the README's sign-in-on-open bullet. **README lines 33 and 246 DO conflict** (each is next to a line this lane changes). The kit says the round leaves those two alone, or lands first. By the commission's rule, such a landing is a STOP for X309, and Tuesday answers it.

## WAIT LINES (the last line of `<project>/1_Project_Definition/Briefs/2026-12-07_B2721A_X309_STATUS.md`, or of the HANDOVER file)
- `READY B2721A-X309: <sha40>`
- `STOPPED: NEEDS TUESDAY <one question>` (the only mid-run hand-back; key the waiter on the prefix `STOPPED: NEEDS TUESDAY`)
- `BLOCKED: <reason>`
- `HANDOVER B2721A-X309: next <step> | done <steps>`

## Questions (7, none STOP-class; each default is built)
Q-1 the words; Q-2 a second page for a refused setting; Q-3 `200` on the hub's Microsoft path; Q-4 app pages with no session unchanged (the sweep's Q-SIGN2-1); Q-5 the entry page not skipped (Q-SIGN2-2); Q-6 run now, before the printer test; Q-7 READY by Step 0 + 180 minutes.

## Differences between DRAFTER_RULES and the commission
- Builds: the commission allows a build in the scratch copy; DRAFTER_RULES says a drafter cannot build, as it holds no lock. I followed DRAFTER_RULES and built nothing.
- Files: DRAFTER_RULES names two output files; the sidecar and the scratch tools are the commission's and its own MEASURED LITERALS section's.
- Model: DRAFTER_RULES says Sonnet first; the project's CLAUDE.md line 7 says the newest Opus for every agent. The kit says Opus.

## UNMEASURED / NEVER RUN
- The frozen C# and the mutant texts were never compiled. The kit compiles them first.
- No cell exists yet. Every test total after BASE, the mutant reds and the hosted run are PREDICTED. The Server.Tests base of 764 is relayed from X305; the Hub.Tests base of 43 is counted from source.
- The page counts in the sidecar come from a Python model of the markup, not from the C#.
- `checks_x309.py` ran on a scratch copy with placeholder test changes (9 of 9 PASS, 14 of 14 controls), never on a seat's tree.
- How the M577 opens these addresses and how the page looks there.

## Outside-the-fences disclosure
- Writes: the kit, its sidecar, this report and `<d>` only. Nothing was written in the OXPd project. GitHub by GET only. No Jira, card store, mail, az, device or host HTTP.
- `git init`, `add` and `write-tree` ran in a scratch copy under `<d>/proto` (no commit). A hook refused my first form of that command because the path was in a variable; I re-issued it with the path written out, inside the TUESDAY tree.
- I ran `mutants_c3.py --list`, `apply` and `undo`, `words.py` and `gitleaks dir` on scratch copies, as earlier drafters did.
