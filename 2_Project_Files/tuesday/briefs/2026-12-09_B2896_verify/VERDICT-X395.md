# VERDICT B2896: G1 gate round 1 on X395 (kit B2887A), head 55b9cd581c008ef7e5f3c65652ee94b45b3cca5e

Gate B2896, Tuesday s509, Wed 2026-12-09, written 13:35 AEDT. Read-only. Before writing, the verify folder was empty (`ls -la`: only `.` and `..`). No build, no test run, no fetch, checkout or commit, no push, no comment, no message, and nothing opened under `4_Credentials` or `3_Access_Keys` (gh used the project's `GH_CONFIG_DIR` by path only).
Abbreviations: `SV` = `src/Datasec.Suite.Server`, `ST` = `tests/Datasec.Suite.Server.Tests`, `PPS` = `SV/Oxpd1/PanelPhoneSignIn.cs` at 55b9cd58, `T` = `ST/PanelPhoneSignInCellTests.cs` at 55b9cd58.

## HOW (instruments)
- Clone, read-only verbs only: `rev-parse HEAD HEAD^` gave 55b9cd58 with parent 326ff883. Also used: `log -1 --format=%B`, `diff --stat --no-renames 326ff883 55b9cd58`, `show <sha>:<path>` (PPS, T, README, ServerHost, HB/PhoneSignInPage.cs, PanelRoutes.cs, PhoneLink.cs at main), `grep -c`/`git grep` with positive controls, and `status --porcelain` (0 lines).
- GET: `commits/main` = 326ff88310d96797489f077bdf83844d1c301ac9. `compare/main...55b9cd58`: ahead 1, behind 0. The four files match the commission's list exactly: PPS +89 -225, SV/README.md +32 -33, SV/ServerHost.cs +1 -2, T +254 -325. Other reads: `actions/runs?head_sha=`, `runs/48211799735/jobs`, `jobs/<id>/logs` with `--allow-escape-sequences`, `pulls/{88,89,102,214,244,269-273}`, `pulls/273/files`, `compare/main...<six dead branches>`, and `pulls?state=open` (only 273).
- Read whole: the commission, the kit with its Stamp, stamp prep B2889, the STATUS, PPS, PhoneLink.cs at main, and T lines 1-960 (cells and helpers). Also read: the full diff of ServerHost and README, HB/PhoneSignInPage.cs lines 45-70 and 240-335, and the mutant logs.
- Per-cell assertion diff, BASE against head, by a python script over both copies of T in the scratchpad.

## Q1 Rules 1-8: TESTED, they hold
- Rule 1: `internal PanelPhoneSignIn(TimeProvider time)` is at PPS:39. `internal string Start(PanelDevice device)` is at PPS:63-85: it is not async, Sweep runs inside, it throws `PanelSignInFull` at :72, makes `PhoneLink.Create(_time)` and `_time.GetUtcNow()` at :75, and replaces at :76-80. It makes no Microsoft call, no `Task.Run` (BASE count 1, head 0), and has no linked source. `LinkedSources|QrAddress|WaitAsync|EndOf|SourcesAsync|IsHostRefusal` are gone from PPS and T (git grep: no hit in either; the hits elsewhere are unrelated files). Entry.End is at :232. Dispose (:151-154) and Sweep (:193) end their links, and so do the replace (:78) and TryLook's take (:117). Lifetime, at :32, is LinkLife + AwayLife + MatchLife + 5 min = 22 min.
- Rule 2: StartAsync at :343-347 checks `SuiteHostOptions.HostName is null`, answers 503 TryLater, and returns before Resumes, the window or Start, so nothing is held. The host is never read from `Request.Host` (0 hits in SV or ST).
- Rule 3: PageAsync at :396-410. Linked or Away renders `RenderLinkWaiting(new PhoneLinkWaitView(WaitEnd(...), codeFallback: false), ...)`. Declined, Expired and Mismatch map to their own ends. Every other state draws Refused; TryLook (:115-119) has already ended and dropped it. Every end sets `BinderCleared`. OpenAsync (:472) stays uncalled, and the build had 0 warnings (STATUS s3-build; hosted log `0 Warning(s)`).
- Rule 4: QrAsync at :417-430 builds `LinkQrPng(new Uri("https://" + host + PhoneLinkPage.PathPrefix + link), host)`. With a null link or null host it answers 404, no-store and no body (correction 5). StateAsync :443 is `LinkOf(BinderOf(context)) is not null` → 404, else the fixed PNG.
- Rule 5: `LinkOf` is at :127-134 and `FindLink` at :137-144 (`PhoneLink.Find` over every entry, under `_sync`).
- Rule 6: each of A1, A2, A3 and A4 appears exactly once in PPS (`grep -c -F` = 1 each). A1 is at :355, after the null-host check and Resumes, with the window kept and then `phone.Start(device)` at :366.
- Rule 7: `/usr/bin/grep -c -i devicecode` gives PPS 0 (BASE 11) and ServerHost 0 (BASE 2). The control `git show 326ff883:SV/README.md` gives 1, and the head README gives 0 (correction 6).
- Rule 8: `BinderAttributes` (PPS:272) is `Max-Age=1320`, and C01 pins `(int)Lifetime.TotalSeconds == 1320` (T:92). The README hunks touch only :33-35, :37 and :289-317, and the script sentence now points to `src/Datasec.Suite.Panel/Hub/README.md` with no count. CLARIFICATIONS.md was not touched (it is not in the compare).

## Q2 SECURITY: TESTED (reasoned against the code; no exploit run)
- `Start(device)`: internal. Its one caller is the routes' StartAsync (PPS:366), which is reached only from EntryAsync (:299-338): HTTPS, form, a held device, and `ProvesDevice` = Proven. The caller does not choose any link value. The per-device window (6 per 60 s) and MaxHeld 32 are as at BASE. A stolen panel key can still replace, and so end, that device's sign-in, as at BASE; this is recorded in the kit's SECURITY section.
- `LinkOf(binder)`: the binder comes from the caller's own cookie. It is compared in fixed time against every entry (PPS:164-182, `FixedTimeEquals`), and the caller gets back only its own link, and only by way of the QR PNG. The state route leaks only Linked-or-Away to the holder of the binder.
- `FindLink(link)`: no route calls it in X395 (`git grep`: tests only). `PhoneLink.Find` refuses any length other than 22 and compares in fixed time. It returns ended links, which is recorded for S2.
- QR route: any HTTPS caller with a cookie it chooses gets a PNG only for a matching binder. The host comes from config, and `LinkQrAllowed` (HB:298-312) also rejects any host other than the configured one. C24 pins this: the rig's requests go to 127.0.0.1 while HostName is `printsuite.example.test`.
- Cookie: `__Host-dsphone`, with Secure, HttpOnly, Lax, Path=/ and Max-Age 1320, equal to Lifetime.
- Link text: it reaches no page (RenderLinkWaiting draws only `<img src="/panel/hub/phone/qr">`, HB:254). It reaches no header and no log line (C10 checks the start, the QR, the script, the state, page headers and bodies, the ended page, and every captured log line). It reaches no exception text (Start throws only `PanelSignInFull`; `new Uri` takes a host that config has already validated). Every holder's ToString is fixed: PPS:161, :203, :235 and PhoneLink:314. The QR PNG is the only carrier of the link text in X395.
- Fixed-time compares are kept: the binder at PPS:175 and the link at PhoneLink:185.
- End coverage: every replace and drop calls End (:78, :117, :153, :193).
- Locks: the order is always PPS `_sync` first, then a link's own `_sync` (State, End). Create takes no lock. PhoneLink holds no reference back to PPS. StartTable's lock is never nested inside either. No reverse order exists, so a deadlock is not possible.

## Q3 Mutants: TESTED (logs/mutants.out, mb-*.log, mt-*.log)
- `MUTANTS: 4 of 4 MATCH, 4 of 4 undone equal`, rc 0. Every mutant build had 0 Warning(s) and 0 Error(s), and each mutant's Server.Tests Total was 1186.
- mDeviceCodeStart: 38 [FAIL] lines, 38 `Assert.` failures, 0 timeouts (`grep -c -i 'timed out|timeout|did not complete'` = 0). The failing assertion's line, grouped by `uniq -c` over the stack lines, is `Assert.Equal(0, rig.Entra.Starts)` in all 38. Example: C23 at T:764, Expected 0, Actual 1. The reds are the 23 expected labels.
- mQrOtherLink: C07 and C24 each fail with `Collections differ` on the PNG bytes (T:236 and T:782).
- mAwayAtLinkLife: C25 fails with ScriptTag count Expected 1, Actual 0, inside AssertWaitingAsync (T:915) called from T:800.
- mReplacedLive: C11 fails at T:369 with Expected Refused, Actual Linked.
- The `SYNTHETIC ... failure` and `SuiteHostException` lines in the mt logs come from other cells' own planted controls, not from reds.
- Census: 27 labels and 47 cases, counted from T: 18 Facts, plus 9 Theories with 29 rows. Removed: only C05, C18 and C19. Added: C23-C26.

## Q4 Cells: TESTED
- C23-C26 do not pass for the wrong reason. C23 asserts LinkChars and IsLink, that FindLink returns the same text, Linked, Polls 0 and Starts 0. C24's expected PNG is built from config HostName ≠ the request host, so a `Request.Host` build would give 404. C25 at 5:15 needs the Away branch of A3, so a `link.ExpiresAt`-only build would fail it too. C26 asserts the State is Refused after the page, not before it.
- Cells removed outside C05, C18 and C19: none.
- Assertion diff, BASE against head: each removed assertion is a device-code `Entra.Starts == n`, a `UserCode` or `devicelogin` line, or C01's `LastScope`. These were replaced by `Phone.Count`, `LinkOf` invariance, the 429 arithmetic, and `Entra.Starts == 0`. Every amended cell still reaches its check: each of the 23 starts through `EntryAsync` (T:855-872), and its last statement is `Assert.Equal(0, rig.Entra.Starts)`, which the mutant's line numbers above prove is reached.

## Q5 Hosted: TESTED by GET on this head
- Run 48211799735 (ci): head_sha 55b9cd58, completed, success, attempt 1. The windows, rules, secret-scan and linux jobs all succeeded on attempt 1.
- linux: `total: 5955` x2, `failed: 0`, `succeeded: 5951`, `skipped: 4`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)`, and `GUARD: clean (46 files; edition oxpd1)`.
- windows: `total: 5955` x2, `failed: 0`, `succeeded: 5934`, `skipped: 21`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (49 files)`, and `GUARD: clean (47 files; edition oxpd1)`.
- rules: `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`, `RULES: clean (1173 files)`.
- secret-scan: `no leaks found` x3 (590 commits, the dir, the export). `leaks found: 1` and `25` are the planted controls (PLANTED-CONTROL lines).

