GATE B2234: GO WITH FINDINGS @ 9b8b35d on main 171e1be

Gate G1, ROUND 1 OF 2 of lane AZ-1X slice 1, the OXPd 1.x callback credential (kit B2226, seat X114; S4: Q1 "a" and
Q2 "a" IN WORDS, Q3 to Q9 the defaults; every choice the coordinator's). One Opus reader (claude-opus-5-5), in-session,
read-only, for Tuesday s339.
Head `9b8b35d38431f8de5dd35a50f7b942601f0030d7` on `b2226/x114-oxpd1-callback-credential`, ONE commit, one parent
`171e1be42c7a13e6c3fabbe99f9b057d2fb08760` (PR 74's squash), tree `03e694e5224cb89e581516075ea1ea741aebd335`, 832 files.
Re-measured by `gh api -X GET` under the OXPd `GH_CONFIG_DIR` (14:30:17 and 14:47:54 AEDT): main `171e1be4` (tree
3b4d754a, one parent) at both reads; compare `main...9b8b35d3` ahead 1, behind 0, merge base 171e1be4, 8 files (7 added,
1 modified: `Oxpd1AuthenticationAgent.cs` +1 -1), exactly THE OWNED PATHS; `matching-refs/heads/b2226` one row = the head;
code-scanning open alerts 0. Open pull requests: 0 at 14:30; at 14:47 ONE, PR 75 (`b2211/x105-oxpd1-context-r2`, base
171e1be4, 4 files under `src/Datasec.Suite.Adapters.Oxpd1/` and its tests: a different project, no file shared with this
lane). Main did NOT move while I worked; gate B2233's head (X113, fe70baec) had not landed.
Measured 14:30 to 14:48 AEDT in scratch `fleet/state/s339/g2234/`: `clone` (the kit's `clone.py draft`: push URL
`invalid://no-push`, no identity copied, detached at the head), worktree `probe` (the head plus ONE untracked file
`GateProbes.cs`, never committed), worktree `combo` (X113's head fe70baec with this head cherry-picked `--no-commit` over
it: the tree main will hold when both land, either order). The seat tools copied from `fleet/state/s339/d2226/seat-tools`
hash equal to THE TOOLS (11 printed; `heavy.py` 89223aca... = the counting runner B2172 =
`fleet/state/s335/d2172/heavy.py`). Every heavy job through it; my 48 released lock folders are in
`g2234/_quarantine/locks/` (0 of 48 `owner.txt` name anyone but `B2234 gate`); no `owner.txt` broken; both slots free at
the end; no runner or test host of mine left (I stopped only my two log watchers, never a runner). Clone `status
--porcelain` 0 rows at the end, every mutant undone equal. Nothing to any printer, device, vault, tenant, Azure, Microsoft
host or HP; no mail. No write to the project checkout, the seat's lane folder, GitHub or Jira; nothing in B2230's or
B2233's folders.

## Grades (round 1 of 2): Blocker 0, Major 0, Minor 2, Info 8. Nothing blocks landing; no fix round.

**F1 MINOR (cell coverage of the constant-time property): no cell and no CI step turns red if the comparison stops being
constant-time.** FOUND by the gate's own mutant `gComparerNotFixed` (the library comparer's ONE line
`CryptographicOperations.FixedTimeEquals(left, right)` -> `left.SequenceEqual(right)`, `Oxpd1CallbackCredentials.cs:16`):
`Total 95 Failed 0 | red NONE` (DIFFER). The head is right (READ: the public constructor `:50-:51` always passes
`FixedTimeOxpd1HashComparer`, and that class's one line is `FixedTimeEquals`), and the seat's static `checks_az1x.py` check
8 counts `FixedTimeEquals` 1 and `SequenceEqual` 0 over the module, but that check is a seat tool, not a CI step: once this
lands, nothing in the repository would catch the regression. K07 pins ONE comparison per check (mStrangerSkipped MATCH), not
its kind; a timing cell is not a sound cell, so the fix shape is a static rule (a repo rule or one reflection-free cell that
reads the comparer's type through the internal seam), next slice.

**F2 MINOR (README accuracy, the module's own text): two lines do not say what the code does.** READ
(`Callbacks/README.md`). (a) `## Rules`, lines 29-30: "A value not of the form, a device with no stored hash and a wrong
password are the same false, after the same one comparison against a random value drawn once per instance." A wrong
password is compared against the device's STORED hash, not the random value (`Oxpd1CallbackCredentials.cs:99`, `stored ??
stranger`; probe `shape-wrong-password` stored side 32 bytes from the store). The class summary (`:25-:28`) says it
correctly. (b) The kit's D6 names "the binding of the caller's key to the request's server context id" as a later slice; the
README's first paragraph and `## Limits` do not name it (a passed device A is answered through A's handler, but nothing in
this module checks that the call's `authenticationContextId` is A's: READ `Oxpd1CheckedAgentEndpoint.cs:45-:47`). Neither is
a code defect; both are one-line fixes for slice 2 (the PR body here names (b) as a limit).

**F3 INFO (gate point 1, the kit's gate list, each bolded question):**
- *Any byte read or handler asked before the caller passed:* NO. READ: `AnswerAsync` (`Oxpd1CheckedAgentEndpoint.cs:37-:48`)
  touches only `body` for its null check, then `TryVerify`, then (only on true) the factory and the landed endpoint. TESTED:
  34 refused shapes (below) each `counting-reads 0`, `factory-calls 0`, `handler-requests 0`, and the same 34 over a
  `StrictBody` that throws on ANY member (CanRead/CanSeek/Length/Position/every Read form/ReadByte/BeginRead/CopyTo/Seek):
  `touches 0`, status 401 each. K09 (5 rows), K11, K12 green on the head.
- *Any value but the device's current credential passes:* NO, by every shape tried. Another scheme (`Bearer`, `Basix`,
  `Basıc` dotless i, `Baſic` long s, fullwidth `B`), another separator (tab, two spaces, none, NBSP, U+3000, a
  leading space), another base64 form (no padding, `=` inside, an extra `====` block, an inner or trailing space), another
  device's password, an earlier password (K05), a forgotten device (K06, K09, probe), a key outside the rule (K02, 8 shapes;
  65 characters) and an upper-cased key: each false / 401. The one base64 variant that passes is the SAME bytes (F6).
- *A check with no comparison or a non-constant-time one:* every check made exactly ONE comparison in every probe row
  (null, malformed, NUL/DEL, unknown, wrong, right, odd stores: `comparisons 1`, stored side 32 bytes); the library comparer
  is `FixedTimeEquals` by reading; not pinned by a cell (F1).
- *Anything but a SHA-256 stored; the password leaving twice:* NO. READ: the only `Put` is `HashOf(password)` (`:85`,
  `SHA256.HashData` of the UTF-8 bytes, `:204`); `Password` is assigned once (`IssuedOxpd1CallbackCredential.cs:13`) from
  the one construction (`Oxpd1CallbackCredentials.cs:86`); no member returns a stored hash (`StoredHash` is private) and the
  presented password in `TryVerify` is only hashed. Grep of the module for every `Password`/`password` write: those lines
  only. K01 (stored = SHA-256 of the issued password) green; mPlainStored, mPasswordNotRandom MATCH.
- *A key, password or Authorization value in a `ToString`, message or reply:* NO. READ: the three `ToString` are fixed
  literals; the two exception texts are fixed; the refusal body is a fixed envelope (probe: byte-equal, 282 bytes, across
  none / wrong password / unknown device / malformed). K10 green; mIssuedInText MATCH.
- *A store failure or a null handler passes:* NO. K11 (`InvalidOperationException` from TryVerify and the endpoint, reads
  0, factory 0), K12 (null handler -> `InvalidOperationException`, reads 0); probe: a factory that throws propagates with
  reads 0; a store whose `Put` throws makes `Issue` throw and return no credential.
- *Any landed line but 222 changed:* NO. `git diff 171e1be4 9b8b35d3 -- Oxpd1AuthenticationAgent.cs` is ONE line (222, the
  frozen OLD -> NEW text); BASE's file at 171e1be4 hashes `657be3ff...` (the kit's landed bytes); `checks_az1x.py` check 3
  and 4 PASS (every other landed file of both folders byte-equal).
- *A connection, file, environment or clock read:* NO. `/usr/bin/grep -i -E` of the module for HttpClient, Socket,
  TcpListener, File., Directory., Environment, Console, Process, Thread.Sleep, Task.Delay, DateTime, Stopwatch,
  TimeProvider, Random, ILogger, Debug., Trace., System.Net, Reflection, DllImport: 0 lines (control: the same pattern over
  my probe file counts 3); check 8 PASS.
- *Lock files:* unchanged (no `.csproj`, `packages.lock.json`, `.slnx`, `Directory.*`, `.github`, `build` path in the diff;
  check 4 PASS); my locked restores (CI=true) rc 0 in clone, probe and combo.
- *The hosted run, both legs:* re-read by the gate (`hosted3.py`, the kit's copy 969fe376...): `HOSTED 9b8b35d3...: PASS`
  at 2960 / 832, linux succeeded 2956 skipped 4 GUARD 28, windows succeeded 2939 skipped 21 GUARD 29, secret-scan and rules
  green (run 46220148499, attempt 1); control `--total 2961` FAIL 4 rc 1. The agent test dll `passed` on both legs; 0
  `failed Datasec.` lines on either.
- *`words.py`, checks 11 and 12, gitleaks over the added lines and the message:* `checks_az1x.py <clone> 171e1be4` ->
  `CHECKS: 12 of 12 PASS`, every control FIRED (added lines 920; check 11 B2nnn/X1nn 0; check 12 hosts 0); `words.py
  --control` `CONTROL FIRED: 13 of 13`, then over `added.txt` and the commit message (byte-equal to the kit's
  `commit-message.txt`, 355 bytes): `WORDS: clean (2 files)`; gitleaks 8.30.1: planted control rc 1 (`leaks found: 1`,
  quarantined), the 8 head blobs + the message under neutral names rc 0 `no leaks found`.
- *The twelve frozen mutants, re-run by the gate on the head:* `MUTANTS: 12 of 12 MATCH, 12 of 12 undone equal`, every row
  the same red set the seat printed (mPasswordUnchecked K04 K05 K07 K09; mPlainStored K01 K03 K05 K06 K07 K08 K12;
  mPasswordNotRandom K01 K04 K05; mIssuedInText K01 K10; the rest exactly their frozen cells); no landed cell red under any
  row. After them: build rc 0 (dll newer than the last undone source), agent executable `Total: 95, Failed: 0`.

**F4 INFO (Tuesday's point a, the three S1 shapes, probed at the head).** (i) NUL, DEL (and US, TAB, CR, LF) in the
decoded bytes, at five places each (before the key, after the key, after the colon, at the end, replacing the password's
last character): all 30 false, `store-gets 0` (refused by the printable rule `:170` before any split or store read), one
comparison each. (ii) `-synthetic-device-0001`, `synthetic-device-0001-`, `-`, `--`: `IsDeviceKey` true for each (a hyphen
is allowed anywhere); each is a DISTINCT device: a hyphen key with the plain key's password is false, the plain key with a
hyphen key's password is false, each passes only with its own issued password, and forgetting one leaves the other true.
Not a defect (the host's registry decides what keys exist); a named limit worth one README line if the host ever derives
keys from text that may gain a hyphen. (iii) 256 and 257: both false with `store-gets 0`. The edge is not reachable by a
well-formed value: the widest credential (a 64-character key, a colon, 43 characters) is 150 characters, and a padded base64
part is a multiple of 4, so a value of exactly 256 (250 base64 characters) can never decode; 257 is refused by the length
line unread. The bound only caps the decode work.

**F5 INFO (Tuesday's point b, timing shape).** READ and TESTED (CountingComparer + counting store): an unknown device, a
wrong password and a forgotten device each make ONE store read and ONE comparison against a 32-byte value; after the store
read there is no early return (`:98-:102` compute `equal` unconditionally, then booleans and one assignment). The only
branch a caller can time is form vs no form: a value not of the form makes 0 store reads and skips the decode (median 246-
254 ns vs 865-923 ns per check over a fake store, two passes, indicative only); that reveals the value's shape, not a
device or a secret. Whether a store lookup for a known key costs the same as for an unknown one is the host store's (D4
names it); the store over C15 should be read with that in mind.

**F6 INFO (adversarial: base64 forms).** A Basic value whose last base64 character carries non-zero unused bits (a
non-canonical encoding of the SAME bytes) is ACCEPTED (`Convert.TryFromBase64Chars` ignores those bits; TESTED). It needs
the same key and password, so it is not a bypass; RFC 4648 section 3.5 lets a decoder accept or refuse it. `=` inside the
value and a second padding block are refused. A base64url-alphabet row I tried was vacuous (the pair held no `+` or `/`);
by reading `-` and `_` fail the character rule (`:153`).

**F7 INFO (defence-in-depth rules no cell pins; behaviour right at the head).** The gate's rows (`evidence-gate-mutant-
rows.json`, sha256 5e4e0582..., run through the kit's `mutants_c3.py`): `gLengthTaken` (the `> 256` line removed),
`gPrintableTaken` (the printable test made never-true), `gPasswordFormLoose` (`IsPassword` reduced to length >= 1) and
`gSplitAtLast` (split at the last colon) each `red NONE` (DIFFER); `gB64CharsTaken` (the character rule made never-true)
MATCH (K04 `innerspace` and `trailingspace`: .NET skips white space inside base64, so that rule IS load-bearing and is
pinned). The four DIFFER rules are redundant by construction: the key rule, the password form and the hash comparison
refuse every shape they would refuse (probes F3/F4). Named for the record; no fix needed.

**F8 INFO (gate point: the sibling route of B2233; "nothing in this lane may break that route's build").** Combined tree
(X113 head fe70baec + this head, no conflict, 18 files): locked restore rc 0, build `0 Warning(s)` `0 Error(s)`, whole
solution `total: 2978`, `failed: 0`, `succeeded: 2974`, `skipped: 4` (= 2916 + 44 + X113's 18), `Server.Tests` and the
agent tests each `passed`. So either landing order builds and tests green. What X113 wires (READ fe70baec
`ServerHost.cs:54`, `Oxpd1/AgentRoute.cs`): the BARE `Oxpd1AuthenticationAgentEndpoint`; its route passes no
`Authorization` value and writes no `WWW-Authenticate`, and its `catch (Exception)` maps any non-abort exception to 400. When
the checked endpoint is wired, that catch turns a store failure or a null handler into a 400 (fails closed, never a pass),
and the route must add the header on a 401. FOR-RECORDS carries this.

**F9 INFO (Tuesday's point c and d).** (c) The 401 path reads no byte: proved on 34 refused rows with the counting body AND
the strict body (F3); also with a cancelled token (status 401, reads 0). (d) The password: 32 bytes from
`RandomNumberGenerator.GetBytes` (`:82`), `Base64Url.EncodeToString` -> 43 characters (K01: length 43, every character a
base64url one; K05 and K01 two issues differ; mPasswordNotRandom MATCH); the random bytes zeroed (`:84`). Never logged:
the module has no log, console or trace call (F3), and the only write of `Password` is the constructor; no cell prints a
value (the probes print booleans and counts only).

**F10 INFO (the seat's STATUS and deviations).** D-1 and D-2 confirmed by `diff` of the seven proto files against the head:
two `CallbackFakes.cs` summaries (lines 50-51, 90-91) and six README `## Limits` lines (39-44); no other byte differs from
the prototype, so every FROZEN line and every mutant OLD text stands (check 9 PASS). D-3 (rebase onto 171e1be4) confirmed:
`git diff d483f570 171e1be4` over both agent folders and the two `Directory.*` files is empty; the head's numbers are
measured at the new BASE (2960 / 832), not carried. D-4 (one read-only `cd /`): a standing-line slip with no state change;
Info. The seat's 45 released lock folders: 45 of 45 `owner.txt` name `B2226 seat X114`.

## Adversarial beyond the kit (three shapes per property; each covered or named)
- P1 (no read before the pass): 34 refused rows x 2 bodies (F3); a factory that throws (reads 0); a cancelled token
  (reads 0). Covered.
- P2 (only the current credential): Unicode lookalike schemes and separators; CR LF appended (`crlf-injected`), two values
  joined by `, `, a colon inside the password, an upper-cased key, hyphen-edge keys: all refused (F3, F4). Named: the
  non-canonical base64 of the same bytes passes (F6).
- P3 (one constant-time comparison): odd stores (true + null, true + 31 bytes, true + 33 bytes, false + a right hash): one
  comparison each, refused; a right hash under `true`: accepted. 2000 parallel right checks on one instance: 2000 true.
  Named: constant-time is not pinned (F1).
- P4 (hash only, password once): `Put` throws -> no credential returned; no member returns a stored hash; the decoded
  buffer and the UTF-8 bytes zeroed in `finally`. Named: the password strings are not zeroed (R21, README).
- P5 (no secret in text): the refusal body byte-equal across four refusal causes (no oracle); fixed exception texts.
- P6 (failure never a pass): store read, store write and factory failures each propagate; the future route maps them to
  400 (F8).
- P7 (landed bytes): one line, check 3/4; the combined tree with X113 green (F8).
- P8 (no I/O): grep with control; check 8.

## NOT RUN by the gate
CodeQL (local CodeQL cannot run on this Mac; the pull request's own run is the authority, `landing.txt` step 3); Windows
`Convert`/`Base64Url` behaviour locally (the hosted windows leg ran K01-K12 green); any device run (R20, UNMEASURED);
`squash_scan.py` (needs the real PR number).
