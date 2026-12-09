# VERDICT B2926, seat X403, lane W (whole lane). G2 round 1, FULL tier

Reader: lane W, Wed 2026-12-09 about 18:05 AEDT. Read-only. Head `57e677c7c26f1f3c1bbb5f1ef2577ed69f74065b` on `b2919a/x403-oxpd1-security-core`, judged against main `898bfb32fb0c1826d6925f38e12840791fc4ccec`.

Instruments: `git show` and `git diff` in the seat's clone (read-only verbs only). `gh api -X GET` (project GH_CONFIG_DIR) for compare, runs, jobs and job logs (`--allow-escape-sequences`). `unzip -p` from the zip into my own scratchpad, read through `tr -d '\r'`. One throwaway python3 port of HP's `HMAC.cs` in my scratchpad, for (2) only. I read in full: the kit with its Stamp, the B2923 prep, the STATUS, all 10 files of the diff, `HMAC.cs`, `CoreWCFDispatchMessageInspector.cs:40-206`, `SoapMessageInspector.cs`, `ResponseSignature.cs`, and `security.xsd` lines 28-36, 60-90 and 105-118. No build, no test run, no write except this file.

Abbreviations: `V` = `src/Datasec.Suite.Adapters.Oxpd1.Agents/Security/Oxpd1HmacVerifier.cs`, `H` = `.../Security/Oxpd1HmacSignature.cs`, `N` = `.../Security/Oxpd1SoapBodyNormaliser.cs`, `R` = `.../Security/Oxpd1ResponseSigner.cs`, `C` = `.../Security/Oxpd1SecurityCredentials.cs`, `RM` = `.../Security/README.md`, `T` = `tests/.../Security/SecurityCoreTests.cs`, `F` = `tests/.../Security/SecurityFakes.cs`.

## Answers to questions (1) to (9)

**(1) The kit's rules, and nothing outside the owned paths.** TESTED. Compare by GET: ahead 1, behind 0, 10 files. `git diff --name-status --no-renames 898bfb32 57e677c7`: 10 `A` lines, 8 in `AG/Security/` and 2 in `AGT/Security/`. No `M`, no csproj, lock or slnx file. Main by GET is still 898bfb32.
- Rule 2 holds at `N:34-74`: the signature is as written; the reader settings are at `:37-43`; the root, namespace and exactly one Body child at `:53-64`; the five steps run in HP's order at `:84-97`, compared line by line with `SoapMessageInspector.cs:69-84`; on XmlException or a regex time-out it returns false.
- Rule 3 holds at `V:111-192`. The record is the B2923 section 4 line verbatim, with its ToString fixed at `V:14-24`.
- Rule 4 holds at `H:57-58` and `H:87` (ordinal sorts) and `H:118-141` (the white space rule, equal to `HMAC.cs:69-100`).
- Rule 5 holds at `V:93-97`: one `Compute` and one `comparer.Equal` on every path that returns.
- Rule 6 holds after the F2 correction: `R:59-70` returns raw bytes, and `R:32` sets the 2048-bit floor.
- Rule 7: see W3 below.
- Rule 8: my own `git grep -F -c 'Agents.Security' 57e677c7 -- src ':(exclude)…/Security'` printed nothing (rc 1). The control without the exclude gave 7 files.
- Rule 9: added lines with `PRIVATE KEY` = 0; added `.pem`, `.key` or `.pfx` files = 0.
- "Nothing more" does not hold exactly. The declared extras are W3 (Minor).

**(2) HMAC known answer.** TESTED. I wrote my own python port of `HMAC.cs:69-100, 258-320`, the third port after B2919 and B2923, and the seat's HP-compiled harness also exists. It reproduces KA1 `sWQ33oEkg1LLcxqj7qiGogkTT9O58t0ORYo1XghkjBc=` and the colon form `bkuMOp35…noo=`. It also reproduces all 10 V01 literals (S01-S10, `T:19-28`), the K11 ordinal literal `mHvy58aV…x4c=` and the K01 client-id-as-secret literal `UDeQUBsR…g4A=`.
- The canonical string matches HP at each point: header-line order (S03, S08 have 2 and 3 headers), host from the `host` header line, path as escaped on the wire, query sorted, date verbatim with an 8-character day key, and the body digest omitted when the payload is empty.
- The host comes from the header, not from the record: `F:94` fixes the record's `Host` to `lab.example.test`, while S07 signs `host: lab.example.test:8443`. A mutation that read `request.Host` would turn S07 red.
- S07 also carries `%20`, so unescaping the path would turn it red.
- Changing one field of KA1 in my port changes every value: method GET `PGRRFy4G…`, path `/…/x403-probe/` `ON2xUFcf…`, host port `Sz6+PNKP…`, query `?` `IEYmdkuX…`, digest dropped `wbmr0t5C…`, date +1 s `F201FQjr…`. So V01 S01 (`T:19`, `Assert.True`) fails for any change to the canonical string. M1 and M2 turned V01 rows red in the lane's logs.

