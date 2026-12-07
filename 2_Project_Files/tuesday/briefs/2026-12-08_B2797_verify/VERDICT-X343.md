# VERDICT B2797-X343: G1 gate, round 1, on datasecau/OXPd_2 142a12a4 (lane UPSD-C, item 392's link box)

Reviewer: read-only G1 gate (claude-opus-5-5), 2026-12-08. Read whole: commission B2797, kit B2794 (with Stamp), drafter report B2794, design note B2768B section 2.5, X343 STATUS, BACKLOG items 392 and 400, the diff 2272b752..142a12a4 whole. Code read at 142a12a4 with `git show`/`git grep` in the seat's clone. GitHub by `gh api -X GET` only.

**Preflight:** the STATUS last line at start was `READY B2794-X343: 142a12a4564b33af66eebff447610cab0e2e55fa`, as the commission expects. The output folder did not exist; it was created empty.

## FOUND

| # | Severity | Where | Finding | Instrument |
|---|---|---|---|---|
| F1 | Info | `src/Datasec.Suite.Server/Panel/UniversalPrintRoutes.cs:312-316`, `:471-477`; `src/Datasec.Suite.Server/Panel/PanelAutoRelease.cs:100-109`; `src/Datasec.Suite.Panel/Apps/UniversalPrint/README.md:94-98` | **The order risk (Q1) is written down only in the README and the kit, not in BACKLOG.** Once a job source is wired, the pick page is served (`UniversalPrintRoutes.cs:128`) and the link becomes reachable. While users choose, `/settings` then calls `ReadOnAsync`, which `NotWiredAutoRelease` always throws on. The user gets the generic 503 `PanelError.TryLater` page, which says "try later" about a store that does not exist, every time. The README Limits bullet states this truthfully. Item 400 (`BACKLOG.md` 3149ff) still names only the information and guide links, and item 392 names no order constraint. Recommend the records pass add two things to item 400 (or 392): the settings link, and "wire no job source before the store, or the link leads to a permanent TryLater". The STATUS FOR RECORDS asks for the same. No user is affected at this head. | read of code + BACKLOG |
| F2 | Info | `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs` (U42, the `Count(...RenderListUnavailable...)` assert) | **U42's absence half has never been seen red.** Its control (the one-job page counts the same href once) proves that the instrument finds the href, and mNoLink, mWrongPath and mNotWithJobs red the control half. No mutant adds the link to `RenderListUnavailable`, though. Low risk: that page is `StatePage`, whose `hdr-r` holds only sign-out (`src/Datasec.Suite.Panel/States/StatePage.cs:136-137`) and shares no code with `HeldJobsPage.Render`'s `ShellPlaces`. | read + mutant logic |
| F3 | Info | `src/Datasec.Suite.Panel/Apps/Common/CommonLayout.cs:69-73`; `src/Datasec.Suite.Panel/Apps/Common/README.md:30-33` | **The App guide gives no tip for the new "Your settings" control.** C6 says the guide tips "each control of the app". This was already not literal at base: the row Print and More have no tip. So this is not a new class of gap, and its `no-c` mark rule (Common README:62-64) is not engaged because no tip exists. Owed if the guide is meant to cover header controls. | read |
| F4 | Info | `src/Datasec.Suite.Panel/Apps/UniversalPrint/HeldJobsPage.cs:73`, `:77` (with `PanelStyle.cs:195`) | **Compact users cannot reach settings from the pick page.** The link is `hb no-c`, and `.p-c .no-c {display:none}` hides it on Compact. That is ruling S4 Q2 (a), consistent with its neighbours. Header fit at Standard is UNMEASURED (no browser, no device). | read |
| F5 | Info | `tests/.../UniversalPrintPageTests.cs:581` (U40 name); `src/.../UniversalPrint/README.md:18`, `:94-98`, `:113` | **Cosmetic.** U40's name still says "information page and the guide" only (kept by Q4 (a); its summary was updated). Several README lines run past the file's wrap width, and line 96 breaks mid-sentence ("When the link is / followed"). `repo_rules` passed, so no rule is broken. | read |

