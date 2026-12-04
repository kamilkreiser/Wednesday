STARTABLE: yes — owed 280 (its two panel-build parts) and 291 (its remainder) are OPEN at main eb63df22, re-measured at source; one 5-file kit, no token surface, no Apps lane open or in flight (Q-B1 on the README must be answered at the stamp)

# B2600 lane B (seat X250, OXPd panel shell, sweep row OX8): drafter report

**Kit:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2600B_SEAT-X250_oxpd2-panel-shell-owed-280-291.md`, **65701 bytes** (`wc -c`). Sidecar `.measured` beside it, 11993 bytes; `stamp_check.py <kit>`: `120 claims, 120 measured, 0 not measured`, rc 0. Slots: 9 four-underscore lines (S1 to S8 and READ-WHOLE), all unfilled.
**Reading total for the seat: about 140 KB** (the kit 64 KB; `<project>/CLAUDE.md` 12 KB; BACKLOG 280 and 291 about 5 KB; four source files whole 17 KB; named line ranges of four more about 16 KB; kit X216's header, Step 1, Step 6, STANDING LINES and HOLDS, about 20 KB of its 89 KB; kit B2259's HEAVY section, about 5 KB). Fits one Opus window well.
**Scratch:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s390/d2600b/` (`main/` tarball of BASE, `base/`, `draft/`, `verify2/`, `sim/`, `seat-tools/`, `build/`, `proto_checks.txt`, `partition.txt`, `meas.txt`, `draft.diff`; superseded drafts moved to `_quarantine/`, nothing deleted).

