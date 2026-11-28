# FOR RECORDS: gate B2220 (the Mailflow library, slice 1, round 1 of 2)

For the records pass after the landing (no text of the gate goes into a project file by the gate itself).

- **Mailflow library slice 1 (work package WP3.6, rows F35 and F86 in part) DONE when the squash lands:**
  `MailReader.ListAsync` reads one page of a mail folder's messages newest first, `ListMoreAsync` the next page through
  a cursor whose address passed the module's next-link rule, `ReadAsync` one message's header; every call a GET through
  the shared Graph layer; every message read by the module's rules or the read fails; no text holds a subject, an
  address, a name or an id. Cells M01 to M15 (55 cases) against a fake; nine mutants turn them red (gate re-run on the
  head: 9 of 9 MATCH, 9 of 9 undone equal). Against a fake only: how Microsoft Graph answers each call is UNMEASURED.
  RELAYED from the kit's FOR RECORDS, confirmed by the gate.
- **Not built in this slice (later Mailflow slices):** the folder list (A2 calls 1, 2), the filters and unread counts
  (F86; whether Graph takes each filter with the order is UNMEASURED), the body and the sanitiser (call 5; 03:308),
  inline images and attachments (6, 7, 20), mark-read (8), search (9), people (10), compose, drafts, reply-all and send
  (11 to 19), print through the converter (D18), the panel pages, the host line.
- **Owed to slice 2 or a follow-up (VERDICT.md, Minor, not blocking):** F1 three cell rows for rules no cell guards
  today (a next link whose folder fails the id rule, an id ending in a line feed, a Cc recipient without an address).
- **Owed to slice 2 or the tenant run (Info):** F3 one README line that the next link's query is not constrained (or
  pin it to `$skiptoken` once Graph's link form is MEASURED); F6 the lenient forms read today (date-only and US-form
  dates, an address without `@`).
- **Owed to the panel lane (Info, the kit's FOR TUESDAY):** keep each `MailCursor` in the session that made it, never in
  a page sent to the device (R16); ask for each next page by a user action (R7; VERDICT F4 measured that nothing loops
  on its own).
- **Owed to the host lane that writes the Mailflow host line (the kit's FOR TUESDAY):** a server project reference to
  Mailflow puts a Mailflow entry (with its Graph dependency) into the server's lock file; land it after this lane.
- **Owed to the Graph layer (Info, not this lane):** F8 an already-cancelled token still reaches the handler once.
- **Owed to the OneDrive module (RELAYED from the seat, not measured by the gate):** the landed `IsItemId` regex has
  the same `$`-before-final-line-feed shape the seat measured for this lane's pattern (its D-1).
- **Seat X103's 38 released lock folders:** every one the seat's own job (`owner.txt` names `B2200 seat X103` in 38 of
  38; VERDICT F9). ANSWER-1 (the `BLOCKED: load` rule) adopted, never exercised.
- **The gate's texts (MEASURED at writing):** see the words.py and gitleaks lines appended below. `squash_scan.py` NOT
  RUN by the gate (needs the real number).
- Nothing here ran against a device, a printer, a tenant, Azure or any Microsoft host, and no mail was sent.
- **words.py and gitleaks over the gate's texts (MEASURED 10:17 AEDT, 2026-11-29):** words.py over pr-title.txt, squash-subject.txt
  and squash-body.txt: `WORDS: clean (1 files)` each (the texts that enter the repository); over pr-body.md: 5 hits,
  all by design and never committed: the word "coordinator" once (the commission asks the body to name the
  coordinator's choices, the B2207-B2209 form) and the 4 bytes of the attribution line's emoji; the `B2nnn`/`X1nn`
  count 0 in all four. gitleaks 8.30.1 over the four texts under neutral names: rc 0.