## Q6 INT-1: TESTED
- The commit body has an `INT-1:` paragraph: the QR leads to `/p/<link>`, which is not served yet; nothing completes until the phone page and callback land; there is to be no lab redeploy until then. No `/p/` route is mapped (ServerHost:206-213 maps only the phone entry, page, qr, script and state).
- No regression found. The on-panel Microsoft sign-in (`/panel/entry`, PanelSignIn.cs) is not in the diff, and C02 (kept) passes. The other PanelPhoneSignIn users are Oxpd1EnrolPanelKeyVerb:97, which uses only EntryPath (unchanged), and ServerHost's maps. Totals went from 5958 to 5955, which is exactly the 3 removed cells, with failed 0 on both hosted legs.

## Q7 Repository text: TESTED
- Non-ASCII bytes in the 376 added lines: 0. In the commit message: 0. The control, a planted `\xc3\xbc`, counts 2 bytes.
- B-numbers, seat ids, `seat` and coordinator names in the added lines and the message: 0. The control, `B2887A seat x395`, counts 1.
- Secret-shaped strings (`ghp_`, `password=`, `secret=`, PEM, `AccountKey=`, `sig=`) in the added lines: 0. The test values are `SYNTHETIC...` literals.
- The commit's author and committer are the clone's configured identity, as the kit requires. That is git metadata, not repository text.

