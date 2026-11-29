## Why

The Teams module stores a scanned file in a channel's files folder (second slice). The source app then posts a
channel message carrying a reference attachment to that file (its analysis, call 15). This change adds that message,
for one file and no typed text, against a fake only, and pins the end of the team id rule with two rows.

## What changed (7 files: 4 added, 3 changed, all under the Teams module and its tests)

- `src/Datasec.Suite.Teams/TeamsMessages.cs` (new): `PostFileAsync` checks every argument, reads the stored file again
  from Graph (`GET drives/{d}/items/{id}?$select=id,name,eTag,webUrl,file,parentReference`), takes it only as the file
  given in the drive and folder given, then sends ONE `POST teams/{t}/channels/{c}/messages` with one `reference`
  attachment: its id the first 8-4-4-4-12 hexadecimal run anywhere in the eTag, as written; its address the web address
  cut at the first `&action=default`; its name the file's; the body one placeholder (content type `html`, this module's
  own choice). The post names the layer's re-send rule by method: after a 429 or a 503 it ends `NotResent`, after a
  401 it is sent once more with a new token.
- `src/Datasec.Suite.Teams/ChannelPost.cs` (new): the posted message's id; `ToString` holds its length only.
- `src/Datasec.Suite.Teams/TeamsBrowseException.cs`: `MalformedFileItem` (no message sent) and `MalformedMessage`
  (the message may have been posted).
- `src/Datasec.Suite.Teams/README.md`: the third slice, its rules and its limits.
- `tests/Datasec.Suite.Teams.Tests/TeamsTests.cs`: two T04 rows (a valid team id plus a line feed, plus one more digit).
- `tests/Datasec.Suite.Teams.Tests/TeamsMessageFake.cs` and `TeamsMessageTests.cs` (new): the rig over the upload
  fake, a refreshing token source, and cells M01 to M13 (65 cases).

No project file, package, lock file, Graph layer file, workflow or build file changes.

## What proves it

- The Teams test executable `Total: 169, Failed: 0` (102 before, plus 67); the whole solution `total: 3253`,
  `failed: 0`; locked restore with every lock file unchanged; build with 0 warnings; the release guards unchanged
  (30 and 31 files).
- Twenty-one mutants (each id rule, each check of the file read again, the GUID's rule, its place and its case, the
  cut, the https test, the attachment kind, the message id rule, the re-send rule both ways, the team rule's end),
  each turning its expected cells red.
- Repository rules, the build tests, the secret scan and the word checks clean.

## Named limits

- How Microsoft Graph answers both calls, the eTag's and the web address's forms, whether `html` and the placeholder
  are taken, and a message id's form are not measured; every answer in the cells is the fake's.
- After a 429 or a 503 the post is not sent again and whether the message exists is not known; after a 401 it is sent
  once more, so a service that had posted before answering 401 could hold two messages.
- The web address is not bound to a host, and it is sent as the text the read gave, cut: a text holding white space, a
  tab or a line break that .NET still takes as an absolute https address is sent with those characters.
- The readers take the last of two equal JSON keys; a drive id or a file id of dots only (but not `.` or `..`) is sent
  as written; the drive and folder given are not proved a channel's files folder.

Nothing here ran against a tenant, a printer, a device, a Microsoft host or HP. No message was posted anywhere.
Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
