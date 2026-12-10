From Tuesday, Datasec / OXPd_2. **STATUS is the channel**; a question: last line `STOPPED: NEEDS TUESDAY <q>`. **Seat X449 (kit B3019A, Lane S): BACKLOG 173 (the key usage point only) and 364 (its second half).** One commit, gate **G1**. Drafter built nothing: a failure traced to this text: STOP q.

## WHY (MEASURED by drafter B3019 at 6ca09c66, read only)
`SR` = `src/Datasec.Suite.Server/Panel/ScanRoutes.cs`, `SC` = `src/Datasec.Suite.Server/Composition/StoreCertificate.cs`, `SRM` = `src/Datasec.Suite.Server/README.md`, `CCT` = `tests/Datasec.Suite.Server.Tests/CompositionCellTests.cs`; READ ONLY: `CR` = `tests/Datasec.Suite.Server.Tests/CompositionRig.cs`.
- **173** `SC:106-117` reads the enhanced key usages (`SC:111` makes the extension, `SC:112` decodes it) outside every catch. A malformed extension throws the platform's own exception out of `Load`, the certificate (made at `SC:82`) never reaches `Refused` (`SC:192-205`), so it is not disposed, and `SRM:716` ("refuses to build, with one of these kinds") is wider than the code. The names block (`SC:125-136`) already turns any read failure into its kind.
- **364** `SR:720` says the list id is "null when it carries no value": that is the route's choice (`SharePointRoutes.cs:439`), not the factory's rule (`SR:750-753`: values need a list id; a list id without values is allowed).

## RULES (CLOSED; else a STOP question)
1. **173** In `SC`, wrap the `foreach` of `SC:106-117` (unchanged inside, indented 4 more) in `try { ... }` followed by `catch (CryptographicException)` holding T3 then `throw Refused(SuiteHostFailure.TlsNotServerAuth, certificate, issuers);`. `SC` summary: T2 is a new line after `SC:32` (`/// throw.`). `SRM:726` becomes T4. Nothing else in `SC` or `SRM`.
2. **364** `SR:720` becomes three lines: `    /// <summary>`, T1, `    /// </summary>`. No code.
```
T1     /// A SharePoint target's list id: set whenever it carries values (the factory's rule); null for any other.
T2     /// An enhanced key usage extension that cannot be read is <see cref="SuiteHostFailure.TlsNotServerAuth"/> too.
T3                 // A key usage the framework cannot read allows no server authentication; its message is not passed on.
T4   | `TlsNotServerAuth` | the certificate has an enhanced key usage extension without server authentication, or one that cannot be read (no such extension passes) |
M1 Server: a certificate whose key usage cannot be read is refused at build; list id text
M2 A certificate whose enhanced key usage extension cannot be read is now refused at
M3 build as not allowed for server authentication, and disposed before the throw, where
M4 the platform's own exception left it undisposed (cell W12). The SharePoint scan
M5 target's list id summary names the factory's rule. Backlog 173 (its key usage point)
M6 and 364 (its second half).
```
T1-T4: the text after the label and ONE space is the line, leading spaces included as shown.

