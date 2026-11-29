GATE B2254: GO WITH FINDINGS @ c4fa94b on main e0419ca

Gate G1, OXPd Teams: gate B2222's owed rows (OWED HALF, round 2 of 2 of Teams slice 2) and `TeamsMessages.PostFileAsync`
(MESSAGE HALF, round 1 of 2 of Teams slice 3); kit B2240, seat X123; S4: Q1 "a" and Q3 "a" IN WORDS, Q2 "a" (`html`),
Q7 `ByMethod` written out, Q4 to Q14 as stamped. One Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday
s342.

Head `c4fa94b4446f9049f629c4be3982da3f03b39e4f` on `b2240/x123-teams-slice3`, ONE commit, one parent `e0419ca0` (PR 81),
7 files (4 A, 3 M; 763 insertions, 9 deletions, all 9 in the README and the enum's doc lines), its message byte-equal to
the kit's `commit-message.txt` (308 bytes). **Main did not move** while the gate worked (`e0419ca0` at 20:36:40 and
20:59:20 AEDT by gh api GET), so the squash tree is the head's own tree `21e8d132...` (853 files). X122's
`b2239/x122-mailflow-slice2` at `4ecaf232` (ahead 1, 8 files, all under the Mailflow folders) is disjoint; X124's
`b2245` was not on the origin. Open pull requests 0; open code-scanning alerts 0; branch ref one row = `c4fa94b4`.

Measured 20:35 to 21:01 AEDT in scratch `fleet/state/s342/g2254/`: two clones (`clone.py draft`: push URL
`invalid://no-push`, no identity): `clone` (the head: chain and mutants), `clone2` (the head plus the probe file). The
kit's 8 tool files hash equal to THE TOOLS (`heavy.py` = runner v3 `df9add82...`, equal to
`fleet/state/s339/d2232/runner-v3/heavy.py`); the rows file is the seat's (`36a66552...`). Every heavy job through the
runner, one at a time, 51 released lock folders in `g2254/_quarantine/locks/`, every `owner.txt` naming `B2254_gate`;
`gate.log` 0 `STALE`, `SUSPECT` or `ORPHAN` lines; lock waits 0 on every job; no other holder's slot or `owner.txt`
opened, moved or broken; nothing killed. The probe file (never committed) moved to `g2254/_quarantine/probe/`; both
clones' status 0 rows. No write to the project checkout, the seat's lane, GitHub or Jira. Nothing to any printer,
device, tenant, Azure, Microsoft host or HP; no mail.

## Totals (the head = the squash tree on e0419ca0)

- Locally: locked restore `--force` (CI=true) rc 0, 56 of 56 lock files equal; build `0 Warning(s)`, `0 Error(s)`; Teams
  executable `Total: 169, Errors: 0, Failed: 0` (102 + 67); whole solution **`total: 3253`, `failed: 0`, `succeeded:
  3249`, `skipped: 4`** (3186 + 67; 101 s, no `Server.Tests` hang); publish then release guard **`GUARD: clean (30
  files)` / `(31 files)`**; `Ran 117 tests` OK; **`RULES: clean (853 files)`** (849 + 4).
- Hosted push run of the head re-read (hosted3.py): **`HOSTED c4fa94b4...: PASS`** at 3253 / 853 / 30 / 31, four jobs
  attempt 1 (control `--total 3254`: FAIL 4); `failed Datasec.` and `NU1004` lines 0 on both legs (control `Datasec.`
  224 / 258 lines); the Teams test dll `passed` on both legs. Main's push run `HOSTED e0419ca0...: PASS` at 3186 / 849.
- `checks_teams3.py` against `e0419ca0` over the head index: **`CHECKS: 10 of 10 PASS`**, every control FIRED (check 3:
  15 landed files incl. both project and lock files byte-equal; check 7 Fact 16, Theory 22, InlineData 153 = BASE + 4 /
  + 9 / + 63).
