# VERDICT B2926 lane A (adversarial crypto): seat X403, kit B2919A, head 57e677c7

Reader: lane A, Opus, read-only, Wed 2026-12-09 ~18:05 AEDT. Head `57e677c7c26f1f3c1bbb5f1ef2577ed69f74065b` on `b2919a/x403-oxpd1-security-core`, judged against main `898bfb32` (main by GET at 18:0x: still `898bfb32`; open PR 277 = X399's, not this lane's).
Read whole: the commission, the kit with its Stamp, the stamp prep B2923, the STATUS, the diff (all 10 files, via `git -C <clone> show 57e677c7:<path>`; no fetch, checkout or worktree). HP (scratch only, `unzip -p` + `tr -d '\r'` into my scratchpad): `HMAC.cs`, `SoapMessageInspector.cs`, `CoreWCFDispatchMessageInspector.cs`, and `security.xsd` out of the jar.
Marks: MEASURED (instrument named), DERIVED (reasoned, nothing run in .NET), RELAYED.
Paths: `AG` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/`, `AGT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security/`.

## FOUND

### A1 MAJOR: a signature carries over to a Body with attacker-chosen elements added (the namespace regex runs over text content)
- Where: `AG/Oxpd1SoapBodyNormaliser.cs:20` (`\s+xmlns(?::\w+)?="[^"]*"`), applied at `:84` to the Body's `InnerXml` (`:66`). HP's copy is the same (`SoapMessageInspector.cs:19,70`).
- The attack: in `InnerXml`, a `"` inside text content is written raw (only `<`, `>`, `&` are escaped outside attributes). So any text node an attacker adds that begins ` xmlns="` lets the regex delete everything up to the next `"`, markup included. Starting from the observed KA1-shaped body `<ActionTriggered><agentId>a</agentId></ActionTriggered>`, the attacker sends
  `<ActionTriggered> xmlns="<agentId>EVIL</agentId>"<agentId>a</agentId></ActionTriggered>`
  This is well-formed XML. It normalises to the same bytes, so the captured signature verifies. A parser that takes the first `agentId` reads `EVIL`. The same trick adds a suffix to any text value: `<agentId>a xmlns="anything"</agentId>` gives the same payload.
- Instrument: a Python copy of HP's four regex steps, the control-character filter and Trim (`scratchpad/ka/norm.py`), run on the `InnerXml` strings above: `inject-element True`, `text-suffix True`. DERIVED, not MEASURED: .NET's `InnerXml` writing the text `"` raw is reasoned from `XmlTextWriter`'s escaping rules and was not run in .NET.
- Effect: with one observed request, the attacker can change what a signed Body says while its signature still verifies, inside the 300 s window (`AG/Oxpd1HmacVerifier.cs:143`). K02 (`AGT/SecurityCoreTests.cs:92-100`) only changes one character in place, so it never tests this. The STATUS SECURITY section and the README Limits do not mention it.
- Why Major even though the code follows HP and the kit: Rule 2 is closed ("HP's five patterns"), so the seat did what it was told. But this is a payload-forgery primitive in the request-authentication core, and the Body is the only part of the SOAP request that gets signed. The fix stays inside the library and does not change the API, and it refuses closed. Legitimate devices are not hit: a device Body with ` xmlns="` in its text is not plausible. One possible fix: before normalising, refuse when any text, CDATA, comment or PI node, or any attribute value, under Body contains `xmlns`. Or refuse when the regex finds more matches than there are real namespace-declaration attributes under Body. Either one needs a Tuesday ruling, because it adds behaviour beyond Rule 2. It also needs a cell such as `inject-element` refused and K02's control accepted. Nothing is wired yet (ruling a), so nothing is exposed today. That is why the fix can be made before L13 instead of being a live hole.

### A2 MINOR: other bodies that normalise to the same payload (HP's steps, none listed as a LIMIT)
- Namespace swap: `AG/Oxpd1SoapBodyNormaliser.cs:84` removes every real namespace declaration, so `<ActionTriggered xmlns="urn:x">` and `<ActionTriggered xmlns="urn:y">` (or no namespace at all) sign the same. MEASURED in the repo's own HP vectors: V02 N01 (namespaced `urn:x403:probe`) and N08/N09 (no namespace) have the identical expected payload `<ActionTriggered><agentId>a</agentId></ActionTriggered>` (`AGT/SecurityCoreTests.cs:48,55,56`). Consequence: element namespaces are unauthenticated. A namespace-strict parser can be made to skip an element (the attacker re-namespaces it).
- Control characters deleted, not replaced (`:86-93`): MEASURED by N07, where `a\tb\r\nc` becomes `abc` (`:54`). The C1 range U+0080-U+009F is legal in XML text and is also deleted (DERIVED; python `c1-control True`). So `ad<U+0085>min` equals `admin`.
- Unicode white space (`\s`, NBSP U+00A0 among others) and runs of spaces collapse to one ASCII space (`:95`). N12 MEASURED `a  b` gives `a b`. NBSP DERIVED (python `nbsp True`).
- What's needed: STATUS/README LIMITS state these. L14's route treats namespaces as unauthenticated (parse by local name), or refuses closed. Optionally, refuse C0/C1 controls in text.

