# VERDICT X452 (B3025, G1 documents gate, one reader; kit B3023A, design document 02, items 459 and 476)

Read only, Opus. `date` at start: Fri 11 Dec 2026 05:55:02 AEDT; at write: 05:58:14 AEDT. `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`, `<D>` = `<P>/1_Project_Definition/Design`, `SV` = `src/Datasec.Suite.Server`. Main by `gh api -X GET repos/datasecau/OXPd_2/commits/main` at 05:55:28 = `3eba0c4c7dbc17771b6566f575e94d888d457dd9` (2026-12-10T14:26:29Z; not moved). Source read from a GET tarball of that sha, extracted to `/private/tmp/claude-501/s/381380364079/scratchpad/b3025/src/`.

## Progress
- Phase 0 (05:55): commission read, file opened.
- Phase 1 (05:55): reads done (kit, drafter report, B2942 pair, STATUS, items 459 and 476); live hashes = STATUS WRITES; diff taken; main GET = 3eba0c4c, tarball extracted.
- Phase 2 (05:56): Q1 source reads (PanelSessions, PanelRoutes, PhoneLink, README, ServerHost, every Set-Cookie of `__Host-dspanel`, every caller of `PanelSessions.Find`).
- Phase 3 (05:57): Q3 to Q6 by program (diff, byte move, frozen texts, PDF bbox, probes).
- Phase 4 (05:58): verdict written.

## FOUND
1. **MINOR (item 459, FOR RECORDS).** STATUS `## FOR RECORDS` says "Owed item 459 ... done, to tick", but item 459's own close condition (`<P>/BACKLOG.md:3642`, Why deferred) is "this item stays open until that pass lands **and the new Word and PDF are attached to OXPD2-55**". The same STATUS says the OXPD2-55 attach was NOT done. So 459's text fix is complete, but the item is not closable by its own words until records attaches the new Word and PDF to OXPD2-55. Records should tick 459 only with (or after) that attach. Item 476 has no such clause (`BACKLOG.md:3784`: open "until lines 372, 1321 and 757 say what is built"): it is closable now.
2. **INFO (02:366, PDF).** The note has left the "Runs where" column (TESTED 3), but the column itself stays narrow: in the new PDF page 39 it holds only "Server", drawn as `S / er / ve / r` from x = 477 pt. That is the row's ordinary content and the same for other rows. The item allows the "moved out" option, so this is not a defect.
3. **INFO (02:1321).** "Its device tests on the M577 began on 2026-12-10" is relayed: item 482 (`BACKLOG.md:3834-3838`) records the device test sessions of 2026-12-10 but never names the M577. The M577 is the lab printer named across the backlog (80 lines, e.g. `:3328`, `:3335`), so the sentence is true by context, not by 482's own words.
4. **INFO (02:757, wording, not a defect).** The note is neither overstated nor understated against code (TESTED 1c). It leaves two aggravating facts to item 474, which it cites: the idle time slides on each use (`SV/Panel/PanelSessions.cs:99`), and there is no absolute lifetime (item 443). A POST also needs the form key, but a GET with the copied cookie returns it (`BACKLOG.md:3766`). "While the session lives" covers both of these.

No Blocker, no Major.

## TESTED (with result)
- **(1) The notes are true at 3eba0c4c (every cite opened).**
  - a. **T372 (02:372).** `PanelSessions.cs:15-16` "found by its id, which the panel's browser sends back as the cookie" and "32 random bytes, base64url, 43 characters"; `:126` `NewText` = `Base64Url.EncodeToString(RandomNumberGenerator.GetBytes(...))`, `:74` `NewText(32)`. `:33` `CookieName = "__Host-dspanel"`. `:30` `IdleTimeout = TimeSpan.FromMinutes(3)`. `:14` "in memory". `PanelRoutes.cs:59` `"; Path=/; Secure; HttpOnly; SameSite=Strict"`. Beyond the cites: all three places that set the cookie use the same attributes: `PanelRoutes.cs:136` (`:59`), `Oxpd1/PanelSignIn.cs:419` (`:222`), `Oxpd1/PanelPhoneSignIn.cs:826` (`:520`); sign-out `PanelRoutes.cs:618` clears it with Max-Age=0. "Host-only" is right by the `__Host-` prefix plus no Domain. TRUE.
  - b. **T1321 (02:1321).** `SV/README.md:33` "the target of a second home-screen button ... starts the phone sign-in by a one-time link". `PhoneLink.cs:13` "the phone is at Microsoft"; `:41-43` one number for the phone and two distinct decoys, ONE pick; `:61` `ChoiceCount = 3`. `ServerHost.cs:207` `MapPost(PanelPhoneSignInRoutes.EntryPath`; `:211-218` hub phone page, QR, script, state, match, cancel and both `PhoneLinkRoutes.Path`. `:208-210` are other routes, so the split cite is correct. Item 482 is open (`BACKLOG.md:3834`). TRUE (see Info 3).
  - c. **T757 (02:757), security wording.** `PhoneLink.cs:36-38` "live for LinkLife from its start and spent ONCE, by TrySpend (the phone's Sign in POST)"; `:52` `LinkBytes = 16`; `:70` `LinkLife = 5 min`. `PanelSessions.Find` (`:84-100`) is `TryGetValue(cookie)` and nothing else. Its only caller is `PanelRoutes.SessionOf` (`:699-722`), which parses the Cookie header alone. `LiveSessionAsync` (`:731-751`) then asks the broker for a token with the session's OWN stored `Handle` and `Device` (`:743`), never with a value of the request. No route compares the request's address or device with `session.Device`: the only `RemoteIpAddress` read in Server is `Oxpd1/SignInRoutes.cs:124`, which is not a panel route. The UIContextId header is checked for form only, on the scan and end routes. So "not bound to the device: found by its cookie value alone" is exact, not overstated. "Works from any client that reaches the host while the session lives" is the DERIVED reading of item 474 (`BACKLOG.md:3765`, the same words), attributed to it. It is not understated (Info 4). TRUE.
