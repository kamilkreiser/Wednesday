# VERDICT X461 reader A (B3051) -- whole lane. Started 15:16:29 AEDT, written 15:17:27 AEDT (both by `date`)

Read whole: commission B3051; kit B3039B with Stamp S1-S7; drafter report; seat STATUS; OXPd_2 CLAUDE.md. No dotnet run by this reader: every test/mutant number below is RELAYED from STATUS and the lane logs.

## Subject (measured)
- Lane clone HEAD `a107346e8a653f9c2ab8e4bdf5914fbe95daa5c7`; parent `b5569e9207b003ee2bddff3e8378fe98344934c3` (one parent).
- gh GET: branch head a107346e; main b5569e92 (not moved); compare b5569e92...a107346e ahead 1 behind 0; files: added LabHeldJobs.cs, modified PanelHeldJobs.cs, UniversalPrintRoutes.cs, ServerHost.cs, added PanelLabHeldJobsCellTests.cs = `gate/owned_x461.txt` (5 paths, A/M equal).
- numstat: LH +175, HJ +4 -3, UR +4 -2, SV +1 -1, LT +228.
- Check-runs on a107346e (GET): linux, rules, secret-scan, windows: all success. No CodeQL run on the branch.

## 1. Diff vs RULES 1-3 and the Stamp
- HJ lines 4-7 == T1-T4 byte-exact (program compare against the kit text); the BASE lines 4-6 are the only removal. PASS.
- UR lines 59-62 == T5-T8 byte-exact; BASE 59-60 the only removal; line 63 onward unchanged. PASS.
- SV:143 == T9 byte-exact; nothing else in SV. PASS.
- Commit message == M1, blank, M2-M5 exactly; equals `gate/commit-message-x461.txt`; ASCII. PASS.
- LH: exactly two types. `PanelHeldJobSource` (Key, Read: null check; null/empty or ordinal `off` -> NotWired factory; ordinal `on` -> LabHeldJobs over GetRequiredService<PanelDevices>/<IPanelPrinter>; else SuiteHostException(InvalidOptions, Key)) LH:14-40. `LabHeldJobs` Count 3, IdPrefix, NamePrefix, Submitted 2026-12-13Z, ctor null checks LH:49-74; List: cancel check, k=1..3 invariant, stateless LH:77-89; Release: unknown device throws PanelHeldJobsException before any print LH:101-104; non-lab id failed+1 no print LH:116-120; ONE PrintAsync(device, TestPage(), cancel) per lab id, OCE-while-cancelled rethrows, other exceptions failed+1 LH:122-135; TestPage per T-PDF, new array per call LH:145-174. No log, no other member (two private readonly fields only). LH at HEAD cmp-equal to `keep/LabHeldJobs.cs.green`. PASS.
- Nothing the kit did not name. No finding.

## 2. Comments and message true at a107346e
- LH:7-13 true (read once at build; ordinal; SuiteHostException message is "Host composition refused: {kind}, setting {Key}." -- SuiteHostException.cs:54-56 -- key, never the value). "never on the printer" (LH:9) reads oddly but is not false. Info.
- LH:42-48, :76, :91-96, :133, :141-144 true against the code.
- HJ:4-7 (T1-T4) true: SV:143 chooses through PanelHeldJobSource; NotWired default.
- UR:59-64 true: default NotWired -> 503 (UR:103-107); lab lists fixed jobs and prints one page per job. "No route of this file calls the printer" stays literally true (the print happens inside IPanelHeldJobs, which the same sentence excepts). Info.
- LT:16-22 true (FakePrinter only, synthetic ids/records). LT:222 "Standard profile": PanelDevice.Profile defaults to Standard (PanelDevices.cs:19). True.
- Message M2-M5 true against LH and SV.

