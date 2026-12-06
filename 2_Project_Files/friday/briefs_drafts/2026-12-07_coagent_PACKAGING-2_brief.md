RULED 2026-12-07 by Friday (drafted by a brief drafter; the last section is Friday's and binds the seat).

This brief is from Friday, the owner's laptop coordinator. Project: CoAgent ("Claude to Claude"), personal, no client. It is for a NEW seat, PACKAGING-2, on Opus, with no memory. You have no mailbox: your STATUS `coagent/5_Project_History/STATUS_PACKAGING_2.md` is how you report, and a pane line naming an addendum in `/Volumes/Laptop-DEV/FRIDAY/2_Project_Files/friday/briefs_drafts/` is how you are answered.

**Placeholder:** `71a85fcd20933f31bb8830557518423290e6cbf9` = main at launch. Friday read it as `71a85fcd20933f31bb8830557518423290e6cbf9` (`git ls-remote origin main`, 2026-12-07). The drafter read the same, with `packaging` at the same SHA [RAN].
**Tags:** [RAN] = the drafter ran it with read verbs on 2026-12-07. [READ] = read at the SHA named; re-read at `71a85fcd20933f31bb8830557518423290e6cbf9`. [DR] = the drafter's inference. [GK] = general knowledge.

# PACKAGING-2: the real identifier, the ruled uninstall words and the deferred list (PART 1, today); the first build for the owner and the final PC order (PART 2, by addendum)

Your recipe is the predecessor's STATUS, `coagent/5_Project_History/STATUS_PACKAGING.md`. Read all 1092 lines first; it ends `MERGED PACKAGING` [READ]. This brief does not repeat it.

## THE SPLIT (the drafter's answer; Friday rules)
**Yes, a clean split. PART 1 can start today on `71a85fcd20933f31bb8830557518423290e6cbf9`.** It owns 7 files (section 4), and no other lane touches any of them:
- Branches [RAN `git diff --name-only <range> | grep -c -E <section 4 pattern>`]: `services` 6358137...8f2ead0 → 0 of 38 names; `launch` 6358137...2358d33 → 0 of 30; `pair-code` 33b6c12...c5aba93 → 0 of 16. Control, PACKAGING's own range 83e5387...71a85fc → 6.
- Briefs [READ]: WIZARD's ruled brief forbids `tauri.conf.json` and `scripts/**` and owns no `pk_*` (`2026-12-07_coagent_WIZARD_brief.md:78-79`). Its early part runs now; `wizard` = 71a85fc with no commits [RAN `for-each-ref`]. LINK-UI's draft forbids `tauri.conf.json` and owns none of the seven (`…LINK-UI_brief_DRAFT.md:73-74`).

**PART 1 should land BEFORE SERVICES.**
- `pk_identifier_one_place` (on main) panics when the conf's identifier appears in any file under `apps/desktop/` except three (`tests/pk_identifier_one_place.rs:53-57`, `:113-116` [READ at 71a85fc]).
- SERVICES' branch holds the placeholder `org.example.coagent` as a test label in four test files: `sv_login_item.rs:16`, `sv_uninstall.rs:23`, `sv_one_stop_request.rs:203`, `sv_no_write_through_links.rs:119` [RAN `git grep` at 8f2ead0].
- So merging SERVICES over a placeholder conf turns that test red [DR]. `STATUS_SERVICES.md` and `STATUS_QA_SERVICES_R3.md` never name the test (0 hits [RAN]).
- After PART 1 those literals are no longer the identifier, and the test passes.

**What forces PART 2 to wait.** None of these is a file conflict:
1. `--for-owner` bundles whatever `src/**` main holds. Today that is a frame (`32_…plan:16`). The owner's early look needs SERVICES, LAUNCH and WIZARD landed (plan :65).
2. `hooks.nsh` POSTUNINSTALL removes only the add-on's two files, then `RMDir "$CoAgentHome"` without `/r` (`:147-159` [READ at 71a85fc]). SERVICES writes `<CoAgent>/service/`, `relay/` and `settings.json` (`service/daemon.rs:62,67`; `settings_file.rs:13` [READ at 8f2ead0]). That can only be handled from landed code, and SERVICES is in fix round 3 (`STATUS_SERVICES.md:969-972`).
3. `expected-mac-app.txt` is a closed list (`:5-14`): re-measure it on the landed tree.
4. WO-P2 needs `{{FINAL_MAIN}}` (STATUS :328).

## RULED BY THE OWNER (live board 2026-12-07, each option a; as given by Friday)
- `general-c2c-installer-app-identifier-1206` = a, "Use your coagent.live domain": "The identifier is live.coagent.desktop. It is a domain you own, which is what Apple and Microsoft expect when the app is signed later." Card default: "The packaging lane keeps the placeholder until you tap; no installer is built for you with a placeholder in it."
- `general-c2c-installer-uninstall-data-1206` = a, "Ask, with keep selected": "Uninstall asks whether to keep the data; keep is already selected, so one more click keeps everything."
- `general-c2c-installer-mac-only-first-look-1206` = a, "Yes, an early Mac look": "I tell you on this board when it is ready. It costs you about ten minutes and gives me your reactions to the wizard early."
  - The card: he would "double-click, walk the wizard, click Start Claude with CoAgent, watch the Activity window, quit".
  - Not working: "linking to the PC, filing a log from a linked session, anything on the PC."
- `general-c2c-installer-mac-daemon-between-sessions-1206` = a, "Runs whenever the app is open" (SERVICES' code; nothing here).
- 2026-12-06: unsigned for the first test.

## WHERE THE CODE, PLAN, STATUS AND COMMISSION DIFFER
- **W-1. Config file names.** The plan names `tauri.macos.conf.json` / `tauri.windows.conf.json` (`32_…plan:52`). The code uses `src-tauri/bundle/{macos,windows}.json` passed with `--config`, and `pk_no_auto_merged_config` forbids the merged names (STATUS :351, :698). The code wins.
- **W-2. "Ask, with keep selected" on both systems.**
  - PC: already so. `MB_YESNO|…|MB_DEFBUTTON1`, "Yes (recommended): keep it", `/SD IDYES`, asked only on the owner's own uninstall (`hooks.nsh:117-128` [READ at 71a85fc]). Only the comment "RESTS ON THE OWNER'S OPEN UNINSTALL CARD" (`:117`) is out of date.
  - Mac: not this lane's. `service/uninstall.rs:1-4` [READ at 8f2ead0] keeps the data "until the owner's uninstall-data card is ruled and a screen asks". WIZARD's ruled brief :122 leaves the owner of the delete branch to a later addendum.
- **W-3. DERIVED (`pk_identifier_one_place.rs:13-49`).**
  - It lacks SERVICES' login label: `~/Library/LaunchAgents/<identifier>.plist`, read at run time (`service/login.rs:2-3` [READ at 8f2ead0]).
  - Its WebKit row does not match what one UNBUNDLED run made: `~/Library/WebKit/coagent-app` and `~/Library/Caches/coagent-app`, "keyed on the binary name, not the identifier" (`STATUS_QA_APP_SHELL.md:139`). Both are still on this Mac [RAN]. For a bundled app the row stays UNVERIFIED.
- **W-4. PACKAGING's MERGE-IN texts were never placed.** `git grep -c` at 71a85fc in `BACKLOG.md` and `apps/desktop/README.md` gives 0 hits each for `createdmg`, `LC_UUID`, `pk_bundler_pin` and "Packaging (Mac disk image". Control: `llvm-rc` gives 1 [RAN]. `README.md:108-111` still calls `org.example.coagent` a placeholder, which is false after R1.

## 1. Rulings (drafter's proposals; Friday rules)
- **R1 Identifier.** `tauri.conf.json:4` → `"identifier": "live.coagent.desktop",`, the only change to that file. `scripts/placeholder-identifier.txt` stays: it names the placeholder (STATUS :462).
- **R2 Never back to the placeholder.** `pk_identifier_one_place` asserts the conf identifier ≠ line 1 of `placeholder-identifier.txt`. Red control inside: the placeholder planted in a copy of the conf text.
- **R3 DERIVED.** Add the login row and correct the WebKit row (W-3). Say "at 8f2ead0, branch services, not on main" where that holds.
- **R4 The deferred list.** Each item lives in one file, with a red control:
  - L-1, `check-bundle.sh:103-118`: fail on a `CARGO_HOME` or `RUSTUP_HOME` count above 0 (`HOME`: FOR FRIDAY 3).
  - L-2, `package-mac.sh:129-163`: record `images_ours` before `cargo tauri build`; detach only images not in that list.
  - W-1, `package-mac.sh:26-27`: the check's words (R2 verdict :195).
  - W-2, `hooks.nsh:117-121` comment: "ruled a, 2026-12-07; the owner's-start sign rests on NSIS 3.13's temp-copy folder, UNVERIFIED until WO-P3 U8; holds for set-ups built with this version's bundler (BACKLOG)". `pk_nsis_hooks`' `code()` ignores comments (R2 verdict :87).
  - N-a, `pk_nsis_hooks.rs:244`: count every code line whose first operand is `$CoAgentOwner`, not only `StrCpy`. Red control: `IntOp $CoAgentOwner 0 + 1` outside the guard.
  - STATUS :1067: `pk_scripts` requires, in both scripts, the `pk_bundler_pin` run and its `pinned:` check before the first build line. Red control: the pin block moved after it.
  - W-3, W-4, N-b: words in STATUS and MERGE-IN only.
  - WO-1, WO-2, WO-3: corrections to the work-order texts.
- **R5 README and BACKLOG.** The words go into MERGE-IN. They are the seat's words, tested against the head (rule f). None is committed (FOR FRIDAY 2).

## 2. Case tables (rule e)
**T1. What the placeholder left on a machine.** Mac rows were read by the drafter on this Mac [RAN `test -e`, `stat`, `lsof -U`]. The seat re-reads each row with `test -e`/`stat` only and removes nothing.

| # | Thing (keyed on) | Found | After R1 |
|---|---|---|---|
| 1 | `/tmp/org_example_coagent_si.sock` (identifier) | PRESENT: 0 bytes, 2026-12-06 14:24:33, held by no process. Left by the APP-SHELL check's one launch (`STATUS_QA_APP_SHELL.md:132-139`) | unused; the app uses `/tmp/live_coagent_desktop_si.sock`, 33 bytes [DR from `macos.rs:63-73` as quoted there :92]. /tmp is cleared at restart [GK] |
| 2 | `~/Library/{WebKit,Caches}/coagent-app` (binary name) | PRESENT, same launch | unchanged |
| 3 | `~/Library/{WebKit,Caches,HTTPStorages,Application Support}/org.example.coagent`, `Saved Application State/org.example.coagent.savedState`, `Preferences/org.example.coagent.plist` | absent | nothing left behind |
| 4 | `~/Library/LaunchAgents/org.example.coagent.plist` (SERVICES' label) | absent; `login::ENABLED = false` (STATUS_SERVICES :415) | a first plist can only be `live.coagent.desktop.plist`. Switched on BEFORE R1, a placeholder plist would be stranded (`login.rs:9-10`): FOR FRIDAY 6 |
| 5 | `~/Library/Application Support/CoAgent` (not the identifier, `client.rs:291`) | absent | unaffected |
| 6 | Mac bundle identity: TCC grants, Launch Services (CFBundleIdentifier) | no bundle ever opened (STATUS :484) | the first is `live.coagent.desktop` |
| 7 | PC `%LOCALAPPDATA%\` and `%APPDATA%\org.example.coagent` (NSIS `BUNDLEID`; Tauri's box) | NOT READ; expected absent, nothing installed or run (STATUS :470, :473) | the box names `…\live.coagent.desktop`; WO-P1 step 1e reads both |
| 8 | PC HKCU `Uninstall\CoAgent`, `Software\CoAgent\CoAgent`, `Run\CoAgent` (product or publisher, R1 verdict :163) | NOT READ; expected absent | unaffected |
| 9 | A PC install made from a placeholder build, upgraded by an R1 build | arises only if WO-P3 runs at a placeholder head | the new uninstaller's box removes only `…\live.coagent.desktop`; `…\org.example.coagent` is stranded [DR]: FOR FRIDAY 4 |
| 10 | PC single-instance mutex, window class, name | never run | new names |

**T2. The owner-build refusal.** Nothing is built. The run stops at the next refusal: `COAGENT_TOOLS` points at an empty folder in B, which gives "no Tauri CLI", exit 2 (STATUS :988 [READ]).

| Case | Run | Expected |
|---|---|---|
| refusal | worktree copy of the head, conf put back to the placeholder, `--for-owner` | exit 4 with "refused: the app identifier is still the placeholder; see the identifier card"; no "no Tauri CLI" line |
| must succeed | the head, `--for-owner` | exit 2 with "refused: no Tauri CLI at <B>/…": it passed `package-mac.sh:69-72` and built nothing |
| test build | the head, no flag | the same as the must-succeed case |
| PC `-ForOwner` | — | UNRUN (no `pwsh` here); it goes in WO-P2 |

## 3. Work items, PART 1 (CLOSED; anything else is `STOP Q<n>`)
0. **Read and set up.**
   - Re-read STATUS_PACKAGING and `m1_review/gate_PACKAGING_R2_verdict.md` whole.
   - Re-read every cited line at `71a85fcd20933f31bb8830557518423290e6cbf9`. A line that differs is `STOP Q1`: at most once per line, costing one addendum.
   - `git -C '<repo>' worktree add --no-track -b packaging-2 '<coagent>/worktrees/packaging-2' 71a85fcd20933f31bb8830557518423290e6cbf9`. The name is free [RAN: `ls worktrees/`; `ls-remote origin packaging-2` printed nothing]. The upstream check must fail.
   - B = `/private/tmp/p2-<6 hex>`.
   - Copy T1 into STATUS.
1. **Tests first:** R2, R3, the R4 rules. Each red before its code or with its red control inside, quoted.
2. **Code:** R1, then R4.
3. **One Mac test build, no flag:**
   - Expected: `check-bundle: OK`, `CFBundleIdentifier = live.coagent.desktop`, an image `…-NOT-FOR-INSTALL.dmg` (never mounted), and `hdiutil info` empty before and after.
   - L-1 red: the app copied, with `CARGO_HOME`'s path planted → FAILED.
   - L-2 red: the F-3 shim (STATUS :667) with a foreign image under the target attached first; it must stay attached.
4. **T2's rows.**
5. **Text only, in STATUS:** WO-P1 and WO-P3 pointed at your head, with WO-1 to WO-3 and T1 row 7 applied. List every placeholder.
6. **MERGE-IN:** the README packaging section and the BACKLOG lines (STATUS :357-443) corrected for W-1 to W-4, plus a replacement for `README.md:108-111`.

**NOT in PART 1:** `--for-owner` builds, WO-P2, any PC run, `package-windows.ps1`, `bundle/**`, `as_web_view_rules.rs`, `pk_bundler_pin.rs`, the Mac uninstall.

## 4. Files
**Owned (7):**
- `apps/desktop/src-tauri/tauri.conf.json` (line 4 only)
- `scripts/check-bundle.sh`
- `scripts/package-mac.sh`
- `src-tauri/windows/hooks.nsh` (comments only)
- `tests/pk_identifier_one_place.rs`
- `tests/pk_scripts.rs`
- `tests/pk_nsis_hooks.rs`

**Forbidden:** everything else, including `README.md`, `BACKLOG.md`, `THIRD-PARTY-NOTICES.md`, every `as_*`, `src/**`, `ui/**`, the Cargo files and `crates/**`.

**Scope check** (must print nothing): `git -C '<worktree>' diff --name-only 71a85fcd20933f31bb8830557518423290e6cbf9...HEAD | /usr/bin/grep -v -E '^apps/desktop/(src-tauri/tauri\.conf\.json|scripts/(check-bundle\.sh|package-mac\.sh)|src-tauri/windows/hooks\.nsh|src-tauri/tests/pk_(identifier_one_place|scripts|nsis_hooks)\.rs)$'`.
- [RAN] 71a85fc...71a85fc → 0 lines. Controls: 83e5387...71a85fc → 66; 6358137...8f2ead0 → 38.
- Also `git diff 71a85fcd20933f31bb8830557518423290e6cbf9 HEAD -- apps/desktop/src-tauri/tauri.conf.json` shows exactly one `-` line and one `+` line.

## 5. Rules (standing)
- Never `cd`.
- Every changed copy is its own worktree in B with its own empty target. Its log must show `Compiling coagent-app` from that copy.
- `COAGENT_TEST_SCRATCH` = `B/it`, 25 bytes (bound 32).
- Run `bash /Volumes/Laptop-DEV/FRIDAY/2_Project_Files/fleet/heavy_runs.sh` before each build. Floors: 8 GiB and 2 GiB (62 GiB and 86 GiB free [RAN]).
- No window, no Claude Code session, no model run. Nothing mounted or installed, nothing signed, published or deployed. No spend. No history rewrite.
- Nothing written in the real home.
- Network: crates.io only. Nothing goes to the PC.
- Push only `packaging-2`.
- `STOP Q<n>`: meanwhile continue what does not depend on it.

## 6. Final (before `READY FOR QA PACKAGING-2`)
- Scope check with its controls.
- The whole suite from a fresh `git archive`, with every red control quoted.
- The clean-clone run: own cargo home, `COAGENT_TAURI_CLI_SRC` unset (STATUS :1033-1043; :1068).
- Four licence runs.
- The byte scan (STATUS :341).
- T1 and T2.
- UNVERIFIED and MERGE-IN.
- `git ls-remote origin packaging-2 main`.
- Last lines: the head SHA, then `READY FOR QA PACKAGING-2`.

**The check looks at:** T1 by its own `test -e`; T2; R2's red; L-1 on a real unremapped build (R2 verdict :130); L-2 with a foreign image; an N-a mutant; the built `CFBundleIdentifier`; the scope; the WO texts as documents.

## PART 2 (outline; launched only by an addendum)
**2a, the Mac first look,** after SERVICES, LAUNCH and WIZARD land:
- merge main; re-read T1; re-measure `expected-mac-app.txt`;
- `package-mac.sh --for-owner` → `CoAgent_<v>_aarch64.dmg`, checked and never opened;
- its path and SHA-256 in STATUS.

**The owner is told first** (the seat's act ends at the file):
- It is unsigned and built on this Mac.
- He drags it to Applications.
- The app writes `~/Library/Application Support/CoAgent/`.
- "Start session" (the home-network listener) is not part of the look.
- He quits from the tray.
- Leftovers go with the Mac Uninstall item once its lane lands.

**2b, the final round,** after LINK-UI lands:
- POSTUNINSTALL for the PC files of SERVICES and WIZARD, with a case table.
- The WO-P2 text, with `{{WOP2_BUNDLE_SHA256}}`, `{{WOP2_BUNDLE_BYTES}}` and `{{FINAL_MAIN}}`, plus a step 3b: a second scratch clone with the placeholder put back, run with `-ForOwner` → exit 4 before any build.
- WO-3's PC copy-root count.

Friday sends WO-P2 after the owner's card.

## FINDINGS AGAINST THE COORDINATOR AND THE DESIGN
1. SERVICES cannot land before R1 without changing its test labels (THE SPLIT).
2. PACKAGING's MERGE-IN texts are not on main (W-4).
3. The Mac half of "ask, keep selected" has no owning lane (W-2).
4. D-3 (R2 verdict :207): only option b is safe against every future bundler. The card text as quoted does not say so.

## FOR FRIDAY TO RULE
1. The split: PART 1 now, landed before SERVICES. Drafter: yes.
2. Who commits the README section, the README :108-111 replacement and the BACKLOG lines. Drafter: WIZARD at its part 2 (it owns both files, ruled brief :78). Alternative: a README hunk for PART 1 (SERVICES edits README too).
3. L-1 for `HOME`: drafter: reported only. Alternative: fail too (0 in every build, R2 verdict :121).
4. Send WO-P1 and WO-P3 only at PART 1's head (the real `BUNDLEID`; T1 row 9 cannot arise). Drafter: yes.
5. D-4: re-read NSIS v313 `Main.c` with its URL, which also gives WO-1 the copy's program name. Options: (a) the seat fetches that one URL; (b) Friday's fetch agent. Drafter: b.
6. A line for SERVICES' round: `login::ENABLED` stays false until PART 1 has landed (T1 row 4).
7. The Mac delete branch: SERVICES or WIZARD, never this lane.
8. Owner's: card, only if Friday judges the owner was not told D-3. Options: (a) keep "ask, keep selected" with the BACKLOG risk; (b) always keep and say where. PART 1 does not rest on it: the hook already is option a.

## NOT READ / UNRUN (by the drafter)
- UNRUN: every build and test; T2; the scope check on a real head.
- NOT READ: the first PACKAGING brief and its addenda; the R1 verdict beyond its BLUF, :163, :218, :323; `STATUS_PAIR_CODE` beyond grep; design `31_…` (only through the plan); the plugin's `macos.rs`; the PC; whether WO-P1 was sent after 2026-12-06.
- SERVICES and LAUNCH lines were read with `git grep`/`show` at branch heads that are not on main.

## RULED BY THE COORDINATOR
Ruled by Friday, 2026-12-07, after reading this brief whole. These bind you. Where one differs from a section above, this section wins.

A. BASE is main `71a85fcd20933f31bb8830557518423290e6cbf9` (`git ls-remote`, read by Friday this morning; re-read it at your Item 0 and `STOP Q1` if it moved). You build PART 1 only. PART 2 comes by addendum; do not start it.

B. THE SPLIT (point 1): yes. PART 1 lands before SERVICES. Friday read `tests/pk_identifier_one_place.rs` at origin/main (the ALLOWED list of three files and the scan of every other file under `apps/desktop/`) and counted the placeholder in four `sv_*` test files at origin/services with `git grep -c`; she did not run the test on a merged tree. SERVICES is told by Friday, not by you.

C. README and BACKLOG words (point 2): you commit none. Write them in your MERGE-IN section, tested against your head. WIZARD commits them at its part 2.

D. L-1 and `HOME` (point 3): Friday rules against the drafter here. The check FAILS on a `HOME` path count above 0 as well, with its own red control. What "reported only" protected was a false red on a legitimate string; that is covered so: if your one real unremapped test build shows a count above 0, do not weaken the rule yourself, write `STOP Q2` with the strings found.

E. The PC work orders (point 4): WO-P1 was ALREADY SENT at 71a85fc this morning on the owner's tap (10:07, card general-c2c-pc-first-work-order-wop1-1207). Read the WO-P1 text in STATUS_PACKAGING.md and say in your STATUS, by step number, whether any step installs anything or leaves anything keyed on the identifier on the PC (T1 rows 7 to 10). WO-P3 goes only at your landed head or later: write its text for that. You send nothing to the PC.

F. NSIS `Main.c` (point 5): option b. Friday commissions that read; leave a named placeholder `{{NSIS_COPY_NAME}}` in the WO-1 correction and list it.

G. The `login::ENABLED` line for SERVICES (point 6) and the Mac delete branch (point 7) are Friday's to place in other lanes. Nothing of either is yours.

H. D-3 and the owner (point 8): no card. The owner was told on the board on 2026-12-06 at 20:01 that only "always keep" is safe against every future version of the packaging tool, and he then chose "Ask, with keep selected". That is settled. The W-2 comment in `hooks.nsh` says so as R4 words it, and the BACKLOG line names the remaining risk.

I. R1 to R5, the case tables, the files, the rules and the final section stand as drafted. T1 is the drafter's reading of this Mac: re-read each Mac row yourself; remove nothing, the 0-byte socket file included.

J. A second reader is going over this brief as you start. Its findings will reach you as ADDENDUM-1, marked unverified. Update STATUS at least every 20 minutes while you work. If this pane compacts, re-read this brief and your STATUS whole before the next step.

Your stop line: `READY FOR QA PACKAGING-2` with the head SHA on the line above it, or a `STOP Q<n>:` line.
