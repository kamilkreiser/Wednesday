STARTABLE: YES

# B2460 drafter report (kit for seat M183, MPS lane 4 round 2: F1 and F2 of gate B2452)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2460_SEAT-M183_mps-lane4-round2-f1-f2.md` (sidecar `.measured` beside it: 95 claims, 95 measured; `stamp_check.py <kit>` exit 0, run after the last kit edit). Unstamped: 10 lines read `____` (S0 to S8 and the last line); counted by `/usr/bin/grep -c -E '_''_''_''_'` -> 10. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2460/` (head tarball extract, `plan/` with the transform and the edited copies).

## BLUF
- The branch `b2435/m182-mps-lane4-issued-acceptance` is still at `a2cb2fd3001661aa9c17e55557fd14f119c0baed` (gh GET 14:15:33 and 14:18:32; one row under `matching-refs/heads/b2435/`, control without the slash shows the other lane's `b2435a/` ref). Open PRs 0. Main `52121bed` (#234, engine only; no path of this round).
- F1 is a swap of two existing lines (`QuotePersistenceTests.cs:102` and `:103`); F2 is a move of four lines inside `QuoteEndpoints.cs` (`:1352`, `:1353` up; the B2435 block and `MaxReferenceLength` down). Both were applied by Python to COPIES in scratch: expected git blobs `79c325cd...` (tests) and `70cea1f3...` (endpoints); numstat `1 1` and `2 2`; line and byte counts unchanged; sorted-lines equal for both files; added set equals removed set. The kit carries these as the seat's end-state check.
- The red-proof is the round-1 reviewer's own fault mK4, spelled out as one anchored line (`QuoteEndpoints.cs:915` anchor, occurs once). R0 fixed green, R1 old test + fault green (reproduces the finding), R2 fixed test + fault red, R3 committed tree green. Nothing was built or run by the drafter.
- Model: Sonnet, row C2 (`model-routing.md:92`), `claude-sonnet-5-5` (`models_latest.json:23`); launch carries `BRIEF_SEAT_LEVEL=sonnet`. Gate G2 (`:109`).
- Ends at READY, lands nothing (HOLDS says so; names card held per DELTA 1780).

## Facts re-measured (instrument; control)
- Refs/PRs/blobs: `gh api -X GET` under the project `GH_CONFIG_DIR` (account `kamilDatasec`); contents-API `.sha` equals `git hash-object` of the tarball files (`2b672643...`, `47a34131...`). Control: closed PRs `per_page=3` reads 3; the non-slash ref read shows 2 rows.
- Pointers: `grep -n -F` over the raw tarball files (markers 1337/1343/1348/1353, constant 1350/1351, anchor 915, test lines 94-107, 247, class 14). Test file: 12 `[Fact]` at the indented pattern, 0 at column 1.
- Panes: `tmux list-panes -a -F` at 14:16 shows `tuesday` and four `Datasec/OXPd2-X18x` panes; no MPS pane; the four `brief_seat.sh` process lines all name `OXPd_2`. `.tools` has no `.heavy-lock-*`, no `.git-lock`, no `b2460`/`m183` folder (`find -maxdepth 1` with positive control: it printed the two lane folders). No ports (no browser, no listener), so no port-block scan was needed.
- Toolchain: `dotnet --version` 10.0.404 via `DOTNET_ROOT=.tools/dotnet-10.0.404`; node not used in this round. `df -g` 727 GiB free. **load1 read 24.87 at 14:16** (above the heavy gate; the kit tells the seat the gate applies).
- Subject length 99, ASCII (python `len`).

## Chain inputs table (every step's inputs exist at BASE or come from an earlier step)
| Step | Inputs | Source |
|---|---|---|
| 1 Setup | S2 sha, origin SSH URL, deploy key, `2_Project_Files` identity | exist at base / stamp |
| 2 Baseline | clone at S2, toolchain, restore cache | Step 1 |
| 3 Predictions | Step 2 totals | Step 2 |
| 5 R1 | scratch clone of S2, the mutant text (in the kit) | Step 1, kit |
| 6 Fix, R0, R2, R3 | edited two files, scratch clone of the edited tree, whole suite | Steps 1 and 5 |
| 9 Checks | head blobs (kit), edited files, `git diff` | Steps 1 and 6 |
| 10 Commit, 11 Push | Steps 6 and 9, deploy key, S2 | earlier steps |

## D-decisions
- D1: the constant `MaxReferenceLength` moves with the block (the verdict's remedy names it, `VERDICT.md:74`); the commission's `:1343` to `:1348` names only the block. See Q1.
- D2: the blank line `:1342` is dropped and one blank follows the moved `END WORDS-PENDING B444`, so the line count stays 1840 and the sorted-lines check passes exactly (a first layout kept the blank and added one line; rejected).
- D3: no web run; no new test; counts pair = Engine/Import/Api totals before and after, expected equal (743/198/3749 RELAYED from the verdict).
- D4: no Jira read (no ticket scope in play); the PRIOR-WORK section says so.
- D5: seat model Sonnet (C2) because every changed line is spelled out; Opus not needed.
- D6: `TMPDIR` is required outside any git work tree for the whole run (the round-1 environment red, `VERDICT.md:25`).
- D7: the kit gives the expected result blobs but NOT the transform script; the seat writes its own (a different blob needs the sorted-lines proof, else STOP).
- D8: S2 is the BRANCH head, not main; the REFUSE list refuses if the ref or either file blob differs.

## Q-questions for Tuesday (each with the default already in the kit)
- Q1 (STOP-class, in the kit): F2 scope. Default: move the B2435 block AND the `MaxReferenceLength` summary and constant (gate remedy). Alternative: the six-line block only (commission wording); then the expected blobs change and I would re-measure.
- Q2 (STOP-class, in the kit): the same warm-up shape at `SourceLifecycleTests.Activate.cs:96`, `SourceLifecycleTests.Rollback.cs:22`, `QuoteApiTests.Home.cs:367` (printed by me; each a `// MPSCALC-237 ... compare from here` line). Default: leave them; the verdict does not rate them a finding.
- Q3 level sonnet; Q4 dotnet only, no web; Q5 counts equal; Q6 TMPDIR outside a tree; Q7 G2 with the planted fault re-run on the pushed head. All defaults are in the kit.
- Q8 (new, not in the kit): should the G2 gate kit also re-run the gate's other mutants (mR1, mA3, mI2, mW1) on the new head? Default: no, the diff touches no code they plant in; only mK4.
- Q9 (new): the word-pack tooling. The verdict says no tool parses `.cs` markers; if Tuesday's own pack cut reads markers, the new layout (B444 at :1337-:1343, B2435 at :1345-:1350) is what it will see.

## UNMEASURED (by the drafter)
- Any build, test or mutant result: R0 to R3, the filtered totals (1 for the single test, 12 for the class), the counts pair, and whether THE MUTANT line compiles (`v` and `UpdatedAt` are DERIVED from `QuoteEndpoints.cs:910` and `:483`).
- That the swap arms the guard (DERIVED by reading `Reads`: quote reads come before proposal reads; the reviewer measured the unfixed side only).
- `TMPDIR`-outside-a-work-tree on the seat's machine; the three-heavy-lock holder state at launch.
- Sidecar lines for pure instruction literals (paths, flags, status words) record a program count of the kit text, marked as instruction text, not a seat-matched tool output.

## Outside-the-fences disclosure
- One `git -C '<project>/2_Project_Files' config --local --get user.email` run (a read verb not on the rules list, in a project repo): printed the configured address, rc 0; recorded in the kit's intro. No other git command in a project repo.
- `git rev-parse --is-inside-work-tree` run in the TUESDAY scratch folder and in a new empty scratch dir `/private/tmp/claude-501/d2460-nogit` (created by me, to get the control rc 128). `git hash-object` and `git diff --no-index` over scratch copies only.
- Tarball of the branch head extracted whole into scratch with `--exclude='*/Source_Documents'`; I opened no file under `Source_Documents/`, `.local/`, `3_Access_Keys/` or `4_Credentials/` (the `gh` config dir was used only as the environment variable).
- Read the round-1 seat's STATUS (`1_Project_Definition/Briefs/2026-12-02_B2435B_M182_STATUS.md`) for the READY line, toolchain form and counts. No decision card read, no `decision_queue.sh`, no Jira, no mail, no Artifact/Docs tool. `ps` listing printed four OXPd seat command lines (read only).
