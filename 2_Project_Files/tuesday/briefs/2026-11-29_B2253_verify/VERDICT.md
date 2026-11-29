GATE B2253: GO WITH FINDINGS @ 4ecaf23 on main e0419ca

Gate G1, OXPd_2 Mailflow slice 2 (compose: draft, send, delete; and gate B2220's owed rows), kit B2239, seat X122
(S4: Q1 "a", Q2 "a", Q11 "a" IN WORDS; Q3 to Q10 as stamped). Round 1 of 2 of Mailflow slice 2. One Opus reader
(claude-opus-5-5), in-session, read-only, for Tuesday s342.

Head `4ecaf232b9be0a6ff52b050a0b0889c61b2e2f10` on `b2239/x122-mailflow-slice2`. It is ONE commit with one parent,
`e0419ca0` (PR 81). It changes 8 files, 5 `A` and 3 `M`, all under `src/Datasec.Suite.Mailflow/` and
`tests/Datasec.Suite.Mailflow.Tests/` (`git diff --name-status`), with 1033 insertions and 24 deletions (`git diff
--stat`). Its message is byte-equal to the kit's `commit-message.txt` (333 bytes, sha256 `e292c962...`, compared
in-process). All eight head blobs are byte-equal to THE TOOLS' `proto/` files (sha256 compared per file), so the seat
made no fix, as its STATUS says. **Main did not move while the gate worked:** `e0419ca0` at 20:34:59 and again at
20:56:39 (`gh api -X GET commits/main`). The squash tree on `e0419ca0` is `git merge-tree --write-tree` =
`2b74e39b9553ac4ecc611eeb1831c1347330a00b`, the head's own tree, 854 files (`ls-tree -r | wc -l`). Open pull requests
0, open code-scanning alerts 0, and the branch ref is one row, `4ecaf232`. The newest pull request is 81.

Measured 20:34 to 21:00 AEDT in scratch `fleet/state/s342/g2253/`. I made two clones: `clone`, by `clone.py draft`
(push URL `invalid://no-push`, no identity), which ran the head chain and the mutants; and `clone2`, a local clone of
`clone` with its push URL also `invalid://`, which ran the probes. The kit's 17 tool files hash equal to THE TOOLS
(`heavy.py` = runner v3 `df9add82...`, equal to `fleet/state/s339/d2232/runner-v3/heavy.py`). Every heavy job went
through the runner, one at a time: 47 released lock folders sit in `g2253/_quarantine/locks/`, each `owner.txt`
naming `B2253_gate`, and `logs/gate.log` holds 0 `STALE`, `SUSPECT` or `ORPHAN` lines. I touched no other holder's
lock and killed nothing. The probe file (never committed) was moved to `g2253/_quarantine/probe/`; afterwards
`clone2`'s status is 0 rows and `clone`'s is 0 rows. I wrote nothing to the project checkout, the seat's lane, any
other lane, GitHub or Jira. Nothing went to any printer, device, tenant, mailbox, Azure, Microsoft host or HP, and I
sent no mail.

## Totals (the head = the squash tree on e0419ca0)

- Locally (runner v3): the locked restore `--force` (CI=true) rc 0, with 56 of 56 lock files equal after it
  (in-process). The build printed `0 Warning(s)`, `0 Error(s)`. The Mailflow executable printed **`Total: 118, Errors:
  0, Failed: 0`** (56 + 62). The whole solution printed **`total: 3248`, `failed: 0`, `succeeded: 3244`, `skipped:
  4`** (3186 + 62), with `Datasec.Suite.Server.Tests ... passed (1m 24s 861ms)` and **no hang** (h-whole 103 s). Both
  publish lines (ci.yml:48 and :78) ran rc 0, then the release guard printed `GUARD: clean (30 files)` / `(31 files)`.
  Then `Ran 117 tests` `OK`, and `repo_rules.py` (no `--source-documents`) printed `RULES-NOTE: R5 hash half NOT RUN`
  and **`RULES: clean (854 files)`** (849 + 5).
