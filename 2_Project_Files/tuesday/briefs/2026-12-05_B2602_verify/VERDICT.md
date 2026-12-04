# VERDICT B2602: G1 gate of X251 (OXPd Mailflow library: owed 276, owed 263 point 2; kit B2600C), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 01:57:09 AEDT, last GET 02:02:43 AEDT, written 02:03 AEDT 2026-12-05.
Head `2ff793c2294ebc7e64a0973ea5a15d056d0f04f1` on `b2600c/x251-mailflow-reconcile-cancel-and-cells` (pull request 176, open,
`mergeable` true, `mergeable_state` `blocked` at 01:58:56 while its checks ran, `clean` at 02:02:43); one parent
`eb63df22d95734980b6fedaf5774f190c98e54c2`. Main is now `16d8f4b2` (PR 175): `compare eb63df22...main` lists
`src/Datasec.Suite.Panel/{PanelAssets.cs,README.md}` and `tests/Datasec.Suite.Panel.Tests/{PageRuleTests,ShellFrameTests,StateLinkTests}.cs`:
0 paths in common with the four. GH_CONFIG_DIR confirmed by `ls -d` only (no file in it read). Tarballs of head and `eb63df22`
unpacked under `fleet/state/s391/d2602/{head,main}` (no certificate/key/pem path); `diff -rq` lists exactly the four paths;
`diff -ru` (`d2602/head.diff`, 252 lines) is the diff read. Head sha256 of the four = the kit's AFTER column, main's = BASE column
(4 of 4 each, `shasum -a 256`). Each changed file read whole at head.

## Answers

