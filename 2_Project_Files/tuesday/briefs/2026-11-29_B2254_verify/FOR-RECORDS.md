# FOR RECORDS: gate B2254 (G1), OXPd Teams slice 3 (the channel message) and gate B2222's owed rows (kit B2240, seat X123)

For the records pass. OWED HALF: round 2 of 2 of Teams slice 2 (closed, no finding). MESSAGE HALF: round 1 of 2 of
Teams slice 3. Every number here was measured by the gate (Opus, read-only, scratch `fleet/state/s342/g2254/`) unless
marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands

- Branch `b2240/x123-teams-slice3` at `c4fa94b4446f9049f629c4be3982da3f03b39e4f`, ONE commit, one parent `e0419ca0`
  (PR 81), 7 files (4 A, 3 M; 763 insertions, 9 deletions), all under `src/Datasec.Suite.Teams/` and
  `tests/Datasec.Suite.Teams.Tests/`; its message the kit's `commit-message.txt` byte for byte. Main did not move while
  the gate worked: the squash tree is the head's tree `21e8d13260b9adb829474356eaef81bce7c0e1e1`, 853 files.
- `TeamsMessages.PostFileAsync` checks every argument, reads the stored file again from Graph (`GET drives/{d}/items/
  {id}?$select=id,name,eTag,webUrl,file,parentReference`), takes it only as the file given in the drive and folder
  given, then posts ONE message (`POST teams/{t}/channels/{c}/messages`) with ONE `reference` attachment: id the first
  8-4-4-4-12 ASCII hexadecimal run anywhere in the eTag, as written; address the web address cut at the first
  `&action=default`; name the file's; body one placeholder, content type `html`. The post names `GraphResend.ByMethod`:
  a 429 or 503 ends `NotResent` (1 post), a 401 is sent once more with a new token (at most 2 posts, measured).
  `TeamsFailure` gains `MalformedFileItem` and `MalformedMessage`; `ChannelPost`. Cells M01 to M13 (65 cases).
- The owed rows: T04 gains `"00000000-0000-4000-8000-000000000001\n"` and `"00000000-0000-4000-8000-0000000000010"`
  (`TeamsTests.cs:77-78`); both team-pattern mutants now red T04. Gate B2222 F1 FIXED, F3 FIXED for the message (read
  again from Graph), F4 recorded (measured again on this reader), F2 and F6 named limits.
- Decisions (RELAYED from the kit's Stamp S4): Q1 "a" (one commit, both halves) and Q3 "a" (read again from Graph) in
  words; Q2 "a" (`html`, the source sets none); Q7 `ByMethod` written out; Q4 to Q14 as stamped. Every choice is the
  coordinator's; the throttled-send rule is the product owner's 2026-11-29 ruling (RELAYED: "No duplicates").

## Totals (gate's runs, macOS arm64)

- Head (= squash tree): Teams executable `Total: 169, Failed: 0` (102 + 67); whole `total: 3253`, `failed: 0`,
  `succeeded: 3249`, `skipped: 4` (3186 + 67); `RULES: clean (853 files)` (849 + 4); `GUARD: clean (30 files)` / `(31
  files)` (unchanged); `Ran 117 tests` OK; 56 of 56 lock files equal after the locked restore; `CHECKS: 10 of 10 PASS`.
- Mutants re-run: `MUTANTS: 21 of 21 MATCH, 21 of 21 undone equal`, every result line equal to the seat's.
- Hosted push run of the head: `HOSTED c4fa94b4...: PASS` at 3253 / 853 / 30 / 31 (control 3254: FAIL 4). Main
  `e0419ca0`: PASS at 3186 / 849 / 30 / 31.

## Owed (findings, each to its own lane)

- **F1 (Minor), owed to Teams slice 3 round 2 (the MESSAGE HALF), before any tenant run:** `ContentUrlOf`
  (`TeamsMessages.cs:216-226`) validates the cut web address through `Uri.TryCreate` but sends the raw text; MEASURED
  (gate probe PF): a leading or trailing space, a tab, a line feed, CR LF, a no-break space and a U+202E bidi override
  are taken and posted with those characters. Fix: refuse a cut text holding a control, white-space or format
  character (or any character outside printable ASCII without the space), M05 rows for a leading space, a line feed
  and a tab, and correct the README's R24 line (".NET takes an address holding a line break" is now measured: it does).
- For the first tenant run (RELAYED from the kit, plus the gate's I2 and I4): the read-again answer's fields
  (`parentReference.id`; the eTag's form), the web address's form and host, the post's status and answer, `html` and
  the placeholder, a message id's form; whether the source app's Android regex `\p{XDigit}` takes non-ASCII digits
  (UNMEASURED; this module takes ASCII only and fails closed); a cancellation that lands after the post leaves as
  `TaskCanceledException` (the message may exist).

## Named limits carried (MEASURED by the gate's probe unless marked)

- At most 2 posts in every 401 / 429 / 503 order tried; a service that posted and answered 401 could hold two messages
  (UNMEASURED, README).
- The readers take the LAST of two equal JSON keys (`id`, `parentReference`, `eTag`, the post's `id`).
- Ids of dots only (`...`), `.a`, `a.`, `!`, `.:`, `:`, `@` are sent as one segment as written (R12).
- The web address's host is not bound (R11); `&ACTION=DEFAULT` and `?action=default` are not cut (the source's
  case-sensitive `&action=default` rule).
- The layer's failure messages name the base host (the landed layer's design).
- Nothing here ran against a device, a printer, a tenant, Azure, a Microsoft host or HP. No message was posted
  anywhere.

## Not built (RELAYED from the kit's FOR RECORDS)

A typed message text, several files in one message, a reply, quick access and pins (F82), folder print (F83), the
sub-folder listing, several destinations (F85), print, file management, search, the panel pages, the host's module
line; Recent. Owed elsewhere: OneDrive's `MyDriveBrowser.IsItemId` `$` (the OneDrive lane); the Teams upload session
POST ends `NotResent` on a 429 or 503 (gate B2238 FOR-RECORDS).