**(3) Compares and Base64.** TESTED (source read plus a grep).
- The only compare on secret-derived bytes is `CryptographicOperations.FixedTimeEquals` at `V:35`, called once at `V:96`.
- `git grep -E '==|Equals\(|SequenceEqual'` over `Security/` finds only length checks, the scheme compare at `V:127` (public text), and the round-trip compare of the presented signature at `V:224` (attacker text, not secret-derived). There is no `SequenceEqual`.
- Base64 is accepted in its canonical form only (`V:215-231`): exactly 44 characters, `=` at index 43, alphabet checked, decoded to 32 bytes, then re-encoded and compared ordinally, which rejects non-zero trailing bits.
- K06 (`T:159-197`) checks the source text and counts one comparison per call over six cases.

**(4) Replay and time.** TESTED (cells and source).
- Window: `V:143` checks `|now - date| <= 300 s` with the clock injected. K03 covers ±300 accepted and ±301 refused, in both date forms. A future date beyond 300 s is refused (K03 rows with offset -301).
- No date: refused (`V:119-124`, K07 no-date). A duplicate date: refused, because `One` requires exactly one line (`V:195-199`, K07 two-date).
- Both date forms are signed verbatim, so neither form can be turned into the other (the date is in the string to sign, `H:92-94`).
- Replay inside the 300 s window is possible (Q5 a). It is stated as a LIMIT at `RM:49` and in the STATUS SECURITY section.

**(5) Keys.** TESTED (source; K08, K10).
- Secrets cross only `IOxpd1SecurityKeyStore`. Buffers are zeroed after use (`V:98-101`, `H:36,110`, `C:62,70,97`, `R:49`).
- No logging: no log, Console, Debug or Trace text in `Security/`. The exception texts at `R:25,34,40,63` carry no value.
- ToString is fixed on every type: `V:23,108`, `R:76`, `C:26,102`. `Oxpd1SignedRequest` overrides the record's ToString, so no members are printed.
- `Issue` gives 22 and 32 base64url characters, inside `security.xsd:82` (8-32 characters; I checked the xsd line in the jar).
- RSA: `SignData(…, SHA256, Pkcs1)` at `R:66`. The floor is 2048 bits at `R:32`, and the key must be a whole PKCS#8 key. `Sign` returns raw bytes. `PublicKeyPem` uses `ExportSubjectPublicKeyInfoPem` and starts `-----BEGIN PUBLIC KEY-----` (K08).
- PKCS#1 v1.5 is confirmed by HP's own example: `ExampleAgentServices/DotNetFramework/AgentServicesExample/ExampleSoapServiceMessageInspectorProvider.cs:87` signs and `ExampleSoapClientMessageInspectorProvider.cs:81` verifies, both with `RSASignaturePadding.Pkcs1`. See I1 for the kit's wrong citation.

**(6) The SOAP body normaliser.** PARTLY TESTED (V02 rows, K09, source). What is signed is the UTF-8 of the root Envelope's one Body child's InnerXml, after HP's steps.
- Parsing is safe: DTD prohibited, no resolver, no entity expansion, 65536 characters at most (`N:37-43`). K09 covers dtd, no-body, two-bodies, not-envelope, other namespace and not-xml.
- There is no explicit depth bound. 65536 characters caps the depth at about 9k levels. I did NOT TEST whether that is stack-safe.
- Two different bodies can normalise equal, so a signature transfers. This is HP's algorithm, so it is needed for compatibility, but it is not stated: see W1.
- Bodies that do NOT normalise equal: changed attribute order, CDATA against escaped text, and comments (kept).
- BOM: the payload is the Body only, so an envelope with a BOM and one without sign alike. That is harmless.

