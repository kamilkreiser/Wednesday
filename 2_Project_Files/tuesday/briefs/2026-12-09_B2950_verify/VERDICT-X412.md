# VERDICT B2950 on seat X412 (kit B2947A, OXPd design docs 02 and 05, BACKLOG 452 and 453, documents tier), round 1

Gate: read-only, Opus. Reads 21:44:54 to 21:47:47 AEDT 2026-12-09 (`date`). `<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`, `<D>` = `<P>/1_Project_Definition/Design`, `<lane>` = `<P>/.tools/b2947a-x412`. GitHub: GET only, `GH_CONFIG_DIR` set, repo named in every call. Main by GET at 21:46:01 = `da93e8ed1006a14add7dde3c42b2ad1ced307a2c` (not moved; judged against it, with 3ab03792 also read for L366's dated quote). Scratch: `/private/tmp/claude-501/s/220645426969/scratchpad/g/`.

## FOUND

1. **MINOR (kit text, frozen; the seat disclosed it): 02:502 now reads as a run-on.** The appended L502 begins " Read with section 12.6 ..." straight after "... section 12 of this document", with no full stop (`<D>/02_architecture.md:502`; instrument: `awk 'NR==502'`). This is inside the mermaid `Note` (fence `:493` to `:533`), where `;` is not allowed. A `.` or `,` would have been safe there. The words are true (TESTED 3), and there is no backtick or `;` in the added bytes. The seat named it in FOR RECORDS (STATUS `:275`). A later pass can add a stop. Not a blocker.
2. **INFO: row C3's note sits in the 02 PDF's narrowest column.** It wraps a few characters per line over pages 39 and 40. Whole-page `pdftotext -layout` therefore finds 0 of L366's 3 probes. Default `pdftotext` and `word/document.xml` find 3 of 3 (negative control 0). The text is present, as the seat said (DEVIATIONS 3, STATUS `:269`). The layout was not judged visually.
3. **INFO: seat DEVIATIONS 1 and 2.**
   - One Step 0 command used `cd /`.
   - A WORKING line said "built" after a failed first run, and the next line corrects it (STATUS `:5-7`).
   - Neither touched a record. The final files are what the kit requires (TESTED 1-2).
4. **INFO: L366's "as on main `3ab03792`" is true at both commits.** At 3ab03792, `ServerHost.cs:202-203` are the same two `MapPost` lines, with `Accessor` 0 and `MapPost` 17. Stamp C1's ruling that this is a dated quote holds.

## TESTED (with result)

- **(1) Hashes: PASS.**
  - Live sha256 (`shasum -a 256`) equals STATUS "after" (`:186-190`, `:243`) for all 6 files:
    - 02 md `2a7cb403..67ec`, docx `e603e0d2..9459`, pdf `eba777d4..2c05`
    - 05 md `a9f8f5df..9899`, pdf `fb07317d..13f9`
    - BACKLOG `73469a7a..6fb3`
  - `before/` (6) and the 5 `pre-1209c`/`pre-1209b` copies equal the STATUS "before" values, which equal Stamp S2 (fe98e3c8, 7051fc60, a78f5ecb, 097ef879, e36e94a4, 0224471a).
  - `render/` and `work/` copies equal the live files.
  - Design folder by mtime (`ls -laT -t`): the only files newer than 20:41:54 are the seat's 10 files, all at 21:39:47.
  - `find <P> -newer gate/owned_x412.txt` outside the lane gives:
    - the seat's 10 Design files, BACKLOG and its STATUS;
    - otherwise only X408's lane and STATUS, and X408's Azure profile folder (names listed, nothing opened).
  - No `*.tmp` is left behind.
  - The BRIEF copy `cmp`-equals the stamped kit.
  - The lane tool shas equal S6 for all 8 files.
  - `diff render_x410.py render_x412.py` shows only line 22, docx02.py's last argument, as the kit says.
- **(2) Diffs: PASS** (`q2.py`, THE TEXTS parsed from the stamped kit, `<WRITE-DATE>` = 2026-12-09).
  - 02 went from 1541 to 1543 lines, with changed lines among 1..1541 exactly [366, 502, 881, 1466, 1474].
    - 1542 is empty, and 1543 = L1543.
    - 502, 881, 1466 and 1474: old is a prefix of new, and added = L502, L881, L1466, L1466.
    - 366 = old minus ` Server |` plus L366.
  - 05 went from 314 to 316 lines, with the only changed line [259].
    - :259 is old with its one ` | **Superseded 2026-12-09 (C-85):**` losing ` |`, plus ` |` at the end.
    - 315 is empty, and 316 = L316.
  - BACKLOG went from 3625 to 3627 lines. The whole file equals `before/` with:
    - `- [ ]` changed to `- [x]` at 3561 and 3569;
    - CLOSED-452 inserted after old 3568 (new 3569);
    - CLOSED-453 inserted after old 3576 (new 3578).
  - Item 454 follows at 3579, unchanged.
  - Negative controls, both FAIL as required: a byte cut at 02:15 gives [15, ...], and a mutated CLOSED-453 makes the BACKLOG compare unequal.
- **(3) Facts true at main by GET: PASS.**
  - Files opened at da93e8ed:
    - `src/Datasec.Suite.Server/ServerHost.cs:202` `app.MapPost(Oxpd1AgentRoute.Path, Oxpd1AgentRoute.HandleAsync);`
    - `:203` `app.MapPost(Oxpd1ActionRoute.Path, ...)`
    - `Oxpd1/AgentRoute.cs:26` `"/oxpd1/agents/authentication"`
    - `Oxpd1/ActionRoute.cs:9` "The route of the OXPd 1.9 action agent", `:25` `"/oxpd1/agents/action"`
    - `src/Datasec.Suite.Adapters.Oxpd1.Agents/Accessories/Oxpd1CheckedAccessoriesEndpoint.cs:90` `public sealed class Oxpd1CheckedAccessoriesEndpoint`
    - `src/Datasec.Suite.Adapters.Oxpd1/Oxpd1Context.cs:147`, `:152` `HidOpen`/`HidStartReading`
  - The accessories endpoint is not wired:
    - All 46 `src/Datasec.Suite.Server/*.cs` files were GET'd (tree 1198 blobs, truncated false).
    - Counts across them: `Oxpd1CheckedAccessoriesEndpoint` 0, `Oxpd1CardReportHandler` 0, `Agents.Accessories` 0, `IOxpd1AccessoriesCallbackHandler` 0, `HidOpen|HidStartReading|Oxpd1ContextCall` 0.
    - `Accessor` occurs once, in an ActionRoute.cs comment ("no accessory").
    - Positive controls: `Oxpd1AgentRoute` 9, `Oxpd1ActionRoute` 2, `MapPost` 20.
    - The files holding endpoint registrations (`Map*`) are ServerHost.cs and 3 Panel route files, none for accessories.
    - Code search (GET) for `Oxpd1CheckedAccessoriesEndpoint`: 4 hits, only `AG/Accessories/` and its tests. Control `Oxpd1ActionRoute`: 3 hits, including ServerHost.cs.
  - Inside 02:
    - `### 12.6` is at `:1529` and describes the endpoint, decoder, handler and client calls.
    - `:1541` scopes "not built" and "no card handler exists" to the Action route, naming 502, 881, 1466 and 1474.
    - 12.2 (`:1490-1500`) does not list HidOpen, HidStartReading or accessories: count 0, control 8. So L881's "(section 12.2 does not list them)" is true.
    - L1543's "no line above this entry was added or removed" holds.
  - 02:502 is inside the mermaid block, with no backtick or `;` added.
- **(4) Renders: PASS.**
  - `pdfinfo`: 02 141 pages, 05 19 pages, = STATUS.
  - 02 `word/document.xml` text and `pdftotext` (default) carry 3/3 probes each of L366, L502, L881, L1466 and L1543. Whole-page layout finds L1543 3/3 and L366 0/3 (Finding 2).
  - 05 PDF: L316 3/3, and the 259 note [2, 1, 2]. Its `pre-1209b` PDF has the note at 0 (control 1).
  - Negative control (an absent sentence) is 0 in all 4 texts. Positive control (the 12.6 heading) is 1 in all 3 02 texts.
  - Pandoc of live 05 (`-f markdown-smart`):
    - the WP0.4 row is 1 row of 2 `td`, and its last cell holds `Superseded 2026-12-09 (C-85)` and `inputs.sha256`;
    - `contracts/oxpd1/inputs.sha256` is 1 in live and 0 in `before/`.
  - Pandoc of live 02 (`-f gfm`): 34 tables and 497 rows. Row C3 is one row of 7 cells, and its last cell holds `owed item 453`.
- **(5) Added bytes: PASS** (`q45.py`). The 10 added spans (2223 B: 02 ×6, 05 ×2, BACKLOG ×2) hold:
  - non-ASCII 0;
  - `[XxRr]4\d\d|[Bb]2\d{3}` 0;
  - the name or role pattern `(?<![A-Za-z])(Kam|Kamil|Kreiser|weekday seats|Claude|Opus|drafter|seat)(?![a-z])` 0.
  - Controls fire: "X412 R445 B2947" gives 3 hits, `_by_Kam_` gives `Kam`, and an arrow gives non-ASCII 3.
- **(6) BACKLOG and FOR RECORDS: PASS.**
  - The Closed lines carry 24026, 24027 and comment 41803. This equals STATUS `:221` and `logs/jira.json`. The rest is the kit's frozen text, byte-equal, so nothing was typed.
  - The comment text in `jira.json` equals COMMENT filled from the live docx and pdf size and sha256. Its sha256 is `669abf44..04e`, which equals STATUS `:225`.
  - Request log file names show 10 GETs and 3 POSTs (2 `attachments`, 1 `comment`), with no create and no retry.
  - FOR RECORDS (STATUS `:273-281`) is correct: Q2 held, 502 run-on, C3 column, 05 note, OXPD2-55 ids and Q3 (a), BACKLOG 454 and 451. It is complete for this change.
- **Stamp of kit B2947A (Tuesday's), judged: holds.**
  - S1 C1 main moved: re-read true at da93e8ed. C2 and C3 applied.
  - S2: hashes equal `before/` and the `pre-` copies.
  - S4: Q1-Q3 = a, as applied.
  - S6: shas equal.
  - S7: the seat started at 21:34:43, before 22:30.
  - S8 WRITE: only 2 uploads and 1 comment, by the seat's log.

## NOT TESTED

- Jira, of any kind (no call made). Attachments 24026 and 24027 and comment 41803 rest on the seat's read-back in STATUS and `<lane>/logs/`.
- S3 panes at 21:33 and 21:34 (past state).
- Docx and PDF visual layout beyond text presence.
- Contents of `_quarantine/` and the Jira script body (not needed for the questions).

## HOW

- Files and hashes: `shasum -a 256`, `ls -laT -t`, `find -newer <lane>/gate/owned_x412.txt`, `cmp`, `diff`.
- Scripts run by `python3 -I`, each with negative controls:
  - `q2.py`: diffs and BACKLOG reconstruction from THE TEXTS and `jira.json`.
  - `q2b.py`: comment equality.
  - `q45.py`: probes, pandoc rows and added-byte scans.
- Render text: `pdfinfo`, `pdftotext` (`-layout` and default), `unzip -p word/document.xml`, `pandoc -f gfm` and `-f markdown-smart`.
- GitHub (GET only):
  - `gh api -X GET repos/datasecau/OXPd_2/{commits/main, git/trees/da93e8ed...?recursive=1}`;
  - `contents/<path>?ref=da93e8ed...` (raw: the 46 Server `.cs` files, AgentRoute.cs, Oxpd1CheckedAccessoriesEndpoint.cs, Oxpd1Context.cs);
  - `contents/src/Datasec.Suite.Server/ServerHost.cs?ref=3ab03792...`;
  - `search/code?q=<name> repo:datasecau/OXPd_2`.
- No write outside this file. No build, push, Jira call, GitHub write or comment, or message. Nothing under `4_Credentials` or `3_Access_Keys` was opened; the gh config dir was used by `gh` only.

GATE B2950-X412: GO WITH FINDINGS
