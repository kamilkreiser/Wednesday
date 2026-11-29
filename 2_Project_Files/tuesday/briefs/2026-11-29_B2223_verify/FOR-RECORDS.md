# FOR RECORDS: gate B2223 (the SharePoint library, round 2 of 2; the OneDrive item-id follow-up)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **SharePoint library follow-up (work package WP3.4, rows F39, F92, F95) DONE when the squash lands:** an upload
  answer without a size (or with a null size) is refused; an empty library web address matches no list; four rows now
  pin a folder as the stored item, an http session address, two lists by display name and an eTag GUID outside the D
  form; the README names the caller's client rule (no default Authorization header) and three limits (columns carry
  no list id; only `readOnly` and `_Hidden` leave a column out; the stored name is not compared). Seven rows (S06 two,
  S08 one, S11 four), three red first; six mutants turn them red (gate re-run on the squash tree: 7 of 7 with the
  OneDrive one). RELAYED from the kit's FOR RECORDS, confirmed by the gate.
- **OneDrive item-id rule DONE when the squash lands:** `MyDriveBrowser.IsItemId` ends with `\z`; an id ending in a
  line feed is refused before any request by the listing, the upload's folder id and the download, and an answer id or
  next link ending in one is refused too (gate probe). Row O03 `lf`, red first; one mutant (plus the gate's `\Z`
  mutant, also caught).
- **Discharged by this head (gate B2209, round 1):** F1 (missing size), F2 (four rules unguarded), F4 (README client
  rule), F6 (empty web address). F3, F5, F7, F8 are now all written as README limits.
- **Discharged by this head (OneDrive):** gate B2193 F1, gate B2208 F7 and **gate B2222 F7** (`IsItemId` ending in `$`
  at `MyDriveBrowser.cs:87`): CLOSED.
- **Still owed (not new):** B2209 F3 (bind the session host or check the stored item before the column write), F5
  (stored name), F7 (editable rule), F8 (columns carry no list id) to the host and panel lanes; B2209 F10 (a cancelled
  token still sends one request) to the Graph layer; gate B2193 F9: OneDrive's own upload (`MyDriveFiles.cs:141`) and
  download (`:187`) still take a stored item with no size, the rule SharePoint and Teams now refuse, to a later OneDrive
  lane.
- **New Info from this gate (VERDICT, none blocking):** F1 no cell pins an absent library web address (one S06 row
  later); F2 a white-space web address is not treated as empty; F3 a duplicate `size` property is read by its last
  value; F4 ids ending in a dot or of three or more dots pass both modules' id rules and are sent as written (the
  coordinator's kept rule, as Teams); F5 the kit's prose says four README limits where the frozen edit adds three.
- **Round count:** SharePoint library 2 of 2, OneDrive follow-up its own first, both GO WITH FINDINGS; no further round
  is owed by this gate.
- **The gate's texts:** words.py over squash-subject (with #74), squash-body.txt and pr-title.txt: 0 hits each; over
  pr-body.md: 7 hits, all by design and never committed (the word "coordinator" twice, "reviewed" once, the 4 bytes of
  the attribution emoji). `build/squash_scan.py` with #74 (290 characters; also clean with #73, before PR 73 took that number): control rc 1 found 2; message rc 0;
  `SQUASH-SCAN: clean`.
- Nothing here ran against a device, a printer, a tenant, Azure or any Microsoft host.
