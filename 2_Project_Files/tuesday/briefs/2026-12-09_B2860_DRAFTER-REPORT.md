STARTABLE: A (B2860A, X384, Server phone entry) YES after the Stamp; B (B2860B, X385, Teams host rows) YES after the Stamp. Drafter B2860, Wed 2026-12-09, from 04:34:14 to 04:45:00 AEDT (`date`).

## BLUF
- **Two kits, one per test file.** Why split:
  - The two test files sit in two test projects with different gate tiers: G1 for the sign-in bound, G2 for tests.
  - Together they would need about 7 heavy steps: two bases, two cell runs, 4 Server mutants plus a Teams mutant with its Server census, and two chains. That is over the five-step budget.
  - The paths are disjoint (partition below), so the two seats can run in parallel on one slot queue. Each lands its own PR. The second to land meets MOVED-MAIN as written.
- **BASE:** OXPd main `de5f5c8f92434d215e67282f0044b7a2881fad55`, by GET at 04:34:14, 04:41:02 and 04:44:44. It did not move, and there were 0 open PRs.
- **Hosted at BASE:** MEASURED with `hosted3.py de5f5c8f... --wait --total 5927 --rules 1172 --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux 48 --guard-windows 49`. It printed `HOSTED de5f5c8f...: PASS` (log in the scratchpad: `d2860/hosted_main2.out`).
  - Push run 48118804766, attempt 1.
  - linux and windows: `total: 5927` x2 each; skipped 4 and 21; GUARD 48 and 49.
  - rules: `RULES: clean (1172 files)`.
  - The first read, at 04:37, FAILED only because windows was still `in_progress` (the run started 17:29Z). The `--wait` re-read PASSED once windows completed at 17:37:56Z.
  - So 5927 and 1172 are measured at de5f5c8f itself, not derived from 4e573982.
- **Frozen hosted totals (DERIVED):**
  - A: 5927 + 4 = **5931** (1 new C21 row + 3 C22 rows).
  - B: 5927 + 3 = **5930** (3 M18 rows).
  - Rules stay 1172 for both: no tracked file is added.
- **Read lists** were summed by program (`d2860/readsum.py`) over the ranges in the de5f5c8f copy and the named lane files:
  - A: 41943 bytes of ranges + 13867 kit = **55810**.
  - B: 33464 + 12198 = **45662**.
  - Both are far under 250 KB.
- `stamp_check.py` exits 0 on both kits: A has 46 of 46 claims measured, B has 27 of 27.

## Per kit
| Kit | Path (bytes) | Owned | Gate | Model | Hosted | Heavy steps |
|---|---|---|---|---|---|---|
| A X384 | `2026-12-09_B2860A_SEAT-X384_oxpd2-followup-phone-entry-wrong-keys-after-start.md` (13867) | M `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs` | **G1** (who-else: any caller of `POST /panel/entry/phone`, before or after a start, with or without a cookie line) | Opus, row C3 `model-routing.md:93`; `OXPd_2/CLAUDE.md:7` agrees | S2 + 4 (5931 at de5f5c8f) | 4 (base, cells, 4 mutants, chain) |
| B X385 | `2026-12-09_B2860B_SEAT-X385_oxpd2-followup-teams-host-printable-rule.md` (12198) | M `tests/Datasec.Suite.Teams.Tests/TeamsMessageTests.cs` | G2 tests | Opus by `CLAUDE.md:7` (row C2 `:92` says Sonnet; the project wins) | S2 + 3 (5930) | 4 (base, cells, mutant + Server census, chain) |

