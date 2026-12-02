# GATE B2467: G1 review of OXPd seat X185 (Mailflow: send reconcile; 500/502/504 keep the draft), round 1 of 2

Reviewer: independent, read-only, Opus (claude-opus-5-5; project `CLAUDE.md:7`), tier G1. Clock: first `date` `Wed  2 Dec 2026 15:24:47 AEDT`; last read `15:28:34 AEDT` (before writing).
Scratch (outside the verify folder): `/private/tmp/claude-501/-Volumes-Datasec-DEV-TUESDAY/41c2f79c-58c0-4712-a75b-3387de5709d6/scratchpad/` (`head/` and `base/` = `gh api -X GET .../tarball/<sha>` unpacked; `logs/` = the four hosted job logs, ANSI stripped).

## What I read (re-read myself)
- `gh api -X GET git/ref/heads/main` = `bdd6983984ba7f8fc9a8e3820f5e69e3202f1d00`; `git/ref/heads/b2435f/x185-mailflow-send-reconcile` = `62d01c2d6d25a2ea3862ab1a64b349f3f4401c92`; `compare main...branch`: `ahead_by 1`, `behind_by 0`, merge base `bdd69839`, 8 files (2 added, 6 modified), all under `src/Datasec.Suite.Mailflow/` and `tests/Datasec.Suite.Mailflow.Tests/`. Commit parent `bdd69839`; author and committer `kamil.kreiser@datasec.com.au`, the same address as the four previous lane heads (`0b6d96da`, `562a78be`, `df6a6532`, `fc124b09`, read the same way): no identity override.
- Tarballs of both shas: head 982 files, base 980; `diff -rq` lists exactly the 8 paths (control: the two `Only in` lines are the 2 added files).
- The kit whole (lines 1-228, two pages), ANSWER-1, ANSWER-2, the seat's STATUS whole (204 lines), `DRAFTER_RULES.md` whole, the commission.
- The diff of all 8 files whole, `ReconcileTests.cs` whole, `GraphClient.cs` `:40-70` and `:480-640` at head (how statuses, the caller's cancellation, time-outs and transport failures surface).
- PR 126's body (form of the landing), `ci.yml` at head lines 1-16, 38-84, 100-116, 243-254, and the four job logs of run `46808605971` (ci, push, attempt 1).

## Hosted run at the head (read by me from the job logs, not from STATUS)
Run `46808605971`, event push, attempt 1, conclusion success; check-runs at the head: `linux`, `windows`, `rules`, `secret-scan`, all completed success (4 of 4; no other check run exists yet: no pull request).
- linux: `total: 4041` (2 lines), `succeeded: 4037`, `failed: 0`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (40 files)`; the Mailflow test assembly line reads `Datasec.Suite.Mailflow.Tests.dll (net10.0|x64) passed`.
- windows: `total: 4041` (2), `succeeded: 4020`, `failed: 0`, `skipped: 21`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (41 files)`; Mailflow assembly `passed`.
- rules: `Ran 121 tests`, `OK`, `UNIT-TEST FLOOR: ran 121, floor 121`, `RULES: clean (982 files)`.
- secret-scan: `no leaks found` (3), `PLANTED-CONTROL secret-scan: rc 1`, `PLANTED-CONTROL neutral-scan: ... found under a neutral name 25 of 25, rc 1`.
- Control: the first fetch without `--allow-escape-sequences` wrote 0 lines and every count above read 0 (the counts can fail); `NOT-A-LINE-OF-ANY-LOG` counts 0 in the linux log.
- CodeQL: NOT RUN at this head (no pull request yet; the org ruleset runs it on the pull request). Local CodeQL not runnable here.

## Answer to Q-F6 (asked by name): the D1/D7 behaviour change
**Keeping the draft after a 500, 502 or 504 is the right reading.** These are the three statuses whose meaning leaves a non-idempotent POST's effect open: a 502 or 504 says a gateway did not get (a good / a timely) answer from the server that may have acted, and a 500 says the server failed at an unstated point (RFC 9110 sections 15.6.1, 15.6.3, 15.6.5, as the module itself cites section 15.6; my reading of the RFC text, not re-fetched in this gate). Deleting the draft after one of them destroys the only handle on a message that may or may not have gone; keeping it as `SendOutcomeUnknown` is the conservative choice for both halves of SEC-06 (no lost message, no duplicate). The default Q-F3 boundary (exactly these three; 501, 505 and the rest stay refusals) is sound: 501 says the method is not implemented, so nothing was done.
**Is removing C10's 500 row the only landed change? No, and correctly so.** The landed test lines that move are four, in two files: `ComposeTests.cs` removes exactly `    [InlineData(500)]` (diff `-1`, no other removed line; C18 is appended after C17, before the class's closing brace); `MailHygieneTests.cs` removes `[InlineData(502)]` and `[InlineData(504)]` and replaces the one summary line of H04 (diff `+1 -3`). A scan of every file under `tests/Datasec.Suite.Mailflow.Tests` and `tests/Datasec.Suite.Panel.Mailflow.Tests` at head for `InlineData\((500|502|504)\)|InternalServerError|BadGateway|GatewayTimeout` (`-i`) prints only C18's three rows and the two status steps of `ReconcileTests.cs`'s mailbox (control: `InlineData(429)` counts 1 in `ComposeTests.cs`): no landed cell pinning the old rule is left.

