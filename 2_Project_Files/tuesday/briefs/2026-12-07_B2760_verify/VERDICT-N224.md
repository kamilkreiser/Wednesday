# VERDICT B2760 - N224 (G1 gate, round 1 of 2): NexusAI b2753b/feedback-page-address-text, RD-1083

Gate: Opus 5.5, read-only, commissioned by Tuesday s468, Mon 2026-12-07.
Subject: a7c9ec48699d4780e8781f0e446732ca87a98c07..9798e46a17d5b3e0bdf8d85db40217d823406619, datasecau/Reporting_Dashboard_Au.

## Verdict
The branch does what RD-1083 asks. Create now refuses a page_url that is not text on every path that reaches the handler, before triage or storage. The detail view no longer throws on such a value, so the four fields always hold the selected item's values; string addresses render byte-for-byte as at BASE. There are no Blocker, Major or Minor findings. Four Info items are listed below, and the seat's C-3 (`created_by`) is CONFIRMED as a separate defect for a later ticket.

## Findings
- **Info I-1** (`backend/routes/feedback.js:198`, the C-3 neighbour): `created_by` is still stored as sent (`:258` at HEAD; the STATUS cites `:254`, which is the BASE line). `feedback-admin.js:91-92` interpolates it in a template literal after `selectedId` is set (`:86`) and before the four fields (`:138-141`). Who is hurt: an admin who opens such an item and then presses Save writes the previous item's status, priority, clarity and notes onto this item. How I know: a server probe stored `created_by` `{"toString":1,"valueOf":2}` with 201 (probe-server.out, last line). A showDetail probe at both BASE and HEAD threw `TypeError: Cannot convert object to primitive value`, and the fields stayed at `PREV,PREV,PREV,PREV`; the `{}` and string controls do not throw (probe-showDetail.out). C-3 is CONFIRMED. It is not a fault of this branch.
- **Info I-2** (behaviour change, ordered by the kit): a JSON `page_url` of `false` or `0` was accepted at BASE with 201 and stored as null. It is now refused with 400. The only in-repo sender is `static/js/feedback-widget.js:322/:329`, which sends `window.location.href`, a string. No legitimate caller loses anything.
- **Info I-3** (coverage): T1 does not drive the urlencoded path. `server.js:1461` uses `express.urlencoded({ extended: true })`, so `page_url[a]=1` arrives as an object. P1 refuses it, as my plain-node probe showed: nested object 400, array 400, string control 201. That cell is not in the suite.
- **Info I-4** (not ordered, disclosed as D-1): T1 runs under the existing `__tests__/helpers/rd395-jsdom-factory-env.js` rather than a plain jsdom require. That helper is unchanged on the branch (`git diff --stat` of `__tests__/helpers` is empty), CI runs node 24 (`build.yml:29`), and global `fetch` is used as rd801 uses it. No harm found.

## Answers
1. **Create refusal: YES.** The one create route is `router.post('/')` (`feedback.js:166`), mounted once at `server.js:22490`. The only other writer of feedbackItems is the server's own AI-audit item (`server.js:220`, a literal string). PATCH, coordinator-action and triage never write page_url. The JSON, urlencoded-extended and trailing-slash paths are all refused with 400 and nothing stored (probe). Multipart cannot carry a non-string, because busboy fields are strings, last wins (`feedbackAttachments.js:317-318`). The check at `:198` runs before attachment validation (`:210`), triage (`:248`) and storage (`:278-280`). In multipart, `bail` drops the temp files.
2. **Detail view: YES for page_url.** At HEAD, lines 97-102: the object with non-callable toString and valueOf, `{}`, 42, true and an array each read `Page: (not a text address)` with 0 links, no throw, and the fields `open,high,clear,n7`. At BASE the object threw with the fields at PREV (the control fires). `pageIsWeb`'s `String()` call (`:95`) is inside a try. A stale value can still reach Save only through `created_by` (I-1/C-3). No other field in showDetail takes an unchecked client value: title and description are `String()`-coerced on create, and type is allow-listed.
3. **String addresses: unchanged.** The probe compared BASE and HEAD byte-for-byte for https, a path, `javascript:`, `"><b>x`, `''` and null: all the same. Only non-string values change (I-2).
4. **Each new test can fail, by assertion and not by time-out or load error.** The raw jest JSON shows the following. a1-redfirst failed exactly S1 (`:99` toEqual), S2 (`:107`), D1 (`:207`) and D2 (`:207`). M1 failed exactly S1 and S2 (`:99`, `:107`). M2 failed D1 and D2 (`:207`; the diff is the throw and the link). M3 failed D1 and D2 (`:207`, a 1-line text diff). There were 0 runtime-error suites and 0 pending. All 28 judge lines PASS, and each judge checks "no cell skipped" plus the exact failing set. K1-K3 are controls, by design green at BASE. a3-green: 24 suites, 277/277.
5. **Counts: YES.** Both raw logs read `Test Suites: 459 passed, 459 total`, `Tests: 7064 passed, 7064 total`, and `VERDICT: PASS — 7064/7064 tests passed across 459 suites (jest exit 0)`: linux-update.log:27970 and plain.log:27519. Plain has 459 PASS lines and 0 FAIL, and T1 is at :17815. The counts file at HEAD reads 7064/459, which is BASE 7057/458 plus 7 and 1, and T1 has exactly 7 cells. The diff has 4 paths, and none is an existing test, so no existing test was changed or skipped. CodeQL `cq.out:13`: RESULT rc 0, NEW high+ 0.
6. **Unordered diff content:** only the comments and the test harness environment (I-4). Nothing in product code goes beyond P1 and P2.
7. **PRIOR WORK: TRUE as far as I read it.** The diff keeps PR 301's `pageIsWeb` byte-for-byte, and the rd1081, rd801 and feedback-attachments neighbours are green in a3. C-3 is CONFIRMED at source and by probe (I-1).

## FOUND / TESTED / HOW
- Re-measured by GitHub GET (NexusAI GH_CONFIG_DIR): main = a7c9ec48 (it has NOT moved); compare: ahead 1, behind 0, merge base a7c9ec48, head 9798e46a. Four files with the blobs aa4356e1, 8628d316, 0ea34755 and 43ceda55, matching the commission and the STATUS.
- Code read with `git show`/`git grep` in the seat's clone `.tools/b2753b/clone`.
- Probes (plain node, not jest), scripts in `fleet/state/g2760/`:
  - `probe.js`: lifts showDetail from the BASE and HEAD bytes against jsdom (`probe-showDetail.out`).
  - `sprobe.js`: the HEAD router behind server.js-shaped global json and urlencoded parsers, DATA_DIR in scratch (`probe-server.out`). The seat's `wt` stayed at porcelain 0 after the run.
  - `fails.py`: parses the raw jest JSON.
- NOT RUN: the whole suite, any jest, CodeQL, gitleaks, a real browser, and hosted CI.

GATE B2760-N224: GO WITH FINDINGS
