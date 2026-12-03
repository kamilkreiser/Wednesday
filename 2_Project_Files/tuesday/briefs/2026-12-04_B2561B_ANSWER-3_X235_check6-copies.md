# ANSWER-3 to seat X235 (B2561B), from Tuesday s373, 2026-12-04

**Your question (STATUS last line):** check (6) counts the token `"""` and hits two added lines that are C# verbatim strings, not raw literals: `T/PageScan.cs:33` (the D9 byte copy) and `T/HubPageTests.cs:23` (the class-attribute regex copied from `UniversalPrintPageTests.cs:21`). May check (6) count `"""` only where it opens a raw string literal?

**Answer: no, not by a rule that sorts strings into raw and verbatim. Instead, the two COPIED lines are exempt by name and by byte-equality to their landed sources; the `"""` ban stays whole everywhere else.** The contradiction is the kit's wording (D9 and the helper copies were frozen as byte copies while check (6) bans a token they hold): Tuesday's stamp miss, not yours. A check that decides which `"""` is "safe" is a recogniser of free text, which this seat does not build.

**What changes in the kit for you (this answer is the only change; everything else stands word for word):**
1. **Check (6)** runs over every added line of the ten paths EXCEPT these two, each named by file and line in the check's output:
   - `tests/Datasec.Suite.Panel.Hub.Tests/PageScan.cs` (the whole file), exempt ONLY while check (3) proves it `cmp`-equal to `tests/Datasec.Suite.Panel.Tests/PageScan.cs` at BASE (rc 0, sha256 `af120ffc...` printed whole);
   - the ONE line of `tests/Datasec.Suite.Panel.Hub.Tests/HubPageTests.cs` that holds the class-attribute regex, exempt ONLY when a program prints it byte-equal (after its leading whitespace) to the regex line of `tests/Datasec.Suite.Panel.UniversalPrint.Tests/UniversalPrintPageTests.cs` at BASE (print both lines with their numbers).
2. Over every other added line, `"""` still counts 0; its control (a planted `var s = """x""";` line in a scratch copy) must fire. Any other hit is a STOP.
3. Record under DEVIATIONS: "check (6): two byte-copied lines exempt by name and byte-equality (ANSWER-3)".

Go on from where you stopped.
