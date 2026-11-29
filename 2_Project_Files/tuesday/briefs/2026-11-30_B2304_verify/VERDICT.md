GATE B2304: GO WITH FINDINGS @ d558e07 on main b9f496d

Gate G1 (security surfaces), round 2 of 2 of lane L2 (the Microsoft sign-in token code; kit B2295, seat X136), and the
landing texts for ONE squash of `d558e07f` onto main `b9f496d9`. One Opus reader (claude-opus-5-5), in session,
read-only, for Tuesday s346. Read whole: the commission; gate B2300's commission and folder (VERDICT.md, landing.txt,
squash-subject.txt, squash-body.txt, FOR-RECORDS.md, pr-title.txt, pr-body.md); kit B2295 (265 lines incl. stamp S1 to
S8); the seat's STATUS (276 lines; DEVIATIONS, THE REQUIRED SECTION, OUTSIDE THE FRAME, FOR TUESDAY); the six files of
`b9f496d9..d558e07f` whole as a diff and the three changed code files whole at the head; `TokenBroker.cs` 120-145,
255-500, 600-700; `TokenGrant.cs`; `SessionGraphTokens.cs`; the three credential files; `EntraSignIn.cs` 140-200;
`LibraryWiring.cs` 25-75; `SignInRoutes.cs` 85-215; `AgentHandlers.cs` 95-151; the Server test rig and cells S04, S11,
S17. Clock: first `date` 09:21:22, last read of the origin 09:39:56 AEDT 2026-11-30.

Origin (gh api -X GET, OXPd GH_CONFIG_DIR): main `b9f496d9df0cf51d9ff0daf7aba22938f5f514f5` at the first and last read
(one parent, tree `ed61a374`); `matching-refs/heads/b2295` ONE row = `d558e07f546613bb6660635c3bd01ad288c9e1cb`, parent
`b9f496d9`, tree `9188f7f2...`; compare main...d558e07f ahead 1, behind 0, 6 files all `modified`; open pull requests
0; newest issue/PR number 90; open code-scanning alerts 0 (alerts #4, #5 `dismissed`, SignInRoutes.cs:75/:82); main's
csharp analysis results_count 2, python 0, actions 0.

Measured in scratch `fleet/state/s346/d2304/`: `clone` (a `--no-hardlinks` clone of the seat's clone, detached at the
head, 889 files) plus TWO untracked probe files (`GateProbe2304.cs` in the Entra tests, `GateProbe2304Server.cs` in
the Server tests; never committed); runner v3 copied to `lane/gate/heavy.py` (sha256 `df9add82...`, = Stamp S8);
heavy jobs one at a time, slot 1 each, lock waits 0: g-restore (263 s), g-build, g-entra, g-build2, g-entra2,
g-server, g-build3, g-server2; no slot held after (`wave1*` no match), no process left (`pgrep -fl d2304` rc 1). No
write to the project checkout, the seat's lane or GitHub; HTTP only `gh api -X GET`; no az, Jira, mail, card or PR
verb; nothing deleted (two earlier outputs moved to `lane/_quarantine/`).

## The gate asks

1. **`b9f496d9..d558e07f` against THE CHANGE; red first; mutants.** 12 of 12 hashes equal the kit's table (`shasum` of
   the six at the head = AFTER; `git show b9f496d9:<path> | shasum` = BEFORE). `git diff --name-status`: exactly 6 rows,
   each `M`; 185 insertions, 21 deletions; no csproj, lock or props file (`git diff --quiet` rc 0). The diff's `+`/`-`
   lines in `src/` hold NO declaration line (grep for public/internal/protected/private: 0). Red first (the seat's
   `redfirst-entra.log`, read): `Total: 58, Errors: 0, Failed: 7`, the [FAIL] lines exactly E20, E21 and E22's five
   rows (`disposedcert` red on macOS, `CryptographicException`), no landed cell red. Green `Total: 58, Failed: 0`
   (`green-entra.log`, `postmut-entra.log`); whole solution `total: 3480`, `failed: 0` (`whole-1.log`). Mutants
   (`mutants.out` and the six `mt-*.log`, read): `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal`; reds per mutant:
   mMismatchIgnored and mMismatchKept E20+E21; mOtherTokens and mMismatchLives E20; mRawCredential and mWrongReason
   all five E22 rows. No build fix (seat DEVIATIONS: none of code; check 2 PASS 6 of 6).
