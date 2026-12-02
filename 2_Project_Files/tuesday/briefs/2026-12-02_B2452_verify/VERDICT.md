# B2452 VERDICT: G1 review of MPS seat M182 (lane 4; MPSCALC-237, 236, 274, 275). Round 1 of 2.

Reviewer: independent, read-only (Opus). Clocks by `date`: start 13:16 AEDT, last ref re-read 13:35:19 AEDT 2026-12-02.
Scratch: `2026-12-02_B2452_verify/scratch/` (git-ignored by TUESDAY `.gitignore:402`). Logs: `scratch/logs/`.

## Refs (gh api -X GET, project GH_CONFIG_DIR, re-read 13:35:19)
- Branch `b2435/m182-mps-lane4-issued-acceptance` = `a2cb2fd3001661aa9c17e55557fd14f119c0baed` (one row under `matching-refs/heads/b2435/`). Parent chain a2cb2fd3 <- 617d65f6 <- 5b6184f5 <- 10b7bbdc (S2).
- Main `52121bed16c65a65c9d221b480b50d93260bf4d1` (#234, merged 2026-12-02T01:16:30Z). `compare main...a2cb2fd3`: diverged, ahead 3, behind 1, 21 files, merge base 10b7bbdc. `compare 10b7bbdc...main`: the 5 engine files of #234 only (docs/ENGINE.md, 3 under src/MpsCalc.Engine, 1 under tests/MpsCalc.Engine.Tests). Open PRs 0.
- Tarballs of base, head and main by `gh api -X GET .../tarball/<sha>`; the scratch clone's checkouts at base and head are `diff -rq`-identical to the tarballs (HEAD-TREE-EQUAL, BASE-TREE-EQUAL).
- Commit authors/committers: the repo's own address on all three (`git log --format='%h %ae | %ce'`).

## 1. Diff (BASE 10b7bbdc .. head a2cb2fd3)
21 paths (`diff -rq` of the tarballs; `git diff --stat`: 873+, 66-). Exactly the kit's owned paths (THE LANE row) plus `src/MpsCalc.Api/Quotes/Proposal.cs` (D3). No path of lane A, no `.github/**`, `infra/**`, `scripts/**`, `tools/**`, `web/e2e/**`, CSS, `QuoteFileStore.cs`, `Dashboard.tsx`, `QuoteList.tsx`, `Home*`. `web/src/test/fakeApi.tsx` untouched (D8). `web/package-lock.json` byte-identical to base (no new dependency).
Every added line of the 13 non-generated changed files and both new cell files was read whole. Words on added non-test lines (literal scan of `git diff -U0`): W-1, W-2a, W-2b, W-3..W-6, `Issued`, member names, `BAD_REQUEST`, existing class/ids; nothing else new a customer can read.

## 2. Security and data reading (lines relied on, at head)
- **Approver = signed-in identity (MPSCALC-274 (2)).** `QuoteEvents.cs:40` builds the event with `caller.User` as `by` (the reference is only the appended member, trimmed at `:43`); `QuoteEndpoints.cs:428` snapshot `CreatedBy = caller.User`; `:440-442` the `approved` event is `Record(..., caller, ...)` with the reference as a separate named argument; `:444` the answer's `approvedBy = caller.User`; `:385` approve requires `Roles.Approver`. Cell `Lane4_R1` types "Q-AUTH-1", the seller's id and an e-mail; asserts event `by`, snapshot `createdBy` and `approvedBy` = the approver. MET.
- **Control characters and bounds.** Approve: `QuoteEndpoints.cs:402-405` (blank = absent; else `Length > 100` or `HasControlCharacter(..., allowLineBreaks: false)` -> 400 W-6, before the quote is read). Outcome: `:675-688` ((a) either with lost -> W-3; (b) one of two -> W-4; (c) blank / >100 / control -> W-5), before `store.Find`. `HasControlCharacter` `:1656-1657` = `char.IsControl` (Cc only; Cf such as U+202E or U+200B is NOT refused, the same as the existing comment check). `acceptanceDate` is a `DateOnly?` bound by the JSON reader (malformed -> the existing 400). Length is counted on the raw value, the stored value is trimmed (D9).
- **No non-approved quote records an acceptance.** The only writer of `QuoteOutcome.AcceptanceReference/AcceptanceDate` is `QuoteEndpoints.cs:704` (and `:774`, which only nulls them); `:696` runs `NotOutcomeRecorder ?? NotOutcomeRecordable` first, and `:1324-1326` requires `q.Current.Status == Approved && ApprovedSnapshotId is not null` and no outcome yet. `accepted` is written only at `:709-710`, inside `if (reference is not null)` (`:706`), where `reference` is non-null iff both members were sent (`:675`, `:680`, `:703`): DESIGN 3 (e) holds by construction. A "changed" quote (new Draft version) is refused by the same `q.Current` read. Grep of `new QuoteOutcome(` / `.Outcome = ` / `QuoteEvents.Accepted` over `src`: those lines only.
- **DESIGN 2 deploy consequence (asked by name).** `QuoteEvents.Issued` (`QuoteEvents.cs:53-58`, the expression at `:57`) is byte-for-byte base's `exported` expression (base `QuoteFigures.cs:112`), now called at `QuoteFigures.cs:116`. Public reads: `QuoteEndpoints.cs:1126` (quote), `:1146` (versions), `QuoteFigures.cs:62` (row: `Status == "Approved" && !ReadyToExport`, which with `:117` `ready = Approved && !exported` is exactly "exported"). Internal reads unchanged: `Facts.Status` is `v.Status.ToString()` (`:118`), so the filter `:276` (`string.Equals(Status, f.Status, ...)`), the figures `:204` (`f.Status == nameof(VersionStatus.Approved)`), `:209`, the groups `:109`, follow-up `:112` and `ReadyToExport` `:291` all read the internal status. List order is by `UpdatedAt` (`QuoteEndpoints.cs:848`), not status. Every server rule reading `VersionStatus.Approved` (`QuoteEndpoints.cs:430, 434, 505, 920, 1115, 1326`; `QuoteFigures.cs:93, 96, 109, 112, 117, 204`) is unchanged. Web: no `src` code branches on `status === 'Approved'` (grep: only stub rows, `fakeApi.tsx`, and display at `Lifecycle.tsx:249`, `:316`, `QuoteList.tsx:135`, `QuoteScreen.tsx:436`, `quoteSections.ts:59`, `quoteListCsv.ts:52`); the Home tiles query `status=approved` server-side (`Dashboard.tsx:107`, `:136`). **Confirmed from the code: no figure, filter or group moves; only the displayed word (screen badge, version line, list badge, list CSV) reads `Issued`** for every quote approved and printed non-draft before the deploy (a quote whose print predates the `proposal-generated` event, B35 item 5, has no event and keeps reading Approved). Cells I4 (figures byte-equal before/after a print, follow-up count 1) and I5 pin it.
- **Rollback note.** `QuoteFileStore.cs:122` reads and writes quote files with `ReferenceStore.JsonOptions`; `src/MpsCalc.Import/Store/ReferenceStore.cs:14-19` sets camelCase, indented and three converters and no `UnmappedMemberHandling`, so System.Text.Json's default (skip) applies; `QuoteFileStore.cs:394` deserialises `PersistedQuote`, whose `Outcome` (`QuoteOutcome`) and `Events` (`QuoteEventDto`) are the appended records. So an older build LOADS a file written by this build and ignores the new members (the seat's note is right). Not said anywhere: the older build then **drops them for good on its next save of that quote** (`QuoteFileStore.cs:290` writes the whole `PersistedQuote` it holds), leaving an `accepted` event with no reference or date and an `approved` event without its authorisation reference (Finding F4). Snapshots are read strictly (`ApiJson.Options`, `QuoteFileStore.cs:365`) but `SnapshotDto` is unchanged by this branch, so no snapshot is at risk. Not run against an older binary.

