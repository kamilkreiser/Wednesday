GATE B2306: GO WITH FINDINGS @ 084724d on main c295071

Gate G1 (Opus 5.5, one reader, in session, READ-ONLY), round 1 of 2 on its class. Kit B2298 seat M178: MPSCALC-233 round 2
Part A (an automatic copy reference takes the next free number) and MPSCALC-316 (two length messages in the agreed unit
wording). Head 084724d4695ff5ccc4f3289d2783bb830dc4e702, two commits (e260149d the five hand-edited paths, 084724d4 the
three generated), first parent c295071b. Findings: 0 Blocker, 0 Major, 1 Minor, 4 Info. None stops the landing.

Clocks are `date`'s: first read 09:41:10 AEDT, last GitHub read 09:46:40 AEDT 2026-11-30.
Scratch: /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s346/d2306/ (clone, mut-m1, mut-m2, mut-m3, applied,
base, gl, scripts, logs). Nothing was written in the project folder or its repository. No PR, comment, merge, Jira, az,
deploy, card or mail.

## At source (gh api -X GET under the MPS GH_CONFIG_DIR, account kamilDatasec)
- main c295071b550133ef836710e7fc1865f6ea0c006b at 09:41 and 09:46 (unmoved since the kit's S2). One ref under
  heads/b2298: b2298/m178-mps-233-copy-number-316-units at 084724d4. Open PRs 0. compare main...084724d4: ahead 2, behind 0,
  exactly the eight paths, numstat 3/3, 2/2, 23/9, 31/0, 111/7, 2/2, 2/2, 4/4 (equal to the kit's).
- Check runs on 084724d4: 0 (ci.yml runs on push to main, pull_request and workflow_dispatch only: ci.yml:10-14).
  Open code-scanning alerts repository-wide 0; main's four analyses at c295071b results 0. Main's rules: code_scanning,
  deletion, non_fast_forward, required_status_checks. Head tree e4010f2a654e008b39df27d09a6da90686957793.

## Ask 1. Every product byte is the frozen edit's; the generated three are the sync's output only: YES (MEASURED)
- `apply_edits_m178.py`, `mutate_m178.py` and `scans2298.py` were extracted from the kit by program; sha256 fe42a529...,
  37455965..., c841bd06... (equal to the kit's). The apply script on an archive of c295071b gave the five blobs
  a5fee923 (QuoteStore.cs), bd7e3dd9 (QuoteEndpoints.cs), 17fff5b7 (QuoteApiTests.V0Duplicate.cs), 1414001b (docs/API.md),
  8e304c67 (openapi.json): equal to e260149's AND to 084724d's blobs, 5 of 5. Commit 1 touches exactly those five paths;
  commit 2 exactly the three generated ones.
- Generated: openapi.snapshot.json is the contract bytes at e260149 (blob 8e304c67, sha256 1f8f817f...); SOURCE.txt is
  byte-equal to the generator's rule (sync-contract.mjs) applied to e260149, its blob and sha256; schema.ts starts with
  the generator's header, its body (3973 lines at base and head) differs on exactly 2 lines and each carries the new
  operation / DuplicateRequest description verbatim. The sync was not re-run (no node_modules in the gate's clone: npm ci
  is heavy); the check is the generator's rule replayed by program.
- scans2298.py base vs head (8 paths): added lines 178; non-ASCII lines 2 (control 3); Cf 0 (control 1); GUID 0 (control
  1); name scan quiet 12 of 12, control fired 12; tabs 0; longest 1632 (equal to the kit). gitleaks 8.30.1: ghp_ canary
  rc 1, copies of the eight files rc 0. Both commit messages: 0 name hits, 0 B-number lines (control fired).

## Ask 2. The lock: NO cycle, NO shared derived reference between two copies, the loop ENDS (DERIVED, plus m1 MEASURED)
- `_refLock` users at head: exactly two, `QuoteStore.AddIfRefFree` (QuoteStore.cs:138-154, unchanged) and
  `AddWithFreeRef` (:161-185, new); grep over src and tests prints no other. Their only caller is `Duplicate`
  (QuoteEndpoints.cs:567-569), which takes and RELEASES the source's lock (:537-541) before it calls the store, and
  takes q's and the source's lock only after (:575-593). So no thread ever holds a quote's lock while it waits for
  `_refLock`; inside `_refLock` the store holds at most one quote lock at a time and waits for nothing while holding it
  (it only reads `Current.Draft.QuoteRef`); `Add` (:117-128) locks the NEW quote, which no other thread can reach until
  `_quotes[q.QuoteId] = q`. `Save` goes to QuoteFileStore, which takes no lock (its one "lock" hit is a comment, :282).
  A lock-order cycle needs an edge quote-lock -> `_refLock`; there is none.
- Two concurrent derived copies serialise on `_refLock`; `Add` publishes into `_quotes` before the lock is released, so
  the second one's look sees the first's reference. A typed clone (`AddIfRefFree`) shares the same lock, so a typed and
  a derived clone cannot interleave either. (Create and PATCH do not take the lock: Info F2, Part B.)
- The loop ends: the held set is finite (H entries) and the candidates are pairwise different (candidate 1 ends `-COPY`,
  candidate n >= 2 ends `-COPY-` and n's decimal digits with no leading zero), so at most H+1 candidates are tried. The
  gate's mirror probe of `CopyRef(src, n)` in UTF-16 units (5100 sources: every length 1-100, all-ASCII, an emoji at every
  position, all-emoji; n 1 to 1199): 0 repeats, 0 over 100 units, 0 lone surrogates (control: the m3 rule gives 8 hits).
- Mutant m1 (no lock), 9 runs in the gate's scratch: `V0_C6` red in 9 of 9 runs (both hosts in 7, one host in 2; the
  whole `V0_` filter Failed 2, Passed 158, Total 160, exactly C6 twice). Head: `V0_C6` green in 8 of 8 runs and the whole
  `V0_` filter Passed 160 of 160. m2 (numbering from 2): Failed 32, Passed 128, Total 160, C1 among them. m3 (surrogate
  step for -COPY only): Failed 2, exactly C5 once per host. All three equal the kit's lines (m1 is stronger here).

## Ask 3. Derived never refused; typed refusal unchanged; the cut (C4, C5): YES
- `AddWithFreeRef` returns a non-null quote always; the only `q is null` refusal (:570-573) is the typed branch.
  `AddIfRefFree` and the typed call are byte-identical to base (QuoteStore.cs adds 31 lines and removes 0; the endpoint's
  typed operand is the same text). Cells N1, N2, N3, N6 (typed refusals) are unedited and green.
- `Validate` (:545) checks candidate 1 only; a stored candidate n >= 2 is the same source prefix or a shorter one plus
  an ASCII suffix, at most 100 units: it passes every check `Validate` makes on quoteRef (length :1456, control
  character :1461-1468). Info F3.
- The cut: `cut = 100 - suffix.Length`, one back when [cut-1] is a high and [cut] a low surrogate (QuoteEndpoints.cs:605-622).
  C4 (95 A + `-COPY`: candidate 1 equals the source, so 93 A + `-COPY-2`, 100 units) and C5 (the emoji kept for `-COPY`,
  dropped whole for `-COPY-2`) are green in both hosts; the mirror probe above covers every position.

## Ask 4. The two messages: exactly the agreed words, counted in UTF-16 units: YES
- QuoteEndpoints.cs:1472 `accountManager and deliverySite are at most 200 UTF-16 code units each (an emoji counts as two).`
  and :1476 `opportunityNotes is at most {MaxOpportunityNotes} UTF-16 code units (an emoji counts as two).`; the checks
  are `string.Length` (:1470, :1474), which counts UTF-16 code units; C7 measures 199 letters + one emoji refused and
  198 + one accepted. The quoteRef message (:1458) is unedited.
- Other customer-visible strings: the added string literals of the two source files are the two messages and `"-"` only.
  The docs and contract descriptions change exactly as D1 to D5. `maxLength": 100` 8 at base and 8 at head;
  `info.version` 0.9.0-b103 at head.

## Ask 5. The census: YES
- The removed test lines (7) are exactly the header sentence, two asserts in
  `V0_no_body_an_empty_object_and_a_quote_without_a_reference_all_work`, two lines in `V0_N4_...`, and the old
  `V0_two_clones_of_one_quote_may_share_the_derived_reference` (renamed `..._never_share_..._the_second_takes_COPY_2`).
- `git grep -F -e '-COPY'` over tests, web/src and web/e2e at base and head: every other hit is a single first copy
  (`-COPY` is still candidate 1: CopyRefTests, QuoteApiTests.Duplicate.cs:68, V0Duplicate :26-28, N5), the stub's own
  store, a web mock, or an unrelated `x-options-copy` id. The old messages `at most 200 characters each` and
  `is at most {MaxOpportunityNotes} characters` print 0 in tests and web at base and head (control: 1 each in src at base,
  0 at head; the new words print 1 in tests and 1 in src at head).

## Findings
- **F1 Minor (docs words, frozen text).** docs/API.md:444 keeps the base sentence that a cut source reference "still ends
  `-COPY`"; a numbered candidate ends `-COPY-<n>` (the next sentence says so). Also the internal XML summary of
  `CopyRef(string?)` (QuoteEndpoints.cs:597) still says "the 100-character bound". Neither is a contract or an answer
  string. A records line, not a re-edit of this head.
- **F2 Info (Part B, already owed).** A derived reference is unique among what the store holds at the look, but
  `POST /api/v1/quotes` and `PATCH .../draft` do not take `_refLock` and refuse nothing, so a create or edit can still
  give a derived reference a twin (at the same moment or later); a restart loads persisted quotes as they are.
  MPSCALC-233 stays open for it.
- **F3 Info.** Candidate n >= 2 is not passed through `Validate` again; safe by construction (Ask 3). A comment, if ever.
- **F4 Info (owed words outside the ruling).** QuoteEndpoints.cs:173 (reason), :192 (reason 1 to 500), :382 (comment),
  :435 (rejection), :1289 (correction) say "characters"; :1458 says "customer at most 200" with no unit; Dtos.cs:78, :80,
  :82 summaries say characters. The kit's FACT 7(c)(d) named :173, :382 and Dtos.cs; :192, :435, :1289 and the customer
  clause are added here.
- **F5 Info (seat process).** The seat's STATUS RESIDUE 1-3 (heavy load gate not enforced in its baseline chain, a stale
  probe lock it released, one `rm -rf` of its own fresh scratch path) touched nothing of the project or the repo;
  Tuesday's ledger, not the product.

## NOT RUN by the gate
The whole Api test project, the Release build and the solution test run (heavy; the seat's runs RELAYED: Api 3695 of
3695, Engine 743, Import 198), vitest, eslint, tsc, npm audit, the production build, Playwright, the python and package
jobs, CodeQL (the PR's hosted run is the first analysis of this head). The sync itself (its output was checked by rule).

## Landing
landing.txt, squash-subject.txt, squash-body.txt and FOR-RECORDS.md in this folder. One squash of 084724d4 onto
c295071b, head pinned, `--min-checks 9`, through CodeQL. Nothing deploys.