## Q8 PRIOR WORK: TESTED, true
- Each of the six named heads compares ahead of main with no merge, and each matches correction (1): cb5c60e8 is PR 88, closed and not merged; 338f49e8 is PR 89, the same; 56bfaefb is PR 102, the same; 2fc662b3 and 48e49eb9 have no PR (PR 214, the rb2 branch, was merged at 464b1315); 5d68856f has no PR (PR 244, X365, was merged at a9183589).
- The STATUS records them as dead branches, not as a STOP. PRs 269-272 are merged (merge commits bc33a0fb, f810c296, 586ff295, 326ff883). PR 273 is open and touches only `tests/Datasec.Suite.Lab.Tests/Print/PrintStub.cs`, which is disjoint.

## Stamp corrections (eight): judged
1. PRIOR WORK: true (Q8).
2. MUTANT REACH: true (every red is at the Starts line). Step 2's RED showed two names, as the correction allowed.
3. HB lines: true. RenderLinkWaiting is at HB:250 and LinkQrPng at :316 (read at head; HB is not in the diff).
4. FROZEN TEXT: true by GET (PRs 271 and 272 merged).
5. QR null host: implemented (PPS:418-425).
6. Rule 7 control: BASE 1 (Q1).
7. HELPER: `SourcesAsync` is gone.
8. FOR RECORDS: README :307 is replaced by the pointer, and the lock order is verified (Q2).
None of the eight is wrong.