- **Model id:** `claude-opus-5-5` (`models_latest.json:17` and `:37`). Both launch lines carry `BRIEF_SEAT_LEVEL=opus`.
- **Size:** both kits are over the 6-10 KB form (13.9 and 12.2 KB). The earlier OXPd kits from B2854 and B2855 were 11-15 KB stamped. A's extra is the four mutant rows and their traced kill sets. Tuesday may trim.
- **Seat numbers:** the highest `SEAT-X` file name in `tuesday/briefs/` is X383. A content grep for `X38[4-9]`/`X39x` over the 12-08 and 12-09 briefs found none, and `<briefs>` in OXPd holds no x384/x385/b2860 name. `matching-refs/heads/b2860` by GET is 0; the controls `heads/b2855b` and `heads/b2854d` are 1 each.
- **READY lines:** a bash `case` test against `status_watch.sh:56` (`"READY B"[0-9]*`, `"HANDOVER B"[0-9]*`) printed MATCH for `READY B2860A-X384: <sha40>`, `READY B2860B-X385: <sha40>` and the HANDOVER form. The control `READIED B2860A` did not match. The kits tell the seat to write the READY line literally.
- **Stamp:** each kit has 7 slots plus READ-WHOLE (8 runs of four underscores). Its last line is `READ-WHOLE-BY-TUESDAY: ____`. Non-ASCII bytes in both kits: 0 (python byte count; a planted `U+00FC` counted 2). The first B write held U+00E9 and U+0430 as literal characters: found by that count and replaced with `\u` escapes.

## Facts re-measured (GET tarball of de5f5c8f into the session scratchpad; `git grep --no-index -n`)
- **The hook refused `git init` in the scratchpad.** It treats `/private/tmp` as another project. So every git grep ran `--no-index` over the GET copy. No lane clone holds de5f5c8f: `cat-file -e` returned no for all 30 OXPd lane clones.
- **A's facts:**
  - `CT:23` reads `(C01 to C21, PD01 to PD04)`.
  - C21 is at `:679`, its rows at `:674-678`, its forms at `:683-690`, its wrong post at `:693` (`cookie: null`), and its end at `:708`.
  - Helpers: `StartAsync` `:857`, `BinderText` `:39`, `WrongBinder` `:58`, `EntryAsync` `:817`.
  - Product, `PanelPhoneSignIn.cs`: `:456` the switch, `:461-463` StoreFailed (the OLD block, count 1), `:467` the 400, `:473` Resumes, `:481` TryTake, `:643` BinderOf, `:728` the bound, `:419` Starts.
  - `PanelSignIn.cs:288` is the length/charset check (`PanelKeyLength = 43` at `:211`). `PanelRoutes.cs:809-810` is `One`.
- **Free names (git grep -P):**
  - `\bC22_`: none (control `\bC21_` :679).
  - `short-panelkey`, `after-start`, `other-binder`: 0 (control `malformed-panelkey` 2).
  - `\bM18_|\bHostWith\b`: none (control `\bM17_` :362).
  - `accenthost`, `cyrillichost`, `digithost`: none.
- **B's facts:**
  - `TM:223` `IsPrintableAscii` comes BEFORE `TM:224` `Uri.TryCreate`, so the M16 host rows DO reach :223. With the host check removed, the parse refuses them too.
  - Seat X381's `logs/hu-test.log` (read-only) reads `Total: 191, Errors: 0, Failed: 1`, and the one fail is M05 `weblead`. Its `cc-mHostUnchecked.log` reads `0 Error(s)` (the NEW text compiles).
  - X379's `mutants_x379.json` sha256 is `39574a16...` (equal to verdict B2858 line 24). X381's `mutants_x381.json` is `62406ed2...`.

## Kill census and traces (D-decisions)
- **D1, A's four mutants.** Each is X379's compiled mSpendShapeless NEW with only its `if` line changed. Expected red sets were traced from each form through `:450-456`, `:288`, the `default:` and `:481`/`:728`:
  - mSpendWrongLength reds C21 short and C22 x3.
  - mSpendKeyed reds C20, C21 short/malformed/wrong and C22 x3. This is F-C's own kill for the malformed and wrong rows.
  - mSpendAfterStart reds C22 after-start and after-start-binder.
  - mSpendWithBinder reds C22 after-start-binder and other-binder.
  - C13 reaches the default once per row and stays green.
  - mSpendAfterStart and mSpendWithBinder each leave one C22 row green. That is the per-row discrimination F-B asks for, read from the logs because mutants_c3 labels a theory once.