- Main's push run, read by me with hosted3.py: `HOSTED e0419ca0...: PASS` at 3186 / 849 / 30 / 31.
- The head's hosted push run (run 46247017969), re-read with hosted3.py: **`HOSTED 4ecaf232...: PASS`** at `--total
  3248 --rules 854 --guard-linux 30 --guard-windows 31`. All four jobs passed on attempt 1. Linux printed `succeeded:
  3244`, `skipped: 4`; windows printed `succeeded: 3227`, `skipped: 21`; each leg printed `total: 3248` twice. The
  control run at `--total 3249` printed `FAIL 4`. Lines holding `failed Datasec.` (case-blind) were 0 on each leg; the
  control count of `Datasec.` lines was 224 / 258. `Datasec.Suite.Mailflow.Tests.dll` printed `passed` on both legs,
  and `NU1004` appeared 0 times.
- `checks_m3.py` against `e0419ca0` printed **`CHECKS: 12 of 12 PASS`**, with every control FIRED.
- **The eighteen mutants, re-run by the gate** (`mutants_c3.py` over the rows file `5fd2ee2a...`, whose `--list`
  printed `LIST: 18 mutants, 1 suites, 33 cells`): **`MUTANTS: 18 of 18 MATCH, 18 of 18 undone equal`**. Every per-mutant
  line equals the seat's STATUS line for line (`diff` of the 18 lines: rc 0, nothing printed). Every mutant run printed
  `Total 118`, and no red fell outside the listed cells. `evidence-mutants.txt` has every line.

## Grades: Blocker 0, Major 0, Minor 3, Info 8. Nothing blocks landing.

**F1 MINOR (P1: a list that reads differently the second time puts addresses the module refuses into the request).**
`MailDraft`'s constructor reads each caller list three times. It takes the `Count` sum at `MailDraft.cs:45`, enumerates
the lists to check each address and duplicate at `:51`, and only after that copies them (`To = [.. to]` and the Cc and
Bcc copies at `:74` to `:76`). So the copies are never checked. I MEASURED this with probe PF, a custom
`IReadOnlyList<string>` whose first enumeration yields one good address and whose later ones yield another value. A
`MailDraft` was made each time, and `CreateDraftAsync` sent ONE request carrying the unchecked value in three cases:
(to-lf) an address ending in a line feed, (to-name) `Name <address>`, and (count) 60 addresses against the bound of 50.
`IsMailAddress` returned false on the stored To address for the first two. The same applies to a `List<string>` that
another thread changes while the constructor runs. This breaks the kit's P1 ("no request is sent for ... a draft the
module refuses") and the summary's "A draft that breaks a rule is never made". **Why Minor, not Major:** the lists
come from the in-process caller (the panel lane, not built yet). No outside input can supply a list type, and the
layer still pins the origin, the token and the path, so the request cannot leave Graph's base address. **Fix (small):**
copy each list first (`string[] t = [.. to]` and so on), then check and count the copies, and keep those copies. Add
a C04 row using a list that changes after it is read once. **Owed to the next Mailflow slice, before any panel caller
exists.**

**F2 MINOR (P2: a lone surrogate in the subject or body is changed in transit, not refused).** `IsText`
(`MailDraft.cs:114` to `:126`) refuses only characters below U+0020 and U+007F, so a subject holding `\uD800` or a body
holding `\uDC00` is taken. I MEASURED the result with probe PG: `Utf8JsonWriter` did not throw, the request left, and
its JSON holds `�` in place of the surrogate. So the draft Graph would store differs from the `MailDraft` the
caller made (P2: "the subject and body as written"). The kit left this UNMEASURED (OUTSIDE THE FRAME P1 (iii)); it is
now measured. **Fix:** refuse a surrogate that is not part of a pair in `IsText` (`ArgumentException`, like a control
character), and add C04 rows for a high and a low surrogate. Owed to the next Mailflow slice. U+2028, U+0085 and
U+202E are taken and sent escaped (` `, `\u0085`, `‮`), which is the kit's named shape P1 (ii): Info only.

**F3 MINOR (a question for the deviation line, not a build defect): a 5xx send counts as a refusal and deletes its
draft, but HTTP does not say whether the send went.** `IsRefusal` (`MailComposer.cs:124` to `:125`) is
`HttpStatus or Unauthorized`, exactly as the kit's frozen line and C10's `500` row require. I MEASURED the outcomes
with probe PD. A send answered 500, 502 or 504 (and 408, 409, 412 or 307) ends `SendRefusedDraftDeleted`, with ONE
`DELETE` sent. A 504 says a gateway did not hear back from the server it called in time, and a 500 or 502 likewise
leaves open whether the server acted (RFC 9110 section 15.6). So for these statuses "the mail may have gone, draft
deleted" can happen, which is the outcome Q11 'a' exists to avoid for `NotResent`. The code does exactly what the kit
specifies, and the kit chose it on purpose (D9: "a final status that is not a success and is not retried"), so this is
not graded as a defect of the seat. Tuesday should record it next to Q11 in the OQ-6 line: E3.4 as built deletes the
draft after a 5xx, which may follow a send that went. The alternative, for a later slice, is to treat 500, 502 and 504
as outcome unknown (one changed line, three C10 rows moved to C11).

**I1 INFO (Q11 'a' as built: exactly that, nothing wider).** MEASURED with probes PB, PC, PD, PL and the cells:
- The draft is deleted only after `HttpStatus` or `Unauthorized`. I checked a final non-2xx status (C10 and PD), no
  token (PL send-source-throws: `Unauthorized`, attempts 0, nothing sent, then a DELETE), and a 401 standing with no
  new token (C10 401).
- The draft is kept after `NotResent` (C17; PB with `Retry-After`; PC 401-then-429), `Transport` and
  `ResponseTooLarge` (C11), and a caller's cancellation (C12).
- A cancellation during the DELETE leaves as `TaskCanceledException` after 3 requests (PL), with the draft's state
  unknown; the kit named this, P4 (iii).
- `Throttled` appears on 0 lines of the module (check 9).
- 200 and 204 on the send are successes (PD), and there is no third outcome.
Everything that is neither a refusal nor a success keeps the draft. The only thing wider than Q11's frame is F3.

**I2 INFO (the received-time rule: its two forms, plus one edge).** MEASURED with probe PH, calling `IsReceivedTime`
directly.
- Taken: `...05Z`, `...05.1Z`, `...05.1234567Z`, `...05.0000000Z`, `0001-01-01T00:00:00Z` and
  `9999-12-31T23:59:59.9999999Z`.
- Refused: lower-case `t`/`z`, a leading or trailing space, single-digit fields, `02-30`, `24:00:00`, a leap second
  `23:59:60Z`, 8 fraction digits, a comma fraction, `+00:00`, fullwidth digits and Arabic-Indic digits.
- **One edge:** `2026-01-02T03:04:05.Z` (a dot with no digit) is TAKEN as whole seconds (`.FFFFFFF` lets the digits
  be absent). The README says "or the same with a fraction of the second", so this is a third, harmless spelling. It
  names the same instant and invents nothing. This settles the kit's P5 (i) and (ii), which were UNMEASURED.

**I3 INFO (P3: one ask per reference).** PL two-threads ran 200 rounds in which a send and a delete raced on one
reference: `DraftSpent` 200 times and exactly 200 send-or-delete requests. PL other-composer: a reference made by one
composer was sent by another composer's client (1 request), which is the kit's named limit P3 (ii). Inside
`SendAsync`, a refused send's reference is used once more, by design, for the delete (`MailComposer.cs:99`, through
`DeleteAsync` with `created.Id`). That reference never reaches the caller, but the README's "each reference asks for
ONE send or ONE delete at most" reads more strictly than this path (a wording note). The create answer with duplicate
ids (PJ): the last `id` is checked and used. `"a/b"` then a good id gives a reference; a good id then `"a/b"` gives
`MalformedDraft`. Escaped `/`, `\n`, a lone surrogate, an empty or null id, trailing text and an empty body each
give `MalformedDraft`. An escaped letter (`S...`) gives a reference to the decoded id. This MEASURES the comment
at `MailComposer.cs:183` (lone surrogate, `InvalidOperationException` caught).

**I4 INFO (P6: texts).** PK: the `ToString()` of a refused `SendAsync` failure, inner exception and stack included,
holds none of the three addresses, the subject, the body, the draft id, `mail.example.test` or `me/messages`. It holds
the host `graph.example.test`, which comes from the layer's message, as named in kit P6 (i). C15 covers the eight
module texts.

**I5 INFO (R25, R26, now MEASURED).** PL create-429 and create-503: `GraphCallException (NotResent, 429|503,
attempts 1)` leaves `SendAsync` unwrapped after 1 request (a draft may exist unnamed, as the README says). PL
delete-503-then-404: send 400, then the DELETE answered 503 is sent again by the layer and answered 404, ending
`SendRefusedDraftKept` after 4 requests (the README's named 404 line).

**I6 INFO (Server.Tests, owed item 137).** My whole run printed `Datasec.Suite.Server.Tests ... passed (1m 24s 861ms)`
and did not hang (the job took 103 s). This lane's files cannot reach Server.Tests: the only project that references
`Datasec.Suite.Mailflow.csproj` is `tests/Datasec.Suite.Mailflow.Tests` (`git grep -n -i mailflow -- '*.csproj'`: the
one `ProjectReference` line, plus the module's own `InternalsVisibleTo` to that test project). The seat's one 1800 s
bound is the owed item's shape, not this lane's.

**I7 INFO (the seat's disclosed process slips).** The seat disclosed four slips: a second `pin_copy.py` run (the bytes
equal the green tree), an empty folder it quarantined, one read-only `grep` that began with `cd /`, and one heavy job
piped into `tail`. None touches the commit. Its runner lines show no `STALE` line.

**I8 INFO (static checks).** Check 8 found no `GraphResend`, no `HttpRequestMessage`, no header and no PATCH/PUT; the
methods are 2 POST and 1 DELETE (MailComposer) plus 2 GET (MailReader), and `"/send"` appears once. The only host in
the added lines is `https://graph.example.test` (1). Every Microsoft statement in a comment, doc line or README line
carries UNMEASURED or "Not measured against Microsoft Graph". The fake says its answers are "an ASSUMPTION of the test
that scripts it" (`ComposeFakes.cs:13`). **No fake answer asserts a Microsoft behaviour as fact.**

