GATE B2230: GO WITH FINDINGS @ dc57166 on main 171e1be

Gate G1, ROUND 2 OF 2 of lane L1x (the OXPd 1.x context calls), one Opus reader (claude-opus-5-5), in-session,
read-only, for Tuesday s339. Kit B2211 (seat X105; S4: Q1 "a" the fixed guest value IN WORDS, Q2 "a" the cancellation
exception with the undo IN WORDS, Q3-Q11 the defaults; S8 the counting runner 89223aca; every choice the
coordinator's). Head `dc571667e56966fd32e2e622461222087fb3319a` on `b2211/x105-oxpd1-context-r2`, ONE commit, one
parent `d483f570ae8b0c9dd7cdad4496c054d41e835e1d` (PR 72), tree `ef942e7e15fc0ac92dfb082a165800720e81bb47`, 818 files;
`diff --name-status d483f570 dc571667`: exactly four rows, each `M` (Oxpd1Client.cs +19/-1, Oxpd1Context.cs +100/-23,
Oxpd1Soap.cs +20/-11, ContextTests.cs +193/-11), re-measured by `gh api -X GET` at 12:10 (compare ahead 1, behind 0;
`matching-refs/heads/b2211` one row = the head; open PRs 0). `e078e6f6..d483f570` changed nothing under the module,
its tests, `contracts/oxpd1` or Logging (diff empty), so the seat's D-4 rebase moved no line of the four files.
**Main MOVED during the gate** (read 14:31:03): `171e1be42c7a13e6c3fabbe99f9b057d2fb08760` (tree `3b4d754a`, 825 files;
two landings: AdminApi and SharePoint/OneDrive, 16 files, 7 added, all under `src|tests/Datasec.Suite.{AdminApi,
OneDrive,SharePoint}`): NO overlap with the four owned paths (each of the four blobs at 171e1be equals d483f570's,
MEASURED); main's push run `HOSTED 171e1be4...: PASS` at --total 2916 --rules 825, guards 28/29. The squash on 171e1be4
is measured in landing.txt.
Measured 2026-11-29 12:10 to about 14:50 AEDT in scratch `fleet/state/s339/g2230/` (`clone`: clone.py `draft`, push URL
`invalid://no-push`, no identity, detached at the head; `wt-probe`: a worktree of that clone at the head plus one probe
file; `sq`: 171e1be4's tarball indexed (control: write-tree = main's 3b4d754a) plus the head's four blobs). Every heavy
job through my copy of the counting runner (heavy.py `89223aca...` by shasum = S8; all 13 tool hashes equal THE TOOLS)
under the shared slots; released slots in `g2230/_quarantine/locks/`; no other holder's `owner.txt` touched; no rc 124,
so no orphan to end. Nothing to any printer, device, tenant, Azure, Microsoft host or HP (every socket 127.0.0.1 inside a
test process); no Jira; no mail; no write to the project checkout, the seat's lane, GitHub, or gates B2223/B2224's
folders.

## Grades (round 2 of 2): Blocker 0, Major 0, Minor 0, Info 7. Every round-1 finding named for this round is DISCHARGED.

**F1 INFO (the fault-code fix, beyond the kit's cells): a part of an id that straddles the client's 256-character cut
stays in `FaultCode` and the result's `ToString`.** FOUND (read): the client scrubs and CUTS the code at 256
(`Oxpd1Client.cs` JudgeGuest, `shownCode[..256]`) before `Finish` calls `WithoutIds` (`Oxpd1Context.cs:329`), so a whole
id that the cut splits is no longer found. TESTED (probe GD1, `evidence-probes.txt`): `s:Sender` + 231 filler + the
32-character accessory id -> code length 256, whole id False, 16 characters of the accessory id True, placeholders 0.
Also kept (each MEASURED, each within the seat's R13 "another form" limit or outside P6's list): the agent id N form
(True), an id split by a space (16 characters True), the server context id of a start (True), the callback host (True),
another call's id (True). Replaced: D form in braces (`B` form holds `D`), two occurrences of a release's id in mixed case
(2 placeholders), the fixed guest value (`[removed:password]`, the client's mask). A device must write a code of more
than 224 characters around the id: narrow, and the code is the device's own text. Fix shape (one line, a later item):
replace the ids before the cut. Named in FOR-RECORDS (open 1).

**F2 INFO (Tuesday's 2 / F2, the guest constant): the value `oxpd-guest` is a COORDINATOR DECISION, sourced only in
part.** READ: HP's committed descriptions of all six say "This method requires the caller to supply either guest or
device administrator credentials in the HTTP request header. Missing credentials will be challenged with a 401 response.
Invalid credentials will result in a 403 response." (`accessories.wsdl`, `authentication.wsdl`, 13 + 5 rows by grep);
`securitydomain.xsd:101`: "The &quot;guest&quot; user (any unauthenticated user) will be represented by a null
AuthenticatedUserInfo." The words "password={anything}" are in NO committed contract file (`git grep -i -F` over the head:
5 rows, all under `src/`: `Oxpd1Client.cs:35`, `Oxpd1Context.cs:259`, `Oxpd1Echo.cs:174`, the module `README.md:111`, the
lab `README.md:208`; `contracts/oxpd1` guest-and-password within 60 characters: 0 rows, rc 1). Their source is HP's
TEST-service specification (NAS library, RELAYED by Tuesday's design `B2001_...DESIGN.md:24`: "The 403 row: "This method
requires either guest (username=guest, password={anything}) or admin" credentials"), a row about the Test service's
echo methods, not about Authentication or Accessories; the gate's fences forbid the NAS library, so it is RELAYED, not
re-read. The committed text's "Invalid credentials will result in a 403" (and, for admin-only operations, "valid guest
credentials", `accessories.wsdl:189` and 8 more rows) leaves open that a device checks guest's password. So: the guest
USER is sourced (committed), the "any password" premise is RELAYED from an uncommitted HP document about another
service, and the literal `oxpd-guest` is a choice. The code comment says exactly this (`Oxpd1Client.cs:33`-`:37`: "HP's
test service specification gives the guest credential as ... (HP's OXPd 1.x SDK documents, not committed here); whether a
printer accepts this value for the context calls is UNMEASURED") and asserts no device behaviour. Cost already named
(Q1): a 403 at L1d.

**F3 INFO (Tuesday's 3d, the seat's D-2): the doc-comment edits change no meaning; three small wording points.** Read
each of the seat's edits against the prototype (`diff` of the four files; Oxpd1Client.cs byte-equal to the prototype):
(a) `FaultCode` summary: adds D4's rule in words; true, but "at most 256 characters" is the client's cut BEFORE the
replace (F1). (b) `Undo` summary: adds the masked-reserve end and the cancellation exception "which carries the same
undo"; for a reserve the exception carries none while an answered reserve carries a release, so "the same" holds per
call kind only (the exception's own summary is exact). (c) the caller's summary names the quote's source (more exact
than the prototype); one doc line is 199 characters (`Oxpd1Context.cs:260`, the longest added doc line; rules job clean), style only. (d) `Finish`: the applied rule
in words, matching the switch; "It throws for no answer" (kept from the prototype) is unclear: `Finish` throws for none
of 8 probe shapes (GD2). (e) `Oxpd1Soap.cs` `ReaderSettings`: "a measured run of 2026-11-28, with these settings" cites
gate B2207's instrument, which ran the AGENT HOST's settings (they add `MaxCharactersInDocument`); this gate re-ran the
claim on THESE settings (GC1: default 10,000,000 -> `XmlException` naming MaxCharactersFromEntities; 0 -> expanded to
20,000,000 characters), so the sentence is now true as written. The class summary for the test class (D-2) is
accurate. None is worth a commit on its own.

**F4 INFO (Q6 kept): the module README's "The password. It is read at each call from the setting
`AdminPasswordSetting` names" (`README.md:125`) no longer holds for the context calls.** OX-A's file; the kit's Q6
default (unchanged README) is the coordinator's. For the records pass.

**F5 INFO (R19 confirmed, outside this lane): `MaxCharactersFromEntities = 0` stays in the agent host's reader**
(`src/Datasec.Suite.Adapters.Oxpd1.Agents/Oxpd1AuthenticationAgent.cs:407` at the head and at main 171e1be4's base),
under `DtdProcessing.Prohibit` (line 405), so not exploitable (B2207 F2's measurement). B2207 F2 is DISCHARGED for
`Oxpd1Soap.cs` only.

**F6 INFO (Tuesday's 3b, the cancellation): conservative by design and measured.** TESTED (GB4, 60 runs canceling
0 to 4 ms after the start): 35 answered with the undo, 5 `Oxpd1ContextCanceledException` with the undo and 1 request
seen, 12 the same exception with the undo and 0 requests seen (R17: "may have taken effect" though nothing left), 8 a
plain `OperationCanceledException` with 0 sent; "a request seen and no undo": 0 of 60; no other exception type. A
spurious close/stop for a call that never reached the device is the documented cost (HP's `IllegalOperation`, round 1
R12). Owed to lane L1 (FOR-RECORDS).

**F7 INFO (the seat's D-4, mutants not re-run after the rebase): covered by this gate.** On the pushed head the gate ran
the pin (OXPd 1.x `Total: 185, Errors: 0, Failed: 0`) and all fifteen kit mutants plus seven of its own:
`MUTANTS: 22 of 22 MATCH, 22 of 22 undone equal` (each kit row's Failed count equals the seat's run row for row).

## The kit's gate list, each question

| Question | Answer | How |
|---|---|---|
| `<BASE>..<head>` read whole | yes: 4 files, each M, 332 added lines | Read tool / `git diff` over the four files; Oxpd1Context.cs whole |
| the pin run and each mutant's reds | pin 185/0; 15 of 15 kit rows MATCH on the rebased head, plus 7 gate rows MATCH; porcelain 0 after | `mutants_c3.py run` (`evidence-mutants.txt`, rows `evidence-gate-mutant-rows.json`, sha256 b3e4ffc9...; its first 15 rows = the seat's rows file c2c56066... byte-equal to the prototype) |
| can any context call carry a value of a setting, or read one | no | GA1: 12 of 12 executed (the six x setting admin / null): user guest, half = the fixed value True, admin value False, admin Basic in header False, setting reads 0; GB1 dry runs reads 0; check 7 (block of `SendContextGuestAsync` reads a setting False); grep below; `mAdminUser`, `mSettingPassword` red N03 N04 N07 N11 |
| can any path after a request left throw but the caller's own cancellation | no | read: `SendAsync` maps its own time-out, `HttpRequestException` and `IOException` to outcomes; `Finish` is synchronous; GB5 client disposed in flight -> `TimedOut` with its undo (no throw); GD2 `Finish` over 8 shapes: 0 exceptions; GB4: no other exception type. Before the send: an already-disposed client throws `ObjectDisposedException` with 0 requests (GB5) |
| can a reserve return an id not HP's nonce form as the client returns it | no | `ReturnedId` (`:335`); N13; GD2 (no element, 129 characters, the password placeholder inside letters, a fault holding a nonce: each no id); round 1 F5's 51 shapes stand (`Read` unchanged); `mMaskedIdTaken`, `gMaskedStaysAnswered` red N13 |
| can a cancellation after the send lose the undo, or one before it send anything | no and no | GB2 (each of the six): derived type, undo HidClose / HidStopReading for open / start (Execute False, same id), none for the other four, token the caller's, inner null; GB1: each of the six with a canceled token -> plain `OperationCanceledException`, 0 sent; GB4 0 of 60 lost; `mCancelThrows`, `mPreCancelSends`, `gCancelUndoDropped` red N14 |
| can a fault code, a `ToString` or an exception's message carry the call's id | the exception's message and ToString: no (GB2, ids / agent id N and D / both passwords: 0); the call's / undo's ToString: no (N10, `mIdInToString`); the fault code: not in the D form or the context id as a whole, but a part beyond the 256 cut and other forms can (F1) | N15, GD1; `mFaultIdKept`, `gFaultCaseKept`, `gAgentIdFormN` red N15 |
| can the reader expand an entity, or has it no bound | no and no | GC1: `ReaderSettings()` Prohibit, MaxCharactersFromEntities 10000000 (= `new XmlReaderSettings()`); `Parse` refuses an internal subset, a 2e7-character billion laughs, a bare DOCTYPE, DOCTYPE SYSTEM, an undeclared entity; accepts the control and `&amp;`; GC2 through the caller: `MalformedAnswer`, no id, no undo; check 10; `mDtdParse`, `mEntityNoLimit`, `gReaderUnused` red N12 |
| does a comment assert a device behaviour as fact | no | every added doc line on the device's side says UNMEASURED or cites HP's file; the guest quote names its source as uncommitted (F2); cells say "the stub" and ASSUMPTION |
| the hosted run on both legs | `HOSTED dc571667...: PASS` at --total 2868 --rules 818, linux succeeded 2864 skipped 4 GUARD 28, windows 2847 / 21 / GUARD 29; control --total 2869 -> FAIL 4 rc 1; `failed Datasec.` 0 / 0 (control: `Adapters.Oxpd1.Tests` 5 / 5) | gate's hosted3.py (`evidence-hosted-head.txt`) |
| `words.py` and `gitleaks` over the added lines and the message | `CONTROL FIRED: 13 of 13`; `WORDS: clean (2 files)` (added.txt 332 lines, the message 4 lines; the message = commit-message.txt + git's newline); B-numbers 0 and 0 (control: the kit 28); gitleaks control rc 1 (moved to quarantine), the four blobs + message + added lines rc 0, `gitleaks git` over d483f570..dc571667 rc 0 | g2230/gl-*.out |
| checks_l1x2.py | `CHECKS: 10 of 10 PASS`, every control FIRED, BASE d483f570 | g2230/checks/ |
| CodeQL | NOT RUN locally (kit FACTS 6); the PR's own run is the check; main d483f570 and 171e1be4: csharp, python, actions results 0; open alerts 0 | gh api GET |

## Round-1 discharge

| Finding | Status | The line and the cell |
|---|---|---|
| B2210 F1 (masked reserve id threw after the send) | DISCHARGED | `ReturnedId`: `... && Oxpd1ContextCatalogue.IsNonce(result.Answer?.Value) ? result.Answer!.Value : null` (`Oxpd1Context.cs:336`); `Finish` -> `MalformedAnswer` (`:319`-`:321`); `UndoOf` handed only checked ids (`:341`-`:347`); N13 masked-tail / masked-whole; GD2. Root closed too: both mask values hold a non-nonce character (N11 property, `gGuestPasswordAlnum` red N11) |
| B2210 F2 (guest half = admin password value) | DISCHARGED (the six); the value is a decision (F2 above) | `internal const string GuestPassword = "oxpd-guest";` (`Oxpd1Client.cs:38`); `SendAsync(operation, url, soapAction, envelope, GuestPassword, GuestUser, ...)` (`:168`); `_client.SendContextGuestAsync(` the only send of the caller (`Oxpd1Context.cs:302`); N11 both rows, N07 reads 0; GA1 12 of 12 |
| B2210 F3 (Info, no path without Execute) | holds | `if (!call.Execute)` (`:293`) before `ThrowIfCancellationRequested` (`:298`); GB1 dry runs with a canceled token still dry, 0 sent; `mDryRunSends` red N02 |
| B2210 F4 (caller cancellation in flight, no undo) | DISCHARGED | `catch (OperationCanceledException) when (cancellationToken.IsCancellationRequested)` -> `throw new Oxpd1ContextCanceledException(UndoOf(call, null), cancellationToken);` (`:304`-`:306`); N14; GB2, GB4 |
| B2210 F6 (fault code carried the id) | DISCHARGED for the call's own context id and D-form agent id; open beyond the cut and in other forms (F1) | `string? faultCode = WithoutIds(result.FaultCode, call);` (`:329`); `shown.Replace(id, IdPlaceholder, StringComparison.OrdinalIgnoreCase)` (`:358`); N15; GD1 |
| B2207 F2 (`MaxCharactersFromEntities = 0`, `Oxpd1Soap.cs:104`) | DISCHARGED in this module; open in the agent host (F5) | `internal static XmlReaderSettings ReaderSettings()` with `DtdProcessing = DtdProcessing.Prohibit,` and no such line (`Oxpd1Soap.cs:101`-`:107`); `XmlReaderSettings settings = ReaderSettings();` in `Parse`; N12; GC1 |

## Tuesday's own points
- **(a) the guest constant, no setting read:** `git grep -n -F AdminPasswordSetting` over `src/Datasec.Suite.Adapters.Oxpd1`
  and `src/Datasec.Suite.Adapters.Oxpd1.Agents` at the head: 9 rows, all in the module: five `_readSetting(...)` reads in
  `Oxpd1Client.cs` (`:79` the discovery tree, `:88` the catalogue reads, `:112` write, `:132` admin read, `:151` the echo's `SendGuestAsync`),
  the options type and the README; NONE in `SendContextGuestAsync` (`:166`-`:168`) and NONE in the Agents project;
  the Agents project names no `Oxpd1ContextCaller`, `SendContextGuestAsync` or `SendGuestAsync(` (grep over `src`).
  `Oxpd1Context.cs` calls only `SendContextGuestAsync(` (check 7). GA1 measures it.
- **(b) the undo at each cancellation point:** before the send: nothing sent, plain `OperationCanceledException`, no
  undo (GB1, six of six). After the send, before the answer: ONE request, `Oxpd1ContextCanceledException` with `Undo` =
  close (open) / stop (start) / none (reserve: no id read; release, stop, close: none by HP's table), a dry run of the same
  accessory (GB2). After the answer, before the return: `Finish` runs with no await, so a cancellation then is not
  observed: the caller gets the result with its undo (GB3: answered, undo close, then the token canceled changes nothing).
  During the body read (headers in): `ReadBoundedAsync` reads with the linked token, so the same catch applies (read; the
  stub cannot pause a body: NOT TESTED). The client's own time-out with the caller's token live: `TimedOut`, Unknown, with
  its undo, no throw (GB3).
- **(c) the reader:** value 10,000,000 (the .NET default, MEASURED = `new XmlReaderSettings()`), no
  `MaxCharactersFromEntities` line, the summary names `DtdProcessing.Prohibit` as the guard; entity probe: GC1 / GC2 above
  (a 2e7-character expansion refused at Parse; the instrument with the DTD let through on purpose shows the bound bites
  at the default and not at 0).
- **(d) D-2:** F3 above: no meaning changed; three wording points.

## Adversarial beyond the kit (three shapes outside each property)

- P1 (dry run): a dry run with an already-canceled token (still a dry run, 0 sent: GB1); an undo called as returned (round
  1 PA2, unchanged code); a dry run on a disposed client (reads nothing: the call builds the envelope only; read). Covered.
- P2 (credential): the setting reading null (GA1: still sent, fixed value); the setting holding the admin value (GA1); a
  fault code holding the fixed value (masked to `[removed:password]`, GD1); the record file (holds neither password nor
  either Basic form, GD2). Covered.
- P3 (reserve id): a client result Answered with no element, 129 letters, the placeholder inside letters (GD2,
  `MalformedAnswer`, no id); a declared entity (GC2); a fault holding a nonce element (no id, GD2). Covered.
- P4 (undo / cancellation): the 60-run race (GB4); the client disposed in flight (GB5, `TimedOut` with undo); the
  client's own time-out (GB3). Covered; R17 conservative (F6).
- P6 (no id in texts): the exception's `ToString` with stack (GB2: no id); the code cut at 256 (F1: part kept, a NAMED
  limit now); the server context id / callback in a code (kept: outside P6's list, named). Partly a limit (F1).
- P7 (reader): billion laughs, DOCTYPE SYSTEM, bare DOCTYPE (GC1: each refused). Covered.

## NOT TESTED
Anything against a device; CodeQL locally; a cancellation during a body read (the stub cannot pause a body; read only);
the NAS test-service specification (fenced; RELAYED). The gate did not re-run the whole solution on the head itself (the
seat's runs and the head's hosted legs, both read; the whole solution WAS run on the squash tree on main 171e1be4, see
landing.txt).

## Landing texts (this folder)
landing.txt (the squash on 171e1be4 MEASURED: totals, rules and guards; 8 distinct check names; nothing deploys),
pr-title.txt, pr-body.md, squash-subject.txt (`#PRNUM`), squash-body.txt, FOR-RECORDS.md (with the L6 hand-off);
evidence-*.txt/json. words.py over the subject (with #73), squash-body.txt and pr-title.txt: `WORDS: clean (3 files)`;
pr-body.md names the coordinator once (the B2210 form) and holds the 4-byte attribution emoji of the PR-body footer;
gitleaks over the subject, the squash body, the PR body and the title rc 0. At the end: no process of this gate
running, every slot released, scratch clone porcelain 0 rows (the probe file lives only in `g2230/wt-probe`).