## CELLS AND PREDICTION
**W12** (`CCT`, a `[Fact(Timeout = HostRig.CellTimeoutMilliseconds)]` after W11): `W12_a_certificate_whose_key_usage_cannot_be_read_is_refused_at_build_as_not_server_auth`. Make, as `CR.MakeCertificate` does (its `CellWatch.Sync("certificate")` phase, RSA 2048, public only), a certificate for `CompositionRig.HostName` (CN and one DNS name, valid now -5 min to +1 h) whose ONLY usage extension is `new X509Extension("2.5.29.37", new byte[] { 0x04, 0x00 }, false)`; `rig.Put` its PEM and key PEM; `rig.Build(CompositionRig.StoreTlsArgs())` throws `SuiteHostException` of kind `TlsNotServerAuth`, `Setting` null, message starting `Host composition refused: `. **Control** in the same cell: `Assert.ThrowsAny<CryptographicException>` on reading `new X509EnhancedKeyUsageExtension(<that extension>, false).EnhancedKeyUsages.Count` (the shape is malformed on this leg). `CCT` gains the two `System.Security.Cryptography` usings. W04, W11, `AtBuild` and the count 19 are NOT changed.
At BASE **red = W12 only** (`Build` throws the platform's exception). Mutants (run, undone, `git diff --quiet`):
- **mEkuCatch** Rule 1's try/catch removed: W12 red. Census (whole `tests/`, `TlsNotServerAuth` 1 line `CCT:78` W04 clientonly; `"clientonly"` also in W11 via `AtBuild`): both build a well-formed usage, never reach the catch: green. Expected reds: W12 only.
- **mEkuKind** the catch's kind `TlsNotServerAuth` to `TlsUnreadable`: W12 red. Census: `TlsUnreadable` rows `CCT:76-77` (garbage, otherkey) fail before the usage read: green. Expected reds: W12 only.
Any other red: STOP q. Totals: Server.Tests **+1** (PREDICTED, unmeasured); tracked files +0 (4 `M`, 0 `A`), so RULES = S2's.

## PLACES
**BASE** = S2's main. `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<lane>` = `<project>/.tools/b3019a-x449`; `<clone>` = `<lane>/clone`; `<src>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s487/d2830/kit-tools-a` (READ-ONLY; copy S6's four tools); `<briefs>` = `<project>/1_Project_Definition/Briefs`. Branch `b3019a/x449-oxpd-server-key-usage-list-id` (push only it); launch name `Datasec/OXPd2-X449`; never `cd`. dotnet `<project>/.tools/dotnet/dotnet` (10.0.404), `DOTNET_ROOT` its folder.
**OWNED PATHS** (`<lane>/gate/owned_x449.txt`; `diff --name-status --no-renames <BASE>`) exactly `M` of `SR`, `SC`, `SRM`, `CCT`. **Any other path (`CR`, `ServerHost.cs`, any `PanelPhone*`/`PhoneLink*`, any Panel project): STOP.**
**PARTITION** (breach = STOP), from both sides: this seat owns only the 4 paths above. Beside it: **X446** (Lane A: `src/Datasec.Suite.Adapters.Oxpd1.Agents/**` + its tests), **X445** (Lane P: Panel projects and 3 Panel READMEs; no Server path), **PR 294** (`build/**`, `.github/workflows/ci.yml`, root `README.md`), **records seat R454** (`BACKLOG.md`, `CLARIFICATIONS.md`). None of them names `SR`, `SC`, `SRM` or `CCT`; this seat names none of theirs: 0 shared.

## REFUSE AT ONCE (Step 0, before `<lane>` exists)
A Stamp slot unfilled or last line not `READ-WHOLE-BY-TUESDAY: DONE`; a `<src>` sha256 not S6's; `<lane>` exists; `matching-refs/heads/b3019a` not 0 (control `heads/b2836` 4); dotnet not 10.0.404; an `x449` name in `<briefs>` but this seat's; a pane S3 refuses; BASE blobs not SR `10316af6f5`, SC `40b8eba0bb`, SRM `0c3728bf53`, CCT `0cd5770d8e` (CR `42a9821b1c`).

