## Why

The panel browser of the printers needs its pages before the host can offer the suite on a printer. This change
writes the first pages as pure renderers: each page is a function of its own view model that returns its markup, its
Content-Security-Policy value and its byte count. The host does not serve them yet; mounting them, mapping each item
to a handle, checking the form key and the device's credential, and sending the header are a later change.

## What changed (21 files: 20 added, 1 modified, all under the three panel folders)

- `src/Datasec.Suite.Panel/` (13 added, `AssemblyMarker.cs` summary line modified): `PanelHtml` (the encoding, the
  display-name cut and the handle rule), `PanelFrame` and `RenderedPage` (the one frame and the one CSP value),
  `PanelStrings` (the 31 texts, English only), `PanelPaths` (every address, each under `/panel/`), `PanelAssets` (the
  one ES5 script and the one colour-free stylesheet), `PanelRenderException`, the launcher, sign-out and error pages,
  and under `Apps/OneDrive/` the views, the folder page, the scan page and the print page; `README.md`.
- `tests/Datasec.Suite.Panel.Tests/` (4 added) and `tests/Datasec.Suite.Panel.OneDrive.Tests/` (2 added): `PageScan`
  (the page rules, byte-equal in both projects) and the cells.
- No project file, lock file, props file, workflow or other project changes; the module gains no reference and no
  package.

## What proves it

- 92 new test cases (Panel.Tests 63 in all, Panel.OneDrive.Tests 31 in all); the whole solution `total: 3408`,
  `failed: 0` on Linux and Windows.
- Six page scanners, each with a planted shape seen red: tags and attributes on closed lists (so no inline handler),
  every `href`, `src` and `action` a `/panel/` path, exactly one script tag, no secret word, printable ASCII only, and
  ES5 only in the script. Every page passes all of them, among them five hostile names in every place a name is shown.
- Eighteen planted faults in the code (an unencoded `<` or `"`, a lone surrogate kept, the cut off, a longer handle, a
  duplicate tile taken, a GET form, an unchecked reference or cursor, an empty CSP, `let` in the script, a bare `&` in
  an address, 26 entries, DOCX or any kind printable, a name without encoding), each turning its cells red.
- The worst folder page (25 PDF entries with 196-quote names and 128-character handles) weighs 22098 bytes, within the
  65536-byte page budget.

## Named limits

- No page has been shown on a printer: how the panel's WebKit draws them, runs the ES5 script and treats the
  Content-Security-Policy header is not measured.
- A second press of a form button: the script disables the buttons; the host must still refuse a second job.
- The secret-word rule is a test rule: a real item named with one of its words would be refused by that test rule.
- How names arrive from Microsoft's services (lengths, combining marks) is not measured; every character outside
  ASCII is shown as a reference.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
