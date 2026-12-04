# VERDICT B2585: G2 gate of X241 (OXPd panel common pages C4, C5, C6), round 1 of 2

Reviewer: read-only, Opus 5.5. Clocks by `date`: start 17:43:28 AEDT, end 17:46:23 AEDT 2026-12-04.
Head `98e0b42ec1d583b250fbb2f0a8c021e0f0c17f79` on `b2581b/x241-common-pages`; BASE `d9d44cbd82e9e90a4159ec81bd48530f43c6f8a3`.

**Origin main has NOT moved:** `gh api -X GET repos/datasecau/OXPd_2/commits/main` = `d9d44cbd82e9e90a4159ec81bd48530f43c6f8a3`
(committed 2026-12-04T06:01:15Z), read 17:43:50. `compare main...98e0b42e`: `ahead 1 0 9` (status ahead, ahead_by 1, behind_by 0,
9 files). Open pull requests: 0. `matching-refs/heads/b2581b`: the one branch, at `98e0b42e`. GH_CONFIG_DIR confirmed by `ls -d`
only (no file in it read).

## Answers to the nine questions

1. **Shell frame and header: YES.** All three pages return `PanelShell.Render(profile, app, title, content, "", right)` (the
   six-argument overload, `PanelShell.cs:26`), which writes `hdr` with the Apps link, `<span class="app">` and the sign-out link
   (`PanelShell.cs:66` to `:68`). The only control each page adds is `StateRules.Button(..., true)`, an `<a class="btn btn-p">`
   (`States/StateAction.cs:55`). No `<form`, `<input` or `<button` is written by any of the 7 source files (read whole), and P01
   asserts 0 of each over 15 pages x 3 profiles.
