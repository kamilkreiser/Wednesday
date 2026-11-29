STARTABLE: YES (with Q1's default stamped: this kit builds Part A only; Part B needs its own kit)

# B2298 DRAFTER REPORT: kit SEAT-M178, MPS MPSCALC-233 round 2 (Part A) and MPSCALC-316 (the two sibling messages)

Kit: `tuesday/briefs/2026-11-30_B2298_SEAT-M178_mps-233-316-refs-and-wording.md` (528 lines, 75763 bytes, 10 stamp slots of four underscores) and its sidecar `.measured` (120 claims, 120 measured; `stamp_check.py <kit>` rc 0 at 08:14:52 by `date`). Scratch: `fleet/state/s345/d2298/` (the tarball of main, the prototype trees, every log named below, the card's `show` output, my Jira GET helper and its output). Reads and runs went from 07:37:17 to 08:14:52 AEDT on Mon 30 Nov 2026 (both from `date`).

## BLUF
- **The ruling (option a) has three parts. This kit builds two of them; the third breaks 164 existing test rows, so it is held for Q1.** Built, frozen and run on the prototype: (1) an automatic copy name takes the next free number (`-COPY`, `-COPY-2`, `-COPY-3`, the first that the current version of no stored quote holds), looked at and stored under the store's existing `_refLock`; this also closes MPSCALC-233's NOT MET line (a 100-unit source that ends `-COPY`); (2) the `accountManager`/`deliverySite` and `opportunityNotes` messages (`QuoteEndpoints.cs:1458`, `:1462`) in the agreed UTF-16 wording. Docs and contract text are updated in the same commit, and the generated copies come from a second commit.
- **Part B ("create and edit refuse a taken reference") is NOT in the kit.** I built it on the prototype (source ids S1 to S5 in `d2298/src_edits.py`: the refusal in `Create`, and in `UpdateDraft` when the edit changes `quoteRef`, with the reference lock taken before the quote's own lock). The whole Api project then read `Failed: 164, Passed: 3517, Total: 3681`. All 164 rows (64 methods in 30 test files) have one cause: test fixtures create several quotes with one reference. Three fixture edits fixed 44 rows and left **120 rows in 42 methods in 23 files**. That is a fixture rework too large to freeze in this pass, and too large to leave to a Sonnet seat unfrozen.
- **Prototype figures (MEASURED):**
  - red at base: `V0_` 20 failed of 160 (10 methods x 2 hosts).
  - green at head: `V0_` 160 of 160, the whole Api project 3695 of 3695 (base 3681), the whole `vitest` run 149 files and 1750 tests, eslint rc 0, `tsc -b` rc 0, the Release build with 0 warnings.
  - mutants: m1 (the race, red 1 row), m2 (32 rows), m3 (2 rows).
  - scan: 178 added lines, 12 of 12 name controls fired.
  - gitleaks: canary rc 1, the eight files rc 0.

## Facts re-measured (instrument, at drafting)
- Card: `decision_queue.sh show datasec-mps-clone-ref-and-length-words-1130` into `d2298/card.txt`. Rc 0, the id appears once, status ruled, `choice='a'`, `ruled_ts=2026-11-30T07:33:04`. I re-checked the premises table of `B2293_CARDS-DRAFT.md` W8 at source:
  - `QuoteEndpoints.cs:1444`, `:1458`, `:1462`, `:592`, `:611` at `c295071b` (grep -n);
  - `docs/API.md:444` (the sentence that two copies share `-COPY`).
- Main: `c295071b550133ef836710e7fc1865f6ea0c006b`, read by `gh api -X GET`. Open PRs 0. `matching-refs/heads/b2298` 0 rows (control `b2106` 1). The search by key finds 233 in #229 and #85, and 316 in #229 and #218.
- Jira GET (my own helper, token in-process): MPSCALC-233 is Backlog with 6 comments, newest 41502 (11-26). MPSCALC-316 is Backlog with 6 comments, newest 41503. The control MPSCALC-361 reads Done.
- Census with only this kit's source edits (whole Api project): `Failed: 6, Passed: 3675, Total: 3681`. These are exactly three cells x 2 hosts, and each pins a shared `-COPY`. All three are edited in the kit.
- Base blobs: `QuoteStore.cs` `fb257452` and `QuoteEndpoints.cs` `69d61e12`, equal to kit B2106's "after" blobs. So main has not touched these files since #229.
- Machine at 07:40:32: no MPS pane, no heavy lock in the project's `.tools`, load1 4.21.

## D-decisions (mine, for Tuesday to stamp or change)
- D1: Part A is Tuesday's to build under the ruling. Part B is held (Q1).
- D2: the number is the first free one, with `-COPY` counted as 1 (cell C3).
- D3: no `info.version` bump.
- D4: no stub edit.
- D5: the `:173` and `:382` "characters" messages are not edited (the ruling names three messages, not these).
- D6: gate G1 Opus (row G1, `model-routing.md:108`); builder Sonnet (row C2, `:92`).
- D7: two commits.
- D8: the launch goes through `tuesday/tools/launch_when_cool.sh`, as the commission says. The line is in the kit. No port block is needed (no listener).

## Q-questions for Tuesday (each with a default)
- **Q1 (STOP-CLASS): Part B.** The default is this kit for Part A and 316. Part B gets its own kit next: a drafter freezes the fixture edits for the 42 remaining methods (the list is `d2298/logs/fx-remain.txt`; the three fixture edits I tried are `d2298/fx_edits.py`) and the source edits S1 to S5, with its own G1 review. MPSCALC-233 stays open for it.
  - Tuesday's reading to say plainly: the ruling's "One change with its own review" becomes two changes, each reviewed.
  - Alternatives: (b) one combined kit later, holding this one; (c) the seat fixes the census under a property (not recommended).
- **Q2 (STOP-CLASS): who lands.** Default: Tuesday lands (squash, head pinned, CodeQL).
- **Q3 to Q10:** as in the kit (level sonnet; no stub file; first free number; no version bump; two commits; G1; `:173`/`:382` untouched; the seat prints its own counts).

## Chain inputs (DRAFTER_RULES measured-literals rule 4)
| Step | Inputs | Produced by |
|---|---|---|
| 1 | origin main, the deploy key, the repo identity | BASE |
| 2 | the clone, toolchains | Step 1 |
| 3 | the baseline figures | Step 2 |
| 5 | `apply_edits_m178.py` (kit block) and the clone | kit, Step 1 |
| 6 | the clone after `T` | Step 5 |
| 7 | `mutate_m178.py` and commit 1 | kit, Step 6 |
| 8 | the commit 1 sha and `web/node_modules` | Step 6 (commit), Step 2 (`npm ci`) |
| 9 | `scans2298.py`, the base tree (fetched main) and the head | kit, Steps 1 and 8 |
| 10 to 11 | the two commits | Steps 6 and 8 |

## UNMEASURED
- Not run by me: the Engine and Import test projects, the solution test run in Release, `npm audit`, Playwright, the production build with `check-bundle.mjs`, the python job and the package job.
- The base whole-Api figure 3681 is from C-194's hosted log (RELAYED). My own source-only run also totalled 3681 rows.
- m1 is a race: it was red in 1 host in the one run measured.
- Whether `dist/` is git-ignored was not read.
- The stub's derived name and the `Dtos.cs:78/80/82` summaries are listed as owed, not measured further.

## Outside-the-fences disclosure
- **Writes:** only the kit, its sidecar, this report, and the scratch folder `fleet/state/s345/d2298/`. The scratch holds the tarball, prototype copies each `git init`-ed with a scratch identity (`drafter-scratch`, not a project repo), logs, and `_quarantine/` (two of my first prototype trees, moved there, not deleted).
- **Runs:** on scratch copies only, using the project's `.tools/dotnet-10.0.404` binary with `DOTNET_CLI_HOME` in scratch. The one exception: a first `dotnet --version` at 07:40:32 ran before I set `DOTNET_CLI_HOME`, and may have touched the home folder's first-use marker. Restore read the machine NuGet cache. `npm ci --prefer-offline` ran in a scratch `web` folder.
- **Not done:** no project lock taken, no write in any project folder, no project-repo git write, no `az`, no hosted call, no mail, no cards, no board posts, no `decision_queue.sh list`, nothing deleted, no `cd`. I read nothing under `.local/`, `Source_Documents/` or any price book.
- **Hooks:** one Bash call was refused by the zsh word-split hook and rerun with `bash <<'EOF'`.

READ-WHOLE-BY-TUESDAY: ____
