# GATE B2597 (G1, round 1 of 2): NexusAI PR 297, seat N220, kit B2591B, RD-1014. NOT YET LANDED

Reviewer: read-only G1 gate (Opus 5.5). Clocks from `date`: started Fri 4 Dec 2026 23:03:30 AEDT, heads read 23:03:41, last check-run read 23:07:32 AEDT.

The form is commission B2597, using the method, fences and VERDICT shape of B2590 (its commission and VERDICT read whole). I read kit B2591B by sections (header, FOUND 1-15, THE PROPERTY, THE DESIGN with the closed list, mutants and frozen table) and the seat STATUS by section (BLUF, Verify, CodeQL, Push, Candidates, FOR RECORDS, READY, ADDENDA, NOT TESTED, Corrections, last line).

What I wrote:
- this folder;
- the scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s388/g2597/`: a clone of the seat's clone (`.tools/b2591/clone`) checked out at 877ae78c, per-SHA trees under `trees/` (head, base, mut/M1-M8), the tools (`shim.js` copied from gate B2590, the frozen `attrscan2591.py` copied, my own `wide_scan.py`, `mutate.py`, `probe.js`, `click.js`, `probe_render.js`) and their outputs.

What I did in NexusAI: git read verbs only (`cat-file`, and a `git clone` that reads the seat's clone), and a read-only `require` of jsdom, expect and jest-mock from `.tools/b2591/clone/node_modules`. No jest, no lock, no GitHub, Jira, mail or board write, nothing deleted. GitHub reads were GETs under the NexusAI `GH_CONFIG_DIR`.

Runner: gate B2590's plain-node `shim.js` over jsdom, Node v26.13.0. It is not jest.

## Heads (GET, 23:03:41; re-read 23:07:10)
- PR 297: `open`, merged `false`, mergeable_state `blocked` then `unstable` (a check still running). Head `877ae78c30b47807d7f96614b680b8223450b080`, base `b33058810396feeea18d36ce74198a893775a315`, branch `b2591/attribute-values-one-attribute`, 2 commits, +178 -6, 4 files.
- main = `b3305881`, unmoved.
- Commits: A = `5e764f26`, parent b3305881; K = `877ae78c`, parent A. Both author and committer `88359143+kamilDatasec@users.noreply.github.com`.
- Blobs at head: `index.js` `a458c19c`, `feedback-admin.js` `49a2e31c`, test `ac069daa`. All three equal the kit's FOUND 7 and 8.
- `git diff --numstat b3305881 877ae78c`: test `171 0`, counts `3 3`, `feedback-admin.js` `2 1`, `index.js` `2 2`.
- **Checks on the head (23:07:32):** CodeQL success ("No new alerts in code changed by this pull request"; it read `neutral` at 23:03:41 before the analyses finished); Analyze (javascript-typescript), (actions), (python) success; scan success; audit-production-deps success (2 runs); **build `in_progress`**. File: `pr297-checks-last.json` (and `pr297-checks.json`, the first read).

## The six questions

**(1) One attribute at each of the three sites: PASS.**
- Probe `probe.js` lifts the shipped `renderPrinterStatusConsumables`, `renderDrumStatus` (with `escapeHtml`, `escapeAttrValue`) and `showDetail` (with `esc`, `escAttr`) from each tree, collaborators stubbed, and writes 22 values: `"`, `'`, `<`, `>`, `&` alone and inside text; three break-outs (`x" data-g2597="1`, `x' data-g2597='1`, `x" onmouseover="g()" y="`); `"><img src=x data-g2597>`; entity-shaped text `a&amp;b`, `a&quot;b`, `a&#039;b`, `a&lt;b`; `Floor 2 & 3`; a no-break space; markup; `event`; and empty.
- HEAD: 0 bad of 22 at each site. Attribute names stay exactly `class,data-arg,data-csp-action,data-csp-fn` (rows) and `href,target` (link), `getAttribute` reads each value back exactly, 0 added elements. The empty page address renders no link (the `item.page_url ?` guard), as at BASE.
- BASE (red control): 5 bad of 22 at each site (every value holding `"`). Example: `x" onmouseover="g()" y="` adds `onmouseover` and `y`.
- File: `q1-probe-head-vs-base.txt`.
- NOT tested: a real browser, real Linux, a live feed.

