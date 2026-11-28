## Why

The Mailflow app's list and read screens need the signed-in user's mail: one page of a folder's messages newest
first, the next page when the user asks for more, and one message's header. This is the first slice of the Mailflow
library, read only and built and tested against a fake Graph only. It also fixes the source app's first-page-only
trap with a cursor. Every choice in it (list and read-header only, no filter, one page per call through a cursor, the
next-link form `me/mailFolders/<id>/messages` under the base path only, the narrow id rule, 25 a page by default and
50 at most, nothing marked read) is the coordinator's.

## What changed

10 files, all under `src/Datasec.Suite.Mailflow/` and `tests/Datasec.Suite.Mailflow.Tests/` (7 added, 3 changed: the
module's project file gains its reference to the Graph project and NuGet rewrote the two lock files; no package is
added).

- `MailReader.ListAsync`: one `GET me/mailFolders/{folder}/messages` with `$select`, `$top` and
  `$orderby=receivedDateTime desc`; `ListMoreAsync`: one GET of the address a `MailCursor` holds; `ReadAsync`: one
  `GET me/messages/{id}` with the same `$select` (no body, no attachment, not marked read).
- A next link is kept only when it is at most the Graph options' bound, absolute https on the base address's host and
  port, with no user info, and its path is the base path followed by `me/mailFolders/{id}/messages`; otherwise
  `NextLinkElsewhere`, and a link naming the page it came from is `PagingLoop`. Neither is requested.
- Every message of an answer is read by the module's rules or the read ends as `MalformedItem` with its number (an id
  listed twice on a page too); a page that is not a JSON object with a `value` array is `MalformedPage`. Nothing is
  left out silently.
- `MailMessageSummary`, `MailRecipient`, `MailPage`, `MailCursor`, `MailReadException` and the module README (the
  calls, the rules, the limits). Every call goes through the shared `GraphClient`; the module keeps no token, sets no
  header and makes no HTTP client. Messages and `ToString` hold kinds, states and counts only.

## What proves it

- Cells M01 to M15 (55 cases) against a fake handler; the test executable `Total: 56, Failed: 0`; the whole solution
  `total: 2794`, `failed: 0`, `succeeded: 2790`, `skipped: 4`; `RULES: clean (814 files)`.
- Nine mutants of the rules each turn their cells red and are undone byte-equal (9 of 9 MATCH).
- The branch's push run: linux, windows, secret-scan and rules green; the two lock files pass the locked restore on
  both legs; the release guard counts unchanged.

## Named limits

- Against fakes only: how Microsoft Graph answers each call (the page shape, its ids, the form of its next links, its
  page size bounds, whether it takes this order) is not measured. Every fake answer is an assumption of the cell that
  scripts it. A next link in another form fails closed.
- The next link's query is not constrained (any query on the base origin and the messages path is followed); the page
  it returns is still read by the module's rules.
- A loop longer than one page is not detected, and the same id on two pages is not detected: each page is asked for
  by a user action, one at a time.
- No filter: whether Graph takes the All / Unread / Flagged / Has attachments filters with this order is not measured.
- A cursor is the session's own: its address is a `me/` address for the token of the session that made it.
- Three rules hold but are not yet pinned by a cell: the folder id inside a next link, an id ending in a line feed,
  and a Cc recipient's shape.
- Not built: the folder list, the filters and unread counts, the body and its sanitiser, inline images and
  attachments, mark-as-read, search, people, compose, drafts, reply-all, send and print, the panel pages and the host
  wiring.

Nothing here ran against a device, a printer, a tenant, Azure or any Microsoft host. No mail was sent. Nothing is
deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
