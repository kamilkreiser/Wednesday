## Why

The SharePoint library's first slice left four small gaps: an upload answer without a size was returned unchecked,
an empty library web address could match a list, four rules held with no cell pinning them, and the README did not
state the caller's client rule that the OneDrive README states. The OneDrive item-id rule ended in `$`, which lets an
id ending in a line feed through. This change closes all of them as a library against a fake. Every choice in it
(refuse a missing size, treat an empty web address as absent, keep the column rule as the source app's, the limits
named rather than built) is the coordinator's.

## What changed

6 files, all changed, none added: `src/Datasec.Suite.SharePoint/` (`SharePointFiles.cs`, `SharePointBrowser.cs`,
`README.md`), `tests/Datasec.Suite.SharePoint.Tests/SharePointTests.cs`, `src/Datasec.Suite.OneDrive/MyDriveBrowser.cs`,
`tests/Datasec.Suite.OneDrive.Tests/BrowseTests.cs`. No project file, lock file or package changes; no public member is
added or removed.

- **The stored item (`SharePointFiles.UploadAsync`).** `if (stored.Size != length)`: the stored item must be a file
  whose size is exactly the length sent; no size and a null size are refused (`MalformedItem`), as are 0, a negative
  size, a size above 64 bits, a fractional or string size and a folder.
- **The list behind a library (`FindLibraryListAsync`).** The web-address rule is skipped when the library's web
  address is absent or empty; then the display-name rule and the only-list rule decide, as before.
- **The OneDrive item-id rule (`MyDriveBrowser.IsItemId`).** The pattern ends in `\z`: an id ending in a line feed
  (or a carriage return, or any other character outside the class) is refused before any request by the folder
  listing, the upload's folder id and the download, and an answer or next link naming such an id is refused.
- **Rows.** S06 `twoname`, `emptyweb`; S08 `nform`; S11 `nosize`, `sizenull`, `folder`, `httpsession`; O03 `lf`. No
  landed row changes its expectation (S08's two landed rows read the same paths as before).
- **README.** The `GraphClient` handed in must be built over an `HttpClient` with no default Authorization header;
  three limits are named (below).

## What proves it

- The rows `emptyweb`, `nosize`, `sizenull` and `lf` were seen red on the old code before the fix (SharePoint
  executable 54 with 3 failed, OneDrive 94 with 1 failed), and green after it (54 and 94, none failed).
- Seven mutants of the change each turn exactly their rows red (7 of 7, re-run independently on the squash tree).
- Whole solution green on the squash tree locally and on both hosted legs of the branch push; release guard
  unchanged at 28 and 29 files.
- Every trailing character shape (line feed, CR LF, CR, U+0085, U+2028, space, tab, NUL, zero-width space, a literal
  `%0A`, a fullwidth full stop) was put through the real request builders of both modules: each is refused with no
  request sent.
- Secret scan and word scan clean over the added lines and the message.

## Named limits

1. Built and tested against a fake Graph only. Whether Microsoft Graph's answer to the last piece always carries a
   `size` is not measured; a missing one now fails closed after the bytes are stored.
2. The columns carry no list id: the caller passes the list it read the columns from.
3. Only `readOnly` and the `_Hidden` group leave a column out, as the source app does; a column marked `hidden`
   outside that group, or carrying `calculated` beside a kind, is offered.
4. The stored item's name is not compared with the name sent.
5. The session address's host is not bound (landed limit, kept); no token goes there.
6. An id ending in a dot, or of three or more dots, is inside both modules' id rules and is sent as written; whether
   the service trims such a segment is not measured. A web address of only spaces is not treated as empty.

## Who decides

The coordinator lands this pull request (squash, pinned to the reviewed head). Nothing ran against a device, a
printer, a tenant, Azure, a Microsoft host or HP. Nothing is deployed.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
