# VERDICT X474 reader A (B3075A): G1 round 1, whole lane. Fri 11 Dec 2026, `date` at start 19:02:16 AEDT, checks done 19:03:29 AEDT.

Read whole: commission B3075; kit B3065A (64 lines, stamped, last line READ-WHOLE-BY-TUESDAY: DONE); TUESDAY-RULINGS (P1-P10); ANSWER-1; DRAFTER-REPORT; seat STATUS (last line `READY B3065A-X474: e0db5877...`); project CLAUDE.md. Read-only: `gh api -X GET` (project GH_CONFIG_DIR), `git --no-optional-locks` show/diff/rev-parse/status in the lane clone, the lane's gate/, scratch/, logs/. Nothing built or run by this reader; every test number below is RELAYED from STATUS and the lane's logs.

## Subject by GET (19:02:32)
- main `111a61569bf4e4625b97947ef26a22d304795754` (unmoved); branch `b3065a/x474-oxpd-flow2-phone-badge-core` = `e0db58777ec0a7599b3c74affa1fd7fde1181fc5`; compare: ahead 1, behind 0, 6 files, 866+ / 2-; one commit, parent 111a6156; author and committer `kamil.kreiser@datasec.com.au` (the repository identity). Open PRs 0.
- File list (GET): `added src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgeContracts.cs` (+113), `added .../PhoneBadge/PhoneBadgePolicy.cs` (+64), `added .../PhoneBadge/PhoneBadgeRegistry.cs` (+192), `modified src/Datasec.Suite.SignIn/README.md` (+48 -2), `added tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs` (+70), `added tests/Datasec.Suite.SignIn.Tests/PhoneBadgeRegistryTests.cs` (+379). Equals the kit's OWNED PATHS (M SR; A PBC, PBP, PBR, PPT, PRT) exactly: no csproj, lock, slnx, no STOP-list path.
- Check-runs at e0db5877 (GET 19:03:29): total 4: linux, windows, rules, secret-scan all `completed success`.
- Clone HEAD = e0db5877, worktree clean.

## 1. Diff against kit + rulings + ANSWER-1
SPEC 1 (PBC): three enums with values and order as SPEC (`Off = 1`, `NfcRead = 1`, `Enrolled = 1`, ...); `VerifiedPhoneUser` and `PhoneBadgeRegistration` `public sealed record`, masks `[phone user]` / outcome name (PBC:75, :84); three seam interfaces with SPEC signatures, `public` (P1); `RandomPhoneBadgeIdSource` sealed, `RandomNumberGenerator.Fill` (PBC:112). Matches.
SPEC 2 (PBP): `Key` (PBP:13), `Refused` text equal to the kit's character for character (PBP:16); `Parse` null/empty/`off` -> Off, `nfc`, `nfc-or-phone`, ordinal `string.Equals(..., Ordinal)`, no trim (PBP:30-48, :63); `new ArgumentException(Refused)` (no param name, so `Message` is exactly Refused); `Allows` switch with `_ => false` (Off, undefined rule), BleRead under no rule, undefined evidence false (PBP:55-60). Matches.
SPEC 3 (PBR) with S4's P4 clarification: null args `ArgumentNullException` (PBR:33-37); 1 ms..10 min (PBR:38); `DefaultStepTimeout` 30 s (PBR:52); null token throws, then Off -> Disabled, empty -> NotVerified, nothing called (PBR:64-73); one bounded verify; null / throw / non-canonical ObjectId (36 chars, lower hex, hyphens 8-4-4-4-12, plus `TryParseExact "D"` and `!= Guid.Empty`) / blank or >128 name -> NotVerified (PBR:81, :116-137); one `Next` of 16 bytes, `Convert.ToHexStringLower`, `IsCard` else Failed (PBR:86-90, :140-145); one bounded enrol with `user.ObjectId` as verified; Enrolled/LimitReached/HeldByAnother/else Failed, throw Failed, bound TimedOut (PBR:92-109); caller cancel propagates (only `TimeoutException` caught, PBR:177). Matches.
SPEC 4 (SR): bullet replaced with the kit's sentence verbatim (re-wrapped, SR:104-105); section `## Phone badge (flow 2, server half)` appended with SPEC 1-3 in plain words, host does not use it, nothing reads the key, and the three LIMITS the kit names (seam-only token, BLE refused, keyboard-wedge NFC/BLE). Matches.
Cells: BG01-BG11 as kit:19; BG12 (four shapes: braces, no hyphens, spaces, upper case; NotVerified, ids 0, store 0) and BG13 (blank name, >128 name, store answer 99 -> Failed, caller cancel -> OCE) as S4; card-rule row named as a limit in STATUS and README (S4 allows). 31 cases counted at the head: 3+2+5+1 +1+1+4+3+1+1+1+4+4.

