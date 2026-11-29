# FOR RECORDS: gate B2253 (G1), OXPd_2 Mailflow slice 2 (kit B2239, seat X122)

For the records pass. This is round 1 of 2 of Mailflow slice 2. The gate (Opus, read-only, scratch
`fleet/state/s342/g2253/`) measured every number here unless it is marked RELAYED. Verdict: see `VERDICT.md` (first
line).

## What lands

- Branch `b2239/x122-mailflow-slice2` at `4ecaf232b9be0a6ff52b050a0b0889c61b2e2f10`: ONE commit with one parent
  `e0419ca0` (PR 81), 8 files (5 A, 3 M) under `src/Datasec.Suite.Mailflow/` and `tests/Datasec.Suite.Mailflow.Tests/`.
  Its message is the kit's `commit-message.txt` byte for byte. All eight files are byte-equal to the kit's prototype
  (the seat made no fix). Main did not move while the gate worked; the squash tree on `e0419ca0` is `2b74e39b...`
  (854 files).
- `MailDraft` holds checked addresses, counts, duplicates, subject and body. `MailDraftRef` is a reference only the
  module makes, with one ask at most.
- `MailComposer` has four calls:
  - `CreateDraftAsync`: ONE `POST me/messages` with five JSON members;
  - `SendDraftAsync`: ONE `POST me/messages/{id}/send`;
  - `DiscardDraftAsync`: ONE `DELETE me/messages/{id}`;
  - `SendAsync`: the draft, then its send. The draft is deleted only on `HttpStatus` or `Unauthorized`, and kept
    otherwise (`SendOutcomeUnknown`), `NotResent` among those.
- The reader now takes received times in two forms only (`IsReceivedTime`).
- Cells C01 to C17 (54 cases), M16 and seven rows; the Mailflow executable now runs 118 cases (it ran 56).
- Gate B2220's owed items are closed. F1: the three rows (`MailTests.cs:100`, `:136`/`:151`, `:219`/`:247`). F3: the
  README next-link query line (`README.md:64`). F6: the strict received time (`MailReader.cs:42`, `:231`, `:334`; rows
  `MailTests.cs:220` to `:223`, M16 `:399`) and the lenient forms named (`README.md:105` to `:107`).
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" (both halves, one seat), Q2 "a" (the strict received time) and
  Q11 "a" (the draft kept after `NotResent`), each in words; Q3 to Q10 as stamped. Every choice is the coordinator's.

## Totals (the gate's runs, macOS arm64)

- Head `4ecaf232` (= the squash tree on `e0419ca0`):
  - the Mailflow executable `Total: 118, Failed: 0`;
  - the whole solution `total: 3248`, `failed: 0`, `succeeded: 3244`, `skipped: 4` (Server.Tests passed in 1m 24s,
    with no hang);
  - `RULES: clean (854 files)`, `GUARD: clean (30 files)` / `(31 files)`, `Ran 117 tests` OK;
  - `CHECKS: 12 of 12 PASS`, `WORDS: clean (2 files)`, and gitleaks clean (its control fired).
- Mutants, re-run by the gate: `MUTANTS: 18 of 18 MATCH, 18 of 18 undone equal`, line for line equal to the seat's.
- Hosted push run of the head, re-read: `HOSTED 4ecaf232...: PASS` at 3248 / 854 / 30 / 31 (the control at 3249 printed
  FAIL 4). Main `e0419ca0`'s push run: PASS at 3186 / 849 / 30 / 31.

## E3.4 deviation line (for OQ-6; Tuesday's to record, the product owner's to approve before phase 3 exits)

- **E3.4 (03:233, "Mailflow send failure after draft creation leaves no draft"), as built under Q11 'a':** the draft
  is deleted after a REFUSED send, meaning a final status that is not a success and is not retried, or no token. The
  draft is KEPT after a send that may have gone: `NotResent` (a 429 or 503 the layer does not send again), a time-out,
  a failure below HTTP, or an answer over the body bound. In those cases the failure (`SendOutcomeUnknown`) says the
  mail may have been sent. This is a design choice neither ruled nor forced, built on the product owner's 2026-11-29
  "No duplicates" ruling on the Graph layer; that ruling is its context, not its approval. The gate MEASURED that the
  code does exactly this (C10 to C13, C17; probes PB, PC, PD, PL).
- **Add to the same line (the gate's F3):** among the "refused" statuses, 500, 502 and 504 (and 408) also delete the
  draft, although HTTP does not say whether such a send went (RFC 9110 section 15.6). So under the rule as built, a
  deleted draft can follow a mail that went. The alternative for a later slice: read 500, 502 and 504 as outcome
  unknown.

## Owed (findings, each to its own lane)

- **F1 (Minor), owed to the next Mailflow slice, before any panel caller:** `MailDraft`'s constructor checks the
  caller's lists and then copies them again (`MailDraft.cs:45`, `:51`, `:74` to `:76`). A list that reads differently
  the second time (probe PF: a line feed, a `Name <address>` form, or 60 addresses) reaches the create request
  unchecked. Fix: copy first, then check and keep the copies, and add a C04 row.
- **F2 (Minor), owed to the next Mailflow slice:** a lone surrogate in the subject or body passes `IsText` and is sent
  as U+FFFD (probe PG). Fix: refuse an unpaired surrogate, and add two C04 rows.
- **F3 (Minor), a question for the deviation line above.**

## Named limits carried (MEASURED by the gate's probes unless marked)

- With a token source that gives a new token, a send answered 401 goes once more: 2 send POSTs (probe a). A send
  answered 429 with `Retry-After` is sent once, its draft is kept, and `ThrottleWait` carries the server's wait,
  uncapped (999 s seen) (probe b).
- A create answered 429 or 503 leaves unwrapped as `NotResent` after 1 request, and a draft may exist unnamed. After a
  refused send, a DELETE answered 503 then 404 ends `SendRefusedDraftKept` after 4 requests.
- A reference made by one composer can be sent through another (not bound to a session). Inside `SendAsync`, a
  refused send's reference is used once more for the delete (by design).
- A received time `...:05.Z` is taken as whole seconds. Lower case, spaces, a leap second, 8 fraction digits, `24:00`,
  an offset and non-ASCII digits are refused.
- The inner exception's text names the base host (the layer's rule).
- How Microsoft Graph answers any of these calls is UNMEASURED. No mail was sent; nothing ran against a mailbox, a
  tenant, Azure or a Microsoft host.

## Not built (RELAYED from the kit's FOR RECORDS)

Attachments by upload session (A2 calls 14 to 16), the draft update (13), reply-all (18), `sendMail` (11, not planned),
people search (10), the HTML body and sanitiser, the draft list, the folder list, the filters and unread counts, the
body read, inline images, mark-read, search, print through the converter, the panel pages and the host line.
