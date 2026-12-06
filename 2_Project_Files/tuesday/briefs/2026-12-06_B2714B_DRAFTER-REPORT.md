STARTABLE: YES, AFTER the X304 landing - kit B2714B (seat X305) is B2a, the first part of PART B2. The B2 scope is SPLIT (Q-B1, the first Q). B2a serves U3, its confirmation and its change under the deployment's auto release policy (the product owner's Q1 and Q2). It needs the stamp's words on Q-B1 to Q-B3. It shares ServerHost.cs and the Server README with X304 by FILE, with no shared hunk.
READ LIST: about 186 KB. That is the kit (69846 B) plus 116662 B of R2 to R9 by `readlist2714b.py`. It is under the commission's 220 KB. The kit is over B2687's 60 KB kit target (disclosed below).

# Drafter report B2714B (commission B2714, lane B; Tuesday s451, 2026-12-06)

- **Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2714B_SEAT-X305_oxpd2-hr2-part-b2a-up-settings-auto-release.md`. It is 69846 B, 0 non-ASCII bytes, and has 8 slots (S1 to S7 and the last line, each `____`).
- **Sidecar:** `<kit>.measured`, 144 lines, 30890 B.
- **Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s451/d2714b/` (`<d>`). Seat tools are in `<d>/seat-tools/`.
- **Clock:** the first `date` printed `Sun  6 Dec 2026 12:39:12 AEDT`.
- **Seat id X305 was free.** `ls briefs | grep -i -c x305` printed 0 (control x304: 3). A content scan of the 12-05 and 12-06 briefs for x305 found only commission B2714. `.tools` names `x305|b2714`: 0 (control 12). Project `Briefs/` names `x305|b2714b`: 0. `matching-refs/heads/b2714`: 0 (control `heads/b27`: 5). No target existed.

## Q-B1 FIRST (STOP-class): the split of PART B2
The commission says that if the scope does not fit one seat's window, this Q comes first and only B2a is drafted. **My measure (DERIVED):** B1 had 2 routes, 23 cases and 9 mutants, and its mutant run alone took 23 minutes (X298 STATUS). B2 needs at least 9 routes over four page families, plus 13 states that each need a real message per operation. It also has two outside waits: the sign-in path (for Q3's screen) and a printer measure (for Q4). The proposed split is by disjoint folders:
- **B2a = this kit:**
  - U3 with its confirmation and change (`UP/**` texts, `SV/Panel/UniversalPrintRoutes.cs`, plus an ADDED `SV/Panel/PanelAutoRelease.cs`);
  - the deployment policy (Q1, Q2);
  - 314's first part.
- **B2b = U4 and 314's third part.** No source reads a printer's registration: `RegistrationStatus` comes from "the host (not built yet)" (UP README views table).
- **B2c = C1 to C6 and C9 (324).** Which app's host draws them is open, the device's report is unbuilt, and so are the confirm pages. The Server references none of `OptionStrings`, `ScanOptionsPage` or `StatePage.Render`: 0 files, by grep.
- **B2d = the 13 States, plus Q3's auto release screen and Q4/Q5's sign-out.** These wait on the sign-in path and on design note B2706D's printer measure (route P or R).
- **367 is not B2.** The Server holds no `JobMap`: 0 files (control: 3 files in `src/Datasec.Suite.UniversalPrint`). It belongs to the lane that wires the real job source. This agrees with B2701A's report, item 5.

**Default: (a), B2a as drafted.**

## Differences from the commission and the sweep (read at source)
1. **The facts hold.**
   - Main `d1092ee0e869ce6820fd746536c2cf9b2f173810` by GET at 12:39:17: one parent `2bc821b2`, PR 213, 7 of 7 check-runs success, open PRs 0.
   - Records pins by `shasum -a 256`: CLARIFICATIONS `b44dd19a18af1692`, BACKLOG `f627ea7bec6e65a2`, history `63e355b0284dd3ec`. Each equals R428's after-hash (R428 STATUS lines 50-52).
   - C-324 to C-327 are at CLARIFICATIONS `:3930`, `:3938`, `:3952` and `:3964`. There are 327 `## C-` headings, so the next C is C-328. The highest owed item is 385, so the next owed is 386.