2. **C4 outcomes: YES, with one Minor (F2).** `UploadResultPage.cs:28`: no failure = Done, 0 uploaded = Error, else Warning, via
   the landed `StateRules.Tag` (`StateAction.cs:63` to `:65`). The NotConfirmed text (`CommonStrings.cs:118`, "Failed: the service
   did not confirm the upload; check the place before you try again") does NOT say nothing was saved; NameExists says "nothing was
   overwritten", which is the host's conflict rule `fail` (kit PRIOR WORK, RELAYED). No Retry or Cancel is drawn; "try again"
   names no control (F3, Info). The card line, however, counts a NotConfirmed item as not uploaded (F2).
3. **Failed name unencoded or unshortened: NO path.** The name is read in one place only, `UploadResultPage.cs:54`,
   `PanelHtml.Text(PanelHtml.Shorten(item.Name))` (shorten first, then encode, so no entity is cut). `Shorten`
   (`PanelHtml.cs:74`) keeps surrogate pairs whole; `Text` (`PanelHtml.cs:29`) encodes the five markup characters, controls and
   non-ASCII. `Name` is `internal` and appears in no title, header or attribute. P07 pins both, `mNameNotEncoded` reds P07.
4. **C5 statuses: YES.** `InformationPage.cs:18` to `:31` maps only Connected / Not connected / Not checked and Available / Not
   available / Not checked; no "(example)" string exists in the source (P08 asserts `example` 0, ignore case). The version rule
   `CommonViews.cs:148` is byte-equal to D1's regex (`^[0-9]{1,5}(?:\.[0-9]{1,5}){1,3}\z`, CultureInvariant), checked after the
   null check, `ArgumentException` otherwise.
5. **Guide tips: YES, with one Minor (F1).** Each label is read from the landed strings, not copied (`CommonLayout.cs:50` to
   `:70`), and each is drawn at d9d44cbd by a shell page (git grep at BASE): Apps and Sign out `PanelShell.cs:50`/`:51`;
   "Scan to this folder" `Apps/OneDrive/BrowsePage.cs:200`; "Print" on PDF rows only `BrowsePage.cs:221` (`PrintPage.IsPrintable`
   = File ending `.pdf`, `PrintPage.cs:12`); SharePoint "Search" `SitesPage.cs:44` (site names only, `SearchScope`), "Open"
   `SitesPage.cs:39`, `LibrariesPage.cs:35`, `LibraryFolderPage.cs:42`; Teams "Open" `TeamsListPage.cs:33`, `ChannelsPage.cs:35`
   (to the channel's scan page); Mailflow "New email" `MailListPage.cs:69`, "Refresh" `MailListPage.cs:119`; Universal Print
   "Print selected" `HeldJobsPage.cs:52`, "Refresh" `HeldJobsPage.cs:57`. No gesture word in `src/` (scan of added lines: 0;
   control fired). But the two Refresh links are hidden on Compact (F1).
6. **Secrets census: NOT tripped. PageScan copy: byte-equal.** Every property of the 10 exported types is `internal`
   (CommonViews.cs:88, :91, :129 to :138, :182 to :194); the pages have none. R07 (`PageRuleTests.cs:113` onward) reads only
   public properties of exported types: `Datasec.Suite.Panel.Tests` green, Total 167 = BASE (STATUS GREEN). `git grep -i` for
   token|secret|password|credential over `Apps/Common` at head: 1 hit, README prose line 5 ("holds no token"), not a property.
   `cmp` of `T/PageScan.cs` at head with `tests/Datasec.Suite.Panel.Tests/PageScan.cs` at d9d44cbd: rc 0; both sha256
   `af120ffc71e5bc08733e43fc2dec9c5cc50cce56ff49de63201b2c48aee786ab`.
7. **Mutants real and as tabled: YES. Red-first: YES.** `mutants_x241.json` rows equal the kit's table name for name, OLD and NEW
   text; each OLD counts 1 in its file at head (python over `git show 98e0b42e:<file>`), so every mutant is undone in the commit.
   Each changes product behaviour (none is an equivalent: e.g. `mErrorAsWarning`'s `Uploaded < 0` is unreachable because the view
   refuses a negative count, so the Error tag disappears). `s5-mutants.txt` last line `MUTANTS: 12 of 12 MATCH, 12 of 12 undone
   equal`; each `mt-*.log` ends `Total: 37` with Failed 1 to 4; red sets equal the table (mCloseToApps also reds P01, a listed
   cell: the C5 pages then hold two `/panel/apps` links). Compile pass: 12 `equal True`, 12 `rc 0` in `s4-compile-pass.txt`.
   Red proof (a) `s4-redproof.log`: `27 Error(s)`, codes only CS0103, CS0246, CS0234, names only CommonApp, UploadFailure,
   ServiceState, CloudState, FailedItem and namespace `Common`, all THE DECISIONS'.
8. **The commit: CLEAN.** `git log`: parent `d9d44cbd...` only; `rev-list --count BASE..head` 1; `diff --name-status --no-renames`
   9 rows, all `A`, exactly THE OWNED PATHS. Author and committer `Kam Kreiser <kamil.kreiser@datasec.com.au>`, equal to the
   clone's `user.email` and `<repo>`'s. Subject (231 characters) and body (the Co-Authored-By line) carry no seat or B-number
   (underscore-aware regex, controls fire), no person, card or ruling; 0 non-ASCII bytes in the diff (67819 bytes) and the
   message. No secret: hosted secret-scan success, STATUS gitleaks and words.py clean; the only secret words in the diff are the
   tests' word lists and planted controls. The two `"""` (ANSWER-1) are confirmed verbatim-string closes:
   `T/PageScan.cs:33` `@" ([a-z-]+)=""([^""<>]*)"""` and `T/CommonPageTests.cs:24` `@"\sclass=""([^""]*)"""`; each parses as
   `""` (an escaped quote) then `"` (the close); these are the only two `"""` in the diff.
9. **The Step 0 `(cd /; shasum ...)`: could change nothing recorded. Info (F4).** A subshell's `cd` dies with the subshell, so no
   later command's directory moved; `shasum` reads by path, so a different working directory can only make a relative path fail,
   never print a matching hash for another file. The six hashes it printed equal THE TOOLS and S8.

Hosted run `47282268161` (GET): head `98e0b42e`, push, attempt 1, `completed success`; check-runs secret-scan, linux, rules,
windows all `success`. Lane job logs: linux and windows `total: 4850` (x2 each), `failed: 0`, skipped 4 / 21, GUARD 48/46 and
49/47; rules `Ran 152 tests`, `RULES: clean (1112 files)`; `s8-hosted3.out` last line `HOSTED 98e0b42e...: PASS`. CodeQL
(Analyze) is not on a branch push: it is the pull request's check.

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| F1 | Minor | `src/Datasec.Suite.Panel/Apps/Common/CommonLayout.cs:65`, `:70` | The Mailflow and Universal Print guides tip "Refresh" at every profile, but both Refresh links carry `class="hb no-c"` (`Apps/Mailflow/MailListPage.cs:119`, `Apps/UniversalPrint/HeldJobsPage.cs:57`) and `.p-c .no-c { display: none; }` (`PanelStyle.cs:194`): on Compact the tip names a control the person cannot see. | Kit-frozen (D3 c, P12, and P18's "content equal at every profile"); not the seat's to change. Follow-up for the next guide round: drop or mark the Refresh tip on Compact. Not a blocker for a renderer with no route. |
| F2 | Minor | `UploadResultPage.cs:28`, `:31`; `CommonStrings.cs:112` | With every item NotConfirmed and 0 uploaded the page shows `Error` and "Finished: 0 of 2 uploaded, 2 failed." while NotConfirmed means the outcome is unknown (`CommonViews.cs:37`). The row text hedges correctly; the card counts the unknown as failed. | Kit-frozen wording and tag rule (D2, D4, P03). Records follow-up for the host lane: either the host counts NotConfirmed apart, or the line words "confirmed". |
| F3 | Info | `CommonStrings.cs:118` | "check the place before you try again" names no control; the page draws no Retry (Q-B3) and P01 finds no form or button. | No action. |
| F4 | Info | STATUS DEVIATIONS (Step 0) | `(cd /; shasum ...)` in a subshell; see answer 9. | Recorded; no effect on any recorded value. |
| F5 | Info | `tests/Datasec.Suite.Panel.Common.Tests/CommonPageTests.cs:412` | The `Classes` helper is copied from `HubPageTests.cs` as the kit says but no cell calls it. Build `0 Warning(s)`. | No action (kit-directed copy). |
| F6 | Info | `CommonViews.cs:118`; `CommonStrings.cs:148` | `uploaded + failed.Count` is unchecked int arithmetic: an `uploaded` near `int.MaxValue` would wrap and print a negative total. Host-given counts, no realistic path. | No action this round. |
| F7 | Info | STATUS DEVIATIONS (Step 6) | Local publishes ran with `CI=true` (locked restore inside publish), beyond the kit's form; it matches the hosted runner and changed no output (guards equal S2's). | No action. |

Counts: Blocker 0, Major 0, Minor 2, Info 5.

## FOUND / TESTED / HOW

- **FOUND:** a clean 9-file additive commit on an unmoved main; every frozen name, markup string, mutant row and cell matches the
  kit; two kit-frozen Minors (F1 Compact Refresh tip, F2 NotConfirmed counted as failed in the card line); five Info.
- **TESTED (by reading and read-only commands):** the 9 files whole at head; the BASE files they call (PanelShell.cs, PanelHtml.cs,
  StateAction.cs, PanelStrings.cs, the four app strings files, the eight pages that draw the tipped controls, PanelStyle.cs's
  `display: none` rules, PageRuleTests.cs R07); `cmp` and sha256 of PageScan.cs; the mutant json against head; the 12 mt logs'
  totals; the compile-pass and red-proof logs; the hosted run and check-runs by GET; the lane's hosted job logs; the commit's
  parent, paths, identity, message, ASCII and word scans.
- **NOT TESTED:** no build, test or mutant run of my own (every finding was settled by reading); CodeQL (the pull request's
  check); any rendering in a real panel browser or on a device (UNMEASURED); the fit (FACT 6, DERIVED only).
- **HOW:** `git -C <clone> --no-optional-locks show|diff|log|grep|rev-list|config` against `d9d44cbd` and `98e0b42e`; `gh api -X GET`
  under OXPd's GH_CONFIG_DIR (commits/main, matching-refs, pulls, compare, actions/runs, check-runs); `python3 -I` over the diff,
  message and json; `/usr/bin/grep -i` over the lane logs; scratch only in this session's scratchpad. Nothing written in any project.

GATE B2585-X241: GO WITH FINDINGS