### A3 MINOR: pre-authentication CPU amplification in the normaliser regexes
- `AG/Oxpd1SoapBodyNormaliser.cs:20,22` take quadratic time over a long run of white space. `\s+xmlns` restarts at every position of the run, and in `<(\w+)([^>]*)\s*/>` the greedy `[^>]*` overlaps with `\s*`. A text node or attribute value of about 60,000 spaces, within the 65,536-character cap (`:16`), costs about one 2-second timeout (`:18`) per regex step, and then returns false (`:69`). The verifier normalises (`AG/Oxpd1HmacVerifier.cs:179`) before any secret is read. All a request needs is a well-formed authorization with any client id and a fresh date (no secret), so it is unauthenticated.
- Instrument: Python `re` timing (`scratchpad/ka/dos.py`): k=4000/8000/16000 gives 0.018/0.068/0.270 s (namespace regex) and 0.017/0.065/0.244 s (self-closing): about ×4 time when the run doubles. That is Python's engine, an indication only; .NET is NOT MEASURED. HP's library has no timeout at all, so this code is already the better of the two.
- What's needed: `RegexOptions.NonBacktracking` on these two patterns (the captures are identical for them, DERIVED), a much lower timeout, or the route capping concurrency. State it as a LIMIT for L13 until then.

### A4 MINOR: unsigned parts of a request, not stated as a LIMIT
- The SOAP `Header` (for example WS-Addressing `Action`/`To`; the normaliser takes only Body, `:60-66`) and every HTTP header the device did not list (for example `SOAPAction`, `Content-Type`) can be changed freely under a valid signature. L13/L14 must dispatch on signed parts only (path, method, signed headers, Body local names). Neither the STATUS nor the README says so.

### A5 MINOR: query canonicalisation can be bent (HP-equivalent, SigV4-like)
- `AG/Oxpd1HmacSignature.cs:79-89`: the parts are split on `&` and sorted. That allows reordering (`a=1&b=2` equals `b=2&a=1`) and moving empty parts (`a=1&b=2&` equals `&a=1&b=2` equals `a=1&&b=2`, DERIVED). With a duplicate key (`k=1&k=2` equals `k=2&k=1`), a first-wins or last-wins reader gets the attacker's choice. The Action route has no query (B2923 F20). This is not a LIMIT anywhere: state it, or refuse duplicate keys when a query-bearing route is wired.

### A6 MINOR: the reply signature is not bound to its request (HP's protocol)
- `AG/Oxpd1ResponseSigner.cs:59-67` signs only the reply Body. Nothing from the request (date, path, signature) is in it. An on-path attacker can replay an earlier signed reply of the same operation to the device. A1/A2 also apply to replies at the device's own normaliser, which we cannot fix. Both are protocol LIMITs, and neither is stated.

### A7 INFO: one STATUS LIMIT line is probably wrong
- STATUS SECURITY F10 (3): "an envelope with a BOM ... TryNormalise false". `XmlReader.Create(Stream, ...)` (`:48`) detects and consumes a UTF-8 or UTF-16 BOM and reads on (DERIVED). A BOM envelope therefore normalises. Security is unaffected, because the payload is re-encoded as UTF-8 from the DOM. STATUS NOT RUN already admits there is no BOM cell. Correct the sentence.

### A8 INFO: no explicit depth bound
- `:37-43` sets no depth cap. The 65,536-character cap limits nesting to about 9-10k levels. .NET's `XmlLoader` and `XmlElement.WriteTo` (non-recursive for plain `XmlElement`) should hold (DERIVED, not celled). The commission asked about it: not proven.

### A9 INFO: small spots in the verifier
- `AG/Oxpd1HmacVerifier.cs:126`: a `RegexMatchTimeoutException` from `Shape` (1 s, `:54-57`) would escape `TryVerify` as an exception rather than the one false. It cannot be reached at 1024 characters or fewer: the pattern is at worst quadratic on 1k (DERIVED).
- `:234-237`: a store buffer outside 8-128 bytes is dropped without being zeroed (hygiene only; the store is ours).