**(7) Mutants.** TESTED (lane `logs/mb-M1..7.log`, `logs/mt-M1..7.log`).
- Every mutant build has `0 Error(s)`, and each test run is Total 239.
- Each red is a real xUnit assertion failure, with no time-out, load or compile failure:
  - M1: K01 `T:78` `Assert.False` Actual True (plus 19 others).
  - M2: K02 `T:99` `Assert.True` (see I2), plus V01.
  - M3: four K03 rows, `Assert.Equal`.
  - M4: K04 `Assert.False`.
  - M5: K05 `Assert.False`.
  - M6: K06 `T:164` source count, Expected 1 Actual 0.
  - M7: K11 `Assert.True`.
- 7 of 7 killed.

**(8) Hosted proof by GET on this head.** TESTED. Run 48245912082 (`ci`, push, head_sha 57e677c7, attempt 1, success). Jobs: secret-scan, linux, rules and windows all succeeded. From the job logs:
- linux: `total: 6037` ×2, `failed: 0`, `0 Warning(s)`, `0 Error(s)`.
- windows: `total: 6037` ×2, `failed: 0`, `0 Warning(s)`, `0 Error(s)`.
- rules: `RULES: clean (1184 files)`, `Ran 162 tests`, UNIT-TEST FLOOR line present.
- secret-scan: `no leaks found` ×3.

These equal the STATUS figures. 5981 + 56 = 6037 and 1174 + 10 = 1184, as F1 requires.

**(9) Text hygiene.** TESTED (`git diff`, python byte scan, case-insensitive grep, with `Envelope` = 74 as a control).
- Non-ASCII in added lines: 0. Real keys: 0. B-numbers: 0.
- Tuesday, Wednesday and personal names: 0.
- The seat id `x403` appears on 23 added lines, and "seat" twice: see W4.
- The README matches the behaviour I read (`RM:15-63`), except for the omissions in W1 and I4.

## FOUND

- **W1 (Minor). Signature transfer is possible and not stated as a LIMIT.** Places: `N:84-97` and `N:60-66`, `RM:47-63`. Instruments: source read; the V02 N07 row `T:54` (HP-measured: `a\tb\r\nc` becomes `abc`); N01 and N02 (namespace declarations dropped).
  - One signature covers more than one envelope. The following can be changed without breaking it:
    - the whole SOAP Header, including WS-Addressing Action, To and MessageID;
    - the SOAP version (a 1.2 envelope can be re-wrapped as 1.1, and the payload is the same);
    - the Body element's own attributes;
    - every namespace URI and declaration inside the Body;
    - the length of white-space runs in text;
    - C0 and C1 control characters (tab, LF, CR, U+0080-U+009F) inserted anywhere in text, because `char.IsControl` removes them before hashing.
  - For example, a signed `<agentId>10</agentId>` still verifies as `<agentId>1&#9;0</agentId>`.
  - The code is correct for HP compatibility. The gap is that `RM` Limits and the STATUS do not name these classes, and L13 must neither dispatch on nor trust any part outside them (SOAP Action, Content-Type `action=`, the Header).
  - Fix: add a README LIMIT line now. In L13: refuse a body whose text holds control characters, and dispatch on the path and the Body only.
  - Status: DERIVED from the code and HP's measured N07 row; no cell exercises a transfer.

- **W2 (Minor). Regex CPU cost before authentication.** Places: `N:20,22` with `Bound` at `N:18`, reached from `V:179`.
  - The normaliser runs before the store read and the HMAC. Its input needs only a well-formed authorization value and a fresh date, which any caller can make without a key.
  - `SelfClosing` `<(\w+)([^>]*)\s*/>` backtracks with quadratic cost over a long run of spaces inside an attribute value of a non-empty element. Up to 65536 characters fit, and InnerXml keeps those spaces.
  - Each scan is bounded by the 2 s time-out, which then gives false. So one unauthenticated request can cost up to about 2 s of CPU per pattern scan. HP's own copy has no bound at all.
  - Fix (L13 or a later lane): either `RegexOptions.NonBacktracking`, or the equivalent `<(\w+)([^>]*)/>` followed by TrimEnd on group 2. Prove it equal on the V02 rows. Keep the route's body cap.
  - Status: DERIVED, NOT TESTED. The commission allows a computation only for (2), so I timed nothing.

