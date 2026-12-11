# VERDICT X474 reader B (adversarial, security), commission B3075, OXPd_2 branch b3065a/x474-oxpd-flow2-phone-badge-core

Reader B, Opus. Started Fri 11 Dec 2026 19:02:18 AEDT (`date`); written 19:04:03 AEDT onward (`date`). Read only: `gh api -X GET`
(project GH_CONFIG_DIR by path), `git --no-optional-locks show/diff/log` in the lane clone, the lane's `gate/`, `scratch/`,
`logs/`. No test or build run by this reader: every run below is RELAYED from the seat's STATUS and its lane logs.
Read whole: commission B3075, kit B3065A, TUESDAY-RULINGS (S4), ANSWER-1, DRAFTER-REPORT, seat STATUS, project CLAUDE.md;
the three product files, two test files, README diff and commit message at e0db5877, whole.

## 0. Subject by GET (19:02:30)
- main `111a61569bf4e4625b97947ef26a22d304795754`; branch head `e0db58777ec0a7599b3c74affa1fd7fde1181fc5`; compare: ahead 1,
  behind 0. Open PRs 0 (19:04).
- Files (6): `A src/Datasec.Suite.SignIn/PhoneBadge/PhoneBadgeContracts.cs` +113; `A .../PhoneBadgePolicy.cs` +64;
  `A .../PhoneBadgeRegistry.cs` +192; `M src/Datasec.Suite.SignIn/README.md` +48 -2; `A tests/Datasec.Suite.SignIn.Tests/PhoneBadgePolicyTests.cs` +70;
  `A tests/Datasec.Suite.SignIn.Tests/PhoneBadgeRegistryTests.cs` +379. Equal to the kit's OWNED PATHS (M SR; A PBC PBP PBR PPT PRT); nothing else.
- Commit identity: kamil.kreiser@datasec.com.au author and committer (repo identity), one parent.

## 1. The three levels: can `off` or `nfc` be satisfied by a phone proof, a bad value, case, white space or a default?
No, in this code. Paths:
- Default / missing: `PhoneBadgePolicy.cs:32` null or "" -> `Off`. The default is the most closed level (registration Disabled, `Allows` false for all).
  A default can only fail CLOSED.
- Malformed, case, white space: `PhoneBadgePolicy.cs:37,42,63` exact ordinal match, no trim; anything else `:47` throws
  `ArgumentException(Refused)`. "NFC", " nfc", "nfc ", "   ", "on", "ble" all throw (whitespace-only is not IsNullOrEmpty, so it
  throws rather than silently going Off: fail loud). No value is coerced to a wider level.
- An undefined rule: the constructor is private (`:18`), only `Parse` builds a policy, so `Rule` is always one of the three; the
  `_ => false` arm (`:59`) closes Off and anything undefined.
- `nfc` vs phone proof: `:57` `NfcOnly => evidence == NfcRead`; PhoneApproval and BleRead false. `nfc-or-phone` `:58` takes NfcRead
  and PhoneApproval only; BleRead false under every rule (Q2 default). Undefined evidence (0, 99) false (`:57-59`).
- `off` at registration: `PhoneBadgeRegistry.cs:65-68` returns Disabled before the token check and before any seam call (only the
  null-token guard `:64` precedes it).

## 2. Inputs a caller chooses; masks; leaks
- token (phone-chosen): null -> ArgumentNullException naming the parameter only (`Registry:64`); "" -> NotVerified, nothing called
  (`:70-73`); otherwise passed only to the verifier seam (`:75`). Never stored, logged, or put in a message.
- ObjectId and SignInName (verifier-stated, so attacker-influenced through a weak verifier): `IsCanonicalObjectId` (`:116-134`)
  requires length 36, hyphens at 8/13/18/23, lower-case hex elsewhere, then `Guid.TryParseExact(.., "D")` and not `Guid.Empty`;
  no throw is possible (no Parse, no indexer past length). A failure returns NotVerified at `:81-84` BEFORE the id draw (`:86`)
  and the enrol (`:92`): S4 P4 met (outcome NotVerified, no throw, nothing stored). BG12 asserts it for braces, no hyphens,
  spaces, upper case, and also asserts each shape IS accepted by lenient `Guid.TryParse` (so a lenient-parse regression reds it).
  Name: `IsUsableName` (`:137`) not blank, <= 128.
- Badge id: server-minted, 16 bytes CSPRNG (`Contracts:112`), 32 lower-case hex (`Registry:144`); returned only on Enrolled
  (`:105`); every other outcome null.
- Seam exceptions: `catch (Exception)` inside the step (`:164-168`) turns any seam throw into NotVerified/Failed; the exception
  object and its message never leave. No unobserved task exception (the running task catches all).
- Messages: `Refused` names the key, never the value; `ArgumentOutOfRangeException(nameof(stepTimeout), fixed text)` carries no
  ActualValue. `VerifiedPhoneUser.ToString()` = `[phone user]`; `PhoneBadgeRegistration.ToString()` = outcome name (`Contracts:75,84`);
  the private `StepResult<T>` record struct is never printed. No logging reference (L02 green, relayed).