## The two probes the kit welcomes

- **(a) 401-then-202 send with a token source that hands a new token (PA):** `SendAsync` succeeds with no exception
  after 3 requests: `POST me/messages`, `POST me/messages/{id}/send` (401), `POST me/messages/{id}/send` (202).
  **Send POSTs 2** (3 POSTs in all, the create included), DELETE 0, new-token calls 1, and the second send carries the
  new Bearer (compared in-process, never printed). The kit's D10 limit PREDICTED 2: met.
- **(b) 429 with `Retry-After` on the send (PB):** **1 send POST, draft KEPT (no DELETE)**, `SendOutcomeUnknown`, inner
  `(NotResent, 429, attempts 1)`, with `ThrottleWait` set to the server's wait. I ran five shapes: `Retry-After: 5` gave
  wait 5 s; an HTTP date 20 s ahead gave 19.05 s; `503` with 7 gave 7 s; 0 gave 0 s; and 999 gave 999 s (no cap is
  applied to a wait the layer does not take). Each shape finished in under 2 s, so no wait was taken.

## The kit's gate list (FOR TUESDAY "THE GATE"), each answered

- **`<BASE>..<head>` read whole:** 8 files (`MailComposer.cs` 198 lines, `MailDraft.cs` 154, `MailComposeException.cs`
  41, `MailReader.cs` 395, `README.md` 118, `ComposeFakes.cs` 101, `ComposeTests.cs` 417, `MailTests.cs` 415). The pin
  run ran on the head, with no fix made (all 8 blobs equal to proto). The mutants were re-run: 18 of 18 MATCH (above).
