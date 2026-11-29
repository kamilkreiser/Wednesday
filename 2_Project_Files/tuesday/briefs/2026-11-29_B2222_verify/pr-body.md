## Why

The Teams app on the printer scans into a channel's files folder. The first slice of the Teams module found that folder
(its drive id and item id); this change uploads one file into it, as a library against a fake, through the shared Graph
layer. The same change makes the first slice's three id rules exactly their text, because this is the first call that
SENDS the drive and item ids those rules read. Every choice in it (one change for both halves, the team rule narrowed to
its text, the stored answer taken only with the name and the size sent, sessions only, no channel message) is the
coordinator's.

## What changed

8 files, all under `src/Datasec.Suite.Teams/` and `tests/Datasec.Suite.Teams.Tests/` (4 added, 4 changed); no project
file, no lock file and no package changes.

- **The id rules (`TeamsBrowser`).** `IsTeamId`: one pattern, five groups of 8-4-4-4-12 hexadecimal digits and hyphens,
  ending at the end of the text (the GUID reader is removed, so `+` and `0x` at the start of a group no longer pass).
  `IsChannelId` and `IsDriveSegment`: the patterns end in `\z`, so an id ending in a line feed is refused; a channel id
  whose last character is a dot is refused. Six new rows in T04, T06 and T09; no landed row or assertion changes.
- **The upload (`TeamsFiles.UploadAsync`, `ChannelFile`).** Every argument checked before any request (drive and folder
  ids by the drive rule; the file name by the module's own rule, 1 to 128 ASCII letters, digits and `. _ -`, not starting
  or ending with a dot; the stream readable, seekable and of the length). Then ONE
  `POST drives/{d}/items/{folder}:/{name}:/createUploadSession` with
  `{"item":{"@microsoft.graph.conflictBehavior":"fail"}}` through `GraphClient.SendAsync` (the user's token), the
  session's `uploadUrl` read as an absolute https address without user info of at most 8192 characters (else
  `MalformedSession`, no piece), the pieces through `GraphClient.UploadAsync` (no Authorization header), and the answer
  that ends the upload taken only as a file with an id in the drive rule, the name sent, no folder facet and a size
  equal to the bytes sent (`MalformedUpload` otherwise; a missing size is refused). Graph-layer failures leave
  unwrapped. Messages and `ToString` carry kinds, numbers and lengths only.
- The module README states the call, the rules and the limits.

## What proves it

- Cells U01 to U11 (48 cases) and the six new rows against a fake handler: the Teams test executable
  `Total: 102, Failed: 0`; whole solution green locally and on both hosted legs of the branch push (2848 on its base;
  release guard unchanged at 28 and 29 files: the server does not reference this module). The six new rows were seen
  red on the old rules before the fix.
- Sixteen mutants of the change each turn their intended cells red (re-run independently: 16 of 16), plus eleven more
  written independently of the change's author (9 turn their cells red; the two that survive both remove the team
  pattern's end anchor: no cell offers a valid team id followed by more text; the head's rule refuses such ids,
  measured outside the cells).
- Every id and name shape the rules accept was put through the real request builder: each stays one path segment, no
  query, no fragment, and no id or name can hold a colon, so the item segment `items/<id>:` cannot be ended early.
- Secret scan and word scan clean over the added lines and the message.

## Named limits

1. Built and tested against a fake Graph only. How Microsoft Graph answers the session call, the pieces and a name
   already taken is not measured (the fake answers 409 for a name taken; the module passes the layer's failure on).
2. The session address's host is not bound: any absolute https address without user info is taken, the Graph host
   itself included, and the answer that ends the upload comes from that host. No token goes there.
3. The upload sends no token to the session address, but a default Authorization header on the caller's HTTP client
   would go there: the client handed to the Graph layer must carry none (the landed host sets none).
4. A stored answer without a size, or with a name other than the one sent, ends as `MalformedUpload` after the bytes
   may already be stored (fails closed).
5. A drive or folder id that ends in a dot, or is three or more dots, is in the drive rule and is sent as written;
   whether the service trims such a segment is not measured.
6. Names the service itself refuses (reserved names) are not refused here; the service's own answer decides.

## Who decides

The coordinator lands this pull request (squash, pinned to the reviewed head). Nothing ran against a device, a
printer, a tenant, Azure, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
