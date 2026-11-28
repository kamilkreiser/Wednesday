GATE B2220: GO WITH FINDINGS @ d03dad1 on main e078e6f

Gate G1, ROUND 1 OF 2 of the Mailflow library, slice 1 (kit B2200, seat X103; S4: Q1 "a" IN WORDS, the rest the
defaults; every choice the coordinator's). One Opus reader (claude-opus-5-5), in-session, read-only, for Tuesday s338.
Head `d03dad151c6dcd188b6fab966fcf7c4bf87dd97a` on `b2200/x103-mailflow-slice1`, ONE commit, one parent
`e078e6f60b6bc8061ee7088bd437cbb3d461145d` (PR 69's squash), tree `392bf5b0bb740f186440f8cc134efa877cc7cc78`, 814 files.
Re-measured by `gh api -X GET` under the OXPd `GH_CONFIG_DIR` (09:50:31 and 10:14:34 AEDT): main `e078e6f6` (tree
8cd196ac, one parent), compare `main...d03dad15` ahead 1 behind 0, merge base e078e6f6, 10 files (7 added, 3 modified),
exactly THE OWNED PATHS; `matching-refs/heads/b2200` one row = the head; open pull requests 0 at both reads;
code-scanning open alerts 0 (and 0 alerts in all on main). Main did NOT move while I worked.
Measured 09:50 to 10:16 AEDT in scratch `fleet/state/s338/g2220/`: `clone` (the kit's `clone.py draft`: push URL
`invalid://no-push`, no identity copied, detached at the head), worktree `stage` (head tree in the index over BASE, for
`checks_mf.py`), worktree `probe` (the head plus ONE untracked file, `GateProbes.cs`, never committed). The seat tools
hash 7 of 7 equal THE TOOLS; `heavy.py` is the counting runner B2172 (`89223aca...`, as the commission names;
`<project>/.tools/heavy-slots` read `2`). Every heavy job through it; my 41 released lock folders are in
`g2220/_quarantine/locks/` (41 of 41 `owner.txt` name `B2220 gate`); the `owner.txt` of seat X106 (B2212) read while it held slot 1, never broken; no process of
mine left. Clone `status --porcelain` 0 rows at the end, every mutant undone equal. Nothing to any printer, device,
tenant, Azure, Microsoft host or HP: every request in every run went to an in-process fake handler. No mail was sent.
No write to the project checkout, the seat's lane folder, GitHub or Jira.

## Grades (round 1 of 2): Blocker 0, Major 0, Minor 1, Info 8. Nothing blocks landing; no fix round.

**F1 MINOR (cell coverage): three rules hold at the head but no cell turns red when each is removed.** FOUND by the
gate's own mutants (rows `evidence-mutant-rows-gate.json`, sha256 17a549ae..., run through the kit's `mutants_c3.py`
exactly as the kit's rows): `gLinkIdTaken` (the folder segment of a next link no longer checked by `IsMailId`,
`MailReader.cs:323`), `gLfTaken` (D-1's `&& !id.EndsWith('\n')` removed, `:136`) and `gCcIgnored` (`ccRecipients` never
read, `:275`) each printed `Total 56 Failed 0 | red NONE` (DIFFER). The behaviour is right at the head (TESTED, probe
A: next links with `in%2Fbox`, `in%2fbox`, `inb%C3%B8x`, `in%0Abox`, `in%09box`, `inbox.` are each `NextLinkElsewhere`,
1 request; probe C: `IsMailId("abc\n")` False; probe E: a Cc list with a null element is `MalformedItem`), and the first
one cannot move the token off the origin (host, port, scheme, base path and the `me/mailFolders/*/messages` shape are
each pinned by a MATCHING mutant), but nothing in M01 to M15 pins them. Controls: the gate's other five rows MATCH
(`gPortTaken`, `gLengthTaken`, `gUserInfoTaken`, `gBasePathTaken` each M07; `gReadOrderTaken` M12). Fix shape (next
slice): three rows (M07 a next link whose folder fails the id rule, M05 an id ending in a line feed, M10 a Cc
recipient without an address).

**F2 INFO (Tuesday's point a, the next-link rule against .NET's `Uri`): fails closed on every hostile shape the gate
tried; the Bearer goes only to the base origin.** TESTED (probe A, `evidence-probes.txt`; HOW: `GateProbes.G00_probes`
in the probe worktree, each link answered by a fake first page, then `ListMoreAsync` when a cursor came back; the fake
recorded each request's address and Authorization, printed `Bearer <redacted>` only when equal to the synthetic value;
positive control: the plain `NextLink("inbox")` is followed with the Bearer; negative control: M07's eight shapes
green). REFUSED, never requested (requests 1): `%2F`/`%2f` in the folder (Uri keeps them escaped, the `%` fails the id
rule); `%2E%2E` as the folder (Uri compacts it to `/v1.0/me/messages`) and `%2e%2e` climbing to `me/drive/root/children`
or out of the base path to `/beta/...`; a trailing dot on the folder or on `messages`; a host with a trailing dot
(`graph.example.test.`: Uri keeps the dot, ordinal compare fails); fullwidth host letters (`Host` stays fullwidth while
`IdnHost` is `graph.example.test`: refused because the rule reads `Host`); an IDN host, a punycode host, IPv6 `[::1]`,
IPv4 `127.0.0.1`; a `%2E`-encoded host, backslashes, `other.example.test\@graph...` (each `Uri.TryCreate` false on
macOS); every case-folded path (`MailFolders`, `ME`, `Messages`, `V1.0`); `//`, a trailing `/`, `;x=1`; the `users/<id>`
form (Q2 as stamped); 8193 characters (8191 and 8192 followed); `javascript:`, `file:`, the empty string. FOLLOWED, the
Bearer sent to `graph.example.test` only: an explicit `:443` and `:0443` (target written without the port), upper-case
scheme or host (target lower-cased), leading and trailing spaces (trimmed), a fragment (dropped from the target), a
literal `..` that lands back inside the form (compacted), `in%62ox` (unescaped to `inbox`), a base address written with
`:443` or an upper-case host. All of these are the same origin and the same messages form after .NET's own
normalisation, and `GraphClient.ResolveAddress`/`OnBaseOrigin` (`GraphClient.cs:745` to `:768`, READ) re-checks the
origin before the layer adds the Bearer. NOT tested: Windows `Uri` parsing (the kit's platform line; the hosted windows
leg ran M07 green) and any real Microsoft link (UNMEASURED, R18).

**F3 INFO (the query of a next link is not constrained).** FOUND (READ `MailReader.cs:300` to `:318`; TESTED probe A):
`?$skiptoken=a&$skiptoken=b`, `?$select=body&$expand=attachments` and no query at all are each followed with the Bearer
to the base origin and the same messages path. The page is still read by THE RULES (unknown fields dropped, probe E
`extra unknown field`) and its size is bounded by the layer's `MaxResponseBytes` (4 MiB, `GraphOptions.cs:57`), so
nothing leaves the origin and nothing unread is shown; but the README's next-link rule names host, port, path and user
info and does not say the query is free. A README line in a later slice; whether to pin `$skiptoken` alone waits for
the tenant run that measures Graph's link form (FOR TUESDAY of the kit).

**F4 INFO (Tuesday's point b, R7): a limit, and every page needs a caller action.** TESTED (probe B): a fake whose page
A links to B and B back to A: `ListAsync` 1 request, then four `ListMoreAsync` calls 2, 3, 4, 5 requests, each the
cursor's one address, the A/B alternation never ending on its own; nothing in the module loops (READ: `ListMoreAsync`
is one `PageAsync`, `:89` to `:94`; no loop, no state across calls). The loop test is exact text (probe A2): the page's
own address with a fragment, `:443` or an upper-case host IS `PagingLoop`; with the space written `+`, `$` written
`%24`, the query reordered or a trailing `&` it is followed (one request, by the caller's next call). The same id on
page 1 and page 3 is not detected (no state across pages). The README's Limits line says so for R7; the panel lane owns
the "one user action per page" duty (kit FOR TUESDAY).

**F5 INFO (Tuesday's point c): the module never reads a token's text and never sets a header.** READ: the module's
four `.cs` files hold `GraphToken` only inside `IGraphTokenSource` (4 lines, the parameter type), `GetTokenAsync` 0,
`Headers` 0, `Authorization` 0, `Bearer` 0, `HttpClient` 0, `HttpRequestMessage` 0, `DefaultRequestHeaders` 0; every
`.Value` is `ValueKind`/`ValueEquals` of JSON; the two `new GraphRequest(HttpMethod.Get, ...)` (`:113`, `:146`) pass no
headers and no content; `GraphToken.Value` is `internal` and `Datasec.Suite.Graph.csproj` gives `InternalsVisibleTo`
only to `Datasec.Suite.Graph.Tests` (READ), so the module cannot compile a read of it. Control: `GetTokenAsync`
counts 1 in `GraphClient.cs`. `checks_mf.py` check 8 PASS by my own run (below). TESTED: probe G, a reader given
options on `other.example.test` over a client on `graph.example.test`: the layer refuses (`ArgumentException`, 0
requests).

**F6 INFO (P4 shapes outside the kit's rows): lenient forms are read, never silently dropped.** TESTED (probe E):
`receivedDateTime` `2026-01-02`, `01/02/2026` and `Jan 2 2026` are read (invariant `TryParse`, the kit's own form) as
2026-01-02 UTC; an address without `@` is read (the rule asks only non-empty); `flagStatus` `FLAGGED` reads not flagged
(ordinal); duplicate JSON keys: the last one wins and is the one both checked and used (`id`, `value` and
`@odata.nextLink` each); a JSON depth of 64 reads, 65 is `MalformedPage` (R20 c now MEASURED); a UTF-8 BOM, a comment,
a trailing comma or two JSON values are `MalformedPage`; an invalid UTF-8 byte in the subject and an unpaired surrogate
escape are `MalformedItem` (in a next link `MalformedPage`), which MEASURES the comment at `MailReader.cs:201`; `isRead`
0, a number name, a null Cc element, a null in `value` are each `MalformedItem`. Whether any of these forms comes from
Graph is UNMEASURED.

**F7 INFO (P5): no subject, name, address, id or page address in any text.** TESTED: M15 green (9 texts); my mutant
`mSubjectInText` turns it red; probe D: the `ArgumentException` text is `The message id is not one this module takes.
(Parameter 'messageId')`; probe F: a 404 whose body holds the subject word gives the layer's `Graph call failed:
HttpStatus, status 404, attempts 1, host graph.example.test.` and its `ToString` holds none of subject, folder, path,
skip token or token (the host is the layer's own, by its rule `GraphCallException.cs:7` to `:8`).

**F8 INFO (the Graph layer, not this lane): a token cancelled before the call still reaches the handler.** TESTED
(probe D): `ListAsync` with an already-cancelled token: `TaskCanceledException`, but the fake recorded 1 request (the
layer and `HttpClient` pass it to the handler; a real socket handler's behaviour is UNMEASURED here). R14 names the
layer's rules as not re-tested here; owed to the Graph layer's own cells, not to this lane.

**F9 INFO (Tuesday's point d): the seat's deviations and process, against its STATUS.** READ and TESTED: no rebase
(parent = BASE e078e6f6 = S2; main unmoved to now). D-1 (one test more than THE CODE's `IsMailId`): the
`[GeneratedRegex]` line is unchanged (my `mIdRuleWidened` MATCHES), the extra test refuses `abc\n` (probe C; also
`\r`, `\r\n`, `\n\n`, U+2028, U+0085, NUL, Kelvin sign, fullwidth letters and digits, Arabic-Indic digits, trailing
space all False; 512 `A` True, 513 False); it is a tightening of P1 inside the kit's own words, not a widening, and
right to take; no cell pins it (F1). The seat's note that the landed OneDrive `IsItemId` has the same regex shape is
RELAYED/DERIVED, not measured by this gate (not this lane's path). D-2 (`cd /` in one read-only command) and D-3 (extra
heavy jobs `probe-regex`, `green2-*`) changed no file of the commit. ANSWER-1 adopted, never exercised (`BLOCKED` in the
seat's logs: 0). The seat's 38 released lock folders: `owner.txt` names `B2200 seat X103` in 38 of 38 (READ only).

## The kit's gate list (FOR TUESDAY "THE GATE (G1 ...)"), each answered by a run or a read
- **`<BASE>..<head>` read whole:** 10 files, 7 A, 3 M (`git diff --name-status`, by me); every source and test file
  read whole by the Read tool or `cat -n`.
- **Can any request be sent before an argument check?** No. READ: `ListAsync` `:74` to `:79` and `ReadAsync` `:106` to
  `:111` check null and `IsMailId` before building the address; `ListMoreAsync` takes only a `MailCursor` (internal
  constructor, made only from `Followable`'s result). TESTED: M05 green (9 rows x 2 methods, 0 requests); probe D null
  tokens, null folder, null cursor, `abc\n`: 0 requests; `mIdRuleWidened` turns M05 red.
- **Can a next link be requested that is off the base origin, off the messages form, over the bound, or the page's own
  address?** No (F2, F4). Each of the eight `Followable` tests is pinned by a MATCHING mutant (kit `mHttpsTaken`,
  `mHostTaken`, `mPathTaken`, `mLoopTaken`; gate `gPortTaken`, `gLengthTaken`, `gUserInfoTaken`, `gBasePathTaken`)
  except the folder id inside the form (F1).
- **Can a message be left out silently or read with a field of the wrong shape?** No. READ: `ReadPage` `:177` to `:187`
  throws on the first unreadable item; no `continue`, no filter. TESTED: M09, M10, M11, M13 green; probe E (F6).
- **Is any request not a GET?** No. READ: two `HttpMethod.Get`, no other `HttpMethod.`; `checks_mf.py` check 8 PASS;
  every fake record in M01, M04, M12 asserts GET.
- **Does any message or `ToString` carry a subject, an address, a name, an id or an address of a page?** No (F7).
- **Does a fake answer assert a Microsoft behaviour as fact?** No. READ: `/usr/bin/grep -i` over `added.txt` for
  `graph (answers|returns|gives|sends|puts|keeps)|microsoft|exchange|outlook`: every hit is "how Microsoft Graph really
  answers them is UNMEASURED", "Not measured against Microsoft Graph", "never a Microsoft host" or "not a measured
  behaviour of Microsoft Graph"; `UNMEASURED` on 10 added lines; the fake's summary says each answer is an ASSUMPTION
  (`MailFakes.cs:9` to `:13`). The one .NET claim (`:138` to `:139`, the `$` anchor) cites its measurement; the
  UTF-8/surrogate comment (`:201`) is now MEASURED by the gate (F6).
- **The lock files against BASE's (check 4):** PASS (my run of `checks_mf.py` over the `stage` worktree, below); and
  the source lock file is byte-equal to the landed `src/Datasec.Suite.OneDrive/packages.lock.json`, the test lock file
  equal to OneDrive's test lock file but for the project name (`diff`, control: Teams' test lock differs). No package
  added.
- **The hosted run on both legs:** `hosted3.py d03dad15... --total 2794 --rules 814 --skipped-linux 4
  --skipped-windows 21 --unit 117 --floor 117 --hardened-scan --guard-linux 28 --guard-windows 29` by me: `HOSTED
  d03dad15...: PASS` (linux succeeded 2790, windows 2773, GUARD 28 / 29, RULES 814, secret-scan both planted controls
  and `no leaks found`); control `--total 2795` printed `FAIL 4` rc 1 (`evidence-hosted-head.txt`).
- **`words.py`, check 11 and `gitleaks` over the added lines and the message:** `words.py --control` `CONTROL FIRED:
  13 of 13`; `words.py` over `checks/added.txt` (1150 lines) and the stored commit message (281 bytes, equal to the
  kit's `commit-message.txt`): `WORDS: clean (2 files)`; check 11 PASS (its control FIRED); `/usr/bin/grep -c -E
  'B2[0-9]{3}|X1[0-9]{2}'` 0 and 0 (control: 4 in `checks_mf.py`). gitleaks 8.30.1: planted control (an AWS-shaped
  pair built in-process, never printed, outside any clone) rc 1 `leaks found: 2`, moved to `g2220/_quarantine/gl-ctl/`;
  the ten head blobs, `added.txt` and the message under neutral names `1.txt` to `12.txt`: rc 0 `no leaks found`.
- **The kit's nine mutants, re-run by me:** my rows file written from the kit's table (THE CONTROLS) against the head's
  text, sha256 931566c2..., equal row for row to the seat's `mutants_mf.json` (sha256 6f5e5af5..., as its STATUS
  prints); `--list` `LIST: 9 mutants, 1 suites, 15 cells`; run: `MUTANTS: 9 of 9 MATCH, 9 of 9 undone equal`, the red
  sets equal to the seat's lines (mHostTaken and mLoopTaken also turn M15 red, inside the suite).
- **My own local runs of the head (counting runner):** locked restore `CI=true` rc 0; build `0 Warning(s)`, `0
  Error(s)`; the Mailflow executable `Total: 56, Errors: 0, Failed: 0`; whole solution `total: 2794`, `failed: 0`,
  `succeeded: 2790`, `skipped: 4` (80 s); `repo_rules.py` (no `--source-documents`, `1_Project_Definition` absent in the
  clone) `RULES: clean (814 files)` rc 0; `build/tests` `Ran 117 tests` `OK`. `checks_mf.py` over the head's tree staged
  on BASE: `CHECKS: 11 of 11 PASS`, every control FIRED. The probe build: 57 cases (56 + the probe), 0 failed.
- **CodeQL:** NOT RUN locally (kit FACTS 6); the pull request's own run is the authority (landing.txt step 3).

## Adversarial beyond the kit (three shapes outside each property; covered or a named limit)
P1: null tokens / null cursor / `abc\n` (probe D, refused, 0 requests); a cancelled token (F8, the layer's). P2: an id
with `+` and `=` sent as written in both calls (probe C: `me/messages/a+b=?...`, `me/mailFolders/a+b=/messages?...`),
the order written `%20desc` on the wire (probe C raw `AbsoluteUri`), options differing from the client's (probe G,
refused). P3: F2's 49 shapes, base with `:443` and upper-case host, F3 queries. P4: F6's 27 shapes. P5: the layer's
404 text with the subject in the body, the `ArgumentException` text, M15. P6: 404/403 (M14), the layer's 404 text
(probe F). P7: no write verb anywhere (check 8; READ). P8: whole solution green, `SkeletonTests` green under every
mutant (Total 56 each, every red a `MailTests` cell). Named limits stand as the kit wrote them: R7 (F4), R14, R16, R17,
R18.

## NOT RUN by the gate
CodeQL; Windows `Uri` parsing outside the hosted leg; any device, tenant, Microsoft host, HP, Jira, Azure; the
`--source-documents` form of `repo_rules.py`; the OneDrive `IsItemId` line-feed shape (F9, RELAYED); `squash_scan.py`
(needs the real PR number, landing.txt step 5).