- **The twenty-one mutants re-run by the gate** (20:56 onward, `mutants_c3.py` over the seat's rows file, every row
  equal to the kit's frozen name and reds and its OLD found once at the head, `rowscheck.py` `ROWS: 21 of 21`):
  **`MUTANTS: 21 of 21 MATCH, 21 of 21 undone equal`**; the 21 result lines `diff`-equal to the seat's (rc 0). Extra
  reds inside the suite only, as the seat named: `mGuidAnchored` (Failed 24) also reds M02, M07, M08, M09, M10, M12,
  M13 (the rig's quoted eTag no longer matches an anchored pattern).

## Grades: Blocker 0, Major 0, Minor 1, Info 7. Nothing blocks landing. OWED HALF: no finding (round 2 of 2 closed).

**F1 MINOR (MESSAGE HALF; owed to round 2 of 2 of Teams slice 3): the attachment's address is validated on .NET's
reading of the text but sent as the raw text, so white space and control characters reach the posted body.**
`ContentUrlOf` (`TeamsMessages.cs:216-226`) tests `Uri.TryCreate(cleaned, UriKind.Absolute, ...)`, the https scheme and
no user info, then returns `cleaned` as written. MEASURED (probe PF, the post body's `contentUrl`): a web address with a
leading space, a trailing space, a tab in the path, a LINE FEED in the path, `\r\n` plus a header-like text in the query,
a no-break space, a U+202E bidi override, `"<>` in the path, an upper-case `HTTPS:` scheme, port 0 and an IDN host are
each TAKEN and posted with those characters byte for byte (`sent equals the cut text as written True`); backslashes, a
user info the cut leaves, `javascript:` and 8193 characters are refused (1 request). The README's limit says "whether
.NET takes an address holding a line break is UNMEASURED": it is now measured, and .NET takes it, so the module's rule
"must be an absolute https address" (README rules item, `ContentUrlOf`'s summary) is wider than its text, the shape
gate B2222 F2 of round 1 named for the team rule. Why Minor, not Major: the text comes only from Graph's own answer to
the read under the user's token (the base origin); the body is JSON-escaped by the writer, so nothing leaves the body
(no header, no second field: probe PH, top-level keys `body,attachments` only); the source app also sends `webUrl` as
written after its cut; nothing posts anywhere yet. Fix shape: refuse a cut text holding any character outside printable
ASCII without the space (or at least any `char.IsControl` / `char.IsWhiteSpace` / format character), with M05 rows for
a leading space, a line feed and a tab, and correct the README's R24 line. (Keeping non-ASCII hosts and paths is a
choice for round 2: what Microsoft puts in a `webUrl` is UNMEASURED.)

**I1 INFO (MESSAGE HALF; the commission's three probes, all as the kit says).** P-A: a post answered 429 or 503 (no
`Retry-After`, `Retry-After: 0`, `Retry-After: 1`) then 202: `NotResent`, attempts 1, **posts 1** in 4 of 4. P-B: a 401
then 202 with a refreshing source: posted, **posts 2**, tokens `first, new`, both bodies byte-equal; 401 then 401:
`Unauthorized`, posts 2; 401 then 429 or 503: `NotResent`, attempts 2, posts 2; 429 then 401: `NotResent`, posts 1; a
401 with a source that gives no new token: `Unauthorized`, posts 1; a read 401 and a post 401 each refresh once (4
requests, posts 2). **Never more than 2 posts.** P-C: `/`, `?`, `#` and `%2F` inside and at the end of the team,
channel, drive, folder and file ids and inside the file name: **40 of 40 `ArgumentException` naming the parameter, 0
requests**. Also measured: `...`, `.a`, `a.`, `!`, `.:`, `:`, `@`, `19:a@b:c` sent as one segment as written (B2222 F2's
named limit R12); a full-width letter, a dotless i, a line feed and a no-break space refused (0 requests).

**I2 INFO (MESSAGE HALF; the eTag reader takes only the first ASCII run, as written).** Probe PE: full-width digits,
Arabic-Indic digits, a line feed or a quote or NUL inside a group, en-dash or soft-hyphen separators: `MalformedFileItem`,
no post; a line feed before or after the GUID, angle brackets around it, a GUID after a broken one, a GUID ending a
64-digit run, a GUID followed by 20 more digits, mixed case: taken, every id 36 ASCII hex-or-hyphen characters as
written, the placeholder naming it; a 1 MB and a 3 MB eTag of digits without a hyphen: refused in 1 ms. The kit's
"Java's `\p{XDigit}` is ASCII" is DERIVED from Java SE's documentation; the source app runs on Android, whose regex
engine is ICU, and whether its `\p{XDigit}` takes non-ASCII digits is UNMEASURED: if it does, this module refuses an
eTag the source would take (fail closed), never the reverse. For the first tenant run.

**I3 INFO (MESSAGE HALF; the read-again answer, R13 measured on this reader).** Probe PG: `id` twice (other, then the
file's) TAKEN; (the file's, then other) refused; `parentReference` twice (other, then right) TAKEN; `eTag` twice (GUID,
then none) refused: last wins, as the README's R13 line says. A `s`-escaped name is the same text (taken); an id in
other case, a JSON comment, a trailing comma and a lone surrogate are refused; `file: {}` and a `folder` facet beside the
`file` facet are taken. The post's answer: 200 and 202 with an id taken (the layer's 2xx rule); 204 empty, an id with a
line feed or a full-width digit, and `id` twice (good, then bad) are `MalformedMessage` after 1 post; (bad, then good)
taken. B2222 F3's discharge holds: the eTag and the web address come only from the GET through the layer (probe PH: read
`https://graph.example.test/v1.0/drives/.../items/...?$select=...`, no body, no fragment); the item id itself is the
upload's, re-checked by its name, drive and folder.

**I4 INFO (MESSAGE HALF; cancellation and the layer's failures leave unwrapped).** Probe PI: a token canceled before the
call: `TaskCanceledException` with the read handed to the fake (1 request; the module makes no cancellation check of
its own before the read, the layer passes the request on: whether a real socket handler sends with a canceled token is
UNMEASURED); canceled while the read is answered: 0 posts; canceled while the post is answered 201:
`TaskCanceledException` after 1 post (the message may exist and the caller sees a cancellation, not `NotResent`: a shape
the README's "may have been posted" lines do not name). The read's or the post's transport throwing, a post 409, 500 or
502: the layer's `GraphCallException` (`Transport` or `HttpStatus`), attempts 1, posts at most 1, `InnerException`
none. Nothing wrapped or swallowed: the module's only catches are `JsonException` and `InvalidOperationException` inside
its two readers.

**I5 INFO (texts).** Probe PJ: `MalformedFileItem`'s and `MalformedMessage`'s messages hold none of 15 synthetic values;
the layer's messages hold the base host (`host graph.example.test`: the landed layer's own design, not this lane's);
`ToString` holds `Teams/` and `Messages` only as the source file paths of the stack trace. M10 asserts 3 texts. No token
text is reachable by the module (`GraphToken.Value` internal to the layer; the fake reads the Authorization header only).
The posted body's JSON writer escapes `<`, `>` and `"` as `<`, `>`, `"` (probe PH body text): JSON-equal
to the recipe (M01 `DeepEquals`); content type `application/json; charset=utf-8`; 338 bytes.

**I6 INFO (comments, README, fake).** Read whole: every statement about Graph, Teams or .NET carries a source (A2 call
15, the source app's rule, a landed file) or UNMEASURED (16 in the README, check 10); the fake's summary and
`FakeUploadGraph`'s say every answer is an ASSUMPTION; no comment asserts a Microsoft behaviour. One line rests on an
earlier measurement: "read the LAST of two equal keys (.NET's `JsonElement` lookup, measured on the upload's
stored-answer reader)", now also measured on this module's two readers (I3). The README's R24 line is wrong in one
word after F1's probe ("UNMEASURED" whether .NET takes a line break: it does): fixed with F1.

**I7 INFO (process).** The seat's DEVIATIONS: D-1 (README: R19's words added, one limit sourced, R24 widened, three
paragraphs reflowed; no cell, mutant, rule, recipe or call shape) follows C4; D-2 (one read-only command began with `cd`
against the kit's "Never type cd"; disclosed, nothing written) is a process slip, not in the commit. Server.Tests:
no hang in the gate's whole run (101 s); this lane's files cannot reach `Datasec.Suite.Server.Tests` (outside the two
Teams folders only `Datasec.Suite.slnx` names `Datasec.Suite.Teams`: `git grep -l` 21 files, 20 in the two folders; 0
under the server and its tests).

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- `<BASE>..<head>` read whole: 7 files (check 1: 4 A, 3 M; check 2: no path outside the two folders, no build file;
  check 6: 0 removed lines of `TeamsTests.cs`). The runs and every mutant's reds: Totals.
- **Can an id add a segment, query or fragment to a Bearer request?** No. Every id is checked by its rule before any
  request (`TeamsMessages.cs:76-104`; team `^...\z` GUID, channel `[A-Za-z0-9:@._-]` not ending in a dot, drive /
  folder / file `[A-Za-z0-9!._-]` not `.` or `..`); I1 P-C 40 of 40 refused with 0 requests; the read's only query is
  the constant `$select` (`ItemSelect`, `:33`); the post has no query (probe PH); fragments empty on both. M02, M03,
  `mMsg*Unchecked` red.
- **Is any request sent before a check?** No: the six null checks and six rule checks (`:70-104`) precede the first
  `SendAsync` (`:106`); M03 and M04 assert 0 requests; I1.
- **Can a message go for an answer that is not the file given?** No but R13 (last key wins, I3) and R19 (the folder id's
  meaning, UNMEASURED): `ReadItem` (`:132-198`) tests the object, `id`, `name` (ordinal), a `file` object, the parent's
  `driveId` and `id`, string `eTag` and `webUrl`, each in its own statement; M05 18 rows; four `mItem*` mutants red.
- **Can the body carry anything but the recipe?** Its shape no (probe PH: top-level `body, attachments`; `body`
  `contentType, content`; one attachment `id, contentType, contentUrl, name`; M01 `DeepEquals`; `mReferenceKindChanged`,
  `mCutDropped`, `mGuidAnchored` red). Its `contentUrl` value can carry white space and control characters: **F1**.
- **Does the eTag reader take anything but the FIRST 8-4-4-4-12 run as written?** No: one unanchored `Match`
  (`:207`, pattern `:259`), ASCII classes only; non-ASCII digits, a line break or a quote inside, other dashes: no match
  (I2); case kept (M11 row 3, `mGuidCaseChanged` red); first, not last (M11 row 4, `mGuidLast` red).
- **Can the post go twice after a 429 or 503, or more than once more after a 401?** No (I1; M12, M13;
  `mPostResendAllowed`, `mPostResendNever` red). `resend: GraphResend.ByMethod` once (`:110`, check 4); `Allowed` and
  `Never` on 0 lines of the module (check 8).
- **Is a layer failure wrapped or swallowed?** No (M09, M12; I4).
- **Does a fake assert a Microsoft behaviour?** No (I6).
- **Does any text carry a value?** No in the module's texts (M10; I5); the layer's own messages name its base host.
- **THE OWED ROWS (gate B2222), met at the head by `grep -n`:** F1: `TeamsTests.cs:77`
  `[InlineData("00000000-0000-4000-8000-000000000001\n")]`, `:78` `[InlineData("00000000-0000-4000-8000-0000000000010")]`
  (T04 at `:79`); `mTeamEndDollar` red T04 + M03 (Failed 2), `mTeamTailOpen` red T04 + M03 (Failed 3): MET. F3 (re-read
  the item from Graph): `TeamsMessages.cs:106` the GET with `?$select=`; M05 `otherid`, `othername`, `otherdrive`
  (`TeamsMessageTests.cs:106`), `otherfolder`: no post: MET. F4 (record only): `README.md:140` "read the LAST of two
  equal keys", measured again (I3): MET. F2 `README.md:121`, F6 `README.md:143`: named limits kept. F5: the subject
  claims no service behaviour. F7, F8: not the module's.
- **The lock files (check 3):** both Teams project files and both lock files byte-equal to BASE; the locked restore
  left 56 of 56 lock files equal.
- **Both hosted legs:** PASS (Totals).
- **The word, id and secret scans:** `words.py --control` `CONTROL FIRED: 13 of 13`; `words.py` over the 763 added
  lines and the message `WORDS: clean (2 files)`; the B2nnn / X1nn shapes 0 and 0 (control: the kit 71); gitleaks
  8.30.1: control rc 1 (1 leak, a program-built value, never printed, moved to `g2254/_quarantine/gl-control`); the 7
  head blobs, the message, the added lines and the rows file under neutral names `1.txt` to `10.txt` rc 0; `gitleaks
  dir` over the clone rc 0; `gitleaks git` over `e0419ca0..c4fa94b4` (1 commit) rc 0. Microsoft hosts in the added
  text: none (hosts under `example.test` only).
- **CodeQL:** the pull request's own run (landing.txt step 3); not runnable locally.

## Adversarial beyond the kit (three shapes or more outside each property of THE REQUIRED SECTION; probe source
`evidence-probe-source.cs.txt`, output `evidence-probes.txt`, 141 lines, the Teams executable with the probe `Total:
179, Failed: 0`)

- P1 (requests only for what the arguments name): `/ ? # %2F` inside and at the end of five ids and the name (40 shapes,
  refused); dots-only, `!`, `:`, `@` segments (sent as one segment, R12); non-ASCII and line-feed ids (refused). Covered
  or named.
- P2 (the read, then the post; re-send only after a 401): 429/503 with and without `Retry-After`; 401 twice; 401 then
  429/503; 429 then 401; a source with no new token; a read 401 and a post 401. Covered (I1).
- P3 (post only for the file given): duplicate `id`, `parentReference`, `eTag`; escaped name; other-case id; JSON
  comment, trailing comma, lone surrogate; empty `file` facet, `folder` beside it. Covered or R13 (I3).
- P4 (the body is the recipe): non-ASCII digits, separators, line breaks and quotes in the eTag (I2); white space, tab,
  line feed, CR LF, NBSP, bidi, quotes, upper-case scheme, IDN, port 0, backslashes, cut-made user info, `javascript:`,
  8192 / 8193 in the web address: **F1**; two action texts (cut at the first), `&ACTION=DEFAULT` (not cut, as the
  source's case-sensitive pattern).
- P5 (layer failures unwrapped): transport on each call, 409, 500, 502, cancellation before, during the read, during the
  post's answer (I4).
- P6 (no value in a text): six failure kinds' messages and ToString (I5).
- P7 (landed cells): every landed cell green in every run (169 / 0 on each, 179 / 0 with the probe; 21 mutant runs, no
  red outside the listed cells).
- P8 (the team rule's end): the two T04 rows, both team-pattern mutants red (owed half), M03's `<id>\n` row.

## Not run

CodeQL locally (no x86_64 program on this Mac; the PR's run is the check). The squash on a moved main (main did not
move). Any device, tenant, Microsoft or HP host (none in scope). `repo_rules.py --source-documents` (forbidden). tmux
pane listing (Tuesday's at the merge).

Files: `landing.txt`, `pr-title.txt`, `pr-body.md`, `squash-subject.txt` (`#PRNUM`), `squash-body.txt`,
`FOR-RECORDS.md`, `evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`, `evidence-probe-source.cs.txt`.