2. **Can a refresh naming another user leave the session alive or hand out a token of either user? Can the grant carry
   a byte of the answer's tokens?** No, as long as the refresher's answer reaches the broker within the broker's
   refresh bound (see I1). By reading: the refresher returns `new TokenGrant(Empty, Empty, claims.ObjectId, now)`
   (`EntraTokenRefresher.cs:53`) inside the landed `try`/`finally { answer.Clear(); }` (`:47-62`); the grant copies
   only the spans it is given (`TokenGrant.cs:18-25`), so no byte of the answer's access or refresh token is in it.
   `AcceptLocked` compares the subject FIRST (`TokenBroker.cs:457`) and calls `EndLocked` (`:459`), which clears the
   held grant, removes the device and handle maps and erases the record (`:677-696`); the waiting callers get
   `SubjectMismatch` (`:342-345`) before any hand-out, and the hand-out path itself refuses a grant of another subject
   (`HandOutLocked`, `:618-626`). The other user's object id (a normalised GUID, not a token) is held in the grant's
   `Subject` until `using (answer)` (`:455`) disposes it. Probed (all green): G1 E21's chain through the OXPd 1.x HANDLE
   form (`SessionGraphTokens(broker, handle, serial)`): the 401 stands, one SignedOut/SubjectMismatch, record erased,
   the handle AND the key read `SessionNotFound`, token requests 1, a later `SignOut` false; G2 two forced refreshes
   at once by handle: both `SubjectMismatch`, ONE token request, ONE event; G3 the non-forced margin refresh (4 min
   left): `SubjectMismatch` to the caller, one event, no token handed out; G4 the same user's oid in upper case, braces
   and N form: the reader normalises (`IdTokenReader.cs:91-96`), subject equal, the normal grant.
