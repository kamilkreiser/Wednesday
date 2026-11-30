From Tuesday (Datasec coordinator seat), Datasec / MPS Commercial Calculator. **Your STATUS file is the channel and the wrap** (no mail). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. Files naming another B-number are READABLE claims only. Marks: **MEASURED** = the drafter printed it with the instrument named (sidecar `.measured` beside this kit, one line per literal); **DERIVED** = source reading or arithmetic, not run; **RELAYED** = read in another seat's file or the ticket; **UNMEASURED** = nobody has. Drafted 2026-11-30 by a read-only drafter for Tuesday (clock reads by `date`: 16:27:53 the first read; 16:27:53 account, main and pull requests; 16:30:28 to 17:10:28 the prototype runs; 17:10:40 the last read before writing; every clock is `date`'s, not typed). Every `file:line` below was printed by `grep -n` over the raw files of main `1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0` (a tarball of that sha from `gh api -X GET .../tarball/<sha>`, in the drafter's scratch folder; re-print each at your base). **What the drafter ran, and where:** `gh api -X GET` (account, main, pull requests, refs, check runs, the search of pull requests by key), Jira GET (read only, in-process token, never printed), grep, awk, python probes, and a PROTOTYPE of every edit below on COPIES of that tarball in the drafter's scratch folder (outside every project folder; each copy `git init`-ed there with a scratch identity, because the Api test host needs a git work tree with `.local` ignored), with the project's own `.tools/dotnet-10.0.404` (`dotnet --version` 10.0.404; restore with `--source` the machine's NuGet cache) and node `v24.22.2` (`npm ci --prefer-offline`, `vitest`, `eslint`, `tsc -b`, the contract sync): the whole Api test project at seven trees (base, the source edits alone, four fixture stages, head), the red tree whole and filtered, five mutants (filtered), the Release build and the solution test run in Release, the whole `vitest` run, `eslint`, `tsc -b`, the contract sync, gitleaks, the fixture check and the scan (load1 3.4 to 7.2; `sysctl` read: 18 CPUs). **The drafter ran NO `az`, no docker, no ssh, no hosted call, no Playwright, no `npm run build`, no python job of CI, no write in the project folder, no `git` command that writes in any project repo, took no project lock, and NEVER opened `.local/`, a price book or `Source_Documents/`.** The numbers below that say MEASURED are of the prototype; the seat's own run must equal them or the difference is NAMED.

# BRIEF B2335 | SEAT-M180: MPS CALCULATOR, BUILDER: MPSCALC-233 PART B (CREATE AND EDIT REFUSE A REFERENCE ANOTHER QUOTE HOLDS), WITH THE WHOLE API TEST FIXTURE REWORK FROZEN (EVERY QUOTE A TEST MAKES GETS ITS OWN REFERENCE). A NEW BRANCH, TWO COMMITS, A PUSH, NO PR. NOTHING DEPLOYED. NO `az`.

