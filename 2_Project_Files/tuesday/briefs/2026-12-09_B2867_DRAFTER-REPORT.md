STARTABLE: A X386 OX1 YES | B X387 OX2 YES | C X388 OX3 YES | D X389 OX4 YES (all four after the Stamp; none needs a word from Kam; A, C and D carry a Q1 default Tuesday answers at S4)

# B2867 drafter report (Wed 2026-12-09, commission `2026-12-09_B2867-B2868_KITS-SWEEP-0620_COMMISSION.md`, lanes OX1-OX4 of SWEEP-0620)

## BLUF
Four OXPd kits are written, each with a `.measured` sidecar, and `stamp_check.py` exits 0 on all four. Each kit is one seat, one branch and one commit. Two are G1 and two are G2. Every edit is frozen as text, but none was compiled: I hold no lock, so I ran no .NET build or test. Since drafting, main has moved 9514b96a -> 73d3dd68: X384 landed as #265, which changes one file (`PanelPhoneSignInCellTests.cs`), and no kit uses that file. The kits cite their lines at 9514b96a, and those lines still hold. S2 should be stamped at 73d3dd68, or later if main moves again.

| Kit | Path (bytes) | Lane | Owned paths | Gate | Model | Hosted `--total` |
|---|---|---|---|---|---|---|
| A X386 | `2026-12-09_B2867A_SEAT-X386_oxpd2-secret-put-held-file-bound-before-read.md` (15881) | OX1, BACKLOG 425 | M `tests/Datasec.Suite.Server.Tests/Oxpd1OnboardAgentVerbTests.cs` | G1 secret handling | Opus, row C3 `:93`; `OXPd_2/CLAUDE.md:7` agrees | S2 + 2 |
| B X387 | `..._B2867B_SEAT-X387_oxpd2-onboarding-readme-k6-notwritten-ends.md` (11287) | OX2, BACKLOG 429 README half | M `src/Datasec.Suite.Onboarding/README.md` (line 118 only) | G2 docs | Opus by CLAUDE.md:7 (row C2 `:92` says Sonnet; the project wins, Q1) | S2 + 0 |
| C X388 | `..._B2867C_SEAT-X388_oxpd2-server-signin-refresh-subject-and-broken-store.md` (20393) | OX3, BACKLOG 227 | M `tests/Datasec.Suite.Server.Tests/SignInCellTests.cs`, M `tests/Datasec.Suite.Server.Tests/SignInFakes.cs` | G1 sign-in security | Opus, row C3 `:93` | S2 + 3 |
| D X389 | `..._B2867D_SEAT-X389_oxpd2-lab-print-stub-dispose-cuts-delay.md` (15374) | OX4, BACKLOG 428 point 2 | M `tests/Datasec.Suite.Lab.Tests/Print/PrintStub.cs` (only if R99 > 1000 ms) | G2 test infra, load-sensitive | Opus by CLAUDE.md:7 over C2 | S2 + 0 |

Model ids come from `0_Brain/dashboard/data/models_latest.json:17` (`claude-opus-5-5`). Every launch line carries `BRIEF_SEAT_LEVEL=opus`.

**Size:** the kits run from 11.3 to 20.4 KB, above the 6-10 KB band of the older commissions. C is the largest because it carries 67 frozen lines of cells. The form kits X384 and X385 were 16.6 and 15.0 KB.