## 3. Cells, red-first, mutants (RELAYED), deviations
- LB01 pins the default (CompositionRig, no key -> NotWiredHeldJobs) LT:33-39. LB02 the four rows LT:41-71. LB03 six rows, Kind, Setting, key in message, row not in message LT:73-90. LB04 command-line on resolves lab, =yes refuses by key LT:92-107. LB05/LB06 held 200 with 3 names, 3 hrefs each GET 200, pull dialog == PullPromptPage(3), press == ReleaseResultPage(3,0)/(0,3), 3 printer jobs on the session's serial with TestPage bytes LT:109-208. LB07 unknown id (0,1) no print; no device record throws, no print LT:117-131. LB08 ASCII, 602 B, sha, head/tail, xref offsets, NotSame LT:133-157. Each pins what it names.
- Not pinned (kit named no cell; Info): the OCE rethrow, List's cancel check, release order.
- Red-first (STATUS Step 3, relayed): 11 of 16 red = LB02[on], LB03 x6, LB04, LB05, LB06, LB07; LB01, LB02[absent,empty,off], LB08 pass. Matches prediction.
- Mutants (STATUS Step 4, relayed; mDefaultOn-Server.log read: failed 5 of 125): mDefaultOn LB01, LB02[absent], LB02[empty], UP05, UP17 (includes UP05 and UP17 as required); mNoPrint LB05, LB06; mUnknownSent LB07; mLenient LB03 x6, LB04. Exactly as predicted.
- Open (1) no branch CodeQL: Info. CodeQL runs at the pull request; OXPd_2 CLAUDE.md Rules make it Tuesday's to read before merge. Not a seat gap.
- Open (2) undo by cmp + git diff byte-equal instead of `git diff --quiet`: Info. The kit's literal check cannot hold with Rule 1-3 edits tracked and unstaged; LH cmp-equal to the kept green copy plus a byte-equal diff is at least as strong. Confirmed LH at HEAD equals keep green.
- Open (3) TestPage sha by fsi reflection: Info. pagesha-fsi.log shows 602 bytes, sha c32420e5...eba16, two calls different arrays; LB08 pins the same sha in-tree and passed locally and hosted.
- Info (drafter D2): lab pages print under IppPanelPrinter's fixed job name (PP:37); recorded limit.

## Findings
Blocker 0. Major 0. Minor 0. Info 7 (above).

## PR BODY
Server: a lab job source for Universal Print, off by default

What changed
- New PanelHeldJobSource reads Suite:UniversalPrint:LabHeldJobs once at build. Absent, empty or exactly off keeps NotWiredHeldJobs (every read and release fails; the pick page answers 503 list-unavailable, as before). Exactly on (case-sensitive, no trimming) selects LabHeldJobs. Any other value refuses the build with InvalidOptions naming the key, never the value.
- New LabHeldJobs lists three fixed test jobs (lab-test-1..3, "Lab test page 1..3", one page each) for every session and keeps no state. A release prints ONE fixed test page (a 602-byte, one-page A4 PDF 1.4) per lab job id on the session's own device from the host's device table, through the host's printer. An unknown device refuses before any print; an id that is not a lab job counts failed with no print; a printer failure counts failed; a cancelled request ends the release.
- ServerHost: the one held-jobs registration line now uses PanelHeldJobSource.Read. Summary text in PanelHeldJobs.cs and UniversalPrintRoutes.cs updated.

Why off by default
- The lab source prints a test page on a real device. No shipped or packaged configuration sets the key (no hit in *.json or packaging), so every installed host keeps today's behaviour unless the lab host is given Suite__UniversalPrint__LabHeldJobs=on.

Cells (PanelLabHeldJobsCellTests, 16 cases)
- LB01 host default is NotWiredHeldJobs. LB02 absent, empty, off read as NotWired; on as the lab source. LB03 ON, On, true, yes, "on,off", 1 refuse by the key, value not in the message. LB04 the host reads the switch at build; a bad value refuses the build. LB05 with the lab source: pick page 200 with its info, guide and settings links (each 200), pull dialog and release result served, three test pages printed on the session's device. LB06 a refusing printer: three attempts, result 0 sent 3 failed. LB07 an unknown id fails unprinted; a session with no device record throws before any print. LB08 the test page bytes, offsets and a new array per call.

Mutants (measured locally, each undone)
- default on for absent/empty: red LB01, LB02[absent], LB02[empty], UP05, UP17.
- lab id counted sent with no print: red LB05, LB06.
- non-lab id counted sent: red LB07.
- other values read as off: red LB03 x6, LB04.
- Red-first stub: 11 of 16 red as predicted.

Hosted (run 48710746943, attempt 1)
- linux: total 6338, succeeded 6334, skipped 4, failed 0; guard clean 48 files.
- windows: total 6338, succeeded 6317, skipped 21, failed 0; guard clean 49 files.
- rules: clean, 1229 files; unit 168, floor 168. secret-scan: no leaks, controls fire.
- Server.Tests 1274 -> 1290 (+16); whole 6322 -> 6338.

NOT RUN
- No printer: the lab M577 has not printed the test page; how a real printer takes the 602-byte PDF over IPP is unmeasured.
- The lab image's setting (Suite__UniversalPrint__LabHeldJobs=on) is unmeasured on the lab image.
- No cloud service, tenant, Microsoft endpoint, Universal Print service, browser or HP action.

Records
- Backlog 400: met through the host with the lab source on; with the default (absent, empty or off) the host still answers 503 list-unavailable.

VERDICT B3051A: GO