## THE WORK
0. FIRST line of `<briefs>/2026-12-11_B3019A_X449_STATUS.md`: `PROGRESS B3019A-X449: PENDING` in 5 min; REFUSE AT ONCE; `cp -n` kit to `<briefs>`, `cmp`. Each step appends `WORKING: Step <n> <what> <clock>`.
1. **Setup**: `<lane>/{logs,scratch,_quarantine/locks,dotnet-home,gate,keep}`, tools, owned list, `<lane>/gate/commit-message-x449.txt` (M1, a blank line, M2-M6, each without its label; sha256 `f41857a88d473f20`), sha256 in STATUS; `python3 -I <lane>/clone.py '<clone>' seat`; `switch -c` at S2. **PRIOR WORK** (`gh api -X GET`): an open PR or branch on an owned path: STOP. Re-print WHY's lines (mismatch: STOP q). dotnet only via `heavy.py` (`CI=true -p:NuGetAudit=false`, restore `--locked-mode`); Server.Tests is HEAVY: `heavy.py` queues, never a STOP. Total of Server.Tests; 0: STOP.
2. **Tests first.** W12 and its usings; compile; W12 red at BASE as predicted (and its control green), else STOP. Cells runs may filter `FullyQualifiedName~CompositionCellTests`.
3. **Rules 1-2.** 0 warnings; Failed 0; Server.Tests Total = Step 1's + 1; then mEkuCatch, mEkuKind (each undone, `git diff --quiet`), reds as predicted.
4. **Chain:** `git add` the 4; OWNED PATHS by program (plant `CR`: fires; quarantine); lock files equal BASE; ONE whole run (`heavy.py`): `failed: 0`; `python3 -I build/repo_rules.py .` clean at S2's count.
5. **CHECKS:** `words.py` on message and added lines, exit 0; `(?<![A-Za-z])X4[0-9]{2}(?![0-9])` over both 0 (control `_X449_` fires); non-ASCII added 0.
6. **Commit, push, hosted.** ONE commit `-F`; configured identity only (no `git -c user.*`, no `GIT_AUTHOR_*`/`GIT_COMMITTER_*`; print `git log --format='%h %ae | %ce'`); push; `python3 -I <lane>/hosted3.py <sha40> <lane>/logs --wait --total <T+1> --rules <S2> --skipped-linux 4 --skipped-windows 21 --unit 162 --floor 162 --hardened-scan --guard-linux <S2> --guard-windows <S2>`. **Main moved** (PR 294 may land: disjoint): rebase (owned conflict: STOP), Steps 1, 3, 4 again; `--total` = moved main's + 1, `--rules` moved main's. Hosted red: STOP, never re-run.
7. **CONTEXT:** ~70% no new step; ~75% `<briefs>/2026-12-11_B3019A_X449_HANDOVER.md`, ending `HANDOVER B3019A-X449: next <step> | done <steps>`.
8. STATUS: PRIOR WORK, red-first, mutants with measured reds, NOT RUN (device, Azure); FOR RECORDS at `<sha40>`: 173 key usage point met (its other points stay open); 364 second half met (item can close). **LAST LINE:** `READY B3019A-X449: <sha40>` | `STOPPED: NEEDS TUESDAY <q>` | `BLOCKED: <why>` | HANDOVER.

## READ LIST, HEAVY, HOLDS
Whole: `<project>/CLAUDE.md`. By `awk` range at BASE (with CLAUDE.md 32590 B): `SR` 715-760, `SC` 1-136, 185-205, `SRM` 714-728, `CCT` 1-25, 73-88, 196-262, `CR` 1-35, 68-108, 130-140. Heavy: Server.Tests builds take the slot; whole run last. No device, tenant, Azure or human message; no route wiring; quarantine, never delete; no seat id in the repo or history.md entry.

## Questions with defaults
Q1 W12's control fails on a leg (the extension reads there): (a) STOP q; (b) drop W12. Q2 a red not predicted above: (a) STOP q; (b) go on. Q3 the catch must take another exception type for W12 to go green: (a) STOP q naming the type; (b) widen it.

