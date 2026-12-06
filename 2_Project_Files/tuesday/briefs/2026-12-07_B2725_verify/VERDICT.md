# VERDICT B2725: G2 gate over X311 (branch) and X312 (matrix), round 1 of 2

Read-only reviewer, claude-opus-5-5, 2026-12-07, 06:40 to about 06:47 AEDT (`date`). Evidence files are beside this one. Scratch: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s458/g2725/` (git-ignored). No write was made in any project folder. GitHub was read by `gh api -X GET` only. No .NET was run.

| Part | Blocker | Major | Minor | Info |
|---|---|---|---|---|
| 1, X311 | 0 | 0 | 0 | 4 |
| 2, X312 | 0 | 0 | 0 | 3 |

## PART 1, X311, head `0cf2a7385c75a41e7ed25eba35d44fad3a759d94`

**State, re-measured.** Main is still `89f9a3b5`. The branch ref is the head, ahead 2 and behind 0, with one parent per commit. `diff -rq` of the two tarballs (1135 files each) lists only the two owned files, +7 -4 and +6 -0. My scratch copy of the head has git tree `d5a30d14`, equal to the commit's tree on GitHub. Open pull requests: 0.

**Right base: yes.** `test_release_followups.py` at BASE hashes to `e069c286...`, the ANSWER-1 value, not the kit's `cf5f2db9...`. At the head it is `dc22a206...` and the README is `15132eb3...`, both as the kit predicted.

**The G2 brief's questions**
1. **Does the row reach its count through the job reader's own key rule? Yes.** A line trace of `plain_jobs` on `windows":` returns the empty set at line 170, with `check_spellings` `[]` and `check_plain` `[]`. Controls: the plain workflow returns at 187 with 4 jobs, a quoted key at 143 (R6), the tab row at 140 (WORKFLOW_TEXT). See `part1_trace.txt`.
2. **Mutants, whole suite each** (`part1_tests.txt`):
   - Trailing double quote only: survives at BASE; at the head red at the new row alone, `0 != 1`.
   - Both quotes: red at BOTH quote rows, `0 != 1` twice.
   - The new row's key quoted: red at the R6 pin, `True != False`.
   - Mine: trailing single quote only is red at the single-quote row alone; any one trailing character is red at both rows; a comment after the key is red at its own row. Leading quote only survives and is equivalent, as the kit says. A dot in the character class survives (P1-I3).
3. **Is every docstring sentence true? Yes.** Over K08, K14, K24 and K25 the spelling check refuses 0, 0, 0 and 2 rows, and the two are the quoted-key rows. The tab row passes the spelling check, fails the byte rule, and returns at WORKFLOW_TEXT before the tail rule. Both rows of a key followed by a quote are accepted by R6 and pin JOB_KEY.
4. **Is every README clause true of the code, no wider and no narrower? Yes:**

| Clause | Code at the head |
|---|---|
| written as a double | `double.Parse` `SharePointRoutes.cs:507`; `WriteNumber(Name, _number)` `ColumnValue.cs:100` |
| up to 30 digits; may be stored rounded while the scan succeeds | the pattern at `:537` is 15 digits, a point, 15 digits. The same pattern in Python admits `123456789012345.123456789012345`, whose double prints `123456789012345.12` (`part1_readme.txt`) |
| a date before 1900 is taken; the column's own bound is UNMEASURED | `TryParseExact` `:516` has no lower bound; the summary says "not measured" |
| the column's own minimum, maximum, decimal places and text maximum are not read | `ReadColumnShape` in `SharePointBrowser.cs` reads only the name, display name, readOnly, group and which facet is present, nothing inside a facet |
| a refused value fails the write after the upload; the file stays; 502 | `ScanRoutes.cs:205` uploads, `:209` writes, `:119`-`:123` answers 502. Nothing on that path deletes the stored file. Cell SP06 (`fields403`, `fields500`) asserts the stored bytes and the 502 (read here, run only on the hosted legs) |

   The bullet agrees with the value-forms bullet above it and with the Server README ("any failure is `502`").
5. **`test_oxpd1_edition.py` and `ci.yml` byte-equal to BASE: yes** (`7fb9f0f8...`, `d4c54353...`).

**Suites.** Local: `Ran 162`, `OK` at BASE and at the head; `RULES: clean (1135 files)` at the head. Hosted run 47691956598, attempt 1, success, with its logs re-read (`part1_hosted.txt`): total 5301 twice on each .NET leg, failed 0, skipped 4 and 21, guards 48/46 and 49/47, 162 tests at floor 162, no leaks found 3 times. The seat's STATUS agrees with every number I re-ran.

