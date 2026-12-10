STARTABLE: YES after the stamp, and THIN. Kit X449 (Lane S) carries 173 (the key usage point: code, one cell, a README row) and 364 (its second half: one doc line). That is 4 owned paths, all `M`, one new cell W12, two mutants. No route wiring, no Panel path, no device. Ten of the twelve sweep items were dropped on a whole read (see below).

# B3019 DRAFTER REPORT: OXPd_2 Lane S Server panel routes (X449)

Drafter B3019 (claude-opus-5-5). Reads ran Fri 2026-12-11 01:22:00 to 01:28:57 AEDT (`date`). Writes: the kit, its `.measured` file and this report. Scratch: a read-only-use clone at `/private/tmp/claude-501/s/694832471137/scratchpad/b3019/m` (cloned locally from the x446 lane clone and checked out detached at 6ca09c66; no network write verbs). The kit file did not exist at start. Marks used: MEASURED / RELAYED / DERIVED / PREDICTED.

## Outputs
- Kit `2026-12-11_B3019A_SEAT-X449_oxpd-lane-s-server-panel-routes.md`: 9796 B. Stamp S1-S7 `____`; last line `READ-WHOLE-BY-TUESDAY: ____`.
- Sidecar `.measured`: 13 claims, 13 measured. `stamp_check.py` gives rc 0 in launch mode and rc 0 in stamp mode (`STAMP_CHECK_REPO` = my clone at 6ca09c66; it passes on rule (a) RANGES).
- **Seat read list** (`git show 6ca09c66:<path> | awk` ranges, `wc -c`): 20424 B of ranges plus CLAUDE.md 12166 B = **32590 B**. With the kit (9796 B) it is 42386 B, under 60 KB.
- **My own read list** (`wc -c`): the commission 5000, the sweep 15274, the template 13192, the B3011 report 8196, ANSWER-1 960 and the project CLAUDE.md 12166, which comes to 54788 B. On top of that: the 12 Lane S items plus 488, read whole and extracted by program (40533 B); CLARIFICATIONS C-375 to C-388 (lines 4354-4441); and the source ranges named below.

## Facts measured
- Main is `6ca09c66f07b1ead1bec3a23fc2910fdea10f589` (gh GET at 01:22:10, as expected). The only open PR is 294 (`b3013a/x447-oxpd-release-guard-long-frame`). X445's STATUS reads `READY B3011A-X445: 2221894a…`, X446's reads `READY B3012A-X446: 1a561f2f…`. Neither is merged.
- `<project>/.tools/b3019a-x449` is absent. `matching-refs/heads/b3019` gives 0 (control b2836 gives 4). There are 0 `x449` names in Briefs (control x445: 2). heavy-slots = 2. dotnet = 10.0.404. The `<src>` sha16 values are clone 6dc8394528ea9f94, heavy df9add82469efad0, hosted3 969fe376db2f8823 and words 1863886bb7e2a421, the same as X445's S6.
- 173: `StoreCertificate.cs:106-117` reads the key usages outside any catch. `:82` makes the certificate and `:192-205` is `Refused`. The names block at `:125-136` already maps any read failure to its kind. README `:716` says "refuses to build, with one of these kinds". The census over the whole `tests/` tree: `TlsNotServerAuth` appears on 1 line (CCT:78), `TlsUnreadable` on 2 (CCT:76-77) and `EnhancedKeyUsage` only in the CompositionRig builder. `W12` has 0 hits (control W11: 1). W11's count of 19 is 16 + 3 and W12 leaves it unchanged.
- 364: `ScanRoutes.cs:720` describes the route's choice (`SharePointRoutes.cs:439`). The factory's rule is `:750-753`. The first half landed with PR 213 (records note).

## Frozen texts checked at drafting
- Commit message M1-M6 is 447 B, sha256 `f41857a88d473f201744d02f8f3a6fa17a13fe7e07ead4e9a887097ff5501a88`. Rebuilt from the kit's M lines by program, it gives the same sha16 `f41857a88d473f20`. `words.py` gives `WORDS: clean (2 files)` (message and T1-T4, extracted from the kit), rc 0. `words.py --control` gives `CONTROL FIRED: 13 of 13`. The seat-id regex `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` finds 0 in the message and 0 in T1-T4; its control `_X449_` finds 1.
- T1-T3 are doc and comment lines of 111, 115 and 119 chars, all at most 120. T4 is a README table row of 163 chars; its neighbour row 726 is already 135.
- Counts: Server.Tests +1 (W12) is **PREDICTED, unmeasured**. Tracked files +0 (4 `M`, 0 `A`), so the rules count is unchanged.