## Facts re-measured (instruments)
- **Main by GET** at drafting: `9514b96aa9c235e587834ecff927cd2e36e9604c` (#264). Compare from 9514b96a gave ahead 0 and 0 files at about 06:31. At 06:48 main read `73d3dd68` (#265, 1 file: `tests/Datasec.Suite.Server.Tests/PanelPhoneSignInCellTests.cs`). Open PRs: 0 at both reads.
- **Hosted totals, MEASURED** from the job logs of 9514b96a's push run 48141204665 (`gh api -X GET --allow-escape-sequences .../actions/jobs/<id>/logs`):
  - linux and windows each print `total: 5932` twice;
  - rules prints `RULES: clean (1172 files)` and `Ran 162 tests`;
  - skipped is 4 on linux and 21 on windows;
  - GUARD is clean on 48/46 files (linux) and 49/47 (windows).
- **Hosted total at 73d3dd68 is DERIVED, not measured:** 5932 + 4 (X384's 4 rows) = 5936. Its push run 48146186918 was in_progress at 06:48. The stamp should measure it.
- **Seats:** in `tuesday/briefs/` the highest `SEAT-X` is X385 (`ls | grep -o 'SEAT-X[0-9]*' | sort -n`). A content grep for `X38[6-9]` over the 12-08 and 12-09 files hit only the commission. So X386-X389 are mine. None of my kit names existed before I wrote them.
- **Tools `<src>`** (`fleet/state/s487/d2830/kit-tools-a`): `shasum -a 256` matches the S6 of X384 and X385 for all five files. The values are clone.py 6dc83945...8f62, heavy.py df9add82...8249c28, hosted3.py 969fe376...ae44ce, mutants_c3.py 08e43be7...4ec27 and words.py 1863886b...217ea.
- **Other checks:**
  - `OXPd_2/.tools/dotnet/dotnet --version` printed 10.0.404.
  - `matching-refs/heads/b2867` read 0; the control `heads/b2860a` read 1.
  - There is no `b2867` folder under `.tools`.
  - X384 and X385 STATUS end in READY, and X383 STATUS reads `READY B2855D-X383`.
  - BACKLOG 429 is filed at `BACKLOG.md:3383`, so OX2's start condition is met.
- **READY lines:** `READY B2867<x>-X38<n>: <sha40>` matches `tuesday/tools/status_watch.sh:56` `"READY B"[0-9]*` (sed -n 56p), and so does the HANDOVER form.
- **Partition** (`partition2867.py` in my scratchpad): it reads every path token of 12 live kits: X384, X385, X380, X383, N229-N231 and B2868A-E, which existed at the end.
  - OX1, OX3 and OX4 are free.
  - OX2 printed SHARED twice, and both are mentions, not owned paths. One is with X383, whose N6 finding was filed as item 429. The other is with all five B2868 kits, which hold the bare name `README.md` (5 hits) in other repositories, NexusAI, MPS and Composer.
  - No path appears in two of my lanes (0). The planted `PanelPhoneSignInCellTests.cs` printed SHARED, so the control FIRED.
- **Read lists** were summed by program over the files at 9514b96a: A 32582, B 23990, C 55075, D 26527 bytes, plus the kit. All are well under 250 KB.
- **Frozen texts:** I applied every rule to a scratch copy of BASE and diffed it with `git diff --no-index -U0`, counting with python and excluding the header lines:

  | Kit | Removed | Added |
  |---|---|---|
  | A | 0 | 29 |
  | B | 1 | 1 |
  | C, `SF` | 2 | 10 |
  | C, `SC` | 0 | 67 |
  | D | 6 | 19 |

  Non-ASCII bytes added: 0 in every kit. Each kit's fenced block is byte-equal to the scratch text (python compare: True for A, B and C).
  - **B's count needs a different pattern:** the K6 line starts with `- `, so a `^-[^-]` count reads 0 removed. Kit B says so and gives the right count.
- **Banned tokens** (the X384 06:15 lesson): I grepped every CHECKS ban over the changed lines, removed lines included, of each scratch build. Each ban read 0, and each control fired:

  | Kit | Banned (0 each) | Control |
  |---|---|---|
  | A | `OV08_`, `OV10_`, `OV11_`, `EV0` | `OV12_` 1 |
  | B | `K5:`, `K7:` | `K6:` 2 |
  | C | `S04_`, `S17_`, `S21_`, `S27_`, `HeldAnswers` | `S28_` 1, `S29_` 1, `RefreshObjectId` 3 |
  | D | `R07_`, `R12_`, `SeenAfterAsync` | `_stopping` 4 |

- **words.py** (the seat's own scanner, `<src>/words.py`) found `WORDS: clean (9 files)` across the four added-line sets and the four subjects. `--control` printed `CONTROL FIRED: 13 of 13`.
- **Mutant OLD texts** were counted with python `str.count` at 9514b96a. Each is 1:
  - A: `VB:168`, `:185`, `:373`;
  - C: `ER:51`, and `EC` `        catch (Exception)\n`.
- **Kill census, by csproj reference:**
  - `Oxpd1OnboardAgentVerb.cs` is reached by the Server tests only. `Lab BoundaryTests.cs` names the Server csproj, but as text.
  - `Identity.Entra` is reached by Entra.Tests directly and by Server.Tests through Server. Kit C runs the Entra project under each mutant as RECORDED, with no predicate, so the census covers the whole project and claims no red set.

## D-decisions (mine)
- **D1, OX1:**
  - **Why `:185` gets no row:** it cannot be killed by a row of its own. A file under the bound when its length is read cannot grow before the read without a seam, and `SecretPutAsync` takes only args, a store and a writer. So kit A records it as a limit, with a survivor run in Step 4.
  - **How `:168` gets a kill:** a file held open with `FileShare.None` makes the read fail. Then 1025 bytes reads `value shape` with the `:168` bound and `file` without it. A held 1024-byte row is the platform control.
  - **The open premise:** that .NET's FileShare.None blocks the read on macOS and Linux is PREDICTED, not measured. It is Step 2's STOP. The nonascii kill is the mutant `mHighBytesTaken` (`or 0x7F`); there is no new row.
- **D2, OX3:** the sweep's open question was how a cell gets a refresh. Kit C uses `ITokenBroker.GetNewTokenAsync` (force), so no clock is needed. Moving the clock would meet the 330 s idle bound first (DERIVED from `AgentHandlers.cs:85`). Half 2 was confirmed not covered: `Broken` is used 0 times in `SC`. It uses the existing `MemorySecretStore.Broken`, so no new fake store is needed.
- **D3, OX4:** R12 itself waits for the record before it disposes (`PT:201`), so its own dispose is PREDICTED not to wait. Kit D times two scratch cells that are never committed: R98 (R12's shape) and R99 (dispose inside the delay). It changes the stub only if R99 is over 1000 ms. If not, it STOPs and asks Tuesday to close by record.
- **D4:** every kit uses the X384/X385 form: S1-S7 plus `READ-WHOLE-BY-TUESDAY: ____`, with 8 runs of four underscores each.

## Q-questions for Tuesday (defaults; none is Kam's)
- **A Q1:** (a) `:185` becomes a named limit and the seat goes to READY. The alternative is to STOP before the commit, which is the sweep's literal "STOPs with the answer". Default (a), because the commit is still the owed proof for `:168` and nonascii.
- **A Q2:** (a) the nonascii kill is a mutant only.
- **B Q1:** (a) Opus.
- **B Q2:** (a) name the `Yes`-arm write throw.
- **B Q3:** (a) do not name the old slot of a rotation.
- **C Q1:** (a) `GetNewTokenAsync`.
- **C Q2:** (a) keep the post prompt.
- **D Q1:** (a) Opus.
- **D Q2:** (a) the bound is checked on R99.
- **D Q3:** (a) no committed timing cell.

## Chain inputs (DRAFTER_RULES MEASURED LITERALS 4)
Every step's inputs exist at BASE or come from an earlier step:
- the five tools come from `<src>` (S6);
- `mutants_x373.json` exists in `.tools/b2836c-x373/scratch` (sha256 `d74d6cf1...2b0d`, MEASURED);
- the clone is made at Step 1;
- the cells and scratch cells are written in the step that runs them;
- the mutants are applied to the built clone;
- the hosted figures come from S2.

## UNMEASURED / never run
- **Never built or run:** no .NET build, test or mutant was run by me, so no compile of any frozen text, cell or mutant.
- **Predicted, not measured:**
  - A: FileShare.None blocks a read on this Mac;
  - C: the S28 and S29 rows, and that `when (form is null)` compiles with warnings treated as errors (`Directory.Build.props:6`);
  - D: the R98 and R99 figures.
- **Hosted total at 73d3dd68:** not measured (run in progress).
- **Never run on a real output:** no kit's STOP checks. Each kit's first paragraph says so.
- **Not read:** RD, MPSCALC and PCOMP. They belong to B2868.

## Outside the fences
- **What I wrote:** the four kits, the four `.measured` sidecars and this report. Scratch went to the session scratchpad: the tarball, the frozen builds, `partition2867.py`, `readbytes.py` and `measure.py`.
- **What I only read:**
  - OXPd `BACKLOG.md` (root), `CLAUDE.md`, the `.tools/b2836c-x373` and `b2854d-x379` JSONs, and X383/X384 STATUS tails;
  - GitHub GETs under the OXPd_2 `GH_CONFIG_DIR`, passed as a variable.
- **Runs and reads I avoided:**
  - I invoked one project-side tool, `words.py` from `<src>`, on scratch files only.
  - I opened no `.env`, no `3_Access_Keys` and no other project. I made no Jira, mail or card call.
  - One hook refused a `=====` separator; I re-ran the command with `----`.
