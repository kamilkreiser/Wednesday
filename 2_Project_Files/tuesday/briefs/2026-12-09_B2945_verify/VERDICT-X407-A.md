# VERDICT B2945 lane A (adversarial crypto): seat X407, kit B2930A, head d39bb649

Reader: lane A, Opus, read-only, Wed 2026-12-09 about 20:40-20:55 AEDT (`date` 20:53:23 before this write). Head `d39bb64950b635303dd280323a7aa3c64350df60` (one parent `57e677c7c26f1f3c1bbb5f1ef2577ed69f74065b`) on `b2919a/x403-oxpd1-security-core`, judged against `898bfb32`.
Read whole: the commission; kit B2930A with its Stamp (S1-S7, Q1-Q4, the ITERATIVE walk rule, C3-C11); B2933 sections 2-4 and 7 (read whole); VERDICT-X403-A and VERDICT-X403-W; X407's STATUS; the fix diff `57e677c7..d39bb649` (5 files, +230 -41) and the lane diff `898bfb32..d39bb649` (10 `A`), via `git -C <clone> diff/show` only. HP: `HMAC.cs` and `SoapMessageInspector.cs` by `unzip -p | tr -d '\r'`, and the whole zip plus `OXPdLib-1.9.0.jar` unpacked into my scratchpad only.
Marks: MEASURED (instrument named), DERIVED (reasoned; nothing run in .NET by me), RELAYED.
Paths: `N` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1SoapBodyNormaliser.cs`, `V` = `.../Security/Oxpd1HmacVerifier.cs`, `H` = `.../Security/Oxpd1HmacSignature.cs`, `RM` = `.../Security/README.md`, `T` = `tests/.../Security/SecurityCoreTests.cs`. Line numbers are at d39bb649. `V` lines before 230 and all of `H` are unchanged since round 1.

## FOUND

### NA1 MINOR: Rule 1 does not see namespace declarations that InnerXml re-emits from the Envelope or the Body element; with a non-word prefix, HP's pattern still hides markup
- Where: the walk starts at `body.FirstChild` (`N:91`), and `Holds` reads only DOM attributes of nodes under the Body (`N:129-138`). The regex runs over `bodies[0].InnerXml` (`N:72`, `N:154`). When a Body child uses a prefix declared on the Envelope or on the Body element, the DOM writer re-emits that declaration inside InnerXml. Its value is never walked. The Stamp names this shape as OUTSIDE THE FRAME (1), but its reasoning is wrong: "harmless, the writer escapes `"` as `&quot;`". The attack does not need a `"` inside the value. It uses the attribute's own closing quote.
- The shape: the Envelope declares `xmlns:p-x="v xmlns="`, and the Body holds `<p-x:E>...</p-x:E>`. InnerXml then reads `<p-x:E xmlns:p-x="v xmlns=">...`. The pattern `\s+xmlns(?::\w+)?="[^"]*"` cannot match at the real declaration, because `-` is not `\w` and `:` is not `=`. It does match at the inner ` xmlns="`, using the closing quote. It then removes everything up to the next `"`, and a text node may hold a raw `"`.
- Instrument: a Python copy of HP's five steps (`scratchpad/b2945a/norm.py`), run on the InnerXml strings I derived. `<p-x:E xmlns:p-x="v xmlns="><agentId>EVIL</agentId>"<agentId>a</agentId></p-x:E>` gives `<p-x:E xmlns:p-x="v<agentId>a</agentId></p-x:E>`: the EVIL element is gone from the signed payload. Controls: a word prefix (`xmlns:p="urn:a xmlns="`) and a default declaration are each removed whole, so nothing is hidden. DERIVED: that .NET's InnerXml re-emits the inherited declaration, and where in the start tag it puts it, were reasoned and not run.
- Why Minor and not Major (no transfer of a signature found): the forged payload always keeps a residue `xmlns:<non-word prefix>="<value head>` with an unbalanced quote. A real signer's payload only holds such a residue if the signed Body itself kept a non-word-prefix declaration, and then the forged form still differs at the quote. I could build no honest target that the forged payload equals, apart from hiding one empty attribute. In HP's corpus (MEASURED, python over every `.js/.java/.cs/.xml/.config/.aspx` in the zip, the jar's 113 xsd/wsdl, and the JS clients' SOAP envelopes), 6759 declarations hold 0 non-word prefixes and 0 values containing `xmlns`. A1's captured-signature forgery is closed for every HP-shaped body. What remains is the class A1 named: markup hidden from the payload. `RM:40-43` reads as if that class were closed, and the README does not state this gap.
- What's needed (Tuesday's call, at the next touch of `AG`, before L13 wires a route): extend Q4 to the declarations in scope on the Body element and its ancestors. That means checking the attribute values of the Body and the Envelope as well, or simply every attribute value in the envelope. Add a K12 row `inherited-nonword-prefix`. Or refuse a Body where the pattern matches more often than there are real declarations. Or state it as a LIMIT line.

