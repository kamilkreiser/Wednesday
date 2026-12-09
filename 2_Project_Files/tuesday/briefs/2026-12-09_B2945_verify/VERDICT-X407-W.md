# VERDICT B2945 lane W (whole lane): seat X407, kit B2930A, head d39bb649. G2 round 2 of 2, FULL tier

Reader: lane W, Opus, read-only, Wed 2026-12-09, started 20:46, written 20:50 AEDT (`date`). Head `d39bb64950b635303dd280323a7aa3c64350df60` (one parent `57e677c7c26f1f3c1bbb5f1ef2577ed69f74065b`) on `b2919a/x403-oxpd1-security-core`, judged against merge base `898bfb32fb0c1826d6925f38e12840791fc4ccec`.
Read whole: the commission; kit B2930A with its Stamp (S1-S7, Q1-Q4, the ITERATIVE walk rule, C3-C11); stamp prep B2933 (all of it, sections 2-4 and 7 included); VERDICT-X403-A and VERDICT-X403-W; X407's STATUS; the fix diff `57e677c7..d39bb649` (5 files, +230/-41) and the lane diff `898bfb32..d39bb649` (10 `A`). Also: the normaliser, verifier and README at d39bb649 by `git show`, `IOxpd1SecurityKeyStore.cs`, `Oxpd1ResponseSigner.cs:59-67`, `SecurityFakes.cs`, the lane `logs/` (mt/mb-M1..M9, s3-identity). HP: `HMAC.cs` and the jar's 113 xsd/wsdl files, `unzip` into my scratchpad (`tr -d '\r'`), zip sha256 `03a2e397...` = S6.
Instruments: read-only git verbs in X407's clone (show, diff, grep, log, cat-file); `gh api -X GET` with the project GH_CONFIG_DIR (`--allow-escape-sequences` for job logs); one `python3 -I` port of HP's `HMAC.cs` in my scratchpad. No build, no test run, no fetch, no write but this file.
Paths: `AG` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security`, `AGT` = `tests/Datasec.Suite.Adapters.Oxpd1.Agents.Tests/Security`, `N` = `AG/Oxpd1SoapBodyNormaliser.cs`, `V` = `AG/Oxpd1HmacVerifier.cs`, `RM` = `AG/README.md`, `T` = `AGT/SecurityCoreTests.cs` (all at d39bb649).

## FOUND

No Blocker. No Major. No Minor. Four Info items.

- **I-1 (Info). Rule 1 also governs the reply signer, and its exception text no longer fits.** `AG/Oxpd1ResponseSigner.cs:61-63` calls `TryNormalise`; a reply whose Body holds `xmlns` outside a name (for example an echoed device text, or a declaration value holding `xmlns`) now throws `ArgumentException("the reply is not a SOAP envelope with one Body")`. The refusal itself is the safe choice (HP's device normaliser has the A1 weakness, so a signed reply with such text could be altered on the path to the device). But the message is wrong for this cause, and neither `RM` nor the STATUS says the reply side is affected. Instrument: source read. Fix (L13 or a later lane, text only): say it in `RM`, or widen the message. Not a kit violation: Rule 1 placed the check in `TryNormalise`.
- **I-2 (Info). One transfer class is not named in the W1 list.** CDATA, comment and PI contents keep a raw `<` and `>`, so `SelfClosing` (`N:22`, used at `N:155`) and `BetweenTags` (`N:26`) also rewrite inside them: `<![CDATA[<a/>]]>` and `<![CDATA[<a></a>]]>` normalise equal, so a CDATA text value can change between those two spellings under one signature (a `> <` space can likewise go). This is HP's algorithm, unchanged by this commit. A match cannot cross out of the construct, because each construct ends in `>`. `RM:68-70` opens with the general sentence ("any two envelopes whose Bodies normalise equal"), which covers it. The list that follows does not name it. DERIVED (reasoned from .NET's writer, which escapes `<`, `>` and `&` in text and attribute values). Not run.
- **I-3 (Info). The STATUS overstates the D1 row.** STATUS D1 and the console line `declaration-value HP-normalises-to-KA1-payload True` (`logs/s3-identity.log`) call the `declaration-value` row (`T:382`) "a real forgery row". `<ActionTriggered xmlns="urn:example:xmlns">` normalising to KA1's payload is the A2 namespace swap: a real declaration removed, with no markup hidden. It is the Q4 proof row and belongs in K12. "Forgery" is the wrong word for it. Records only.
- **I-4 (Info). M9's kill depends on the machine.** `logs/mt-M9.log:5-12`: `K13 attribute: true in 1319 ms` against the 1 s bound at `T:420`. The margin is 1.3x on this machine, so a faster machine could let M9 survive. The kit allows M9 to be recorded as unkillable, so this is a note for any re-run, not a defect.

## ANSWERS (commission questions 1-7)

**(1) Round-1 findings, both lanes.** TESTED (diff and README read; each line cited at d39bb649).
| Finding | STATUS says | Lane W reads | Where |
|---|---|---|---|
| VA A1 (Body forgery via `xmlns` text) | FIXED | FIXED | `N:67-70` call after the one Body (`N:61-65`), before `Normalise` (`N:72`); `HoldsXmlnsOutsideNames` `N:89-118`, `Holds` `N:121-141`, `HasXmlns` `N:144`; K12 9 rows `T:367-397`; M8 red K12 x9 |
| VA A2 (namespaces, C0/C1, Unicode white space) | LIMIT | LIMIT, stated | `RM:63-67` |
| VA A3 / VW W2 (regex CPU before authentication) | FIXED | FIXED | `N:20`, `N:22` `RegexOptions.NonBacktracking`, `Bound` 2 s kept `N:18`; K13 `T:403-422`; IDENTITY 66/66; M9 red |
| VA A4 (Header and unsigned HTTP headers) | LIMIT | LIMIT, stated | `RM:71-73` |
| VA A5 (query sort, duplicate keys) | LIMIT | LIMIT, stated | `RM:74-76` |
| VA A6 (reply not bound to request) | LIMIT | LIMIT, stated | `RM:77-79` |
| VA A7 (BOM sentence wrong) | FIXED + cell | FIXED; only the BOM half changed, the encoding-declaration half kept (C8) | `RM:59-62`; K14 `T:424-434` |
| VA A8 (no depth bound) | LIMIT (Q3 a) | LIMIT, stated; this module's walk is iterative | `RM:80-82` |
| VA A9 (a) / VW I3 (a) (buffer not zeroed) | FIXED | FIXED: any non-null buffer not taken is `ZeroMemory`'d, including one handed out with a false answer; the store contract gives out copies (`IOxpd1SecurityKeyStore.cs:6-7`), so the store's own copy is not touched | `V:237-251` |
| VA A9 (b) / VW I3 (b) (`Shape` timeout escapes) | LIMIT | LIMIT, stated | `RM:93-94` |
| VA A10 / VW W4 (seat id in repo text) | FIXED | FIXED (grep 0, see 5) | `T`, `SecurityFakes.cs:64-76` |
| VA A11 / VW W3 D3 (`IssueResponseKey`, `Forget`) | no action | no action, as the kit rules; still open for Tuesday before L13 | STATUS FOR RECORDS |
| VW W1 (signature transfer) | LIMIT | LIMIT, stated (I-2 adds a class the list does not name) | `RM:68-70` |
| VW W3 (8-128 bytes against xsd 8-32) | LIMIT | LIMIT, stated | `RM:91-92` |
| VW I1, I2, I3 (c) | no action / records | no action, as ruled | STATUS FOR RECORDS |
| VW I4 (attribute-value normalisation) | LIMIT | LIMIT, stated | `RM:83-85` |
Not one finding is called fixed in the STATUS while unfixed in the code: 0 Majors under the commission's rule.

**(2) The fix commit alone.** TESTED. `git diff --stat 57e677c7 d39bb649`: 5 files, all `M`, all under `AG` or `AGT` (`V`, `N`, `RM`, `T`, `SecurityFakes.cs`). `git diff --name-status --no-renames 898bfb32 d39bb649`: X403's 10 `A` paths only. Rule by rule:
- Rule 1 is in place as ruled: the attribute NAMES are never read, and attribute values, declaration values included, are read (Q4).
- Rule 2: two option words.
- Rule 3: grep 0.
- Rule 4: every LIMIT line is present.
- Rule 5: the zeroing is in; the `Shape` timeout is a LIMIT line.
- Rule 6: nothing outside the two folders, and no new file.
- Extras beyond the letter, all declared and all inside the frame:
  - D1: the 9th K12 row (a test).
  - D2: the `LongSigned` overhead is now computed, with the assertion unchanged (`T:440-443`).
  - Two new "The check" bullets in `RM:40-45` (text).
  - `StoredSecret` also zeroes a buffer handed out with a false answer (within Rule 5's intent).
- Commit message: 0 hits for seat ids, B-numbers or names (grep, rc 1).

**(3) Rule 1's walk.** TESTED by reading. The walk is iterative. It uses `FirstChild`, `NextSibling` and `ParentNode` (`N:91-115`), with no call to itself. It starts at `body.FirstChild` and returns false when the climb reaches `body` (`N:108-111`), so it never walks past the Body. Every node is visited once, so the walk is O(n).
Methods on the normalise path:
- this module's: `TryNormalise`, `HoldsXmlnsOutsideNames`, `Holds` (a switch plus `foreach` over `element.Attributes`), `HasXmlns` (`string.Contains`, OrdinalIgnoreCase), and `Normalise` (four `Regex.Replace` calls, a `char.IsControl` loop and `Trim`).
- .NET's: `XmlReader.Create`/`XmlDocument.Load`, `root.ChildNodes.OfType`, `XmlCharacterData.Data`, `XmlProcessingInstruction.Target`/`.Data`, `XmlAttribute.Value`, `XmlElement.InnerXml`, and `Encoding.UTF8.GetBytes`.

None of this module's methods recurses. Whether .NET's loader and `InnerXml` writer are stack-safe at about 9,300 levels is DERIVED, not celled. That is the Q3 (a) LIMIT, stated at `RM:80-82`. The node types `Holds` covers (`XmlCharacterData` = text, CDATA, comment and both white-space kinds; PI; element attributes) are every kind of node that can sit under a Body when DTDs are prohibited, since entity references cannot occur.

**(4) The namespace-declaration check and the patterns.** TESTED by reading, plus a census of HP's files.
- **Can a Body holding `xmlns` outside a declaration pass?** No, by reading. `NamespaceDeclaration` needs the literal `xmlns` in `InnerXml`. That literal can come from only four places:
  - node data or an attribute value: refused by `Holds`;
  - a character reference: resolved into `Data` before the check (K12 `charref`);
  - a name: element and end-tag names are preceded by `<` or `</`, not white space; a prefixed attribute name such as `p:xmlns` has `p:` before it; an attribute named `xmlnsX` fails the `=`/`:` that must follow; so only a real declaration matches (frame 2);
  - a declaration the writer re-emits from an ancestor (frame 1): its value cannot hold a raw `"`, so a match cannot start inside it; the leftmost match is the whole declaration.
  
  The writer's own escapes (`&amp;`, `&lt;`, `&gt;`, `&quot;`, `&#xA;`) cannot spell `xmlns`. Text split across nodes (`xml<![CDATA[ns]]>`) never puts the five letters next to each other in `InnerXml`. The control-character deletion that could join `xml<TAB>ns` runs AFTER the namespace pattern (`N:154` before `N:156-163`), so it cannot create a match. Refusing upper case is stricter than the case-sensitive regex, which is safe.