- **(2) Fix shape and close condition, as the items word them.**
  - 476 fix shape (`BACKLOG.md:3785`): 372 names the cookie and what it carries (the session id): MET. 1321 records the phone sign-in as built and under test: MET. 757 records the link as single-use and short-lived and the session as not device-bound (474): MET. Close (`:3784`): MET.
  - 459 fix shape (`:3643`): a `.` before " Read with section 12.6": MET. Row C3's note moved out of the narrow cell in the PDF build: MET (3). Close (`:3642`): NOT YET, the OXPD2-55 attach is owed (Finding 1).
- **(3) Line 366.**
  - Sorted bytes are equal, and the length is 2799 both before and after.
  - The 347 B span from `. **Superseded 2026-12-09 (owed item 453):**` to `line 1541).` is cut from after "| Server" and re-inserted after the one "Scan notifications". The rebuild equals the new line (program).
  - Cells: 7 before and 7 after. Cell 3 is "Responsibility" by the header (`02:362`). It now ends "...Scan notifications. **Superseded ...** ... (section 12.6; line 1541).", and the moved ". " gives the old sentence its stop. Cell 7 = "Server". The row reads correctly.
  - PDF (page 39 of 144; `pdftotext -layout` and `-bbox`): before, "Sup"/"453)" sat at x = 468 pt in "Runs where", wrapping 3-4 characters a line down to page 40. After, "notifications." is at x = 216-261 and "Superseded" at x = 263-309, and "453):" at x = 156: all in the Responsibility column. The layout text shows the note as whole lines there (page 39 layout lines 43-51). Runs where holds only "Server". The note has LEFT the narrow column.
- **(4) Line 502.** The stop sits after "(src/.../Action/README.md:9-10), section 12 of this document", which is the end of the 2026-12-09 C-375 note, and before the appended "Read with section 12.6 ...". The old line = the new line minus one "." at that anchor (anchor count 1). It is the right place: two sentences split at their join, inside the mermaid Note, with no `;`. Rendered: "of this document. Read with section 12.6" is found in the new PDF (layout and raw) and the new Word, and absent from before. The no-stop form is the reverse.
- **(5) Word and PDF match the `.md`.**
  - Probes (24 alnum: start, middle and end) of 366, 372, 757, 1321 and the entry, run against the new and old PDF (`-layout`, `-raw`) and `word/document.xml`:
    - New Word: 15 of 15 hit.
    - New PDF `-raw`: 14 of 15. The miss is 372 middle, where the probe crosses a wrapped path. Four other 372 middle phrases ("32 random bytes base64url", "host-only cookie __Host-dspanel", "Secure, HttpOnly and SameSite=Strict", "dropped after three idle minutes") hit in both layout and raw, and miss in before.
    - 366 misses in whole-page layout (the column interleave) but hits in raw and Word. Its junction "scan notifications superseded 2026-12-09" hits new, misses old; "Server superseded 2026-12-09 owed item 453" hits old (raw and Word) and misses new.
    - New-only probes miss in before, except the entry's generic end phrase.
  - Negative control (an absent sentence) misses all 6 sources. Positive control ("Statistics agent, Scan notifications") hits all 6.
  - Pages: 144 (before 141), as STATUS says.
- **(6) Nothing else changed.**
  - `diff pre-1211.md 02_architecture.md` shows changed lines 366, 372, 502, 757, 1321 and appended 1544-1545 only. Lines 1-1543 have the same count, and the line count is 1545 (ends LF).
  - Each insert = its kit fence text with `<WRITE-DATE>` = 2026-12-11, byte-equal. The old line = the new minus the text, at the kit's anchor (anchor count 1). TLOG = new 1544-1545.
  - Added bytes: non-ASCII 0. Seat, brief and person ids: 0; a planted control "X452 B3023" gives 2.
  - sha256: live `.md` f9397a8f...49fb9 (423065 B), `.docx` 6eda6712...5441, `.pdf` e97b58f6...8cd7. `pre-1211` `.md/.docx/.pdf` = Stamp S2 (2a7cb403 / e603e0d2 / eba777d4).
  - `find <P> -newer` the BRIEF copy shows only these 6 Design files in `<D>`. The others are other seats' STATUS files (X450, X451) and the x314 tmp files.

## NOT TESTED
- Visual layout of the PDF beyond text positions; the Word file's visual layout.
- Whether the deployed host is reachable from outside printer networks (item 474's UNMEASURED half).
- The seat's lane scripts themselves (judged by their outputs, re-measured here).

## HOW
- `shasum -a 256`, `wc -lc`, `diff`, `ls -laT`, `find -newer`.
- `gh api -X GET` (commits/main, tarball), with GH_CONFIG_DIR passed by path.
- `/usr/bin/grep -rn` over the tarball's `src`; `sed -n` and `cat -n` on the source.
- `python3 -I` programs: byte move, frozen-text equality, anchors, ASCII and id scan with a control, and probes with positive and negative controls.
- `pdfinfo`, `pdftotext -layout/-raw/-bbox -f 39 -l 40`, `unzip -p word/document.xml`.
- No `cd`, no git write, no credentials opened; nothing written but this file. Scratch: `/private/tmp/claude-501/s/381380364079/scratchpad/b3025/`.

VERDICT B3025: GO WITH FINDINGS
