STARTABLE: yes — kit B2591A (seat R403) comments on the EXISTING ticket RD-1014 (no create), with W2 on RD-1064 gated on C296; launch only once seat R402's pane %1379 is closed (it was open at 21:45, waiting on M's build).

# B2591A DRAFTER REPORT (lane A, seat R403), drafter clocks from `date`: 21:31:06 to 21:45:33 AEDT, 2026-12-04

## BLUF
- **The defect already has a ticket: RD-1014.** It is To Do, Medium. Its summary: "Values from outside are still written into the page as HTML or into quote-unsafe attributes after RD-861: ... printer host names in data-arg". It is the follow-up that RD-861's landing comment (41403) proposes for "the host name in the data-arg of the printer rows".
  - The three printer rows RD-1014 names are now on escapeAttrValue (index.js 5795, 7463, 7485, fixed by PR 274).
  - The two F1 rows, 8025 and 8058, are NOT on its list. RD-1014's census rule excludes any value "inside escapeHtml or escapeAttrValue", so that program could never find them.
  - So, as the commission asks, the kit **comments the evidence on RD-1014 (W1) and creates nothing**. Lane B's `[RD KEY]` is **RD-1014**: the kit has the seat write `F1 KEY: RD-1014` in STATUS.
- **W2** is one comment on RD-1064 holding F2, F3 and F4 as notes, plus a pointer to W1.
  - At drafting, C296 was NOT on RD-1064: 1 comment, 41721 = C295. The `LAND-296-1064-04DEC` search reads 0.
  - THE W2 CHECK gates W2 on C296 being posted and holding the two sentences F3 and F4 cite. It also checks that C296 holds `undefined` 0 times, because F2's note says the landing note does not mention it.
- **The census finds one more site of the same defect, outside the escapeHtml name:** `static/js/feedback-admin.js:91`.
  - It writes `esc(item.page_url)` into an `href`. `esc` (line 34) has the same body as index.js escapeHtml.
  - Any signed-in user can write the value: POST /api/feedback stores page_url as sent (routes/feedback.js 251), and the route is mounted after requireAuth (server.js 2908, then 22466).
  - The probe confirms that a quote adds an attribute.
  - W1 **names it only**. Whether it is fixed is Q-3.

## Kit
- `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2591A_SEAT-R403_nexusai-f1-attr-host-records.md`
  - 37509 bytes (`wc -c`).
  - 9 four-underscore lines: 8 slots and the last line.
  - Sidecar `.measured`: 37 claims, 37 measured. `stamp_check.py` rc=0.
- **The seat's reading total is about 65 kB**:
  - the kit, 37.5;
  - the VERDICT, 11.7 (lines named, not the whole file);
  - lib.py, 7.7;
  - post.py, the named line ranges only: about 8 of its 15.3.
- The 6 texts are in the kit byte for byte: `cmp` of the kit's labelled lines against `texts.txt` is equal.

## Site census (frame, instrument, controls)
- **Instrument:** `census.py <file> <fn>` (scratch). Each `fn(` on one physical line is classed by the text before it on that line:
  - ATTR when an attribute opener (`name="` or `name='`) is still open;
  - TEXT when it is closed, or when a tag precedes the call;
  - NOHTML otherwise, read by hand.
- **Cross-line variant:** `census_ml.py` reads 4 lines back.
- **Controls (all fired as expected):**
  - planted `'<tr data-arg="' + escapeHtml(x) + '">'` -> ATTR-dq;
  - `<td title="${escapeHtml(x)}">` -> ATTR-dq;
  - `<b title='${escapeHtml(x)}'>` -> ATTR-sq;
  - `<td>${escapeHtml(x)}</td>` and `'<a href="#">' + escapeHtml(n)` -> TEXT.
- **Frame:** the files under `static/` and `backend/` at main `b3305881`, which is PR 296's merge commit. That is 139 files fetched by `gh api -X GET`, each `git hash-object` equal to its tree entry (139 of 139). Vendor files are excluded. The repo has no server template engine: no `.ejs`, `.hbs` or `.pug` in a tree of 1179 entries.