- **A's census frame:** the whole `tests/` tree. `git grep -l -P 'entry/phone|PanelPhoneSignIn(Routes)?\b|EntryPath\b'` prints CT only (`-E` prints nothing on CT, `-P` 8). Only Server.Tests references the Server csproj. Every non-`Form(n)` post in CT is C13, C20 or C21 (plus C22).
- **D2, B's mutant.**
  - mHostUnchecked is X381's third row verbatim: compiled, and run as measure-only there.
  - Expected: M05 (MEASURED) + M18 (PREDICTED: an IDN host passes `:224`).
  - Census: Teams.Tests directly, and Server.Tests through `src/Datasec.Suite.Server`, the only other csproj reference. `PanelAppRouteCellTests.cs:989`'s `webUrl` is plain ASCII, so Failed 0 is PREDICTED.
  - If both refused M18 rows stay green, the kit STOPs with the log. That is the commission's "no host shape passes" case, measured by the seat.
- **D3, C22 cycles all six wrong shapes over its `2 * StartsPerCaller + 1` posts,** so every shape is posted at least twice in each context. This gives 3 rows instead of 18 (Q1 offers 18).
- **D4:** both kits carry the `^[-+]`-of-`git diff -U0` "no line names" checks, each with a control that fires (`C22_` and `M18_`).

## Partition (by program)
`d2860/partition2860.py` checked A and B against each other, against X380 (`EntraTests.cs`), X382 (`ScrubOrderTests.cs`, stamped 04:35 at de5f5c8f), and against open PR files (0 open).
- It printed `PARTITION: 0 shared paths`, rc 0.
- Planting TT into X382's set FIRED: `B2860B vs X382: shared paths 1`, rc 1.
- B's census and A both use the Server test project: they are heavy neighbours on one slot, not a path conflict.

## Questions for Tuesday (defaults; none needs Kam)
- **A Q1:** C22 as 3 contexts, each cycling the six shapes (default), or 18 rows. **A Q2:** a 42-character key (default), or 42 plus 44. **A Q3:** a compile error is a STOP.
- **B Q1:** rows accent, Cyrillic and digit (default), or also a full-width letter. **B Q2:** the gate's FOUND 2 (C1 controls other than 0x85 at the END, graded "no action required") is not in this lane (default), or an M19 fact. **B Q3:** a compile error is a STOP.
- **Q-T:** the commission named the kits `B2860A_SEAT-<seat>_oxpd2-followup-<topic>`. I used X384 and X385.

## Step inputs (MEASURED LITERALS rule 4)
- Step 1 makes the lane, the tools copied from `<src>` (exists, sha256 as the B2854/B2855 S6, re-hashed 04:3x), the owned list, the message and the clone at S2.
- Step 2 edits BASE files.
- Step 3's JSON is written by the seat from the X379 or X381 JSON (exists, READ-ONLY) and needs Step 2's cells.
- Step 4 needs Step 2.
- Step 6's `--total` needs S2 and `--rules` needs Step 4.
- No step needs a later step's file.

## NEVER RUN / UNMEASURED
- Nothing was built, compiled or tested in OXPd, and no .NET was run at all.
- Uncompiled: A's four `if` lines (each inside X379's compiled section), A's C21 arm and C22, and B's M18/HostWith.
- PREDICTED: every per-row red and green under A's mutants, and B's M18 reds. Most of all, that `Uri.TryCreate` takes an `U+00E9` or `U+0430` host on .NET 10/macOS. B's green outcome does not depend on it (:223 refuses first on every platform); only its mutant kill does.
- Not read: panes, Jira, BACKLOG.md.

## Outside the fences
None. Writes:
- In `tuesday/briefs/`: the two kits, their two `.measured` sidecars and this report.
- In the session scratchpad `d2860/`: the GET tarball and its extract, hosted logs, readsum.py and partition2860.py.

No `cd`. No credential file was opened: GH_CONFIG_DIR was passed as a variable to `gh api -X GET` and to hosted3.py, which is GET-only. Reads in the OXPd tree were file reads of two lane folders' logs and JSON, plus `git cat-file -e` (read verb) on the lane clones. No repo, Jira, board or mail write.
