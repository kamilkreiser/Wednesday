# B2930 DRAFTER REPORT: X403 fix round 1 (kit B2930A, seat X407). Datasec / OXPd_2 only

Drafter B2930, Wed 2026-12-09 about 18:20 AEDT. This is a fresh run; the earlier run died with its parent session and wrote nothing. Read-only: I wrote only this report and the kit. I ran no git write verb, no dotnet, no gh, no push and no message. My scratch (python, `-I`) is in `/private/tmp/claude-501/s/364665198871/scratchpad/b2930/` (`port.py`, `a1.py`, `overlap.py`, `files_*.txt`).
Kit: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2930A_SEAT-X407_oxpd1-security-core-fix1.md`. It is 10251 B, 44 lines and 0 non-ASCII bytes (python count). Its Stamp slots S1-S7 are unfilled, and its last line is `READ-WHOLE-BY-TUESDAY: ____`.
Read whole: the commission, VERDICT-X403-A, VERDICT-X403-W, kit B2919A with its Stamp, prep B2923, X403's STATUS, the kit X404 (for the form), and at 57e677c7 `Oxpd1SoapBodyNormaliser.cs`, `SecurityCoreTests.cs`, `SecurityFakes.cs` 55-111 and the README (by `git show` in `<project>/.tools/b2919a-x403/clone`). I also read the harness `Program.cs`, `Norm.cs` and `port/ka.py` in X403's lane, and `HMAC.cs` 60-320.
Marks: MEASURED (the instrument is named), DERIVED, RELAYED.

## 1. A1 reproduced (python copy; MEASURED in python, DERIVED for .NET)
- `a1.py` is a copy of HP's four regexes, the C0/C1 filter, the white-space collapse, the between-tags rule and Trim (`SoapMessageInspector.cs:15-21,69-84`; our `N:20-26,84-97`). It runs on InnerXml strings:
  - `inject-element` (`<ActionTriggered> xmlns="<agentId>EVIL</agentId>"<agentId>a</agentId></ActionTriggered>`) normalises equal to KA1's payload: **True**.
  - `text-suffix` also gives **True**.
  - minidom confirms the inject body is well-formed and that its first `agentId` reads `EVIL`.
- DERIVED, as in lane A: .NET `InnerXml` writes a text `"` raw. This was not run in .NET. Step 2's K12 cell is the first .NET measurement.
- **The ruled refusal, simulated** (minidom walk over text, CDATA, comment, PI target and data, and every attribute value; `'xmlns' in value.lower()`):
  - Refused: inject-element, inject-escaped-text, comment, cdata, pi, attr-value, upper-case, charref `&#120;mlns`.
  - Not refused: the K02 control (KA1), N01 (a real default declaration), N02 (a prefixed declaration), N04 (a comment), N11 (a PI).
  - So the rule refuses A1 and leaves every accepted row as it was.
- Why the substring test covers the attack (DERIVED):
  - The regex needs whitespace, then `xmlns`, then `:` or `=`.
  - In InnerXml such a run can only begin inside a real declaration, a text node, CDATA, a comment or a PI. An element or attribute name is preceded by `<` or by a name prefix.
  - An attribute value's `"` is written `&quot;`, so a value cannot close a match. The ruling refuses values anyway.
  - Character references are resolved in the DOM, so the check sees them.
  - Adjacent text nodes merge on load. No DTD means no other entities.

## 2. New literals for Rule 3 / Q1 (a) (DERIVED by my own port; MEASURED that the port reproduces the old values)
`port.py` is written from `HMAC.cs` (`:69-100`, `:258-320`). On the OLD tokens it reproduces all 11 committed values, 11 of 11: KA1, colon, S03, S04, S05, S07, S08, S09, S10, K01 by client id, and K11 ordinal. That makes it the third independent port to agree with HP's harness. NEW tokens: secret `probe-not-a-secret-0001` / `-0002`, client `probe-client-0001`, path `/oxpd1/agents/probe`, S07 `/oxpd1/agents/a%20probe`.

