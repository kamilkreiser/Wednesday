STARTABLE: yes — all four owed items (322, 327, 328, 329) are open at BASE 589f8a12 and closable by text only; ONE half is held by default (322's refusal text is a string literal, Q-A1)

# DRAFTER REPORT B2617A (lane A, seat X260; Tuesday s400)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2617A_SEAT-X260_oxpd2-text-owed-322-327-328-329.md`, **57385 bytes, 238 lines** (`wc -c`, `wc -l`), 9 Stamp slots of four underscores (S1 to S8 and the last line). Sidecar `.measured` beside it: 111 claims, 111 measured, `stamp_check.py <kit>` rc 0 (07:33). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s400/d2617a/` (`<d>`). Reading total for the seat: about 190 KB (the kit 57, the project's CLAUDE.md 12, the eleven files 67 counting one scanner copy, the two edits files 10, kit X216's named sections and the source excerpts about 45; DERIVED from `wc -c`).

## BLUF
- BASE = origin `main` `589f8a12871e5c27be3de77cfe63af3d2067d8e4` (my GET at 07:14 and 07:33 equals Tuesday's RELAYED value); 0 open pull requests (07:14, 07:28); BASE's push run 47405610484 read whole by `hosted3.py` (read only): PASS, total 4948 both legs, skipped 4/21, rules 1122, unit and floor 159, guards 48/49.
- ONE commit, 10 modified files (11 under Q-A1 `include`), 46 lines added and 30 removed (47/31), no test, no code line (but Q-A1's one literal). The edits are FROZEN in `edits_x260.json` (17 rows) and `edits_x260_q1.json` (1 row), applied over BASE copies by `apply_x260.py` (17 of 17; 1 of 1). `checks_x260.py` (K1 property, K2 AFTER sha256, K3 the census of 23/24 OLD sentences, K4 ASCII, K5 B-number/seat id, K6 every `.cs` change a comment, K7 widths) ran 7 of 7 PASS over my staged prototype in both forms; `--control` 8 of 8 FIRED in both forms. The project's `words.py` is clean over the 47 added lines and both frozen commit subjects.
- Gate tier G2 (the commission's; text only). Lock: one heavy slot for 1 locked restore, 1 build and the 5 test executables the touched files sit in; no whole-solution run, no publish, no mutant (the commission's "light" lock).

## Each item, re-measured at BASE (over the tarball of 589f8a12; the row text treated as a claim)
- **322 OPEN, half HELD by default.** `IppJobStatusUpdate.cs:9` "each a keyword" (1); `IppRequestBuilder.cs:168` `"a reason of the update is not a keyword"` (1), against `IsReason` `:292`-`:293` and the summary `:142`-`:144`. The parameter text is a doc comment (built, E1). The refusal text is a string literal, which the commission's list ("READMEs, doc comments and comments only") does not cover: HELD unless Q-A1 `include` (frozen row E2 ready; no test reads its message: `not a keyword` 3 lines tree-wide, 0 under `tests/`).
- **327 OPEN.** `ServerHost.cs:205`-`:211` map the GET read pages of SharePoint (sites, libraries, folder), Teams (joined, channels), Mailflow (inbox, message); no host code maps `TeamsPaths.Scan`, `MailflowPaths.Compose` or `SharePointPaths.Scan`. The handle table is built (`PanelSessions.cs:244`, `:274`, `:338`-`:339`). The row's lines (Teams `:5`, Mailflow `:5`, `:63`, SharePoint `:5`, `:70`, module README `:84`-`:86`) all still say the opposite. **Same claim found outside the row's lines, in the same files:** Teams `:34` ("The host runs them": no Teams upload or post call in the server), Teams `:54`, module README `:6`-`:7` ("it serves no SharePoint, Teams, Mailflow or States page yet"). **And in the module's Not built sentence, three more false clauses:** "The sign-in prompt page" (served: `ServerHost.cs:196`-`:197`, `PanelRoutes.cs:786`), "the Universal Print pages" and "the scan settings ... print options" (drawn under `Apps/UniversalPrint/` and `Apps/Common/Options/`, unrouted). The kit corrects all of these (Q-A2).
- **328 OPEN.** The four panel copies (Panel, Hub, Common, UniversalPrint test projects) are byte-equal (`af120ffc...`), lines 8-9 say "ahead ... by div"; the four app copies (`b550681f...`) hold div; the two forms differ in lines 8-9 and 18 only (`diff`). New text keeps the four equal (`289e2dd2...`).
- **329 OPEN.** README `:129` "when both are listed the find refuses" against `FindAsync` (`PrintJobSender.cs:34` list order, `:159` loop, `:180` return at the first list with a match) and `Match` (`:359`, refuses two in ONE answer); `:5` "the Limits below name what it does not" against `:176` naming only `SendReconciledAsync` and `Sweep`; `TrackAsync`, `FindJobAsync`, `SendReconciledAsync`, `.Sweep(` each 0 calls under `src/` outside the Jobs library (control `.SendAsync(` 43 lines). Both of the row's options built (Q-A3).

## OWNS intersection
`disjoint_a.py` over BASE's 1122 tree paths (`<d>/partition.txt`): the 11 owned paths, all in the tree; against kit D of B2600 (3 files) 0; against X239's 3 files 0; X238 holds no repository path (sweep B2580 :50, RELAYED); B2604 lane A (R404) writes records files and Jira only: 0. Control fires. **Live panes at the report** (`tmux list-panes -a`, 07:24): the coordinator pane and two shells; **no OXPd pane, so nothing to intersect.** Open pull requests 0 (07:28).

## D-decisions (in the kit)
D1 E1 builds the parameter text; E2 held (Q-A1). D2 the whole claim in the owned files, not only the row's lines (Q-A2). D3 the four panel scanner copies change together and stay equal; the app copies stay (their sentence is true, gate B2614 I3). D4 both of 329's options. Widths: added README lines at most 120 (Jobs 118), added comment lines at most 120; E2's literal is 141, under the 144 the same file holds at BASE.

## Q-questions for Tuesday (each with its default)
- **Q-A1 (STOP-CLASS):** the refusal text at `IppRequestBuilder.cs:168` — default **`held`** (a string literal is not a README, doc comment or comment; 322's refusal half stays open). Alternative `include` (apply `edits_x260_q1.json`, `checks_x260.py --q1`, the second subject; no test reads that message).
- **Q-A2:** scope inside the owned files — default **correct the same claim where it also stands** (Teams `:34`, `:54`; module `:6`-`:7`) **and drop the module's other false Not built clauses**. Alternative: only the row's lines (leaves a sibling sentence saying the opposite).
- **Q-A3:** 329's options — default **both** (line 5 drops the pointer; the Limits add `TrackAsync` and `FindJobAsync`). Alternative: one.
- **Q-A4:** seen, not owned — default **out of this lane, to the records lane as new owed items**: the Hub README's "The host (not built yet)" (`Hub/README.md:5`, `:28`-`:29`) and its Not built "The host routes" (`:50`) while H1 is served; the module README's Pages list names no Hub, Common or Universal Print folder; the SharePoint text `AllSites` (relayed in row 327) is a code change. Alternative: widen to the Hub README.
- **Q-A5:** gate — default **ONE G2** (the commission's tier). Alternative G3, no gate (routing row G3 "comment corrections").
- **Q-A6:** window — default **READY at Step 0 + 90, push by Step 0 + 75**.
- **Q-A7:** names — default **`X260`, `b2617a-x260`, branch `b2617a/x260-text-owed-322-327-328-329`, pane `Datasec/OXPd2-X260`**.
- **Q-A8 (STOP-CLASS):** reds — default **every red in the five local executables is a STOP, and every hosted red (classes 247 and 204 named by signature) is a STOP**.

## Chain inputs (each produced by an earlier step or present at BASE)
Step 0: the kit and Stamp S1-S8 (Tuesday). Step 1: `<src>`, heavy.py (S8), the origin, S2's numbers. Step 2: the clone's files. Step 3: the edits files and apply tool (copied in Step 1), `run_step.py`, gitleaks (machine, `/opt/homebrew/bin/gitleaks` 8.30.1). Step 4: Step 3's tree. Step 5: Step 4's green tree. Step 6: the staged tree, `checks_x260.py`, `words.py`, the message file. Step 7: the commit, origin/main, `hosted3.py`, S2. No step needs a later step's file.

## UNMEASURED / NEVER RUN
- Nothing was compiled or tested by me (no lock held, no clone with a key). The C# doc comment and the Q-A1 literal compile only at the seat's build; no project sets `GenerateDocumentationFile` (read in the props and two csproj files), so the doc XML is not checked by the compiler.
- `Datasec.Suite.UniversalPrint.Tests`' total (it has 4 MemberData/ClassData lines); the four panel totals (168, 43, 61, 65) are DERIVED from the indented census, never run.
- `run_step.py` (the secret-scan planted control and working-tree scan), `clone.py`, `heavy.py`, `hosted3.py --wait`, the checks over the seat's real staged tree: NEVER RUN by me.
- The local time of each heavy job.

## Outside-the-fences disclosure
- I downloaded BASE's tarball by `gh api -X GET .../tarball/<sha>` into my scratch (2.6 MB; 0 paths matching a key or `Source_Documents` folder in the tree listing first) and ran `hosted3.py` without `--wait` over BASE (GET reads of check runs and job logs only, logs saved under `<d>/hosted/`).
- I made two scratch git repositories (`<d>/proto`, `<d>/protoq`; no remote) to stage the prototype diffs, and committed their base snapshot with a throwaway `-c user.name/user.email` identity there only (never in a project repository).
- No write in any project folder, no Jira, no message, no card. Hooks refused three of my commands, none of which ran: an `rm -rf` of two not-yet-existing scratch paths (the same command also held a `(cd / && tar ...)` subshell); a `git init` of my scratch repository written through a variable path (re-run with the literal scratch path); an `echo ======` separator.
- I used one `tmux list-panes -a` read for the pane census.

LAST READ: Sat  5 Dec 2026 07:33:36 AEDT
