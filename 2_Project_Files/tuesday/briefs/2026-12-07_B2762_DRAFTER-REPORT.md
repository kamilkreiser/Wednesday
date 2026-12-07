STARTABLE: YES - main is still bd13ab89; the two landings touch one owned file (SV/README.md, line 293 only), and every cited line is the same or has moved with its text unchanged; no other OXPd lane is live

# B2762 drafter report: kit B2754A re-based to OXPd main bd13ab89 (read-only drafter for Tuesday s469; first `date` 20:38:17, last 20:42:00 AEDT, Mon 2026-12-07)

## BLUF
- New kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2754A2_SEAT-X329_oxpd2-cp1-info-guide-pages.md` (10625 B; the old kit was 10585 B). It has the same 62 lines in the same places, and 7 lines changed.
- Sidecar `<kit A2>.measured` has 15 of 15 claims, re-measured at bd13ab89 or carried with a stated reason. It also holds 4 `#` rows for the re-base facts.
- `python3 -I .../tuesday/tools/stamp_check.py <kit A2>`: last line `stamp_check: 15 claims, 15 measured, 0 not measured (sidecar .../2026-12-07_B2754A2_SEAT-X329_oxpd2-cp1-info-guide-pages.md.measured)`, **rc 0**.
- Main is `bd13ab8950d19fc45ecb63b1052bdc1beca76e3a`, read by `ls-remote` at 20:38:17 and again at 20:42:00.
- Its push run is **47782716255** (ci, success). It reads total 5421, which is 5406 plus 15 cases from PRs 224 and 225. Skips, guards, rules (1145), unit (162) and floor are unchanged.
- The predicted rules count stays **1148**, because the compare shows 9 files modified and 0 added.
- The Stamp slots are empty. The last line is `READ-WHOLE-BY-TUESDAY: ____`.

## Changed facts (old -> new, instrument)
| Fact | Old (f25abc4c) | New (bd13ab89) | Instrument |
|---|---|---|---|
| BASE (line 4) | `f25abc4c...` | `bd13ab8950d19fc45ecb63b1052bdc1beca76e3a` (X328 and X330 landings in it) | `git ls-remote origin refs/heads/main` (x2); open pulls GET = 0 |
| BASE run, Step 8 | 47762954261: 5406, 1145 | **47782716255: 5421, 1145** | `runs?head_sha=` GET; job logs 146505319747 (linux), 146505319785 (windows) and 146505319269 (rules), fetched with `--allow-escape-sequences` into `s469/d2762/logs`, then grep |
| BACKLOG 324 (line 7) | 2540-2546 | **2542-2548** (header 2542; 325 at 2549) | `grep -n '^324\. '` over `<project>/BACKLOG.md` (mtime 20:13, sha256 `de8ee3dd...`, edited by records seat R435) |
| BACKLOG 393 (line 7) | 3075-3081 | **3083-3089** (394 at 3090) | same grep |
| Step 8 MAIN MOVED | X328 exception: rebase over `SV/README.md:292-293` | exception dropped: X328's hunk is in BASE (`login.microsoft.com` added at 293) | compare GET f25abc4c...bd13ab89, patch of SV/README.md |
| PARTITION (line 40) | X330 0 shared, X328 1 shared (push after it), X326 no write, planted-Hub control | X330 (PR 225) and X328 (PR 224) LANDED, both in BASE; X326, X331 and R435 READY with no repository write; no OXPd pane, no heavy slot held | closed pulls GET (224 at 08:20:48Z, 225 at 08:41:33Z); STATUS last lines; `cockpit.sh status`; `wave1-heavy.lock.d*` glob matched none |
| Q-5 (line 49) | push after X328 lands | push when green, if nothing else blocks | follows from the PARTITION row |
| Launch line (line 60) | `..._B2754A_SEAT-X329_...md` | `..._B2754A2_SEAT-X329_...md` | file name |
| Line 1 provenance | "Drafted read-only for Tuesday s466." | adds "; re-based to main bd13ab89 for s469 (B2762)." | none needed |