| Row | New value |
|---|---|
| KA1 (S01) | `zu5y5byOIchkjjDQAIPl42LN5fAppMppF3TkoxqSC0s=` |
| KA1 colon (S02, and S06, whose payload is the same) | `OIjivXk+kgrfb5r8tAyyuUQT/dTMZ01rJfyZKjM1qJ4=` |
| S03 | `rTUSnj7LMZJA5eZgTfeG/raugdWPHmAn/HDaPpgrCpY=` |
| S04 | `PWWHKPDuW3HtbXBcob48rCmbVF4xF1oelxlevlNYvfg=` |
| S05 | `msXO+VQwu/H0mLV6MnQ9xBRrMOIRgKbkAb1uI/rMJ08=` |
| S07 | `RuRjkMAIgq2oou/snJHSPo/mtC/zK1q+NixMzbd+rw4=` |
| S08 | `4r8wLvZUqCXlBfA4Dip3/IcuVfC/DJU6a2pB3uXl9Hg=` |
| S09 | `LnjX94qzFZ++Xy0mh0FDXM9NuoYH441MXfePkH3c2n8=` |
| S10 | `eUG+gcgbks3OyylMieLR7CQWkcl8S3KstI1MfQlSFgk=` |
| K01 by client id | `2atxYXxLhRVwDVvYJMln81Mhue7D6UkrHI3U049GzMI=` |
| K11 ordinal (port only, as before) | `2qi9N/G4t5OAHKYGGHE/88ImpZplrkq4ZRckByMMtMY=` |

The seat's HP-compiled harness wins for HP's rows. A KA1 mismatch is a STOP (kit Step 4).
Scope of the rename (MEASURED by `git grep` at 57e677c7):
- `x403` is on 23 lines: 19 in `SecurityCoreTests.cs` and 4 in `SecurityFakes.cs`. `seat` is on 2 lines (`:11`, `:350`).
- B-numbers 0, tuesday or wednesday 0, `src` 0.
- Of the V02 expected payloads, only N11's (the PI) holds the token. N01, N02 and N09 lose theirs in normalisation.

## 3. NonBacktracking support (Rule 2) (read from docs)
- Source: https://learn.microsoft.com/en-us/dotnet/standard/base-types/regular-expression-options#nonbacktracking-mode (fetched 18:1x; page updated 2026-07-08).
  - Unsupported: atomic groups, backreferences, balancing groups, conditionals, lookarounds and `\G`. It also cannot be combined with RightToLeft, ECMAScript or AnyNewLine.
  - Captures are supported. The one documented capture difference is for "a capture group in a loop", where only the final capture is kept.