## Stamp
- (S1) STAMP: 06:46 by Tuesday s542. Read whole with the Read tool: this kit and the B3019 report. Source lines printed by Tuesday at main 244ec064 (GET): SC 30-33, 82, 104-136, 145-163 (the finally zeroes buffers and disposes the store values, never the certificate), 192-205; SRM 714-728; SR 717-724, 746-755; SharePointRoutes.cs 439; CCT 73-88 (W12 0 hits, W11 3). WHY's sentences match. CORRECTIONS THAT WIN: (1) Step 6's '--unit 162 --floor 162' is stale: pass '--unit 166 --floor 166' (main 244ec064, hosted3 PASS read by Tuesday s542). --total is T+1 with T = 6282 (S2); +1 stays PREDICTED: Step 1 MEASURES the Server.Tests total, Step 3 must read it +1 with failed 0; if Step 4's whole run is not 6283 that alone is NOT a STOP: print the measured total, pass THAT to hosted3 --total, record both in STATUS. Any failed above 0, or any other red, stays a STOP. (2) PARTITION and Step 6's 'PR 294 may land' are history: X445, X446 and PR 294 have all LANDED (and PRs 295 and 296 after them). The GET compare 6ca09c66...244ec064 lists 19 files, none under src/Datasec.Suite.Server or tests/Datasec.Suite.Server.Tests; no other OXPd seat is live. Step 6's 'Main moved' rule still applies to any later landing. (3) Mutant census re-run against the moved main: the compare's patches hold TlsNotServerAuth 0, TlsUnreadable 0, EnhancedKeyUsage 0, CompositionRig 0, StoreCertificate 0 (control Signer 7); the expected reds stand: W12 only for each mutant. (4) Outside the catch's frame (LIMITS in STATUS, no new behaviour): an exception type other than CryptographicException from the usage read (Q3 (a): STOP naming the type), a CRITICAL malformed usage extension, and a certificate with two usage extensions; W12 tests the non-critical single shape only. (5) REFUSE's last-line rule is met by this stamp: the last line reads READ-WHOLE-BY-TUESDAY: DONE.
- (S2) BASE (main sha40; hosted Total T; guard counts; rules count): main 244ec064bad2632746f70645023d2b939e1177c8 (GET by Tuesday s542; main_checks_wait 7 of 7 green). BASE blobs at 244ec064 equal the REFUSE list: SR 10316af6f5, SC 40b8eba0bb, SRM 0c3728bf53, CCT 0cd5770d8e, CR 42a9821b1c (contents GET). Hosted on main (hosted3.py read by Tuesday s542, run 48630052471: HOSTED 244ec064...: PASS): total T = 6282 on both legs, unit 166 floor 166, skipped 4 linux / 21 windows, guards 48 linux / 49 windows, rules 1217.
- (S3) PANES AND SLOT: fleet:0 holds only %0 (Tuesday), listed by Tuesday s542. No other OXPd seat is live; the heavy slot is FREE and goes to this seat alone.
- (S4) Q-ANSWERS: Kit Q1 (a) STOP q; Q2 (a) STOP q; Q3 (a) STOP q naming the type. Drafter report Q1 (a) launch the two-item Lane S; Q2 (a) 488 gets its own kit (X445 has since landed); Q3 (a) records-close notes go to R454; Q4 (a) 256(1) and 261(3)/(4) stay open. All approved by Tuesday.
- (S5) MODEL-AND-LEVEL: claude-opus-5-5 (models_latest.json levels.opus), level opus.
- (S6) TOOLS-SHA (`<src>` files): clone.py 6dc8394528ea9f94f14a3fe15e738f7ae3e7c6d46b196d07b902750a3b688f62; heavy.py df9add82469efad09634dafcb6ae4c57f72999e909fce03799d3c2b121249c28; hosted3.py 969fe376db2f8823f29610e3989e5b341fd0bae7df91209d203281f4acae44ce; words.py 1863886bb7e2a421b7cd05ad4d9caec05fda0f996d4c7054a9874866674217ea (shasum by Tuesday s542).
- (S7) HARD-STOP (start, push-by, READY-by, stop): start by 2026-12-11 07:30 AEDT; push by 09:00; READY by 10:00; HARD STOP 10:30.

READ-WHOLE-BY-TUESDAY: DONE
