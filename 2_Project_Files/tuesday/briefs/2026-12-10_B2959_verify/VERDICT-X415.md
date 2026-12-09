# VERDICT B2959 on X415 (kit B2955A): G1 gate, round 1 of 2, FULL tier

Gate B2959, Thu 2026-12-10, 08:06:18 to 08:08:33 AEDT (by `date`). HEAD `66a9bbfd6f948991536b11545f9eba6703a7f0f0`, branch `b2955a/x415-oxpd1-phone-match-step`. BASE `d2abf624824373f78c0ea4bd754028caf242bd19`. `PS` = `src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs` at HEAD; `PL` = `PhoneLink.cs`; `MT` = `tests/Datasec.Suite.Server.Tests/PanelPhoneMatchCellTests.cs`.

## FOUND

No Blocker and no Major. Two Minor findings and two Info findings.

- **MINOR-1 (a TOCTOU that is not exploitable; `PS:170` then `PS:175`; instrument: reading).** `TryPick` reads `entry.Link.State` (Linked/Away: Waiting) and then calls `entry.Link.Pick` as two separate acquisitions of the link's own lock. Both run under `PanelPhoneSignIn._sync`. The phone's callback (`PhoneLinkRoutes.cs:152`, `link.TryHold`) gets its link through `FindAway` under `_sync`, but then calls `TryHold` holding only the link's lock. So a callback can move a link from Away to Matching between the two reads. A pick posted while the link was Away is then taken as the one pick of a match the printer never showed. The impact is no greater than the design's 1-in-3 blind pick, because the poster must hold the binder, which can GET the match page anyway. Rule 3 is implemented as written. A fix, for the next lane if wanted: read the state once inside `Pick`, or return Waiting from `Pick` itself.
- **MINOR-2 (a residual Entra pending slot; `PS:701` with `EntraSignIn.cs:144-147`; instrument: reading).** `CompleteAsync` throws `InvalidArgument` before it removes the pending sign-in when the code is not visible ASCII. The callback does not check the code's characters (`PhoneLinkRoutes.cs:151-152`; `PL:259` checks only that it is not empty). A matched entry is dropped without `EndOf`, so in that case nobody cancels the started Microsoft sign-in. It stays until `PendingLifetime` (10 min) and counts against `MaxPending` (64) until `Begin` sweeps it. Reaching this needs the spending phone's key, a crafted `code`, and a right pick by the printer. `PanelSignIn.cs:376` has the same pattern, so it is not new to this diff. The page draws the Refused end correctly.
- **INFO-1 (Q3, Cancel with no binder).** `CancelAsync` answers 303 with the binder cleared even when no binder is sent (`PS:716-728`). That is Q1 (a) as stamped, not a 403. A cross-site Cancel carries no Lax binder, so it ends nothing (M10-none proves the sign-in is still redeemable). The pick route is 403 on no binder (M06).
- **INFO-2 (STATUS bookkeeping).** The kit's S1 size (10238 B) does not match the file (11753 B). The seat recorded this as D9, and it is harmless. D1 (six dead branches on owned paths) is carried from the X395K stamp correction (1) and is not a STOP. The STATUS masks the author's local part. The commit author is the clone's configured `@datasec.com.au` identity.

## Answers to the questions

1. **Rules 1-8 and the paths (TESTED by reading).** The compare by GET shows ahead 1, behind 0, and exactly the 6 paths: `M HubPaths.cs`, `M PanelPhoneSignIn.cs`, `M README.md`, `M ServerHost.cs`, `A PanelPhoneMatchCellTests.cs`, `M PanelPhoneSignInCellTests.cs`. `PL`, `PhoneLinkRoutes.cs`, `PanelSignIn.cs`, `SignInFakes.cs`, `PhoneSignInPage.cs` and `Identity.Entra/**` are untouched.
   - Rule 1: `PS:132-145` (choices read under `_sync`; fewer than 3 choices becomes Expired).
   - Rule 2: `PS:640-643`, plus the corrected comment `PS:645` and summary `PS:482-484`.
   - Rule 3: `PS:159-188`, `PhonePick` at `PS:455-468`.
   - Rule 4: `PS:660-712`, in the kit's order. It catches only `EntraException` (`PS:703`), as `PanelSignIn.cs:378`.
   - Rule 5: `PS:191-206` and `PS:715-728`.
   - Rule 6: `ServerHost.cs:215-216`, exactly two `MapPost` lines.
   - Rule 7: `HubPaths.cs:8-10`, README rows `:38-39`, `:302-309`, `:336-355`. The seat also edited `:34` (its D5: the GET row now names the match). That is a one-line extra and is correct.
   - Rule 8: `PL` is not touched.
   - Nothing beyond the rules except D5 and the Cancel seam (`PS:191`) that Rule 5 needs.