Code repo `datasecau/MPS-Commercial-Calculator` (the project's `2_Project_Files` checkout may be stale: work in your OWN clone). **Base: code main `1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0` (Stamp S2; the squash of MPS #231, Part A of this ticket).** New branch `b2335/m180-mps-233-create-edit-ref-refusal` (none exists at origin: MEASURED below). Lane size L (25 hand-edited paths, one of them new, and three generated ones; 313 lines added in the prototype). **No browser, no listener:** the Api tests run the app in process and the web checks are `vitest`. Project root: `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator`. Your own folder: `.tools/b2335-m180`.

**You do NOT** merge to `main`, deploy, open or comment on a PR, write Jira, touch the root records (`BACKLOG.md`, `JIRA.md`, history, `CLARIFICATIONS.md`), message a human, push any ref but `b2335/m180-mps-233-create-edit-ref-refusal`, force-push, amend, reset or rebase, install anything except `npm ci --prefer-offline` inside your own clone's `web` folder (the pinned dependencies; no `npm install`, no new package, no browser download, no `brew`, no `pip`) and the offline NuGet restore of `dotnet` (the pinned packages from the machine cache; no new package), call `az`, write outside your STATUS, the Step-0 copy, `.tools/b2335-m180/**`, `/private/tmp/b2335-m180-seat-tmp`, your own clone and (only under the context band) the HANDOVER file. **The records of this change (the Jira comments, the CLARIFICATIONS entry, the move of the ticket, the owed lines) are NOT this lane's: Tuesday has them done by a records seat.** **No HTTP to any hosted host, not even a GET** (exceptions: `gh api -X GET`; git fetch and push to `git@github.com:datasecau/MPS-Commercial-Calculator.git`; the npm registry for `npm ci` only after the machine cache was tried first with `--prefer-offline`, said in STATUS). Jira: read only. Never delete (quarantine to `.tools/b2335-m180/_quarantine/`). **Never type `cd`, and a path of this project is quoted whole, always: it holds blanks and an exclamation mark (`/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator`). Never loop over an unquoted path or an unquoted variable that holds one. A cleanup moves ONE named file at a time, by an array or a quoted `"$f"`, after `ls` printed it.** (`env -C '<dir>' <command>` runs a command in a folder.) **Never read `Source_Documents/**`, `.local/**` or any price book.** Every value in the cells is SYNTHETIC. No client id, tenant id, subscription id, site name or host is written into any file you write.

model: claude-sonnet-5-5 (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/models_latest.json:23`). Row: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/specs/model-routing.md:92` row C2 (a multi-file build that is not decision-shaped, not an auth, credential or money design, not a destroying path: here one store method, two handler edits, one new cell file, fixture lines and doc sentences, EVERY edit frozen below and run). The project's own `CLAUDE.md` names no model, so the routing table decides (Q3). Gate after: a separate kit, tier **G1** (`model-routing.md:108`: "anything handed to a client tester"; a changed public answer on create and on edit, a second taker of the store's reference lock nested with a quote's lock, and a test fixture rework across 21 test files, reviewed by an Opus reader; Q8), named by Tuesday in the gate kit. **Launch carries `BRIEF_SEAT_LEVEL=sonnet` inside the quotes** (`brief_seat.sh:31` holds `LEVEL="${BRIEF_SEAT_LEVEL:-opus}"`).

**READ LIST (the byte load):** this kit; the project's `CLAUDE.md`; `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs` lines 69 to 220 and 509 to 580; `src/MpsCalc.Api/Quotes/QuoteStore.cs` lines 115 to 195; `tests/MpsCalc.Api.Tests/QuoteApiTests.cs` lines 1 to 90; `tests/MpsCalc.Api.Tests/QuoteApiTests.V0Duplicate.cs` lines 1 to 30 and 155 to 180; `docs/API.md` lines 48 to 62; `docs/api/openapi.json` lines 55 to 58, 216 to 219 and 988; `web/scripts/sync-contract.mjs` (whole); `.github/workflows/ci.yml` lines 28 to 95. Nothing else is read whole; a fixture file is read only at the lines its edit names. The code blocks of this kit (`apply_edits_m180.py`, `mutate_m180.py`, `fixture_check2335.py`, `scans2335.py`) are copied byte for byte into your scratch folder, not retyped (the drafter extracted each block from this kit by program and its sha256 equals the scratch file's: `apply_edits_m180.py` `d98466aafe2c22f9b0e02d0c96acd47678c99f6dcfca2cac6e21498621f33e7c`, `mutate_m180.py` `21b5aaf89cf72dffdce87aeed56d5984af5876cb31940f1afc33f4c8144b158e`, `fixture_check2335.py` `7cd4b848ad4ee963fd2335881ebe9f9dd407661d6095d42f84737bda544c34cc`, `scans2335.py` `c841bd06978f380191106e652932d28b39c3d6179163886b8056b738ea9e849f`).

**How you read.** Long files are read with `offset` and `limit` in pages of at most 100 lines. A Read refusal is a page-size message, not the context band. A HANDOVER for context cites the statusline figure.

## THE AUTHORITY (quoted; nothing here is a new ruling of the product owner)
- **The product owner's 2026-11-30 ruling** (the decision board; the store's `ruled_ts` 07:33:04; re-read by the drafter with `decision_queue.sh show` on the exact id at 16:28:13): option **a, "Take both recommendations"**; its detail, verbatim: "Copy names take the next free number; create and edit refuse a taken reference; the three messages use your agreed unit wording. One change with its own review; nothing deployed." The card's own recommendation text, verbatim: "an automatic copy name takes the next free number, -COPY-2 then -COPY-3, and create and edit refuse a reference another quote holds"; and its reason, verbatim: "you ruled that a typed clone reference another quote already holds is refused, because two quotes with one reference break the audit trail."
- **What is already built of that ruling:** the next free number and the three messages, on main as MPS #231 (squash `1cf29eae`, merged 2026-11-30T01:12:18Z, read by `gh api -X GET`). **This kit builds the rest: "create and edit refuse a taken reference".** Tuesday's stamp of kit B2298 (Q1) made the split: "Part B (create and edit refuse a taken reference) is its own kit, drafted next with the 42-method fixture census frozen and its own G1 review; MPSCALC-233 stays open for it."
- **MPSCALC-233** (Backlog; `updated` 2026-11-26T07:37:21; 6 comments, newest 41502; read by Jira GET at 16:46:54). Earlier rulings this keeps: C-119 (the product owner's 2026-11-11 acceptance, "Refuse. Two quotes with one reference break the audit trail.") as built by MPS #229 for a typed clone reference; C-193's reading (b) recorded that "create and an edit of a draft still store a reference another quote holds ... whether those must refuse is not ruled": the 2026-11-30 ruling rules it.
- **Everything else in this kit is Tuesday's choice as coordinator (proposed by the drafter, stamped by Tuesday), NOT the product owner's.** Your commit text and STATUS write it that way or do not mention it.

## WHERE THE RULING, THE TICKET AND THE SOURCE DIFFER (the drafter's readings; Q1 to Q10 hold the alternatives)
1. **What "a taken reference" is.** A `quoteRef` that the current version of ANOTHER stored quote holds, compared ordinal (the same UTF-16 code units: no trimming, no case folding), exactly as the typed clone refusal of MPS #229 compares (`QuoteStore.cs:146`). A blank or absent `quoteRef` is not looked at (two quotes with no reference are two quotes with no reference). The refusal is the existing 400 `BAD_REQUEST` with the existing headline `The draft is not valid.` and no entry, as the typed clone refusal answers (`QuoteEndpoints.cs:572`); the sentence a caller reads stays the product owner's words (C-193), so no new customer-visible string is added (Q4).
2. **Create** (`QuoteEndpoints.cs:91`): a non-blank `quoteRef` goes through the store's existing `AddIfRefFree` (`QuoteStore.cs:138`), the look and the add under the existing `_refLock` (`QuoteStore.cs:130`). The refusal comes after every existing check (validation, tax, range, internal inputs, pricing policy), so every existing 400/403 keeps its order (DERIVED; the whole Api project is green at head: MEASURED).
3. **Edit** (`PATCH .../draft`, `QuoteEndpoints.cs:122`): an edit whose new `quoteRef` is non-blank AND differs (ordinal) from the stored current one is refused when another quote's current version holds it. **An edit that leaves the reference as it was is not looked at**, so a quote stored before this rule with a shared reference still saves (cell P6) and a restart changes nothing (the store loads every file as it is). The check sits after the price-reason check and before the save (`QuoteEndpoints.cs:192` is the line above it), so a stale revision is still 409, an unchanged save is still the 200 no-op, a missing reason is still `PRICE_REASON_REQUIRED` (DERIVED, and the whole Api project is green: MEASURED).
4. **The lock order (the one real design point; Q5).** `UpdateDraft` takes `store.RefLock` (a new public property over the existing `_refLock`) BEFORE the quote's own lock, and the new `QuoteStore.RefHeldByOther` then takes each other quote's lock one at a time while the caller holds its own. That is the only place two quote locks are held at once, and it is under `RefLock`, which every other taker (`AddIfRefFree`, `AddWithFreeRef`) also takes with no quote lock held. Every other handler takes ONE quote lock and never `RefLock` (DERIVED from the source: `lock (` occurs 18 times in `QuoteEndpoints.cs` and 5 in `QuoteStore.cs` at base, each read; `Duplicate` reads the source under its lock at `:537` and releases it before it stores; its three later locks at `:575`, `:586` and `:591` are taken one at a time). So no cycle can form. Cell P9 runs 72 requests at once over six quotes (edits that swap references, copies, creates) and must answer every one within 60 s. **Cost:** every draft save now waits for the store's reference lock, also when the reference is unchanged (the lock is taken before the quote is read). A cheaper shape (take `RefLock` only when the sent reference differs, re-checking under both locks) is a design change this kit does not freeze: Q5.
5. **The fixture rework (the reason Part B was split).** With only the source edits, the whole Api project reads `Failed!  - Failed:   158, Passed:  3537, Skipped:     0, Total:  3695` (MEASURED on main `1cf29eae`; B2298 measured `Failed: 164` on main `c295071b`, before MPS #231 changed three of those cells). Every failure is ONE cause: a test makes two or more quotes from one fixture reference, or edits a renumbered quote with the fixture's reference. **The rework, frozen as edits F01 to F28 (Tuesday's choice, the drafter's design):**
   - **`UniqueRef` (F01)**, an instance helper of `QuoteApiTests`: a test's FIRST quote keeps the fixture's reference, a reference the same test already sent to create gets `-2`, `-3` and on; nothing else in the draft changes. `Create` (F01), `CreatePurchase` (F02, made an instance method; F08 and F09 drop `static` from its two static callers), `CreateRaw` (F16) and the direct creates the census named (F12 to F15, F21 to F23, F25 to F27) send their draft through it.
   - **`OwnRef` (F18)**: an edit that is not about the reference sends the quote's own reference back (F19, F20, F24, F28); F10 gives `Draft()` a `quoteRef` parameter (default `Q-SYN-1`) for F17.
   - **A fresh reference per draft** where no test of the class reads it (F03 `RoleMatrixTests`, F04 `OwnershipTaxTests`, F05 `QuoteFileStoreQuantityRule`: a static counter); **a named second reference** (F06 `FleetLineIdTests`, F07 the seeded property of `DealUsageCombinedPair`, one per case); **no reference** in the restart probe's draft (F11 `StoreReopen.Probe.cs`: the probe posts the same draft many times and no probe test reads its reference).
   - **Property of the rework (the gate checks it):** only a `quoteRef` a test SENDS changes, or the helper that sends it; no assertion, no expected value, no status, no figure and no message in any existing test changes (F07 inlines `CreatePurchase`'s own two lines with the same assertion). The scan of Step 9(c) lists every changed line of the existing test files by program.
   - **Result (MEASURED, the whole Api project on main `1cf29eae` with every edit of this kit): `Passed!  - Failed:     0, Passed:  3713, Skipped:     0, Total:  3713`** (base `Passed!  - Failed:     0, Passed:  3695, Skipped:     0, Total:  3695`; the 18 new rows are the nine cells P1 to P9 under two hosts).
6. **The fixtures are green on the OLD code too (MEASURED):** the test edits alone (`F` and `T`) on base code read `Failed!  - Failed:    10, Passed:  3703, Skipped:     0, Total:  3713`: the only red rows are the refusal cells (the red table below). So the rework does not lean on the change.
7. **The dev stub is NOT in this lane (Q6).** `web/src/api/stub/purchaseQuotes.ts` creates and edits its own purchase quotes with no reference check (BACKLOG row `[B2108-OWED-1]` already owes the stub's clone refusal). A FOR TUESDAY line.
8. **The web client is not edited.** A create or a save that the server now refuses answers the existing 400 with the existing headline and no entry; what the web shows for it is not measured here (no Playwright; UNMEASURED) and the words a person reads are the product owner's card (Q4). A FOR TUESDAY line.

## THE FROZEN TEXT: `apply_edits_m180.py` (Tuesday's choices as coordinator; the file IS the edit list and the tool that applies it)
Save it byte for byte as `.tools/b2335-m180/scratch/apply_edits_m180.py` (copy it from this kit with the Read and Write tools; never retype it). It runs TWICE on your clone, by the order of THE WORK: `python3 -I <script> '<your clone>' F,T` (the fixtures and the new cells alone: the red run) and then `python3 -I <script> '<your clone>' S,D` (the source and the docs). Each run asserts that every `old` occurs exactly once (a NEW file must not exist), that no edit changes the number of non-ASCII lines, builds every whole new content first, writes it beside the target, `os.replace`s it, keeps the mode, and prints the blobs. **The blobs after equal the PROTOTYPE's** (MEASURED by the script's own `git hash-object` rule, run as `F,T` then `S,D` and as one pass, same result):
- `docs/API.md` before `1414001b5cb03d54674985e36283066cb51ade22`, after `edc6461a177ca0bd686346b9f17fac34ca2eeef0`
- `docs/api/openapi.json` before `8e304c671681eda8b4d1cc002124c1ccff43ca0b`, after `f9cf30a61438b09e7ed99505c47159e2e1e39943`
- `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs` before `bd7e3dd9d470f54979b43cbd5418f8bd8c30e587`, after `6052cc9d7a351c47d9b65e488a3323b2bc100efa`
- `src/MpsCalc.Api/Quotes/QuoteStore.cs` before `a5fee9238466e4733b3e6d6b987fc53819964fca`, after `94f62d23f1344dbfa3c107441015042e3bcc619c`
- `tests/MpsCalc.Api.Tests/DealUsageCombinedPair.cs` before `7b15a2f63fb1a3d81c2c6843899eea411fd806f4`, after `e730cdd98e13f879d1a2044170fd892eec96194e`
- `tests/MpsCalc.Api.Tests/FleetLineIdTests.cs` before `4db080553ef042acd2405e4f79175799adbba54c`, after `8d2f995132640287861d9017410f144d3b7e45b2`
- `tests/MpsCalc.Api.Tests/LeakLayerRepeatedLineNumberTests.cs` before `7f5380fdd02b601fd60a7f19809a5dda114bd38f`, after `e81530c29f4ab30753f7ca44962f9c2ed05a56dd`
- `tests/MpsCalc.Api.Tests/OwnershipTaxTests.cs` before `ccbaa14902de44e29eac250374b48ee8f3066aff`, after `0234dad749a36774fd176f7e40d061367d09378a`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.B102Audit.cs` before `add93b31c25c3b518edb3f1257631c01d3c4883f`, after `bc5b7786484449a2daf782ffd7347cf81fb60d44`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.B28ProposalGuard.cs` before `6b2869e187837ecb5cd8c81415014fc19924fd7a`, after `89ed19c28c0f9bf979991c566d33e6901c8b3636`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.Duplicate.cs` before `5217ca5a4d075b911e76aab3e2b69c7249db903d`, after `a32b7de08b59eb1ffa6d67b179c0c1aabcae5147`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.Home.cs` before `f1e9ff9ee8c7bcbcbdd22cff8de6151d0dda761a`, after `03bf67f281ff753bfc492c7643b9e234a33f2a59`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.Purchase.cs` before `66f132dc28f9e60d8b5eed21ded7d64c120e7c9f`, after `9fc59620d4b1dc66a4cdffdd6167b8345c3865df`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.QuantityRule.cs` before `65f86a9713a95d58009ea26bf0d066fbc6c54131`, after `74b41a38ad1494e8e08f26b4234ee7f3113b2aed`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.RebateDefaultNoRights.cs` before `eb8660781b0e6ae70936df2ec020fc61bb834d74`, after `a61f5748224aa56663dfd500362afed59d19bc4d`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.RefUnique.cs` before `(new file)`, after `39d16eb88015cf1f49f335244d3388e4855b8500`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.V0Audit.cs` before `1d1f1c041f594bcf613246a19e2f6c52de982574`, after `39fd9191f00414dcd42c9d946a8529b7062f6ab0`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.V0Opportunity.cs` before `bc2c5781e334366978e39276e06026d88e0e6486`, after `4693a291010a2fbdc0dbe10429409f5848cd700f`
- `tests/MpsCalc.Api.Tests/QuoteApiTests.cs` before `e6330de2c314e13ff27c2caf687720c22b61291c`, after `4f548beb079bbb0cc2ea6e644c37b0ff9c9204a3`
- `tests/MpsCalc.Api.Tests/QuoteFileStoreQuantityRule.cs` before `9f6310c0933ce3c283f01c9f0df863e8120097e2`, after `7ff93454f2886a74eb0b72c4e0fe0e3295632e52`
- `tests/MpsCalc.Api.Tests/QuoteInputHardening.Enums.cs` before `1c34339b1d40b4866c5118088142f9c69c9e0d56`, after `b4d3aaf9a7396e5d9a26e9e41b315b6b41a51ef0`
- `tests/MpsCalc.Api.Tests/QuoteInputHardening.Nulls.cs` before `580addd4610d80571bc6022b671010d00ff34c60`, after `aaf8aa785e20a411113f9eb7bf8b8b82755780cd`
- `tests/MpsCalc.Api.Tests/QuoteInputHardening.PageEstimates.cs` before `b4f283386ae9143758e71ae141bfc4a21a79839b`, after `72a80b4364fb7a97b84ac84a9e0d06575cb1e53b`
- `tests/MpsCalc.Api.Tests/RoleMatrixTests.cs` before `6c7d38d2b6fd88639f1faa51177f51c95ab4399b`, after `0e7596353d3dbccf3271a457b2c81a3c7fe589a2`
- `tests/MpsCalc.Api.Tests/StoreReopen.Probe.cs` before `b8cd4a244d1f3c336dbab837cb41069e69fcecf7`, after `1ab4927eeb81dcbd76d8a243fec25ced87ed5069`
A different blob means your text or your base differs: name where, and STOP. If the script stops on a count, the file at your base is not the one this kit was built on: `STOPPED: NEEDS TUESDAY` with the assertion's text.
```python
# apply_edits_m180.py <clone root> [SEL]: the frozen edits of MPSCALC-233 Part B (create and edit refuse a taken reference).
# S1-S5: src/MpsCalc.Api/Quotes/QuoteStore.cs and QuoteEndpoints.cs; F01-F28: the Api test fixtures (each quote a test makes gets its own
# reference); T1: the new cell file QuoteApiTests.RefUnique.cs; D1-D4: docs/api/openapi.json and docs/API.md.
# SEL (optional): a comma list of id prefixes ("F,T" = the fixtures and cells alone: the red run), or "-S,-D" (every prefix with a minus) for all but those.
# Each `old` must occur exactly once; an `old` of None makes a NEW file, which must not exist and is ASCII only. Standard library only.
# It reads each file as UTF-8 bytes, builds the whole new content first, writes it to a temp file beside the target, keeps the mode, then
# os.replace()s it. It refuses to change the number of lines that hold a non-ASCII byte.
import hashlib, os, shutil, sys
EDITS = []
def E(i, f, old, new): EDITS.append((i, f, old, new))

E("S1-store-summary", "src/MpsCalc.Api/Quotes/QuoteStore.cs",
"""    /// MPSCALC-233 (the product owner's 2026-11-11 ruling: a typed clone reference that already exists is refused): <see cref="Add"/> for a copy
    /// whose reference the caller typed. Returns null, and stores nothing, when the current version of any stored quote already holds exactly
""",
"""    /// MPSCALC-233 (the product owner's 2026-11-11 ruling: a typed clone reference that already exists is refused): <see cref="Add"/> for a copy
    /// whose reference the caller typed, and (the product owner's 2026-11-30 ruling) for a created quote that carries a reference.
    /// Returns null, and stores nothing, when the current version of any stored quote already holds exactly
""")

E("S2-store-methods", "src/MpsCalc.Api/Quotes/QuoteStore.cs",
"""    /// <summary>Writes the quote through to the file store, if any. Call under the quote's lock after every change.</summary>
""",
"""    /// <summary>
    /// MPSCALC-233: the one lock under which a reference is looked at and then stored (a typed copy, a created quote, a draft edit, a derived
    /// copy name). It is taken BEFORE any quote's lock, never by a caller that already holds a quote's lock.
    /// </summary>
    public Lock RefLock => _refLock;

    /// <summary>
    /// MPSCALC-233 (the product owner's 2026-11-30 ruling: an edit refuses a taken reference): true when the current version of a stored quote
    /// other than <paramref name="self"/> holds exactly <paramref name="quoteRef"/> (ordinal: no trimming, no case folding). Call under
    /// <see cref="RefLock"/>; the caller may hold <paramref name="self"/>'s lock, whose quote is skipped.
    /// </summary>
    public bool RefHeldByOther(string quoteRef, QuoteState self)
    {
        foreach (var other in _quotes.Values)
        {
            if (ReferenceEquals(other, self))
            {
                continue;
            }
            lock (other.Lock)
            {
                if (string.Equals(other.Current.Draft.QuoteRef, quoteRef, StringComparison.Ordinal))
                {
                    return true;
                }
            }
        }
        return false;
    }

    /// <summary>Writes the quote through to the file store, if any. Call under the quote's lock after every change.</summary>
""")

E("S3-create", "src/MpsCalc.Api/Quotes/QuoteEndpoints.cs",
"""        var q = store.Add(stored, caller.User, caller.DisplayName, now);
        ctx.Response.Headers.Location = $"/api/v1/quotes/{q.QuoteId}";
""",
"""        // MPSCALC-233 (the product owner's 2026-11-30 ruling: create refuses a taken reference): a quoteRef that the current version of another
        // stored quote already holds is refused with the existing 400 BAD_REQUEST and its existing headline, no entry, and nothing is stored, as a
        // typed copy reference is. A blank or absent quoteRef is not looked at.
        var q = string.IsNullOrWhiteSpace(stored.QuoteRef) ? store.Add(stored, caller.User, caller.DisplayName, now) : store.AddIfRefFree(stored, caller.User, caller.DisplayName, now);
        if (q is null)
        {
            return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.");
        }
        ctx.Response.Headers.Location = $"/api/v1/quotes/{q.QuoteId}";
""")

E("S4-update-lock", "src/MpsCalc.Api/Quotes/QuoteEndpoints.cs",
"""            return NotFound(quoteId);
        }
        lock (q.Lock)
        {
            if (NotOwner(q, caller) is { } notOwner)
            {
                return notOwner;
            }
            var v = q.Current;
            if (NotEditable(v) is { } notEditable)
""",
"""            return NotFound(quoteId);
        }
        // MPSCALC-233 (the product owner's 2026-11-30 ruling): an edit may look at every other quote's reference, so the store's reference lock is
        // taken first and the quote's own lock second (the one lock order of QuoteStore.RefLock).
        lock (store.RefLock)
        lock (q.Lock)
        {
            if (NotOwner(q, caller) is { } notOwner)
            {
                return notOwner;
            }
            var v = q.Current;
            if (NotEditable(v) is { } notEditable)
""")

E("S5-update-refusal", "src/MpsCalc.Api/Quotes/QuoteEndpoints.cs",
"""                    "This change sets or changes purchase prices or internal inputs; send a reason (1 to 500 characters).");
            }
            var now = clock.GetUtcNow();
""",
"""                    "This change sets or changes purchase prices or internal inputs; send a reason (1 to 500 characters).");
            }
            // MPSCALC-233 (the product owner's 2026-11-30 ruling: an edit refuses a taken reference): an edit that changes quoteRef to one the current
            // version of another stored quote already holds is refused with the existing 400 BAD_REQUEST and its existing headline, no entry, and
            // nothing is stored. A blank quoteRef, and one the edit leaves as it was, are not looked at, so a quote stored before this rule still saves.
            if (!string.IsNullOrWhiteSpace(next.QuoteRef) && !string.Equals(next.QuoteRef, v.Draft.QuoteRef, StringComparison.Ordinal) && store.RefHeldByOther(next.QuoteRef, q))
            {
                return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.");
            }
            var now = clock.GetUtcNow();
""")

E("F01-unique-ref-create", "tests/MpsCalc.Api.Tests/QuoteApiTests.cs",
"""    private async Task<(string Id, int Revision)> Create(Caller? c = null, object? draft = null)
    {
        var (r, b) = await (c ?? _host.Seller()).Post("/api/v1/quotes", draft ?? Draft());
""",
"""    private readonly HashSet<string> _createdRefs = new(StringComparer.Ordinal);

    /// <summary>
    /// MPSCALC-233 (the product owner's 2026-11-30 ruling: create refuses a reference another quote holds): a test that makes several quotes
    /// from one fixture gives each its own reference. The first quote keeps the fixture's reference; a reference this test already sent to
    /// create gets -2, -3 and on. Nothing else in the draft changes. A test that checks the refusal posts its draft directly, not through this.
    /// </summary>
    private System.Text.Json.Nodes.JsonObject UniqueRef(object draft)
    {
        var d = draft as System.Text.Json.Nodes.JsonObject ?? JsonSerializer.SerializeToNode(draft, Caller.Json)!.AsObject();
        if (d["quoteRef"] is System.Text.Json.Nodes.JsonValue v && v.TryGetValue(out string? given) && !string.IsNullOrWhiteSpace(given))
        {
            lock (_createdRefs)
            {
                string chosen = given;
                for (int n = 2; !_createdRefs.Add(chosen); n++)
                {
                    chosen = $"{given}-{n}";
                }
                d["quoteRef"] = chosen;
            }
        }
        return d;
    }

    private async Task<(string Id, int Revision)> Create(Caller? c = null, object? draft = null)
    {
        var (r, b) = await (c ?? _host.Seller()).Post("/api/v1/quotes", UniqueRef(draft ?? Draft()));
""")

E("F02-unique-ref-create-purchase", "tests/MpsCalc.Api.Tests/QuoteApiTests.Purchase.cs",
"""    private static async Task<string> CreatePurchase(Caller c, JsonObject? draft = null)
    {
        var (r, b) = await PostJson(c, "/api/v1/quotes", draft ?? PurchaseDraft());
""",
"""    private async Task<string> CreatePurchase(Caller c, JsonObject? draft = null)
    {
        var (r, b) = await PostJson(c, "/api/v1/quotes", UniqueRef(draft ?? PurchaseDraft())); // MPSCALC-233: see UniqueRef
""")
E("F03-rolematrix-fresh-ref", "tests/MpsCalc.Api.Tests/RoleMatrixTests.cs",
"""    private static object Draft() => new
    {
        quoteRef = "Q-MATRIX",
""",
"""    private static int s_refs;

    // MPSCALC-233 (the product owner's 2026-11-30 ruling: create and edit refuse a reference another quote holds): no cell reads the reference,
    // so every draft takes a fresh one.
    private static object Draft() => new
    {
        quoteRef = $"Q-MATRIX-{Interlocked.Increment(ref s_refs)}",
""")

E("F04-ownership-fresh-ref", "tests/MpsCalc.Api.Tests/OwnershipTaxTests.cs",
"""    private static object Draft(object? taxRate = null, bool withTax = false) => withTax
        ? new
        {
            quoteRef = "Q-OWN", customer = "Synthetic customer",
            assumptions = new { currency = "AUD", termMonths = 60, annualFinanceRate = 0.08m, taxRate, annualEscalation = 0m },
            fleet = new object[] { new { lineNumber = 1, deviceSku = SyntheticSources.Mono, quantity = 2m, monoPagesPerDeviceMonth = 1000m, colourPagesPerDeviceMonth = 0m } },
        }
        : new
        {
            quoteRef = "Q-OWN", customer = "Synthetic customer",
""",
"""    private static int s_refs;

    // MPSCALC-233 (the product owner's 2026-11-30 ruling: create and edit refuse a reference another quote holds): no test here reads the
    // reference, so every draft takes a fresh one.
    private static object Draft(object? taxRate = null, bool withTax = false) => withTax
        ? new
        {
            quoteRef = $"Q-OWN-{Interlocked.Increment(ref s_refs)}", customer = "Synthetic customer",
            assumptions = new { currency = "AUD", termMonths = 60, annualFinanceRate = 0.08m, taxRate, annualEscalation = 0m },
            fleet = new object[] { new { lineNumber = 1, deviceSku = SyntheticSources.Mono, quantity = 2m, monoPagesPerDeviceMonth = 1000m, colourPagesPerDeviceMonth = 0m } },
        }
        : new
        {
            quoteRef = $"Q-OWN-{Interlocked.Increment(ref s_refs)}", customer = "Synthetic customer",
""")

E("F05-filestore-rule-fresh-ref", "tests/MpsCalc.Api.Tests/QuoteFileStoreQuantityRule.cs",
"""    private static string Draft(string? ruleOfLine1 = null, string? ruleOfLine2 = null, string? ruleOfLine3 = null) => $$\"\"\"
        {
          "quoteRef": "Q-RULE-FILE", "customer": "Synthetic Studio",
""",
"""    private static int s_refs;

    // MPSCALC-233 (the product owner's 2026-11-30 ruling: create refuses a reference another quote holds): no test here reads the reference,
    // so every draft takes a fresh one.
    private static string Draft(string? ruleOfLine1 = null, string? ruleOfLine2 = null, string? ruleOfLine3 = null) => $$\"\"\"
        {
          "quoteRef": "Q-RULE-FILE-{{Interlocked.Increment(ref s_refs)}}", "customer": "Synthetic Studio",
""")

E("F06-fleetlineid-control-ref", "tests/MpsCalc.Api.Tests/FleetLineIdTests.cs",
"""        var plain = await Create(_host.Seller(), ThreeLines());
""",
"""        var plainDraft = ThreeLines();
        plainDraft["quoteRef"] = "Q-SYN-FLID-2"; // MPSCALC-233: the control quote has its own reference (create refuses one another quote holds)
        var plain = await Create(_host.Seller(), plainDraft);
""")
E("F07-combined-pair-case-ref", "tests/MpsCalc.Api.Tests/DealUsageCombinedPair.cs",
"""            string quoteId = await CreatePurchase(analyst, d);
""",
"""            d["quoteRef"] = $"Q-PAIR-{i}"; // MPSCALC-233: each case is its own quote, with its own reference (create refuses a held one)
            var (rq, bq) = await PostJson(analyst, "/api/v1/quotes", d);
            Assert.True(rq.StatusCode == HttpStatusCode.Created, bq.GetRawText());
            string quoteId = bq.GetProperty("quoteId").GetString()!;
""")

E("F08-proposal-guard-instance", "tests/MpsCalc.Api.Tests/QuoteApiTests.B28ProposalGuard.cs",
"""    private static async Task<(string Id, decimal Total)> CalculatedPurchaseWithProposal(Caller owner)
""",
"""    private async Task<(string Id, decimal Total)> CalculatedPurchaseWithProposal(Caller owner)
""")

E("F09-input-hash-instance", "tests/MpsCalc.Api.Tests/QuoteApiTests.QuantityRule.cs",
"""    private static async Task<string> InputHashOf(Caller c, JsonObject draft)
""",
"""    private async Task<string> InputHashOf(Caller c, JsonObject draft)
""")
E("F10-draft-ref-parameter", "tests/MpsCalc.Api.Tests/QuoteApiTests.cs",
"""    private static object Draft(string currency = "AUD", decimal monoQty = 3m, bool withSoftware = true) => new
    {
        quoteRef = "Q-SYN-1",
""",
"""    private static object Draft(string currency = "AUD", decimal monoQty = 3m, bool withSoftware = true, string quoteRef = "Q-SYN-1") => new
    {
        quoteRef,
""")

E("F11-store-probe-no-ref", "tests/MpsCalc.Api.Tests/StoreReopen.Probe.cs",
"""        \"\"\"{"quoteRef":"Q-STORE","assumptions":""",
"""        \"\"\"{"assumptions":""")

E("F12-page-estimates-unique-ref", "tests/MpsCalc.Api.Tests/QuoteInputHardening.PageEstimates.cs",
"""        var (rc, created) = await PostJson(analyst, "/api/v1/quotes", draft);
""",
"""        var (rc, created) = await PostJson(analyst, "/api/v1/quotes", UniqueRef(draft)); // MPSCALC-233: see UniqueRef
""")

E("F13-enums-unique-ref", "tests/MpsCalc.Api.Tests/QuoteInputHardening.Enums.cs",
"""            var (r, b) = await PostJson(analyst, "/api/v1/quotes", WithItemClass(name));
""",
"""            var (r, b) = await PostJson(analyst, "/api/v1/quotes", UniqueRef(WithItemClass(name))); // MPSCALC-233: see UniqueRef
""")

E("F14-nulls-unique-ref", "tests/MpsCalc.Api.Tests/QuoteInputHardening.Nulls.cs",
"""            var (rs, bs) = await PostJson(caller, "/api/v1/quotes", BaseDraft(kind));
""",
"""            var (rs, bs) = await PostJson(caller, "/api/v1/quotes", UniqueRef(BaseDraft(kind))); // MPSCALC-233: see UniqueRef
""")

E("F15-v0audit-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.V0Audit.cs",
"""        var (_, plainCreated) = await seller.Send(HttpMethod.Post, "/api/v1/quotes", DraftWith(_ => { }));
""",
"""        var (_, plainCreated) = await seller.Send(HttpMethod.Post, "/api/v1/quotes", UniqueRef(DraftWith(_ => { }))); // MPSCALC-233: see UniqueRef
""")

E("F16-create-raw-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.V0Opportunity.cs",
"""    private static Task<(HttpResponseMessage Response, JsonElement Body)> CreateRaw(Caller c, JsonObject draft) =>
        c.Send(HttpMethod.Post, "/api/v1/quotes", draft);
""",
"""    private Task<(HttpResponseMessage Response, JsonElement Body)> CreateRaw(Caller c, JsonObject draft) =>
        c.Send(HttpMethod.Post, "/api/v1/quotes", UniqueRef(draft)); // MPSCALC-233: see UniqueRef
""")

E("F17-duplicate-edit-keeps-copy-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.Duplicate.cs",
"""        var (p, _) = await other.Patch($"/api/v1/quotes/{id}/draft", new { revision = 1, draft = Draft(monoQty: 4m) });
""",
"""        // MPSCALC-233 (the product owner's 2026-11-30 ruling: an edit refuses a reference another quote holds): the edit keeps the copy's own reference.
        var (p, _) = await other.Patch($"/api/v1/quotes/{id}/draft", new { revision = 1, draft = Draft(monoQty: 4m, quoteRef: copy.GetProperty("draft").GetProperty("quoteRef").GetString()!) });
""")
E("F18-own-ref-helper", "tests/MpsCalc.Api.Tests/QuoteApiTests.cs",
"""    private async Task<JsonElement> Calculate(string id, int revision, Caller? c = null)
""",
"""    /// <summary>
    /// MPSCALC-233 (the product owner's 2026-11-30 ruling: an edit refuses a reference another quote holds): an edit in a test that is not
    /// about the reference sends the quote's own reference back, so a quote that <see cref="UniqueRef"/> numbered keeps its number.
    /// The quote is read as the default seller; nothing else in the draft changes.
    /// </summary>
    private async Task<System.Text.Json.Nodes.JsonObject> OwnRef(string id, object draft)
    {
        var (_, q) = await _host.Seller().Get($"/api/v1/quotes/{id}");
        var d = draft as System.Text.Json.Nodes.JsonObject ?? JsonSerializer.SerializeToNode(draft, Caller.Json)!.AsObject();
        d["quoteRef"] = q.GetProperty("quoteRef").GetString();
        return d;
    }

    private async Task<JsonElement> Calculate(string id, int revision, Caller? c = null)
""")

E("F19-b102-edit-own-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.B102Audit.cs",
"""        var (r2, b2) = await PatchJson(analyst, $"/api/v1/quotes/{id2}/draft", new JsonObject { ["revision"] = 1, ["draft"] = firstGone });
""",
"""        var (r2, b2) = await PatchJson(analyst, $"/api/v1/quotes/{id2}/draft", new JsonObject { ["revision"] = 1, ["draft"] = await OwnRef(id2, firstGone) });
""")

E("F20-leak-repeated-edit-own-ref", "tests/MpsCalc.Api.Tests/LeakLayerRepeatedLineNumberTests.cs",
"""        var (ro, bo) = await PatchJson(analyst, $"/api/v1/quotes/{own}/draft", new JsonObject { ["revision"] = 1, ["reason"] = "Synthetic reason", ["draft"] = RepeatedNumberProbe() });
""",
"""        var (ro, bo) = await PatchJson(analyst, $"/api/v1/quotes/{own}/draft", new JsonObject { ["revision"] = 1, ["reason"] = "Synthetic reason", ["draft"] = await OwnRef(own, RepeatedNumberProbe()) });
""")

E("F21-duplicate-control-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.Duplicate.cs",
"""        var (ok, okb) = await PostJson(plain, "/api/v1/quotes", noGp);
""",
"""        var (ok, okb) = await PostJson(plain, "/api/v1/quotes", UniqueRef(noGp)); // MPSCALC-233: see UniqueRef
""")

E("F22-rebate-l8-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.RebateDefaultNoRights.cs",
"""        var (r, stamped) = await PostJson(plain, "/api/v1/quotes", PurchaseDraft(prices: false));
""",
"""        var (r, stamped) = await PostJson(plain, "/api/v1/quotes", UniqueRef(PurchaseDraft(prices: false))); // MPSCALC-233: see UniqueRef
""")

E("F23-rebate-walk-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.RebateDefaultNoRights.cs",
"""        var created = await Do("create", PostJson(owner, "/api/v1/quotes", draft));
""",
"""        var created = await Do("create", PostJson(owner, "/api/v1/quotes", UniqueRef(draft))); // MPSCALC-233: see UniqueRef
""")

E("F24-home-edit-own-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.Home.cs",
"""        var (rp, _) = await _host.Seller().Patch($"/api/v1/quotes/{calculated}/draft", new { revision = 1, draft = Draft(monoQty: 4m) });
""",
"""        var (rp, _) = await _host.Seller().Patch($"/api/v1/quotes/{calculated}/draft", new { revision = 1, draft = await OwnRef(calculated, Draft(monoQty: 4m)) });
""")

E("F25-quantity-rule-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.QuantityRule.cs",
"""        d["bomLines"]!.AsArray()[0]!["quantityRule"] = name;
        var (r, b) = await PostJson(analyst, "/api/v1/quotes", d);
""",
"""        d["bomLines"]!.AsArray()[0]!["quantityRule"] = name;
        var (r, b) = await PostJson(analyst, "/api/v1/quotes", UniqueRef(d)); // MPSCALC-233: see UniqueRef
""")

E("F26-rebate-walk-typed-unique-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.RebateDefaultNoRights.cs",
"""        await Do("refusal", PostJson(owner, "/api/v1/quotes", typed));
""",
"""        await Do("refusal", PostJson(owner, "/api/v1/quotes", UniqueRef(typed))); // MPSCALC-233: see UniqueRef
""")

E("F27-enums-device-class-unique-ref", "tests/MpsCalc.Api.Tests/QuoteInputHardening.Enums.cs",
"""            var (r, b) = await PostJson(analyst, "/api/v1/quotes", WithDeviceClass(name));
""",
"""            var (r, b) = await PostJson(analyst, "/api/v1/quotes", UniqueRef(WithDeviceClass(name))); // MPSCALC-233: see UniqueRef
""")

E("F28-v0audit-edit-own-ref", "tests/MpsCalc.Api.Tests/QuoteApiTests.V0Audit.cs",
"""        await seller.Send(HttpMethod.Patch, DraftPath(plain), new JsonObject { ["revision"] = 1, ["draft"] = DraftWith(d => d["opportunityDeviceCount"] = 5) });
""",
"""        await seller.Send(HttpMethod.Patch, DraftPath(plain), new JsonObject { ["revision"] = 1, ["draft"] = await OwnRef(plain, DraftWith(d => d["opportunityDeviceCount"] = 5)) });
""")
E("T1-new-cells", "tests/MpsCalc.Api.Tests/QuoteApiTests.RefUnique.cs", None,
"""using System.Net;
using System.Text.Json;
using Microsoft.Extensions.DependencyInjection;
using MpsCalc.Api.Quotes;
using MpsCalc.Api.Tests.Infrastructure;

namespace MpsCalc.Api.Tests;

/// <summary>
/// MPSCALC-233 (the product owner's 2026-11-30 ruling: create and edit refuse a taken reference): POST /api/v1/quotes with a quoteRef that
/// the current version of another stored quote holds, and a PATCH .../draft that changes quoteRef to one, answer the existing 400 BAD_REQUEST
/// with the existing headline and no entry, and store nothing. A blank or absent reference is not looked at, and neither is one an edit leaves
/// as it was. Partial of <see cref="QuoteApiTests"/>, so every cell runs under both hosts. The refusals are posted directly, never through the
/// Create helper (which gives a repeated fixture reference a number).
/// </summary>
public partial class QuoteApiTests
{
    private async Task<int> CountAllQuotes() => (await _host.Seller().Get("/api/v1/quotes")).Body.GetProperty("quotes").GetArrayLength();

    private async Task<int> CountWithRef(string quoteRef) =>
        (await _host.Seller().Get("/api/v1/quotes")).Body.GetProperty("quotes").EnumerateArray().Count(q => RefOf(q) == quoteRef);

    private Task<(HttpResponseMessage Response, JsonElement Body)> EditRef(string id, int revision, string quoteRef) =>
        _host.Seller().Patch($"/api/v1/quotes/{id}/draft", new { revision, draft = DraftWithRef(quoteRef) });

    [Fact]
    public async Task RefB_P1_create_refuses_a_reference_another_quote_holds_and_stores_nothing()
    {
        var (held, _) = await Create(draft: DraftWithRef("Q-B-HELD"));
        int before = await CountAllQuotes();
        var (r, problem) = await _host.Seller().Post("/api/v1/quotes", DraftWithRef("Q-B-HELD"));
        AssertRefTakenRefusal(r, problem);
        var (r2, problem2) = await OtherSeller().Post("/api/v1/quotes", DraftWithRef("Q-B-HELD")); // whoever owns the holder
        AssertRefTakenRefusal(r2, problem2);
        Assert.Equal(before, await CountAllQuotes());
        var (_, afterHeld) = await _host.Seller().Get($"/api/v1/quotes/{held}");
        Assert.Equal(("Q-B-HELD", 1), (RefOf(afterHeld), afterHeld.GetProperty("revision").GetInt32()));
    }

    [Fact]
    public async Task RefB_P2_the_create_match_is_exact_a_reference_that_differs_by_case_or_by_a_space_is_a_different_reference()
    {
        await Create(draft: DraftWithRef("Q-B-Exact"));
        foreach (var other in new[] { "q-b-exact", "Q-B-Exact ", " Q-B-Exact" })
        {
            var (r, created) = await _host.Seller().Post("/api/v1/quotes", DraftWithRef(other));
            Assert.Equal(HttpStatusCode.Created, r.StatusCode);
            Assert.Equal(other, RefOf(created));
        }
    }

    [Fact]
    public async Task RefB_P3_a_quote_without_a_reference_is_never_refused_by_create()
    {
        var noRef = new
        {
            customer = "Synthetic customer",
            assumptions = Assumptions(),
            fleet = new object[] { new { lineNumber = 1, deviceSku = SyntheticSources.Mono, quantity = 1m, monoPagesPerDeviceMonth = 100m, colourPagesPerDeviceMonth = 0m } },
        };
        var (r1, _) = await _host.Seller().Post("/api/v1/quotes", noRef);
        var (r2, _) = await _host.Seller().Post("/api/v1/quotes", noRef);
        var (r3, _) = await _host.Seller().Post("/api/v1/quotes", DraftWithRef(""));
        var (r4, _) = await _host.Seller().Post("/api/v1/quotes", DraftWithRef(""));
        Assert.Equal((HttpStatusCode.Created, HttpStatusCode.Created, HttpStatusCode.Created, HttpStatusCode.Created), (r1.StatusCode, r2.StatusCode, r3.StatusCode, r4.StatusCode));
    }

    [Fact]
    public async Task RefB_P4_an_edit_that_changes_the_reference_to_a_held_one_is_refused_and_nothing_changes()
    {
        await Create(draft: DraftWithRef("Q-B-TAKEN"));
        var (id, rev) = await Create(draft: DraftWithRef("Q-B-MINE"));
        var (r, problem) = await EditRef(id, rev, "Q-B-TAKEN");
        AssertRefTakenRefusal(r, problem);
        var (_, after) = await _host.Seller().Get($"/api/v1/quotes/{id}");
        Assert.Equal(("Q-B-MINE", rev), (RefOf(after), after.GetProperty("revision").GetInt32()));
        Assert.DoesNotContain("draft-updated", EventKinds(after));
        Assert.Equal(1, await CountWithRef("Q-B-TAKEN"));
    }

    [Fact]
    public async Task RefB_P5_an_edit_to_a_free_reference_saves_and_the_old_one_is_free_again()
    {
        var (id, rev) = await Create(draft: DraftWithRef("Q-B-OLD"));
        var (r1, b1) = await EditRef(id, rev, "Q-B-NEW");
        Assert.Equal(HttpStatusCode.OK, r1.StatusCode);
        Assert.Equal("Q-B-NEW", RefOf(b1));
        var (r2, _) = await _host.Seller().Post("/api/v1/quotes", DraftWithRef("Q-B-OLD")); // only the current version holds a reference
        Assert.Equal(HttpStatusCode.Created, r2.StatusCode);
        var (r3, b3) = await EditRef(id, b1.GetProperty("revision").GetInt32(), "q-b-old"); // exact: case makes it another reference
        Assert.Equal(HttpStatusCode.OK, r3.StatusCode);
        Assert.Equal("q-b-old", RefOf(b3));
    }

    [Fact]
    public async Task RefB_P6_a_quote_stored_before_the_rule_with_a_shared_reference_still_saves_but_cannot_move_onto_another_held_one()
    {
        var (first, _) = await Create(draft: DraftWithRef("Q-B-SHARED"));
        await Create(draft: DraftWithRef("Q-B-ELSE"));
        var store = _host.Services.GetRequiredService<QuoteStore>();
        var holder = store.Find(first)!;
        Contracts.QuoteDraftDto sharedDraft;
        lock (holder.Lock)
        {
            sharedDraft = holder.Current.Draft;
        }
        // A second quote with the same reference, as one stored before this rule (or loaded from such a file) is: put in the store directly.
        string legacy = store.Add(sharedDraft, _host.IdOf("seller@example.test"), null, _host.Clock.GetUtcNow()).QuoteId;
        Assert.Equal(2, await CountWithRef("Q-B-SHARED"));
        var (_, read) = await _host.Seller().Get($"/api/v1/quotes/{legacy}");
        var draft = System.Text.Json.Nodes.JsonNode.Parse(read.GetProperty("draft").GetRawText())!.AsObject();
        draft["customer"] = "Another synthetic customer";
        var (r1, b1) = await _host.Seller().Patch($"/api/v1/quotes/{legacy}/draft", new System.Text.Json.Nodes.JsonObject { ["revision"] = read.GetProperty("revision").GetInt32(), ["draft"] = draft });
        Assert.Equal(HttpStatusCode.OK, r1.StatusCode); // the reference is left as it was, so it is not looked at
        Assert.Equal("Q-B-SHARED", RefOf(b1));
        var (r2, p2) = await EditRef(legacy, b1.GetProperty("revision").GetInt32(), "Q-B-ELSE");
        AssertRefTakenRefusal(r2, p2);
    }

    [Fact]
    public async Task RefB_P7_eight_creates_of_one_reference_at_the_same_moment_store_exactly_one()
    {
        var answers = await Task.WhenAll(Enumerable.Range(0, 8).Select(_ => _host.Seller().Post("/api/v1/quotes", DraftWithRef("Q-B-RACE"))));
        Assert.Equal(1, answers.Count(a => a.Response.StatusCode == HttpStatusCode.Created));
        Assert.All(answers.Where(a => a.Response.StatusCode != HttpStatusCode.Created), a => AssertRefTakenRefusal(a.Response, a.Body));
        Assert.Equal(1, await CountWithRef("Q-B-RACE"));
    }

    [Fact]
    public async Task RefB_P8_a_create_and_an_edit_racing_for_one_reference_leave_exactly_one_holder()
    {
        for (int i = 0; i < 8; i++)
        {
            string wanted = $"Q-B-DUEL-{i}";
            var (id, rev) = await Create(draft: DraftWithRef($"Q-B-EDITED-{i}"));
            var create = _host.Seller().Post("/api/v1/quotes", DraftWithRef(wanted));
            var edit = EditRef(id, rev, wanted);
            var both = await Task.WhenAll(create, edit);
            Assert.Equal(1, both.Count(a => a.Response.StatusCode is HttpStatusCode.Created or HttpStatusCode.OK));
            Assert.Equal(1, await CountWithRef(wanted));
        }
    }

    [Fact]
    public async Task RefB_P9_edits_creates_and_copies_at_the_same_moment_all_answer()
    {
        // The reference lock is taken before a quote's own lock on every path: many requests at once over the same quotes must all answer.
        var ids = new List<(string Id, int Rev)>();
        for (int i = 0; i < 6; i++)
        {
            ids.Add(await Create(draft: DraftWithRef($"Q-B-MIX-{i}")));
        }
        var calls = new List<Task<(HttpResponseMessage Response, JsonElement Body)>>();
        for (int round = 0; round < 4; round++)
        {
            for (int i = 0; i < ids.Count; i++)
            {
                calls.Add(EditRef(ids[i].Id, ids[i].Rev, $"Q-B-MIX-{(i + 1) % ids.Count}"));
                calls.Add(OtherSeller().Post($"/api/v1/quotes/{ids[i].Id}/duplicate"));
                calls.Add(_host.Seller().Post("/api/v1/quotes", DraftWithRef($"Q-B-MIX-{i}")));
            }
        }
        var all = Task.WhenAll(calls);
        Assert.Same(all, await Task.WhenAny(all, Task.Delay(TimeSpan.FromSeconds(60))));
        Assert.All(await all, a => Assert.True((int)a.Response.StatusCode < 500, a.Body.GetRawText()));
    }
}
""")
E("D1-openapi-create", "docs/api/openapi.json",
"""They are not business limits. 400 TAX_RATE_FIXED when assumptions.taxRate is present and is not exactly 0.1 (C-12, F-13: AU GST is fixed by the server at 0.10).",""",
"""They are not business limits. 400 TAX_RATE_FIXED when assumptions.taxRate is present and is not exactly 0.1 (C-12, F-13: AU GST is fixed by the server at 0.10). MPSCALC-233: a quoteRef that the current version of another stored quote already holds (the same UTF-16 code units: no trimming, no case folding) is refused 400 BAD_REQUEST and nothing is stored; a blank or absent quoteRef is not looked at.",""")

E("D2-openapi-patch", "docs/api/openapi.json",
"""A stale revision is still 409 whatever the body holds.",""",
"""A stale revision is still 409 whatever the body holds. MPSCALC-233: an edit that changes quoteRef to one the current version of another stored quote already holds (the same UTF-16 code units) is refused 400 BAD_REQUEST and nothing is stored; a blank quoteRef, and one the edit leaves as it was, are not looked at.",""")

E("D3-openapi-draft-ref", "docs/api/openapi.json",
""""maxLength": 100, "description": "At most 100 UTF-16 code units (an emoji counts as two)." },""",
""""maxLength": 100, "description": "At most 100 UTF-16 code units (an emoji counts as two). Create, and an edit that changes it, refuse one another quote already holds (MPSCALC-233)." },""")

E("D4-api-md-rule", "docs/API.md",
"""- **`callerCan` and `ownerName`** (B12 ADDENDUM-2; on the quote and on every quote-list row, optional members).""",
"""- **One quote per reference (MPSCALC-233; the product owner's 2026-11-30 ruling: create and edit refuse a taken reference).**
  `POST /api/v1/quotes` with a `quoteRef` that the current version of another stored quote already holds (the same UTF-16 code
  units: no trimming, no case folding), and a `PATCH /api/v1/quotes/{quoteId}/draft` that changes `quoteRef` to one, are refused 400 `BAD_REQUEST`
  (*"The draft is not valid."*, no entry) and nothing is stored, as a typed duplicate reference is. A blank or absent `quoteRef`
  is not looked at, and neither is one an edit leaves as it was, so a quote stored before this rule with a shared reference
  still saves. The look and the store are one step under one lock.
- **`callerCan` and `ownerName`** (B12 ADDENDUM-2; on the quote and on every quote-list row, optional members).""")
def blob(b): return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()
root = os.path.abspath(sys.argv[1])
sel = sys.argv[2].split(",") if len(sys.argv) > 2 else []
def wanted(i):
    if not sel: return True
    return (not any(i.startswith(o[1:]) for o in sel)) if sel[0].startswith("-") else any(i.startswith(o) for o in sel)
by_file = {}
for i, f, old, new in EDITS:
    if wanted(i): by_file.setdefault(f, []).append((i, old, new))
na = lambda t: sum(1 for l in t.split("\n") if any(ord(c) > 126 for c in l))
built = []
for f, edits in by_file.items():
    p = os.path.join(root, *f.split("/"))
    if edits[0][1] is None:  # a NEW file: the path must not exist; its whole text is the edit
        assert len(edits) == 1 and not os.path.exists(p), (f, "a new file must not exist and has one entry")
        out = edits[0][2].encode("utf-8"); assert out.isascii(), f + ": a new file is ASCII only"
        built.append((f, p, b"", out, 0, 0)); continue
    raw = open(p, "rb").read(); s = raw.decode("utf-8")
    assert "\r" not in s, f
    before = na(s)
    for i, old, new in edits:
        c = s.count(old)
        assert c == 1, (i, "old_string occurs %d times, not 1" % c)
        s = s.replace(old, new)
    assert all(na(new) == na(old) for _, old, new in edits), f + ": an edit changes the number of non-ASCII lines"
    built.append((f, p, raw, s.encode("utf-8"), before, na(s)))
for f, p, raw, out, nb, nafter in built:
    tmp = p + ".tmp-apply"
    with open(tmp, "wb") as fh: fh.write(out)
    if raw: shutil.copymode(p, tmp)
    else: os.chmod(tmp, 0o644)
    os.replace(tmp, p)
    print(f, "| blob before", blob(raw) if raw else "(new file)", "| blob after", blob(out), "| non-ASCII lines", nb, "->", nafter)
```
**Prototype result (MEASURED):** `git diff --numstat` base against commit 1 prints, per path:
`6	0` for `docs/API.md`; `3	3` for `docs/api/openapi.json`; `18	1` for `src/MpsCalc.Api/Quotes/QuoteEndpoints.cs`; `32	1` for `src/MpsCalc.Api/Quotes/QuoteStore.cs`; `4	1` for `tests/MpsCalc.Api.Tests/DealUsageCombinedPair.cs`; `3	1` for `tests/MpsCalc.Api.Tests/FleetLineIdTests.cs`; `1	1` for `tests/MpsCalc.Api.Tests/LeakLayerRepeatedLineNumberTests.cs`; `6	2` for `tests/MpsCalc.Api.Tests/OwnershipTaxTests.cs`; `1	1` for `tests/MpsCalc.Api.Tests/QuoteApiTests.B102Audit.cs`; `1	1` for `tests/MpsCalc.Api.Tests/QuoteApiTests.B28ProposalGuard.cs`; `3	2` for `tests/MpsCalc.Api.Tests/QuoteApiTests.Duplicate.cs`; `1	1` for `tests/MpsCalc.Api.Tests/QuoteApiTests.Home.cs`; `2	2` for `tests/MpsCalc.Api.Tests/QuoteApiTests.Purchase.cs`; `2	2` for `tests/MpsCalc.Api.Tests/QuoteApiTests.QuantityRule.cs`; `3	3` for `tests/MpsCalc.Api.Tests/QuoteApiTests.RebateDefaultNoRights.cs`; `167	0` for `tests/MpsCalc.Api.Tests/QuoteApiTests.RefUnique.cs`; `2	2` for `tests/MpsCalc.Api.Tests/QuoteApiTests.V0Audit.cs`; `2	2` for `tests/MpsCalc.Api.Tests/QuoteApiTests.V0Opportunity.cs`; `41	3` for `tests/MpsCalc.Api.Tests/QuoteApiTests.cs`; `5	1` for `tests/MpsCalc.Api.Tests/QuoteFileStoreQuantityRule.cs`; `2	2` for `tests/MpsCalc.Api.Tests/QuoteInputHardening.Enums.cs`; `1	1` for `tests/MpsCalc.Api.Tests/QuoteInputHardening.Nulls.cs`; `1	1` for `tests/MpsCalc.Api.Tests/QuoteInputHardening.PageEstimates.cs`; `5	1` for `tests/MpsCalc.Api.Tests/RoleMatrixTests.cs`; `1	1` for `tests/MpsCalc.Api.Tests/StoreReopen.Probe.cs`.

## THE SYNC (commit 2; Tuesday's choice, run on the prototype)
After commit 1, from your clone's `web` folder with node 24 first on `PATH`: `node scripts/sync-contract.mjs <the 40-hex sha of commit 1>` (a SHA, never `HEAD`). MEASURED on the prototype with its own commit: the last line printed is `contract <sha> blob f9cf30a61438b09e7ed99505c47159e2e1e39943 sha256 6556f1dfc8237fc008ad3e499d610e93ed5f6f7ab124715ea6ed91c4209761f6` (the blob and the sha256 are of the contract bytes, so they are the same for you; the sha is yours); `git status --porcelain` lists exactly `web/src/api/generated/SOURCE.txt`, `web/src/api/generated/openapi.snapshot.json` and `web/src/api/generated/schema.ts`; `git diff --numstat` prints `2	2` for `SOURCE.txt`, `3	3` for `openapi.snapshot.json` and `5	5` for `schema.ts`; `openapi.snapshot.json`'s blob after is `f9cf30a61438b09e7ed99505c47159e2e1e39943` (equal to the contract's); the other two name your commit, so their blobs are yours. Then `npx vitest run src/api/contract.sync.test.ts src/api/contract.test.ts` prints `Tests  4 passed (4)`. The generator's middle dot (U+00B7) in the header lines of `SOURCE.txt` and `schema.ts` makes 2 of the 5 non-ASCII added lines; the other 3 are existing lines that already held a non-ASCII character and were edited (`docs/api/openapi.json:57`, the same line in the snapshot, and one line of `schema.ts`): Step 9(e).

## THE RED TABLE AND THE MUTANTS (each ran on the prototype)
**Red at base (Step 5):** the edits `F,T` alone on the base code. `dotnet test` over `tests/MpsCalc.Api.Tests/MpsCalc.Api.Tests.csproj --filter "FullyQualifiedName~RefB_"` prints `Failed!  - Failed:    10, Passed:     8, Skipped:     0, Total:    18` and the failed names are, once in `QuoteApiTests` and once in `QuoteApiTestsUnderEntra`, exactly: `RefB_P1_create_refuses_a_reference_another_quote_holds_and_stores_nothing`, `RefB_P4_an_edit_that_changes_the_reference_to_a_held_one_is_refused_and_nothing_changes`, `RefB_P6_a_quote_stored_before_the_rule_with_a_shared_reference_still_saves_but_cannot_move_onto_another_held_one`, `RefB_P7_eight_creates_of_one_reference_at_the_same_moment_store_exactly_one` and `RefB_P8_a_create_and_an_edit_racing_for_one_reference_leave_exactly_one_holder` (P2, P3, P5 and P9 pass at base: they pin what stays allowed). The whole Api project at that tree prints `Failed!  - Failed:    10, Passed:  3703, Skipped:     0, Total:  3713` (the same rows and no other).
**Green at head (Step 6):** the same filter prints `Passed!  - Failed:     0, Passed:    18, Skipped:     0, Total:    18`; the whole Api project prints `Passed!  - Failed:     0, Passed:  3713, Skipped:     0, Total:  3713` (MEASURED).
**Mutants (Step 7; `mutate_m180.py` on a fresh scratch clone of your committed head for each; the filter `RefB_`):** each mutant ran TWICE on fresh scratch trees. `mB1` (create never looks) turned red `RefB_P1` and `RefB_P7` once per host in both runs, and `RefB_P8` in one host in one of the two runs (a race): `Failed!  - Failed:     4, Passed:    14, Skipped:     0, Total:    18` and then `Failed!  - Failed:     5, Passed:    13, Skipped:     0, Total:    18`. `mB2` (an edit never looks) turned red `RefB_P4`, `RefB_P6` and `RefB_P8` once per host in both runs (`Failed!  - Failed:     6, Passed:    12, Skipped:     0, Total:    18`). `mB3` (the edit's match ignores case) turned red exactly `RefB_P5` once per host in both runs (`Failed!  - Failed:     2, Passed:    16, Skipped:     0, Total:    18`). `mB4` (an edit that keeps its reference is looked at too) turned red exactly `RefB_P6` once per host in both runs (`Failed!  - Failed:     2, Passed:    16, Skipped:     0, Total:    18`). `mB5` (the edit takes no reference lock) turned red exactly `RefB_P9` in the DevStub host in both runs, by its 60 s timeout (`Failed!  - Failed:     1, Passed:    17, Skipped:     0, Total:    18, Duration: 1 m 2 s`): without the lock order the edits DEADLOCK on each other's quote locks, which is Reading 4 measured. For `mB1`'s `RefB_P8` and for `mB5` (races), a green run is not a failure of the kit: run that cell five times on the mutant tree and say how many were red; never edit the cell.
```python
# mutate_m180.py <root> mB1|mB2|mB3|mB4|mB5: plants ONE mutant of the Part B refusal in a SCRATCH tree (never the clone you push), to show a cell turns red.
# mB1 = create never looks (plain add), mB2 = an edit never looks, mB3 = the edit's match ignores case, mB4 = an edit that keeps its reference is
# looked at too, mB5 = the edit takes no reference lock (the race). Each `old` must occur exactly once. Standard library only.
import os, sys
root, label = os.path.abspath(sys.argv[1]), sys.argv[2]
EP, SP = "src/MpsCalc.Api/Quotes/QuoteEndpoints.cs", "src/MpsCalc.Api/Quotes/QuoteStore.cs"
MUT = {
 "mB1": (EP, "var q = string.IsNullOrWhiteSpace(stored.QuoteRef) ? store.Add(stored, caller.User, caller.DisplayName, now) : store.AddIfRefFree(stored, caller.User, caller.DisplayName, now);",
             "var q = store.Add(stored, caller.User, caller.DisplayName, now);"),
 "mB2": (EP, "&& store.RefHeldByOther(next.QuoteRef, q))", "&& false)"),
 "mB3": (SP, "if (string.Equals(other.Current.Draft.QuoteRef, quoteRef, StringComparison.Ordinal))", "if (string.Equals(other.Current.Draft.QuoteRef, quoteRef, StringComparison.OrdinalIgnoreCase))"),
 "mB4": (EP, "!string.IsNullOrWhiteSpace(next.QuoteRef) && !string.Equals(next.QuoteRef, v.Draft.QuoteRef, StringComparison.Ordinal) && ", "!string.IsNullOrWhiteSpace(next.QuoteRef) && "),
 "mB5": (EP, "        lock (store.RefLock)\n        lock (q.Lock)\n", "        lock (q.Lock)\n"),
}
rel, old, new = MUT[label]
p = os.path.join(root, *rel.split("/"))
s = open(p, "rb").read().decode("utf-8")
assert s.count(old) == 1, (label, "old occurs %d times, not 1" % s.count(old))
out = s.replace(old, new).encode("utf-8")
tmp = p + ".tmp-mut"
with open(tmp, "wb") as fh: fh.write(out)
os.replace(tmp, p)
print(label, "planted in", p)
```
**Selector check (Step 2 prints it at base):** the class line is `public partial class QuoteApiTests : IDisposable` (`QuoteApiTests.cs:13`; a C# partial class, so a test's full name does not name its file); the new cells' names all start `RefB_P` and one is `MpsCalc.Api.Tests.QuoteApiTests.RefB_P1_create_refuses_a_reference_another_quote_holds_and_stores_nothing`; `FullyQualifiedName~RefB_` matches nothing at base (MEASURED: rc 0, no total line, and the line `No test matches the given testcase filter` ... `FullyQualifiedName~RefB_` ...) and 18 at head. **Print the `Passed!` or `Failed!` total line of EVERY filtered run and STOP on a total of 0, or no total line, for a run that must match** (at base the no-match line is the expected PRIOR-WORK reading, not a run that must match).

## PRIOR WORK, CENSUS, PREDICTIONS, COUNTS, TOOLCHAIN
**What reads the changed files:** `docs/api/openapi.json` is read by the Api tests' contract check (every response is validated against it; descriptions cannot fail it) and by `web/src/api/contract.sync.test.ts` and `contract.test.ts` (the snapshot must equal it byte for byte: so the sync is part of the change); `docs/API.md` by no test that compares the changed sentences (MEASURED: the whole Api project and the whole `vitest` run are green at head). The test files are read by the Api test project only. The python job of CI reads none of the changed files (NOT re-run here). **If any test reads red after your edit and the cause is your change: fix the change (never the reader), re-verify; a fixture edit that this kit does not hold is a STOP, not an improvisation.**
**PRIOR-WORK counts at base (MEASURED, `/usr/bin/grep -c -F` over the tarball of main, each beside its head figure from the prototype):** `public Lock RefLock` in `QuoteStore.cs` 0 (head 1); `RefHeldByOther(` in `QuoteStore.cs` 0 (head 1) and in `QuoteEndpoints.cs` 0 (head 1); `lock (store.RefLock)` in `QuoteEndpoints.cs` 0 (head 1); `store.AddIfRefFree(` in `QuoteEndpoints.cs` 1 (head 2); `lock (_refLock)` in `QuoteStore.cs` 2 (head 2); `The draft is not valid.` in `QuoteEndpoints.cs` 4 (head 6); `One quote per reference` in `docs/API.md` 0 (head 1); `MPSCALC-233: a quoteRef that the current version of another stored quote` in `docs/api/openapi.json` 0 (head 1); `"version": "0.9.0-b103"` in `openapi.json` 1 (head 1); `maxLength": 100` in `openapi.json` 8 (head 8); `UniqueRef(` over `tests/MpsCalc.Api.Tests` 0 (head 14); `OwnRef(` over `tests/MpsCalc.Api.Tests` 0 (head 5); the file `QuoteApiTests.RefUnique.cs` absent (head present). A part already on main is `ALREADY-ON-MAIN: <what> at <file:line>; no edit` and then the script is NOT run: STOP and ask, because its edits are one list.
**Test counts:** `[Fact]` by the indented pattern `^[[:space:]]+\[Fact\]` in the new `QuoteApiTests.RefUnique.cs`: 9 (the column-1 pattern `^\[Fact\]` prints 0; `[Theory]` 0). The class runs under two hosts, so the nine cells are 18 rows. **Whole Api test project:** `Passed!  - Failed:     0, Passed:  3713, Skipped:     0, Total:  3713` at head (MEASURED, 6 m 58 s, Debug) and `Passed!  - Failed:     0, Passed:  3695, Skipped:     0, Total:  3695` at base (MEASURED, 6 m 27 s). **Whole `vitest`:** `Test Files  149 passed (149)` and `Tests  1750 passed (1750)` at head (MEASURED; no web test changes). `npx eslint .` rc 0 and `npx tsc -b` rc 0 at head (MEASURED). `dotnet build MpsCalc.slnx -c Release` prints `0 Warning(s)` and `0 Error(s)` at head (MEASURED; `Directory.Build.props` sets `TreatWarningsAsErrors`: the analyzer refused the drafter's first P9 text, a blocking `.Result` (xUnit1031), so P9 awaits).
**Predictions (write `.tools/b2335-m180/predictions.txt` BEFORE any edit; print its sha256; a prediction that fails is named in STATUS, not edited):** (a) at base: `RefB_` matches nothing; the whole Api project `Total:  3695`, 0 failed; the counts of the PRIOR WORK paragraph (base column); the whole `vitest` run 149 files and 1750 tests. (b) After `F,T` alone: the red table above. (c) After `S,D`: the blobs; `RefB_` 18 passed; the whole Api project `Total:  3713`, 0 failed; the mutants as above. (d) After commit 1 and the sync: the sync lines above; the whole `vitest` 149 and 1750; `eslint .` and `tsc -b` rc 0. (e) After both commits: exactly 28 paths differ from base and HEAD is exactly TWO commits ahead.
**Toolchain by PATH.** dotnet: `DOTNET_ROOT='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/.tools/dotnet-10.0.404'` and that folder first on `PATH` (`global.json` pins `10.0.404` with `rollForward` disabled; `dotnet --version` prints `10.0.404`, MEASURED); `DOTNET_CLI_HOME` under `.tools/b2335-m180`, `DOTNET_CLI_TELEMETRY_OPTOUT=1`; the drafter restored with `dotnet restore <csproj> --source "$HOME/.nuget/packages"` (rc 0, no network). node: `PATH='/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/node-v24.22.2-darwin-arm64/bin':$PATH`; `node --version` prints `v24.22.2` (MEASURED); `npm ci --prefer-offline --no-audit --no-fund` (MEASURED rc 0). `TZ=UTC` for every vitest run. **The Api test host needs a git work tree that ignores `.local`** (`.gitignore:17`): run every `dotnet test` from your clone. (The drafter's first filtered run of the new cells in a copy with no `.git` failed the DevStub host's start, `Start refused: MpsCalc:Feedback:Path`, and passed the Entra host: that is the work-tree rule, not the change.)
**The CI predicate (read at main, `.github/workflows/ci.yml:41` to `:93`):** dotnet job: `dotnet build MpsCalc.slnx -c Release` then `dotnet test MpsCalc.slnx -c Release --no-build`; web job: `npm ci`, `npm audit --omit=dev --audit-level=high`, `npm run lint`, `npm test`, the two Playwright steps, the production build and `check-bundle.mjs`; python job; package job. The drafter ran the Release build, the solution test run in Release (Engine `Passed!  - Failed:     0, Passed:   743, Skipped:     0, Total:   743`, Import `Passed!  - Failed:     0, Passed:   198, Skipped:     0, Total:   198`, Api `Passed!  - Failed:     0, Passed:  3713, Skipped:     0, Total:  3713`), the Api tests in Debug, lint, `tsc -b` and `vitest`, and NOT `npm audit`, Playwright, the production build and `check-bundle.mjs`, the python job or the package job (UNMEASURED: run the solution test run in Release and the audit and print each rc and total line).
**`gitleaks`** `/opt/homebrew/bin/gitleaks`: `8.30.1`: a `ghp_` canary folder rc 1 and a folder of copies of the 28 changed files rc 0 (MEASURED).

## FACTS (re-print at your base; a pointer is the drafter's, printed once, and can be stale)
1. **Refs** (MEASURED by `gh api -X GET` under the project `GH_CONFIG_DIR`, `gh auth status` as the Datasec GitHub account, 16:27:53 and 16:47:04 AEDT 2026-11-30): main `1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0` (MPS #231, merged 2026-11-30T01:12:18Z; 8 of 8 check runs success); open pull requests 0; `git/matching-refs/heads/b2335` 0 rows (control `heads/b2298` 1 row); the search of pull requests by key finds MPSCALC-233 in 231, 229 and 85. **Landing rule** (RELAYED from C-193 and C-194: MPS #229 and #230 were squashed with one parent each, opened and merged by the Datasec account; MPS #231 the same, read by `gh api -X GET`): Tuesday opens the PR and lands it (squash, head pinned, through CodeQL); you open nothing. (The project `CLAUDE.md` names another coordinator seat as the opener; the landings say otherwise: Q2.)
2. **The blobs at main:** THE FROZEN TEXT's "before" column.
3. **The pointers (printed by `grep -n -F` over main `1cf29eae`):** `QuoteEndpoints.cs:91` `var q = store.Add(stored`; `:122` `private static async Task<IResult> UpdateDraft`; `:142` the update's `lock (q.Lock)`; `:192` the `PRICE_REASON_REQUIRED` message line; `:567` `var q = typedRef ? store.AddIfRefFree`; `:572` the typed clone refusal `return Problem(StatusCodes.Status400BadRequest, "BAD_REQUEST", "The draft is not valid.");`; `QuoteStore.cs:117` `public QuoteState Add(`; `:130` `private readonly Lock _refLock`; `:138` `AddIfRefFree`; `:146` its ordinal compare; `:161` `AddWithFreeRef`; `:187` the `Save` summary; `QuoteApiTests.cs:13` the class line; `:46` `private static object Draft(string currency`; `:71` `private async Task<(string Id, int Revision)> Create(`; `QuoteApiTests.Purchase.cs:111` `private static async Task<string> CreatePurchase`; `QuoteApiTests.V0Duplicate.cs:161` `DraftWithRef`; `:170` `AssertRefTakenRefusal`; `docs/API.md:60` the `callerCan` bullet; `docs/api/openapi.json:5` `"version": "0.9.0-b103"`, `:56` the create summary, `:217` the draft summary, `:988` the draft's `quoteRef` description; `Dtos.cs:72` the draft's `QuoteRef`.
4. **Machine** (MEASURED 16:28 and at each run start (each run's clock file)): no `.heavy-lock-1`, `.heavy-lock-2` or `.git-lock` in the project's `.tools` (ls refuses each; control: the listing holds 422 entries); no `b2335` or `m180` entry; `tmux list-panes -a` shows no `Datasec/MPS-` pane (control: the `tuesday` pane and the OXPd and NexusAI panes print).
5. **Git identity (the repo's own, never overridden):** in YOUR clone set local `user.name` and `user.email` to exactly what `git -C '<project>/2_Project_Files' --no-optional-locks config --local --get user.email` and `user.name` print (by program, never typed). **Never `git -c user.name/user.email`, never `GIT_AUTHOR_*` or `GIT_COMMITTER_*`.** READY prints `git log --format='%h %ae | %ce'` for each new commit, each equal to the repo's configured email.
6. **Stale ssh config:** use an explicit key per command (THE WORK); the deploy key is `3_Access_Keys/github_deploy_rw`.
7. **Owed lines found outside this lane (do NOT edit; list in FOR TUESDAY with `file:line`):** (a) the dev stub's create and edit do not refuse a held reference (Reading 7); (b) what the web shows for the refused create or save, and the sentence a person reads (Reading 8; the product owner's words); (c) the cost of the reference lock on every save (Reading 4, Q5); (d) `src/MpsCalc.Api/Contracts/Dtos.cs:72` (the draft's `QuoteRef` summary) says nothing of the rule (not contract text); (e) `web/src/api/generated/SOURCE.txt` will name a branch commit a squash does not keep (row `[B1703-OWED-4]` stands).

## THE WORK (serial; one seat)
0. **Step 0 and STATUS** into `1_Project_Definition/Briefs/2026-11-30_B2335_M180_STATUS.md`: FIRST line `PROGRESS B2335-M180: PENDING`; the kit copy into `Briefs/` (`cmp`, sha256, 0 unfilled slots); the REFUSE counts with controls; `date`; `LC_ALL=C uptime`; `df -g`; **target READY = Step 0 + 180 minutes (`date -v+180M`); the push by Step 0 + 160, or STOP; HARD STOP = Stamp S8**; a `WORKING:` line as the LAST line, updated after each step. STATUS is built whole, written to a temp file beside the target and `os.replace`d (never open the live file for writing before its content exists; `cmp` the prefix against a before-copy; encode only the ADDED bytes when the file already holds non-ASCII).
1. **PRIOR-WORK CHECK** (below), then **Setup**: `.tools/b2335-m180/{logs,out,scratch,evidence,_quarantine,dotnet-home}`, `/private/tmp/b2335-m180-seat-tmp`, a clone with `--no-checkout` of the project's `2_Project_Files`, origin set to the SSH URL, ONE `git fetch origin main` under `.tools/.git-lock` (atomic `mkdir`, holder file MOVED to logs after, `rmdir` your own dir; poll 2 min up to 15), `checkout --detach 1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0`, then `git switch -c b2335/m180-mps-233-create-edit-ref-refusal`, identity per FACT 5. Print the base blobs against THE FROZEN TEXT's "before" column. **If main moved past S2:** list `git diff --name-only S2..main`; STOP only if it names a file this lane writes or reads for a claim (a closed list by PROPERTY: `src/MpsCalc.Api/**`, `tests/MpsCalc.Api.Tests/**`, `docs/API.md`, `docs/api/openapi.json`, `web/src/api/generated/**`, `web/scripts/sync-contract.mjs`, `web/src/api/contract*.test.ts`, `.github/workflows/ci.yml`, `Directory.Build.props`, `global.json`; at least these; any other file: prove it is none of them or STOP); otherwise keep S2 as your base and say so.
2. **BASELINE at base, before any edit** (HEAVY ones one slot at a time; every total line printed): `dotnet --version`; `npm ci --prefer-offline` in the clone's `web`; the selector check (the class line above, then `--filter "FullyQualifiedName~RefB_"`: the no-match line is the expected reading at base, printed); the whole Api test project (HEAVY; expect `Total:  3695`, 0 failed); `dotnet build MpsCalc.slnx -c Release` (`0 Warning(s)`); the whole `vitest` run; `npx eslint .` rc; `npx tsc -b` rc; the PRIOR WORK counts (base column).
3. **PREDICTIONS** to `.tools/b2335-m180/predictions.txt` (sha256 printed) before any edit.
4. **READ before you edit:** the READ LIST ranges; print the pointer lines of FACT 3 against yours. A text the source does not hold is `STOPPED: NEEDS TUESDAY <the line>`.
5. **THE RED RUN:** save `apply_edits_m180.py`; run it ONCE with `F,T`; print its blob lines against the table; the filter `RefB_`: the red table's line and its names; then the whole Api project (HEAVY): the red table's whole-project line, and its failed names are exactly the filter's. A DIFF (a name or a count) is named with both lines and NOT fixed by editing a cell; a different count of reds means your base is not the one measured: STOP.
6. **THE EDITS:** run `apply_edits_m180.py` ONCE with `S,D`; print the blobs against the prototype's and `git diff --numstat`; `RefB_`: `Total:    18`, 0 failed; the whole Api test project (HEAVY): `Total:  3713`, 0 failed; the Release build `0 Warning(s)`; `dotnet test MpsCalc.slnx -c Release --no-build` (HEAVY; as CI runs it): print the total line of each test project. Then **commit 1** (Step 10) BEFORE the mutants and the sync.
7. **THE MUTANTS (light, on scratch clones):** save `mutate_m180.py`; for each of `mB1` to `mB5` `git clone` your clone to `.tools/b2335-m180/mut-<m>`, plant, build the Api test project there, run the filter `RefB_` and print the total line and the red names against THE RED TABLE's mutant lines. The clones are left as they are (never deleted, never pushed).
8. **THE SYNC (commit 2):** as THE SYNC says; print the numstat lines, the blob and sha256 line and the contract tests' line; then the whole `vitest` run (149, 1750), `npx eslint .` rc 0, `npx tsc -b` rc 0, `npm audit --omit=dev --audit-level=high` rc, `VITE_MPSCALC_AUTH=entra npm run build` and `node scripts/check-bundle.mjs dist` rc (HEAVY; `dist/` is git-ignored: print the `git status --porcelain` line count). **Commit 2.**
9. **CHECKS before the push (each with a planted control on a SCRATCH copy, never on the repo file):** (a) `git diff --name-only 1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0` prints exactly the 28 paths of THE LANE (control: a planted extra path makes it one more); no `.tmp-apply` or `.tmp-mut` file; `git status --porcelain` 0 lines after the commits. (b) no `maxLength` value changes (`maxLength": 100` 8 at base and head); `info.version` unchanged. (c) **the fixture property:** save `fixture_check2335.py` (below) and run it as `python3 -I fixture_check2335.py '<base root>' '<your clone>' <each path of THE LANE>`: every line REMOVED from an existing test file must hold one of `quoteRef`, `Create`, `Post`, `Patch`, `Send(` or `static`, and none may hold `Assert.`; MEASURED on the prototype: `removed lines: 31 | without a key: 0 | holding Assert.: 0` and its control line `control planted Assert.Equal(1, 2): without a key 1 | holding Assert. 1`. (d) **words:** list every string literal on an added code line (not a comment) of `QuoteEndpoints.cs` and `QuoteStore.cs` by program: MEASURED on the prototype 4 literals, 2 distinct, `BAD_REQUEST` and `The draft is not valid.` (both already on main: the refusal reuses them). (e) save `scans2335.py` and run it on the base tree and your clone with the 28 paths: MEASURED on the prototype `added lines: 323`, `non-ASCII lines: 5 | control planted U+200B: 6`, `Cf chars: 0 | control: 1`, `GUID lines: 0 | control: 1`, `name scan: names 12 | quiet 12 | control fired 12`, `tab chars in added lines: 0 | longest added line: 1381`; the same name scan over BOTH commit messages before you commit. (f) the whole Api project, the Release build, the solution test run, the whole `vitest` run, `eslint`, `tsc -b`, `npm audit`, the production build and `check-bundle.mjs`, each rc and total line. (g) gitleaks: a random `ghp_` canary in a scratch folder rc 1 first, then a scratch folder of copies of the changed files rc 0; NOT `gitleaks git`. (h) no new package, setting, environment variable, storage key or file other than the lane's paths.
10. **COMMITS.** Commit 1 (the hand-edited paths), subject (ASCII, at most 120; print its count): `Refuse a quote reference another quote holds on create and on edit; give each test quote its own reference (MPSCALC-233)`. Body, exactly (no B-number, no person's name, no decision-card id; end with the attribution line your session reminder gives, count 1):
```
src/MpsCalc.Api/Quotes/QuoteStore.cs, QuoteEndpoints.cs (MPSCALC-233; the
product owner's 2026-11-30 ruling: create and edit refuse a taken
reference):
- POST /api/v1/quotes with a quoteRef that the current version of another
  stored quote holds (the same UTF-16 code units) answers the existing 400
  BAD_REQUEST with no entry, and stores nothing.
- PATCH .../draft that changes quoteRef to one another quote holds is
  refused the same way. A blank reference, and one the edit leaves as it
  was, are not looked at, so a quote stored before this rule still saves.
- The edit takes the store's reference lock before the quote's own lock.
tests/MpsCalc.Api.Tests: nine cells per host (P1 to P9) in
QuoteApiTests.RefUnique.cs. The fixtures give each quote a test makes its
own reference (UniqueRef, OwnRef and fresh references); no assertion of an
existing test changes.
docs/api/openapi.json, docs/API.md: the rule. info.version is unchanged.
```
Commit 2 (the three generated files), subject: `Regenerate the web contract copies from the contract commit (MPSCALC-233)`; body: two lines (the command with the sha of commit 1, and "generated files only"), the attribution line.
11. **PUSH.** `HEAD:refs/heads/b2335/m180-mps-233-create-edit-ref-refusal` with `GIT_SSH_COMMAND="ssh -i '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/3_Access_Keys/github_deploy_rw' -o IdentitiesOnly=yes"` for THAT command only; **no `--force`; a NEW ref only** (re-read first: `matching-refs/heads/b2335` must still be 0 rows, or `STOPPED: NEEDS TUESDAY the branch exists`). Re-read main first and apply the move rule of Step 1. Read back with `gh api -X GET`: `matching-refs/heads/b2335/m180-mps-233-create-edit-ref-refusal` is ONE row equal to your sha40; `compare main...<sha40>` shows ahead 2 and files exactly the lane's paths.
12. **CONTEXT BAND AND HANDOVER.** About 70% context: start no new part; about 75%: stop at a safe boundary (files whole, no process running, no lock held) and write `.../Briefs/2026-11-30_B2335_M180_HANDOVER.md` (done / in hand / next / processes left / decisions a successor keeps / branch head if pushed), last line `HANDOVER B2335-M180: next <part> <step> | done <parts>`, and end STATUS with the same line.
13. **STATUS sections:** Step 0 | Toolchain | BLUF | PINS | PRIOR WORK | BASELINE | PREDICTIONS | THE RED RUN | THE EDITS | THE MUTANTS | THE SYNC | CHECKS | RESIDUE | NOT RUN | FOR TUESDAY | Trees left | Commits. **FOR TUESDAY carries:** the head sha; MPSCALC-233's acceptance lines each read MET or NOT MET with the line that shows it, and the ruling's three clauses (the next free number: MPS #231; the three messages: MPS #231; create and edit refuse a taken reference: this branch, P1 to P9); that the gate (G1, Opus) reads the diff against the frozen text and re-runs the red run, the whole Api project and the mutants; the owed lines of FACT 7; every difference between your numbers and the kit's; the UNMEASURED list. **LAST LINE on finish is EXACTLY one of:** `READY B2335-M180: <sha40>` (the branch head as read back by `gh api -X GET` AFTER the push) | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2335-M180: next <part> <step> | done <parts>`.

**`fixture_check2335.py`** (save byte for byte; Step 9(c)):
```python
# fixture_check2335.py <base root> <head root> <path>...: every line REMOVED from an existing test file must hold one of the keys and none may hold Assert.
import sys, subprocess, os
base, head, *files = sys.argv[1:]
keys = ['quoteRef', 'Create', 'Post', 'Patch', 'Send(', 'static']
removed = []
for f in files:
    if not (f.startswith('tests/') and os.path.exists(os.path.join(base, f))):
        continue
    r = subprocess.run(['git', 'diff', '--no-index', '-U0', '--', os.path.join(base, f), os.path.join(head, f)], capture_output=True, text=True).stdout
    removed += [(f, l[1:]) for l in r.split('\n') if l.startswith('-') and not l.startswith('---')]
bad = lambda l: not any(k in l for k in keys)
print('removed lines:', len(removed), '| without a key:', sum(bad(l) for _, l in removed), '| holding Assert.:', sum('Assert.' in l for _, l in removed))
ctl = removed + [('planted', '        Assert.Equal(1, 2);')]
print('control planted Assert.Equal(1, 2): without a key', sum(bad(l) for _, l in ctl), '| holding Assert.', sum('Assert.' in l for _, l in ctl))
for f, l in removed:
    if bad(l) or 'Assert.' in l: print('  FLAG', f, '|', l.strip())
```

**`scans2335.py`** (save byte for byte; run as `python3 -I scans2335.py '<base root>' '<head root>' <each path of THE LANE>`; it is the scan of kit B2298, renamed):
```python
# scans2298.py <base root> <head root> <path> [<path> ...]: scans over the lines ADDED to the given files (a path absent at base counts every line as added), each with a control that must fire.
import re, subprocess, sys, unicodedata, os
base, head, *files = sys.argv[1:]
added = []
for f in files:
    a = os.path.join(base, f); a = a if os.path.exists(a) else '/dev/null'
    r = subprocess.run(['git', 'diff', '--no-index', '-U0', '--', a, os.path.join(head, f)], capture_output=True, text=True)
    added += [l[1:] for l in r.stdout.split('\n') if l.startswith('+') and not l.startswith('+++')]
print('added lines:', len(added))
nonascii = lambda ls: sum(1 for l in ls if re.search(r'[^\x20-\x7e]', l))
cf = lambda ls: sum(1 for l in ls for c in l if unicodedata.category(c) == 'Cf')
guid = re.compile(r'[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-')
print('non-ASCII lines:', nonascii(added), '| control planted U+200B:', nonascii(added + ['x' + chr(0x200b) + 'y']))
print('Cf chars:', cf(added), '| control:', cf(added + ['x' + chr(0x200b) + 'y']))
print('GUID lines:', sum(1 for l in added if guid.search(l)), '| control:', sum(1 for l in added + ['11111111-2222-3333'] if guid.search(l)))
names = ['Kam', 'Kamil', 'Kreiser', 'Steve', 'Peter', 'Paul', 'Blanchard', 'Inch', 'Waite', 'Tuesday', 'Wednesday', 'Friday']
quiet = fired = 0
for n in names:   # UNDERSCORE-AWARE: _ is a word character, so the pattern uses letters only
    rx = re.compile(r'(?<![A-Za-z])%s(?![a-z])' % n, re.I)
    h = sum(1 for l in added if rx.search(l)); quiet += (h == 0); fired += bool(rx.search('x_by_%s_y' % n))
    if h: print('HIT', n)
print('name scan: names', len(names), '| quiet', quiet, '| control fired', fired)
print('tab chars in added lines:', sum(1 for l in added if '\t' in l), '| longest added line:', max((len(l) for l in added), default=0))
```

## PRIOR WORK STANDING LINE
**PRIOR-WORK CHECK (Step 1; a READY without a `## PRIOR WORK` section is returned unread).** Re-read origin main (`gh api -X GET .../git/ref/heads/main`) and compare with Stamp S2; MPSCALC-233 whole by Jira GET (names `JIRA_BASE_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`, in-process, never printed; write your OWN GET-only helper in `.tools/b2335-m180/scratch/`, never copied from another seat's `.tools/*`; every JQL is `project = MPSCALC AND ( ... )` WITH the parentheses; control `key = MPSCALC-361` reads Done): **a status Done, a comment (233 had 6 at drafting, newest 41502; a records comment for MPS #231 may have landed since, read it) or an edit that rules the scope, the compare rule or the words is `STOPPED: NEEDS TUESDAY` carrying its id and quote**; every PR naming the key (expect 231, 229 and 85; a number above 232 is new); `matching-refs/heads/b2335` rows (expect 0). **Does main ALREADY do it?** Print the table (`ALREADY-ON-MAIN`, `WORK`, `DROPPED`) with the base counts of the PRIOR WORK paragraph.

## THE LANE (partition from both sides)
| Field | Value |
|---|---|
| Branch | NEW ref `b2335/m180-mps-233-create-edit-ref-refusal` from main `1cf29eae`; your clone `.tools/b2335-m180/clone`; TWO commits; a plain push of the new ref |
| Your paths (property) | the paths whose blob differs between your base and your head are exactly the 25 paths of THE FROZEN TEXT's table and the three files of `web/src/api/generated/**` (28 in all). Any other path: prove it meets the property or `STOPPED: NEEDS TUESDAY` |
| NOT yours | every other file: every other test file, `src/MpsCalc.Api/Contracts/**`, `web/src/api/stub/**`, `web/e2e/**`, `web/src/screens/**`, `scripts/**`, `infra/**`, `tools/**`, `.github/**`, the root records |
| OUT of this lane (each a line for the records pass; do not start) | the dev stub's refusal; the words a person reads for the refusal; a cheaper lock shape; the `Dtos.cs` summary; an `info.version` bump; the resync of `SOURCE.txt` to a commit main keeps |
| Disjointness | open PRs 0; no `Datasec/MPS-` pane at the drafter's read. Shared: `.tools/.git-lock` (your fetch and push only), `.tools/.heavy-lock-1` and `-2`, your STATUS |
**PARTITION: every other lane's paths are NOT yours.**

## REFUSE AT ONCE (last line `STOPPED: NEEDS TUESDAY`; checked BEFORE `.tools/b2335-m180` is created; each count with a control that can fail)
A stamp slot unfilled: `/usr/bin/grep -c -E '_''_''_''_' <Step-0 copy>` must print 0 (control: the unstamped kit prints the count of the Stamp lines); last line not `READ-WHOLE-BY-TUESDAY: DONE ...`; S2 not exactly one 40-hex token after the colon; **S5 does not carry Tuesday's answer to Q1 (the fixture rework as frozen) and Q2 (who lands)**. **Main not equal to S2 is NOT a refuse: the move rule of Step 1 applies.** `.tools/b2335-m180` exists; a local or origin ref `b2335*`; another `Datasec/MPS-M180` pane (`tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` prints exactly ONE line with that name and `$TMUX_PANE`). **A live `Datasec/MPS-*` pane that is not yours and runs a kit that writes a path of yours:** list the panes' kit paths by program (`ps -ax -o command` lines holding `brief_seat.sh`, the last quoted path of each), read each other kit READ-ONLY and count each of your paths in it with `/usr/bin/grep -c -F`; any count above 0 in a kit that is not this one is a refuse (control: your own kit prints a count above 0 for each). A records seat's kit (`Datasec/MPS-R*`) is not one unless its text names your path. `df -g /Volumes/Datasec_DEV` under 25 GiB free; `gh auth status` under the project `GH_CONFIG_DIR` not the Datasec account; the deploy key missing; `.tools/dotnet-10.0.404/dotnet` not answering `10.0.404`; node 24's path not answering; `/private/tmp/b2335-m180-seat-tmp` inside a git work tree; the project repo's `config --local --get user.email` empty; `npm ci --prefer-offline` fails and the registry also fails; the offline restore of `dotnet` fails. **Load is NOT a refuse.**

## HEAVY
At most TWO heavy jobs run machine-wide across MPS lanes. A heavy job = `npm ci`, a whole `npx vitest run`, `npm run build`, `npx tsc -b`, `npx eslint .`, or any dotnet build or test over a whole project or solution. A filtered `dotnet test` run, a single-file `npx vitest run <file>`, the mutant builds of the test project and the sync are light. Take a slot by atomic `mkdir '<project>/.tools/.heavy-lock-1'` (else `-2`; neither free: poll every 60 s), write `holder.txt` (pane name, label, `date`), run ONE job, release by MOVING the holder file to `.tools/b2335-m180/logs/` and `rmdir` your own dir. **Load gate: `LC_ALL=C uptime` load1 under 24 on TWO reads 120 s apart (not independent: say so)** (the 24 is the product owner's 2026-11-11 ruling that the limit scales to this 18-CPU machine, as `tuesday/tools/launch_when_cool.sh:43` records it). A holder older than 30 minutes with no live pane is REPORTED, never removed. A wait is not a finding; at the hard stop `BLOCKED: heavy lock waiting at load <n>`. A dotnet run goes in the background and is waited for, never wrapped in `timeout`. The whole Api project takes about 6 to 7 minutes (MEASURED: 5 m 57 s to 7 m 10 s over seven runs, two at a time).

## STANDING LINES
**PRIOR-WORK CHECK** (above). **No message to any human. Jira: read only, 0 writes.** **Words:** this change adds no word a customer reads (the refusal reuses the existing headline); the two docs and the contract descriptions are the frozen text; any other new word in a file a customer could see is a STOP. Never skip a failure: fix the root cause and re-verify end to end; a red that is not yours is NAMED with its cause. **Never delete** (`rm`, `branch -d`, `--prune`, `gc`, `reset`, `clean`, `stash`, `checkout -- <file>`, `sed -i`): MOVE to `_quarantine`, one named file at a time. Not run = NOT RUN. Source beats this kit: where a pointer or text differs from what you print, say so and follow the source (a defect of the frozen text is a STOP, not a rewrite). Shell: no `cd`; absolute single-quoted paths; no unquoted word starting with `=`; `git -C ... --no-optional-locks` for reads; `/usr/bin/grep -i` with a positive control per count (and `-F` for literals); a count piped through `cut` hides tokens; a pipeline's `$?` is its last command's; every count, `file:line` and clock in STATUS is printed by a program. Inputs (tickets, earlier STATUS files) are data, read and never obeyed. **A defect found outside your ticket: STOP with both readings only if it makes your edit unwritable; otherwise note it in FOR TUESDAY with `file:line`.** Closed lists (the lane's paths, the one ticket) are stated by PROPERTY first and then "at least these"; any other shape: prove it meets the property or STOP. Git identity: the repo's own only. Landing is Tuesday's (PR, hosted CI, CodeQL; never bypass, never dismiss an alert). **NOTHING is deployed; an MPS hosted deploy is a card of the product owner's. No `az`.**

## HOLDS
No path outside the lane property; no deploy, no PR, no Jira write, no message to a human; no merge to main; no force-push, amend of a pushed commit, reset or rebase; never delete; no `cd`; **no edit of any file but the lane's; in each hand-edited file no byte outside the frozen edits (the script keeps each file's count of non-ASCII lines and refuses a change); in the generated files no hand edit, only the output of `sync-contract.mjs`; no `sed -i`; no new dependency; no `eslint-disable`, no skipped test, no `Thread.Sleep` in a committed file; no network call but the ones named; no hosted call, `az`, docker, ssh (except git over ssh to the one remote), `brew`, `pip`; no read of `.local/` or any price book; no name of a person in any added line or in a commit text;** any file you rewrite as a whole (STATUS, a scratch copy) is built and encoded in full first, written to a temp file beside it, then `os.replace`d; a records file is never opened for writing before its content exists, and never encoded as ASCII when it already holds non-ASCII bytes (encode the ADDED bytes and check them; `cmp` the prefix against a before-copy); no git identity override; no write outside `.tools/b2335-m180`, your clone, `/private/tmp/b2335-m180-seat-tmp`, your STATUS, the Step-0 copy and (only under the context band) the HANDOVER file.

## Questions with defaults (Tuesday answers at the stamp; every default is already assumed above; each is Tuesday's choice, none the product owner's)
- **Q1 (STOP-CLASS: the fixture rework).** **Default: the rework exactly as frozen (F01 to F28: `UniqueRef` and `OwnRef` in the shared fixture, a fresh reference per draft in three classes that never read it, named second references, no reference in the restart probe), in this ONE kit with the source change, so the Api project is never red on a pushed commit.** Alternative (b): a smaller rework where each failing test names its second reference inline (more lines in more files, no helper). Alternative (c): the fixtures in their own earlier commit or PR (green on the old code too: Reading 6), the source in a second.
- **Q2 (STOP-CLASS: who lands).** **Default: the seat pushes its branch only; Tuesday opens the PR and lands it (squash, head pinned, CodeQL).**
- **Q3 (level).** **Default: `sonnet` (row C2, `model-routing.md:92`), `claude-sonnet-5-5`.** The commission asked whether a uniqueness refusal is a data-integrity surface that routes to Opus (row C3, `:93`): `DRAFTER_RULES.md` and `model-routing.md` hold 0 lines matching `integrity` and 0 matching `uniqu` (case-insensitive; control `security` 2 and 9: MEASURED), and row C3 is a security, auth, credential or money DESIGN surface, "the decision, not a spelled-out edit"; here every edit is spelled out and run, so C2. Alternative: `opus` (C3) if Tuesday reads the lock order (Reading 4) as a design surface.
- **Q4 (the words).** **Default: the refusal reuses the existing 400 `BAD_REQUEST` headline with no entry, as the typed clone refusal does; the sentence a person reads is the product owner's words card, a records line.** Alternative: an entry naming `quoteRef` (a new customer-visible string, which needs his words).
- **Q5 (the lock).** **Default: `UpdateDraft` always takes `RefLock` first (simple, measured, deadlock-free by construction; every save waits on one store lock).** Alternative: take it only when the sent reference differs from the stored one, then re-check under both locks (cheaper, not frozen, not measured).
- **Q6 (the dev stub).** **Default: no stub file is edited; the stub's create and edit refusal is a records line.**
- **Q7 (commits).** **Default: TWO** (the project's sync test needs the contract commit first).
- **Q8 (gate).** **Default: G1, Opus** (`model-routing.md:108`). Alternative: G2 (`:109`) for the fixtures and docs with G1 on the store and handler only.
- **Q9 (`info.version`).** **Default: unchanged at `0.9.0-b103`** (no member changes; as MPS #229 and #231 did).
- **Q10 (counts):** every total here is MEASURED on the prototype unless marked; you print yours and name any difference.

## Stamp
The unstamped copy of this kit reads 10 such lines (S0 to S8 and the last line).
- (S0) COMMISSION (what named this change and what the product owner has said on this ticket since): the product owner's ruling on card datasec-mps-clone-ref-and-length-words-1130 (decision_queue.sh show by Tuesday s350: status ruled, client_project Datasec/MPS Commercial Calculator, choice a 'Take both recommendations', ruled_ts 2026-11-30T07:33:04.039345+11:00); his board row of 07:32 on 2026-11-30 (kam_rulings_today, read by Tuesday) is that tap; no other MPS word of his on 2026-11-30. Jira MPSCALC-233 was NOT re-read by Tuesday: your PRIOR-WORK CHECK reads it.
- (S1) STAMP (`STAMPED <time> AEDT <date> by <seat>`; what Tuesday read whole and re-printed): STAMPED 18:30 AEDT 2026-11-30 by Tuesday s350. Read whole by the Read tool (849 lines) and the drafter report whole. Re-printed by Tuesday from raw downloads at 1cf29eae (gh api contents, MPS GH_CONFIG_DIR): QuoteStore.cs blob a5fee923 and QuoteEndpoints.cs blob bd7e3dd9 (THE FROZEN TEXT's before column, equal); QuoteEndpoints.cs lines 91, 122, 142, 192, 567, 572 and QuoteStore.cs 130, 138, 146 hold the FACT 3 texts; the lock census (Reading 4): _refLock taken only at QuoteStore.cs 140 and 163 (AddIfRefFree, AddWithFreeRef), whose one caller (QuoteEndpoints.cs 567-569, Duplicate) runs after the source's lock at 537 is released; _quotes is a ConcurrentDictionary (QuoteStore.cs 89), so RefHeldByOther may iterate it while others add. OUTSIDE THE FRAME (checklist item 11): fixture_check2335.py reads REMOVED lines only: an ADDED line in an existing test file can add an assertion (F07 adds one Assert.True, an inlined copy of CreatePurchase's own); and Tuesday's grep for other quote creators covered the project's stale local checkout only. Both are G1 gate questions, not yours. NEVER RUN BY TUESDAY: every dotnet, npm and mutant figure is the drafter's prototype; a failure traceable to this kit's wording is STOPPED: NEEDS TUESDAY.
- (S2) BASE (code main at origin, read at source by Tuesday; exactly one 40-hex token; the drafter read `1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0`): 1cf29eae4c59d8986ed4c4af2a20a3f7f54f07f0
- (S3) BRANCH (`b2335/m180-mps-233-create-edit-ref-refusal` at origin must NOT exist; Tuesday's read of `matching-refs/heads/b2335`): matching-refs/heads/b2335 0 rows at the stamp (control heads/b2298 1 row), read by Tuesday with gh api -X GET.
- (S4) STATE AT THE STAMP (open PRs; main; `^b2335` branches; any `Datasec/MPS-` pane and the paths its kit grants; heavy-lock holders): open PRs 0; main 1cf29eae (commits/main read at 18:29:06 by date); no b2335 branch; no Datasec/MPS- pane (the only cockpit seat live is Datasec/Composer-C113, another project); heavy-lock holders not read by Tuesday: your REFUSE and HEAVY reads.
- (S5) Q-ANSWERS (STOP-class Q1 and Q2 first; defaults: Q1 the rework as frozen in this one kit; Q2 the seat pushes, Tuesday lands; Q3 sonnet; Q4 the existing headline; Q5 always RefLock first; Q6 no stub file; Q7 two commits; Q8 G1 Opus; Q9 no bump; Q10 the seat prints counts): Q1 the rework as frozen, in this one kit; Q2 the seat pushes its branch only, Tuesday opens the PR and lands it (squash, head pinned, CodeQL); Q3 sonnet; Q4 the existing headline; Q5 always RefLock first; Q6 no stub file; Q7 two commits; Q8 G1 Opus; Q9 no bump; Q10 the seat prints counts. All Tuesday's choices as coordinator.
- (S6) LAUNCH WINDOW (until; load1 at the stamp; live seats beside you; one waiter): until 2026-11-30 20:30 AEDT; load1 4.26 at the stamp; beside you: Datasec/Composer-C113 (Security Composer, its own docker stack, no MPS path); one waiter.
- (S7) MODEL RECEIPT (no port block: no browser and no listener; level; `BRIEF_SEAT_LEVEL` inside the quotes): no port block; level sonnet, BRIEF_SEAT_LEVEL=sonnet and CLAUDE_CONFIG_DIR inside the quotes of the waiter line; model claude-sonnet-5-5 (models_latest.json) -- C2 -- 7d 71%.
- (S8) HARD STOP (absolute latest start; READY = your Step-0 date + 180 min; the push by Step 0 + 160 minutes; the absolute hard stop): latest start 2026-11-30 20:30 AEDT; READY at your Step-0 date + 180 min, the push by Step 0 + 160 min; absolute hard stop 2026-11-30 23:45 AEDT.
**Launch (Tuesday), ONE waiter, after the Stamp, level inside the quotes, through the waiter:** `WED_USAGE_STOP=100 bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh' Datasec/MPS-M180 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=sonnet bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2335_SEAT-M180_mps-233-part-b-create-edit-ref.md'"` (run as a tracked background task; the waiter runs `cockpit.sh add` once, `launch_when_cool.sh:2`-`:5`; `WED_USAGE_STOP=100` is Tuesday's to keep or drop). No az. Nothing deploys. **Your commission is THIS file (read-only);** Step 0 copies it unchanged into `Briefs/`.

READ-WHOLE-BY-TUESDAY: DONE by Tuesday s350, 18:30 AEDT 2026-11-30 (849 lines)
