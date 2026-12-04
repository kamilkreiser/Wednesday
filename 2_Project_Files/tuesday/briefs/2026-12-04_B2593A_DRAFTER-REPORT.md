STARTABLE: yes — kit X247 (OX5 Jobs library): owed 279 and 281 re-measured OPEN at main f5cb3f89 (no Jobs commit since PR 130 / PR 159) and built as 4 modified files (a summary, the README, two test files; no product code line), 9 new cases, 8 mutants, RP-N for N11; nothing held under the token word; stamp_check rc 0, 146 of 146 claims measured

# Drafter report B2593A (commission B2593, lane A, seat X247, sweep lane OX5)

Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2593A_SEAT-X247_oxpd2-jobs-reconcile-owed-and-n11.md` (**61966 bytes**, 9 slots, `grep -c` of four underscores -> 9) and its `.measured` sidecar (146 lines, 0 TODO). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s387/d2593A/`. Drafted from 22:12:17 AEDT (first `date`) to 22:28:50 AEDT Fri 2026-12-04 (this file's `date`).

## BLUF
- **The build:** ONE commit, 4 MODIFIED paths, 0 added: `src/Datasec.Suite.Jobs/PrintJobSender.cs` (summary of `SendReconciledAsync` only), `src/Datasec.Suite.Jobs/README.md` (the state sentence and the Limits bullet), `tests/Datasec.Suite.Jobs.Tests/PrintReconcileTests.cs` (PR10, PR11, seven fake-printer Get-Jobs steps), `tests/Datasec.Suite.Jobs.Tests/HttpIppTransportTests.cs` (N11's body). No csproj, lock file, type or reference, so no REFLIST CENSUS is owed. PREDICTED: Jobs executable `Total: 170` -> `179`; hosted total `4854` -> `4863`; rules `1112` unchanged.
- **The edits are FROZEN as data, not prose:** `seat-tools/edits_x247.json` (9 rows) applied by `seat-tools/apply_x247.py`, which the drafter RAN over BASE's four files (9 of 9 applied) to produce THE FILES' AFTER sha256. The seat's Step 7 checks are `seat-tools/checks_x247.py`, RUN by the drafter over its draft: `CHECKS: 5 of 5 PASS`, `CONTROLS: 6 of 6 FIRED`. So the only NEVER RUN STOP-severity items are the compile (no lock), the test runs, the mutant run and RP-N.
- **Reading total for the seat: about 161 KB** (DERIVED by `wc -c`): kit 62.0, `<project>/CLAUDE.md` 12.2, the two BACKLOG items 4.1, `PrintJobSender.cs` 130-340 10.4, README 100-165 6.6, `PrintReconcileTests.cs` whole 18.0, `HttpIppTransportTests.cs` three ranges 7.6, `ManualClock.cs` 5.9, `FakeTransport.cs` 115-145 1.2, the edits json 8.9, kit X216's named sections about 21.6 (header 3.7, STANDING LINES and HOLDS 12.9, Steps 1 and 6 about 5, estimated), kit B2259's HEAVY 2.9. Kit X245 was about 170 KB.
- **Lock:** ONE heavy slot of `<project>/.tools/heavy-slots` (reads `2\n`). As the X245 drafter found, `launch_when_cool.sh` has no OXPd slot rule (0 lines of 94 match `oxpd|heavy|slot`, control `load` 13); the slot rule lives in `heavy.py`'s header lines 7 to 17. The kit's launch line says Tuesday launches only after X245 or X246 frees a slot.
- **Learned from today's seats:** K3 refuses three double quotes in an added line and the lane writes no verbatim string (so the X240/X241 false positive cannot arise); every PRIOR-WORK STOP count is a `git grep` over the repo at BASE with its exact command (none over the Briefs folder, the 12-04 s373 ledger row), and the drafter's own value for each over the tarball is in `<d>/priorwork.txt`.

## Sweep items, re-measured at main `f5cb3f899304f749adeaa15e7904663bbd000013` (GET 22:12; PR 170's squash; no open PR; check-runs all success at 22:21)
| Item | State | The read |
|---|---|---|
| 279 state rule | **OPEN** | `PrintJobSender.cs:177` "a job found is the result;" (no state); `:225` returns any found job; README `:121` likewise; `whatever its state` 0 (control 1). PR06 rows are states 3 and 9 only. |
| 279 Limits bullet | **OPEN** | README `:163`-`:164` say the host does not use the library and that the panel's print calls `SendAsync`; at BASE `ScanRoutes.cs:95`, `PanelRoutes.cs:674`, `PanelPrinter.cs:53`/`:62` use it. `SendReconciledAsync` is named only in the library itself; `.Sweep(` 0 files under `src/`. |
| 279 job-list cells | **OPEN** | Fake printer Get-Jobs steps: list, lose, refused, dup, noname (`PrintReconcileTests.cs:315`); no other request id, busy, range or name-value/tag step; `FindJobAsync` called directly only at `:223` (argument refusals). |
| 281 N11 | **OPEN** | `HttpIppTransportTests.cs:202`-`:213` at BASE still sends on the machine's clock (2 s) and counts at once; the Jobs tests' last commit is `b7757fef` (PR 159; whether it touched N11's lines was not read); `ManualClock` 0 hits in the file (control 1). |
| Commits since PR 130 | none on `src/Datasec.Suite.Jobs` (last `4d19333a`, PR 130); tests last `b7757fef` (PR 159) | `gh api commits?path=` |
| Held under the token word | **none** | no edit reads, stores, logs or relays a token |

## D-decisions (each a Q at the stamp)
- D1 the summary says the state rule; D2 R1 the README says it; D2 R2 the Limits bullet says what the host calls; D3 PR10, PR11 and the fake printer's steps; D4 N11 on the signal and the test clock.

## Q-questions for Tuesday (each with the default I recommend)
- **Q-A1 (STOP-CLASS):** close 279's state half by SAYING and pinning the rule, not changing it. **Recommend the default**: no caller of `SendReconciledAsync` exists; the host's sender caller (`IppPanelPrinter.Taken`, `PanelPrinter.cs:77`) already counts canceled/aborted as not taken.
- **Q-A2:** replace the Limits bullet (not delete). Recommend default.
- **Q-A3:** fix N11 now (owed text's second option) rather than wait for a second sighting. Recommend default.
- **Q-A4 (STOP-CLASS):** every Jobs test red in the lane's tree is a STOP, N11 included. Recommend default.
- **Q-A5:** ONE G2 gate (no product code line changes). Recommend default.
- **Q-A6:** READY by Step 0 + 150, push by + 130 (about 90 min heavy, slots shared). Recommend default.
- **Q-A7:** names X247 / `b2593a-x247` / branch `b2593a/x247-jobs-reconcile-owed-and-n11` / pane `Datasec/OXPd2-X247`. `ls briefs | grep -i -c X247` printed 0 at 22:12 (control X245 3), and so did X248; 0 branches or `.tools` names hold x247/b2593.

## Facts re-measured with instruments (all in `<d>/`)
- `base.tgz` / `base/` (1368 entries, 0 key paths); `owed_279.txt`, `owed_281.txt`; `lines.txt` (every `file:line` the kit cites, by `grep -n -F`); `meas.txt` (M1-M24); `priorwork.txt` (PW1-PW5 with controls); `partition.txt` (0 hits against X245, X246, X248, X239; controls 1 and 1); `closed_prs.tsv`, `branches.txt`, `jobs_commits.txt`; `draft/` (THE FILES after the edits; `mutants.tsv` 8 of 8 OLD count 1, `checks.txt`, `checks-control.txt`, `added.txt` 82 lines); `rpn-base.txt`, `rpn-draft.txt` (the RP-N row applies once to BASE's and the draft's N11 file).
- Jobs test census at BASE: indented `[Fact` 69, `[Theory` 26, `[InlineData(` 101, MemberData/ClassData 0, column-1 0 -> 170 (equals owed 281's relayed "Total 170"). On the draft: `[Theory` 28, `[InlineData(` 110 over the two changed files' +2 and +9.
- Hosted numbers of BASE's push run read by me with `grep -o` from the job logs that the X245 drafter saved (`fleet/state/s386/d2592A/hosted/`, read only): total 4854 both legs, skipped 4/21, guards 48/49 (46/47), rules 1112, Ran 154; Jobs assembly 4.9 s linux, 10.8 s windows.
- Toolchain: dotnet `10.0.404`, gitleaks `8.30.1`; heavy-slots `2\n`; load 4.12 at 22:22; 685 GiB free.
- Tool hashes: the five copied tools equal kit X245's list (shasum); my five files hashed after their last write (in THE TOOLS block). `heavy.py` is NOT in `<src>`: Tuesday places it (S8; X245's copy `df9add82...`).

## Chain inputs (every input exists at BASE or comes from an earlier step)
| Step | Inputs | From |
|---|---|---|
| 0 | kit, Stamp S1-S8 | Tuesday |
| 1 | `<src>` + heavy.py; origin; S2 | drafter scratch; Tuesday S8; GitHub |
| 2 | files at BASE | Step 1 clone |
| 3 | edits json, apply tool | `<src>` copied in Step 1 |
| 4 | built BASE, Step 3 files, rpn json, empty keep-compile | Steps 1, 3 |
| 5 | compiled tree, mutants json, empty keep | Steps 3, 4 |
| 6 | green tree | Step 5 |
| 7 | staged tree, checks tool, words.py, message file | Steps 6, 1 |
| 8 | commit, origin/main, hosted3.py, S2 | Steps 7, 1, stamp |

## UNMEASURED
- Whether the frozen C# compiles (no build: no lock held by a drafter); whether the 8 mutants MATCH; RP-N (a)'s exact failure text (PREDICTED `The collection was empty`); the Jobs executable's local run time; X248's own file list (its kit was not on disk); whether a Kestrel TLS start under heavy load can pass the 10 s `Guard` before the stub's signal (N11 now waits up to 10 s real time for the signal; the landed N01 runs the same path inside the same guard).
- The `-method` selector on the Jobs executable (RELAYED from X182's and X245's STATUS on the Lab executable only).

## Outside-the-fences disclosure
- Written: the kit, its `.measured` sidecar, this report, and files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s387/d2593A/` only (including `seat-tools/` with five copied tools and my five files, `tools/` with my generators, `_old/draft-1` (the first draft moved aside, not deleted), and `scratch_m_base.json` (a second json written by a re-run over BASE, unused)). Nothing in any project folder, no Jira, GitHub or board write, no mail, nothing in `/tmp`. Lane B's (X248) files untouched.
- Read outside my scratch: the commission, DRAFTER_RULES, B2580, B2581, B2561, kits X245 (whole, stamped and `.pre-stamp` tail) and X246 (OWNED PATHS and THE FILES sections), the X245 drafter report head, the ledger rows of 2026-12-04, kit file headers of X216 and B2259 (line numbers only), the X245 drafter's saved hosted logs and seat-tools (hash and `mutants_c3.py` source), OXPd `BACKLOG.md` (items 279-282 and the census), `CLAUDE.md` (lines 7 and 82), `.tools/` listing and `heavy-slots`, two STATUS files by `grep` (X182, X245) for the `-method` form. One `tmux list-panes` read (0 OXPd2 titles on the socket it saw). No card was read. One refused command: an `rm -rf` of my own scratch draft folder was refused by the no-rm hook before it ran; I moved the folder to `_old/` instead.

LAST READ: 22:28:50 AEDT 2026-12-04
