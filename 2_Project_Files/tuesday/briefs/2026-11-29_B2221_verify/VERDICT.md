GATE B2221: GO WITH FINDINGS @ 8265802 on main 43edfe2

Gate G1, ROUND 2 OF 2 of lane L1 slice 1 (the OXPd 1.x authentication agent: the fix pass), one Opus reader
(claude-opus-5-5), in-session, read-only, for Tuesday s339. Kit B2212 (seat X106; S4: Q1 "a" IN WORDS, Q2 to Q8 the
defaults; every choice the coordinator's). Head `826580224c7e8ac8048df7f555a7695c557cf2ea` on
`b2212/x106-l1-agent-auth-r2`, ONE commit, one parent `e078e6f6` (PR 69), head tree `4a828e96`; `diff --name-status
e078e6f6 82658022`: exactly 2 rows, both `M` (agent +4 -3, tests +34 -4); author and committer the repository's own
identity (masked `k***@datasec.com.au`); the commit message equals the kit's `commit-message.txt` byte for byte (341).
Origin re-measured by gh api GET at 10:32:08 and 10:58:17 AEDT: main `43edfe24` (PR 70, Mailflow) both times, open
pull requests 0, `matching-refs/heads/b2212` one row = the head, compare ahead 1 BEHIND 1, open code-scanning alerts 0.
**The landing is on the MOVED main:** `merge-tree --write-tree 43edfe24 82658022` = `12470df6` = the overlay of the two
head blobs on 43edfe24 (814 files); file overlap with PR 70: none (its 10 paths are all Mailflow). Main's push run
`HOSTED 43edfe24...: PASS` (last line of `fleet/state/s339/main43ed/hosted.out`, read: 2794 / 814 / 28 / 29).
Measured 10:32 to 10:59 AEDT in scratch `fleet/state/s339/g2221/` (`clone`: clone.py draft mode, push URL
`invalid://no-push`, no identity, detached at 43edfe24 with the two head files; `headwt`: a worktree at the head for
the checks). The ten tool hashes equal THE TOOLS (heavy.py 89223aca = S8). Every heavy job through my copy of
`heavy.py` (heavy-slots 2); no `owner.txt` of anyone else touched; no slot held and no process naming my clone at the
end. Nothing to any printer, device, tenant, Azure, Microsoft host or HP; no socket in the probe; no Jira; no write to
the project checkout, the seat's lane or GitHub; no mail.

## Grades (round 2 of 2): Blocker 0, Major 0, Minor 0, Info 6. Nothing blocks landing.

**F1 INFO (D1's stated cost, MEASURED): a handler's OWN cancellation that coincides with an aborted request passes to
the caller with its message.** Probe b5 (the handler cancels the request, then throws `TaskCanceledException(detail)`)
and b4 / c2b (an `OperationCanceledException(detail, another token)` after the request is cancelled): `THREW`, message
holds the detail True, its token is NOT the request's. The filter tests the request's token, not the exception's.
Alternative for a later pass, if wanted: `ex is not OperationCanceledException oce || oce.CancellationToken !=
cancellationToken` (gate mutant `gTokenIdentity`: equivalent on every cell, Total 51 Failed 0); it would also catch a
handler's linked-token cancellation on an aborted request (a fault nobody receives). Either way the host must never
log the message of a cancellation it receives (owed to L3b, already in the kit's FOR RECORDS).

**F2 INFO (Tuesday's (a), R7, MEASURED): an exception of the request's BODY STREAM passes to the caller whatever its
type, a cancellation among them, also while the request's token is NOT cancelled.** At the head `ReadAsync` is
`Oxpd1AuthenticationAgent.cs:292`, before the `try` at `:364` whose filter is `:386` (BASE `:291`, `:363`, `:385`).
Probe r7a `IOException(detail)`, r7b `OperationCanceledException(detail)`, r7c `TaskCanceledException(detail)`, token
not cancelled: each `THREW`, message holds the detail True, handler 0. No new code path changed which exceptions reach
the caller: the diff touches only the summary (`:275` to `:277`) and the filter (`:386`). The summary's last clause
("only a cancellation while this request's token is cancelled passes to the caller") is about the handler; read alone
it over-claims for the body stream. **A named limit for lane L3b:** the route that hands `AnswerAsync` the body stream
catches every exception of the stream, answers the exchange itself and never logs the message. (Words fix: a later
pass of this file.)

**F3 INFO (R5 / R6, MEASURED; unpinned): a non-cancellation thrown while the request is aborted is a Receiver fault, and
an `AggregateException` wrapping a cancellation is a Receiver fault even on an aborted request.** Probe b7 (abort, then
`InvalidOperationException(detail)`): 500 Receiver, no detail; c3b (abort, then `AggregateException(OCE(request
token))`): 500 Receiver. No cell pins R5: gate mutant `gTypeLost2` (`when (ex is not null &&
!cancellationToken.IsCancellationRequested)`, passing EVERY exception of an aborted request) SURVIVES, Total 51
Failed 0. Fails closed (a fault on an exchange the host aborted); the kit names both as limits.

**F4 INFO (cells, MEASURED): three neighbours of F4's shapes are refused by the code but pinned by no cell.** Gate
mutants: `gLeafContextOnly` (the leaf rule kept for the context id only) SURVIVES, while probes f2 / f3 / f5 show a child
element inside the server context id, the language code and the sign-out context id each refused 400 today;
`gMuTrimLost` (no `Trim()` on `mustUnderstand`) SURVIVES, while probe e1 (`" 1 "`, an xs:boolean after white-space
collapse) is refused 500 MustUnderstand today. `gTokenIdentity` survives as an equivalent on the cells (F1). Not
defects; no fix pass by default (round 2 of 2).

**F5 INFO (Tuesday's (c) first shape, MEASURED): a request cancelled AFTER the handler has returned, before the reply is
written, is still answered.** Probe c1 (Pre answers Continued, then the token is cancelled): 200 Continued; c1b
(sign-out): 200; c1c (the host aborts at 5 ms, the handler ignores its token and answers at 20 ms): 200 Continued. The
endpoint reads the token only in `ReadAsync`, in the handler's own calls and in the filter; whether a reply to an
aborted exchange is sent is the host's. No cell; a named limit (pr-body limit 4).

**F6 INFO (Tuesday's (b), owed, not new): gate B2207 F2 is still open.** At the head `MaxCharactersFromEntities = 0` is
`Oxpd1AuthenticationAgent.cs:407` (`:406` at BASE: the summary gained one line), byte-identical, untouched by this
round (no diff hunk near it; `checks_l1b` check 10 "outside the three named 0"); its twin `Oxpd1Soap.cs:104` is still
`0` on main 43edfe24. `DtdProcessing.Prohibit` is the guard (`mDtdAllowed` red on G05 `dtd`). The coordinator's Q3
(S4) keeps it out of this pass and accepts that the two reader copies may differ after X105 lands.

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- **`<BASE>..<head>` read whole:** both files read whole at the head (`cat -n`, the agent file's 554 lines and the
  tests' 535). Exactly THE CODE's two places (`:275`-`:277`, `:386`) and THE NEW CELLS (7 InlineData rows, the G07 flip
  and rename, `SendOn` `:440`, `Abort` `:512`, the recorder's `Abort?.Cancel()` `:519`); both files hash to
  `edits_l1b.py`'s AFTER values (657be3ff / 18f988fa). `checks_l1b.py` over the head vs e078e6f6: `CHECKS: 10 of 10
  PASS`, every control FIRED (check 10: code lines added 4, outside the three named 0; kept blocks differing 0).
- **The pin run and each mutant's reds (the gate's own runs, on the squash tree 12470df6):** locked restore rc 0; build
  `0 Warning(s)` `0 Error(s)`; agent executable `Total: 51, Errors: 0, Failed: 0`; whole solution `total: 2801`,
  `failed: 0`, `succeeded: 2797`, `skipped: 4` (78 s, no bound). Kit mutants (frozen rows, sha256 baf0dcaf = STATUS):
  `MUTANTS: 16 of 16 MATCH, 16 of 16 undone equal`; the red ROWS per mutant are identical to the seat's STATUS line,
  including `mReceiverLeaks` also turning `handler-canceled` red (inside G07) and `mLanguageUnchecked` turning G09.
- **Can any cancellation the handler throws still escape while the request's token is not cancelled?** No. READ: an
  exception leaves the `try` only when `ex is OperationCanceledException && cancellationToken.IsCancellationRequested`.
  RUN (probe a1 to a10 and c2a, c3c): no token, another cancelled token, the request's own token while not cancelled, a
  subclass, a returned `Task.FromCanceled`, a returned faulted task, its own 20 ms time-out, `Task.WhenAll` of a
  canceled task, on Pre, Post and SignOut: each `500 Receiver 'the agent could not answer'`, body and `ToString` free of
  the detail and ids. Cells: `handler-canceled`, `handler-timeout` (red under `mCancelPasses`). The only escapes with the
  token not cancelled are the body stream's (F2), which is not the handler.
- **Does an aborted request's cancellation still pass?** Yes. Probe b1 (Pre), b6 (SignOut), b2 (the handler awaits the
  request token, the host aborts at 30 ms), b3 (cancelled before the call: thrown by `ReadAsync`, handler 0): each
  `THREW`, its token the request's. Cell `request-aborted` (red under `mAbortCaught`).
- **Do the flipped `handler-canceled` row and the seven new rows each pin what they claim?** Yes, each by a red of its
  own mutant: `handler-canceled` and `handler-timeout` (mCancelPasses; handler-timeout also mReceiverLeaks),
  `request-aborted` (mAbortCaught), `body-text` (mBodyTextLost), `must-understand-1` (mMuOneOnly and
  mMustUnderstandIgnored), `value-child` (mLeafChildAllowed: its joined text IS the valid 32-character nonce, so only the
  leaf rule refuses it), `server-astral` (mServerCarriedLost, mSurrogateAllowed), `message-astral` (mSurrogateAllowed).
  The four F4 shapes are refused BEFORE the handler: each G05 / G06 row asserts `handler.Seen` empty.
- **Does any fault or `ToString` carry an exception's text?** No. READ: the fault text is the literal `the agent could
  not answer`; `ex` is used only in the filter; `checks_l1b` check 7 `ex.Message 0`. RUN: 0 of 45 probe answers hold
  the detail, the context id or the server id in body or `ToString`; `Failed(<astral>)` and `Failed(<lone surrogate>)`
  throw `ArgumentException` whose message holds no value. The detail leaves only inside a THROWN exception (F1, F2).
- **The hosted run on both legs (the gate's read, hosted3.py):** `HOSTED 82658022...: PASS` at 2746 / 807, linux
  2742+4 GUARD 28, windows 2725+21 GUARD 29; the Agents test dll `passed` on both legs (linux 1 s, windows 1 s 915 ms);
  `failed Datasec.` 0 lines on each (case-insensitive; control `passed` 61 lines). Main's push run read above.
- **words.py and gitleaks:** `CONTROL FIRED: 13 of 13`; `WORDS: clean (2 files)` over the added lines (2790 bytes, 38
  lines) and the message; `B2[0-9]{3}` and `x106` counts 0 and 0 (control: the kit holds 23 `x106`). gitleaks 8.30.1:
  planted control rc 1 (moved to `g2221/_quarantine/gl-control/`), then the two head blobs, the message and the added
  lines rc 0 `no leaks found`; `gitleaks git` over e078e6f6..82658022 rc 0. `repo_rules.py` on the squash tree `RULES:
  clean (814 files)` (no --source-documents); `Ran 117 tests` OK.
- **CodeQL:** not run locally (kit FACTS 5); the pull request's own run is the check (landing.txt step 3).

## Round-1 discharge (gate B2207 VERDICT.md and FOR-RECORDS.md)

- **B2207 F1 (Minor): DISCHARGED.** `Oxpd1AuthenticationAgent.cs:386` `catch (Exception ex) when (ex is not
  OperationCanceledException || !cancellationToken.IsCancellationRequested)`; cells G07 `handler-canceled` /
  `handler-timeout` (the gate's P4 shape exactly) green, red under `mCancelPasses`; the abort half by `request-aborted`.
  The B2207 FOR-RECORDS owed line to L3b ("catch an `OperationCanceledException` that `AnswerAsync` lets through when the
  request was NOT aborted") is DISCHARGED by the endpoint (residue: F1 and F2 above).
- **B2207 F4 (Info): DISCHARGED, all four.** `gBodyTextLost` -> G05 `body-text` (`:212`/`:232`), `gMuOneOnly` -> G05
  `must-understand-1` (`:216`/`:236`), `gLeafChildAllowed` -> G06 `value-child` (`:275`/`:294`), `gServerCarriedLost`
  -> G06 `server-astral` (`:276`/`:295`); each gate text is now a kit mutant and each MATCHES. R16's other half: G08
  `message-astral` (`:353`/`:361`). The B2207 FOR-RECORDS owed line "cells for mustUnderstand="1", text beside the
  operation in the body and a child element inside a value" is DISCHARGED.
- **Still OWED (not new findings):** B2207 F2 (F6 above, Q3); F3 (RelatesTo echo, by design); F5 (shapes outside HP's
  schema reaching no value); to L3b the route, the 1 to 5 s bound, the repeated sign-out, and now plainly R7 (F2 above);
  to L1d the device facts.

## Tuesday's own points

- **(a) R7:** confirmed at source and by run (F2): still outside the `try`, no new path, a limit for L3b.
- **(b) `MaxCharactersFromEntities = 0`:** `:407` at the head, unchanged by this round (F6).
- **(c) three shapes:** after the handler returned -> answered (F5, no cell, a named limit); a cancellation carrying a
  DIFFERENT token -> a Receiver fault when the request is not cancelled (probe a3 / c2a; cell `handler-canceled` is
  this shape with `CancellationToken.None`), passed when the request IS cancelled (b4 / c2b: F1, named limit, no
  cell); an `AggregateException` wrapping a cancellation -> a Receiver fault whether or not the request was cancelled
  (c3a / c3b: R6, a named limit, no cell).
- **(d) the seat's deviations:** four, read, none touching the commit (a `--help` run that stopped at its argument line;
  a `tail` cut re-proved in-process; a `cmp -n` mis-length re-proved; one `sed -i` on its own STATUS draft in its lane
  scratch, no project file). **No rebase was owed:** the seat fetched main at 10:19:57 (= BASE e078e6f6) and pushed at
  10:20:05; PR 70 merged at 23:24:06Z (10:24:06 AEDT), after the push; the kit forbids rebasing a pushed commit. The
  predictions file's first 1877 bytes still hash to `d64f69ea` (= STATUS), last written 09:50:48, before the mutant run.

## Adversarial beyond the kit (three or more shapes per property; probe source and results in this folder)

- **P1 (a handler cancellation, request not cancelled -> Receiver):** Post and SignOut (a4, a5), a returned canceled
  task and a returned faulted task (a6, a10), a subclass (a8), the request's own token uncancelled (a9), its own
  time-out (a7): all Receiver. COVERED by the filter; on Pre by cells.
- **P2 (an aborted request passes):** SignOut (b6), awaiting the request token (b2), cancelled before the call (b3):
  all pass. Limits: F1 (a coinciding own cancellation passes), F3 (a non-cancellation or an aggregate is a fault).
- **P3 (the four shapes refused before the handler):** text AFTER the operation, CDATA beside it, U+00A0 beside it,
  `&#65;` beside it: 400; white space, `&#x20;`, a white-space CDATA and a comment beside it: 200 (correct: white space
  only). `mustUnderstand=" 1 "` and `&#49;`: 500; `0`, `false`, a no-namespace attribute: 200 (correct); `TRUE`: 200
  (B2207 F5). A child element in the server id, the language, the sign-out context id, of another namespace, or empty:
  400. U+1F600 as `&#x1F600;`, in the language, in a Post server id, 128 pairs (256 units): 400; U+00E9 and U+FFFD: 200
  (BMP, allowed). Unpinned neighbours: F4.
- **P4 (nothing else changes):** `checks_l1b` 1 to 3 and 10 PASS on the head; the squash tree differs from 43edfe24 in
  exactly the two paths; no lock file, project file or workflow line.
- **P5 (no exception text in a fault or `ToString`):** 45 probe answers, 0 hold the detail or an id (10 more rows threw, by design); `ArgumentException`
  messages of the factories hold no value.

## Not run / limits of this gate

No device, tenant or HP host. CodeQL local. No Windows local run (the hosted windows leg is the evidence). No local
publish: the guards are DERIVED unchanged (the server references no Agents project, grep over every .csproj and the
slnx) and MEASURED 28 / 29 on the head's branch run; the merge ref's run (landing step 3) re-proves them. The windows
`succeeded: 2780` on the merge ref is DERIVED (main's 2773 + 7). Evidence files in this folder:
`evidence-pin-and-checks.txt`, `evidence-mutants.txt`, `evidence-gate-mutant-rows.json` (+ `-2.json`: the first
`gTypeLost` text did not build, CS0168 `ex` unused, and was rewritten as `gTypeLost2`), `evidence-probes.txt`,
`evidence-probe-source.cs.txt` (never committed; moved out of the clone to `g2221/_quarantine/probe-out/` and the
executable re-run at Total 51), `evidence-hosted-head.txt`. Squash texts: `SQUASH-SCAN: clean` with #71 (control rc 1
found 2, message rc 0 found 0); `words.py` over the subject (#71), the body and the title `WORDS: clean (3 files)`. The
pr-body's own words (`coordinator`, the attribution line) are the form's.