## BLUF
- BASE `eb63df22d95734980b6fedaf5774f190c98e54c2` (GET `commits/main` at 01:01 and 01:11; seven check-runs `completed success`); 0 open pull requests. The commission's relayed `eb63df22` is confirmed.
- The kit builds: R03 finds a seventh hex digit and named colours (148 CSS names + `currentcolor`), comments out; `PanelAssets.Script` rewritten from a raw literal to plain `\n`-joined literals (the form `PanelStyle.cs` already uses), pinned by a new cell F09 (402 bytes, sha256 of BASE's value, no `\r` in script or stylesheet); K03 compares the dialog's own footer exactly; README line 78 (128 chars) rewrapped, words unchanged.
- Red proofs: RP-A (BASE's script under F09: green proves byte equality), RP-W (a planted CRLF checkout: BASE's raw literal red, the new literals green), RP-R (old finder under new R03: red), RP-K (old K03 under `mDialogNeither`: green, the hole), 6 mutants.
- Predicted: Panel executable 167 -> 168; hosted 4892 -> 4893 both legs (4892 RELAYED from X248's STATUS); rules 1112 + 0.
- Gate: G2 (Q-B5). Lock: ONE heavy slot of `<project>/.tools/heavy-slots`, per job through `heavy.py`.

## Items, re-measured at main eb63df22
| Item | State | The read |
|---|---|---|
| 280 colour test: named colours | **OPEN** -> built | `NamedColours` 0 hits in `tests/Datasec.Suite.Panel.Tests` (control `NineColours` 2); Python port of BASE's `StyleFindings` gives no finding for `navy`, `White`, `CurrentColor` |
| 280 colour test: alpha / seventh digit | **OPEN** -> built | `PageRuleTests.cs:162`-`:170` read six chars only; `#0D293C80` gives no finding (port) |
| 280 Script line ends | **OPEN** -> built (plain literals) | `PanelAssets.cs:11`-`:26` raw literal (`"""` on 2 lines, the only raw literal under `src/Datasec.Suite.Panel`); no `.gitattributes` in the tarball root |
| 280 restyle of the landed pages | **OPEN, NOT this lane** | owed to the app pages' build steps (BACKLOG `:2139` Why deferred); outside `src/Datasec.Suite.Panel/*.cs`; 280 stays open |
| 291 five page scanners | **CLOSED by PR 141** (dropped) | BACKLOG `:2223` evidence of 2026-12-04 (RELAYED, records); not rebuilt |
| 291 K03 | **OPEN** -> built | `StateLinkTests.cs:89` still `>= 2` over the whole page; last commit on the file `db4f369b` (PR 138) |
| 291 README line | **OPEN** -> built | `README.md:78` is 128 chars, the only line over 120 (`awk`) |
None of PRs 171-174's closed items (153, 155, 156, 157, 294, 298, 292, 308, 161, 310, 279, 281, 269, 270) sits near this lane: per-path commit lists show no commit after PR 138 touching any of the five files.

## OWNS intersection (by program)
`partition.py` (`<d>/partition.txt`): this lane's five paths against the commission's globs for A (X249), C (X251), D (X252), the held X238/X239 files and OX1/OX2's `src/Datasec.Suite.Panel/Apps/**`: **0 hits each**; planted controls 1 hit each. After writing, kits A and C were on disk: their THE FILES rows are `tests/Datasec.Suite.Server.Tests/PanelScanStartDeviceTests.cs` (A) and four Mailflow paths (C); `grep -c -F` for each of my five file names over both kits: 0. Kit D was not on disk at 01:16. **Finding:** `src/Datasec.Suite.Panel/README.md` is NOT inside the commission's lane-B glob (`*.cs` root files): Q-B1.

**Apps check (commission's ask):** open pull requests 0; every SEAT kit of 2026-12-04 naming `Datasec.Suite.Panel/Apps` has landed (X234 -> PR 164, X235 -> 163, X240 -> 166, X241 -> 168, X243 -> 170); kits A and C do not own Apps paths (C names `Apps/Mailflow/README.md:32` as a reference only and lists `src/Datasec.Suite.Panel/**` among what it must not touch). I did NOT read `fleet/briefs_staged/` (DRAFTER_RULES fence 1), so a staged Apps kit is unmeasured: S3 asks Tuesday to name one, and REFUSE AT ONCE refuses any live pane or open PR on Apps.

## Q-questions (defaults assumed in the kit)
- **Q-B1 (STOP-CLASS):** add `src/Datasec.Suite.Panel/README.md` to the owned paths for 291's line wrap. Recommend YES (a wrap with every word kept; no other lane owns it). If no: drop edit R1 and re-freeze (K1/K2 hashes change).
- **Q-B2:** plain literals, not `.gitattributes`. Recommend the default (a root file is outside the lane).
- **Q-B3:** the named list is 148 CSS Color 4 names + `currentcolor`; system colours and `inherit`/`initial`/`unset` outside. Recommend the default.
- **Q-B4 (STOP-CLASS):** every Panel.Tests red and any `PanelCellTests` red is a STOP. Recommend the default.
- **Q-B5:** G2. Recommend G2 (the value is pinned equal; tests and docs otherwise).
- **Q-B6:** READY by Step 0 + 90, push by + 75 (about 25 min heavy, sized on X248's logged 13 min for Steps 1-6). Recommend the default.
- **Q-B7:** names `X250`, `b2600b-x250`, branch `b2600b/x250-panel-shell-owed-280-291`, pane `Datasec/OXPd2-X250`.

## Facts with instruments (main points; all in the sidecar)
- Script value DERIVED: 402 bytes, 13 LF, sha256 `3e93e3651d856aba8a383f358ce38d885c3ff043f698fa0ac0fa1c95313546dd` (Python dedent of lines 12-25, closing line's 8 spaces). Control on the method: the same literal-rebuild program reproduces F06's pinned `DesignSystem + "\n"` (18847 bytes, `3d6459a4...`). The compiler's own value is RP-A (NEVER RUN).
- Stylesheet (19179 bytes rebuilt): old and new finders both give `[]`; 212 `#`, each six digits followed by `;` or space.
- Five new R03 NotEmpty controls: new finder True, old finder False each; the Empty control `[]` for both (`<d>/proto_checks.txt`).
- Panel test census (indented): `[Fact` 42 -> 43, `[Theory` 15, `[InlineData(` 125, column-1 0; Total 167 -> 168 (DERIVED).
- Toolchain: `<project>/.tools/dotnet/dotnet --version` 10.0.404; gitleaks 8.30.1; `heavy-slots` `2\n`; no slot lock held; load 1.00 at 01:11; 684 GiB free.
- `launch_when_cool.sh`: 0 lines matching `oxpd|heavy|slot` (control `load` 13): it gates the launch on load only; the OXPd slot rule lives in `heavy.py` (2 slots).

## Chain inputs (DRAFTER_RULES MEASURED LITERALS item 4)
Step 0 kit + stamp; 1 `<src>`, heavy.py (S8), origin; 2 the clone; 3 edits json + apply tool (copied at 1); 4 built BASE, edited files, rpr json, crlf tool, mutants json, empty keep folders (1, 3); 5 compiled tree, rows undone (3, 4); 6 green tree (5); 7 staged tree, checks tool, words.py, message file (6, 1); 8 commit, origin/main, hosted3.py, S2 (7, 1, stamp). No step needs a later step's file.

## D-decisions the kit makes
D1 plain literals; D2 README wrap; D3 R03 finder (seventh digit, named colours per declaration value, comments out); D4 F09 with the sha pin; D5 K03 footer equality. All Tuesday's defaults, none the product owner's.

## UNMEASURED / NEVER RUN
- No C# compiled: `Assert.DoesNotContain(string, string, StringComparison)` on xunit v3, `left[..0]` in a mutant, the new `Regex` fields under `TreatWarningsAsErrors`. The kit makes a compile error a STOP question.
- Whether a C# raw literal keeps a CRLF file's line ends (RP-W (a) measures it; green there is a STOP, since D1's reason would be gone).
- Whether the hosted windows leg's checkout writes CRLF.
- Which other StatePageTests cells go red under the `mDialog*` mutants: expected K03 + Y08 (Y08 freezes the overlay); Y03, Y09, Y11 allowed in the cell list.
- The selector match for F09, R03, K03 (form RELAYED from X182/X247).
- Hosted 4892 is RELAYED (X248 STATUS:167-168), not read from main's own logs; S2 supplies the numbers.
- The staged-kit folder (fence).

## Outside the fences
None crossed. Reads only, all GitHub reads `gh api -X GET` under OXPd's `GH_CONFIG_DIR`; no clone, no build, no lock, no git write; no card read (lane B touches no token, so the custody card's text was not needed); no mail, board, Jira or Artifact. Writes: this report, the kit, its sidecar, and scratch under `fleet/state/s390/d2600b/`. Two hook refusals: a `cd` (re-issued without) and an `rm -r` of my own scratch draft (moved to `_quarantine/` instead).

LAST READ: Sat  5 Dec 2026 01:17:05 AEDT