**Findings**
- **P1-I1 (Info): CodeQL has not run on this head.** FOUND: only secret-scan, rules, linux and windows exist. TESTED: the check-runs list. NOT TESTED: CodeQL. HOW: GET `commits/<head>/check-runs`. Read it on the pull request before landing.
- **P1-I2 (Info): the README does not say that later files of the same scan are not stored after a refused value.** FOUND: the throw at `ScanRoutes.cs:209` leaves the loop in `EachFileAsync`. The code's summary does not name this either; the kit left it out on purpose (Q-C5) and the seat listed it. TESTED: by reading. NOT TESTED: no cell with two files was run. HOW: `ScanRoutes.cs:205`-`:265`. A candidate record, not a defect of this change.
- **P1-I3 (Info): a JOB_KEY mutant that also takes a dot in the name survives.** FOUND: `[A-Za-z0-9_.-]+` leaves the suite green, and `  win.dows:` passes R6 and is refused only by JOB_KEY (line 170). It is older than this change and outside item 386; the docstring claims only "takes no quote after the key". TESTED: whole suite at the head. NOT TESTED: at BASE, the two-space indent, and whether GitHub accepts such a job name. HOW: `own.json`, row `gClassDot`.
- **P1-I4 (Info): the kit's BASE hash was stale.** FOUND: as above; corrected by ANSWER-1, and the seat stopped correctly. TESTED: `shasum` of the GET tarball's file. NOT TESTED: which older commit holds `cf5f2db9` (the seat's trace, relayed). HOW: `shasum -a 256`. Nothing in the branch depends on it.

## PART 2, X312, the matrix, sha256 `c57d7ea0d2a718294d9acfb4a7299b06e718d9c6624b79d2359116fc8bab6d99`

**Answers** (`part2_matrix.txt`)
1. **Do the live changes equal the diff and nothing else? Yes.** The diff of `.pre-1207` (`2838dc15...`, the pin) against the live file is byte-equal to `write.diff`. Only lines 14 and 258 changed and two lines were appended. Line 14 keeps its old text as a prefix. In DR-12 only the proposed-resolution cell differs, also with its old text as a prefix.
2. **Is each sentence true? Yes.**
   - C-143 answer 8: "not built until you rule on the server-console design choice; read-only if approved". Row 97's own item names it D19/OQ-6.
   - C-191: "Q38 - yes but note these so we know", to the question on DEV-14 to DEV-19. The register's DEV-16 row cites D19 and reads APPROVED 2026-12-02 under OQ-6.
   - C-233: "a, Both, in the first build", 2026-12-03, whose option detail says DEV-16 is amended now.
   - Section 6 does quote the earlier row 97 disposition and the earlier DR-12 status whole: both were compared with the `.pre-1206b` file and found verbatim.
   - Architecture D19 (`02:977`) says the same.
   - The new texts cite no code, so there was no code line at main to check.
3. **Does the pointer lead to the right row? Yes.** Row 97 is line 118 (C7), DR-12 is line 258 (C7), and section 6 names both by line.
4. **Does any other line now contradict it? No.** The lines naming D19 are 14, 118, 258, 284 and 286, and they agree. DR-12's approval date stays 2026-11-30 (C-143) beside the 2026-12-02 approval; line 284 explains that by the rule of section 4.
5. **Who decided? The product owner**, for the approval and the amendment, and C-191 and C-233 say so. The texts do not attribute the choice of where the pointer goes to him.

The matrix program reads 0 problems before and after (160 rows, 51 trace rows, 23 records). Control: a pointer placed in row 97's own disposition cell is reported as a problem, so the reason given for not putting it there holds.

**Findings**
- **P2-I1 (Info): row 124 (CR-12, line 145) has the same gap and is not named.** FOUND: it also reads `ruled: C-143 answer 8`, for the same decision, while line 14 names row 97 only. DR-12 cites CR-12, so the link exists from that side. Item 385 asks for row 97 only. TESTED: every table line with `C-143 answer 8` (118, 145, 258). NOT TESTED: other answers' rows. HOW: `matrix.py`. Optional: name row 124 at the next pass.
- **P2-I2 (Info): line 6 dates every derived cell to the reading of 2026-12-02.** FOUND: DR-12's cell now also holds words of 2026-12-07. Section 6 records it, so a whole reading is not misled. TESTED: by reading lines 6, 258 and 286. NOT TESTED: nothing further. HOW: `sed -n`. No action needed.
- **P2-I3 (Info): the seat moved a process listing out of its lane into a temporary folder.** FOUND: its STATUS, Deviations, says the file held other sessions' command lines and no secret value. The lane's `_quarantine` is now empty. It does not affect the matrix. TESTED: the STATUS text and the folder listing. NOT TESTED: the moved file was not opened, so "no secret value" is the seat's word. HOW: `ls`.

GATE B2725-X312: GO WITH FINDINGS
GATE B2725-X311: GO WITH FINDINGS