2. **THE TRAP (TESTED by reading).**
   - The only removal without `EndOf` is `PS:179`, and it is taken only when `Pick` returned Matched with a non-null code and sign-in state.
   - Every other drop (`PS:141`, `:184`, `:202`, the replace in Start `:94`, Sweep `:385`) runs before the link can be Matched, or on a Matched entry that is no longer in `_entries`. A Matched entry is never left in `_entries`, so no later path can `EndOf` it before `CompleteAsync`.
   - Double redeem is impossible. `PL:290-292` nulls the code as it hands it over, `PS:179` removes the entry under `_sync`, and `EntraSignIn.cs:152` removes the pending sign-in first.
   - The other cases end without a redeem:
     - Wrong pick: Mismatch via `PL:296`, then `EndOf`.
     - Expired: `PL:357-359` via Tick, then `EndOf`.
     - Linked/Away: Waiting, nothing changed.
     - Second pick: NoEntry, 403.
     - A binder of another entry: `Find` is per binder (`PS:321-339`), so it can only act on its own entry.
   - Race: two concurrent picks on one binder serialise on `_sync`. The first removes the entry, the second finds NoEntry and gets 403.
   - The only race left is MINOR-1.
3. **Cancel (TESTED by reading and by M10).**
   - It ends only the entry `Find(BinderOf)` returns (`PS:196-204`).
   - Not HTTPS: 403 with no body (`PS:718-722`).
   - Cross-site: the binder is Lax (`PS:513`, `:516`), so a cross-site pick is 403 and a cross-site Cancel ends nothing (INFO-1).
4. **Leaks (TESTED by grep and reading).**
   - Grep of the 835 added lines: 0 log calls (`Log`, `ILogger`, `Console.`).
   - The new types' `ToString` overrides are fixed texts (`PS:396`, `:405`), and the exception paths carry no values.
   - The numbers appear only on the match page, which is the design. M12 covers the code, binder, state, phone key, link and nonce across pages, headers and log lines, and the word pick in log lines (`MT:333-384`). It does not search for the numbers by value (seat D4, accepted).
   - The only `secret` hit is the synthetic `AdminPasswordSecret=devices/synthetic-phone/admin` test argument (`MT:401`), which is a reference name, not a secret.
5. **Cells reach their checks (TESTED by reading each mutant through the cells).**
   - **mEndOfOnMatch.** Cancel removes the pending sign-in, so `CompleteAsync` gives StateUnknown and the Refused page.
     - M01 is red (expects 303, `MT:70`).
     - M03's first pick is red (`MT:128`).
     - M08 is red (`CodePosts` is empty, `MT:258`).
     - M12 is red (`MT:351`).
     - This matches the STATUS.
   - **mLookEndsMatching.** C26 is red (expects the match, not Refused). M12 is red because its pick then finds NoEntry and gets 403. This matches.
   - **mPickTwice** (the entry is not dropped).
     - M03's second pick takes the Ended path and draws 200, not 403, so it is red.
     - M01, M08 and M09 are red on `rig.Phone.Count` 0.
     - This matches.
   - No cell passes for a wrong reason that I could find:
     - M02's two-picks row sends the RIGHT place twice, so it proves `One` gives null.
     - M10-none has a redeem control.
     - M11 reads route metadata exactly as C03 does (`PanelPhoneSignInCellTests.cs:120-131`).
   - No early return in the changed `TryLook` disarms an existing cell. Only C26 pinned Matching on the page. Grep of `Matching` in tests: the other hits are PL-level or route cells that never GET the page in Matching.
