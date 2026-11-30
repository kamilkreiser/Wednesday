STARTABLE: YES (with Q1's default stamped: the source change and the whole fixture rework in this one kit)

# B2335 DRAFTER REPORT: kit SEAT-M180, MPS MPSCALC-233 Part B ("create and edit refuse a taken reference")

Kit: `tuesday/briefs/2026-11-30_B2335_SEAT-M180_mps-233-part-b-create-edit-ref.md` (849 lines, 99597 bytes, 10 stamp slots of four underscores) and its sidecar `.measured` (145 claims, 145 measured; `stamp_check.py <kit>` rc 0 at 17:11:44 by `date`). Scratch: `fleet/state/s349/d2335/` (the tarball of main, the prototype trees, every log named below, the card's `show` output, my Jira GET helper and its output). Reads and runs went from 16:27:53 to 17:11:55 AEDT on Mon 30 Nov 2026 (both from `date`).

## BLUF
- **The fixture rework is frozen whole: on today's main, the whole Api project goes from 158 failed to 0 failed.** Main moved to `1cf29eae` when MPS #231 (Part A) landed at 01:12:18Z. Each stage below is the whole Api project under the project's own command (`dotnet test tests/MpsCalc.Api.Tests/MpsCalc.Api.Tests.csproj`, Debug, from a git work tree), MEASURED:
  - Base, no edit: `Passed!  - Failed:     0, Passed:  3695, Skipped:     0, Total:  3695`.
  - Source edits S1 to S5 only: `Failed!  - Failed:   158, Passed:  3537, Skipped:     0, Total:  3695`. (B2298 measured 164 on `c295071b`; MPS #231 had already changed three of those cells.)
  - Source, fixtures F01 to F28, the nine new cells (two hosts) and the docs: `Passed!  - Failed:     0, Passed:  3713, Skipped:     0, Total:  3713`.
  - Also green at head: the solution test run in Release (Engine 743, Import 198, Api 3713, each 0 failed); the Release build with 0 warnings; the whole vitest run (149 files and 1750 tests); eslint rc 0; tsc -b rc 0.
  - Intermediate counts, for the gate: F01 to F09 left 80 failed; F01 to F17 plus the cells left 54 (of 3713); F01 to F25 left 6; F01 to F27 left 2; F28 closed the last.
- **The design (Tuesday's choice; Q1):**
  - `UniqueRef`: a test's first quote keeps the fixture reference, and a reference already sent gets `-2`, `-3` and on.
  - `OwnRef`: an edit sends the quote's own reference back.
  - A fresh reference per draft in three classes that never read it, two named second references, and no reference in the restart probe.
  - The property is checked by program: of 31 lines removed from 20 existing test files, 0 hold `Assert.` and 0 fall outside the key list.
- **The fixtures are green on the old code too.** The test edits alone on base read `Failed!  - Failed:    10, Passed:  3703, Skipped:     0, Total:  3713`. The reds are exactly P1, P4, P6, P7 and P8 under both hosts.
- **The mutants each ran twice; each turned its own cells red.** mB5 (the edit without the reference lock) DEADLOCKED cell P9 in both runs (60 s timeout, DevStub host). That measures that the lock order is load-bearing and that P9 can fail.
- **The routing.** Builder Sonnet, row C2 (`model-routing.md:92`). Neither `DRAFTER_RULES.md` nor `model-routing.md` calls a uniqueness refusal a data-integrity surface: `integrity` 0 and `uniqu` 0, case-insensitive, against controls `security` 2 and 9. Row C3 covers a DESIGN surface, and here every edit is spelled out and run. Gate G1 Opus (`:108`).

## Facts re-measured (instrument, at drafting)
- **Card.** `decision_queue.sh show datasec-mps-clone-ref-and-length-words-1130` into `d2335/card.txt` (file time 16:28:13). It returned rc 0; the id appears once; status ruled, `choice='a'`, `ruled_ts=2026-11-30T07:33:04`. Option a's detail ("...create and edit refuse a taken reference...") and the bluf's recommendation are quoted verbatim in the kit.
- **Main.** `1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0` by `gh api -X GET` at 16:27:53 (MPS `GH_CONFIG_DIR`, account kamilDatasec). Check runs: 8 success. Open PRs: 0. `heads/b2335`: 0 rows (control `b2298`: 1). The PR search for MPSCALC-233 finds 231, 229 and 85.
- **Base blobs.** `QuoteStore.cs` `a5fee923` and `QuoteEndpoints.cs` `bd7e3dd9`. These equal B2298's "after" blobs, so main holds M178's text exactly.
- **Jira.** GET at 16:46:54 by my own helper (token in-process). MPSCALC-233 is Backlog, 6 comments, newest 41502. The MPS #231 records comment has not landed yet; the kit's prior-work check tells the seat to read it if it lands. Control MPSCALC-361 reads Done.
- **Machine.**
  - No `.heavy-lock-1` or `-2` at any run start (logged in each `*-clock.txt`).
  - No `b2335` or `m180` entry in `.tools` (control `b2298`: 1 of 422).
  - No `Datasec/MPS-` pane (control: 4 other panes).
  - load1 between 3.4 and 7.2 (18 CPUs).
- **Edit order.** Applying `F,T` then `S,D` gives the same 25 blobs as one pass. The script extracted from the rendered kit gives the same blobs again.

## D-decisions (mine, for Tuesday to stamp or change)
- D1: one kit holds the source and the fixtures (Q1), so no pushed commit is ever red.
- D2: an ordinal compare against the current version of other quotes. A blank reference is not looked at, and neither is an edit that leaves its reference unchanged (P6: a legacy shared reference still saves).
- D3: the existing 400 headline with no entry (Q4). The added literals are only `BAD_REQUEST` and `The draft is not valid.`.
- D4: `UpdateDraft` always takes `RefLock` first (Q5).
- D5: no stub edit (Q6), two commits (Q7), no `info.version` bump (Q9).
- D6: no port block, because nothing listens. The launch goes through `launch_when_cool.sh`, with the level inside the quotes.

## Q-questions for Tuesday (each with a default)
- **Q1 (STOP-CLASS): the fixture rework.** Default: as frozen, in this one kit. Alternatives: (b) each failing test names its second reference inline, with no helper; (c) the fixtures go first in their own commit or PR (they are green on base).
- **Q2 (STOP-CLASS): who lands.** Default: Tuesday lands it (squash, head pinned, CodeQL).
- **Q3 (level).** Default: sonnet, row C2. Opus (C3) only if you read the lock order as a design surface.
- **Q4 (words).** Default: the existing headline. The sentence a person reads is the product owner's words card.
- **Q5 (lock).** Default: always take `RefLock` first. The cost: every draft save waits on one store lock. The cheaper conditional shape is not frozen.
- **Q6 to Q10.** No stub file; two commits; G1 Opus; no version bump; the seat prints its own counts.

## Chain inputs (DRAFTER_RULES measured-literals rule 4)
| Step | Inputs | Produced by |
|---|---|---|
| 1 | origin main, the deploy key, the repo identity | BASE |
| 2 | the clone, toolchains | Step 1 |
| 3 | the baseline figures | Step 2 |
| 5 | `apply_edits_m180.py` (kit block) and the clone | kit, Step 1 |
| 6 | the clone after `F,T` | Step 5 |
| 7 | `mutate_m180.py` and commit 1 | kit, Step 6 |
| 8 | the commit 1 sha and `web/node_modules` | Step 6 (commit), Step 2 (`npm ci`) |
| 9 | `fixture_check2335.py`, `scans2335.py`, the base tree (fetched main) and the head | kit, Steps 1 and 8 |
| 10 to 11 | the two commits | Steps 6 and 8 |

## UNMEASURED
- **Not run by me:** `npm audit`, Playwright (both steps), the production build and `check-bundle.mjs`, the python job and the package job.
- **The web client's answer to a refused create or save.** It gets the existing 400 with no entry. What a person sees is not measured, and the words are the product owner's.
- **The base vitest figure** of 1750 is RELAYED from C-194's hosted log; my run at head read 1750.
- **The races.** mB1's P8 was red in 1 of 2 runs and mB5's P9 in 2 of 2, in the DevStub host only. The kit tells the seat to rerun a green race cell five times.
- **Mutant runs.** The first mutant runs used a script copy without F26 to F28. Those fixture lines do not touch the `RefB_` cells. Both runs are logged, and the second used the final script.

## Outside-the-fences disclosure
- **Writes:** the kit, its sidecar and this report in `tuesday/briefs/`, plus the scratch folder `fleet/state/s349/d2335/`. The kit and the sidecar were written by programs in that scratch folder (`render.py`, using a temp file and `os.replace`, and `fill_sidecar2.py`), not by the Write tool. That was so the four code blocks are byte-identical to the files I ran; each block's sha256 equals its scratch file's, re-checked after writing. One superseded sidecar of my own, and one superseded red tree and the first mutant trees and logs, were MOVED to `d2335/_quarantine/`, not deleted.
- **Runs:** on scratch copies only. Each copy was `git init`-ed with a scratch identity (`drafter-scratch@invalid`), never a project repo. I used the project's `.tools/dotnet-10.0.404` with `DOTNET_CLI_HOME` in scratch; restore read the machine NuGet cache. `npm ci --prefer-offline` used the machine npm cache in `~/.npm`. Node came from the TUESDAY tools folder.
- **Heavy jobs:** at most two at once. I took no project lock, because that would mean writing in the project's `.tools`.
- **Not done:** no write in any project folder, no git write in a project repo, no `az`, no hosted call, no mail, no cards, no board posts, no `decision_queue.sh list`, nothing deleted, no `cd`. I never read `.local/`, `Source_Documents/` or a price book.
- **Hooks:** two Bash calls were refused and rerun: a `=` separator, and an `rm`, which I replaced by a fresh copy. One scan first ran with an unsplit zsh variable and read 0 added lines; its control caught it and it was rerun with an explicit argument list. One Write of a scratch file was refused by a harness rule and was not retried.

READ-WHOLE-BY-TUESDAY: ____