Changes none of kit/rulings/ANSWER-1 names (all judged Info, none a scope breach):
- I1 README adds three limits beyond the kit's three: an enrol completed after the bound is not undone; the card-rule check cannot fail through the public surface; the 30 s bound is a placeholder (UNMEASURED). All true at the head; the second is the S4/P4 limit, the other two are STATUS's "BEHAVIOUR NOT IN SPEC".
- I2 `PhoneBadgePolicy` has a private constructor (only `Parse` builds one); `StepAsync` runs each seam call under `Task.Run` gated by a TaskCompletionSource so the bound is armed before the call starts (PBR:152-182). Implementation detail inside the SPEC, not new surface.
- I3 BG12 asserts its precondition that a lenient `Guid.TryParse` takes each shape (PRT:187), so the cell proves the strict form is what refuses. Not in the kit; strengthens the cell.

## 2. Comments, README lines, commit message TRUE at the head
Checked every doc comment in PBC, PBP, PBR, both test files, the 48 README lines and the commit body against the code above. True, except:
- **M1 (Minor) PBC:49** `Failed`: "The badge could not be drawn, or the store threw ...". At the head the only path that reaches Failed for the draw is the `IsCard` check, which README's own limit says cannot fail; an id source whose `Next` throws is NOT turned into Failed, the exception leaves `RegisterAsync` (PBR:86, :143, no catch; STATUS "BEHAVIOUR NOT IN SPEC" records it). So "could not be drawn" describes no reachable Failed path and reads as covering the throw case it does not cover. Fix in a follow-up: "The drawn badge id failed the card rule (a guard), or the store threw ..."; or catch the throw as Failed (a SPEC change, Tuesday's).
- **I4 (Info) README "The caller's cancellation cancels the call and propagates" / PBR:59-60, :149-150**: true for a cancel during a call. A token ALREADY cancelled when a step starts (caller passes a cancelled token, or cancels in the gap after verify returns) still invokes the seam once with that cancelled token (PBR:170-171: `WaitAsync` returns cancelled at once, then `start.SetResult()` releases the `Task.Run` body), while the outcome is OCE. A store that ignores its token could keep a badge the caller never sees; same class as the README's recorded timed-out-enrol limit. Not wrong as written; worth one `cancellationToken.ThrowIfCancellationRequested()` before `Task.Run` in the wiring lane.
- Commit message (GET): frozen subject verbatim; body names the setting and its three values, all seven outcomes, the seams, masks, README, "Cells BG01-BG13 ... 31 cases", "Nothing has run against a phone, an app, a reader or a tenant". All true. It attributes no ruling to anyone (S1's "Tuesday's, not the product owner's" is not contradicted).
- Hygiene, measured by this reader in python `re` over the 866 added lines and the commit message: `X4nn` 0, `B3nnn` 0 (controls `_X474_` 1, `B3065A` 1; `0x401` 0, `0xB3065` 0); seat/role/person words (seat, tuesday, wednesday, friday, kam, kreiser, kamil, lane, drafter, coordinator, product owner) 0; non-ASCII 0. Test data uses `contoso.test` names from the existing `Fakes.cs` (synthetic, not persons).

## 3. Gates relayed (STATUS + lane logs; not re-run here)
- Whole run local: total 6370 = 6339 + 31, failed 0, succeeded 6366, skipped 4 (`logs/whole-test.log`). Hosted run 48739982364: linux 6370 / 6366 / skipped 4 / failed 0; windows 6370 / 6349 / skipped 21 / failed 0; 0 warnings; guards 48 / 49; unit 168 floor 168; RULES clean (1234 files) = 1229 + 5; secret-scan clean; `HOSTED e0db5877...: PASS` (`logs/hosted.out` last line). Kit predicted 23 new cases; S4 added BG12 + BG13 (8 rows) unpredicted-by-count; ANSWER-1 fixed 31 / 6370 / 1234: equal.
- SignIn.Tests 62 -> 93, failed 0, including after the comment-only rewording (`logs/final-test.log` total 93 failed 0).
- Red-first under stubs: 31 of 31 red (`logs/stub-test.log`), = S4's "every BG case red".
- Mutants (`scratch/mutants.py`: each a one-site string replace asserted unique; `logs/mutants.out`): mBleAllowed reds BG04 only (= kit); mOffIgnored BG05 only (= kit); mEmptyGuidTaken (drops `&& parsed != Guid.Empty`) BG07 row "empty identifier" only (= kit); mUpperHex (`ToHexString`) 6 failed = BG06, BG08 x3, BG09, BG13 row "store answer outside its kinds" (= ANSWER-1's corrected P2 set plus an S4-allowed BG13 row). BG12 green under all four (expected: none of the four touches the canonical-form loop). Each undone, files cmp equal to keep/real.
- L02 (`LimitTests.cs:44`) untouched by the diff and green in the run.

## 4. PR BODY (draft)

## PR BODY

**SignIn: phone badge proximity setting and registration core, off by default**

### What changed
- New `src/Datasec.Suite.SignIn/PhoneBadge/` (namespace `Datasec.Suite.SignIn.PhoneBadge`), a pure part of the existing, unwired `Datasec.Suite.SignIn` library:
  - `PhoneBadgePolicy`: the administrator's setting `Suite:PhoneBadge:Proximity`. Absent, empty or exactly `off` = `Off` (the default: the feature serves nothing); exactly `nfc` = `NfcOnly`; exactly `nfc-or-phone` = `NfcOrPhoneApproval`. Ordinal, no trimming; any other value throws `ArgumentException` with a fixed message naming the key, never the value. `Allows(evidence)`: `NfcOnly` takes an NFC read only; `NfcOrPhoneApproval` an NFC read or an approval on the phone; a BLE read is taken under no rule; an undefined value never.
  - `PhoneBadgeRegistry.RegisterAsync(token)`: `Off` -> `Disabled`, empty token -> `NotVerified` (nothing called); one bounded token verify through a seam (null, throw, object id not in canonical lower-case GUID form or the empty identifier, sign-in name blank or over 128 characters -> `NotVerified`); one draw of 16 random bytes as 32 lower-case hex (passes the card rule); one bounded enrol through a store seam (`Enrolled` with the badge id; `LimitReached`; `HeldByAnother`; throw or unknown answer -> `Failed`). A bound reached -> `TimedOut`; the caller's cancel propagates. Only `Enrolled` carries the badge id.
  - Contracts: the three enums, `VerifiedPhoneUser` and `PhoneBadgeRegistration` (fixed-mask `ToString`), seams `IPhoneTokenVerifier`, `IPhoneBadgeStore`, `IPhoneBadgeIdSource`, and `RandomPhoneBadgeIdSource` (`RandomNumberGenerator.Fill`).
- `src/Datasec.Suite.SignIn/README.md`: the phone-sign-in bullet narrowed; new section "Phone badge (flow 2, server half)" with its limits.
- Tests: `PhoneBadgePolicyTests` (BG01-BG04) and `PhoneBadgeRegistryTests` (BG05-BG13), 31 cases against fakes and the test clock.
- No csproj, lock, solution or workflow change.

### Why
The product owner asked (2026-12-11) for the second phone app, the OXPd path, with proximity levels the administrator chooses: "NFC is absolute, authentication is not bad alternative. Admin chooses whether to enforce one or the other." No phone-app code base of ours exists, so this change builds the server half's core that such an app will call: the administrator's level and the badge registration, off by default. The level names, the BLE refusal and the canonical object-id rule are the coordinator's rulings, not the product owner's; BLE stays refused at every level until the product owner rules on it.

### Measured (relayed from the build session; not re-run by the reviewer)
- `Datasec.Suite.SignIn.Tests`: 62 -> 93, failed 0. Whole solution local: 6370 (= 6339 + 31), failed 0, skipped 4. `build/repo_rules.py`: clean, 1234 files (= 1229 + 5).
- Hosted run 48739982364 at `e0db5877`: linux 6370 / failed 0 / skipped 4; windows 6370 / failed 0 / skipped 21; 0 warnings; guards 48 / 49; unit 168 (floor 168); rules clean (1234); secret-scan clean. Check-runs linux, windows, rules, secret-scan: success.
- Red first: under compile-only stubs all 31 new cases red. Mutants, each red on its target: BLE allowed under `nfc` -> BG04; Off check removed -> BG05; empty GUID accepted -> BG07 (empty identifier row); upper-case hex -> BG06, BG08 (3 rows), BG09, BG13 (unknown store answer row). BG12 green under all four.

### NOT RUN
No HTTP route, no phone, no app, no reader (NFC or BLE), no tenant or Microsoft call; no device or Azure action. The 30 s step bound is a placeholder (UNMEASURED).

### For records (later lanes)
- Telling an NFC read from a BLE read when both arrive as typed keys through a keyboard-wedge reader (wiring).
- The HTTP route a phone calls and the host reading `Suite:PhoneBadge:Proximity` (after the Server csproj and ServerHost changes land).
- The real token check (audience = the server's app registration, test registration only), plus audience, replay, rate-limit and badge-id-as-bearer-credential handling.
- The CSA store adapter (`CsaStore.EnrolCardAsync`; phones share the 15 card entries).
- The native app: held.
- BLE: refused at every level until the product owner rules.
- Known behaviour: an id source that throws is not caught; an enrol the store completes after the bound is reported `TimedOut` and not undone; a step started with an already-cancelled token still invokes its seam once with that token.

**Not deployed; not wired.** The host does not reference this library; nothing reads the setting.

## Findings
- Blocker: none. Major: none.
- Minor: M1 (PBC:49 `Failed` doc names "could not be drawn", which no reachable path turns into Failed; a throwing id source escapes as an exception).
- Info: I1 extra README limits (true); I2 private ctor / Task.Run gating (inside SPEC); I3 BG12 precondition assert; I4 already-cancelled token still invokes the seam once.

VERDICT B3075A: GO