3. **Can any credential failure leave `PostAsync` as another type, with an inner exception or another component's
   text, or let a request go?** No. `_credential.WriteTo` is the only statement in the `try` (`EntraTokenClient.cs:61-64`);
   `catch (EntraException)` rethrows the module's own (`:65-70`); `catch (Exception)` throws `new
   EntraException(EntraError.CredentialMissing)` (`:71-77`); both clear the form first (`:68`, `:75`); the send starts
   only after (`:79-84`). `EntraException`'s only constructor is `internal (EntraError reason)` with a fixed message and
   no inner exception (`EntraException.cs:53`); the credential set is closed to the assembly (`private protected`
   constructor, `EntraClientCredential.cs:10`), and its two members throw only `CredentialMissing`. `WriteTo` takes no
   cancellation token, so no cancellation is swallowed. E22 asserts reason, `InnerException` null, the store's text in
   neither `Message` nor `ToString()`, requests 0, five rows; both catch mutants kill all five.
4. **Landed expectations, surface, Microsoft claims.** Only E13's `otheroid` row changed: the diff removes its
   `[InlineData]`, its claims set-up (the remaining rows' id token is byte-equal: `IdTokens.Make(IdTokens.Good(null))`
   is what they built before) and its one `switch` arm: 9 lines; no other landed test line changes; `EntraFakes.cs`
   gains 21 lines and loses none. Public surface: unchanged (no declaration line in the diff; seat check 3 18 = 18).
   Microsoft claims: none asserted as fact. The new fake says "an ASSUMPTION of the cells"; the README and doc lines
   keep "UNMEASURED" for what Entra sends on a refresh; the added lines name no Microsoft host (0, control 1).
5. **Q1: the Server at BASE (PR 89's code inside PR 90).** See the answer below (lines). In short: the Server's
   sign-in cells are green on both hosted legs at the head, and the Server handles both changed paths correctly by
   reading and by the gate's two Server probes; no landed Server cell exercises either path (m1).
6. **Welcome probes.** G1 (the handle form) as in ask 2: green. G6 (a disposed certificate on macOS): `GetRSAPrivateKey`
   threw `System.Security.Cryptography.CryptographicException` on macOS 27.2.1 Arm64, .NET runtime 10.0.15 (MEASURED
   again; the seat's MEASURED note holds). Linux was not probed (no Linux host here); the hosted linux and windows legs
   are green after the change, so E22 `disposedcert` passes there whatever the platform does (throw or null both give
   `CredentialMissing`). Probe runs: Entra executable `Total: 66, Errors: 0, Failed: 0` (58 landed + 8 probe cases);
   Server executable `Total: 116, Errors: 0, Failed: 0` (114 landed + 2 probe). Two first runs were red on MY probes'
   own errors, fixed in the probes only and re-run: G3 first advanced the clock past the 30-minute idle bound
   (`SessionExpired`, the broker right); SP2 first counted the sign-in's own `SignedIn` event. No product line changed.
7. **Landing texts:** landing.txt, pr-title.txt, pr-body.md, squash-subject.txt (#PRNUM; 91 expected),
   squash-body.txt, FOR-RECORDS.md. Main re-read first and last: `b9f496d9`, not moved. `squash_scan.py` (the head's,
   equal to main's) over the subject with #91 and the body: `SQUASH-SCAN: clean` (control rc 1, found 2; message rc 0,
   found 0). `words.py` over the four texts (pr-body less its attribution line): `WORDS: clean (4 files)` (`--control`
   13 of 13); B-numbers and seat ids 0 in each. Hosted re-read by the gate's hosted3.py (sha256 `969fe376...`):
   `HOSTED d558e07f546613bb6660635c3bd01ad288c9e1cb: PASS` at 3480 / 889 / 32 / 33, run 46316385106, four jobs attempt
   1, check runs beside the four 0 (control --total 3481: FAIL 4). gitleaks 8.30.1 over `b9f496d9..d558e07f`: `no leaks
   found` (planted control in a scratch folder rc 1, then moved to `_quarantine/`). words.py over the 185 added lines
   and the commit message: `WORDS: clean (2 files)`; B-numbers/seat ids 0, Microsoft hosts 0, skip/sleep/time-out 0
   (controls 2, 1, 2).

## Ask 5 answered with lines

- BASE wires both changed paths: `LibraryWiring.cs:43` (`new SecretClientCredential(...)` into the one
  `EntraTokenClient`), `:46` (`ITokenRefresher` = `EntraTokenRefresher`), `:50` (the broker over `DeferredRefresher`).
- **Green:** the head's hosted push run: `Datasec.Suite.Server.Tests.dll (net10.0|x64) passed (46s 296ms)` linux and
  `(56s 451ms)` windows, whole `total: 3480`, `failed: 0` each (the seat's `job-linux.log` / `job-windows.log`, read,
  and the gate's hosted3.py PASS). Locally the seat's whole run and the gate's Server run (116 of 116) also green.
- **`CredentialMissing` from the callback:** `RedeemAsync` catches `EntraException` around `CompleteAsync`
  (`SignInRoutes.cs:174-182`) and fails the context (`flow.Fail(contextId, state)`, `:180`); the callback then answers
  the fixed closing page (`:163-167`). `CompleteAsync` has removed the pending sign-in before it posts
  (`EntraSignIn.cs:150-160`), and the new catch fires before any send. So handled correctly. At BASE a store failing
  with another type escaped `RedeemAsync` uncaught (only `EntraException` is caught at `:178`): by reading, an
  unhandled request error with the context left pending; this commit closes that. Probe SP1 (the landed rig, its store
  `Broken` = `InvalidOperationException` during the callback only): callback `200 text/html`, token requests 0,
  post-prompt `200` `Failed`, no session.
- **A session ended on `SubjectMismatch`:** no Server code reads a broker token today (no `GetTokenAsync` /
  `SessionGraphTokens` in `src/Datasec.Suite.Server`; grep 0), so no Server path triggers the refresh yet; when a later
  lane does, the broker ends the session itself. The Server's own uses stay correct: `SignedOutAsync` calls
  `_broker.SignOut(key)` on an ended session, which returns false and throws nothing (`AgentHandlers.cs:116-123`;
  `TokenBroker.cs:177-181`); a new sign-in of the same context makes a new session (`AgentHandlers.cs:129-150`). The
  Server subscribes to no broker event (grep `SessionEvent` in src/Datasec.Suite.Server 0): the device is not told
  (I2). Probe SP2 (the Server built as Program.cs builds it, a fake token address that answers a refresh with another
  user's id token): sign-in Succeeded with a handle; a forced refresh by handle `SubjectMismatch`; events `SignedIn`,
  then `SignedOut/SubjectMismatch`; the next read `SessionNotFound`; a repeated post-prompt `Failed`; the sign-out
  notification `200` with its normal response; a new sign-in of the same context Succeeded with a new handle and the
  user's own token; refresh requests 1.

## Findings

**Blocker:** none. **Major:** none.

**Minor**
- **m1 (no landed Server cell pins either changed path).** FOUND: Q1 names the Server's sign-in cells as the check.
  MEASURED: they are green, but none reaches either path: the Server rig's `FakeEntra` answers a refresh with no id
  token (`SignInFakes.cs` FakeEntra.SendAsync), and no sign-in cell breaks the store during a callback (`Broken` occurs 0 times in
  `SignInCellTests.cs`; it is used by H16, `HostCellTests.cs:352`, and a composition row, `CompositionCellTests.cs:294`). So the green run proves no regression, not the handling; the gate's probes SP1 and
  SP2 measured the handling (above) and are NOT in the repository. FIX (not in this landing, no re-cut): a ticket for
  the host lane (N7 or N1 round 3) to add the two Server cells in SP1's and SP2's shape.

**Info**
- I1: a fail-closed answer that arrives AFTER the broker's refresh bound (default 30 s, `TokenBrokerOptions.cs:12`)
  does not end the session: the refresh is `RefreshTimedOut`, the late grant is dropped, and the session goes on with
  its OWN user's earlier token until the next refresh (probe G5 with a 300 ms bound: events 0, record kept, the next
  non-forced read hands out the session user's own token). The broker's landed rule; no token of the other user is
  handed out. A record for the broker lane, not this one.
- I2: the server announces no session end to the device; a session ended on another subject is seen only as a handle
  that no longer works (the kit's NOT DECIDED 1; the panel lane's).
- I3: the grant of another subject carries the other user's object id (normalised GUID from the id token) as
  `Subject` until the broker disposes it; a GUID, not a token (kit P6 (iii)).
- I4: `CredentialMissing`'s message stays "The client credential could not be read." while it now also covers a
  credential that threw; the doc line was widened (`EntraException.cs:15`); text only.
- I5: E22 `disposedcert`'s BASE colour on Linux and Windows stays UNMEASURED; both legs green after the change.
- I6: the seat's DEVIATIONS (publish lines at `ci.yml:49/:80` at this BASE; newer CLARIFICATIONS/BACKLOG hashes with
  items 170/171 unchanged; check 3's "three code files" wording; an extra log copy) read and sound; REFUSE and stamp met.
- I7: owed item 171's host guarantees stay owed to the host lane (FOR-RECORDS.md); item 171 is not closed whole.

## Not run by the gate

The whole solution at the head (the seat's runs and the hosted run are read), the mutants (logs read), the publishes
and release guard, CodeQL (the new pull request's own run), a Linux probe of the disposed certificate, the SP1 probe at
BASE (BASE's behaviour there is by reading). Any device, panel browser, tenant or Microsoft host: how Entra, Graph and
a device behave stays UNMEASURED.