2. **The sweep's row H1 says B2 "awaits Kam (B2704)". That no longer holds.**
   - His answers are C-326 (10:21:20, verbatim in the kit).
   - Tuesday's reading of Q2 is recorded there as the coordinator's.
   - C-326 also says "how the deployment setting of Q2 is made" is NOT settled. D1 is therefore Tuesday's default, Q-B2 (STOP-class).
3. **Q4 b and Q5 a are NOT built in B2a.**
   - U3's pages are ordinary signed-in screens that set no timer.
   - The 3-minute limit is design note B2706D's route P or R, and it waits on a printer measure. It goes into OUTSIDE THE FRAME (iii) and B2d.
   - Q3 a needs the sign-in path. X304 is the sign-in lane, so Q3 goes to B2d.
4. **The partition with X304 is by FILE, so the kit launches after X304 lands.** `disjoint2714b.py` printed `KIT vs X304 by FILE: ['src/Datasec.Suite.Server/README.md', 'src/Datasec.Suite.Server/ServerHost.cs']`.
   - The X304 set is 6 files: `compare d1092ee0...48e49eb9` (5) plus kit B2712A's texts (`PanelDevices.cs` added to the set).
   - There is no shared hunk. My README hunks in X304's numbering are `:13`-`:19`, after `:57`, after `:431`, after `:544` and `:624`-`:627`. X304's are `:30`, `:249`-`:263`, `:538` and `:652`-`:661`.
   - `ServerHost.cs` anchors: X304's round 2 does not change that file (B2712A), so its round-1 copy, fetched by GET, is BASE's.
   - The commission's "rebase allowed without a STOP only if untouched" therefore does not apply. X304 is in BASE by the LAUNCH CONDITION, and a seat that finds it missing REFUSES.
5. **PR 212 landed byte for byte.** The UP paths, UP README and Panel README hashes at `d1092ee0` equal kit B2701A's AFTER hashes.

## BLUF
- **Frozen texts:** `texts_x305.py` makes 13 edits in 4 files.
  - `proto` over main and over main + X304's frozen Server README both printed `GROUP texts: 13 edits in 4 files, 0 new files`.
  - Each OLD-count is 1 in both. The control `apply` refuses with rc 1.
  - The edits add 56 lines with 0 non-ASCII bytes, 0 trailing spaces, 0 prose lines over 120 characters and 0 `oxpd2`. `words.py` printed `WORDS: clean`; a first T04 named "the product owner" and was reworded.
- **The seat's C#:**
  - D1: `PanelAutoRelease.cs` holds the policy (`Suite:UniversalPrint:AutoRelease` = users/on/off, read at build, a bad value refusing by its key), the `IPanelAutoRelease` store and `NotWiredAutoRelease`.
  - D2 to D4: three routes.
  - D5: one summary paragraph.
  - D6: two registrations and three maps.
- **Cells:** UP25 to UP36, 40 cases. **Mutants:** 12. **Hosted:** S2's total + 40 and rules + 1. Main's own run was 5226 / 1132 / 162, and X304 changes those numbers, so S2 gives BASE's.

## Facts re-measured (instrument; control)
- **Tarball:** 1389 entries, 0 key-path names; 1132 files unpacked.
- **Push run of main** (`47591518309`, attempt 1, job logs by GET with `--allow-escape-sequences`):
  - `total: 5226` on both legs, `skipped: 4`/`21`;
  - guards 48/46 and 49/47;
  - `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1132 files)`.
- **Censuses** (`facts.txt`, `pointers.txt`):
  - `UniversalPrintPaths.Settings` in SV: 0 (control Held: 2). `AutoReleaseSave`: 0. `AutoReleasePage` in SV: 0 (control PullPromptPage: 1).
  - `PanelAutoRelease`: 0 (control IPanelHeldJobs: 12). `Suite:UniversalPrint` in src and tests: 0 (control Suite:Devices: 2 in src).
  - UP25 to UP36 labels: 0 (control UP01 to UP24: 24).
  - Cell file: 12 indented `[Fact(`, 12 `[Theory(`, 40 `[InlineData`, 0 in column 1.
  - `Query[` lines in the routes file: 1.
