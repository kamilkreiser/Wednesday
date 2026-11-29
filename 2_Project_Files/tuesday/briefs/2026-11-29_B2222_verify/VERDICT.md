GATE B2222: GO WITH FINDINGS @ 06a2ee9 on main ba67342

Gate G1, one Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s339. Kit B2213 (seat X107; S4: Q1, Q2,
Q3 "a" IN WORDS, Q4 to Q10 the defaults; every choice the coordinator's), with ANSWER-1 (`mTeamIdUnchecked`
parenthesised). Two halves: the FIX half is ROUND 2 OF 2 of Teams slice 1 (round 1 = gate B2208); the UPLOAD half is
ROUND 1 OF 2 of Teams slice 2. Head `06a2ee91bdf6024ee6195f3e8e460030537f74d4` on `b2213/x107-teams-slice2-upload`,
ONE commit, one parent `43edfe24ccdc28cef6179c9b23a06a8f90f7ab20` (PR 70), tree `85a19417c90b843035e9413f49b06623ee319e47`,
818 files; `diff --name-status 43edfe24 06a2ee91`: 8 rows (4 A: `ChannelFile.cs`, `TeamsFiles.cs`, `TeamsUploadFake.cs`,
`TeamsUploadTests.cs`; 4 M: Teams `README.md`, `TeamsBrowseException.cs`, `TeamsBrowser.cs`, `TeamsTests.cs`), 743
insertions, 27 deletions (none in `TeamsTests.cs`). The commit's message equals the kit's `commit-message.txt` byte for
byte (331 bytes, `cat-file` body vs the file: `cmp` rc 0). gh api GET at 11:02:51 AEDT: main 43edfe24, compare ahead 1 /
behind 0 / 8 files, `matching-refs/heads/b2213` one row = the head, open pull requests 0, open alerts 0. **Main MOVED
during the gate** to `ba6734253c2d30c2a6b1b1929de6e0f1bee52f4b` (PR 71, lane L1 round 2, 2 files under
`Adapters.Oxpd1.Agents`: no overlap); measured below (MAIN AT THE END). Scratch: `fleet/state/s339/g2222/` (clone by
the kit's `clone.py draft`: push URL `invalid://no-push`, no identity; worktree `sq` for the squash on the new main;
`probe/` and `probe2/`, console programs outside the clone over the head's built Release assemblies). Every heavy job
(2 restores, 4 builds, 4 Teams executable runs, the squash's whole solution, 27 mutant rows, two probe builds and runs)
through my copy of the counting runner B2172 (`heavy.py` sha256 89223aca..., 8 of 8 tool hashes = the kit's THE TOOLS),
heavy-slots 2, never breaking an `owner.txt`: 68 released lock folders of mine in `g2222/_quarantine/locks/`; at the end
no process of mine and no slot held; the clone's `status --porcelain` 0 rows, every mutant undone equal. Nothing to any
printer, device, tenant, Azure, Microsoft host or HP (every request answered by a handler inside the process, hosts
under example.test); no Jira; no write to the project checkout, the seat's lane or GitHub (the seat's rows file read by
`cat`, sha256 equal to its STATUS).

## Grades: Blocker 0, Major 0, Minor 1, Info 7. Nothing blocks landing. Fix half (round 2 of 2): no third pass owed.

**The bold question first: can any id or name in its rule add a path segment, a query or a fragment, or end the item
segment early (a colon), on a Bearer-carrying request? NO, measured.** The three characters that could (`/`, `?`, `#`)
and the colon are outside both the drive rule (`[A-Za-z0-9!._-]`, `TeamsBrowser.cs:131`) and the name rule
(`[A-Za-z0-9._-]`, `TeamsFiles.cs:55`). Probe 1 (`evidence-probe1.txt`, macOS 27.2.1, .NET 10.0.15): a fuzz of every
UTF-16 code unit at the start, middle and end of a name and of an id accepts 193 names and 198 ids, 0 of them holding a
character outside the stated class (the line feed included: `\z`); every one of the 391 accepted shapes sent through
the REAL builder (`TeamsFiles.UploadAsync` -> `GraphClient.SendAsync` -> `new Uri(base, relative)` ->
`HttpRequestMessage`) gave `/v1.0/drives/<d>/items/<f>:/<name>:/createUploadSession` with the same 8-element path
split, empty query and fragment, exactly two colons, `Bearer <redacted>` (391 of 391, judged by parsing the printed
URIs; the probe's own constant said 7 segments, my slip, F8). Every refused shape sent 0 requests. Positive control: a
good upload sends 2 requests and returns the file; negative control: a slash name sends 0 and throws
`ArgumentException`.

**F1 MINOR (cells, fix half): the team rule's end anchor is guarded by no cell.** The gate's own rows `gTeamTailWidened`
(`{12}\\z` -> `{12}`) and `gTeamEndDollar` (`{12}\\z"` -> `{12}$"`) each printed `Total 102 Failed 0 | red NONE` (DIFFER):
no T04 row offers a valid team id followed by more text. The HEAD is right (probe 2, `evidence-probe2.txt`: a valid id
plus `\n`, `\r\n`, `0`, `x`, a space or NUL, and `\n` before it, each `rule=False`). Why it matters: F2 of round 1 was
exactly "the rule is wider than its text"; the rule is now exact but a later edit back to `$` or an open tail would
stay green. Fix shape: two `InlineData` rows in T04 (`"00000000-0000-4000-8000-000000000001\n"` and the same with a
trailing `0`), in the next Teams slice. Not a reason to hold this one (the code is right, measured).

**F2 INFO (P1/P8, named limit R19, Q5): a drive or folder id that ends in a dot or is dots only passes and is sent.**
Probe 1: `...`, `....`, `a.`, `b!x.` and `.a` as drive and as folder id are sent as `drives/.../items/...:/...`, .NET
keeping the segment (RFC 3986 removes only `.` and `..`; general knowledge), and a stored answer whose `id` is `...` is
returned. This is B2208 F3's recommendation for drive ids, not taken by the coordinator's Q5 (OneDrive's rule kept);
README and `IsDriveSegment`'s summary name it. Whether the service trims a trailing-dot segment: UNMEASURED.

**F3 INFO (Tuesday's point b; named limits R16, R17): the session address's host is not bound; no shape puts a token on
a piece.** Probe 1: `http://`, user info (`user@`, `user:pw@`), `file:`, `ftp:`, `//host/s`, `https:host/s`,
`https:\\host\s`, an ideographic full stop in the host, 8220 characters (U06) are each `MalformedSession` with 1 request.
TAKEN, each piece PUT with Authorization `null`: another host, the Graph base itself (`https://graph.example.test/v1.0/`
and `/v1.0/me/drive`), `127.0.0.1`, `[::1]`, `localhost`, port 8443, upper-case scheme and host, a fragment, surrounding
white space or a trailing line feed (trimmed by `Uri`), `%2e%2e` (normalised away), an IDN `xn--` host, 8192 characters.
A piece answered 401 ends as the layer's `GraphCallException HttpStatus` after 2 requests (no token retry). A DEFAULT
Authorization header on the caller's `HttpClient` DOES reach the piece (measured: `auth=Bearer <redacted>`): R17, named
in the README ("the client handed to the Graph layer must carry no default Authorization header"); no `src/` file sets
`DefaultRequestHeaders` (git grep 0; positive control: two test files hit) and `CompositionCellTests.cs:146` asserts the
host's client headers empty; nothing outside the two folders references Teams. So no live path today. The stored answer
comes from whoever answers the session address (R16; B2209 F3's form): owed to the channel-message slice, which will
use the stored id.

**F4 INFO (P3, adversarial): the stored answer reads the LAST of duplicate JSON keys.** Probe 1 STORED #1 (`name` wrong
then right) RETURNED, #2 (right then wrong) refused; #6/#7 the same for `size`. Consistent with `JsonElement`'s lookup;
a fail-open only for a server that sends duplicate keys and puts the right value last. Also measured: `100.0`, `1e2`, a
string size, a size beyond Int64, `file: null`, `file: []`, `Id` (case), a name with NUL, a lone surrogate: refused;
`folder: null` beside a file facet, a `deleted` or `package` facet beside it: returned (only `file` and `folder` are
read); a final status 200 or 201 returns, 202 with a stored body is the layer's `MalformedResponse`; a session answer
of 201 or 204 (with a body) is taken (the layer's 2xx rule). No cell needed; recorded.

**F5 INFO (words): the commit subject says "through one session that never overwrites".** That the service never
overwrites is UNMEASURED; the code (`TeamsFiles.cs:12-13`) and the README say instead that the call never asks to replace
or rename. The subject is the kit's file (Tuesday's, words clean) and the seat named it and left it unchanged, correctly.
The squash subject in this folder says "whose conflict rule is fail" instead; squash-scanned and words-clean.

**F6 INFO (Tuesday's point a, names):** every listed shape printed (`evidence-probe1.txt` NAME lines). REFUSED, 0
requests: `a:b`, `a/b`, `a\b`, `a%2Fb`, `a%2fb`, `a%3Ab`, `.`, `..`, `trail.`, `a.pdf.`, `a.pdf..`, `trail `, ` lead`,
`~lead`, `~$lead.docx`, `.lock`, a line feed, CR or tab, `? # ; @ & + = %`, U+FF0F, U+2215, U+FF0E, `é` in NFC and NFD,
U+0130, 129, 255, 256 and 300 characters. SENT as written (one segment, two colons): `a..b`, `-`, `_`, `CON`, `con.pdf`,
`aux`, `desktop.ini`, `_vti_x.pdf`, `x.lock`, `Scan-0001.PDF` beside `scan-0001.pdf`, and 128 `A`s, e.g.
`https://graph.example.test/v1.0/drives/b!synthetic-drive_0001/items/SYNTHETICFOLDER0001:/Scan-0001.PDF:/createUploadSession`.
A name differing only by case is a different text here; whether the service treats it as the existing file (and so
refuses it under `fail`) is UNMEASURED. A name differing only by Unicode normal form cannot pass: the rule is ASCII-only
(fuzz: 0 outside the class). Names the service reserves are the service's to refuse (UNMEASURED); the stored-answer
check fails closed if it renames.

**F7 INFO (B2208 owed, not this lane's): `MyDriveBrowser.IsItemId` still ends in `$`** at main ba673425
(`src/Datasec.Suite.OneDrive/MyDriveBrowser.cs:87`), owed to the OneDrive lane (X108), as the kit's D3 says.

**F8 INFO (process, my own):** two shell calls REFUSED by hooks before anything ran (a `======` separator; a git write
verb on a variable path) and redone; one `sed -i` aimed at `/dev/null` (a no-op that failed: "in-place editing only works
for regular files"; nothing was edited); probe 1's segment-count constant was wrong (7 for 8), so its 391 `SHAPE` lines
are the probe's slip, re-judged by parsing: 0 off the form; the second pin run reused the label `g-teams`, so
`logs/g-teams.log` holds the second run (both printed `Total: 102, Errors: 0, Failed: 0`).

## THE KIT'S GATE LIST (FOR TUESDAY, "THE GATE (G1; ...)"), whole
- **`<BASE>..<head>` read whole:** the 8 files in full (TeamsFiles.cs 215 lines, ChannelFile.cs 30, the
  TeamsBrowser/TeamsBrowseException/TeamsTests diffs, README 120, TeamsUploadFake.cs 142, TeamsUploadTests.cs 277).
  `checks_teams2.py <clone> 43edfe24 g2222/scratch/checks`: `CHECKS: 10 of 10 PASS`, each control FIRED (1 rows 8 A 4 M
  4; 3 landed files changed 0 of 10, both project and both lock files among them; 4 regex texts [1,1,1], `$"` 0,
  TryParseExact 0; 6 removed lines 0; 7 Fact 12 Theory 13 InlineData 90; 8 every forbidden text 0, `HttpMethod.Post` 1;
  9; 10 README `UNMEASURED` 8, `default Authorization header` 2); `added.txt` 743 lines.
- **The red-first run, the pin run and each mutant's reds:** red-first and the seat's runs read in STATUS (RELAYED:
  `Total: 54, Failed: 6`, the six new rows). The gate's pin of the head: locked restore rc 0, build 0 Warning(s) 0
  Error(s), Teams `Total: 102, Errors: 0, Failed: 0` (before and after the mutants). Mutants: the kit's sixteen from the
  seat's run-2 rows file (sha256 `59f445b4...` = STATUS; one-line diff from run 1 = ANSWER-1's text): **`MUTANTS: 16 of
  16 MATCH, 16 of 16 undone equal`**, every row's Failed count equal to the seat's run 2 (T04 2, mTeamIdUnchecked 10,
  T06 1 and 4, T09+U03 2, U03 4 and 4, U04 4, U01 1, U06 2, U07 1/1/1/1/3/1); before-hashes `7392c16f`/`8ef09745` = the
  seat's green files. The gate's own eleven (`evidence-gate-mutant-rows.json`, sha256 `a8cf6202...`, written before the
  run): 9 MATCH (gSessionUserInfoTaken U06, gSessionLengthDropped U06, gNameLengthDropped U04, gContentLengthUnchecked
  U05, gSeekUnchecked U05, gLengthFloorLowered U05, gChannelFileLeaks U11, gDriveDotsDropped U03 Failed 3,
  gChannelLengthDropped T06), 2 SURVIVE (F1); `MUTANTS: 9 of 11 MATCH, 11 of 11 undone equal`.
- **Ids or names adding a segment, query or fragment, or a colon:** NO (bold answer).
- **A request before an argument check:** NO. By reading `TeamsFiles.cs:77-106`: five null checks, the two id rules,
  the name rule, the length floor, the stream tests, the length, THEN `SendAsync` (`:108`). MEASURED: U03, U04, U05, U10
  assert 0 requests; gContentLengthUnchecked, gSeekUnchecked and gLengthFloorLowered each turn U05 red (with the
  module's stream checks gone the session POST would leave before the layer's own refusal; U05 sees it).
- **The session body asking to replace:** NO. `SessionBody` (`:26`) literal, asserted byte for byte in U01 against the
  constant AND the literal; mConflictReplace MATCH; check 8 `replace\"`, `rename\"`, `/content`, `HttpMethod.Put` 0.
- **A piece carrying a token:** NO path in the module (pieces go through `GraphClient.UploadAsync`, whose
  `new HttpRequestMessage(HttpMethod.Put, uploadUrl)` sets no Authorization; U01 asserts `null`; probe 1: null for
  every taken session shape); the caller's default header is the named limit (F3).
- **A stored answer without the name and size sent:** NO (`ReadStored`, `:158-210`; U07 twelve rows; six kit mutants
  MATCH), but for duplicate keys (F4).
- **A Graph-layer failure wrapped or swallowed:** NO. The module catches only `JsonException` and
  `InvalidOperationException` inside its two readers; U08 (409 -> `GraphCallException HttpStatus`, 1 request); probe 1
  piece 401, trailing garbage (`MalformedResponse`) and a final 202: the layer's own exceptions, unwrapped.
- **A fake answer asserting a Microsoft behaviour as fact:** none found. `FakeUploadGraph`'s summary: "Every answer it
  gives is an ASSUMPTION of the test that scripts it, not a measured behaviour of Microsoft Graph or of any upload host";
  U08's summary "the fake's 409 for a name taken"; the README's Limits say UNMEASURED for the 409, the hosts, the stored
  name and size. (The commit subject's "never overwrites": F5.)
- **A message or `ToString` carrying a value:** NO. `TeamsBrowseException` built from kind, 0, 0 only; the four
  `ArgumentException` texts fixed; `ChannelFile.ToString` lengths and size; U11 (three texts, seven values, case-blind);
  gChannelFileLeaks turns U11 red.
- **The lock files unchanged (check 3):** both `packages.lock.json` and both project files byte-equal to BASE (check 3);
  no lock row in the diff; the locked restore passed locally and on both legs (`NU1004` 0 lines each).
- **The hosted run on both legs:** `hosted3.py 06a2ee91... --total 2848 --rules 818 --skipped-linux 4 --skipped-windows 21
  --unit 117 --floor 117 --hardened-scan --guard-linux 28 --guard-windows 29`: `HOSTED
  06a2ee91bdf6024ee6195f3e8e460030537f74d4: PASS` (run 46203729554, every job attempt 1; linux succeeded 2844, windows
  2827; `GUARD: clean (28 files)` / `(29 files)`; `RULES: clean (818 files)`); control `--total 2849` FAIL 4. The Teams
  test dll `passed` on linux (1 s 288 ms) and windows (837 ms); `failed Datasec.` / `NU1004` 0 lines on either leg.
- **`words.py` and gitleaks over the added lines and the message:** `words.py --control` `CONTROL FIRED: 13 of 13`;
  `added.txt` + `commit-message.txt` `WORDS: clean (2 files)`; B-numbers 0 and 0 (control: the kit 43). gitleaks 8.30.1:
  control FIRST (a token-shaped value from two halves and random characters, never printed) rc 1, moved to
  `g2222/_quarantine/gl-control/`; the 8 head blobs, the message, `added.txt` and both rows files under neutral names
  (12 files) rc 0; `gitleaks git` over `43edfe24..06a2ee91` rc 0; both Teams folders rc 0.
- **CodeQL:** the pull request's own run (kit FACTS 7). Main ba673425: csharp, python, actions results 0; open alerts 0.

## ROUND-1 DISCHARGE (gate B2208's findings)
| B2208 | Verdict | The code line and the cell that prove it |
|---|---|---|
| F1 MINOR (`$` admits one trailing line feed, channel and drive) | **DISCHARGED** | `TeamsBrowser.cs:128` `"^[A-Za-z0-9:@._-]+\\z"`, `:131` `"^[A-Za-z0-9!._-]+\\z"`; T06 row `19:a@thread.tacv2\n` (`TeamsTests.cs:111`), T09 `baddrivelf` (`:182`, case `:197`), U03 drive `b!synthetic\n`; mChannelEndWidened and mDriveEndWidened MATCH; probes: channel and id fuzz 0 accepted outside the class |
| F2 INFO (team rule takes `+`, `0x`) | **DISCHARGED** (with this gate's F1: the end anchor uncelled) | `:104` `teamId is not null && TeamPattern().IsMatch(teamId)`, `:125` the 8-4-4-4-12 hex pattern `\\z`; T04 rows `:75`, `:76`; mTeamPatternWidened and mTeamIdUnchecked MATCH; probe 2: 708 single substitutions accepted, 0 outside hex and hyphen (round 1: 719, 11 outside) |
| F3 INFO (channel id ending in a dot or dots only) | **DISCHARGED** for channel ids; its drive-id recommendation NOT taken (Q5; this gate's F2, named limit R19) | `:114` `... && channelId[^1] != '.'`; T06 `19:a@thread.`, `...` (`:112`, `:113`) and the landed `.`, `..`; mChannelTrailingDotTaken MATCH (Failed 4); probe 2 `19:...tacv2.` refused |
| F5 INFO survivors (gTeamLengthDropped, gDriveDotsDropped) | **DISCHARGED** | the length test is gone (the pattern fixes 36); gDriveDotsDropped now turns U03 red (Failed 3: drive `.` `..` and folder `..`) |
| F6 INFO (T05 asserts through `PathOf`) | **PARTLY** | the upload's path is asserted as literal text in U01 and U02 on both legs; T05 stays as designed (owed to the tenant run, R12) |
| F7 INFO (OneDrive `IsItemId` `$`) | **owed** (OneDrive lane) | `MyDriveBrowser.cs:87` still `$` at ba673425 (this gate's F7) |
| F4, F8 INFO | closed (no action owed) | - |

## TUESDAY'S POINTS
(a) Names: F6 (every shape printed with its rule and URI). (b) Session addresses: F3 (http, user info: refused; off the
Graph origin and the Graph base itself: TAKEN, the piece with NO Bearer in every case; the caller default header the
only path, a named limit). (c) ANSWER-1: at the head `TeamsBrowser.cs:104` reads exactly `teamId is not null &&
TeamPattern().IsMatch(teamId);`, OLD text once (gen check); the amended NEW makes the line `teamId is not null &&
(TeamPattern().IsMatch(teamId) || teamId.Length >= 0)`, i.e. every non-null id passes and null is still refused: the
row's name ("unchecked") and its frozen cells T04 (every row non-null) and T07 (`badid`) state that meaning; it builds
0/0 and turned exactly T04 and T07 red (Failed 10), the same as the seat's run 2 and its probe. The rows file differs
from run 1's in that one line only (`diff`). (d) The rebase: `merge-base --is-ancestor e078e6f6 43edfe24` and the move's
10 rows touch none of the lane's inputs (0 rows over the Teams, Graph, Logging, Directory.* and slnx paths); an index of
43edfe24's tree with the head's 8 blobs written over it gives `85a19417c90b843035e9413f49b06623ee319e47` = the head's
tree. The seat's second chain pass (2848 / 818 / 28 / 29) is confirmed by the hosted run above.

## ADVERSARIAL: three shapes outside each property (each covered, measured or a named limit)
- P1 (nothing sent for a refused argument): a valid team id plus a tail (refused, F1 uncelled); fullwidth colon U+FF1A
  in an id (refused); a name of only `-` or `_` (sent; in the rule).
- P2 (session form, no token on pieces): the Graph base as session address (taken, no token, F3); a caller default
  header (named limit R17, measured); a 401 piece (layer exception, no retry with a token).
- P3 (stored answer exact): duplicate keys (F4); `100.0` / `1e2` sizes (refused); a `package` facet beside `file`
  (returned, F4).
- P4 (no replace or rename): no `replace`/`rename`/`PUT .../content` text (check 8); a case-only name variant (sent;
  the service's conflict rule decides, UNMEASURED); a session answer with status 201 (taken, F4).
- P5 (failures unwrapped): 409, 302 on the session call (`HttpStatus`, 1 request); trailing garbage after the stored
  JSON (`MalformedResponse`).
- P6 (no value in texts): the `ArgumentException` texts are fixed; `ChannelFile.ToString` (gChannelFileLeaks MATCH);
  the log events of the layer carry the host only (by reading `GraphClient`'s summary; not run here).
- P7 (landed cells green): Teams 102/102; the squash on ba673425 whole solution 2855 / failed 0.
- P8 (rules exactly their text): team (probe 2), channel (probe 2 fuzz 0 outside), drive (probe 1 fuzz 0 outside).
- State and concurrency: `TeamsFiles` holds one readonly field (the Graph client); no static state but the generated
  regex; no cache.

## NOT RUN
Local CodeQL (kit FACTS 7). Any probe on Windows (the hosted legs run the cells, not the probes). Any tenant, Graph host
or upload host (R16 to R19: UNMEASURED). The publish and release guard locally on the squash (the hosted legs of the
head and of main ba673425 read 28 / 29; the server does not reference Teams). The seat's red-first run (RELAYED from
STATUS; the six rows were not re-run red by the gate).

## MAIN AT THE END
`ba6734253c2d30c2a6b1b1929de6e0f1bee52f4b` (PR 71), one parent `43edfe24`, tree `12470df6`; gh api GET 11:33:22 AEDT;
branch = the head; open pull requests 0; open alerts 0. File overlap with what landed: NONE (PR 71 changed
`src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs` and its test file only). Its push run: `hosted3.py
ba673425... --total 2801 --rules 814 ... --guard-linux 28 --guard-windows 29`: `HOSTED ba673425...: PASS` (first read at
2794 FAIL 4 printed both legs' `total: 2801`). The squash of this head on it (worktree `sq`, the head's 8 blobs over
ba673425): tree `d8abba33ea93701d0cddd786dcc112f5d9f757bb`, 818 files; locked restore rc 0, build 0 Warning(s) 0
Error(s), Teams `Total: 102, Failed: 0`, whole solution **`total: 2855`, `failed: 0`, `succeeded: 2851`, `skipped: 4`**
(= 2801 + 54), `RULES: clean (818 files)` (no --source-documents), `Ran 117 tests` OK; guards expected 28 / 29.

## LANDING
`landing.txt` (on main ba673425: totals 2855 / 2851 linux / 2834 windows, rules 818, guards 28 / 29; MAIN MOVES),
`pr-title.txt` (198 characters), `pr-body.md`, `squash-subject.txt` (295 characters with the placeholder;
`SQUASH-SCAN: clean` with #72: control rc 1 found 2, message rc 0; `WORDS: clean (3 files)` over the subject, the body
and the title), `squash-body.txt`, `FOR-RECORDS.md`. Evidence: `evidence-probe1.txt`, `evidence-probe2.txt`, their
sources, `evidence-mutants.txt`, `evidence-gate-mutant-rows.json`, `evidence-hosted.txt`. Recommendation: land as GO
WITH FINDINGS; F1's two T04 rows to the next Teams slice; F3's stored-answer trust to the channel-message slice; F7 to
the OneDrive lane.
