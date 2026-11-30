GATE B2345: GO WITH FINDINGS @ 1a48412 on main 1cf29ea

Gate G1 (Opus 5.5, one reader, in session, READ-ONLY), round 1 of 2 of this class. Kit B2335 seat M180, MPSCALC-233 Part B
(create and edit refuse a taken reference). Authority: the product owner's 2026-11-30 ruling, option a (decision_queue
show: status ruled, choice a, ruled_ts 07:33:04). Scratch: 2_Project_Files/fleet/state/s350/d2345/ (clones, logs, scripts). Clocks by date:
first read 19:10:11, GitHub reads 19:10:46 and 19:14:27, last run end 19:25:30.

## Pins (gh api -X GET, MPS GH_CONFIG_DIR)
main 1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0; refs/heads/b2335/m180-mps-233-create-edit-ref-refusal = 1a484125 (one
row); compare main...1a484125 ahead 2 behind 0 files 28, merge base 1cf29eae; commits 7518a58b and 1a484125 one parent
each, author kamil.kreiser@datasec.com.au; open PRs 0; check runs at the head 0; open code-scanning alerts 0. GitHub's
head tree 46581c24a89e758273e197bc597d211095a7c41c = the tree of my scratch clone's 1a484125 (cloned from the seat's
clone, read only; sha equality is the content proof).

## Ask 1: the diff against the frozen text: MET
- The four kit scripts extracted from the kit by program: sha256 equal to the kit's four (apply d98466aa, mutate
  21b5aaf8, fixture 7cd4b848, scans c841bd06).
- apply_edits_m180.py run F,T then S,D on a scratch checkout of 1cf29eae: 21 + 4 blob lines; the replayed tree
  (write-tree) 0765246df0356a8b8fbcdc31d19911d0dc23c2e3 = commit 7518a58b's tree exactly (diff --cached 0 paths). The
  kit's 25 before/after rows: 25 of 25 equal at 1cf29eae / 1a484125.
- node scripts/sync-contract.mjs 7518a58b... in a scratch clone at 7518a58b (npm ci --prefer-offline, heavy slot 2):
  last line "contract 7518a58b... blob f9cf30a6... sha256 6556f1df..."; git status exactly the three generated files;
  my blobs = the head's: SOURCE.txt e06e013f, openapi.snapshot.json f9cf30a6, schema.ts d4bdc977. Contract tests
  "Tests 4 passed (4)". Commit 2 touches only those three. 28 paths in all; no other path.

## Ask 2: the lock order: NO CYCLE (source census at head, measured runs)
- RefLock/_refLock takers (QuoteStore.cs): AddIfRefFree :141, AddWithFreeRef :164, and UpdateDraft via
  QuoteEndpoints.cs:151 (lock (store.RefLock)) then :152 (lock (q.Lock)). Quote locks: QuoteStore.cs:122 (Add, a quote
  not yet in the index), :145, :169, :207 (each other quote, one at a time, all under RefLock); QuoteEndpoints.cs 100,
  123, 152, 254, 336, 407, 463, 493, 554, 592, 603, 608, 670, 733, 805, 848, 876, 967: each ONE quote lock with no store
  lock call inside (the only store.Add*/RefHeldByOther calls are :94, :207, :584-586; :94 and :584 run with no lock held;
  Duplicate releases the source lock at :554 before :584, and its later locks :592, :603, :608 are sequential). No
  other file locks a QuoteState.
- So no path takes a quote lock and then RefLock; two quote locks are held at once only under RefLock, which one thread
  holds at a time; a handler holding one other quote's lock never waits on a lock, so RefHeldByOther only waits for it
  to finish. ConcurrentDictionary enumeration (QuoteStore.cs:89) is safe under concurrent adds; every add of a
  non-blank reference holds RefLock, so the look sees every one that matters.
- RefB_P9 at the head: 5 of 5 runs "Passed: 2, Total: 2" (plus the whole runs). Mutant mB5 (no RefLock on edit): "Failed:
  1, Passed: 17, Total: 18, Duration: 1 m 1 s", red exactly QuoteApiTests.RefB_P9 (DevStub) by its 60 s timeout.

## Ask 3: the refusal, adversarially: MET (16 scratch probe rows, never committed)
Scratch file QuoteApiTests.GateB2345.cs, 8 cells x 2 hosts, at the head: "Passed! Failed: 0, Passed: 16, Total: 16".
Control on the base source with the head tests: "Failed: 8, Passed: 8" (the four refusal probes red in both hosts, the
four order probes green: they bite and they hold). Shown at the head: a validation 400 and a pricing 403 on create
answer byte-for-byte as with a free reference; on edit a stale revision (409), a non-owner (403, body equal), an
out-of-range value (400, body equal) answer as before and change nothing; a price change without a reason is still
PRICE_REASON_REQUIRED, and with a reason the taken reference is refused with revision, reference and audit count
unchanged; a purchase quote cannot take a rental quote's reference; two edits racing to one free reference leave one
holder (8 rounds x 2 hosts); a typed duplicate reference is refused as before, a derived copy skips a created -COPY
(-COPY-2) and a create cannot take the derived one. P2 (exact compare), P3 (blank/absent), P6 (legacy shared reference
saves), P8 (create vs edit) are the kit's own cells, green at the head. No existing 400/403/409 changes order or text
(also: whole Api project green, below). F11 drops quoteRef from StoreProbe.RentalDraft only; no store-probe test reads a
reference (the probe checks status triples and leak lines).