- **Can a legitimate HP body be refused?** The zip holds no SOAP example messages: a grep for an `Envelope` literal finds only two minified JS files. So I took the census over HP's own service descriptions. Every `targetNamespace` and `xmlns*` value in the jar's 113 xsd/wsdl files is 69 distinct values, and 0 of them hold `xmlns` (MEASURED, grep -ic). The V01/V02 rows (S10, N01, N02 namespaced) stay green per the lane's logs. A device text that holds the word `xmlns` would be refused. That is the ruled trade (Rule 1), and `RM:40-43` says so.
- **Is every regex linear?** Yes, with two to argue.
  - `N:20` and `N:22` are NonBacktracking, so linear.
  - `N:24` `\s+` has no nested quantifier: each match consumes its run.
  - `N:26` `>\s+<` runs after `WhiteRun` has made every run one character, so each `>` costs O(1).
  - `V:54-57` `Shape` is unchanged and capped at 1024 characters (A9 b).
  - Identity: the lane console (`logs/s3-identity.log`) prints `IDENTITY: 66 of 66 equal`, comparing match index, length and every group on 33 inputs. That covers multi-letter names (`agentId`), so `(\w+)` keeps its greedy capture under NonBacktracking. The `SelfClosing` callback `TrimEnd`s group 2, so how `[^>]*` and `\s*` split the white space cannot change the output.

