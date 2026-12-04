# VERDICT B2614: G2 gate of X258 (OXPd app pages: owed 286, 288, 300 whole, 297's PageScan part; kit B2613A), round 1 of 2

Reviewer: read-only, Opus 5.5 (re-commissioned by Tuesday s396 after s395 rotated). Clocks by `date`: start 05:28:40 AEDT
(verify folder created then, empty), last GET 05:35:04 AEDT, written 05:35 AEDT 2026-12-05.
Head `786baf15b2a9b54e7d793c53a0f8581306c5fcc6` on `b2613a/x258-app-pages-owed-286-288-300-297` (pull request 181, open,
`mergeable` true, `mergeable_state` `blocked` at 05:30:54 while its checks ran, `clean` at 05:35:04). GET `commits/786baf15`: one
parent `4842d5433e2b8557192018e4b3e7e642fbcdc79d` = `commits/main` at 05:30; `compare main...786baf15`: ahead 1, behind 0,
11 files. GH_CONFIG_DIR confirmed by `ls -d` only. Copy folder `fleet/state/s395/d2614/` already held `head.tgz`, `main.tgz`
(top folders `datasecau-OXPd_2-786baf15...` and `datasecau-OXPd_2-4842d543...`) unpacked as `head/` and `main/`, and a
`head.diff` (made at 05:27 by s395). `diff -rq main head` lists exactly the 11 kit paths; my `diff -ru` (`d2614/mine.diff`,
272 lines; 44 added, 43 removed) is byte-equal to `head.diff` (`cmp` rc 0), and is the diff read whole below. Gate tool hashes
in the lane: `mutants_x258.json` `4baa1a28...`, `edits_x258.py` `5ccb449c...`, `x258_expected.diff` `59b6038d...` = the kit's.

## Answers

1. **Yes, each tightened cell pins what 286 and 288 said it lost, and only landed bytes.**
   - **MF05** (`MailflowPageTests.cs:95`-`:101`): per outcome (4 rows: Sent, NotSent, MayHaveBeenSent, 99) one `Assert.Contains` of
     the text, `</p></div></div>\n</div>\n`, then the WHOLE footer with Inbox alone in `ftr-l` and an empty `ftr-r` (`:98`), plus
     `Count(html, "<div class=\"ftr\">") == 1` (`:99`). This is 286's "footer equality per outcome". The literal is the shell's own
     order (`PanelShell.cs:70` content + `</div>\n`, `:71` footer). Landed: green locally (`s5-mailflow` 49/0) and hosted.
   - **MN01** (`MailflowFollowUpTests.cs:14`-`:22`): the long-name row whole, from `<div class="row">` to
     `...?message=M1">Open</a></span></div>\n` (`:18`-`:20`). Every span matches `AppendRow` (`MailListPage.cs:126`-`:142`:
     ty, rn, rm/m-f, m-s, rcol c1, rcol c2 empty because `HasAttachments` false, ra/Open). This is 286's "the long-name Open link".
   - **MN04** (`:60`-`:66`): `Assert.EndsWith` of the no-body line, the Back footer, `</div>\n`, the script tag, `</body>\n`,
     `</html>\n` = `PanelShell.cs:71`-`:75` exactly (`PanelPaths.Script` = `/panel/assets/panel.js`). This is 286's "tail after the footer".
   - **TM08 / SP10** (`TeamsPageTests.cs:132`, `SharePointPageTests.cs:205`): `RowsPerPage(PanelProfile.Large)` (7; the site list
     `rows - 1` = 6) and every first-loop page rendered at `PanelProfile.Large`. This is 288's "worst case at RowsPerPage(Large)".
     DERIVED, Large is the byte-worst profile for each of the seven pages: the only profile-dependent markup in them is the row
     bound, the body class (`p-s`/`p-l`, the same length, `PanelShell.cs:14`, `:16`) and a label that differs only at Compact
     (`LibrariesPage.cs:57`). The second loop (small views at Standard, rules and CSP only) is unchanged.
   - **TM06 / SP09** renames: true. TM06 renders 5 teams and 5 channels at Standard and refuses 6 (`:114`-`:117`); SP09 renders 4
     sites, 5 libraries and 5 folder items at Standard and refuses one more each (`:194`-`:199`).
   - **SP11** counts 15 (`:244`-`:245`), summary "fifteen": true (15 arms in `SharePointStrings.Get`, `:58`-`:72`).
