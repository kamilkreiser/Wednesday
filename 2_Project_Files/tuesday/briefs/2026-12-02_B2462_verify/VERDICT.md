# VERDICT B2462 (G2 re-check, MPS round 2, seat M183) at 9af7263f6fcda8ec7b388cc258fe9a545f61c663

Reviewer: Sonnet, read-only. Clocks by `date`: 14:53:29 AEDT first read, 14:54:41 last.
Both files fetched at both shas with `gh api -X GET` (raw) into `a/` (a2cb2fd3) and `b/` (9af7263f) beside this file.

## Q1 Is the diff only the two moves the kit describes? YES
FOUND: `wc -l`: QuoteEndpoints.cs 1840 vs 1840, QuotePersistenceTests.cs 277 vs 277. `sort a/F | cmp - sort b/F` prints SORTED-EQUAL for both files (multisets identical, so no line edited, added or removed). Control: `diff` of the same pair does show the moves.
- QuotePersistenceTests.cs (F1): `diff` is exactly the swap of two adjacent lines: base 102 clock advance (`AddMinutes(5)`), 103 warm-up `await Reads(...)`; head 102 warm-up `Reads`, 103 clock advance. Nothing else.
- QuoteEndpoints.cs (F2): `diff` is `1341a1342,1343` (adds `OutcomeUnchangedWords` line and `// END WORDS-PENDING B444` after line 1341) and `1352,1353d1353` (removes the same two lines from after the B2435 block). Two lines moved, text identical.
HOW: `sort`, `cmp`, `diff` over `a/` and `b/`.

## Q2 Does F1 re-arm the guard? YES
TESTED (not the whole solution; the seat's counts pair is RELAYED, not re-measured): filtered single-test run, `--filter "FullyQualifiedName~A_restart_keeps_quotes_versions_calculations_and_snapshots"`, Total 1 each time.
- Head, no fault: `Passed!  - Failed: 0, Passed: 1, Skipped: 0, Total: 1` (printed in my session; `green.log` holds only the earlier environment-refusal attempt, see Notes).
- Head + mK4 (`v.UpdatedAt = clock.GetUtcNow();` inserted after the line holding `isDraft: proposal.IsDraft);` in `GetProposal`, source line 915 of QuoteEndpoints.cs; the marker matched exactly one line, asserted by the script): RED, `Failed: 1, Passed: 0, Total: 1`. Assertion: `Assert.Equal() Failure: Dictionaries differ` at `QuotePersistenceTests.cs:124`, the line `Assert.Equal(before, after);`. Full output in `red.log`.
Positive control: the same plant is the one gate B2452 showed the round-1 head's test did NOT catch (B2452 VERDICT lines 66-69). Here the clock advance now follows the warm-up print, so a print that moved updatedAt shows in `after` but not in `before`.
NOT tested: other proposal side effects than updatedAt; the other four round-1 faults (Q8 of the kit says the gate does not re-run them); the whole solution.
Notes: TMPDIR was `<scratchpad>/tmpd`, `git -C` there fails (outside any work tree), as required. The app also refuses to start unless the work tree root is a git work tree with `.local/` ignored, so the tarball was extracted in the session scratchpad (outside the TUESDAY work tree, which first failed with a "must be inside TUESDAY/.local" refusal) and `git init` was run on it there (scratch repo, `.gitignore` holds `.local/`, line 17). `green.log` in this folder records those first environment refusals, not a verdict result. Toolchain `dotnet --version` printed 10.0.404 from the project's `.tools`. Restore offline with `-p:NuGetAudit=false`.

## Q3 F2 markers: PASS
`/usr/bin/grep -n -i 'WORDS-PENDING\|MaxReferenceLength'` at head: 1337 `// WORDS-PENDING B444` open; 1343 `// END WORDS-PENDING B444`; 1345 `// WORDS-PENDING B2435` open; 1350 `// END WORDS-PENDING B2435`; 1353 `private const int MaxReferenceLength = 100;`. Four marker lines; B444 closes (1343) before B2435 opens (1345); the constant (1353) is outside both; its two other hits (lines 403, 684) are uses. Positive control: both pairs of markers were found.

## Q4 Anything else changed? NO
No new file (compare was two files, per Tuesday's read); sorted multiset equal per file, so no added or removed string literal or `Assert.`. Counts: `Assert.` 40 vs 40, lines containing a double quote 213 vs 213 (QuoteEndpoints.cs).

## Findings
None.

Informational: F1's remedy was applied the first of the two ways B2452 offered (warm-up before the clock advance), and the three sibling warm-ups (`SourceLifecycleTests.Activate.cs:96`, `Rollback.cs:22`, `QuoteApiTests.Home.cs:367`) remain untouched by ruling (kit Q2).

GATE B2462: GO @ 9af7263