**(5) Round 1's questions 2-6 and 9, on the changed code only.**
- **HMAC known answer.** TESTED. My own Python port of HP's `HMAC.cs:69-100,121-320` (scratchpad `b2945w/py/port.py`) gives values equal to the committed literals, 12 of 12:
  - KA1 `zu5y5byOIchkjjDQAIPl42LN5fAppMppF3TkoxqSC0s=` and colon `OIjivXk+kgrfb5r8tAyyuUQT/dTMZ01rJfyZKjM1qJ4=` (= `SecurityFakes.cs:73,76` and V01 S01/S02/S06);
  - S03 `rTUSnj7L...`, S04 `PWWHKPDu...`, S05 `msXO+VQw...`, S07 `RuRjkMAI...`, S08 `4r8wLvZU...`, S09 `LnjX94qz...`, S10 `eUG+gcgb...`;
  - K01 `2atxYXxL...` and K11 `2qi9N/G4...`.
  
  That is the fourth independent source, after the drafter's port, the seat's HP-compiled harness and the seat's own run. Mutations of KA1 each give another value: GET `6+UBap4y...`, date +1 s `jdeOo+lj...`, body +1 byte `zPsL8QXV...`, path +`/` `FQZO5F1B...`. Each V01 row asserts accept against its literal. M1 and M2 turn V01 red in the logs.