2. **Yes, each mutant's red is its one predicted cell; yes, each escape pair was green at BASE.**
   - Mutant rows (json `rows`), each OLD a single span in a product file outside THE FILES. `s5-mutants.out`:
     `mOutcomeInboxRight | mailflow | Total 49 Failed 3 | red MailflowPageTests.MF05 | ... MATCH | undone equal True` (3 `[FAIL]` =
     the NotSent, MayHaveBeenSent and 99 rows of the one cell MF05; stack `MailflowPageTests.cs(98,0)` = head `:98`);
     `mLongSenderOpenLost ... Failed 1 | red MailflowFollowUpTests.MN01` (stack `(18,0)` = head `:18`);
     `mTeamsListLargeOverBudget ... Failed 1 | red TeamsPageTests.TM08`, `Actual: 76148` (stack `(147,0)`, the `InRange`);
     `mLibrariesLargeOverBudget ... Failed 1 | red SharePointPageTests.SP10`, `Actual: 77882` (stack `(223,0)`);
     last line `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`. The applied-hash lines start from the AFTER hashes
     (`MailListPage.cs` `19dddc5a...` = THE FILES' AFTER).
   - Escape pairs at BASE (`s3-ep-t-*.log`): Mailflow `Total: 49 ... Failed: 0` with each of the two Mailflow mutants, Teams
     `Total: 45 ... Failed: 0`, SharePoint `Total: 69 ... Failed: 0`. Each `s3-ep-b-*` build `Build succeeded`, 0/0. By source,
     BASE's MF05 found the link anywhere, MN01 pinned the cut names only, TM08/SP10 rendered at Standard (the mutants act at Large
     only). So the landed cells pinned less, as 286 and 288 said.
   - Tests group alone (`s3-tg-*.log`): Mailflow, OneDrive, Teams `Failed: 0`; SharePoint `Failed: 1`, the one `[FAIL]`
     `SP11_...`, `Expected: 15`, `Actual: 16`. That is the red first for T8, as predicted.
   - Order: `gate.log` holds 55 `lock taken` lines, all `after 0 waits`, clocks sorted (program): escape pairs 05:07:59-05:09:05 <
     tests build 05:09:15 < tests-group runs < s4 05:10:09-:38 < s5 < mutants 05:12:36-:40 < s5b < s6 ending 05:16:21. The jobs
     are sub-second because the builds are incremental (`Time Elapsed 00:00:00.75`-`.80`) and each suite runs in about 0.06 s.
     That accounts for push at Step 0 + 14.
3. **No sentence this lane writes claims more than the code does.**
   - **D2** (`MF/README.md:41`-`:45`, `MailListPage.cs:13`-`:15`) against `PanelStyle.cs`. `.frame` 600/800 (`:22`, `:24`);
     `.cnt` top 112, bottom 108 and Large 128/116, `overflow: hidden` (`:64`, `:66`); `.pad` padding `10px 8px 0 8px` and Large
     `12px 12px 0 12px` (`:70`, `:72`: top only, bottom 0); `.row` height 58, margin `0 0 10px 0`, a 1 px border and no box-sizing,
     Large 62/12 (`:154`, `:156`). So 600-112-108-10 = 370; 5x60+4x10 = 340; 6 rows = 410; 800-128-116-12 = 544; 7x64+6x12 = 520;
     8 rows = 596 (python). Every number is right. The rows sit directly in `.pad` inside `.cnt` (`MailListPage.cs:57`-`:63`),
     with nothing else in the content part.
   - The seat's FOR TUESDAY note (counting the last row's bottom margin gives 350/532): the README's "holds whole" is about border
     boxes. The last margin lies below the last row and needs no room, so 340/520 is the right measure, and 350/532 still fits.
     No change needed (I1).
   - **D6** (four app `PageScan.cs:8`-`:9`): true. The four copies are one sha256 `b550681f...`. `diff` of the panel copy against the
     Mailflow copy shows lines 8-9 (summary) and 18 (the tag list, `"h3", "b"` more) only. The Hub, Common and Universal Print
     copies equal the panel copy (`af120ffc...`); the sentence is silent on them (I3). The sentence those four still carry is
     now false (m1).