**(2) The helpers and the round trip: PASS.**
- `escapeAttrValue` (index.js 143) is `escapeHtml(text).replace(/"/g, '&quot;').replace(/'/g, '&#039;')`. `escapeHtml` (113) serializes a text node, which escapes `&`, `<`, `>` and U+00A0 and leaves both quotes. Inside a double-quoted attribute the HTML tokenizer (one algorithm in every current browser, WHATWG) stops only at `"` and decodes only `&` references. Both are escaped, and the quote replacement runs after `&` is escaped, so nothing is double-escaped or left raw. This is DERIVED from source and the spec, checked in jsdom, not in a browser.
- `escAttr` (feedback-admin.js 35) is the same body over `esc`. For `href`: `"` becomes `&quot;`, `&` becomes `&amp;`. K4's `/index.html?view=fleet&tab=2` reads back exactly. It does not check the scheme: `javascript:` still reaches the href (C-1, outside this PR by the kit).
- **Round trip through the real dispatcher:** `click.js` runs the shipped `csp-helpers.js` in jsdom, builds the drum row with the tree's `renderDrumStatus`, clicks its first cell, and captures what `openPrinterDetailModal` receives. At HEAD 7 of 7 values arrive exactly, including `Floor 2 & 3`, `a&amp;b`, `O'Hughes`, `<b>x</b>`, a no-break space and `x" data-csp-fn="g2597" data-arg-2="1`. At BASE the last one arrives as `x` (control). `collectArgs` is `getAttribute`, which decodes the entities, so a host name with `&` round-trips. `openPrinterDetailModal` then uses it as `escapeHtml(hostname)` text and `encodeURIComponent(hostname)` in the URL (read). File: `q2-click-roundtrip.txt`.

**(3) Census: 0 other site through `escapeHtml`/`esc` in the two files. One finding outside the frame (F1).**
- Frame A: the kit's frozen `attrscan2591.py` (sha256 `7773cafa...`, equal to the kit). One physical line; the last `name=` + quote before each call, open when the quote does not recur. At HEAD: `escapeHtml calls=146 attr-hits=0`, `esc calls=7 attr-hits=0`. Positive controls: `escapeAttrValue calls=13 attr-hits=12`, `escAttr calls=2 attr-hits=1`, `--plant` `CONTROLS PASS`, and at BASE `escapeHtml attr-hits=2` (8025, 8058) and `esc attr-hits=1` (91).
- Frame B, my own `wide_scan.py`: it rebuilds the string-literal text of the same expression up to 12 lines back and runs an HTML tokenizer state machine. It reports double-quoted, single-quoted, unquoted and before-value states. At HEAD: `escapeHtml` 0 of 146, `esc` 0 of 7. Positive controls: BASE `escapeHtml` 2 (8025, 8058), BASE `esc` 1 (91), HEAD `escapeAttrValue` 11 of 13. It misses 6266, a fragment with no tag open; frame A has it.
- Indirect uses: the four `const x = escapeHtml(...)` values (3603, 5370, 5371, 6265) and `titleSuffix` are each written as element text only (every use listed).
- Every `data-arg` in index.js listed: 7 escaped through `escapeAttrValue`, and 7 built raw from generated ids (`dataId`, `responseId`, `'data_'/'resp_' + Date.now() + random`), not from data (F3).
- File: `q3-census.txt`.

**(4) The 7 cells: PASS.**
- At HEAD: `CELLS 7 FAILED -`. The head test over BASE's product: `FAILED Q1,Q2,Q3`, exactly the red-first set, with K1 to K4 green.
- Mutation by my own `mutate.py` (one exact replacement, count 1 each, `node --check` rc 0 each):
  - M1 (8025 back to `escapeHtml`): red Q1.
  - M2 (8058 back): red Q2.
  - M3 (href back to `esc`): red Q3.
  - M4 (`escAttr` without the `"` replace): red Q3.
  - M6 (`escapeAttrValue` without the `"` replace): red Q1 and Q2.
  - Each site's own escape removed reddens exactly its own cell.
- Survivors (F2): M5 (`escAttr` without the `'` replace), M7 (`escapeAttrValue` over `String(text)`, with no `&`/`<` escaping), M8 (the same for `escAttr`). All stay green.
- The seat's jest lane, as the STATUS relays it: red-first exactly Q1 to Q3, M1 to M3 each red on its own cell, 47 of 47 judge lines PASS. I did not re-run jest (fenced).
- File: `q4-cells-and-mutants.txt`.

**(5) Messages and body: no person, no ruling. Two Info wording points (F3, F4).**
- A grep of commit messages and PR body for `kam|tuesday|ruling|decided|N220|B2591|card|wednesday` (case-insensitive) gives 0 and 0. Control: `RD-1014` gives 2 in the messages.
- The PR body says "the building seat", a process word with no person.
- Claims checked against the STATUS: red-first, 3 mutants each red, both whole-suite verifies (6986/6986, 454 suites), counts 6979 to 6986 and 453 to 454, local CodeQL `NEW high+ 0`. All shown. The STATUS does not show F3 and F4.
- Files: `q5-commit-messages.txt`, `q5-pr297-body.txt`.