### A10 INFO: repository text
- Non-ASCII added: 0 (MEASURED: `grep -P '[^\x00-\x7F]'` over the 1371 `+` lines; a planted `\xc3\xbc` control gives 1). B-numbers 0; names (tuesday, wednesday, kam) 0; `PRIVATE KEY` 0.
- `x403` appears 45 times. All of them are mandated by the kit: Rule 9 secrets `x403-not-a-secret-NNNN`, the KA1 path `/oxpd1/agents/x403-probe` (the literal depends on it), plus `x403-client-0001` and `urn:x403:probe`. The word `seat` appears twice in test comments (`AGT/SecurityCoreTests.cs:11,350`, "this seat's scratch harness" / "Python port"). A wording nit; Tuesday decides whether seat ids may stay in test literals.

### A11 INFO: Rule 7 as written vs as built (seat's D3)
- `IssueResponseKey()` is separate from `Issue()`, and `Forget()` was added (`AG/Oxpd1SecurityCredentials.cs:77-99`). That goes beyond Rule 7's text, but it is the right design (one server key, not a new one per client). It needs Tuesday's ruling before L13 codes against it.

## ATTACKER TABLE (on the printer network, sees one signed request, no key)

| # | Attempt | Stopped? | Where |
|---|---|---|---|
| 1 | Replay the same request within 300 s | NO, stated LIMIT (Q5 a) | `Verifier.cs:143`; README Limits |
| 2 | Replay after 300 s, or with a moved date | YES (date signed verbatim, key per day) | `:138-147`; `HmacSignature.cs:29,92-106` |
| 3 | Drop or omit the date; duplicate date; date in another form | YES | `:119-124,138-141`; K07 |
| 4 | Body forgery by adding elements or text via ` xmlns="` text | **NO** | A1, `Normaliser.cs:20,84` |
| 5 | Body namespace swap, control/whitespace insertion or deletion | NO, not stated | A2 |
| 6 | Change a Body value in place (other bytes) | YES | `HmacSignature.cs:70-73`; K02 |
| 7 | Change the SOAP Header or unsigned HTTP headers (SOAPAction) | NO, not stated (route duty) | A4 |
| 8 | Retarget to another path, method or host | YES (all signed, host required) | `HmacSignature.cs:60-62`; `Verifier.cs:161-165`; K04 |
| 9 | Reorder the query, move empty parts, swap duplicate keys | NO (equal canonical form) | A5, `HmacSignature.cs:86-88` |
| 10 | Strip a signed header (HP skips it) | YES (refused) | `Verifier.cs:170-174`; K05; M5 |
| 11 | Send two lines of a signed header (smuggling), or two Authorization lines | YES | `:171`, `:118,197-198`; K07 |
| 12 | Scheme downgrade or substitution | YES (exact `OXPd-HMAC-SHA256`) | `:127` |
| 13 | Truncate, pad or re-spell the signature in Base64 | YES (44 chars, canonical round-trip) | `:215-231`; K07 |
| 14 | Swap the client id to another client | YES (other secret; client id selects the key) | `:93-97` |
| 15 | Learn the signature byte by byte through timing | YES (one fixed-time compare, stranger secret) | `:35,94-96`; K06; M6 |
| 16 | Tell unknown clients from bad requests | Not by result (one false); store-read timing differs only for well-formed requests; client ids travel in clear anyway | `:93`; K07 0 store reads |
| 17 | XXE, DTD, entity bomb | YES | `Normaliser.cs:37-43`; K09 dtd |
| 18 | CPU exhaustion via a white-space run (pre-auth) | Bounded at about 2 s per regex step, not stopped | A3 |
| 19 | Two Bodies, a nested Body, a non-SOAP root | YES (refused closed) | `Normaliser.cs:53-64`; K09 |
| 20 | Header-value white-space games | Same as HP (collapsed); harmless for HTTP | `HmacSignature.cs:118-141` |
| 21 | Replay or substitute a server reply to the device | NO, protocol LIMIT not stated | A6 |
| 22 | Recover a key from the reply or credentials output | YES (redacted ToString; no key text in exceptions) | `Verifier.cs:23,108`; `Credentials.cs:26`; `Signer.cs:25,34,40,76` |

## TESTED / NOT TESTED, and HOW (per commission question)

