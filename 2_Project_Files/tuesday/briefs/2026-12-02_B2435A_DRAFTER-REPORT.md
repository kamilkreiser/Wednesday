STARTABLE: YES

# B2435 lane A (seat M181) drafter report: MPS M2, MPSCALC-360 `UsageOnly` under Tuesday's R1 (a)

Kit: `tuesday/briefs/2026-12-02_B2435A_SEAT-M181_mps-360-usage-only.md` (513 lines, 10 stamp slots, 0 non-ASCII lines), sidecar `.measured` (108 claims, 108 measured; `stamp_check.py <kit>` rc 0 at the last run, 09:59 by `date`). Scratch: `fleet/state/s359/d2435A/` (tarball of main, prototype trees `red/`, `head/`, `pyrun/`, `apirun/`, `mut-mU1..7/`, `logs/`, the three scripts, `t360.json`). Clocks by `date`: first 09:39:52, last read before writing 09:54:29, sidecar finished 09:57:57 AEDT 2026-12-02.

## BLUF
- An engine-only kit for Tuesday's R1 (a): append `UsageOnly` (integer 4); a usage-only DEVICE line extends like a per-device line, counts in X-25 pages and devices, X-27 shortfall and X-28 supplies profit, and counts 0 in line cost, margin and sell, every total, the rebate, the tier pool, the device count and, off a group, the X-38 fee. A non-device usage-only line gets the existing `INVALID QUANTITY RULE` code and text. The reconciler gets its own expression. New register row X-47. No Api, DTO, contract or web file. One commit, 5 paths.
- Every edit is frozen in `apply_edits_m181.py` and was run on scratch copies of main `10b7bbdc`. Results: red 8 of 12 new rows (the 4 non-device rows pass at base by design), green 12 of 12. Engine project 743 -> 755. In Release the whole solution is green: Engine 755, Import 198, Api 3713, 0 warnings. 7 mutants, each turns red exactly the rows the kit names.
- The off-group fee reading has its own cell, `X47_off_a_group_the_fee_counts_only_the_devices_that_carry_money`. The kit names it for the G1 gate (Q1, Q8).

## Facts re-measured (instrument; control)
- MPS main `10b7bbdcec0f0da1b9cb5754902a5f0f90ca0596` (`gh api -X GET git/ref/heads/main`, 09:40:09). It is unchanged from the analysis. 12 of 12 check runs success. Open PRs 0 (the 3 newest PRs listed, 233 to 231).
- `matching-refs/heads/b2435`: 0 rows (control `heads/b2335`: 1). PR search for MPSCALC-360: 0 (control MPSCALC-359: [155]).
- Jira MPSCALC-360: Backlog, 0 comments (GET; control MPSCALC-361 reads Done).
- The Api cannot spell the rule. `QuantityRuleDto` has 3 members (`Dtos.cs:706`), and `PurchaseMapping.Engine` maps 3 names. So the STOP condition "the Api must name the member" did NOT fire. The existing Api cell that refuses `"usageOnly"` (`QuoteApiTests.QuantityRule.cs:25`) stays green (Api 3713 passed).
- One existing test line must change: `ComponentQuantityRuleTests.cs:633` lists `"UsageOnly"` as a non-member. MPS #155 dropped `"PerSite"` from the same list (read in its diff). The kit replaces the name with `"VolumeOnly"` so the cell is not vacuous.
- Heavy locks: none (`ls .tools`, 423 entries). No `Datasec/MPS-` pane (tmux). Disk: 735 GiB free.

## Chain table (each step's inputs, made by an earlier step or present at base)
| Step | Inputs | From |
|---|---|---|
| 0 | the kit (stamped) | Tuesday |
| 1 | origin main, Jira, clone | base / network |
| 2 | clone at S2, toolchain | step 1, `.tools/dotnet-10.0.404` (base) |
| 3 | base counts | step 2 |
| 4 | `apply_edits_m181.py` (kit block), clone | kit, step 1 |
| 5 | clone after T, `S,D` edits, `mutate_m181.py` (kit block) | step 4, kit |
| 6 | edited clone | step 5 |
| 7 | `mut-<m>` copies | step 5 |
| 8 | base tree (a scratch checkout of S2), head clone, `scans2435a.py` (kit block) | steps 1, 6, kit |
| 10-11 | commit, deploy key | steps 6-8, base |

## D-decisions (the drafter's, inside R1 (a); each is a Q in the kit)
- D1: the usage-only line forms no unit price and raises no pricing issue. A sell override on it is not read (Q4).
- D2: on a group, `QuantityPerDevice` is set as on a per-device line (Q5).
- D3: the non-device check runs after the line resolves. It stops the quote through the X-33 early return, using the existing code and text (Q6).
- D4: one commit; no engine version bump, as MPS #155 did (Q7, Q9).
- D5: model row C2 Sonnet (`model-routing.md:92`); gate G1 Opus (`:108`) (Q3, Q8).

## Q-questions for Tuesday (defaults assumed in the kit)
- Q1 (STOP-class): the counting as frozen, the off-group fee included. Alternative: the fee counts usage-only devices off a group.
- Q2 (STOP-class): the seat pushes; Tuesday lands.
- Q3: Sonnet (C2); Opus (C3) only if a number-affecting engine rule counts as a money DESIGN surface.
- Q4: no unit price or pricing issue, no override read.
- Q5: QuantityPerDevice set on a group.
- Q6: the existing refusal.
- Q7: one commit.
- Q8: G1 Opus.
- Q9: no version bump; the seat prints its counts.
- For Tuesday at the stamp: lane B's M182 kit did not exist at drafting. The partition against it is DERIVED from the analysis section 7 item 3 (Api, contract and web paths only). S4 asks Tuesday to re-read it.

## UNMEASURED
- The `S,D` split of the apply script as a separate run. The drafter ran `T` alone and the whole pass; the selector logic is the B2335 script's.
- A separate `dotnet build` of the Engine test project (the drafter built it through `dotnet test`).
- The python CI job: only `scripts/tests/test_sdk_pin.py` ran (OK). The others and the bicep-dependent infra tests did not run.
- No web job (no web file changes).
- Where the frozen text compiled: only in the drafter's scratch copies, never in the project. The kit's Step 5 compiles it and each mutant before the first green run.
- The gitleaks runs (the seat's).
- The lane B kit's paths.

## Outside-the-fences disclosure
- Builds and tests ran in the drafter's scratch folder (outside every project folder) with the project's own `.tools/dotnet-10.0.404` binary and the machine NuGet cache, offline. No project lock or heavy slot was taken. Load1 was 7.4 to 8.6. The whole Api run took 7 m 5 s.
- One scratch copy (`apirun/`) was `git init`-ed and committed with a scratch identity (`-c user.name=scratch`), inside the scratch folder only, because the Api test host needs a work tree. It is not a project repo.
- `ls -d` of the one file name `3_Access_Keys/github_deploy_rw` was run to confirm it exists. Its contents were not read and nothing else in that folder was listed.
- The Jira helper is a copy of the analyst's `jira_fetch.py`. It reads `4_Credentials/.env` in-process by name; no token was printed.
- The project's local `CLARIFICATIONS.md` (stale checkout) was read at line 674 only (D-06, matching Tuesday's quote). The project `CLAUDE.md` was grepped for the landing rule (no hit; the landing rule is RELAYED from kit B2335).
- One stamp-check output file was briefly written to `/tmp` and then moved into scratch.
- The kit embeds the B2335 name-scan list inside `scans2435a.py`, as B2335 did. Those are the only person-name hits in the kit text (1 each).
- No card read or listed. No write to any project, repository, tracker, board or mail.