- **Can a request be sent for a draft or an argument the module refuses?** For arguments, no: C16 covers the null
  checks, and probe PG shows the address rule is checked before `WriteDraft`. For drafts, **yes through a list that
  changes (F1)**. The C04 rows hold for ordinary arrays.
- **Can a message be sent or deleted except through a reference this module made, or twice through one?** No. The
  `MailDraftRef` constructor and `Id` are internal (`MailDraft.cs:138`, `:147`), and `InternalsVisibleTo` goes only
  to the test project. `TrySpend` is `Interlocked.Exchange` (PL two-threads: 200 of 200). The refused path's delete is
  by design (I3).
- **Can `SendAsync` delete after an unknown outcome, or keep after a refusal?** It never deletes after `NotResent`,
  `Transport`, `ResponseTooLarge`, `Timeout` or a cancellation (C11, C12, C17, PB, PC). It keeps the draft after a
  refusal only when the delete fails (C13; PL delete-503-then-404). Some refusals may follow a send that went: F3.
- **Does the create's body carry anything but the five members?** No (C01 `body.Count == 5`; `WriteDraft`
  `MailComposer.cs:128` to `:146`). Its values can differ from the draft through F2's surrogate.
- **Does any text carry a subject, body, address, name or id?** No (C15, `mDraftInText`, PK); the inner exception
  holds the host only (I4).
- **Does the received-time rule read anything but its two forms?** Only `.Z`, as whole seconds (I2).
- **Is any request not one of the five calls, or does any carry a re-send rule?** No (check 8; I8).
- **Does a fake answer assert a Microsoft behaviour as fact?** No (I8).
- **Lock files unchanged (check 3):** PASS. Also `git diff --quiet e0419ca0 4ecaf232 -- '*.csproj'
  '*packages.lock.json' Directory.Packages.props Directory.Build.props global.json NuGet.config Datasec.Suite.slnx
  .github build` returned rc 0.
- **The hosted run on both legs:** PASS (Totals).
- **`words.py`** over the 1033 added lines and the message printed `WORDS: clean (2 files)` (`--control`: `CONTROL
  FIRED: 13 of 13`). **Check 11** found 0 B2nnn / X1nn shapes, with its control FIRED.