- **Fixed-time compares.** Unchanged: `V:35` is the only compare on secret-derived bytes. The new code adds no compare. `HasXmlns` works on attacker text, not on a secret.
- **Replay and time.** Unchanged: `V:143`.
- **Keys never logged or printed.** `StoredSecret` (`V:237-251`) logs nothing and only zeroes. The new normaliser code never touches a key. The diff adds no Console, Debug, Trace or log call (diff read).
- **Normaliser equivalence.** Rule 1 adds only a refusal. The 56 X403 cases are unchanged in their expected payloads apart from N11's token (`T:59`). They are green at Step 3 (`logs/s3-class.log`, per STATUS) and in the hosted run.
- **Non-ASCII.** 0 on the 230 added lines (python-free `grep -P`, LC_ALL=C; a planted `\xc3\xbc` gives 1).
- **Seat ids and B-numbers.** At d39bb649, over `AG` and `AGT`: `git grep -i -c -e x403 -e x407 -e seat` prints nothing (rc 1), and `-P '\bB\d{3,4}[A-Z]?\b'` prints nothing (rc 1). Controls: on 57e677c7 the first grep prints `SecurityCoreTests.cs:21` and `SecurityFakes.cs:4` (= C6), and `-P '\bK1[0-4]\b'` at d39bb649 prints `SecurityCoreTests.cs:2`. Names (tuesday, wednesday, kam) and `PRIVATE KEY`: 0 (rc 1).
- **Rule 8.** `git grep -F -c 'Agents.Security' d39bb649 -- src ':(exclude)AG'` gives 0 (rc 1); the control without the exclude lists 7 files. On main 3ab03792, `Agents.Security` and `Oxpd1HmacVerifier` give 0 outside the lane (rc 1).

**(6) Mutants.** TESTED from `<lane>/logs/mb-M*.log`, `mt-M*.log`. Every build has `0 Warning(s) 0 Error(s)`, and every test run is `Total: 251, Errors: 0`. Each red is a real assertion, with 0 time-out, load or CS-error lines (grep -ci, per log):

| Mutant | Failed | Reds and assertion |
|---|---|---|
| M1 | 29 | `Assert.False/True/Equal() Failure` |
| M2 | 26 | `Assert.True/Equal()` |
| M3 | 4 | K03 `Assert.Equal()` |
| M4 | 1 | K04 `Assert.False()` |
| M5 | 1 | K05 `Assert.False()` |
| M6 | 1 | K06 `Assert.Equal()` |
| M7 | 1 | K11 `Assert.True()` |
| M8 | 9 | K12, all 9 rows, failing with the row name as the user message of the first `Assert.False(read, row)` (`T:391`; the Release stack line points at `T:388`, the call) |
| M9 | 1 | K13 `attribute took 1319 ms` from `Assert.True(watch.Elapsed < 1 s, ...)` at `T:420` |

