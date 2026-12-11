# VERDICT X461 reader B (B3051, adversarial: configuration gate and print path)
Subject: datasecau/OXPd_2 a107346e8a653f9c2ab8e4bdf5914fbe95daa5c7 on b5569e92. Clone HEAD printed a107346e. Read only; no dotnet run by this reader (seat runs relayed from STATUS).

## Subject check (by GET)
- compare b5569e92...a107346e: ahead 1 behind 0; files A LabHeldJobs.cs, M PanelHeldJobs.cs, M UniversalPrintRoutes.cs, M ServerHost.cs, A PanelLabHeldJobsCellTests.cs = gate/owned_x461.txt (5). main still b5569e92; branch head a107346e. Local diff --name-status equal.

## 1. Default (Info: holds)
- LH:24-39 Read: configuration[Key] null or "" -> NotWired (LH:28); exactly "off" ordinal -> NotWired; exactly "on" ordinal -> lab (LH:33); else SuiteHostException(InvalidOptions, Key) (LH:38). Message built from kind+key (SuiteHostException.cs:40-41), value not passed.
- Case/whitespace: ordinal compare, no Trim: "ON", "On", " on", "on " all refuse the build; none turns the lab on. List value (Key:0=on): IConfiguration returns null for a section with children -> NotWired (silently off, never on).
- Shipped config: git grep -i LabHeldJobs at a107346e hits only LH, HJ:5-6, UR:61, SV:143 (no *.json, no packaging). packaging/linux/compose.json sets only Suite__HostName, Suite__Jobs__SpoolRoot (control: Suite__ fires 3 lines); Dockerfile has no ENV (ENTRYPOINT only); no appsettings*.json or launchSettings in the tree. So every shipped/packaged host selects NotWiredHeldJobs.
- Read runs eagerly at SV:143 during build (CreateBuilder at SV:64), so a bad value refuses start, not first request.

## 2. Lab on: print path
- Other device: device is _devices.TryGet(session.Device) (LH:101); no request field selects a device. No.
- More than once per listed id: ids come only from taken session refs (UR:500-503); AddRef keeps one handle per job (PanelSessions.cs:246-258), ReadRelease refuses duplicate picks (HeldJobsPage.cs:112-118) and >1 job field, TryTakeRefs drops taken handles (PanelSessions.cs:343-346). One print per listed id per listing. (A new listing gives new prints of the same fixed job: by design, lab.)
- Id not one of the three: ordinal match against lab-test-1..3 (LH:110-120), else failed+1, no print. No.
- Unknown device: throws PanelHeldJobsException before the loop (LH:101-104) -> UR 503 TryLater. Yes, refuses before any print.
- TestPage: Encoding.ASCII.GetBytes on a fresh StringBuilder per call (LH:156,173); no static array. Fresh each call (LB08 pins two calls two arrays).
- Minor (cancellation, comment truth): IppPanelPrinter.PrintAsync (PanelPrinter.cs:59-63, pre-existing, not owned) converts EVERY exception, including OperationCanceledException, to PanelPrintException. With the host's real printer, LH:127's rethrow never fires: a cancelled request counts the current and each later lab id failed and the loop runs on; each later PrintAsync fails fast on the cancelled token (HttpMessageInvoker.SendAsync, HttpIppTransport.cs:68) so no print is sent after cancel, and the route then renders to an aborted request. LH:95 'a cancel of the request ends the release' is true only for a printer that propagates the cancel (FakePrinter), not for IppPanelPrinter. No print, no data harm; kit-prescribed shape. Follow-up only.

## 3. Reach (Info: clean)
- LH: no logger, no file, no HttpClient, no Microsoft endpoint, no URL (python scan of added lines: Microsoft/HttpClient hits only in LT usings and test client). Only reach is the existing IppPanelPrinter IPP Print-Job to the session's own device (fixed user and job names, PanelPrinter.cs:33-37). Printer exception text not passed on (LH:131-134).
- Lab off: SV:143 factory returns new NotWiredHeldJobs; NotWired unchanged (PanelHeldJobs.cs:45-54); UR 503 catches unchanged (only UR:59-62 doc lines changed). UP05/UP17 green on hosted; LB01 pins the default type. 503 behaviour unchanged.

## 4. Hosted and hygiene
- check-runs on a107346e (GET): 4 total: rules, windows, secret-scan, linux, all completed success. No CodeQL on the branch push (seat Open 1; read at the PR).
- STATUS hosted line: total 6338 both legs, rules 1229, skipped 4/21, guard 48/49, unit 168 floor 168: PASS rc 0 = Stamp (6338, 1229). Relayed, not re-run.
- Message + 424 added lines: non-ASCII 0; seat id / B-number / person name pattern 0 (control fires on B3039B X461 Kam seat; the one hex hit b364b is inside the sha in LT). Commit author/committer is the configured repository identity (normal git metadata, not message text).

## Findings
- Minor: LH:95 comment and LH:127 rethrow do not hold through IppPanelPrinter (pre-existing catch-all at PanelPrinter.cs:59-63); cancellation is converted to failed counts, no print after cancel. Not owned here; follow-up.
- Info: list-shaped value reads as off silently rather than refusing (safe direction).
- No Blocker, no Major.

VERDICT B3051B: GO