**(6) Nothing outside the closed list: PASS.**
- The product diff is exactly P1 (8025, one word), P2 (8058, one word), P3 (the new `escAttr` line 35) and P4 (line 92's href; the link text stays `esc`), plus the counts file (`_updated`, `tests`, `suites`) and the new test file.
- `escapeHtml` and `esc` bytes are unchanged.
- File: `q6-product-diff.txt`.

## Findings (Blocker 0, Major 0, Minor 1, Info 5)

**F1 (Minor; security-shaped; already there before this PR; outside the closed list and outside the census frame because it uses no escape at all): `static/js/feedback-admin.js` `render()` writes `status`, `priority` and `clarity_status` raw into class attributes and text through `innerHTML` (lines 72, 73, 74 at head; `type` at 70 and in `showDetail` 86 is the same shape, but `type` is checked on creation).**
- FOUND: `<span class="fb-status-${i.status}">${STATUS_LABELS[i.status] || i.status}</span>` and the same for priority and clarity. `PATCH /api/feedback/:id` (`backend/routes/feedback.js` 337-360) stores `status`, `priority` and `clarity_status` with no allow-list. `feedbackItemWriteGate` (`backend/server.js` 22456) makes that PATCH administrator-only. The coordinator-action route writes only fixed words.
- TESTED: `probe_render.js` lifts the shipped `render` and `esc`:
  - status `x"><img src=x data-g2597>` adds 2 `img` elements;
  - priority `x" data-g2597="1` adds an attribute;
  - clarity `<b data-g2597>x</b>` adds an element;
  - control `open` adds none.
- NOT tested: whether the page's CSP blocks anything that follows; a real browser; whether any stored item holds such a value. The writer is an administrator, so the reach is admin to admin (or a stolen admin session).
- Effect: it does not stop this PR. It needs a new ticket: an allow-list on PATCH and/or `esc`/`escAttr` at these sites.

**F2 (Info): the cells do not pin `&` or apostrophe handling inside the attribute.**
- M5, M7 and M8 survive. Today the product is correct: the probe reads `a&amp;b` and `O'Hughes` back exactly at all three sites. But a later edit that drops `escapeHtml`/`esc` from inside the attribute helpers would turn `a&amp;b` into `a&b` with every cell still green.
- Optional: add `a&amp;b` to Q1 to Q3's values.

**F3 (Info): commit A's sentence "the helper every other data-arg in that file already uses" overstates.**
- 7 `data-arg` sites (2967, 3207, 3210, 3237, 3240, 3565, 3568) interpolate a generated id raw, in single quotes. Those ids are generated, not data, so nothing is unsafe.
- The sentence is true of every data-bearing `data-arg`.

**F4 (Info): two PR-body phrases the STATUS does not show.**
- "is tracked separately": the STATUS lists C-1 only as a candidate. No ticket is named or filed by the seat.
- "in the feedback admin list": the href is in the detail panel (`showDetail`), not the list.

**F5 (Info, DERIVED, already there before this PR): `csp-helpers.js` `collectArgs` turns a `data-arg` of exactly `event` or `this` into the event or the element.**
- So a printer named `event` would reach `openPrinterDetailModal` as an Event object. The escape does not cause or change this.
- I read it in source. The click probe did not exercise it.

**F6 (Info): the gate's instrument and the open check.**
- My cell and mutant readings come from the plain-node shim under Node v26.13.0 over jsdom, not jest and not a browser. They agree with the seat's relayed jest lane.
- The hosted `build` check was still `in_progress` at 23:07:32. Its result is not part of this verdict. The PR lands by merge commit only after it is green.

## Not tested by this gate
- jest itself (fenced);
- a real browser and the page's CSP (C-1, F1);
- real Linux beyond the hosted build (still running);
- who writes printer host names, and whether any feed sends a quote (C-2);
- files other than `static/js/index.js`, `static/js/feedback-admin.js`, `csp-helpers.js` (read) and `backend/routes/feedback.js` (read);
- a raw-interpolation census of index.js (only the escapeHtml/esc frame was asked).

## Records
- PR 297 may land by merge commit once `build` is green on 877ae78c.
- F1 goes to a new ticket (G1 decision Tuesday's).
- C-1 (`javascript:` scheme) stays its own item.
- F2 to F4 are optional wording or test hardening, not a fix round.

GATE B2597-N220: GO WITH FINDINGS @ 877ae78