Result: 9 of 9 killed. M9 is killed, not recorded as unkillable (see I-4).

**(7) Hosted proof by GET.** TESTED. Run 48272212826: `ci`, push, head_sha d39bb649, branch `b2919a/x403-oxpd1-security-core`, attempt 1, completed, success. Its four jobs (secret-scan, rules, windows, linux) are each attempt 1 and success. The check runs on the sha are one per job name. From the job logs (`gh api --allow-escape-sequences -X GET .../actions/jobs/<id>/logs`):
- linux: `total: 6049` x2, `succeeded: 6045`, `skipped: 4`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (48 files)`, `GUARD: clean (46 files; edition oxpd1)`.
- windows: `total: 6049` x2, `succeeded: 6028`, `skipped: 21`, `failed: 0`, `0 Warning(s)`, `0 Error(s)`, `GUARD: clean (49 files)`, `GUARD: clean (47 files; edition oxpd1)`.
- rules: `RULES: clean (1184 files)`, `Ran 162 tests`, `UNIT-TEST FLOOR: ran 162, floor 162`.
- secret-scan: `no leaks found` x3; the planted controls fired (`leaks found: 1`, `leaks found: 25`).

These equal the commission's expected values (6049 = 6037 + 12; 1184 + 0) and the STATUS.

**Main and the branch (commission line 4).** By GET at 20:4x:
- main is `3ab03792a5910d6c2497f4a7fd18379ebf4e8b90` (unmoved since the stamp);
- `compare/main...d39bb649`: ahead 2, behind 3, 10 files, merge base 898bfb32;
- `matching-refs/heads/b2919a`: exactly one ref, at d39bb649;
- open PRs on the branch: 0.

`compare/898bfb32...main` gives 3 commits: 4249bea3 (#277), 9aaa44ed (#278) and 3ab03792 (#279). Across their 55 files, 0 are under either Security folder. The control, the Action folders, gives 9. **None of main's 3 newer commits touches `AG` or `AGT`**, which agrees with X407's STATUS.

**Tuesday's rulings, judged.**
- Q1 (a), rename and then HP re-print: sound, and the values are reproduced independently here.
- Q2 (b), no rebase and no force: sound. The branch fast-forwarded (one parent 57e677c7), and the merge-ref numbers stay Tuesday's.
- Q3 (a), A8 as a LIMIT: acceptable because this module's walk is iterative. The remaining risk is .NET's own loader and writer, which is DERIVED safe and stated.
- Q4 (yes): costs no HP namespace (0 of 69). It adds the D1 row.
- The ITERATIVE walk rule: met.
- C3-C11 match what the lane did: C3 the own branch recorded, C4 0 PRs, C6 the control as printed, C7 the cells with K12-K14 added and M8/M9 expected labels MATCH, C8 the BOM half only, C9 the new KA1 governs, C11 N11 `<?probe note?>`.
- Frames 1-3 of S1 hold on my reading (see 4).

## TESTED / NOT TESTED
- TESTED: (1)-(7) above, plus the main-moved check and the rulings.
- NOT TESTED:
  - nothing run in .NET by me: IDENTITY, K13 timings and the A1-in-.NET line are the lane's measurements, read from its logs;
  - .NET `XmlDocument.Load`/`InnerXml` stack safety near 9,300 levels (Q3 a LIMIT);
  - I-2 (reasoned only);
  - CodeQL;
  - anything on a device.

## HOW
- Source from `git show d39bb649:<path>` and `git diff` in X407's clone, read-only verbs only.
- GitHub by `gh api -X GET` with the project GH_CONFIG_DIR.
- HP files by `unzip` into `/private/tmp/claude-501/s/298584148433/scratchpad/b2945w/`, read through `tr -d '\r'`.
- KA1 and the other rows from `python3 -I .../b2945w/py/port.py`.
- Mutant and identity evidence by grep on the lane's logs.
- No file was opened under `4_Credentials` or `3_Access_Keys` (GH_CONFIG_DIR was used only as an environment variable for gh).
- No write except this file.

GATE B2945-X407-W: GO WITH FINDINGS