### NA2 INFO: M9's kill depends on the hardware
- `T` K13 asserts `< 1 s`. The backtracking run measured 1275, 1285 and 1319 ms (MEASURED by the seat, `logs/s2-class.log`, `s3-identity.log`, `mt-M9.log`). A machine about 25% faster would let M9 survive. That would be a mutant result, not a product fault. The linear engine's 1-4 ms leaves plenty of margin for the cell itself.

### NA3 INFO: Rule 5 is implemented slightly wider than written
- `V:245-248` also zeroes a buffer the store hands out with a false answer. Rule 5 names only the "outside 8-128 bytes" case. This is harmless, and it matches the module's contract that a handed-out buffer is consumed (valid buffers are already zeroed at `V:98-101`). STATUS declares it in its own words ("or a false answer").

### NA4 INFO: declared deviations checked
- D1 (a ninth K12 row, `declaration-value`, `T` row at the K12 Theory): this is a real Q4 row. Under 57e677c7 it normalises to KA1's payload, so it is a forgery row (RELAYED from the seat's console, `s3-identity.log` `A1 K12 declaration-value ... True`).
- D2 (the `LongSigned` overhead is now computed): the assertion is unchanged and the product is unchanged.
- Neither widens the product.

## (1) Round-1 findings, both lanes, at d39bb649
| Item | Verdict | Where |
|---|---|---|
| VA A1 (Body forgery via ` xmlns="` text) | FIXED for every vector under the Body (K12's 9 rows). See NA1 for the inherited-declaration residue (Minor) | `N:67-70`, `N:89-144`; `T` K12; M8 |
| VA A2 (namespaces, C0/C1, Unicode white space) | LIMIT | `RM:63-67` |
| VA A3 / VW W2 (regex CPU) | FIXED | `N:20,22` NonBacktracking; K13 1 ms; M9 |
| VA A4 (unsigned Header and HTTP headers) | LIMIT | `RM:71-73` |
| VA A5 (query sort, duplicate keys) | LIMIT | `RM:74-76` |
| VA A6 (reply not bound to its request) | LIMIT | `RM:77-79` |
| VA A7 (BOM sentence) | FIXED (text plus cell) | `RM:61-62`; `T` K14; the encoding-declaration half kept (C8) |
| VA A8 (no depth bound) | LIMIT (Q3 a) | `RM:80-82`; the walk is iterative |
| VA A9 (a) / VW I3 (a) (buffer not zeroed) | FIXED | `V:245-248` |
| VA A9 (b) / VW I3 (b) (`Shape` timeout) | LIMIT | `RM:93-94` |
| VA A10 / VW W4 (seat id in repo text) | FIXED | see (5) |
| VA A11 / VW W3 D3 | NO ACTION (Tuesday's), open in FOR RECORDS | |
| VW W1 (signature transfer) | LIMIT | `RM:68-70` |
| VW W3 (8-128 bytes) | LIMIT | `RM:91-92` |
| VW I1, I2, I3 (c) | NO ACTION / records | STATUS FOR RECORDS |
| VW I4 (attribute-value reader) | LIMIT | `RM:83-85` |
None of the items the STATUS calls fixed is open. A1 is closed as a forgery; NA1 is a narrower residue that the Stamp ruled outside the frame.

## (2) The fix commit alone
- Files: `git diff --name-status --no-renames 57e677c7 d39bb649` gives 5 `M`, all under `AG` or `AGT`. `898bfb32..d39bb649` gives X403's 10 `A` only (MEASURED). There is no csproj, lock or slnx change.
- Rule 1 is as written: the refusal comes after the one Body is found and before `Normalise` (`N:67-72`). It covers text, CDATA, comment and white space (`XmlCharacterData`, `N:125-126`), PI target and data (`N:127-128`), and every attribute value, declarations included (`N:129-138`). Names are never read, and the compare is OrdinalIgnoreCase (`N:144`). Byte identity follows by construction: the only change for an input accepted before is no change at all. MEASURED by the seat: 56 X403 cases green unchanged.
- Rule 2: `N:20,22` only; `Bound` is kept.
- Rule 3: see (5).
- Rule 4: every named LIMIT is present (table above).
- Rule 5: see NA3.
- Rule 6 holds.
- Nothing more apart from D1 and D2 (NA4) and two new README "The check" bullets (`RM:40-45`), which describe the code truthfully.
- Tuesday's rulings judged:
  - Q1 = a held: byte identity was proven before the rename, and KA1 was re-printed by HP's compiled harness.
  - Q2 = b held: the fix is a fast-forward and there is no force.
  - Q3 = a is a LIMIT line.
  - Q4 = yes is implemented (D1's row proves it).
  - The ITERATIVE rule is honoured.
  - C3-C11 are consistent with what I measured. For C6, `git grep -i -c x403 57e677c7` on `AGT` gives `SecurityCoreTests.cs:19` and `SecurityFakes.cs:4`, which is 23 lines.
  - One ruling is unsound in its reasoning, though its conclusion of "outside the frame" stands as Tuesday's: OUTSIDE THE FRAME (1). See NA1.

## (3) Rule 1's walk: iterative
- `HoldsXmlnsOutsideNames` (`N:89-118`) moves by `FirstChild`, `NextSibling` and `ParentNode` with one `while` and an inner climb `while`. It stops on reaching `body` or `null`. Read by hand, it is correct for an empty Body, a leaf-only Body and deep nesting.
- It calls `Holds` (`N:121-142`, a switch with no self-call), which calls `HasXmlns` (`N:144`, `string.Contains`), `XmlCharacterData.Data`, `XmlProcessingInstruction.Target`/`.Data`, `XmlElement.Attributes` and `XmlAttribute.Value` (whose `InnerText` has attribute children only: depth 1).
- The rest of the normalise path:
  - `XmlReader.Create` and `XmlDocument.Load`: XmlLoader's node loop is iterative.
  - `DocumentElement`, and `ChildNodes.OfType().Where()`, which is flat.
  - `XmlElement.InnerXml`: WriteContentTo, then XmlElement.WriteTo, which in .NET Core is the non-recursive element writer.
  - `Normalise`: four `Regex.Replace` calls (NonBacktracking for two; the backtracking interpreter for `\s+` and `>\s+<`, whose stack is a heap array), a `StringBuilder`, `char.IsControl`, `Trim` and `Encoding.UTF8.GetBytes`.
- No method in `AG` recurses (DERIVED, by reading). .NET's internals are DERIVED from runtime source knowledge and not celled; that is the A8 LIMIT.

## (4) The declaration check and the patterns
- Can a Body holding `xmlns` outside a declaration pass?
  - Under the Body: no. For the pattern to match, InnerXml must hold a contiguous `xmlns` after white space. That text can come only from one node's data (walked), an attribute name (a real declaration, whose value is walked), or an inherited declaration (NA1).
  - Escapes (`&lt; &gt; &amp; &quot; &#xD; &#xA; &#x9;`) cannot spell it, because after `&#x` only hex digits follow.
  - A split across nodes (`x<![CDATA[mlns]]>`, `x<!---->mlns`) is not contiguous in InnerXml.
  - A character reference (`&#120;mlns`) lands in the DOM data and is refused (the K12 `charref` row).
  - The only route is NA1.
- Can a legitimate HP body be refused? MEASURED, none in HP's corpus: 6759 declarations, 0 values holding `xmlns`, 0 attribute values holding `xmlns` in the jar's xsds. The JS clients' SOAP envelopes (`oxpdscan.min.js`, `oxpddeviceinfo.min.js`) put `xmlns:xsi`/`xmlns:xsd` on `s:Body` and `xmlns="http://www.hp.com/schemas/imaging/OXPd/..."` on children, and both pass Rule 1.
- Linear patterns:
  - `N:20` (`\s+xmlns(?::\w+)?="[^"]*"`) and `N:22` (`<(\w+)([^>]*)\s*/>`) run under NonBacktracking: linear in input, with no nested quantifier.
  - `N:24` `\s+` is one greedy class run, linear.
  - `N:26` `>\s+<` fails at most once per run, and the runs that follow `>` are disjoint: linear.
  - Identity holds structurally as well as by the seat's 66 of 66 (`logs/s3-identity.log`). For `N:20`, the match start is the leftmost white space before `xmlns` and its end is forced by `[^"]*"`. For `N:22`, any split of trailing white space between group 2 and `\s*` gives the same text after the callback's `TrimEnd` (`N:155`).
  - `V:54` `Shape` is unchanged, with a 1024-character cap (A9 b).

## (5) Round 1's questions (2)-(6) and (9) on the changed code
- (2) HMAC known answer: TESTED. My own Python port from `HMAC.cs:69-100,121-159,168-320` (`scratchpad/b2945a/port.py`) reproduces all 11 committed literals: S01 `zu5y5byO…C0s=`, S02/S06 `OIjivXk+…qJ4=`, S03 `rTUSnj7L…`, S04 `PWWHKPDu…`, S05 `msXO+VQw…`, S07 `RuRjkMAI…`, S08 `4r8wLvZU…`, S09 `LnjX94qz…`, S10 `eUG+gcgb…`, K01 `2atxYXxL…`, K11 `2qi9N/G4…` (12 of 12 with S06). One-field mutations (method, path, host port, query, date +1 s, body +1 byte, other secret) give 7 of 7 different signatures. The mutation side is M1/M2 red (below).
- (3) Compares: the changed code adds none. `FixedTimeEquals` stays the only compare on secret-derived bytes (`V:35`, one call at `V:96`). The new `N:144` `Contains` runs on attacker text before any secret is read.
- (4) Replay and time: unchanged (`V:138-147`).
- (5) Keys: the added lines hold 0 `Console./Debug./Trace./ILogger/Log*` (MEASURED, python over the 230 `+` lines). The new zeroing is at `V:245-248`.
- (6) Normaliser equivalence: (4) above. Non-ASCII added: 0 (MEASURED; planted `\xc3\xbc` control 1).
- (9) Repository text:
  - At d39bb649 over `AG` and `AGT`: `git grep -i -c x403` rc 1, `seat` rc 1, `-P '\bB\d{3,4}[A-Z]?\b'` rc 1. Control at 57e677c7: 19 and 4.
  - Added lines: B-numbers 0 (control `\bK1[0-4]\b` 2), and `x40N`/seat/tuesday/wednesday/kam/`PRIVATE KEY` 0.

## (6) Mutants (`<lane>/logs/mb-M*.log`, `mt-M*.log`, `mutants-run.txt`)
- Every build shows `0 Error(s)`, `0 Warning(s)`, and AGT `Total: 251`. The reds and failure counts are those of round 1: M1 29, M2 26, M3 4, M4-M7 1 each.
- New mutants:
  - M8: 9 K12 rows `[FAIL]`, each with its row name as the message of `Assert.False(read, row)` (the Release stack shows `T:388`).
  - M9: K13 attribute `[FAIL]`, "attribute took 1319 ms" from `Assert.True(watch.Elapsed < 1 s, …)`.
- There are no time-outs and no load or compile kills. `MUTANTS: 9 of 9 MATCH, 9 of 9 undone equal`.
- M9 is killed, not recorded as unkillable (see NA2 for its margin).

## (7) Hosted proof by GET on d39bb649
- Run 48272212826: `ci`, push, head_sha d39bb649, attempt 1, success. Four jobs: secret-scan, rules, windows and linux, all success, attempt 1.
- Job logs via `gh api --allow-escape-sequences -X GET …/jobs/<id>/logs`:
  - linux: `total: 6049` x2, `succeeded: 6045`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, GUARD 48 / 46.
  - windows: `total: 6049` x2, `succeeded: 6028`, `skipped: 21`, `failed: 0`, GUARD 49 / 47.
  - rules: `RULES: clean (1184 files)`, `Ran 162 tests`, UNIT-TEST FLOOR.
  - secret-scan: `no leaks found` x3, with planted controls firing (`leaks found: 1`, `25`).
- This equals the expected 6049 / 1184 and the STATUS.

## Main
- Main by GET is `3ab03792a5910d6c2497f4a7fd18379ebf4e8b90`. `compare/898bfb32...main`: ahead 3, 55 files, **0 under either Security folder** (control: 9 under `Agents(.Tests)/Action/`). This agrees with the STATUS.
- `compare/main...d39bb649`: ahead 2, behind 3, 10 files, merge base 898bfb32.
- `matching-refs/heads/b2919a`: one ref at d39bb649. Open PRs: none.

## ATTACKER TABLE (on the printer network, sees one signed request, no key), re-run at d39bb649
| # | Attempt | Stopped? | Where |
|---|---|---|---|
| 1 | Replay within 300 s | NO, stated LIMIT | `V:143`; `RM:55` |
| 2 | Replay after 300 s, or a moved date | YES | `V:138-147`; `H` date in the string to sign and in the key |
| 3 | Drop, duplicate or re-form the date | YES | `V:119-124,138-141`; K07 |
| 4 | Body forgery by ` xmlns="` text, comment, CDATA, PI, attribute value, character reference or declaration value | **YES (now)** | `N:67-70,89-144`; K12 (9 rows); M8 |
| 4b | NEW: hide markup through an inherited non-word-prefix declaration | Markup is hidden, but no signature transfer was found (residue) | NA1; `N:91,72` |
| 5 | Namespace swap, control or white-space edits | NO, stated LIMIT | `RM:63-70` |
| 6 | Change a Body value in place | YES | `H` payload digest; K02 |
| 7 | Change the SOAP Header or unsigned HTTP headers | NO, stated LIMIT (route duty) | `RM:71-73` |
| 8 | Retarget path, method or host | YES | `H`; `V:161-165`; K04 |
| 9 | Reorder the query or swap duplicate keys | NO, stated LIMIT | `RM:74-76` |
| 10 | Strip a signed header | YES | `V:170-174`; K05; M5 |
| 11 | Two lines of a signed header, or two Authorization lines | YES | `V:171,118,197-198`; K07 |
| 12 | Scheme downgrade | YES | `V:127` |
| 13 | Truncate, pad or re-spell the Base64 | YES | `V:215-231`; K07 |
| 14 | Swap the client id | YES | `V:93-97` |
| 15 | Timing on the signature | YES | `V:35,96`; K06; M6 |
| 16 | Tell unknown clients from bad requests | One false; a refused Body takes the malformed path (no store read) | `N:69`, `V:93` |
| 17 | XXE, DTD or entity bomb | YES | `N:38-44`; K09 |
| 18 | CPU through a white-space run (pre-auth) | **YES (now linear)**, 1 ms against 1275-1319 ms | `N:20,22`; K13; M9 |
| 19 | Two Bodies, a nested Body, a non-SOAP root | YES | `N:54-65`; K09 |
| 20 | Header-value white space | Same as HP | `H:118-141` |
| 21 | Replay a signed reply | NO, stated protocol LIMIT | `RM:77-79` |
| 22 | Recover a key from the output | YES | ToString fixed; nothing new is logged |
| 23 | NEW: deep nesting to overflow the new walk's stack | YES (iterative) | `N:89-118` |
| 24 | NEW: make a legitimate HP body refuse (DoS by shape) | No HP shape refuses; an attacker cannot change a device's body without breaking its signature anyway | (4) above |
| 25 | NEW: NonBacktracking capture drift changes a payload | NO drift: structural, plus 66 of 66 measured | `N:155`; `s3-identity.log` |

## TESTED / NOT TESTED, and HOW
- TESTED:
  - (1), (2), (5), (6) and (7) by reading the diffs and the lane logs, by GET, and with my own Python port.
  - (3) by reading.
  - (4) by reading, by a Python simulation, and by a census of the HP corpus.
  - Main by compare GET.
- NOT TESTED:
  - Nothing was run in .NET by me: NA1's InnerXml re-emission and its attribute order, and .NET's loader and writer recursion, are DERIVED.
  - CodeQL was not read.
  - No device.
- Writes: this file only. No `cd`, no fetch, checkout or worktree, no build, no message. `4_Credentials` was used only as `GH_CONFIG_DIR` for `gh` and never opened.

## HOW TO CLEAR
No Blocker and no Major. A1 is closed as a signature-transfer forgery, A3 is closed, and every LIMIT the kit ruled is in the README. NA1 is for Tuesday: extend Q4 to the in-scope declarations on the Body and the Envelope (or to every attribute value in the envelope) with a K12 row, or state it as a LIMIT before L13 wires a route. NA2-NA4 are Info.

GATE B2945-X407-A: GO WITH FINDINGS