- The local ref doc `<project>/.tools/dotnet/packs/Microsoft.NETCore.App.Ref/10.0.15/ref/net10.0/System.Text.RegularExpressions.xml:1675` has only the summary ("guarantees linear-time processing").
- `\s+xmlns(?::\w+)?="[^"]*"` has no capture group (the optional group is non-capturing), and `<(\w+)([^>]*)\s*/>` has two groups, neither in a loop. **Both are supported.**
- The docs do not promise that the split between `\w+` and `[^>]*` matches the backtracking engine's. That split decides the closing tag in `N:85`. So identity is the seat's to MEASURE (kit Step 3, a both-options console; N03's `<agentId/>` and `<empty a="1" />` would show a different split). No Question was needed. The W2 fallback `<(\w+)([^>]*)/>` plus TrimEnd is noted, not used.
- A3 indication (Python `re`, not .NET): k = 4000, 8000, 16000, 32000 spaces take 0.017, 0.066, 0.258 and 1.040 s for the namespace regex (self-closing about the same). That is ×4 for each doubling, so quadratic.
- The K13 envelope is 60108 characters, under the 65536 cap. A whitespace-only text node is dropped on load (`PreserveWhitespace = false`), so K13 puts the run between `a` and `b`, and in an attribute value. Python gives the expected payloads `<A>a b</A>` and `<A v=" "><b></b></A>`.
- **A8:** `XmlReaderSettings` has NO depth property. MEASURED: `System.Xml.ReaderWriter.xml` P: members listed, `MaxDepth` 0; control `JsonReaderOptions.MaxDepth` 1. So the kit's default is a LIMIT line (Q3 a). Q3 (b) puts the check in Rule 1's walk, the way `Oxpd1AuthenticationAgent.cs:278` uses a separate scan pass.

## 4. Per-item disposition (ruling item 5)
| Item | Disposition |
|---|---|
| W3 (D3 IssueResponseKey, Forget) | No action in the kit. Tuesday's ruling, open in records. |
| W3 (secret 8-128 bytes) | LIMIT line. |
| I1 (the kit cites `EnhancedSecurityProvider.cs:267`, which does not exist) | Records note only (STATUS FOR RECORDS). |
| I2 (M2 killed by K02's control) | No action: it is a real assertion. |
| I3/A9 (a) buffer outside 8-128 bytes not zeroed | Fix in the kit, by code read. |
| I3/A9 (b) `Shape` regex timeout escapes | LIMIT line: unreachable at 1024 characters. |
| I3 (c) public `Secret` property | Note for L13/L14. |
| I4 (attribute-value reader difference missing from README) | LIMIT line. |
| A10/W4 | Rule 3. |
| A11 | Same as W3/D3. |
| A2, A4, A5, A6, W1 | LIMITs. |
| A7 | Corrected sentence plus the K14 cell. |

## 5. Overlap by program (`overlap.py`, fnmatch both ways; MEASURED 18:1x)
X407 owns `AG/Security/*` and `AGT/Security/*`. Result: **0 against every lane.**

| Lane | Source of the file list | Overlap |
|---|---|---|
| X404 kit globs | `AG/Action/**`, `SV/Oxpd1/Action*`, `AT/Action/**`, `ServerHost.cs`, `AgentRouteCellTests.cs`, `Oxpd1ActionRouteCellTests.cs` | False |
| X404 branch `ee87272d` | 13 files, `git diff --name-status` in its clone | False |
| X401 kit (`contracts/oxpd1/hp/**`, `inputs.sha256`, CR, AR, LR) | kit | False |
| X401 branch `18b63508` | 39 files | False |
| X399 kit | kit | False |
| X399 branch `731943b2` | 3 files | False |
| X402 kit | kit (no lane folder: `.tools/b2910a*` absent) | False |

Controls:
- A planted `AG/Security/Plant.cs` added to X404's list: True.
- Each lane's list against itself: True.

## 6. State at drafting
- `<project>/.tools/b2930a-x407` is absent (`ls` rc 1). `x407` names in `<briefs>`: 0 (control `x404`: 3).
- The five `<src>` sha256 values equal X403K's S6 (shasum 18:19:25).
- Main: RELAYED from X404's STATUS. It moved to `4249bea3258e4b7977f6f332570aec6551f69f3a` (PR 277), with that main's rules job at `RULES: clean (1175 files)` and its hosted total not yet read. I made no GET. So Q2 (a) applies: under it, `--rules` = 1175 + 10 = 1185.

## OPEN QUESTIONS FOR TUESDAY
1. **Rulings 1 and 3 collide (kit Q1).** Ruling 1 says the KA1 and V02 rows "still pass unchanged". Ruling 3 says 0 `x403` after. But the token is inside the signed secret and path of every V01 literal, KA1, K01 and K11, and in N11's expected output.
   - Default (a): Step 3 first proves byte-identity on the UNCHANGED rows. Step 4 then renames, with HP's harness re-printing the values, checked against section 2.
   - (b): keep the HP-row tokens.
2. **Q2 (a) needs a lease-protected force push.** Rebasing 57e677c7 onto the moved main rewrites the branch. "Push the same branch name" then means `--force-with-lease` against 57e677c7. Earlier kits pushed with no force. The alternative is (b), a fast-forward push on top of 57e677c7 with no rebase.
3. Q3 (A8: a LIMIT line, or a depth check inside the walk) and Q4 (are declaration values checked?) have the defaults stated in the kit.
4. The commission lists `AgentRouteCellTests.cs` among X404's paths. X404 owns it through its ANSWER-1 (A03's set). It is included above.

DRAFTER B2930: DONE