1. **Can the change send the same message twice? No new path to a duplicate; the one remaining window is owed 275's, stated in the README.**
   - **Every send at head** (`MailComposer.cs`): `SendDraftAsync` `:65` (spends first, unchanged); `SendSettledAsync`'s POST `:281`,
     reached from `SendAsync` `:97` (after `Spend` `:96`) and from `ReconcileSendAsync` `:157` only. `:157` is reached only after
     `TryTakeReconcile` `:120` (Interlocked exchange to 0, `MailDraft.cs:191`) AND a read whose body has `isDraft` true
     (`:146` null re-arms and throws, `:152` false returns `SentBefore`). So a re-armed reference sends only after a read that
     finds `isDraft` true (DERIVED from source; MEASURED by R11/R10/R12's final `(Sent, SendPosts, Reads)`: every second POST is
     preceded by a second read). While a send is in flight the mark is 0, so a concurrent reconcile is `DraftSpent` (DERIVED).
   - **What the new catch (`:306`-`:312`) can catch:** only an `OperationCanceledException` escaping the POST's `try` (`:279`-`:282`).
     - The DELETE inside the refusal catch (`:288`): an exception thrown inside a catch block is not handled by a sibling catch
       of the same `try` (C# spec, try statement; GENERAL KNOWLEDGE, no dotnet here). Its inner `catch (GraphCallException)`
       does not take a cancellation, so a cancelled DELETE leaves unmarked; the reference is spent and the send was refused.
       DERIVED; no cell (OUTSIDE THE FRAME iii); the summary `:275` says so.
     - A time-out that is not the caller's: the layer turns it into `GraphFailure.Timeout` (`GraphClient.cs:613`-`:616`,
       `:638`-`:641`), so it reaches the existing `catch (GraphCallException)` `:298`, not the new one. A token source's own
       cancellation becomes `Unauthorized` (`:543`-`:550`, `:563`-`:570`). The layer lets an OCE out only when the caller's
       token is cancelled (`:464`, `:504`, `:543`, `:563`, `:601`, `:609`, `:634`); the POST never reaches `_delay` (`:524`) because
       a 429/503 on a POST is `NotResent` (`:511`-`:513`). DERIVED.
     - A `MailComposeException` thrown in the refusal catch derives from `Exception` (`MailComposeException.cs:32`), not OCE.
   - **Cancellation after the server accepted:** row `actedthencancel` of R11 (mailbox counts the message, then the caller's
     source is cancelled and OCE thrown, `ReconcileTests.cs:122`-`:124`): the next reconcile reads `isDraft` false and ends
     `SentBefore`, final `(1, 2, 2, 0)`: one message. MEASURED against the fake only; that Graph shows `isDraft` false at once
     is the fake's ASSUMPTION (`ReconcileTests.cs:135`), UNMEASURED against Graph.
   - **The window (owed 275):** a send Graph accepted that still reads `isDraft` true makes any reconcile, a re-armed one
     included, send a second message. The README states it (`README.md:145`-`:147`, "no caller should reconcile at once after
     an unknown send"). No caller exists (kit FACT 3). The cancel sentences (`README.md:102`-`:103`, `MailComposer.cs:107`-`:108`)
     do not point at that bullet (I2).
2. **C12 holds; every new row ends with at most one message.** `ComposeTests.cs` is untouched; C12 (`:292`-`:312`: 2 requests, no
   DELETE) is green in every lane run (`s5-mailflow`, `s5-post-mailflow`: `Total: 161, Failed: 0`) and hosted. `SendAsync`'s
   cancelled send now marks the local `created`, which no exception carries (OCE is rethrown bare, `:311`), so no reference is
   handed back (DERIVED; C12 cannot assert it). Rows: R10 x3 and R11 x2 end `Sent` 1 (`:209`, `:226`); R12 x2 end `Sent` 1
   (`:392`); R09 ends `Sent` 0 by design (a refusal; `:186`) and a second reconcile makes no request (`:190`).
3. **R12's four-429 row is bounded by the layer's count.** `Retry-After: 0` (`ReconcileTests.cs:94`) is read as a 0 s wait
   (`RetryAfterGrammar.cs:49`-`:62`); `TryPlanWait` (`GraphClient.cs:441`-`:445`) never refuses a 0 wait against `MaxTotalWait` 60 s;
   so only `throttleRetries >= MaxThrottleRetries` (3, `GraphOptions.cs:42`; rig uses defaults, `ComposeFakes.cs:88`) ends it as
   `Throttled` (`GraphClient.cs:516`-`:518`). MEASURED: `(SendPosts, Reads) = (1, 4)` and inner kind `Throttled` (`:387`-`:388`);
   `mt-mReadNotResent.log` shows the read's re-send rule is what lets it go again. No sleep or wait in any added line (scan below);
   Mailflow executable `Time: 0.078s`.
4. **The summaries and README say what the code does.** D1 (`MailComposeException.cs:15`) = `IsRefusal` (`MailComposer.cs:171`-`:174`):
   `Unauthorized` (no token from the source, `GraphClient.cs:549`/`:552`; a 401 that stood, `:498`; a failed refresh, `:569`/`:572`)
   or `HttpStatus` not 500/502/504. README send bullet `:82`-`:94` now names "no token: none could be had, or a 401 stood"
   (owed 263 point 2), so `:93`-`:94` "(the \"no token\" above)" now points at words that exist. D4R0 (`:8`-`:9`) removes the opening's
   contradiction. Other README sentences: `:80`-`:81` ("each reference asks for ONE send or ONE delete at most") reads against
   the reconcile bullet (m1, pre-existing, not introduced). "is not retried" can be read to include a POST's un-resent 429/503 (I3).
5. **The five mutants are real.**
   - `mutants_x251.json` (copied by `cat` into `d2602/tools/`) sha256 `a24bb8f2...ee1a1` = THE TOOLS. Re-made in Python from my head
     copy (`tools/remake.py`): each OLD once at head (`mCancelNotRearmed` 0 at BASE, the other four 1); before `3616ae0d...`; afters
     `196e9d25...`, `edcd560f...`, `9804f1de...`, `7bd675c9...`, `ffe18f28...` = the five `applied ... ->` lines of `s5-mutants.out`.
     Every `keep/pre-*` and `keep-compile/pre-*` copy hashes `3616ae0d...` (the head's bytes).
   - Built and run with the mutant: each `mb-` log `Build succeeded`, `0 Warning(s)`, `0 Error(s)` (1.1 s incremental, the Mailflow
     dll line present). Each `mt-` log's reds are exactly the expected cell's and nothing else: mCancelNotRearmed R11 x2 (`DraftSpent`
     at `MailComposer.cs(122,0)`, head's line); mRefusedSecondSendRearmed R09 (`SendOutcomeUnknown` vs `DraftSpent`, `:332`);
     mUnknownSecondSendAsGone R10 x3 (`:346`); mThrottledReadAsGone R12(4) (`:383`); mReadNotResent R12(1) (`NotResent, status 429,
     attempts 1`) and R12(4) (`NotResent` vs `Throttled`). `Total: 161` each; `MUTANTS: 5 of 5 MATCH, 5 of 5 undone equal`, rc 0.
   - RP-A: `s4-rpa-mailflow.log` R11 x2 only, `Total: 161, Failed: 2`, stack `MailComposer.cs(119,0)`: line 119 is BASE's
     `DraftSpent` throw (head's is 122, three summary lines later), so the tested dll held BASE's code. `redproof/keep/MailComposer.cs`
     = `3616ae0d...`.
   - Clocks in order (`gate.log`): `s4-cc-*` 01:38:41..01:39:11 < `s4-rpa-*` 01:39:22..01:39:35 < `s5-*` 01:40:10..01:40:24 <
     `mb-`/`mt-` pairs 01:41:28..01:41:36 < `s5-post-*` 01:41:42..01:42:04 < `s6-*` 01:42:11..01:45:54; every lock after 0 waits.
   - **The speed:** Step 0 01:28:31, READY 01:55:45. Heavy work 01:30:19..01:45:54, of which ~4 min were load waits (s1-restore,
     s1-build, s6-pub-linux*). Builds after the first are incremental (1-3 s), the Mailflow executable runs 0.08 s, the whole solution
     57 s twice (`duration: 56s 717ms`, `56s 136ms`), the hosted wait 01:46-01:54. The logs account for it.
6. **The commit is as required; no token handling.** GET `commits/2ff793c2`: one parent `eb63df22`; 4 files all `modified`
   (+1 -1, +14 -3, +13 -6, +101 -0); `git diff --name-status --no-renames` in the lane clone: four `M`. Author and committer
   `kamil.kreiser@datasec.com.au` = `config --get user.email` of `<repo>` and of the lane clone. Message 348 bytes, 0 above 0x7F;
   subject starts `OXPd Mailflow library:`, body the one Co-Authored-By line. `tools/scan.py` over message and the 129 added lines
   (each pattern with a firing control): B-number/seat id 0; `seat|brief|card|ruling|tuesday|wednesday|kam|kreiser|owed|commission|gate|stamp|jira` 0;
   `Thread.Sleep|Task.Delay|Console.Write|new HttpClient|"""` 0; bytes above 0x7F 0. `token|...|bearer|authoriz`: 21 hits, every one
   a `CancellationToken`/`caller.Token`/`guard.Token`, the existing synthetic `box.Rig.Tokens` passed into a call, or summary text
   "no token". No added line reads, stores, logs or relays a token; the one product code change is a catch that calls
   `MarkUnknown()` and rethrows. Consistent with Kam's word of 2026-12-04 14:35. Seat gitleaks `no leaks found`; hosted
   secret-scan success on the push and PR runs.
7. **PR 176 checks:** see CHECKS.

**PR 176 title and body against the diff:** title (cancelled reconcile send can be reconciled again; summary and README name the
rule; four new reconcile cells): true. Body: re-arm "instead of being stranded", "a read first" (true, answer 1); 401 that stood
counts as no token (true, D1/D4R1); four drives (R09-R12, true); "4 modified, +129 -10" (= `pulls/176` 129/10/4); five mutants
5 of 5 MATCH and undone (= `s5-mutants.out`); "Hosted run at the head: linux, windows, rules and secret-scan completed success"
(= push run 47357501850). No claim the diff does not do.

## CHECKS

`commits/2ff793c2.../check-runs` read by GET at 02:02:43 AEDT: 12 rows, **all `completed success`**. Push run `47357501850`
(suite 128067014137): linux, windows, rules, secret-scan. Pull request run `47359313530` (event `pull_request`, attempt 1, suite
128072010763, on merge ref over main `16d8f4b2`): linux, windows, rules, secret-scan. PR dynamic CodeQL `47359308984` (suite
128071995835): Analyze (actions), (python), (csharp). `CodeQL` (github-advanced-security, suite 128072267867): success, "No new
alerts in code changed by this pull request" (at 01:59:05 it read `completed neutral`, "1 configuration not found", while Analyze
(csharp) was in progress). `xcode-cloud` suite 128067006673 `queued` with no check-run (not a job of ci.yml). `pulls/176` at
02:02:43: `mergeable` true, `mergeable_state` `clean`.
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 02:02:43 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `src/Datasec.Suite.Mailflow/README.md:80`-`:81`; `MailComposer.cs:23`-`:24` | "each reference asks for ONE send or ONE delete at most: a second ask is `DraftSpent`" while the reconcile bullet (`:95`-`:107`) and the new `:102`-`:103`/`:143` say the same reference sends again after an unknown or cancelled send. Pre-existing since PR 128 (BASE has the same sentences), not introduced; gate B2598's M1 class. No behaviour effect. | Wording pass in a later Mailflow or records lane ("ONE send or ONE delete, and one reconcile for each unknown send"). |
| I1 | Info | `MailComposer.cs:107`, `:274`, `:308`; `README.md:102` | Text says "while the send is in flight"; the catch also re-arms on a caller cancellation before any request leaves (`GraphClient.cs:464` pre-check, `:543` token fetch, `:601`). Harmless: nothing was sent and the next reconcile reads first. No cell for it (DERIVED). | No action. |
| I2 | Info | `README.md:102`-`:103`; `MailComposer.cs:107`-`:108` | The cancel sentences do not point at the Limits window (`README.md:145`-`:147`); that bullet is general and covers every reconcile. | No action; owed 275 stays open. |
| I3 | Info | `MailComposeException.cs:15`; `README.md:82`-`:83` | "is not retried" can be read to take in a POST's 429/503 that the layer did not send again (code: `NotResent`, unknown). The sibling summary `:21` and README `:87`, `:93` name 429/503 as unknown, and the words are `IsRefusal`'s own (`MailComposer.cs:162`). | No action. |
| I4 | Info | `ReconcileTests.cs:135`, `:122`-`:124` | The `actedthencancel` row MEASURES the composer's logic only under the fake's assumption that a sent message reads `isDraft` false at once; Graph's answer is UNMEASURED (owed 275). | Recorded. |
| I5 | Info | OUTSIDE THE FRAME (iii) | A cancellation during the DELETE after a refusal marks nothing: DERIVED from C# catch semantics (GENERAL KNOWLEDGE), no cell, no mutant. | Recorded. |
| I6 | Info | R09 (`ReconcileTests.cs:186`) | The ask "every new row ends with exactly one message": R09 ends with 0 (a refused second send), the correct end; the rest end with 1. | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 6.

## FOUND / TESTED / HOW

- **FOUND:** one four-path `M`-only commit on `eb63df22`, each file byte-equal to the kit's AFTER column, no path in common with
  PR 175; the new catch sits on the POST's `try` only and the layer lets a cancellation out only for the caller's token, so it
  re-arms only after a caller cancellation of the settled send (never after the DELETE, a foreign time-out or a refusal); a
  re-armed reference sends only after a read finding `isDraft` true; the only duplicate window is owed 275's, stated in the Limits;
  C12 unchanged and green; R12's bound is the layer's count; the five mutants and RP-A are real (re-made hashes equal, stack lines
  prove the mutated/BASE dlls ran); no token handling; PR title/body true; 12 of 12 checks success, CodeQL no new alerts.
- **TESTED (read-only):** the commission; kit B2600C whole (two pages) with its Stamp; STATUS whole; the B2599 VERDICT for form;
  the head diff and the four files whole at head; `GraphClient.cs:40`-`:140`, `:441`-`:660`; `RetryAfterGrammar.cs:35`-`:65`;
  `GraphOptions.cs:36`-`:50`; `TimeProviderDelay.cs`; `MailDraft.cs:160`-`:192`; `ComposeFakes.cs:80`-`:101`; `ComposeTests.cs:280`-`:325`;
  lane `gate.log`, `s3-apply.log`, the five `mb-`/`mt-` logs, `s4-cc-*` tail, `s4-rpa-*`, `s1`/`s5`/`s5-post` Mailflow totals,
  `s5`/`s6-solution` totals, `s5-mutants.out`, `s7-gitleaks`, `s7-words`, `s6-rules`, `s6-unittest`, `s8-hosted3.out` tail, CELL-WATCH
  and Mailflow lines of the four hosted job logs; keep/keep-compile/redproof hashes; GETs `commits/2ff793c2`, `pulls/176`,
  `commits/main`, `compare`, check-runs, check-suites, actions runs by head_sha.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet, per the commission), so the C# catch-scope claim is GENERAL
  KNOWLEDGE backed by source reading; the PR run's job logs (conclusions only); the publishes and guards beyond STATUS and the
  hosted push run; CodeQL beyond its check-runs.
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR (tarballs into `fleet/state/s391/d2602/`); `diff -rq`/`diff -ru`, `awk`, `cat -n`,
  `/usr/bin/grep -i` with positive controls, `shasum -a 256`; `python3 -I -B` only over my copies in `d2602/tools/` (mutant re-make,
  message and added-line scans); `git -C ... --no-optional-locks` `config --get`/`log`/`diff`/`status` in `<repo>` and the lane clone.
  Nothing written in any project; no credential file opened.

GATE B2602-X251: GO WITH FINDINGS