## Lane S items: in, dropped, why
In: **173** key usage point (F2 of its review: undisposed certificate, README wider than code). **364** second half.
Dropped:
- **200**: this is the OXPd 1.x agent route (`ServerHost.cs:82`, `Oxpd1/AgentHandlers.cs`), not a panel or composition file. AgentHandlers.cs was a PR 292 file and is item 462's subject. The body time-out question belongs to the sign-in slice.
- **246**: (1) is answered at main: `TryOpen(session, sessions.IsLive, …)` and the Ended branch of StartScanAsync. (3) is by design: the receiver summary at `ScanRoutes.cs:23-24` says "the scan is left as it is (no secret has been checked)". (4) needs a tenant and (5) a device. This is records work.
- **252**: (1) needs a device and (4) needs a stub-device lane. (2) and (3) were answered by PR 117. For (6), my reading says the broker refusal never reaches the route: `GraphClient.cs:536-552` turns any token-source exception into `GraphCallException` Unauthorized, which `PanelRoutes.cs:527` takes as 503 TryLater. That code has been there since 977cbeb (2026-11-21), before PR 110, so the review's 500 is refuted by reading. No cell can place the broker's end between the page check and the download without a product seam. This is records work.
- **256**: (1) is a product question (whether to forget the scan before the wipe), and the wipe sits in `Datasec.Suite.Jobs/ScanReceiver.cs`, not in Server. (2) and (3) are records.
- **261**: (2) is information. (3) needs a seam to force the race. (4): `EndSession` (`PanelRoutes.cs:759-772`) needs the receiver and spool to wipe the session's jobs, so there is no safe change.
- **266**: (3) is met by N24 (`PanelSignOutDeviceTests.cs:215`, PR 143, 030e7ac). (4) and (5) were met by PR 143 (its 12-09 note). (1) waits on a device run. This is records work.
- **314**: what is left is in Panel files (`UniversalPrintStrings.cs`, the app README), which are X445's partition. The On behaviour is owed to the sign-in path, and the console flow is a design question.
- **367**: the host half needs the release wiring. `JobMap` has 0 references in `src/Datasec.Suite.Server` (control: 3 files in UniversalPrint/Release). The job source is not wired (item 392 is the product owner's design).
- **403**: the text is in Panel `CommonStrings.cs` (X445's partition), and it needs either a wording choice or a new kind.
- **415**: the cells landed (PR 247, DO01-DO05). F4-F6 are owed to part 2. No production code opens a draft: `PanelJobDrafts` has 0 `Open` callers in `src`, while the control `Drop`/`DropSession` has 1 each.
- **488** (your X445 S4 Q3 a sent it here): it needs `PanelShell.cs` (Panel) plus every route to pass the session's apps. Panel is X445's partition, and X445 is READY but not merged. See Q2.
No item needs a Kam word, Azure or an HP answer, and none touches an in-flight path.

## Questions for Tuesday (defaults)
- **Q1** Launch a two-item Lane S? Default **(a)** yes. It is cheap: one Server.Tests heavy run plus the whole run, and it runs beside X445, X446 and PR 294 with 0 shared paths. (b) would fold it into the 488 kit later.
- **Q2** 488: default **(a)** its own kit after X445's PR lands, owning `PanelShell.cs` and the Server routes that draw the rail. (b) would add a Panel overload now and do the wiring later.
- **Q3** Default **(a)** add the records-close notes for 246, 252(6), 266 and 415's cells to R454's next pass. (b) leave them.
- **Q4** 256(1) and 261(3)/(4): default **(a)** leave them open. Each is a product order or a seam choice.

## UNMEASURED / PREDICTED
- No build. W12's red at BASE, its control, and the two mutant reds are PREDICTED. That the platform throws `CryptographicException` on `{0x04,0x00}` is relayed from the review (macOS) and unmeasured on Linux and Windows. If a leg reads it without throwing, the extension holds no server-auth usage and the refusal is still TlsNotServerAuth. Kit Q1/Q3 cover this.
- The BASE Server.Tests Total and the hosted T are unmeasured (S2 is Tuesday's).

## Outside the fences
None crossed. Git on the project: `cat-file`, `rev-parse`, `log`, `show` and `grep` only, read verbs. Write verbs (`clone`, `checkout`) ran only in my scratchpad clone. One hook refusal ran nothing: a clone/checkout command that used a `$S` variable path. GitHub: `gh api -X GET` only, under OXPd_2's GH_CONFIG_DIR. One `dotnet --version`. I opened no `4_Credentials` or `3_Access_Keys` file and used no `cd`.

DRAFTER B3019: DONE