## Findings

### F1 [Major, NOT a landing blocker] The duplicate-send window is real against Graph and is guarded only by a README sentence
- FOUND: the reconcile sends a second POST whenever the read says `isDraft` true (`MailComposer.cs:149-154`). The fake flips `isDraft` to false the instant a send "acts" (`ReconcileTests.cs:113`: `Sent == 0 ? "true" : "false"`), so the fakes cannot show the case the feedback's line 271 is about: a send Graph accepted (or acted on before answering 5xx) whose message still reads as a draft when the reconcile reads it. The stamp's added Limits sentence names it (`README.md:138-140`: "...a reconcile in that window sends a second message. How long that window lasts is UNMEASURED, so no caller should reconcile at once after an unknown send"), but nothing in the API enforces any wait, and the API surface (`MailComposeException.Draft`, public `ReconcileSendAsync`) invites an immediate reconcile.
- So OXPD2-76's Done when ("tests against fakes show ... one message after each ambiguous failure and retry") IS met; the feedback's line 271 ("Verify that a send retry cannot inadvertently transmit a second message") is NOT verified, and cannot be by this lane.
- Why not a blocker: no caller exists. `Datasec.Suite.Mailflow` is named only by `Datasec.Suite.slnx`, its own csproj and its own test csproj (`grep -rln -E 'Datasec\.Suite\.Mailflow'` over every csproj and slnx at head: 3 files; control: `Datasec.Suite.Graph` is named by 11 csproj). The Server and the Panel do not reference it, so nothing ships that calls the reconcile.
- Condition carried forward: records must not close SEC-06 / line 271 on this pull request (only OXPD2-76's fake-level Done when for the send part), and before any caller wires `ReconcileSendAsync` the window must be measured against a tenant or the API must enforce a minimum age (or a second read) before the second send.
- TESTED: source and cell reading at `62d01c2d`; NOT tested against Graph (no tenant call is in scope), NOT run locally.
- HOW: `ReconcileTests.cs:113` read; `/usr/bin/grep -n -F 'no caller should reconcile' README.md` -> `:139` (control: the same file's `GET me/messages/{id}?$select=isDraft` row is found at `:32`); the csproj/slnx census above with its control.

### F2 [Minor] A caller's cancellation during the reconcile's own send leaves an unknown outcome with no reconcile left
- FOUND: `ReconcileSendAsync` takes the mark first (`TryTakeReconcile`, `MailComposer.cs:117`) and re-arms it on every unknown end of the READ, the read's cancellation included (`:134`, `:139`, `:145`). In (d) the send goes through `SendSettledAsync` (`:273-302`), which has no `OperationCanceledException` catch: the file has ONE such catch, at `:137` (`grep -c -i` 1; awk over `:272-302` prints none, control: over `:113-160` prints `:137`). So a cancellation while the second POST is in flight leaves with the reference un-marked: the outcome is unknown, the draft is kept, and the reference answers `DraftSpent` to any further reconcile. The same holds for `SendAsync`'s own send (that OCE carries no reference at all; unchanged from BASE, D5 "a cancellation leaves unchanged").
- Safe direction: it can never cause a second message. Cost: a draft that may be unsent is stranded with no API path, and the asymmetry with the read's cancellation (R08) is not stated in the README's Limits.
- It follows the kit's D5/D6(d) wording ("settled as the send of `SendAsync`"), so it is not a seat error. Fix in a later Mailflow lane: either re-arm on a cancellation in `SendSettledAsync` and say so, or name it in Limits.
- TESTED: source only, DERIVED; no cell and no probe run (no build in this gate). HOW: the grep/awk lines above.

### F3 [Minor] `SendRefusedDraftDeleted`'s public summary reads wider than the rule (the seat's DEVIATIONS (2); ANSWER-1 point 4 asks the gate)
- FOUND: `MailComposeException.cs:15`: "The send ended on a refusal (a final status that is not a success and is not retried, or no token); the draft was deleted." After D1 a 500, 502 or 504 is a final status that is not a success and is not retried, yet is NOT a refusal. The parenthesis is now false for those three. `IsRefusal`'s own summary (`MailComposer.cs`, "...is not retried and is not a 500, 502 or 504, or no token") and the README rule (`README.md:81-83`) are correct, so the code, the README and the two other summaries agree; only this public XML doc line is stale. It also does not say a reconcile's second send can end this way (the reconcile's `<exception>` doc does say "a refusal kind: the second send was refused").
- Judgement: the seat was right not to edit it (D3 names only the `DraftSpent` and `SendOutcomeUnknown` summaries) and right to flag it. Doc-only, no behaviour; not worth a round. Owe a one-line fix to the next Mailflow lane or a records item: "(a final status that is not a success, is not retried and is not a 500, 502 or 504, or no token)".
- TESTED: read at head. HOW: `grep -n -F 'SendRefusedDraftDeleted' -B1 MailComposeException.cs` -> `:15`/`:16`.

### F4 [Minor] The reconcile's second send is celled only on success
- FOUND: R02, R04 and R08 end the second send `accepted`. No cell drives the second send to a refusal (delete; `SendRefusedDraftDeleted`), to an unknown end (the reference re-armed and returned in `Draft`, D6(d) "an unknown one marks the reference again"), or to a cancellation (F2). The re-arm on that path is covered only structurally: it is the same `SendSettledAsync` branch whose `MarkUnknown()` every R cell needs after `SendAsync` (so a mutant that removed `created.MarkUnknown()` would turn R01 to R08 red), but the brief's own question "does a reconcile that fails leave the reference usable" is answered for the READ's failures only (R04, R08). Also uncelled, as the seat says: a throttled read (429/503 on the GET, which the layer may send again).
- TESTED: `ReconcileTests.cs` read whole; the SEND scripts of every cell listed. NOT run. HOW: the scripts at `:145`, `:162`, `:177`, `:201`, `:220`, `:261`, `:285` (each read).

### F5 [Info] The mutants are real
- The 8 rows hit the eight decisions they name; the seat's own run reads `MUTANTS: 8 of 8 MATCH, 8 of 8 undone equal` (RELAYED from STATUS; not re-run: the commission's builds go through `heavy.py` and I ran none). Each mutant's expected red is the property it guards (P1 `mDraftReadAsUnsent`/`mGoneResends`/`mUnknownReadSends`; P2 `mRefuse5xx`/`mNoDraftOnUnknown`; P3 `mNoRearmOnUnknown`/`mNoRearmOnCancel`; P4 `mReconcileAnyRef`). C18's red proof is the seat's Step-3 run at BASE (`Total: 142, Failed: 3`, each `Expected: SendOutcomeUnknown` / `Actual: SendRefusedDraftDeleted`; RELAYED).

### F6 [Info] ANSWER-1 judged: right
- Removing H04's 502 and 504 rows (rather than flipping them) is right: C18 pins all three statuses as `SendOutcomeUnknown` with no DELETE, so flipped rows would duplicate it. The new H04 summary is accurate and points at C18. The method name keeps `_as_built` (harmless). Verified by diff (`+1 -3`, exactly the two rows and the summary line).

### F7 [Info] ANSWER-2 judged: right
- Lab `PrintTests.R07` cannot be reached by this change: no csproj or slnx but the three named in F1 names `Datasec.Suite.Mailflow` (so the Lab test project compiles no changed line), and the hosted run at the head is green on both legs with the full totals (`total: 4041`, `failed: 0`), so R07 passed hosted on linux and windows. Keeping it OUTSIDE the 204 class rather than widening the class is the right record discipline. A local red at load1 35.67 that passes filtered and hosted is the load-flake shape; its record is Tuesday's.

### F8 [Info] What the cells fake about Graph, and what is UNMEASURED
Faked (each the cell's ASSUMPTION; none measured against Microsoft Graph):
1. A send can be acted on and still answer 503, 502 or fail below HTTP (`actedthen503`, `actedthen502`, `actedthentransport`).
2. `GET me/messages/{id}?$select=isDraft` on the draft's id answers 200 with `{"id":...,"isDraft":<bool>}`, the SAME id after a send, and `isDraft` flips to false at the instant the send acts (no window).
3. A gone message answers 404 on that read; a successful send answers 202 with an empty body; a DELETE answers 204.
4. A read can answer 500, fail below HTTP, return `{}` or a non-boolean `isDraft`.
UNMEASURED against real Graph: all of the above; in particular (a) whether a sent message is still readable under the draft's id (Exchange moves it to Sent Items, and whether the id changes without the immutable-id preference is my general knowledge of the service, not measured here: if it does, the common "already sent" answer is a 404, read as `DraftGone`, which still sends nothing); (b) the window in F1; (c) whether Graph acts on a send it answered 500, 502 or 504; (d) what Graph answers to a second `send` on a message already submitted. The README's Limits name (a), (b) and (c); (d) is not named (it matters only inside F1's window).

### F9 [Info] What the change protects, checked
- A send whose outcome is unknown does not delete the draft: `SendSettledAsync` deletes only under `when (IsRefusal(failure))` (`:279`), and `IsRefusal` excludes 500/502/504 and every non-`HttpStatus`, non-`Unauthorized` kind; a cancellation is not caught there (kept). Cells C11, C17, C18, R07 (RELAYED green; hosted assembly `passed`).
- A reconcile never sends without a read that found a draft: the only send in the method is `:154`, reached only when `stillDraft` is true (`null` throws at `:145`, `false` returns at `:149`, 404 returns at `:128`, other failures and cancellation leave at `:132-141`). Checked by reading every path; no second send on any read outcome. One reconcile per unknown: `Interlocked.Exchange` at `MailDraft.cs:191`, taken before any request.
- No id reaches a text: the exception message is built from the kind only; `Draft.ToString()` unchanged; R04 asserts both. The id appears only inside `"me/messages/" + x.Id` address expressions in added lines.
- Hygiene over all added lines (517 lines: the six modified files' `+` lines and the two new files whole): bytes outside printable ASCII and line feed 0 (control: a planted U+202E line counts 3); B-number/seat-id pattern after splitting on `_` 0 (control `_B2435_ _X185_` 2); 64-hex literals 0 (control 1); host-shaped names: only `System.Net` (2), a namespace.

### F10 [Info] Seat deviation (1) and the Panel table
- The moved refusal DELETE is written inline (`_graph.SendAsync(new GraphRequest(HttpMethod.Delete, "me/messages/" + created.Id), ...)`) instead of `DeleteAsync(created.Id, ...)`: the same one request; `DeleteAsync` stays used by `DiscardDraftAsync` (`:77`). Fine.
- The Panel's outcome table (`src/Datasec.Suite.Panel/Apps/Mailflow/README.md:26`) maps `SendRefusedDraftDeleted`/`Kept` to "not sent" and `SendOutcomeUnknown` to "may have been sent": still true after D1 (500/502/504 move to the "may have been sent" row); it does not name the three reconcile outcomes (OUTSIDE THE FRAME (iv), OL3's folder).

## NOT RUN
No local build, test or mutant run (no `heavy.py` job taken); no probe cell for F2 or F4; no Graph, tenant, device or Azure call; CodeQL (the pull request's check is the proof, after it opens).

## Landing
`landing.txt` beside this file. The pull request number is not yet assigned (at 15:28 AEDT the newest pull request was 127, lane X183's, open on `b2432a/x183-oxpd1-edition-release-check`); if `main` moves before landing (for example by 127), the pull request's own `pull_request` run on the merge ref is the check, and the squash stays pinned to `62d01c2d`.

GATE B2467: GO WITH FINDINGS @ 62d01c2
