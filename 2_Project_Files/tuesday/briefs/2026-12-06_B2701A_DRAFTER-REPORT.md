STARTABLE: YES, once Tuesday answers Q-B1 (the split), Q-B2 (the dialog's path) and Q-B3 (the pull release) in words at S4. Kit B2701A (seat X298) is B1, the first part of lane OXHR2 PART B, which is SPLIT. It serves the pull dialog H5 on GET and POST of the landed `UniversalPrintPaths.Pull` over PART A's unwired job source, and folds in owed 380 (two pinning cells) and 381 (three texts). Ten paths (all M), 14 frozen text edits, the C# of four files is the seat's to frozen decisions, 23 cases, 9 product mutants, Opus C2, one G1 gate, one heavy slot.
SPLIT: YES, stated first. B1 = this kit. B2 (not drafted) = U3 and its confirmation POST and U4 (314); C4 to C6, C1 to C3 and C9 (324); the other States; 367's sweep; H5 after a sign-in.
MAIN: 5ba45756fabadd0c7a90c87860b88cab49102cb2 (PART A, pull request 210). Check-runs 7 of 7 success by GET at 09:04:34 and 09:18:43. Open PRs 0.
READ LIST: about 164 KB. That is the kit (60057 B) plus 104314 B of R2 to R10 by `readlist2701a.py`. It is under the commission's 200 KB. The kit is 60057 B and the sidecar 21857 B (110 claims).

# Drafter report B2701A (commission B2701; Tuesday s445, 2026-12-06)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2701A_SEAT-X298_oxpd2-up-pull-dialog-and-release-pins.md`. 243 lines, 0 non-ASCII bytes, 8 slots (S1 to S7 and the last line).
- **Sidecar:** `<kit>.measured`.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s445/d2701a/`. Seat tools are in `seat-tools/`.
- **Clock:** first `date` `Sun  6 Dec 2026 09:04:24 AEDT`.
- **Seat id X298 was free at drafting.** `ls briefs | grep -c -i x298` printed 0 at 09:07 (control X297 2), and a content scan of briefs for x298 found 0 files. B2701A names: 0 before writing. No target existed.

## Differences from the commission (read at source; these come first)
1. **PART B is SPLIT** (the commission's clause). My measure (DERIVED):
   - PART A had 2 routes, 12 paths, 29 cases, 7 mutants and a 187 KB read list. It took seat X291 to ctx 81% after Step 6 and needed resume B2695A (RELAYED).
   - PART B needs at least 12 routes with 4 POSTs, 13 more states and a sweep: about four times PART A.
   - B1 is about two thirds of PART A in code: 2 routes, 2 session members, 23 cases.
2. **H5 needs no new public path.** `UniversalPrintPaths` has `Pull` (a POST) and no GET path. B1 draws the dialog on the GET of that same path, the way the SharePoint scan has GET and POST on one path. The alternative is a new public constant in Panel (Q-B2).
3. **H5 after a sign-in is NOT in B1.** The sign-in path (`EntryAsync`'s 303 to the apps, `Hub/**`) is held by Tuesday's open card `datasec-oxpd-signin-path-1206`. The dialog is served on its own path only (Q-B2).
4. **Owed 381 asks to leave "the pull prompt's row as not built".** B1 serves the pull dialog, so T05 brings that row to the host too (Q-B6).
5. **367 is not actionable in B1, and probably not in B2.** The host has no `JobMap`: PART A's source is `IPanelHeldJobs`, and `JobMap` sits in `src/Datasec.Suite.UniversalPrint` (OXU3's, a STOP). A host sweep needs a real job source that owns a `JobMap`. My recommendation: move 367 to the lane that wires the real source.
6. **The sign-in lane shares three FILES with B1 but no hunk.**
   - The shared files are `PanelRoutes.cs`, `ServerHost.cs` and the Server README.
   - B1's lines: `PanelRoutes.cs:125`-`:126`; `ServerHost.cs` after `:220`; Server README `:12`-`:16`, `:54`, `:271`-`:272`, `:399`-`:401`, `:593`-`:595`.
   - The sign-in lane's lines: `PanelRoutes.cs:68` and `:797`-`:812`; Server README `:33` and `:235`.
   - Kit B2686A's old rule made any landing on a kit file a STOP. B1's SHARED FILES AND MAIN instead lets that lane land first: rebase, and STOP only on a conflict.
7. **Owed 380 and 381 are cited by number.** R427's STATUS ends `READY B2700A: 2fbbb71d...`. The live BACKLOG holds 380 at `:2963` and 381 at `:2970` (sha256 `5b95ace5...`).

## BLUF
- **Frozen texts:** `texts_x298.py` makes 14 edits in 6 files: `PanelRoutes.cs` T01, `UniversalPrintPaths.cs` T02 and T03, the UP README T04 to T06, the Server README T07 to T11, the Panel README T12 and T13, and the States README T14.
  - `proto` printed `GROUP texts: 14 edits in 6 files, 0 new files`. The control `apply` refuses with rc 1.
  - 51 added lines: non-ASCII 0, trailing spaces 0, ids 0, `oxpd2` 0. `words.py` printed `WORDS: clean (1 files)`.
- **The seat's C#:**
  - `PanelSessions` gets the pull set (`SetPull`, `TryTakePull`).
  - `UniversalPrintRoutes` gets `PullPromptAsync` and `PullAsync`, and PART A's release tail moves unchanged into `ReleaseTakenAsync`.
  - `ServerHost` gets two maps.
  - The cell file gets UP12 to UP24, added after UP11 with no `-` line.
- **Mutants (9):** `mKindCheck` and `mBelowZero` (FROZEN; each OLD counts 1 at BASE), plus seven pull rows.
- **Predicted:** hosted 5196 -> 5219, rules 1132 (no file added), unit and floor 162. Local Server.Tests 662 -> 685.

## Facts re-measured (instrument; control)
- **Main:** `5ba45756` by GET at 09:04:34 and 09:18:43, one parent `4671d457`. Check-runs 7 of 7 success. Open PRs 0. `matching-refs/heads/b2701a` 0 (control `heads/b26` 36).
- **The push run of BASE:** `47570784514`, attempt 1, success. Job logs by GET (`--allow-escape-sequences`):
  - linux and windows `total: 5196`, skipped 4 and 21;
  - guards 48/46 and 49/47;
  - `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.
- **Tarball:** 1132 files; key-path names 0.
- **BASE hashes:** 8 of THE FILES' BASE hashes equal seat X296's THE TWELVE AFTER hashes, so PART A landed byte for byte.
- **Censuses** (all in `facts.txt`):
  - `UniversalPrintPaths.Pull` in SV: 0 (control Held 2).
  - `SetPull|TakePull`: 0 (control `TryTakeRefs` 2).
  - Labels UP12-UP24: 0 (control UP01-UP11 11).
  - R1 names over `UniversalPrintRoutes.cs` at BASE: 0 (control over PanelRoutes 4 lines).
  - `Query[` lines in `UniversalPrintRoutes.cs`: 1.
- **Line pointers** (each by `grep -n` or `awk NR` at BASE):
  - `UniversalPrintRoutes.cs` `:118`, `:125`, `:140`, `:146`, `:173`, `:179`;
  - `PanelSessions.cs` `:27`, `:156`, `:320`, `:333`, `:374`;
  - `ServerHost.cs` `:137`, `:219`-`:220`;
  - `PanelRoutes.cs` `:116`-`:118`, `:125`-`:126`, `:797`-`:812`;
  - `PullPromptPage.cs:14`, `UniversalPrintViews.cs:59`-`:65`, `UniversalPrintPaths.cs:7`, `:22`-`:23`;
  - `PanelFakes.cs:438`, `:519`; UP README `:46`-`:49`.
- **Disjointness:** `disjoint2701a.py` (the sweep's tool re-run at 5ba45756 plus this kit's 10 paths) printed:
  - `pairs 78 overlapping 0`; `28 of 28`; `OXHR2 88 files`;
  - `KIT modified in tree 10 of 10`; `KIT inside the OXHR2 row 10 of 10`;
  - `KIT vs every other set of the sweep overlapping 0`; `KIT vs the Hub folder []`;
  - KIT vs the sign-in path by file: the 3 files above;
  - controls 4 True plus the sweep's 6.
- **Checks program:** `checks_x298.py` printed `CHECKS: 9 of 9 PASS, 14 of 14 controls fired` on a staged scratch copy of BASE (`write-tree` `ed9b47e2`, the texts applied, one comment line in each C# file). With a planted `public int X;` staged, it printed `CHECK (4) FAIL`.
- **Machine at 09:07:** `heavy-slots` reads `2\n`, no lock folder. Panes: `%0 tuesday` only named.
- **stamp_check:**
  - `--selftest` printed `selftest: OK`.
  - `stamp_check <kit>` rc 0: `110 claims, 110 measured, 0 not measured`.
  - 103 lines were filled by `tools/fill_sidecar.py` (a copy of B2686A's, with this corpus).
  - 7 lines were measured by hand: the `.tools` and `matching-refs` counts, the checks run, and the three PREDICTED tool lines marked NEVER RUN.

## D-decisions (Tuesday's defaults, in the kit)
- D1: the pull set in `PanelSession`.
- D2: the GET dialog: 503 list-unavailable, 303 to the apps for no job, 200 with the count.
- D3: the POST: key, then take the set, then take the refs all or none.
- D4: one shared release tail.
- D5: two maps.
- D6: 14 texts.
- D7: 380 and 381 ticked; 314, 324 and 367 open.

## Q-questions for Tuesday (8; STOP-class: Q-B1, Q-B2, Q-B3)
- **Q-B1 (STOP), the split:** B1 as named.
- **Q-B2 (STOP), the dialog's path:** the GET of the landed `Pull`, with no sign-in hookup.
- **Q-B3 (STOP), the pull release:** all or none over the last dialog's set, spent before the release, and replaced by a later dialog.
- Q-B4: no job gives a 303 to the apps.
- Q-B5: one shared release tail.
- Q-B6: 380 and 381 folded in.
- Q-B7: G1, Opus C2, round 1 of 2, READY at Step 0 + 240.
- Q-B8: records.

## For B2 (not drafted): the product owner's word is owed first
- **U3:** what auto release does at sign-in, where the setting is stored, and how the administrator's policy is read. Owed 314 says this is owed "before the host serves" U3, or the On text changes.
- **U4:** the admin console its status lines name is not built. Confirm the console, or change the lines.
- **C1 to C3:** they need the device's own scan and print report (324). Whether the host can read it from the OXPd 1.x device is UNMEASURED.
- **C4 to C6:** which app's host draws them, and from which page they are linked.
- **States:** each of the 13 other states needs a real message and declared values per operation.

B2 will itself likely need a further split.

## Chain inputs (every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch; S7; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | `<lane>/gate/texts_x298.py` | Step 1 copy |
| 4 | texts applied; built BASE; empty `keep-compile`; json written in Step 4 before `--list` | Steps 3, 1 |
| 5 | compiled tree | Step 4 |
| 6 | green tree; json; `keep` made here | Steps 5, 4 |
| 7 | tree after mutants | Step 6 |
| 8 | staged tree; `checks_x298.py`, `words.py`; message file written in Step 8 first | Steps 7, 1 |
| 9 | commit; fetched `origin/main` (MAIN MOVED); `hosted3.py`; S2 | Steps 8, 1; stamp |

## UNMEASURED / PREDICTED / NEVER RUN
- **No C# exists:** the seat writes it. Nothing was compiled, built, tested or mutated, and every count is PREDICTED. The mutant red sets are traced by reading.
- **Local Server.Tests 662 at BASE is RELAYED** (X296's run at `68bd66d0`; pull request 209 touched only Entra). Panel.UniversalPrint.Tests 81 is RELAYED (X291).
- **The window fit is DERIVED.** The kit has the 70/75 band and a named safe boundary after Step 6.
- **`checks_x298.py` on the seat's staged tree:** NEVER RUN (it ran on the drafter's prototype only).
- **The held sign-in lane's real file list:** UNMEASURED (no kit yet). The overlap rests on diagnosis B2699 and BASE's line numbers.
- **The kit is 60057 B,** 57 B over a strict 60000 B and under 60 KiB.

## Outside the fences: disclosure
- **Writes:** only the kit, its sidecar, this report, and scratch under `<d>`:
  - `src/` (the tarball), `after/`, `proto/` (a `cp -Rc` of `src/` with `git init`, `add` and `write-tree`, no commit, no identity used);
  - `gen/`, `tools/`, `seat-tools/`, `hosted/`;
  - `facts.txt`, `readlist.txt`, `hashes.txt`, `disjoint.txt`, `tree.txt`, `added_texts.txt`, `stampcheck.out`, `selftest.out`.
  - A first sidecar skeleton (written before trimming the kit) was MOVED to `<d>/_quarantine_1/`.
- **Hooks refused one command; it did not run:** a zsh `======` separator.
- **`stamp_check.py --selftest`** writes its own cases under the system temp folder. That is the tool's behaviour.
- **Reads:**
  - GitHub with `gh api -X GET` under OXPd's `GH_CONFIG_DIR`.
  - The project's BACKLOG, CLAUDE.md, the X291, X296 and R427 STATUS files, and X291's `checks_x291.py` in its lane: read only.
  - `tmux list-panes` twice.
- **Not done:** no `cd`, no `/tmp` write, no `decision_queue.sh`, no Jira, no build or test, no az, ssh or docker, no write in `<project>`.

LAST READ: Sun  6 Dec 2026 09:19:25 AEDT
