## Why

The Microsoft sign-in token code had two open defects. A refresh whose id token names another user than the
session's was a failed refresh, so the session went on with the token it held instead of ending. And a client
credential that failed with another exception than the module's own (a secret store's other exception type, a
certificate the host had disposed) left the module raw, with that component's own text, so the README's rule that
every failure of the module is its own exception did not hold on that path.

## What changed (6 files, all modified; one commit)

- `src/Datasec.Suite.Identity.Entra/EntraTokenRefresher.cs`: an id token naming another object id now FAILS CLOSED:
  the refresher returns a grant that states that object id, with no access token, no renewal state and an expiry of
  now. The session broker compares the stated subject first and ends the session (its landed rule). No byte of the
  answer's tokens leaves the refresher.
- `src/Datasec.Suite.Identity.Entra/EntraTokenClient.cs`: the credential's own `EntraException` passes unchanged; any
  other exception while the credential writes its fields becomes `CredentialMissing`, no inner exception, the form
  cleared first, nothing sent.
- `src/Datasec.Suite.Identity.Entra/EntraException.cs` (two doc lines; `SubjectMismatch` stays a member, no longer
  thrown by the module) and `README.md` (the refresh rule and the credential rule).
- Tests: cells E20 (the refresher states the other subject and carries nothing), E21 (through the broker and the Graph
  layer after a 401: the 401 stands, one `SignedOut` event with reason `SubjectMismatch`, the record erased, the next
  read `SessionNotFound`), E22 (five rows: a store failing with another type through the app token, the user sign-in
  and the refresh; an `IOException`; a disposed certificate); E13 loses its `otheroid` row (its expectation was the
  old behaviour). One test-only fake store that throws the exception a cell gives.

No public or internal member, type or signature changes; no project, lock, workflow or build file changes.

## What proves it

- The Entra tests 52 to 58; the whole solution `total: 3480`, `failed: 0` on Linux and Windows, the Server's
  sign-in cells among them.
- Red first: before the code change the seven new cases fail and no landed case does.
- Each rule is seen red by a planted fault (6 in all): the subject test bypassed, the session's subject stated, the
  other user's access token carried, a live expiry, the raw exception rethrown, another reason thrown.

## Named limits

- Against fakes only: whether Microsoft Entra ever sends an id token of another user on a refresh, or any id token, is
  not measured.
- Still owed to the host lane: the client composed with no default Authorization header and no redirect following, the
  sign-in start limited per caller with its pending bound sized, and the certificate kept undisposed for the
  credential's life (a disposed one now gives `CredentialMissing` on every call: the sign-in still fails, more legibly).
- The server does not subscribe to the broker's events: a session ended this way is not announced to the device; its
  handle simply stops working.

Nothing here is deployed: the repository's only workflow (`.github/workflows/ci.yml`) builds, tests and scans.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
