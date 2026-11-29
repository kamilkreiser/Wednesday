# FOR RECORDS: gate B2304 (G1), the Microsoft sign-in token code ROUND 2 (lane L2 / N5), and its one landing

For the records pass. Covers ONE commit landing as ONE squash: kit B2295, seat X136, gate B2304 (round 2 of 2 of lane
L2; round 1 was pull request 62's gate, GO WITH FINDINGS at `57b6f6e`). Every number here was measured by gate B2304
(Opus, read-only, scratch `fleet/state/s346/d2304/`) unless marked RELAYED. Verdict: see `VERDICT.md` (first line).

## What lands (one squash, head-pinned to d558e07f)

- Branch `b2295/x136-entra-round2` at `d558e07f546613bb6660635c3bd01ad288c9e1cb`, one commit on main `b9f496d9`
  (PR 90's squash, which holds pull request 89's Server and the test bounds). Head tree `9188f7f2...` (889 files).
  6 files all M (four under `src/Datasec.Suite.Identity.Entra/`, two under its tests), 185 insertions, 21 deletions;
  the six sha256 equal the kit's AFTER table and the parent's equal its BEFORE table (12 of 12).
- No public or internal declaration line changes (the diff's `+`/`-` lines hold none); no project, lock, props,
  workflow or build file changes.

## Owed items (as the kit's FOR RECORDS states them; RELAYED from kit B2295, checked by this gate)

- **Owed item 170 CLOSED in this commit:** an id token at a refresh that names another user than the session's now
  FAILS CLOSED: the refresher returns a grant that states that user, with no token and an expiry of now, and the
  landed broker ends the session (one `SignedOut` event with reason `SubjectMismatch`, the record erased, the next read
  `SessionNotFound`); the user signs in again. Cells E20, E21; E13's `otheroid` row removed (its expectation was the
  old behaviour). The design is Tuesday's as coordinator (BACKLOG 170 "Why deferred"; the lane plan's Q6 default).
- **Owed item 171, its credential Minor CLOSED:** any failure of the client credential (a store's other exception
  type, a certificate the host disposed) leaves `EntraTokenClient` as `CredentialMissing` with nothing attached, the
  form cleared, nothing sent; so the README's "Every failure of this module is an `EntraException`" now holds on that
  path, and the app token source answers null after it. Cell E22 (five rows).
- **NOT closed by this commit and STILL OWED TO THE HOST LANE (BACKLOG 171):** the client with no default Authorization
  header and no redirect following; the authority from fixed configuration; the sign-in start route limited per
  caller and the pending bound sized to the fleet; the certificate kept undisposed for the credential's life (a
  disposed one now gives `CredentialMissing` on every call instead of the platform's exception: the sign-in still
  fails, more legibly). Item 171 stays OPEN for those.
- `EntraError.SubjectMismatch` is kept as a member and no longer thrown by the module (D3).
- Against fakes only: how Microsoft Entra answers a refresh (an id token of another user, or any id token) is
  UNMEASURED; nothing signed in to a tenant or ran against a printer or a device.

## Checked (the seat's runs, read by the gate; the hosted run re-read by the gate)

- Red first at BASE plus the cells: Entra `Total: 58, Failed: 7`, exactly E20, E21 and E22's five rows (the seat's
  log, read); green `Total: 58, Failed: 0`; mutants `MUTANTS: 6 of 6 MATCH, 6 of 6 undone equal` (per-mutant reds read
  from `mt-*.log`: mMismatchIgnored and mMismatchKept E20+E21, mOtherTokens and mMismatchLives E20, mRawCredential and
  mWrongReason all five E22 rows).
- Hosted push run 46316385106: `HOSTED d558e07f...: PASS` at total 3480 / rules 889 / guards 32, 33 (the gate's own
  hosted3.py; control 3481 FAIL 4). Server.Tests passed on both legs (linux 46s 296ms, windows 56s 451ms).
- gitleaks 8.30.1 over `b9f496d9..d558e07f`: no leaks found (planted control rc 1). words.py over the 185 added lines
  and the message: clean; B-numbers and seat ids 0; Microsoft hosts 0; skip, sleep or time-out lines 0 (controls
  fired).

## New measured facts for the record

- On macOS arm64, .NET 10.0.15 runtime, a disposed `X509Certificate2` makes `GetRSAPrivateKey()` throw
  `System.Security.Cryptography.CryptographicException` (the seat's red first, and the gate's probe G6 directly).
  On Linux and Windows the row is green after this commit (the hosted legs); its BASE colour there is UNMEASURED.
- The gate's probes (scratch copy, never committed; see VERDICT.md ask 6): the fail-closed path through the OXPd 1.x
  handle form of `SessionGraphTokens`, two concurrent forced refreshes, the non-forced margin refresh, and the other
  GUID forms of the same user, each as the code reads; a fail-closed answer that arrives AFTER the broker's refresh
  bound does not end the session (the broker's own rule: a timed-out refresh keeps the session; VERDICT I2).

## For the host lane (N1 round 3 / N7)

- A refresh naming another user ends the session; the server subscribes to no broker event, so the device is not told:
  its handle stops working (next read `SessionNotFound`); a sign-out notification after it answers as usual.
  Whether the panel shows this differently from an expired session is the panel lane's (kit's NOT DECIDED 1).
- A credential failure at the sign-in callback is now `EntraException` (`CredentialMissing`), which
  `SignInRoutes.cs:178` catches: the context is failed and the closing page answers.

Nothing here ran against a device or a tenant, and no person was signed in.