No Blocker, Major or Minor.

## Answers (code at 142a12a4)

1. **Reach and values.**
   - The link is `"<a class=\"hb no-c\" href=\"" + UniversalPrintPaths.Settings + "\">" + PanelHtml.Text(UniversalPrintStrings.Get(UniversalPrintText.SettingsTitle)) + "</a>"` (`HeldJobsPage.cs:73`).
   - The href is the constant `"/panel/universalprint/settings"` (`UniversalPrintPaths.cs:31`).
   - The text is the constant "Your settings" (`UniversalPrintStrings.cs:192`), HTML-encoded by `PanelHtml.Text`.
   - No caller value enters the link. It is drawn identically for every view and key, and is appended after `refresh` (`:77`).
   - The target route `SettingsAsync` (`UniversalPrintRoutes.cs:289-321`, mapped at `ServerHost.cs:236`) runs the same gate as its neighbours: `NotHttps` gives 403 with no body (`:291`), and `LiveSessionAsync` returning null gives 403 SignInAgain (`:296-301`). That is the same sequence as `HeldAsync:70-80` and `AutoReleaseConfirmAsync:329-339`.
   - The route reads no query. Its only input is the deployment policy and the session user's stored choice (`:304-320`).
   - The link adds no new reachability: the route was already mapped and reachable by path.
2. **Placement.**
   - **Pick page only.** `HeldJobsPage.Render` is the only drawer (`:72-77`). Its one server caller is `UniversalPrintRoutes.cs:128`.
   - **Hidden on Compact.** The link uses `no-c`, like Refresh (`:72`) and `CommonLayout.HeaderLinks` (`CommonLayout.cs:82-84`).
   - **Absent on the list-unavailable page.** `RenderListUnavailable` (`HeldJobsPage.cs:131-144`) is a `StatePage`, whose header right is sign-out only (`StatePage.cs:136-137`).
   - **U42 is class-blind.** It counts `href="/panel/universalprint/settings"`, and its in-test control (one-job page = 1) fires under mNoLink, mWrongPath and mNotWithJobs, by logic. Its absence half: see F2.
   - **U41 pins the rest.** It pins once in `hdr-r` (`Inner`), once in the page, Refresh < settings < info < sign-out, and text = the settings page's `<h1 class="ttl">` (`PanelShell.cs:69`, `AutoReleasePage.cs:26`) across the empty, one-job, next-cursor and Worst[0] pages × 3 profiles.