**Why the X328 clauses were dropped:** PR 224 is in BASE, so its 292-293 hunk is BASE text. CP1's Step 1 clones from it, so nothing is left to rebase over. Q-5's wait existed only because X328 would stop if a CP1 branch was on origin at its Step 0. X328 is READY (`1a7a1a6a...`) and has landed.

## SAME checks (at bd13ab89)
- Push run numbers:
  - Linux and Windows each print `total: 5421` (twice). Linux `skipped: 4`, Windows `skipped: 21`.
  - `GUARD: clean` prints 48 and 46 on Linux, 49 and 47 on Windows.
  - Rules job: `RULES: clean (1145 files)`, `Ran 162 tests` and `UNIT-TEST FLOOR: ran 162, floor 162`.
  - Control: the same greps over B2754's run 47762954261 logs print 5406, 4, 21, 48/46/49/47, 1145 and 162.
- `matching-refs/heads/b2754a` = 0 (control `heads/b27` = 17, which was 15 at f25abc4c). Open pulls = 0.
- Compare f25abc4c...bd13ab89: ahead 2, behind 0, 9 files, all `modified`, 0 added.
  - Files: Oxpd1Soap.cs, Adapters.Oxpd1/README.md, Panel/Hub/PhoneSignInPage.cs, Panel/Hub/README.md, **Server/README.md (+1 -1, line 293)**, and four tests (ClientTests, ScanTests, ScrubOrderTests, PhoneSignInPageTests).
  - Against the 31 rows of `owned_x329.txt`: 1 hit, `SV/README.md` (M), at 293 only. Line 18, the route table and the line count are not moved.
  - Against the paths the kit names in DESIGN, REFUSE and Step 2: 0 hits. Hub/** is on the Never list and was touched by PR 224. That changes nothing for CP1.
- Owned rows against the tree GET at bd13ab89 (not truncated, 1401 entries): 21 M and 7 P present, 3 A absent, 0 anomalies. Controls: a known path is present and a planted path is absent.
- Cited lines, each from a blob GET at both SHAs. `cmp` shows the blobs equal unless noted.
  - `TeamsRoutes.cs:37-56`: line 37 is `JoinedAsync`. It reads NotHttps, LiveSessionAsync 403 SignInAgain, OffAsync and ProfileOf. Lines 57-63 are the page query 400 General, and `:37-90` is the whole first-list body. SAME.
  - `MailflowRoutes.cs:337-340`: NotDrawnAsync, Compact 403 NotAllowed. SAME.
  - `MailListPage.cs:72`: `new ShellPlaces(RefreshLink(), ...)`. SAME.
  - `SV/README.md:18`: "...the settings page and its change answer TryLater)...". This blob differs, but only at 293, so the line is SAME.
  - `SV/ServerHost.cs:202`: `app.MapPost(PanelPhoneSignInRoutes.EntryPath, ...)`. SAME.
  - `CommonViews.cs:150`: `VersionRule` regex. SAME.
  - The seven pinner files, all blob-equal: `TeamsPlacesTests.cs:15,:35`, `SharePointPlacesTests.cs:20,:38`, `OneDriveOriginTests.cs:18,:41`, MailflowShellTests, MailflowPlacesTests, TeamsV2Tests, SharePointV2Tests. SAME.
  - `ST/PanelFakes.cs` (688 lines). SAME.
- BACKLOG texts. Records seat R435 ticked 349 and 395 and added 396 and 397, which moved the lines.
  - 324 reads `- [ ]` "Panel common option pages (after pull request 180): three duties of the host, which is not built, named for the lane that routes these pages". Unchanged, open.
  - 393 reads `- [ ]` "Server README sentence after pull request 216 (C-333): ... and omits the confirmation, which answers TryLater too". Unchanged, open. Its Where still names README line 18.
- B2721F design note sha256 starts `7c00f85fa6322d89` (B2754's `7c00f85f...`). SAME, so lines 19-27, 65-71, 84 and 103-107 stand.
- Other references, all SAME:
  - `<project>/CLAUDE.md:7` (Model line) and `:82` (squash landing rule).
  - `fleet/specs/model-routing.md:92` (row C2).
  - X316 kit `:129` (Step 6 THE CHAIN) and `:145` (HEAVY).
- PRIOR WORK at bd13ab89:
  - `CommonApp` over Server finds 0 files. Instrument: d2752's copy, whose README is cmp-equal to the f25abc4c blob, plus the only changed Server file at bd13ab89 (0).
  - Control over Panel finds 6 files, all `Apps/Common`. Neither changed Panel file is under Common, and each has 0.
  - `<briefs>` holds 0 names with `x329` (control `x328` = 2).
- Tools (S6), sha256 of `kitA-tools`:
  - clone.py `6dc83945...8f62`
  - commit-message-x329.txt `c2e9c8f3...38f2`
  - heavy.py `df9add82...9c28`
  - hosted3.py `969fe376...44ce`
  - mutants_c3.py `08e43be7...ec27`
  - owned_x329.txt `3fc68133...3053`
  - words.py `6f932dc5...cdeb`

  The full values are in the s469/d2762 scratch (`fleet/state/s469/d2762/tools_sha256.txt`). The five shared tools are **byte-equal** (`cmp`) to `<project>/.tools/b2754b-x330/gate/` (control: heavy.py against words.py differs).
- Partition and slots:
  - `cockpit.sh status` lists only `tuesday %0 alive`, so no OXPd2 pane is live.
  - `heavy-slots` = `2`, and no `wave1-heavy.lock.d*` exists.
  - `<lane>` `b2754a-x329` is absent (control `b2754b-x330` exists).
  - `.tools` lane folders modified today after 18:00: b2748a-x325 18:11, b2748b-x326 18:28, b2753a-x328 18:54, b2754b-x330 19:14, b2755r-r434 18:57, b2758a-x331 19:47, b2761r-r435 20:12.
  - STATUS last lines: X328 READY, X330 READY `6e3f17d2...`, X326 READY, X331 READY (test server VM moved to afe5ebfa, no repository write), R435 READY (records, 0 GitHub writes).
- Rules prediction: new run 1145 + the kit's 3 added files (CommonRoutes.cs, CommonPaths.cs, CommonRoutesCellTests.cs) = **1148**. No line changed.

## STOP for Tuesday (things the kit gets wrong that I could not fix)
- None blocks a stamp.
- Note 1, not changed, because the measurements did not require it. Step 8 makes a landing on an owned path a STOP. It says nothing about a landing on other paths, while the push compare demands behind 0.
  - The old kit had the same gap; the X328 rebase was its only rebase clause.
  - If main moves on non-owned paths before the push, the seat will hit `behind > 0`. It may read that as a STOP.
  - Tuesday may want S3 to say "a landing on no owned path: rebase; a conflict is `rebase --abort` and STOP".
- Note 2: `owned_x329.txt` line 1 still says "against BASE f25abc4c". It is a `<src>` tool file I may not edit. Its 31 rows are still true at bd13ab89 (measured above).

## UNMEASURED / never run
- No clone, build, test, mutant, gitleaks, dotnet or compile run.
- `dotnet --version` 10.0.404 was not re-read. It is outside the two landings.
- `words.py` was not re-run. Its sha and the message sha are unchanged, so B2754's result is carried.
- The 5421 + new-cases total, 1148 and every red/green are PREDICTED.
- The design questions B2754 left unmeasured are still unmeasured: header fit at Standard and Large, and Graph services reachable from `CommonRoutes` without an app route file.

## Outside the fences (disclosure)
- Writes:
  - The kit A2 and its `.measured`, both by temp file and `os.replace`.
  - This report.
  - `fleet/state/s469/d2762/`: logs, old/new blob copies, compare.json and txt, tree.json, cockpit_status.txt and py/.
- GitHub, all `gh api -X GET` under OXPd's `GH_CONFIG_DIR`: pulls, matching-refs, runs, jobs, job logs, compare, contents (raw), tree.
- `git --no-optional-locks ls-remote`, `cat-file -t` (missing object) and `rev-parse` in the OXPd checkout. These are reads, with no fetch.
- `cockpit.sh status` (the read verb only).
- No `cd`, no Jira, mail, Azure or printer. No secret read. Nothing deleted. B2754's state is untouched.