1. **Rules and scope**: TESTED. `git diff --name-status 898bfb32 57e677c7` gives 10 lines, all `A`, 8 under `AG`, 2 under `AGT`; nothing else. Rules 2-7 as written, apart from D3/D4 (A11), Rule 2's gap (A1) and the BOM claim (A7). Rule 8: from STATUS (RELAYED; not re-run).
2. **HMAC known answer**: TESTED. My own Python port, written from HP's `HMAC.cs:69-100,121-159,168-320` (`scratchpad/ka/port.py`), gives KA1 `sWQ33oEk...jBc=` and colon `bkuMOp35...noo=`. It also reproduces every V01 literal S03-S10, K11 `mHvy58aV...x4c=` and K01's client-id-keyed `UDeQUBsR...g4A=` (12 of 12 equal). Each one-field mutation (method, host value, path escape, query, date +1 s, body +1 byte, missing blank line, unsorted names) gives a different signature (MEASURED by the port). The test fails because every V01 row asserts accept against a fixed HP-printed literal (`AGT/SecurityCoreTests.cs:19-43`). The mutant logs confirm M2 (hash skipped) red. Not covered: an empty path (`/` fallback, `HmacSignature.cs:61`), which no row uses (Info).
3. **Compares**: TESTED by reading. The only compare on secret-derived bytes is `FixedTimeEquals` (`Verifier.cs:35`), one call (`:96`). The `string.Equals` calls at `:127,224` are on the scheme and on the presented text's own re-encoding, neither secret-derived. Base64 accepts the canonical spelling only (`:215-231`).
4. **Replay and time**: TESTED by reading plus K03/K07. Window ±300 s inclusive (`:143`), both forms, no date or two dates refused, future dates up to +300 s accepted, replay inside the window possible and stated as a LIMIT (README, STATUS).
5. **Keys**: TESTED by reading. Secrets only cross the store seam (`IOxpd1SecurityKeyStore.cs`). ToString is fixed on the record, the verifier, the signer and both credential types. No exception text holds values. Secret 8-32 per `security.xsd` (MEASURED in the jar). Issue gives 32 chars; the verifier accepts stored 8-128 bytes (D4). RSA: PKCS#1 v1.5 SHA-256 (`Signer.cs:66`), floor 2048 (`:32`), raw bytes returned, SPKI PEM (`:70`), matching SX:110-116.
6. **Normaliser**: TESTED by reading plus a Python simulation. Signature transfer is possible: A1 (Major), A2. DTD, resolver and entity settings are safe, with a size cap; there is no depth cap (A8); CPU (A3).
7. **Mutants**: TESTED, from `<lane>/logs/mb-M*.log` and `mt-M*.log`. Each mutant build has `0 Error(s)` and `Total: 239`. Each named cell is red by an `Assert.*() Failure`: M1 K01 `Assert.False() Failure Expected False Actual True`; M2 K02 `Assert.True()` (the control at `:99`, plus V01 rows); M3 K03 four ±301 rows; M4 K04 `Assert.False()`; M5 K05 `Assert.False()`; M6 K06 `Assert.Equal()`; M7 K11 `Assert.True()`. No time-outs and no load or compile kills.
8. **Hosted**: TESTED by GET. Run 48245912082 (head_sha 57e677c7, attempt 1, conclusion success). Job logs via `gh api --allow-escape-sequences -X GET .../actions/jobs/<id>/logs`: linux `total: 6037` x2, `succeeded: 6033`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, GUARD 48/46; windows `total: 6037` x2, `succeeded: 6016`, `skipped: 21`, `failed: 0`, GUARD 49/47; rules `RULES: clean (1184 files)`, `Ran 162 tests`, floor 162; secret-scan planted controls fired (`leaks found: 1`, neutral 25 of 25), with real scans `no leaks found` x3. This matches the STATUS.
9. **Repository text**: TESTED (A10). README matches behaviour, but it is missing the LIMITs in A1-A6.

NOT TESTED: nothing was run in .NET. A1's `InnerXml` escaping, A3's .NET timings, A7 (BOM) and A8 (depth) are DERIVED. No build or test was run in the project. CodeQL was not read.

## HOW TO CLEAR (for Tuesday)
Rule on A1. Either (a) a kit amendment: refuse closed bodies whose non-attribute content (or attribute values) under Body contains `xmlns`, plus a cell (inject-element refused, KA1 still accepted) and a mutant. Or (b) accept it as a stated LIMIT with an L13/L14 duty, given that nothing is wired. Under (b), this lane would read the result as GO WITH FINDINGS. Then add A2-A6 to STATUS/README LIMITS and correct A7's sentence.

GATE B2926-X403-A: NO GO
