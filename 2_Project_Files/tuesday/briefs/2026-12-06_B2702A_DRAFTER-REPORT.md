STARTABLE: YES, once Tuesday answers Q-S1 (order with X298), Q-S2 (the trigger) and Q-S3 (panel-only sign-in) in words at S4. No product-owner card blocks the first lane: his 09:14 ruling (b, with its note) already decides that the app's own Microsoft start is built and fires on open.
DESIGN NOTE: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2702_SIGNIN-ON-APP-OPEN_DESIGN.md` (about 24 KB).
KIT: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2702A_SEAT-X299_oxpd2-signin-on-app-open.md`, 59743 B; sidecar `.measured`, 37252 B.
MAIN: `5ba45756fabadd0c7a90c87860b88cab49102cb2`, 7 of 7 check-runs `completed success`, open PRs 0 (GET 09:16 and 09:25). Push run 47570784514: total 5196, rules 1132, unit 162/162.
READ LIST: about 191 KB = the kit (59602 B at drafting) + 131402 B (items 2 to 8, `readlist.txt`). Under 200 KB.
stamp_check: `--selftest` printed `selftest: OK`; `stamp_check <kit>` rc 0, `164 claims, 164 measured, 0 not measured`.

# Drafter report B2702A (commission B2702; Tuesday s445, 2026-12-06)

- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s445/d2702a/` (`src/` = BASE tarball; `seat-tools/`; `tools/disjoint2702a.py`, `tools/fill_sidecar.py`; `proto/`; `facts.txt`, `readlist.txt`, `disjoint.txt`, `tree.txt`, the push run log).
- **First `date`:** `Sun  6 Dec 2026 09:16:28 AEDT`.
- **Seat id X299 is free:** `ls briefs | /usr/bin/grep -c -i X299` printed 0, and the X297 control printed 2. X298 also printed 0, because B2701A was not yet written. No target existed.

## Differences from the commission (these come first)
1. **The owned paths cannot be disjoint from B2701's PART B by FILE.**
   - Any server-side start needs `ServerHost.cs` (a registration line and the callback's map line).
   - The button's POST is handled in `PanelRoutes.EntryAsync`, and `Server/README.md` documents that route.
   - All three files are in the sweep's OXHR2 set. `disjoint2702a.py` (the sweep's program, imported unchanged) printed `SIGN1 vs OXHR2 overlap 3` and `overlap 0` against every other set. Both controls returned True.
   - The kit therefore uses a **line-level partition**:
     - `EntryAsync` only in `PanelRoutes.cs`;
     - two named lines in `ServerHost.cs`;
     - three frozen spots in the README.
   - Everything else goes in two NEW files: `Server/Oxpd1/PanelSignIn.cs` (no lane owns `Server/Oxpd1`) and `ST/SignInOnOpenCellTests.cs` (not a `Panel*` file).
   - The landing order is **Q-S1 (STOP-class)**. B2701A's kit needs the matching exception at its stamp: "a landing of X299 inside its partition is not a STOP".
2. **No `Panel/Hub/**` change in lane 1.**
   - A GET (the entry page, the stub) carries no printer id, so a sign-in started from it cannot be bound to a printer.
   - The stub and the entry page are lane 2, after X298 lands. Lane 2 is where `PanelEntryPageCellTests.cs` (cell E03, OXHR2's file) changes.
   - A button that posts the device never reaches them, so owed item 384's "this screen won't be required" holds for such a button.
3. **"K6" is not a label in the design documents** (0 bare tokens in 02, 03 and 05).
   - It is the live-board card behind C-98: his tap of 2026-11-27 allowing an agent to point the M577's sign-in at our server during test runs (`CL:1380`).
   - The mapping comes from B2545 line 55 ("K6/K7 are already ruled (CL:1392)"). It is DERIVED, and the design note says so.
4. **A cookie risk the earlier diagnosis did not name.**
   - The panel cookie is `SameSite=Strict` (`PanelRoutes.cs:58`).
   - A `303` that continues Microsoft's cross-site redirect may not carry a Strict cookie in a browser that counts the whole redirect chain.
   - So the callback answers `200` with a fixed continue page (Q-S4). This is DERIVED from the cookie rules; the M577's behaviour is UNMEASURED.
5. **Entra's start table is shared with the agent path.** `EntraOptions.MaxPending` is 64 (`EntraOptions.cs:77`). A flood of panel starts could starve the printer's own sign-in, so the panel table holds at most 32, with 6 starts per caller per 60 s (the agent route's own numbers).

## BLUF
- **The design:**
  - **(A) The printer's own sign-in is the true mirror of Workpath.** A button set on the printer to require sign-in makes the printer run our agent before the app opens (HP, `oxpd-security-model-overview.md:222`). A card tap reaches the same agent path. This needs a printer session, and later card wiring.
  - **(B) The app's own start, option b, is the first build.** `POST /panel/entry` with no token, or an empty one, for a device the table holds, answers **302 to Microsoft at once**, with a binder cookie. The one registered callback address dispatches: a panel state goes to a new branch (binder check, one redemption, broker sign-in for 330 s, panel session, continue page to `/panel/apps`); everything else goes to the landed agent callback, unchanged.
- **The kit:**
  - Five paths: 3 M, 2 A.
  - Three frozen README edits. The drafter's prototype gave `OLD-count 1` three times and numstat `13 2`, and `words.py` printed `WORDS: clean`.
  - The C# is the seat's, to D1 to D6.
  - 11 cells, 21 cases (SO01 to SO11), on the landed `SignInRig` plus one configured device.
  - 9 mutants.
  - Hosted totals go 5196 to 5217, rules 1132 to 1134.
  - Opus C2, ONE G1 gate, round 1 of 2.
- **The printer-shaped test:**
  - SO01 and SO02 POST the button's expanded form with no `OXPd.*` header and no cookie.
  - They follow each `Location` as a browser does.
  - The fake Microsoft answers the callback, which is sent with the binder cookie the server set.
  - The cell then follows the continue page's link to the launcher (200).

## Facts re-measured (instrument; control)
- **The tree:**
  - Tarball 1132 files; 0 certificate or key names in its listing.
  - `tree.txt` 1132 lines.
- **The routes and members at BASE:**
  - Entry: `PanelRoutes.cs:68`, `:89`-`:91`, `:93`, `:58`, `:623` (private `SessionOf`), `:777` (`One`: one value only).
  - Devices and sessions: `PanelDevices.cs:64`; `PanelSessions.cs:30`, `:33`, `:47`.
  - Host: `ServerHost.cs:103`, `:133`, `:195`, `:196`; its `#if` blocks are `:90`-`:100` and `:189`-`:192`.
  - Agent sign-in: `SignInRoutes.cs:35`, `:38`, `:44`, `:47`, `:110`-`:117`, `:207`, `:224`.
  - Redirect address: `LibraryWiring.cs:162`.
  - Entra: `EntraSignIn.cs:64`, `:122`, `:140`.
  - Broker: `ITokenBroker.cs:12`, `:33`.
- **New names:** `PanelSignInFull`, `PanelSignInFlow`, `PanelSignInRoutes`, `dssignin`, `nocode`, `twocodes` and `entrarefuses` are each 0 whole-word lines over src and tests. Control: `Oxpd1SignInFlow` is in 4 files.
- **Cell labels and files:**
  - Labels `Task SO[0-9]{2}_`: 0. Control: `Task S[0-9]{2}_`: 27.
  - `ls ST | grep -i signinonopen`: 0. Control: `signin`: 2.
- **Library code with no host route:**
  - Card and device-code code is library only: `SignInActor`, `ICardIdentityService`, `Oxpd1CheckedAccessoriesEndpoint` and `DeviceCode` are each in 0 Server files.
  - Control: `EntraSignIn` is in 5.
- **The Panel cells' device table:**
  - `PanelFakes.cs` names no `Suite:Devices` and no `PanelDevices` (0 lines). Control: `ServerHost.cs:133` names `PanelDevices`.
  - So `PanelCellTests.cs:64` `notoken` stays 400 under D2. This is DERIVED; the seat's Step 5 proves it.
- **Prior work (all MEASURED, cited in the design note §1):**
  - Analysis reports: A6:100, :236, :553; D1:92, :222; A11:90, :91; A1:244-248, :480; C1:102, :158, :160, :165.
  - HP documents: `oxpd-security-model-overview.md:199`, `:201`, `:222`, `:224`; browser spec `:565`, `:794`.
  - Clarifications: C-227 (`CL:2972`, `:2974`), C-282 (`:3532`), C-98 (`:1360`, `:1366`, `:1380`), C-321/322/323 (`:3906`, `:3914`, `:3922`).
  - Backlog: owed 382 `:2977`, 383 `:2984`, 384 `:2991`.
- **Machine:**
  - `heavy-slots` holds `2\n`. The only `tuesday|oxpd` pane is `%0 tuesday`; no OXPd pane is live.
  - `.tools` names for `x299|b2702`: 0 (control `x29`: 7).
  - `Briefs` names for `x299|b2702`: 0 (control `x291`: 5).
  - `matching-refs/heads/b2702a`: 0 (control `b26`: 36).
- **Seat tools:** six programs, copied with `cp -n` from `s440/d2686a/seat-tools/`; each sha256 equals kit B2686A's list (`heavy.py` `df9add82`).
- **The R427 records** (owed 382 to 384, C-321 to C-323) are present in the project's BACKLOG and CLARIFICATIONS. Items are cited by number.

## D-decisions (Tuesday's defaults, in the kit)
- D1: the start table (`PanelSignInFlow`: 32 starts, 10 minutes, the binder, one take per state).
- D2: the trigger, in `EntryAsync` only (no token, or one empty token, and a device the table holds).
- D3: one registration line and the callback's map.
- D4: the start (per-caller limit, 302, the Lax binder cookie for 600 s).
- D5: the callback dispatch and the panel branch (order, statuses, two cookies, the continue page).
- D6: what this lane does not change.

## Q-questions for Tuesday (8; STOP-class: Q-S1, Q-S2, Q-S3)
- **Q-S1 (STOP), order with X298:** default is to run beside it under the line partition. Alternatives: start after X298 lands, or X298 waits.
- **Q-S2 (STOP), the trigger:** default is no token or one empty token, and a table device. Alternatives: also a token the broker refuses, or also a GET.
- **Q-S3 (STOP), what it signs in:** default is the panel and the broker only. Alternative: hold the lane until the product owner answers design-note card 1.
- Q-S4: continue page versus 303.
- Q-S5: the binder cookie's settings.
- Q-S6: G1.
- Q-S7: names and window.
- Q-S8: records.

## Cards for the product owner (none blocks; listed in design note §5)
1. **App button sign-in, panel-only versus the printer's own.**
   - BLUF: the app button's own sign-in (lane 1) signs the apps in but not the printer's top bar; Workpath signs the printer in.
   - Options: (a) both, so the M577 session also tries "button requires sign-in" (recommended); (b) only the printer setting; (c) only the button's start.
   - Default (a).
2. **Screen time-outs (owed 383),** after a printer session measures what a page can hold.

## Chain inputs (every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch; S7; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | README at BASE; the seat's texts program | Step 1 |
| 4 | texts applied; built BASE; empty `keep-compile`; `mutants_x299.json` written here before `--list` | Steps 3, 1 |
| 5 | compiled tree | Step 4 |
| 6 | green tree; json; `keep` made here | Steps 5, 4 |
| 7 | tree after the mutants | Step 6 |
| 8 | staged tree; `words.py`; message file | Steps 7, 1 |
| 9 | commit; `origin/main`; `hosted3.py`; S2 | Steps 8, 1; stamp |

## UNMEASURED / PREDICTED / NEVER RUN
- **No C# exists.** Nothing was compiled, built, tested or mutated. Every count is PREDICTED, and the mutant red sets come from tracing.
- **At the M577:**
  - what `$AUTHUSER_OPAQUEAUTHNTOKEN$` expands to when nobody is signed in;
  - whether its browser follows a 302 to Microsoft, renders the page and keeps a Lax cookie, and whether it honours SameSite at all;
  - whether it offers "require sign-in" on an OXPd top-level button with our agent as the method;
  - whether a card reader is connected.
- **The seat window fit is DERIVED.** It is about half of X291's lane: 2 new files, 3 small edits, 21 cases. The kit keeps the 70/75 band and the handover form.
- **RELAYED:** dotnet 10.0.404, gitleaks 8.30.1, `TreatWarningsAsErrors`, and `CLAUDE.md:7`, each from kit B2686A.
- **Not read:** commission B2701A's kit (not written yet). The line-level partition rests on B2701's STOP sentence, which excludes `MicrosoftPageAsync`, the entry page and `Panel/Hub/**`. It names neither `EntryAsync` nor the callback map line: Tuesday sets both at the two stamps (Q-S1).

## Outside the fences: disclosure
- **Writes:** only the design note, the kit, its sidecar, this report, and scratch under `<d>`.
  - Two small in-place corrections to my own design note, using a temp file and `os.replace`.
- **Hooks:** one refused command (a zsh `=====` separator); it did not run.
- **Reads:**
  - GitHub, with `gh api -X GET` and `gh run view --log` (a GET) under OXPd's `GH_CONFIG_DIR`.
  - The project's BACKLOG, CLARIFICATIONS, design and analysis files, read only.
  - Four HP OXPd 1.x documents in `Source_Documents/.../Docs/`, read by grep/sed only. No key or certificate folder was opened, listed or hashed.
  - `tmux list-panes` once, and `heavy-slots`.
- **`stamp_check.py --selftest`** writes its own cases under the system temp folder (the tool's behaviour). I wrote nothing to `/tmp`.
- **Not done:** no `cd`, no `decision_queue.sh`, no Jira call, no build, test, az, ssh or docker. No write in `<project>`.

LAST READ: Sun  6 Dec 2026 09:34:02 AEDT