- Timestamps: none taken from a caller; the only time input is the host's `TimeProvider` and a constructor-range-checked bound
  (1 ms .. 10 min, `:38-41`).

## 3. Tests vs defects (mutant runs RELAYED from STATUS and `logs/mutants.out`)
- Mutants measured: mBleAllowed -> BG04 only; mOffIgnored -> BG05 only; mEmptyGuidTaken -> BG07 "empty identifier" only;
  mUpperHex -> 6 failed of 31 (BG06, BG08 x3, BG09, BG13 "store answer outside its kinds"), accepted by ANSWER-1. Red-first:
  31 of 31 red under NotImplementedException stubs. Green: SignIn.Tests 93 failed 0 (final-test.log tail read by this reader).
- Cells NO mutant reds: BG01, BG02, BG03, BG10, BG11, BG12 (all four rows), BG13 rows "name blank", "name over 128", "caller
  cancels". Their only red evidence is the stub run, which reds any assertion. By inspection each fails on the defect it names:
  case-insensitive or trimming Parse reds BG03 rows 1-3; a wider fallback instead of throw reds BG03 "on"/"ble"; null or "" to a
  wider level reds BG01; lenient Guid parse reds every BG12 row (its own precondition proves the shapes are lenient-parsable); a
  dropped name check reds BG13 rows 1-2; a default record ToString reds BG10; a step without the caller's token (seam OCE
  swallowed into NotVerified) reds BG13 "caller cancels". Inspection only, not measured: finding F3 below.
- Every expected value checked: BG06 `a0..af` hex equals the fake's bytes; BG13 name 117 + 13 = 130 > 128; BG04 table 9 rows + 6
  undefined = 15, asserted; Data.ObjectIdA `aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee` (Fakes.cs:15 at BASE) is canonical lower case.

## 4. Check-runs by GET (19:02:30)
total_count 4 at head e0db58777e: rules success (07:53:10Z), secret-scan success (07:54:02Z), linux success (08:00:09Z), windows
success (08:00:30Z). Relayed from STATUS: hosted run 48739982364 PASS, total 6370 both legs, guards 48/49, unit 168 floor 168,
RULES clean 1234.

## Findings
- F1 Minor (FOR RECORDS, wiring lane; not reachable at this commit, nothing wired). `Allows` is the only place the level is
  enforced at sign-in, and nothing calls it yet. The planned store is the shared 15 card entries (`CsaStore.EnrolCardAsync`,
  Identity README:26), and the badge id is a valid card id (`SignInRules.IsCard`). So once a phone badge is in that store, the
  EXISTING card path will accept its typed id as a card without consulting the proximity level: (a) switching the setting to `off`
  does not stop badges enrolled earlier; (b) under `nfc`, a BLE emission of the same id is indistinguishable (README names this
  one, Q3) and would pass as a card. The README's limits name (b) but not (a) or the general "card path bypasses `Allows`"
  point. The wiring lane must mark phone badges in the store (or keep them apart) and judge `Allows` at sign-in, including
  revocation on `off`. Not a defect of this commit's code.
- F2 Info. `StepAsync` (`Registry:152-182`) starts the seam call unconditionally after `WaitAsync` is armed: a caller token
  already cancelled (or cancelled between verify and enrol) still invokes the seam with a cancelled token, fire-and-forget. A
  store that ignores its token could enrol a badge after the caller saw OperationCanceledException: an orphan entry in the
  shared 15 (no id returned, so not usable, but a slot spent). README states the same only for "after the bound". A
  `cancellationToken.ThrowIfCancellationRequested()` before `start.SetResult()` would close it; or record it as a limit.
- F3 Info. Seven cells (BG01-BG03, BG10-BG12, three BG13 rows) carry the security assertions (strict parse, default Off,
  canonical object id, masks, cancel) and no mutant reds them; red-first against stubs is their only measured red. Inspection
  says each fails on its named defect (section 3). A later lane could add mCaseInsensitive / mTrim / mLenientGuid mutants.
- F4 Info. A token holder can register badges up to the store limit, which is shared with physical cards, so a stolen or
  replayed token can fill a user's 15 entries (denial of card enrolment). P5 (audience, replay, rate limit, badge id as bearer)
  already routes this to the wiring lane.
- F5 Info. `SignInName` is validated (`:137`) but never used after; harmless. An id source that throws escapes RegisterAsync and
  `Next` is synchronous and unbounded (STATUS records it; the real source cannot throw or block).
- F6 Info (reading, not code). The product owner's "Admin chooses whether to enforce one or the other" may also mean a
  phone-approval-ONLY level; the kit's second level is NFC OR phone approval. The union is not weaker than he asked for NFC,
  and the reading is named in the kit as the coordinator's, his to correct.

No Blocker, no Major.

VERDICT B3075B: GO