- **UP35's five values** are not substrings of the fixed SuiteHostException message (program check, 5 of 5 False).
- **checks_x305.py on a staged prototype** (write-tree `1c321aea`): `CHECKS: 9 of 9 PASS, 14 of 14 controls fired`. With a planted `public int X;` it printed `CHECK (4) FAIL`. Its seat-id pattern was widened from `X[12]..` to `X[1-9]..`, because `_X305_` would not have fired under the B2701A pattern.
- **stamp_check:**
  - `--selftest` printed `selftest: OK`.
  - `<kit>` rc 0: `144 claims, 144 measured, 0 not measured`.
  - 136 lines were filled by `tools/fill_sidecar2714b.py` (B2701A's filler with this corpus) and 8 by hand (`hand.tsv`).

## D-decisions (Tuesday's defaults, in the kit)
- D1: the policy and the store, in one added file.
- D2: the settings page. A fixed policy shows its value with no read. Under users-choose there is one read, and a null value reads as On.
- D3: the confirmation. A fixed policy is a 403.
- D4: the change, checked in this order: key, `auto`, policy, then the read. It writes only if the value differs, then answers 303 to Settings.
- D5: the summary paragraph.
- D6: the host lines.
- D7: 13 texts.
- D8: 314 is NOT ticked.

## Q-questions (8; STOP-class: Q-B1, Q-B2, Q-B3)
- **Q-B1 (STOP), the split:** B2a. See the first section.
- **Q-B2 (STOP), the deployment setting:** one configuration key, `users` by default. This is Tuesday's reading of his Q2, whose how is unsettled.
- **Q-B3 (STOP), serving U3 before its On behaviour exists:** keep the design's On text and name the behaviour as owed (T04).
- Q-B4: write only when the value differs.
- Q-B5: 503 TryLater for a failed store.
- Q-B6: one added file (rules + 1).
- Q-B7: G1, Opus C2, round 1 of 2, READY at Step 0 + 240.
- Q-B8: records.

## Stamp checklist items 11, 13, 14, 15 (pairs checked)
- **Item 13, banned shapes against the D-lines and the FORM files:**
  - R2 (no public/protected) against D1-D6: D1 has every type, member and constructor `internal` and no `ToString`, so no exemption is needed.
  - Check (5) (sleep/delay/console/file write) against D1-D6: none needed.
  - Check (9) (raw literals) against D1-D6: none needed.
  - R4 (one `Query[` line; form fields `key`/`auto` only) against D2-D4: consistent.
- **Item 13, landed FORM against the D-lines:**
  - `AutoReleaseConfirmPage.Render` throws for SetByPolicy (`:26`). D3 refuses a fixed policy before the call, and `mConfirmFixedDraws` relies on that throw (a 500), so UP26 goes red.
  - `PanelRoutes.One` gives null for an absent or repeated field (`:777`-`:778`), so `twoauto` and `noauto` give 400 in D4.
  - `PanelRig.StartAsync(also:)` runs after the host's registrations (`ServerHost.cs:149`), so the cell's policy override wins.
- **Item 13, frozen tool rules (mutants_c3 MATCH: no red outside UP01-UP36; prefix `SV/`):**
  - All 12 rows edit files under SV.
  - `mHostNoPolicyRead` and `mPolicyUnknownUsers` touch the host build. No other test sets the key (0 lines in tests), so no outside red is expected (DERIVED).
- **Item 14, each REFUSE read against a correctly stamped copy:**
  - The four-underscores count is written in quoted parts, so it prints 0 on a stamped copy and passes.
  - The last line starts `READ-WHOLE-BY-TUESDAY: DONE` and passes.
  - The X304-landed check passes on a post-X304 BASE: `PanelSignIn.cs` is added by rb1, and `PanelKeySha256` counts 5 in X304's PanelDevices output versus 0 at d1092ee0.
  - The pane census with the seat's own pane passes. `heavy-slots` = `2\n` passes. THE BASE RULE (both ancestors) passes.
  - None of these fires on a good state.
- **Item 15, the other lane's paths by program:**
  - The X304 set comes from compare GET plus its kit's texts list: 6 paths.
  - It was run against the kit with planted controls (PanelDevices.cs; the added PanelSignIn.cs), and both FIRED.
  - The MAIN MOVED STOP list names PanelRoutes.cs and PanelSessions.cs. X304 is in BASE by the LAUNCH CONDITION, so its landing never appears as MAIN MOVED.
- **Item 11, security (who else can call this with a value they choose):**
  - Only a client with a live panel cookie and its session's form key can call it.
  - `auto` is a closed list, and the store takes the session only (R6).
  - The policy is operator configuration only.
  - Outside the frame: the real store's keying (named, owed), and a policy change at runtime (read at build).

## Chain inputs (each input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, S1-S7 | Tuesday's stamp |
| 1 | `<src>`, `heavy.py`, origin, S2 | drafter scratch; S7; GitHub |
| 2 | BASE files | Step 1 clone |
| 3 | `<lane>/gate/texts_x305.py` | Step 1 copy |
| 4 | texts applied; built BASE; empty `keep-compile`; json written in Step 4 before `--list` | Steps 3, 1 |
| 5 | compiled tree | Step 4 |
| 6 | green tree; json; `keep` made here | Steps 5, 4 |
| 7 | tree after mutants | Step 6 |
| 8 | staged tree; `checks_x305.py`, `words.py`; message file written in Step 8 first | Steps 7, 1 |
| 9 | commit; fetched `origin/main`; `hosted3.py`; S2 | Steps 8, 1; stamp |

## UNMEASURED / PREDICTED / NEVER RUN
- **No C# exists yet.** Nothing was compiled, built, tested or mutated. Every count is PREDICTED, and the mutant red sets are traced by reading.
- **X304's landed state is PREDICTED.** The `SV/README.md` BASE hash `46d5dad1...` is its frozen-texts output; `ServerHost.cs` `8005921f...` is its round-1 head. S2 confirms or re-pins both. If X304's texts land changed, check (2) on the Server README fails by construction, and the kit gives the fallback count (`+` 39, `-` 9).
- **The BASE totals after X304 are UNMEASURED,** so S2 supplies them.
- **`checks_x305.py` on the seat's tree is NEVER RUN;** it ran on the drafter's prototype only.
- **The window fit is DERIVED.** The band is 70/75, with a safe boundary after Step 6.
- **The kit is 69846 B,** over B2687's 60 KB target and under the 220 KB boot read. A trim would cost the D-lines or THE CELLS' table.

## Outside the fences: disclosure
- **Writes:** only the kit, its sidecar, this report, and scratch under `<d>`:
  - `src/` (the tarball), `baseB/`, `afterA/`, `afterA2/`, `afterB/`;
  - `proto/` (a `cp -Rc` of `src/` with X304's README and ServerHost, then `git init`, `add` and `write-tree`, no commit);
  - `seat-tools/`, `tools/`, `hosted/`, `x304/`;
  - `facts.txt`, `pointers.txt`, `hashes.txt`, `readlist.txt`, `disjoint.txt`, `tree.txt`, `hand.tsv`, `*.out`, `*.diff`.
  - Superseded scratch files and the init sidecar were MOVED to `<d>/_quarantine/` (never deleted).
- **Hooks refused 5 commands; none ran:** a `cd`, a zsh `======` separator, an `rm` (then quarantined instead), an unscoped `find`, and a `git init` written with a variable path (re-run with the literal scratch path).
- **The first job-log fetch** lacked `--allow-escape-sequences`. Its 99-byte refusals were moved to `_quarantine/hosted1`.
- **The first filler run** overwrote the sidecar with 0 lines (a regex mismatch on `OK` rows). It was fixed and re-run, and the final sidecar has 144 lines.
- **Reads:**
  - GitHub with `gh api -X GET` under OXPd's `GH_CONFIG_DIR`.
  - The project's BACKLOG, CLARIFICATIONS, CLAUDE.md, and the X298, X304 and R428 STATUS files, read only.
  - X304's scratch prototype (`s450/d2712a/proto/after`), read only.
  - `tmux list-panes` once.
- **Not done:** no `cd`, no `/tmp` write, no `decision_queue.sh`, no Jira, no build or test, no az, ssh or docker, no write in `<project>`, no mail, no board.

LAST READ: Sun  6 Dec 2026 12:57:12 AEDT
