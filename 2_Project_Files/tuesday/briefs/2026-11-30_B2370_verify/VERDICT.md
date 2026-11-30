GATE B2370: GO WITH FINDINGS @ 873977c on main f679dbf

Independent G1 review, read-only, of branch `b2354c/l3-rd1014-kit3` at 873977c819c239fe5a592a1c67f73953a50b6ad2. Read at 23:23:14 AEDT 2026-11-30 by `gh api -X GET`: main f679dbfcbb93378cfb322b464737319aaffef4b8; the branch ref is 873977c8 (the only `heads/b2354c` ref; control: `heads/records` 60); compare is ahead 2, behind 0, with exactly 4 files (the test file, the counts file, first-run-setup.js and settings.js). Open PRs: 1 (#279, `b2354b/l2-rd1048` at e713ba1f, which shares only the counts file).

## Answers to the commission's questions

**Q1: the 31 writes on 28 lines.** I checked this with a program (`cmpedits.py` in my scratchpad). It parsed the frozen `apply2354c.py` EDITS list (sha256 0d21d0ec..45a3db, the same as the kit's table) with `ast.literal_eval`. The diff f679dbf..873977c gives 28 removed lines and 28 added lines. The removed lines equal EDITS' OLD and the added lines equal EDITS' NEW, both TRUE. Control: the same comparison with one added line dropped reads FALSE. All 28 OLD lines are at their stated BASE line numbers. The escapeHtml calls added number 31 (27+1 lines in first-run-setup.js with 30 writes, plus 1 in settings.js).
- I read every changed line against its BASE line. Each one only wraps the existing expression in `escapeHtml(...)`, including the whole `a || 'default'` and the ternary at 2817, so the default and the evaluation order are unchanged.
- first-run-setup.js has ONE `escapeHtml`, at 2946. It is declared at Program level, as are all 12 functions (acorn parse), so it is in scope everywhere. It writes `&` `<` `>` `"` `'` as entities. null and undefined become '', and every other value becomes its String (0 becomes "0", so `mappingCount` 0 still reads "0").
- settings.js has ONE `escapeHtml`, at 2430. It uses `String(text || '')`, so false gives ''. That makes `escapeHtml(String(user.is_active))` correct: true gives "true" and false gives "false". null and undefined give "null"/"undefined", exactly what the old raw `${...}` wrote. The reader at settings.js:3659 still compares `=== 'true'`. Cell K2 proves the reader gets true and false (green at BASE and at head). A bare `escapeHtml(user.is_active)` would turn S1 and K2 red.
- No double escaping. The backend holds no escapeHtml on JSON error texts: the only backend hits are bootPreflight.js and riskAlertScheduler.js, which are HTML pages and email. No backend error/details literal carries markup (0 hits; control: 65 such literals in server.js). The two `throw new Error(...)` calls inside the 12 functions (3230, 3594) carry raw server text, which is escaped once at the write.

**Q2: raw writes the change left in the 12 functions.** I scanned every template interpolation and innerHTML write in the 12 functions with acorn and read each one. The change itself missed none of its closed list. These outside-value raw writes remain, and all of them are already in the seat's Candidates: first-run-setup.js
- :1748 errHint (`data.connectionTestError`)
- :1843 `step` (`data.troubleshooting`)
- :1918 `data.tables` names
- :3252 and :3271 `v.withData`, `v.total`, `validationData.totalRecords`
- :4939 `data.primaryDomain`
- :4940 each `data.domains` entry

The other raw interpolations are set by the code, are constants, or are numbers by construction: `response.status`, `.length`, `dsIndex`, `skippedCount`, `errorTitle`, `troubleshooting` (fixed strings), `NO_GROUP_TEXT`, and `errors` (fixed strings at 3841). See finding 1 for helpers those functions call.

**Q3: the cells.** The 16 cells lift the shipped functions from the real files with brace-balanced `extractFunction`. Each lifted name (12 functions, both escapeHtml, loadUsers) occurs exactly once in its file, so there is no wrong-match risk. The cells use the scripts' own escapeHtml, not stand-ins, and stub only `apiFetch` and globals. I read the lane log: red-first is exactly F01-F12, S1 and C1. M1 is {F10, C1}, M2 is {S1, C1} and M3 is {F06, C1}, each `JUDGE red PASS` with 16 collected. 35 judge lines read green. Blobs were restored and porcelain is 0.
- Could a mutant beyond M1-M3 stay green? No mutant of the 28 lines can, because C1 requires each new line byte-exact once.
- Behaviourally, each of the 31 writes is also driven with the markup payload, so dropping any single escape adds an `img` and fails `hostile: 0`. That includes `err.step` at 4163, read through the `li` text, and the 2817 status text through the non-JSON page path.
- Dropping `String(...)` turns S1 and K2 red.
- One limit: the cells never send a `'` payload, so a helper regression on `'` would not be caught here. The helper is unchanged, so this is not owed by this diff.

**Q4: counts.** Main f679dbf holds 6798/429. The head holds 6814/430: +16 tests (the file's 16 cells) and +1 suite. Only `_updated`, `tests` and `suites` changed. The project's own command made it: verify-linux-update.log reads `expectation UPDATED — tests=6814 suites=430`, and the plain verify reads `VERDICT: PASS — 6814/6814 ... 430 suites`. Commit K touches only this file.

**Q5: deploy.** At the head, `.github` is unchanged from main (diff empty).
- deploy-demo.yml line 53 (build) and line 91 (deploy) both require `vars.CI_DEPLOY_ENABLED == 'true'`. Line 95 binds the deploy job to `environment: demo`, which has `required_reviewers` (environments API). Its trigger is push to main (lines 26-28). The paths-ignore at 29-32 does not exclude `static/` or `__tests__/`, so the workflow starts on merge and its jobs skip.
- deploy.yml (lines 14-15) is workflow_dispatch only.
- Actions variables: repository 0 and environment `demo` 0, read at 23:23. Control: the repository secrets endpoint returned 11, so the API path works.
- The organization variables endpoint returned 403 for this identity, so I could not read them (UNMEASURED by me). If an org variable `CI_DEPLOY_ENABLED=true` existed, the deploy job would still pause at the `demo` required reviewer.
- Nothing differs from gate B2369's reading.

## Findings, ranked

1. **(Medium, records; not a code defect of this diff) The READY's FOR RECORDS line "left under RD-1014: none outside the chat region (RD-1008)" is false.** The seat's own Candidates list 6 sites, and commit A's message says other raw writes are "left for a later change". Two more are reached from these functions, sit in helpers the seat did not list, and the census name rule misses them:
   - `renderDiagnosticSteps` at first-run-setup.js:1866-1867 writes raw `s.step` and `s.method`, from `data.diagnostics.steps`. testDsConnection calls it at 1831.
   - `showValidationDetails` at first-run-setup.js:3654-3679 writes raw `f.label`, `category` and `data.recommendations` items. It also writes `sample` raw into a double-quoted `title` attribute and as content. validateAndShowMapping calls it at 3275.
   - `sample` is the first sample value of the customer's own log data, cut to 30 characters, and `<img src=x onerror=alert(1)>` is 28. That makes it the strongest remaining site: data that did not come from the administrator, written into the administrator's setup page.
   - Also outside the 12: refreshDsTablesList :1964-1965 (seat-listed) writes `name` raw into `data-arg-2` of a `data-csp-fn` button.
   - RD-1014 must not be recorded as done outside the chat region. These sites need their own kit or ticket.
2. **(Low, landing) Counts collision with PR #279.** Both branches change `scripts/verify-expected-counts.json`. Once #279 lands, this branch conflicts on that file, and regenerating it creates a new head. `--match-head-commit 873977c...` then no longer applies, so the new head must be read before landing. The delta should be a merge of main (never rebase) plus the counts file only, at 6822/431 (see landing.txt).
3. **(Low, evidence) The org Actions variables are unreadable (403) with this identity.** The deploy answer rests on the repository and environment reads plus the required reviewer.
4. **(Info) The push rc the seat printed was the rc of `| tail`.** The seat disclosed this. The push is proven by the read-back: my own read of the ref equals 873977c8.

Static facts I checked: both commits are by the repo identity; there is no person, seat or card name in the commit messages; `git diff --check` is clean; CodeQL in STATUS reads head 29 = base 29, NEW 0, KEPT 0, rc 0 (STATUS read, not re-run).

## FOR RECORDS
RD-1014 kit 3 makes 31 writes on 28 lines in two static scripts. The first-run setup page's server error texts, details, error codes, validation fields, messages and steps, status text, mapping count and caught exception messages now pass through the script's own escapeHtml. The settings user row's data-arg-4 is written as escapeHtml(String(is_active)) so that true and false survive. One new jsdom test file has 16 cells, and the suite counts go from 6798/429 to 6814/430. The change does not deploy. These raw writes are still open under RD-1014 outside the chat region:
- first-run-setup.js :1748, :1843, :1918, :1964-1965, :3252, :3271, :4939-4940
- the helpers renderDiagnosticSteps (:1866-1867) and showValidationDetails (:3654-3679; it includes log sample values in a title attribute)

RD-1064 and RD-1065 stay separate.
