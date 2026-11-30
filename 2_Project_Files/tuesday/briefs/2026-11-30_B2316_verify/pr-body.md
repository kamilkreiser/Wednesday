Two commits on `11735f9b`; three paths. `static/js/index.js` changes 33 lines (34 writes), one test file is new (`__tests__/rd1014-page-values-are-text.test.js`, 32 cells), and the counts file moves by 32 tests and 1 suite. No backend code, workflow, stylesheet, page or other script is changed, and nothing is deployed.

## The change
After RD-861, the dashboard script still wrote a set of values from outside the page into HTML without escaping them, or escaped them with `escapeHtml` inside a double-quoted attribute, where a double quote stays as it is. Each of those writes now goes through the file's own helper: `escapeAttrValue` for a value inside an attribute and `escapeHtml` for a value written as element content. Neither helper is changed.

- **Values a person other than the administrator can fill:** the scan destination (`data-destination`), the scan file name (its `title` and its cell, after `truncateText`), the user name in the full results dialog, the key insights top print and scan users, the anomaly table user, the supply colour (`data-supply-colour`), the printer and host names in the three click rows (`data-arg` of the printer table, the low cartridge table and the firmware table), the maintenance alert printer, the user name in the high, medium and low risk tables, and the user name in the risk level results.
- **Server text:** the type, description, impact and action of the key insights red and orange flags, the key insights anomaly description, the anomaly table type and description, and the maintenance alert issue and status.
- **The administrator's own text:** an uploaded file's name and its first five column headers, and the condition text in the three risk tables.

Before the change, a host name holding a double quote ended its `data-arg` and could add attributes to a row that already carries `data-csp-action="click" data-csp-fn="openPrinterDetailModal"`. After it, every value reads back exactly, as text or as the attribute's value, and ordinary text reads as before (no double escaping). A value that is missing now writes an empty cell where it used to write the word `undefined`.

## Cells
- `rd1014-page-values-are-text`: U01 to U13, S01 to S10 and A01 to A03 lift the shipped renderers into jsdom and feed each one a value holding markup or a value holding a quote; a cell passes when the markup adds no element, the quote adds no attribute, and the page reads the value back exactly. S09 and S10 are source cells, because those two values are built by the function from numbers and fixed text. K1 to K5 read ordinary rows as before (an ampersand in a file name and in a flag description, an apostrophe in a printer name, ordinary risk and anomaly rows). C1 checks that every fixed write calls its helper and that no old write is left.
- Before the change 27 cells read red and K1 to K5 read green. After it all 32 read green. Three deliberately broken copies (the scan title back to `escapeHtml`, the three risk table user names back to raw, the two flag descriptions back to raw) each turn exactly their own cell and C1 red.
- In a real browser (Chromium) against a local surface on the reference dataset, a probe that calls the page's own renderers reads the injected element and the added attribute before the change and reads neither after it. The end-to-end contrast suite reads the same at both commits: 21 passed, and the same two count-band tests red before and after (`dashboard/anomalies: measured 982, baseline 80`, outside this ticket).
- The full verify passes: 6752 tests in 426 suites, in the hosted-runner shape and in the local shape. The new pair is main's 6720 and 425 plus 32 and 1.
- A local CodeQL comparison (javascript, security-extended) reads 29 results at both commits, no new result and none on an added line.

## Choices made by the coordinator, not by the product owner
- This pull request covers the dashboard script only. The first-run setup script, the settings script and the chat functions of the dashboard script stay on RD-1014.
- A value inside an attribute takes `escapeAttrValue`, and a value written as element content takes `escapeHtml`. Values the code builds itself (classes, counts, dates) are left as they are.
- A missing value now writes an empty cell, not the word `undefined`.

## Named limits (nothing is refused for these)
- The key insights recommendations line writes an object and shows `[object Object]`. That is a display defect, not an outside value, and it is left as it is.
- Several count fields from the data (sheet counts, supply percentages) are still written as they arrive, without being turned into numbers first. Whether every data source delivers them as numbers was not measured here.
- The probes read the attributes. They do not click a row under the page's content security policy.
- The browser probe and the contrast suite run on a Mac only, on the reference dataset, never in the hosted build. The hosted `build` job of this pull request is the first run of the new cells on a real Linux machine.

## Deploy
None. The merge touches `static/**`, `__tests__/` and `scripts/`, which the Deploy demo workflow does not ignore, so a run starts on the push. Its jobs are expected to read skipped because the switch variable is not set.