- **gitleaks 8.30.1:** the control ran first (a program-built value, never printed), giving rc 1 and `leaks found: 1`;
  it was moved to `g2253/_quarantine/gl-control`. The 8 head blobs, the message and the added lines, under the neutral
  names `1.txt` to `10.txt`, gave rc 0 `no leaks found`. `gitleaks dir` over the clone with `--ignore-gitleaks-allow`
  gave rc 0.
- **CodeQL:** I could not run it here. The pull request's own run is the check (landing.txt step 3).

## Gate B2220's owed items this lane closes (`grep -n` at the head)

1. **F1, three rows: MET.** `MailTests.cs:100` `[InlineData("abc\n")]` (M05); `:136` `[InlineData("badfolder")]` with
   `:151` the `in%2Fbox` link (M07); `:219` `[InlineData("ccnoaddress")]` with `:247` its case (M10). Each goes red
   under the gate's own row (`mLfTaken` M05, `mLinkIdTaken` M07, `mCcIgnored` M10: MATCH).
2. **F3, the README line: MET.** `README.md:64` "**The query of a next link is not checked:** any query ...".
3. **F6, the strict received time: MET.** `MailReader.cs:42` `ReceivedForms` (two forms), `:231` `||
   !IsReceivedTime(received.GetString(), ...)`, and `:334` to `:335` `TryParseExact`; `DateTimeOffset.TryParse(` is on
   0 lines (check 4). `MailTests.cs:220` to `:223` hold the four refused rows and `:399` M16; `mDateLenient` goes red on
   M10. The other lenient forms are named at `README.md:105` to `:107` ("Read leniently, by name: ...").

## Adversarial beyond the kit (three shapes outside each property; probe source `evidence-probe-source.cs.txt`, output `evidence-probes.txt`)

- **P1 (nothing sent for a refused draft):** a list that changes after its check, in three shapes: line feed, name
  form, 60 addresses (**F1**).
- **P2 (the one create form, as written):** a lone high surrogate in the subject and a lone low surrogate in the body
  (**F2**); U+2028, U+0085 and U+202E in the subject, sent escaped (named P1 (ii)).
- **P3 (one ask per reference):** 200 send/delete races; a reference used on another composer; a duplicate-id create
  answer either way round. Covered or named (I3).
- **P4 (delete only after a refusal):** 500, 502, 504, 408, 409, 412 and 307 deleted (**F3**); 200 and 204 succeed;
  401-then-429 kept; `Retry-After` in five shapes kept (I1, probe b).
- **P5 (the read rules):** `.Z` taken (I2); lower case, spaces, a leap second, 8 digits, a comma, non-ASCII digits,
  `24:00` and `02-30` refused (I2).
- **P6 (no user text):** `ToString` of a refused failure with its inner exception and stack (I4); escaped-letter ids
  decoded and kept internal; texts after a cancellation (PL, no text built).
- **P7 (layer failures unwrapped except the send):** create 429 and 503 unwrapped (I5); a token source that throws on
  the send (Unauthorized, attempts 0, refused, delete sent: PL); a cancellation during the delete (I1).
- **P8 (no write but the three):** check 8; `UploadAsync`/`GetPagesAsync` appear on 0 lines of the module (the seat's
  count); no header passed (READ: `MailComposer.cs:48`, `:61`, `:197`).
- **P9 (landed cells green):** M01 to M15 and the skeleton passed in every run here: 118 / 0 on the head, every mutant
  run's executable with no red outside its cells, 180 / 0 with the probe file, the whole 3248 / 0, and both hosted
  legs.

## Not run

CodeQL locally (this Mac runs no x86_64 program; the PR's run is the check). `repo_rules.py --source-documents` was not
run (it is forbidden). No device, tenant, mailbox or Microsoft host is in scope. The probe file's first run had one
probe of my own wrong (its fake answered the second create with an empty 202); I fixed that probe, moved the first
output to `_quarantine/probe-out-run1.txt`, and the second run printed `Total: 180, Failed: 0`. That probe's result is
the second run's.

Files: `landing.txt` (MAIN MOVES from `e0419ca0`, naming X123 `b2240`, X124 `b2245` and records seat R352),
`pr-title.txt`, `pr-body.md`, `squash-subject.txt` (`#PRNUM`), `squash-body.txt`, `FOR-RECORDS.md`,
`evidence-runs.txt`, `evidence-mutants.txt`, `evidence-probes.txt`, `evidence-probe-source.cs.txt`.
