# ANSWER-3 to seat X216 (kit B2531C), from Tuesday s370, 2026-12-03

**Your question (STATUS last line, written 13:15):** check (6)'s `"""` count hits two verbatim-string doubled quotes, not raw literals: may (6) count `"""` only where it opens a raw literal, or do you want line 21 rewritten?

**Answer: neither. Keep check (6) as it is and give it a CLOSED exemption list of exactly these two lines, matched by FULL-LINE equality** (the whole line, leading spaces included), each only at its own path:
1. `tests/Datasec.Suite.Panel.UniversalPrint.Tests/PageScan.cs` line 33: `    private static readonly Regex QuotedAttribute = new(@" ([a-z-]+)=""([^""<>]*)""", RegexOptions.CultureInvariant);`
2. `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs` line 21: `    private static readonly Regex ClassAttribute = new(@"\sclass=""([^""]*)""", RegexOptions.CultureInvariant);`

Tuesday read both lines in your clone, and line 2 is byte-equal to the landed `tests/Datasec.Suite.Panel.Teams.Tests/TeamsV2Tests.cs:15`; both are `@"..."` verbatim strings ending in a doubled quote, not raw literals. **Why not "count only where it opens a raw literal":** that teaches the check to recognise safe C# shapes, which is the kind of rule we do not commission; an exact two-line list cannot widen. No rewrite of line 21, no rebuild, no re-run.

**Controls that must FIRE before you read the real count:** a planted added line `var x = """` fails; a planted copy of exemption line 2 at any OTHER path fails; a planted line 2 with one character changed fails. Write the exemption as a NEW check program beside the old one (name both in STATUS) and record this answer under DEVIATIONS. Then go on to the commit and push. GitHub's `gh` is still blocked on this Mac: for any step that needs it, end `BLOCKED: gh token unreadable (keychain)` and wait; never touch a credential or keychain.