## Ask 4: the fixture property, both directions: MET
- fixture_check2335.py (removed lines): "removed lines: 31 | without a key: 0 | holding Assert.: 0", control 1/1.
- added_check.py (mine; added lines of the 20 existing test files): 87 added, 64 code, "holding Assert: 1" (control 2):
  DealUsageCombinedPair.cs:293 Assert.True(rq.StatusCode == HttpStatusCode.Created, bq.GetRawText()), the same line as
  CreatePurchase's own (QuoteApiTests.Purchase.cs:114 at base, with r/b renamed rq/bq); nothing more.
- Census (instrumented UniqueRef/OwnRef in a scratch clone, whole Api project "Passed: 3713, Total: 3713"): UniqueRef
  renumbered 472 times in 28 distinct tests/helpers; OwnRef changed the sent reference 8 times (Q-SYN-1 -> Q-SYN-1-2,
  Q-PURCHASE -> Q-PURCHASE-2: the quote's own). In those tests the only assertion on a reference is
  QuoteApiTests.Showcase.cs:207, which reads the FIRST quote (it keeps Q-SYN-1): its meaning is unchanged.
- scans2335.py: added 323, non-ASCII 5 (control 6), Cf 0 (1), GUID 0 (1), names quiet 12 (control fired 12), tabs 0,
  longest 1381: equal to the kit.

## Ask 5: re-runs (project .tools dotnet 10.0.404, node v24.22.2; heavy slots by mkdir, holders moved to scratch held/)
- Red (F,T on base), whole Api: "Failed! Failed: 10, Passed: 3703, Total: 3713, Duration: 7 m 30 s"; failed exactly P1,
  P4, P6, P7, P8 under QuoteApiTests and QuoteApiTestsUnderEntra.
- Head 1a484125, whole Api: "Passed! Failed: 0, Passed: 3713, Total: 3713, Duration: 7 m 23 s".
- Mutants (RefB_ filter, on scratch clones of 1a484125): mB1 Failed 5 (P1, P7 both hosts; P8 DevStub: the race, as the
  kit's second run); mB2 Failed 6 (P4, P6, P8 both hosts); mB3 Failed 2 (P5); mB4 Failed 2 (P6); mB5 Failed 1 (P9
  DevStub, timeout). Each red on its row.
- NOT RE-RUN by the gate: Release build, Engine/Import tests, whole vitest, eslint, tsc, npm audit, production build,
  Playwright, python and package jobs (the seat's or UNMEASURED; hosted CI is the first run of those for this head).

## Ask 6: other quote creators at the HEAD tree: NONE unrefused
Store adds: QuoteEndpoints.cs:94 (create: blank -> Add, else AddIfRefFree), :584 (typed copy: AddIfRefFree), :585 (copy
of a source with no reference: Add, no reference), :586 (derived copy: AddWithFreeRef, never shared); QuoteStore.cs:110
(load at start). Routes that set a draft: UpdateDraft :229 (refuses), Submit :368 and NewVersion :506 copy the same
quote's current draft (same reference). No import or template route creates a quote; purchase quotes use POST /quotes
(probe above). Out of lane, owed: the web dev stub (FOR-RECORDS (a)).

## Findings
- LOW L1 (known, kit Q5): UpdateDraft holds the store-wide RefLock for the whole save of every quote, also with an
  unchanged reference and across the file write (QuoteEndpoints.cs:151-235, store.Save :233): all draft saves in the
  service are serialised. Correct, deadlock-free; a throughput cost that is not measured. A records line.
- LOW L2 (landing): main's required_status_checks list is EMPTY (rules/branches/main), so GitHub will not hold the merge
  on a red check; only code_scanning is enforced. The landing's step 3 is the gate: never merge on a reading that is
  not ALL GREEN.
- INFO I1: a whitespace-only quoteRef is "blank" and never looked at, so two quotes can both hold "   " (probe, 2 of 2
  hosts). Consistent with the copy rule (:561) and the kit's reading; not ruled. FOR-RECORDS (f).
- INFO I2: the refusal answers whether any quote, including one the caller cannot read, holds a reference: the same
  existence answer the typed copy refusal (#229) already gives under the 2026-11-11 ruling. FOR-RECORDS (g).
- INFO I3: F17 (QuoteApiTests.Duplicate.cs:75) now sends the copy's own reference; before, that edit incidentally moved
  the copy's reference back to Q-SYN-1. The cell asserts only 200, so nothing it states changes; a reference change by
  edit is covered by P5. UniqueRef rewrites a JsonObject it is handed in place (QuoteApiTests.cs, F01); harmless at
  this head (census green).
- INFO I4 (seat process, relayed from STATUS): mutants once each (kit: twice); one stray 'rm -rf /dev/null' (no effect);
  a first commit attempt that staged nothing. No pushed commit was changed.

## Landing texts (this folder)
landing.txt, pr-title.txt (80 chars), pr-body.md, squash-subject.txt (87 chars with #233), squash-body.txt (longest line
74), FOR-RECORDS.md. Scans of the four PR/squash texts with #233: gitleaks 8.30.1 rc 0 after its ghp_ canary rc 1; the
twelve-name underscore-aware scan quiet, control fired 12 per file; no B-number, seat or card id; ASCII except the
attribution robot in pr-body.md. ci.yml at the head (unchanged by the branch): no deploy job (ci.yml:1-3); the package is
kept only on a main push (:142-149). Nothing deployed by the gate or by the landing.