| file | escaper, quote-safe? | calls | inside an attribute | defect |
|---|---|---|---|---|
| static/js/index.js | escapeHtml:113, NO | 148 on 141 lines | **8025, 8058** (4-line pass: the same 2) | **2** |
| static/js/first-run-setup.js | escapeHtml:2946, yes | 77 | 1468 (single-quoted), 1965, 3341 x2, 3345, 3348, 3656 | 0 |
| static/js/settings.js | escapeHtml:2430, yes | 42 | 2079, 3119 x4, 3122 x2 | 0 |
| backend/bootPreflight.js | escapeHtml:180, yes | 5 | 219 | 0 |
| admin.js, chart-details.js, riskAlertScheduler.js | yes | 11, 3, 2 | 0 | 0 |
| static/*.html (14 files) | none | 0 (control: index.js 141 lines) | 0 | 0 |
| static/js/feedback-admin.js (`esc`, outside the name frame) | esc:34, NO | 7 | **91** (href) | **1** |

- **Result:** 17 escapeHtml-in-attribute sites in all. 2 carry the defect, both named by the gate. 15 are safe because their file's escapeHtml escapes both quote characters.
- **The extra site** outside the name frame is feedback-admin.js:91.
- **The 10 index.js NOHTML calls**, read by hand, are all text: 113, 144, 2258, 3603, 5370/5371 (titleSuffix, only ever in `metric-label` text), 6265 (safeName, in span text), and 9337, 9343, 9349.
- **Related helpers checked, none in an attribute:** `escMaybe` (index.js 6361): 5 calls, all TEXT. `_aoaiEscape` (first-run-setup.js 413) is quote-safe.
- **Probe** (`probe_sites.out`, Node v26.13.0, jsdom read-only from `.tools/b2578/clone`). The host `x" data-csp-prevent="1" data-probe="1`:
  - adds 2 attributes at 8025 and at 8058, and data-arg reads `x`;
  - with `MFP-01`, adds none;
  - with escapeAttrValue in place of escapeHtml, adds none and keeps the whole host;
  - with a duplicate `data-csp-fn` in the host, the duplicate is dropped and the row keeps `openPrinterDetailModal`;
  - in fb91, a quoted address adds `data-probe`.

## Who writes the host name (severity)
DERIVED by reading, with every pointer MEASURED (E12, E13, E27-E32):
- **The two rows read the host name from the data:**
  - GET /api/database (server.js 14435): printer logs from the configured Log Analytics or database source;
  - GET /api/supplies (21893): the supply telemetry table.
- **Nothing in the app writes those rows.** A path grep over server.js's 62 POST, PUT and PATCH routes finds none that stores a printer log or a supply row. The 4 path matches are sign-in, sign-out, the Log Analytics setup and a query. `backend/routes/*.js` hold 0 `hostname` or `Printer_Host_Name` strings.
- **An administrator chooses the source:** `requireAdminFor` on POST /api/data-sources (15872/15875) and on POST /api/setup/log-analytics (14888/14890).
- **So the writer is whatever fills the printer log tables, outside the app.** That is UNMEASURED.
- **CSP_STRICT is on by default** (849), with `script-src-attr 'none'` (978). An injected attribute cannot replace data-csp-fn (first wins, probed). It can add data-csp-prevent, data-csp-stop or data-arg-N (csp-helpers.js 72-89).
- **Minor**, as the review graded it, stands.

## D-decisions (drafter's)
- **D-1:** a comment on RD-1014, not a create. The commission says to comment if a ticket exists.
- **D-2:** no sha in any text. The merge commit is named as "the merge commit of pull request 296", per ANSWER-1 of B2589B. So no slot is filled at run time, and the texts are posted exactly as scanned.
- **D-3:** W2 depends on W1, so that its item (4) ("recorded there") is true when it is posted.
- **D-4:** the texts say "the independent review", because scan1947 fires on `gate`.
- **D-5:** the seat copies the drafter's `pointers.tsv`, `census.py`, `census_ml.py` and `probe_sites.js` and checks each sha256 prefix, instead of the kit inlining 41 rows. This is a size choice.

## Q-questions for Tuesday (each with a default)
- **Q-1. Is RD-1014 the ticket to comment on (W1), with no create?**
  - Default and recommendation: YES. Its summary names printer host names in data-arg and quote-unsafe attributes.
  - Lane B's `[RD KEY]` = RD-1014. RD-1014 stays To Do after lane B lands: it has other open parts (the first-run lines, now RD-1070 and others). Lane B's records note should be a partial landing on RD-1014, as PRs 268, 274 and 281 were.
- **Q-2. Timing.**
  - Default: launch after seat R402's READY, so that C296 is on RD-1064 and W2's gate can pass in the same run. Otherwise W2 HOLDS cleanly and a later pass is needed.
  - Never beside R402 or R399 (REFUSE 6).
- **Q-3. The feedback-admin.js:91 href.** Same quote defect, under a different function name. Any signed-in user writes the value.
  - Default: named in W1 only, not in lane B's closed list. An href also needs a scheme check (`javascript:`), which is a different fix.
  - Recommend a separate ticket in a later records pass.
  - **Reconcile with lane B:** that drafter may or may not have found this site. If its closed list includes it, W1's sentence "named here only" and the P2 sentence "not decided by this note" stay true. If Tuesday wants it fixed under RD-1014 in lane B, W1's text is still accurate.
- **Q-4. Severity.** Default: Minor, as the review graded it. The kit adds no new grade.
- **Q-5. Slots.** Defaults:
  - JIRA WRITE;
  - COMMENT-1014 POST;
  - COMMENT-1064 POST;
  - Hard stop at the stamp clock + 75 minutes.

## Chain inputs (rule 4)

| step | inputs | produced by |
|---|---|---|
| 0 | the stamped kit; the source scanners `session-tools/b1375/scanlib1114.py` (1 Laptop-DEV line) and `.tools/b2529c/scan1947.py` | exist at BASE (shas measured) |
| 1 | `pulls/296` and `commits/main` (GET); raw files at M (GET); `pointers.tsv`, census and probe copies from the drafter's folder; the jsdom clone | GET; the drafter's folder (exists); `.tools/b2578/clone` (exists) |
| 2 | `terms.txt`, `search.out` (the drafter's) | the drafter's folder |
| 3 | the Step-0 kit copy and the scanner copies | Step 0 |
| 4 | the payloads and the helper | Step 3 and the seat's own helper |
| 5 | the snapshots | Step 4 |

## UNMEASURED
- **Browser and code behaviour:**
  - a real browser with the dashboard's CSP;
  - what `openPrinterDetailModal` does with a shortened host name;
  - whether any printer log or supply source can carry a quote;
  - the deployed CSP_STRICT value;
  - whether the page's client-side import (processImport, 8282) is stored anywhere.
- **The seat's own helper and selftest:** the drafter wrote no helper and ran no FakeJira selftest. The kit's REFUSE and W2 CHECK items have never been run on a real STATUS.
- **No jest run** (none is needed: there is no code change).
- **The census frame:** only the names `escapeHtml` and `esc`, plus the two named helpers. A raw `${x}` inside an attribute is RD-1014's general class and was not re-censused.

## Outside-the-fences disclosure
- **Reads only:**
  - Jira GETs via the drafter's `rd.py` (the project `.env`, read in-process; no token printed);
  - `gh api -X GET` under the NexusAI `GH_CONFIG_DIR`;
  - `tmux list-panes`;
  - `df`.
- **Node:** it ran with a read-only `require` of jsdom from NexusAI's `.tools/b2578/clone/node_modules`, as gate B2590 did.
- **Writes:**
  - the kit, its `.measured` sidecar and this report;
  - scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s386/d2591A/`.
- **Nothing else:** no git verb in the NexusAI checkout, no Jira, GitHub or mail write, and no card read.
- **One command was refused by the no-rm hook:** a scratch `rm` in a compound call. The whole call did not run, and nothing was deleted.