4. **Yes, the re-wrap is word-for-word; yes, `FindSite` is gone with no reader.**
   - The Not built paragraph (BASE `:59`-`:65`, head `:62`-`:69`) has 154 = 154 words, in the same sequence (python; control:
     a dropped word differs). Its first four lines are byte-equal. The re-wrapped tail is exactly the greedy wrap at 120 (longest
     120). The lines over 120 at head are 10, 23, 30, 31, 32, BASE's own; BASE's 63 (234) is gone. Both hunks touch only
     P2's bullet and this paragraph.
   - `grep -r -i FindSite` over the head tree: rc 1 (control main: 2). `grep -r -i -F 'find a site'` at head finds only the
     unrelated tip text "find a site by its name." (`CommonStrings.cs:144`, `CommonPageTests.cs:214`). "Find a site:" is in no
     file. Readers of `SharePointText` by enumeration are only SP11 and SV05 (`SharePointV2Tests.cs:112`, the allowed-text set,
     which only shrinks). There are 0 `(SharePointText)` or `(int)` casts, and `CommonLayout.cs:57`-`:58` reads `.Search` and
     `.Open` by name.
5. **No rendered byte changed.** The product edits are a doc comment (`MailListPage.cs:13`-`:15`), README text, and the removal
   of an enum member and its switch arm that no page renders and no code reads by ordinal. No page file, shell file, stylesheet,
   route or csproj is in `diff -rq`. Locally, `Datasec.Suite.Panel.Tests` 168/0, `...Common.Tests` 61/0 and the whole
   solution `total: 4941 failed: 0` twice were green. The hosted push run had `total: 4941` x2 on both legs.
6. **PR 181's title and body are true of the diff; checks are 12 of 12 success.**
   - Title = the commit subject: "app page cells pin the Mailflow outcome footer, the long-name inbox row and the message page's
     end, and the Teams and SharePoint page budget at Large; the unused SharePoint text FindSite is removed; the Mailflow bound
     names the row border; README re-wrap; scanner copy summaries". Each clause is true (answers 1, 3, 4). It claims no rendered change.
   - `pulls/181`: additions 44, deletions 43, changed_files 11, commits 1 = the diff.
   - Body: the compare link `4842d543...786baf15` (correct) and "HOSTED 786baf15...: PASS (from the seat's STATUS)", which is true:
     `s8-hosted.out` last line, push run 47396031891 attempt 1, `total: 4941` x2 per leg, guards 48/46/49/47,
     `Ran 159 tests`, `RULES: clean (1122 files)`, CELL-WATCH 0 in all four job logs (control: `total:` found).
     The body does not carry the commit body (I4).
   - Commit: author and committer `kamil.kreiser@datasec.com.au`; message ASCII. Scans over the 44 added lines (underscore-aware,
     each control fired) found: B-number/seat id 0, `b[0-9]{4}` 0, `oxpd2` 0, person/process words 0, and non-ASCII bytes 0.
     `token|password|secret|credential|bearer|authoriz` hits 4, all the scanner name "Secrets" in the re-wrapped PageScan summary.
     No token is handled.

## CHECKS

`commits/786baf15.../check-runs` read by GET at 05:35:04 AEDT: 12 rows, **all `completed success`**.
- Push run `47396031891` (suite 128170963196): linux, windows, rules, secret-scan.
- Pull request run `47397795198` (event `pull_request`, attempt 1, suite 128175693316): linux, windows, rules, secret-scan.
- PR #181 dynamic CodeQL `47397791487` (suite 128175683266): Analyze (actions), (python), (csharp).
- `CodeQL` (github-advanced-security, suite 128175915340): success, "No new alerts in code changed by this pull request". It read
  `neutral`, "1 configuration not found", at 05:31:08 and 05:31:38 while Analyze (csharp) was in progress.

`pulls/181` at 05:35:04: open, `mergeable` true, `mergeable_state` `clean`.
**CHECKS: 12 of 12 success at Sat 5 Dec 2026 05:35:04 AEDT.**

## Findings