## FOUND
- **F1 Minor** (PPS:343-347, PPS:418-419; instrument: read plus a cell census). Neither null-host branch has a cell or a mutant: Rule 2's 503 at a start, and QrAsync's 404. The seat recorded this as its own D6. The code is right by reading, but no test would catch a regression. RECOMMENDATION: give S2 a cell with `Suite:HostName` unset that expects 503, no Set-Cookie and Count 0.
- **F2 Info, for S3/S4** (PPS:114-119). TryLook reads `Link.State` and then calls `End()` in two separate link-lock sections. No harm in X395, because no Pick or callback route exists. Once Pick is served, a Pick that lands between the read and the End could hand over the code (Matched) while the printer draws Refused. Make the read-and-end one atomic link operation before S4.
- **F3 Info** (PPS:343). The null-host check comes before Resumes, so with no host a resume POST also gets 503. This follows Rule 2's "nothing held", and it is the seat's own D5. No action needed.
- **F4 Info** (PPS:469, A3). While Away, the script window runs from the entry's start + 15 min, not from the spend + 10 min. This is benign, per B2889 F14. Record it.
- **F5 Info, already recorded for S2.** FindLink returns ended links. Once phones scan, `/p/<link>` will sit in the hosting request-path logs: with this head, the scan is a 404 on an unmapped path, and that path is logged at Information. This is the first place link text would reach a log.
- **F6 Info** (T:646). C22's "after-start" rows use `Phone.Count`, which cannot by itself see a wrongful replace. The start-window arithmetic that follows (5 starts, then 429) still catches one, so the cell is not weakened in effect.

## NOT TESTED
- No build, test or mutant run by this gate. The STATUS's local figures (5958 → 5955, 1189 → 1186, gitleaks staged, words.py, the publishes and release_guard) are taken from the logs, not re-run. CodeQL was not run (STATUS says so too). Nothing on a printer, a phone or Entra. The null-host paths have no cell (F1). Concurrency is reasoned, not stressed.

GATE B2896-X395: GO WITH FINDINGS