6. **Q2's residual (TESTED by reading).** It is stated honestly in three places:
   - README `:351-353`
   - the commit message ("a pick later than 10 minutes after the spend draws the end that it did not work (cell M09)")
   - STATUS FOR RECORDS
   M09 pins it: callback at 9:30, pick at 10:30, Refused, 0 POSTs (`MT:264-282`).
7. **Hosted proof (TESTED by GET).**
   - ci run 48403098211: push, attempt 1, success, `head_sha` = HEAD.
   - Job 148657886285 (linux): `total: 6175` x2, `succeeded: 6171`, `skipped: 4`, `failed: 0`, `GUARD: clean (48 files)`.
   - Job 148657886000 (windows): `total: 6175` x2, `succeeded: 6154`, `skipped: 21`, `failed: 0`, `GUARD: clean (49 files)`.
   - Job 148657885655 (rules): `RULES: clean (1209 files)`, `Ran 162 tests`.
   - Job 148657886399 (secret-scan): `no leaks found` x3.
   - `git ls-tree -r` at HEAD has 1209 entries.
   - Main is still `d2abf624`, open PRs 0, and `matching-refs/heads/b2955a` is the one ref, at HEAD.
8. **Repository text (TESTED by grep).**
   - Non-ASCII in added lines: 0. Non-ASCII in the commit message: 0.
   - B-numbers, seat ids (X/R + 3 digits), C-numbers, session ids, Tuesday/Wednesday/Kam/Kreiser in added lines: 0.
   - Secrets: none (see 4).
   - The commit message claims match the source:
     - 303 to `/panel/apps` with the session cookie and the binder cleared (`PS:822-825`).
     - Waiting goes back unchanged.
     - No binder is 403.
     - Cancel is 303 held or not.
     - The matched drop does not cancel.
     - 25 cases: 1+8+1+1+2+3+2+1+1+2+2+1.
   - The STATUS claims I could check at source hold. The claims about local runs (Server.Tests 1258, the mutant red sets) were not re-run, but they agree with my reading in 5 and with the hosted totals.

## TESTED
- The compare and the ref state by GET.
- The diff of all 6 files, read whole.
- At HEAD: `PS` (lines 30-450 and 505-860), `PL` whole, `PanelSignIn.cs:320-420`, `EntraSignIn.cs:100-220` (CompleteAsync, Cancel), `EntraTokenClient.cs` (what it throws), and `PhoneLinkRoutes.cs` (the callback lines).
- `MT` whole, and the C26/PhoneEntra diff in `PT`.
- Hosted job logs by GET.
- Grep for non-ASCII, ids, names, logging and secrets.
- The kit, its Stamp (Q1-Q3 = a, judged against the source above), `.measured`, the drafter report and the STATUS, all read whole.

## NOT TESTED
- No build, test or mutant run (by the commission). The mutant results are verified by reading only.
- No concurrency cell exists for the two-picks race or for MINOR-1. Both were judged by reading.
- The printer's handling of SameSite, of the 303 and of the POST form is UNMEASURED, as the kit says.
- The OpenAsync 503 paths after a matched pick have no cell (the seat says so).
- CodeQL.

## HOW
- `gh api -X GET` with `GH_CONFIG_DIR` set to the OXPd_2 `.gh-config` path as a value only: `actions/runs?head_sha=...`, `runs/48403098211/jobs`, `jobs/<id>/logs --allow-escape-sequences` (saved under the scratchpad), `compare/BASE...HEAD`, `commits/main`, `pulls?state=open`, `git/matching-refs/heads/b2955a`.
- Read-only git verbs in the seat's clone: `rev-parse`, `rev-list --count`, `diff`, `show`, `ls-tree`, `grep`, `log`.
- `grep`, `sed`, `wc` and `date`.
- No `cd`, fetch, checkout, build, test, push, comment or message. No file under `4_Credentials` or `3_Access_Keys` was opened.

GATE B2959-X415: GO WITH FINDINGS
