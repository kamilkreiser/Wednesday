## Why

The Mailflow module could only read. This change adds its second slice: a new message with a plain-text body,
made as a draft and then sent, deleted only when the send was refused. It also adds three read-rule rows and makes
the received-time rule strict. All of it runs against a fake only; nothing here talks to a mailbox.

## What changed (8 files: 5 added, 3 changed, all in the Mailflow module and its tests)

- `src/Datasec.Suite.Mailflow/MailDraft.cs` (new): `MailDraft` (the address, count, duplicate, subject and body rules,
  checked when the draft is made) and `MailDraftRef` (a reference only this module makes, one ask at most).
- `src/Datasec.Suite.Mailflow/MailComposer.cs` (new): `CreateDraftAsync` (`POST me/messages`), `SendDraftAsync`
  (`POST me/messages/{id}/send`), `DiscardDraftAsync` (`DELETE me/messages/{id}`) and `SendAsync` (the draft, its
  send, and the delete of the draft only after a refused send), each through the Graph layer under its default
  re-send rule.
- `src/Datasec.Suite.Mailflow/MailComposeException.cs` (new): five kinds; the message is built from the kind only.
- `src/Datasec.Suite.Mailflow/MailReader.cs`: the received time read in two forms only (`IsReceivedTime`).
- `src/Datasec.Suite.Mailflow/README.md`: the slice 2 calls and rules, the next link's free query, the lenient forms
  and the re-send limits.
- `tests/Datasec.Suite.Mailflow.Tests/ComposeFakes.cs` and `ComposeTests.cs` (new): cells C01 to C17 against a
  handler that answers every request itself. `MailTests.cs`: seven rows and M16, added lines only.

No project file, package, lock file, contract or workflow line changes.

## What proves it

- The Mailflow test executable `Total: 118, Failed: 0`; the whole solution `total: 3248`, `failed: 0`;
  locked restore and build with 0 warnings; the release guards unchanged (30 and 31 files); repository rules
  clean (854 files).
- Mutants: 18 of 18 turn their expected cells red (the address, count, duplicate and text rules, the three lists,
  the plain-text body, the id rule, the spent reference, the delete rule for refused, unknown and throttled sends,
  the received-time forms, the three read rows, the draft's text).
- The secret scan and the word checks clean.

## Named limits

- How Microsoft Graph answers these calls (the create answer, the send status, the delete status, the received-time
  form, whether it acts on a 401, 429 or 503) is not measured; every answer in the cells is the cell's literal.
- After a 429 or 503 the create and the send are sent once (`NotResent`); a send that ends so keeps its draft, and a
  create that ends so may leave a draft the module cannot name. A delete sent again by the layer may be answered 404.
  After a 401 each call is sent once more with a new token, when the session has one.
- A send answered with any other final status that is not a success (500, 502 and 504 among them) is read as refused
  and its draft is deleted, though such a status does not say whether the mail went.
- The draft's address lists are read again after they are checked, so a list that changes in between reaches the
  request unchecked; a lone surrogate in the subject or body is sent as U+FFFD.
- A received time written `...:05.Z` (a dot with no digit) is read as whole seconds.

Nothing here ran against a mailbox, a tenant or a Microsoft host. No mail was sent. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