3. **Q1 (true at this head).**
   - `ServerHost.cs:144` registers `NotWiredHeldJobs`, whose `ListAsync` throws `PanelHeldJobsException` (`PanelHeldJobs.cs:45-54`). `HeldAsync` catches it and renders `RenderListUnavailable` with 503 (`UniversalPrintRoutes.cs:101-108`). The pull dialog does the same (`:209-216`).
   - So no user reaches the link through the host. The README Limits bullet (`README.md:94-98`) says exactly that, and also says what the settings page does (fixed policy: the administrator's value, `:305-309`; users choose: TryLater until the store is wired, `ServerHost.cs:146`, `PanelAutoRelease.cs:100-109`). It is true to the code.
   - Once reachable before the store, the link would lead to a generic TryLater that does not say why: see F1. That is an ordering risk, not a defect of this commit.
4. **Can each row fail?** The six frozen mutants, worked by the code's logic:
   - **mNoLink:** U40 red (whole-string), U41 red (count 0), U42 red (control 0). Expected: U40 U41 U42. Agrees.
   - **mWrongPath** (href = Held): U40 red, U41 red (Link const), U42 control 0. Red. Agrees.
   - **mShownOnCompact:** U40 and U41 red on all 3 profiles (the class is in the markup on every profile). U42 is green because it is class-blind. Agrees.
   - **mAfterGuide:** U40 red, and U41 red (`settings < info` false). U42 green. Agrees.
   - **mOnlyWithJobs:** U40 red (empty page), U41 red (empty page count 0). U42 green (its control page has a job, and the unavailable page is untouched). Agrees.
   - **mNotWithJobs:** U40 green (empty page), U41 red (one-job page), U42 red (control). Agrees.
   - The seat's failed counts (7, 7, 6, 6, 6, 4) equal 3+3+1, 3+3, ... and 3+1. Consistent.
   - **U40:** the one landed `Assert.Contains` stays, with only the settings anchor inserted after Refresh. No assertion was removed, and no other landed cell changed (diff hunks at :573-576 and :581-637 only).
5. **Scope.**
   - **src:** the only `src/` code change is `HeldJobsPage.cs:73` (new) and `:77` (`+ settings`), plus summary lines `:10-11`. The README changes are the U1 line, one Limits bullet, and the removal of "the entry to the settings from the pick page" from Not built. All of them are true to the code.
   - **Secrets:** no secret-shaped literal. A grep of the added lines for `ghp_|AKIA|BEGIN|password|token|secret|key =` found 0, and the hosted gitleaks found no leaks.
   - **B-numbers and names:** none in the added lines or the commit message. `B[0-9]{3,4}|X3NN|tuesday|wednesday|kam|kreiser|seat` gave 0 hits in the added lines (control: `Refresh` hits 7) and 0 in the message.
   - **Author:** the commit author is the repo identity `kamil.kreiser@datasec.com.au` (author = committer).
6. **Hosted proof (GET, re-read):**
   - **Compare** 2272b752...142a12a4: ahead 1, behind 0, the 3 files at +4/-3, +7/-3 and +57/-2. The branch ref is 142a12a4. Main is still 2272b752. There is no PR for the head yet (0).
   - **Check runs** (run 47899096905): linux, windows, rules and secret-scan all completed, all success.
   - **linux log** (job 146909501963): total 5758 (×2), succeeded 5754, skipped 4, failed 0, 0 Warning(s), GUARD clean 48 / 46 (oxpd1).
   - **windows log** (job 146909502641): total 5758 (×2), succeeded 5737, skipped 21, failed 0, GUARD clean 49 / 47 (oxpd1).
   - **rules log:** Ran 162 tests, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1165 files)`.
   - **secret-scan log:** both planted controls fired (leaks found 1; neutral-scan 25 of 25). Real scans: 512 commits, no leaks found ×3. NEUTRAL-EXPORT wrong 0 ×2. Stored objects 5249, not among 0.
   - **Base, checked independently:** base 2272b752's linux job 146893576496 totals 5754 (×2), skipped 4, success. So +4 equals U41 (3) + U42 (1).

## TESTED
- Diff whole. Every question above, answered from source at 142a12a4 with file:line.
- The six mutants worked against the test text by logic.
- Hosted check runs and all four job logs re-read by GET, plus the base linux log.
- Searches of the added lines for secrets and names.

## NOT TESTED
- No build, test run or mutant execution by this gate. The mutant reds are the seat's MEASURED claim, checked here by logic only.
- CodeQL not read.
- Header fit at Standard and Compact: no browser, no device.
- The seat's local lane logs (`<lane>/logs`) were not opened. Hosted logs were used instead.
- Whether any other test project pins the pick page header was not swept beyond the seat's claim. The hosted whole-solution pass, failed 0, covers that.

## HOW
- `git -C '<clone>' show|grep|diff|log` at 142a12a4 and 2272b752 only.
- `gh api -X GET` (compare, check-runs, git/ref, commits/main, pulls?head=, actions/jobs/<id>/logs with escapes stripped) under OXPd_2's `GH_CONFIG_DIR`, passed as an env var only.
- Log copies in the session scratchpad. No write outside this file.

GATE B2797-X343: GO WITH FINDINGS