| # | Grade | Where | Evidence | Disposition |
|---|---|---|---|---|
| m1 | Minor | `tests/Datasec.Suite.Panel.Tests/PageScan.cs:8`-`:9` and the equal copies in `...Panel.Hub.Tests`, `...Panel.Common.Tests`, `...Panel.UniversalPrint.Tests` (sha256 `af120ffc...`, outside this lane's paths) | They still say "This copy is ahead of the app test projects' copies by div (the shell's frame) and by h3 and b; each app test project takes the copy it needs in its own change". At head (and already at BASE) the app copies hold `div` (their `:18`), so "ahead ... by div" is false. It now contradicts the new app sentence. D6's census searched only `by one tag, div`. | Records pass: file it, or fold it into 297's remaining part (lane OXK's text round). Not this lane's paths; not a fix-round item for PR 181. |
| I1 | Info | `MF/README.md:41`-`:45`; STATUS FOR TUESDAY `:184` | The seat's last-margin concern is moot. "Holds whole" counts border boxes (340/520). `.pad` has no bottom padding and `.cnt` clips, so the last margin needs no room. | No action. |
| I2 | Info | `MailflowPageTests.cs:98`, `MailflowFollowUpTests.cs:62` | MF05 and MN04 now pin the shell's own tail (`PanelShell.cs:70`-`:75`) from an app suite, by D1's design. A shell lane (OXK) that changes the tail turns them red. | Landing order as the kit says: not beside OXK. |
| I3 | Info | app `PageScan.cs:9` | "the panel test project's copy allows two tags more" is true. The Hub, Common and Universal Print copies equal it and are not named. | No action. |
| I4 | Info | `pulls/181` body | The commission says the body carries the commit body. The body opens with two blank lines, then the compare link and the hosted line, without the commit's `Co-Authored-By` line. No false claim. | Optional body edit by Tuesday. |
| I5 | Info | STATUS `:58`; `<lane>/scratch/dll-mutant1.sha` | Only the first escape pair has a lane file proving the BASE dll held the mutant (`bae2aa02...`). The other three hashes are in STATUS only. This is corroborated by the same build form compiling each mutant in the `mb-` runs (their reds). | Recorded. |
| I6 | Info | kit BLUF 1; STATUS DEVIATIONS 6 | The kit's "42 removed" is a count artefact. The diff removes 43 lines (= `pulls/181` deletions 43; my `diff -ru` 43). | Recorded. |
| I7 | Info | STATUS DEVIATIONS 1, 2 | A `(cd / && shasum ...)` subshell (read-only) and one heavy job chained with `date`/`uptime`. Process only; no measured number changes. | Recorded. |
| I8 | Info | TM08/SP10 | The Large margin is MEASURED only through the mutants (76148-70000 = 6148, 77882-70000 = 7882 bytes) for the Teams list and libraries pages. The other five pages' Large weights are UNMEASURED (no `WEIGHT` line reaches the executable's output). The pass proves each is within 65536. | No action. |

Counts: Blocker 0, Major 0, Minor 1, Info 8.

## FOUND / TESTED / HOW

- **FOUND:** one commit of 11 `M` paths on `4842d543`. Every literal of MF05, MN01 and MN04 equals the landed bytes of
  `PanelShell`, `RenderOutcome` and `AppendRow`. TM08 and SP10 render at Large, the byte-worst profile. D2's arithmetic is right
  to the pixel. D6's sentence is true; FindSite is gone with no reader; the re-wrap is word-for-word and greedy at 120. No
  rendered byte changed. The four mutants each turn exactly their cell red and leave BASE green. The PR title and body are true
  and the checks are 12/12 green. One Minor sits outside the lane: the panel-side `PageScan` copies' own summary is stale (m1).
- **TESTED (read-only):** the commission; B2603's Limits; the B2599 VERDICT for the form; kit B2613A whole (two pages); STATUS
  whole; BACKLOG 286, 287, 288, 297, 300; the diff whole; at head `PanelStyle.cs:18`-`:26`, `:60`-`:75`, `:148`-`:160`;
  `PanelShell.cs:12`-`:18`, `:55`-`:77`; `MailListPage.cs` whole; Teams/SharePoint page files by `grep -i profile`;
  TM06/TM08/SP09/SP10/SP11 bodies; `SharePointStrings.cs:54`-`:73`; `SharePointV2Tests.cs:105`-`:120`; all eight `PageScan.cs`
  hashes and the panel/Mailflow `diff`. Lane: `s5-mutants.out`, `mt-`/`mb-`/`s3-ep-b-`/`s3-ep-t-`/`s3-tg-` logs, `gate.log`,
  `s8-hosted.out` tail, four hosted job logs (CELL-WATCH, totals, guards, rules), `scratch/dll-mutant1.sha`, the gate's json rows.
  GETs: `pulls/181`, `commits/786baf15`, `commits/main`, `compare`, check-runs (3 reads), actions runs by head_sha.
- **NOT TESTED:** no build, test or mutant run of my own (no dotnet); the pull_request run's job logs (conclusions only);
  CodeQL beyond its check-runs; the publishes and guards beyond STATUS and the hosted logs; `reading.md`, `checks.py`
  and the rest of the seat's scratch.
- **HOW:** `gh api -X GET` under OXPd's GH_CONFIG_DIR; `diff -rq`/`diff -ru`, `cmp`, `sed -n`, `/usr/bin/grep -i` with
  controls, `shasum`; `python3 -I` only from `d2614/tools/` over my copies (README words and wrap, arithmetic, added-line
  scans, PageScan hashes); lane files read only. Nothing was written in any project; no credential file was opened.

GATE B2614-X258: GO WITH FINDINGS
