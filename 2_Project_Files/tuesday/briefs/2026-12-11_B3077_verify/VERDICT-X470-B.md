# VERDICT X470 reader B (adversarial, security), commission B3077 (shape B3075)

Reader: B, model Opus. Read 19:27:34 to about 19:31 AEDT, Fri 11 Dec 2026 (each clock from `date`). Read only: `git --no-optional-locks` read verbs on `<lane>/clone`, `gh api -X GET` under the project's GH_CONFIG_DIR, and the lane's `logs/` and `scratch/`. No test or build was run. Every run below is the seat's, relayed from STATUS and from `<lane>/logs/`. Nothing under `!CODING` was written.

## Subject, by GET (19:28-19:29)
- Branch `b3057c/x470-oxpd-up-pull-at-sign-in` = `063dcb8ae540ab43857e178eeeb0013f27c1d918`. Its parent is `111a6156...`. Compare 111a6156...063dcb8a: ahead 1, behind 0, 15 files. The file list is the kit's 13 owned paths (M UR PR PSS SHOST SH UPP UPS UPV UPR; A PSP2 ARP PUC ART) plus ANSWER-1's two M test files, and nothing else.
- Check-runs on 063dcb8a: total 4. linux, windows, rules and secret-scan are each `completed success`.
- **MAIN HAS MOVED.** main is now `d8c60f40fa` (#307, X474 phone badge). Compare d8c60f40...063dcb8a is `diverged`, ahead 1, behind 1. The commission says "behind 0", which was true at 111a6156. The 6 files of #307 (SignIn/PhoneBadge/**, SignIn README, SignIn.Tests) overlap NONE of X470's 15 files (`grep -c -x -F` = 0). See finding B-6.

## Amend 3b5c14e5 -> 063dcb8a (ANSWER-2)
- Both commits have parent 111a6156, the same author and committer (`kamil.kreiser@datasec.com.au`), and the same message (sha256 of the message, first 16 hex: 92307ce7541e638f for both).
- The per-file blob shas of the two commits (commits API) differ in exactly 2 of 15 files: `AutoReleasedPageTests.cs` and `PanelPullAtSignInCellTests.cs`. A blob diff (raw GET; values masked when printed) shows exactly 2 changed lines:
  - ART:19: a 22-character literal `const Token` became `static readonly Token = string.Concat(Enumerable.Repeat("so", 11))`. One doc-comment line was added above it.
  - PUC:257: a 21-character literal wrong form key became `new string('w', 21)`.
  Lengths are kept (22 and 21), so both tests mean the same thing. **The amend changed only those two test values. CONFIRMED.**
- I scanned all 1274 added lines for quoted runs of 16 or more `[A-Za-z0-9+/_=-]` (control: runs of 4 or more = 47 lines). The hits are cref text, the three route paths, the type list, and these synthetic values:
  - `Key = "SYNTHETICformkey000001"` (PUC)
  - `SecretName = "devices/synthetic-0001/admin"`
  - `OtherPin`, built at run time
  - `?t=SYNTHETICtoken000001` (PU11)
  None is secret-shaped beyond the obvious synthetic marker. A keyword scan (secret, password, apikey, bearer, PRIVATE KEY, eyJ) finds only `SecretName`. The hosted secret-scan is green.
- Info: the old commit 3b5c14e5 may still be fetchable by sha on GitHub as an unreferenced object. Its two values were synthetic (seat class (a)), so nothing needs purging.

## Reader B focus

### 1. Single-use sign-out token in the URL (round-2 ruling conditions)
- 16 random bytes, base64url, 22 characters: `PanelSession.NewSignOutToken` (`RandomNumberGenerator.GetBytes(16)`, `Base64Url`). MET.
- Single use: `TryTakeSignOutToken` sets `_signOutToken = null` under `_sync` on a match. The successful GET also ends the session. MET.
- Bound to one session: the token is a field of `PanelSession`. `SignedOutAsync` first resolves the session from the cookie (`LiveSessionAsync`) and compares `t` only against that session's own field. A token without the session's cookie ends nothing. The cookie is `Secure; HttpOnly; SameSite=Strict` (PR:59). MET.
- Constant-time compare: `CryptographicOperations.FixedTimeEquals` over the UTF-8 bytes. A length mismatch returns early, which leaks only the fixed length of 22. MET.
- Cleared by AppsAsync: `session.ClearSignOutToken()` runs after the live-session check and before the hook (PR:162-163). PU09's second half pins it: the old token after a launcher GET is a 303 and the session stays live. MET.
- Wrong, absent, empty, repeated (`t=a&t=a`) or wrongly named: each is a 303 to the apps and the session stays live, all asserted in PU09. A wrong value does not clear the token, but guessing 128 bits is infeasible. MET.
- Expiry: there is no separate clock. The token lives at most as long as its session (idle `PSS:30`, 5 min), it is issued at most once per session (only `ReleasedAsync`, behind the one-shot `TryTakeAutoRelease`), and it is cleared on use or at the next launcher GET. Its only power is to end its own session. Info, acceptable.
- Never logged: the added lines contain no logger, Console or Trace call (grep 0; the control `token` matches 67 lines). The framework request line that would carry the query is off (`ServerHost.cs:78`, `Microsoft.AspNetCore.Hosting.Diagnostics` = None; the matcher is held at Warning, :79). No exception message carries it: `PanelPullCancelException` and `SuiteHostException` use fixed text or the key name only. MET for "any log line the lane writes". See B-2 for the inherited limit.
- Referer to another host: the token appears only in the signed-out URL, and it is spent (and the session ended) BEFORE that GET's page is written. Any Referer sent from that page therefore carries a dead token. The released page's own URL (`/panel/universalprint/released`) carries no token. Pages are `no-store` with the page's CSP (PR WriteAsync). No `Referrer-Policy` header is set on these routes (PhoneLinkRoutes sets `no-referrer`); with the token spent before render, that is Info.

### 2. One-shot pull at sign-in and the mutants
- `_signInPull = true` at construction; `TryTakeSignInPull` is read-and-clear under `_sync`, so two racing launcher GETs release at most once. `SignInPullAsync` takes the one-shot only when the switch is on (short-circuit), so a session with the switch off is never consumed.
- Mutant reds, relayed from `<lane>/logs/mutants.out` and `mutant-oneshot2.out`; mutant bodies read in `<lane>/scratch/mutant.py`:
  - mOneShotIgnored (`return first || true`): PU03 red, 16 total, 1 failed. The FIRST run was invalid (build rc 1, then 0 red on stale binaries). The seat recorded this as D1 and re-ran it valid (build rc 0, PU03 red). This reader confirms the log shows both runs.
  - mSettingIgnored (`on = true` before the Off branch): PU05, PU06 and PU08 red.
  - mTokenUnchecked (`|| tokens.Count >= 0`): PU09 red.
  - mKeyUnchecked (`|| form.Count >= 0`, scoped to CancelJobsAsync): PU10 red.
  - Each mutant was undone with `git diff --quiet` rc 0. These are the predicted sets. PU13 stayed green under all four, as predicted.
- Setting levels (fail closed):
  - FixedOn = On with no store read (PU06 asserts store reads 0).
  - FixedOff = Off.
  - UsersChoose: one `ReadOnAsync`. A user who never chose reads On (`stored ?? true`). A failed or aborted read is null, which becomes Off (`?? false`), so the dialog asks. Q3 is MET (PU08).
  - Switch value: only exact `on` turns it on. `On`, ` on`, `yes` or any other value refuses the build naming the key only (PU12 `yes`).
  - Pause: `NumberStyles.None`, invariant, 10..30. `9`, `31` and `x` refuse (PU12). An empty value refuses; the seat recorded this reading.

### 3. Cancel form key
- Order in `CancelJobsAsync`: HTTPS; live session (403 SignInAgain); form bound (413); `KeyMatches` (fixed time; 403 NotAllowed) BEFORE `TryTakeSent`. So a refused key neither asks the seam nor spends the kept ids.
- PU10 asserts: no key, other field, and a wrong 21-character key each give 403, with seam calls 0. A good key makes one call carrying ids [1,2] in order. A second POST is 404 and the call count stays 1. The host's `NotWiredPullCancel` gives 503 with the Q1 text, and no text says a job was stopped.
- CSRF: the cookie is SameSite=Strict, and the key is a per-session form key, as on every panel POST. MET.

### 4. HTTPS fence on the three routes
- `ReleasedAsync`, `SignedOutAsync` and `CancelJobsAsync` each call `PanelRoutes.NotHttps` as their first statement (403, no body), before any session read.
- PU11 sends plain HTTP with a valid cookie (and a key for the POST) to all three. It asserts 403 with an empty body, the session still live, ListCalls 0, released empty and cancel calls 0. No mutant removes the fence; by reading, removing it turns Released into a 303 and reds PU11. MET.

### 5. Who can trigger a release of another user's held jobs
- No one without that user's own panel session. Every step resolves the session from the request's one cookie and requires a live broker token on `session.Device` (`LiveSessionAsync`).
  - The hook lists `ListAsync(session)`, which is the session's own user, and keeps the jobs as session-bound handles (`AddRef`).
  - `Released` releases only when THIS session's one-shot `ArmAutoRelease` is set. It then takes the pull set and the handles all-or-none (`TryTakePull` + `TryTakeRefs`) and makes ONE `ReleaseAsync(session, ...)`.
  - No query or form value names a job on Released.
  - A cross-site GET to Released carries no cookie (SameSite=Strict).
- No input chosen by the caller reaches a job id.
- Info: an armed session whose device never follows the 303 stays armed for the session's life. A later Released GET by the same user, for example after opening the Pull dialog, which calls `SetPull`, would release that pull set without asking. These are the same user's own jobs, the setting is On anyway, and the GET cannot be forged cross-site.

## Findings
- **B-1 Info.** The signed-out GET uses `LiveSessionAsync`, but the POST uses `SessionOf` with no broker check. When the broker refuses, the GET ends the panel session through `EndSession`, then answers 303 to the apps with no `broker.SignOut`, no cookie clear and no device end. The device's user session then stays until the device's own idle. This is the same as every other panel page on a broker refusal, and the seat named it as reading (1). For the Sunday device test, together with Q6.
- **B-2 Minor (records).** No cell captures logs on a signed-out GET to prove that `t` is absent, in the way cells S16 and P17 do for the callback query and the receiver path. Today the token stays out of logs only because of the inherited filters at `ServerHost.cs:78-79`. The documented limit at `src/Datasec.Suite.Server/README.md:872-878` ("a rule scoped to one logging provider ... DOES" write request lines) now also covers this token, and that README (PH's file, Q7) does not list it. This meets the ruling's "never written to any log line the lane writes". Records ticket: add `t` to that README limit and to a log-capture cell.
- **B-3 Info.** There is no `Referrer-Policy: no-referrer` on the three routes. This is harmless because the token is spent before the signed-out page is written. Adding it would be cheap hardening.
- **B-4 Info.** `SignInPullAsync` catches only `PanelHeldJobsException` and `OperationCanceledException`. Any other exception from a real source is a 500 on the launcher. That is fail closed (nothing is released), and the one-shot is already taken, so the next launcher GET is normal. The seat named this as reading (4).
- **B-5 Info.** The superseded commit 3b5c14e5 may still be retrievable by sha on GitHub. Its two values were synthetic, so no rotation is owed.
- **B-6 Minor (process, for Tuesday).** Main moved to d8c60f40 (#307) after the seat's READY. The branch is now behind 1, and its green CI is on the tree at 111a6156. The file sets do not overlap (0 of 15), so a squash lands cleanly by content. But kit Step 7 says "Main moved: rebase ... Steps 1, 4, 5 again", and the hosted totals and rules count would change by #307's cases and files. It is Tuesday's call whether to require that or land as is.

No Blocker. No Major. The ruling's token conditions are met, the four mutants red their predicted cells, the three routes are fenced, and no path lets one user release another user's jobs.

VERDICT B3077B: GO