- **W3 (Minor, declared). Rule 7 and "nothing more".**
  - D3: the response key is made by a separate `IssueResponseKey()` (`C:87-99`), not inside `Issue()`. The reason given is sound: one key per server.
  - `Forget()` was added (`C:77-81`).
  - The stored-secret length check is 8-128 bytes (`V:52,234-237`), against `security.xsd:82`'s 8-32 characters. D4 explains this as room for multi-byte UTF-8, but it also lets a 33-128 byte ASCII secret through.
  - Each is declared in the STATUS DEVIATIONS section. X404 and L13 code against Rule 7's names, so Tuesday needs to rule on D3 before L13's stamp. The STATUS itself lists it as "Open: D3".
  - Status: TESTED by reading the source and K10.

- **W4 (Minor). Seat identity in repository text.**
  - The `x403` string appears on 23 added lines: the secrets `x403-not-a-secret-000N`, `x403-client-0001`, `urn:x403:probe`, the path `/oxpd1/agents/x403-probe`, and the PI `x403 probe`. The secret form and the KA1 path are mandated by kit Rule 9 and Step 2, so those were the kit's choice. `x403-client-0001`, `urn:x403:*` and the PI were not mandated.
  - "this seat's" appears in comments at `T:11` and `T:350`. That is the seat's own wording.
  - Fix: reword the two comments to "a scratch harness" and "an independent port". Keep the literals, because the KA1 values depend on them.
  - Status: TESTED by grep.

- **I1 (Info). A kit citation that does not exist.** The kit WHY cites "HP demo `EnhancedSecurityProvider.cs:267`". No file of that name is in the zip (`unzip -l | grep -c` = 0, against a control of 1 for `HMAC.cs`). The stamp did not correct it, and the seat recorded the claim as RELAYED (its D8). The claim is still true, by the HP example files named in (5).

- **I2 (Info). M2's kill.** M2 was killed by K02's control acceptance (`T:99`), not by its refusal assertion (`T:97`). It is still a real assertion. M6 is killed by a source-text count, which is how the kit specifies K06.

- **I3 (Info). Small edge cases.**
  - When the store returns a secret outside 8-128 bytes, that buffer is not zeroed (`V:234-237`).
  - A `RegexMatchTimeoutException` from `Shape` (1 s, `V:54-57`) is not caught in `TryRead`, so it would propagate instead of returning false. With a 1024-character cap this is practically unreachable.
  - `IssuedOxpd1SecurityCredential.Secret` is a public property, so a JSON logger in L13 would serialise it. This is a note for L13.

- **I4 (Info). README omission.** The README does not carry the attribute-value reader difference (XmlReader against `XmlDocument.LoadXml`) that the STATUS SECURITY section states. Its effect is to refuse closed, not to accept wrongly.

## TESTED / NOT TESTED

- TESTED: (1), (2), (3), (4), (5), (7), (8), (9). The KA1 and V01 values were reproduced by my own independent python port, with one-field changes checked.
- NOT TESTED:
  - W2's CPU cost (not timed).
  - Stack safety of a Body near maximum depth.
  - Envelopes with a BOM or a mismatched `encoding=` declaration (no cell exists; the STATUS lists this as NOT RUN).
  - The attribute tab/CR/LF row.
  - CodeQL.
  - Anything on a device.

## HOW

Read whole, with line numbers, from `git show 57e677c7:<path>` in the seat's clone. HP sources and the xsd were taken with `unzip -p` into my scratchpad (the xsd from inside the jar) and compared line by line. The HMAC was checked with `python3 -I` on a fresh port in my scratchpad. Hosted figures come from `gh api --allow-escape-sequences -X GET …/actions/jobs/<id>/logs`, counted with `grep -o -i -E`. Mutant logs were read with grep for the `[FAIL]` and `Assert` lines. None of the findings is a Blocker or a Major. All four Minors can be handled in the README or the next lane, and none lets a request through without the key.

GATE B2926-X403-W: GO WITH FINDINGS