## 3. Build and test (project toolchain, in scratch; load gate load1 < 24 on two reads)
Toolchain: dotnet `10.0.404` from the project's `.tools/dotnet-10.0.404` (read/execute only), offline restore from `~/.nuget/packages`; node `v24.22.2`, npm `11.19.1`; `TZ=UTC`. The project's `.tools/.heavy-lock-*` was NOT taken (this commission forbids any write in the project folder); I read it free (no lock, no live `MPS` pane) and kept to the load gate; my dotnet whole-suite and web jobs overlapped once (two jobs, the kit's two-slot ceiling).
- Head `dotnet build MpsCalc.slnx -c Release`: 0 Warning(s), 0 Error(s). `dotnet test MpsCalc.slnx -c Release --no-build`: Engine `Passed! 743/743`; Import `Passed! 198/198`; Api `Failed: 1, Passed: 3748, Total: 3749`. The one red is `QuotePersistenceTests.A_path_outside_any_git_work_tree_is_refused`: environment, not the branch (my TMPDIR sat inside the TUESDAY git work tree, so the "outside any git work tree" path was inside one). Re-run with TMPDIR in a non-git folder: `Passed! 1/1`. So Api 3749/3749 = 3713 + 2 x 18 (18 `[Fact]` at indented pattern, 0 at column 1). Equals the seat's numbers.
- Web at head: `npm ci --prefer-offline` rc 0; `npx tsc -b` rc 0; `npx eslint .` rc 0; `npx vitest run` `Test Files 150 passed (150)`, `Tests 1755 passed (1755)`; `Lifecycle.b2435.test.tsx` `Tests 5 passed (5)`; contract tests `Tests 4 passed (4)`; `node scripts/sync-contract.mjs 5b6184f5...` regenerates the three generated files byte-identically (`git status --porcelain` 0 lines; last line `... blob 1422be0a... sha256 22edb9b7...`, equal to the seat's).
- New cells: Api `Lane4_I1..I6, A1..A8, R1..R3, C1` (18, each under `QuoteApiTests` and `QuoteApiTestsUnderEntra`); web `Lane4 W1`, `Lane4 W2` (two its), `Lane4 W3`, `Lane4 W4`.
- NOT RUN by me: Playwright (both modes), the entra production build + `check-bundle.mjs`, `npm audit` (seat ran build/bundle/audit rc 0).

## 4. Red-first (against BASE's source, in scratch)
- New Api cells on base 10b7bbdc: `Failed: 28, Passed: 8, Total: 36`. Red (both hosts): I1, I3, I6, A1, A2, A3, A5, A6, A7, A8, R1, R2, R3, C1; green: I2, I4, I5, A4. Identical to the seat's red run (R3 red at base because base refuses the unknown member: D6).
- New web cells on base: `Tests 4 failed | 1 passed (5)`; red W1, W2 x2, W3; green W4 (D6).
- Mutants on head (scratch worktree, plant text occurring exactly once, Api test project rebuilt, filtered run; positive control = the same filter green at head):
  - mR1 (event `by` from the typed reference, `QuoteEvents.cs:40`): `Lane4_R1` `Failed: 2, Total: 2`.
  - mR1snap (mine: snapshot `CreatedBy` from the typed reference, `QuoteEndpoints.cs:428`): `Lane4_R1` `Failed: 2, Total: 2`.
  - mA3 (correction keeps the members): `Lane4_A8` `Failed: 2, Total: 2`.
  - mI2 (`Issued` ignores `IsDraft`): `Lane4_I2` `Failed: 2, Total: 2`.
  - mW1 (pair sent when one filled; `half` never disables): `Lane4 W2` `Tests 1 failed | 4 passed (5)`.
  - mK4 (mine: a proposal GET sets `UpdatedAt`): see F1.
  Every mutant turned its named cell red; none survived.

## 5. Main moved
`git merge-tree --write-tree 52121bed a2cb2fd3` in scratch: clean, tree `1568bbb1`; the merged tree differs from head only in #234's five engine files. Merged tree: build 0 warnings 0 errors; Engine `Passed! 755/755` (#234's count), Import `198/198`, Api `3748/3749` with the same environment-only red, which passes outside a git tree (re-run with all 36 `Lane4_` rows: `Passed! 37/37`). **The branch's S2 tests stand for S2 + #234.** A squash merge onto 52121bed yields exactly this tree.

## 6. Hosted CI
- Check runs on the head: `total 0`; combined status 0 (no PR, so no `pull_request` run yet; the workflow has no `push` trigger outside `main`, `ci.yml:11-13`).
- Workflow at head = base = main (`cmp`): `ci.yml:1-3` "NO deploy job"; PR trigger `:13`; dotnet `:42-43`; web `:61-93` (npm ci, audit `--omit=dev --audit-level=high`, lint, test, Playwright stub `:77` and api-off `:90`, entra build + bundle check `:93`); python `:95-117`; package `:120-149`, artifact kept only when `github.ref == 'refs/heads/main' && github.event_name != 'pull_request'` (`:143`); CodeQL is org default setup (`:5`). **Nothing deploys on merge**; merge to main keeps a 7-day package artifact only.
- The last MPS landing (#234, head 2ce031e5) gated on 9 check runs, all success: dotnet, web, python, package, CodeQL, Analyze (csharp, javascript-typescript, python, actions). `main` has no branch protection (404); one ruleset "Security scan rule". These lines are in `landing.txt`.

## 7. Outside the lane
- Info: Dependabot alert 12 open, high, `npm/minimatch`, scope development, `web/package-lock.json` ("Quadratic compile time for long wildcard patterns"). Unchanged by this branch (lockfile identical to base).

## The seat's differences D1-D10 (judged)
- D1 three commits: ACCEPT. Commit 3 is the one-line `tsc` fix; amend was forbidden and commit 2 must stay generated-only; commit 2's sync input (commit 1's contract) still regenerates byte-identically at head; squash lands one change. Info.
- D2 main moved, not rebased: ACCEPT (move rule; no lane path in #234). Verified by the merged run (section 5).
- D3 `Proposal.cs` (+2 lines, three `I` entries): ACCEPT. Without them `Every_field_of_every_proposal_source_type_is_classified` and the registry test fail (seat's first whole run); the members are DESIGN-named and Internal like every other `QuoteEventDto` field. Inside the lane property.
- D4 one Api build after four C# files: ACCEPT, no effect on the result.
- D5 I3 asserts the source (old version stays `Issued` after new-version until v2 is approved; 201 not 200): ACCEPT; the kit's sentence did not match base behaviour (`QuoteEndpoints.cs:430-432` supersedes only at approval). The docs say the same. Info.
- D6 R3 red at base / W4 green at base: ACCEPT, predicted before the run; both reasons verified in my red-first run.
- D7 A7 own store hosts + fixed ref: ACCEPT (separate temporary store; no clash with #233's numbering).
- D8 `fakeApi.tsx` unchanged: ACCEPT (`vi.fn` members accept the optional third argument; tsc rc 0).
- D9 reference stored trimmed, checks on the raw value: ACCEPT as Info (a 100-character reference with surrounding blanks is refused although it would store 100 or fewer; consistent with the existing comment check).
- D10 two failed first plants, re-planted: ACCEPT (my own mR1, mA3, mI2, mW1 reproduce red independently).

## Findings
**F1 (Minor) The restart test's guard on "a proposal GET never moves updatedAt" (B37 K-4) is switched off by the new warm-up read.**
FOUND: `tests/MpsCalc.Api.Tests/QuotePersistenceTests.cs:102-104`: the clock moves +5 min "so a proposal GET that set updatedAt to now must show below", then the added warm-up `Reads` prints first, so `before` is read after the print and any `updatedAt` the print moved is in both `before` and `after`. The same warm-up shape is at `SourceLifecycleTests.Activate.cs:96`, `SourceLifecycleTests.Rollback.cs:22` and `QuoteApiTests.Home.cs:367`.
TESTED: mutant mK4 (one line in `GetProposal`: `v.UpdatedAt = clock.GetUtcNow();` before `store.Save(q)`), filter A_restart + B37_K4 + B40_3 + B40_4 + B46_3, on base's tests and on head's tests. NOT tested: other proposal side effects than updatedAt.
HOW: `python3 -I scratch/mutants.py wt-base mK4` -> `Failed: 5` incl. `QuotePersistenceTests.A_restart_keeps_quotes_versions_calculations_and_snapshots` (positive control: base's test catches it); `python3 -I scratch/mutants.py wt-mut mK4` -> `Failed: 4`, A_restart GREEN (negative: head's test no longer catches it). K-4 itself stays guarded in memory by `B37_K4_red_...` and `B46_3_red_...` (red in both runs), so only the restart-persisted angle is lost. Remedy (round 2, small): put the warm-up `Reads` BEFORE the `AddMinutes(5)` line, or compare with `status` normalised `Issued`->`Approved` instead of a warm-up. DESIGN 7's property ("an existing test may change ONLY where it pins behaviour this kit's rulings change") is met in letter, but the change also removed coverage the kit did not rule on.

**F2 (Minor) The new `WORDS-PENDING B2435` block sits inside the open `WORDS-PENDING B444` block.**
FOUND: `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs:1337` opens B444, `:1343-1348` open and close B2435 (plus `MaxReferenceLength` at `:1350-1351`), `:1352` `OutcomeUnchangedWords` (a B444 word) and `:1353` closes B444. A word pack cut by markers would put W-3..W-6 under B444 too, or split B444's words.
TESTED: `grep -n -i WORDS-PENDING` over the file (4 marker lines, control: B444's own open/close are found); no tool in `scripts/`, `tools/`, `web/scripts/` parses `.cs` markers (grep -r -l -i, hits only web `src` files). NOT tested: Tuesday's own word-pack tooling.
HOW: `/usr/bin/grep -n -i 'WORDS-PENDING' scratch/head/src/MpsCalc.Api/Quotes/QuoteEndpoints.cs`. Remedy: move the B2435 block (and the constant) after `// END WORDS-PENDING B444`.

**F3 (Info) The list-row `Issued` depends on the one `Facts` constructor passing `ready`.**
FOUND: `QuoteFigures.cs:62` reads `!ReadyToExport`; `Facts` declares `bool ReadyToExport = false` (`:56`). Today the only constructor call (`:118`) passes `ready`; a future call that omits it would show every Approved row as `Issued`.
TESTED: `grep -rn -i 'new Facts('` over `src` and `tests`: 1 hit. Cell I1 pins today's behaviour. HOW: as named. Suggest (optional) `QuoteEvents.PublicStatus(Quote, Quote.Current)` in `ToSummary`.

**F4 (Info) Rollback drops the acceptance record and authorisation reference on the older build's next save.** See section 2 (`ReferenceStore.cs:14-19`, `QuoteFileStore.cs:290`, `:394`). Not run. For the rollback note in the deploy runbook.

**F5 (Info) Contract edges.** `RecordOutcomeRequest.acceptanceReference` has `maxLength: 100` but no `minLength: 1` although the server refuses blank (`openapi.json` RecordOutcomeRequest); `ApproveRequest.authorisationReference` `maxLength: 100` while a whitespace-only value of any length is accepted as absent; `Cf` characters pass `HasControlCharacter` (as for the existing comment). TESTED by reading; cells A6, R2, R3 pin the server.

**F6 (Info) No cell for "a changed quote" (approved v1 with a new Draft v2) refusing the acceptance.** A5 covers Draft and Submitted v1 only; the refusal for v2 follows from `q.Current` at `QuoteEndpoints.cs:1326` (DERIVED, not run).

**F7 (Info) Display side of DESIGN 2.** The list CSV (`web/src/screens/quoteListCsv.ts:52`) and the "Quotes provided" tile's list (`Dashboard.tsx:107`, `status=approved`) now show rows badged `Issued`; `badge-issued` has no style (seat's FOR TUESDAY). By design (Q4).

**F8 (Info) Seat conduct.** STATUS:25 self-reports two read-only boot commands with a leading `cd` (kit: never `cd`). No write followed; reported honestly.

**F9 (Info) Dependabot alert 12** (section 7).

Nothing the kit asked for is missing: all 18 Api and 5 web cells, seven mutants, the sync, CHECKS (a)-(g), every STATUS section, the names table, the words and the deploy and rollback notes are present. The only path beyond the kit's list is D3, proven inside the property. Nothing the seat did breaks a kit fence that matters to the landing (F8 aside).

## Verdict reasoning
No Blocker, no Major. The identity rule (MPSCALC-274 (2)) holds by code and by two mutants; DESIGN 2 and DESIGN 3 (e) hold by construction; Api 3749, Engine, Import, web 1755, tsc, eslint and the contract sync reproduce at head and on head + #234. F1 and F2 are small, test-and-comment-only fixes that can ride round 2 or a follow-up; they do not change shipped behaviour. The landing stays HELD on the names card (not a finding).

GATE B2452: GO WITH FINDINGS @ a2cb2fd
