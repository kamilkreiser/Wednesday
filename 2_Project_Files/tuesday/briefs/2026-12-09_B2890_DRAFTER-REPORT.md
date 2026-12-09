# B2890 drafter report: kit B2890A (seat X394R, the X394 re-run: OXPd 2 contracts to Beta 11 on the main that holds X397)

Drafter for Tuesday, 2026-12-09, `date` 12:17:10 to 12:21:02 AEDT. Code read only by `gh api` (contents at 17d249c1 and 586ff295, trees, compare, pulls, matching-refs) into `/private/tmp/claude-501/s/352786947534/scratchpad/b2890/`. In `!CODING`: the STATUS files read, two `ls -d`; nothing written. Nothing compiled or run; nothing launched, posted, mailed, pushed or stamped. Files written: the kit and this report.

## BLUF
- Kit: `2026-12-09_B2890A_SEAT-X394R_oxpd2-contracts-b11-refresh.md`, 10500 bytes, 0 non-ASCII, 53 lines. That is 500 bytes over the 10 KB target. Rule 3's 16 count rows and the hosted line are what cannot be cut.
- **X397 is READY** (its STATUS last line `READY B2886A-X397: 17d249c144b9991326cbae68dacd15d12956c62d`, 12:20). Hosted passed at total 5957, rules 1173 on BASE f810c296. **Main moved under it**: X396 landed as PR 271 (586ff295) after X397's push. X397 did not rebase, and the paths are disjoint (MEASURED, compare). X397 has no PR yet (pulls by head: 0 at 12:19).
- All 9 B2886 "X394 RE-RUN NOTES" are applied (see the table below). The base is set to S2's main, which must hold X397. The kit REFUSES AT ONCE otherwise, by the `GU` blob sha (`f2a28184...` at X397's head) plus the presence of `CT/GeneratorShapeTests.cs`.
- S8 is kept as in X394: HARD HOLD on line 1, and slot S8 asks for Kam's verbatim words, with Beta 11 coverage as TUESDAY'S READING.

## NOTES APPLIED (B2886 "X394 RE-RUN NOTES")
| Note | Where in the kit |
|---|---|
| S2, hosted total, rules move to the X397 main; formula `S2 total + (Step 7 - Step 1)` | S2 slot wording; Step 9 unchanged; Step 1 PREDICTED 5950 + 8 |
| Re-read "MEASURED at e1fca7a8" | WHY re-based to 17d249c1. The 5 test files and `Oxpd2Generator.cs` are byte-equal at 586ff295 (MEASURED, `cmp`) |
| Rule 3 counts unchanged | Rule 3 carried verbatim; WHY cites `Oxpd2Generator.cs:52` Report |
| Contracts Total = BASE + 0 | Steps 1, 5, 7: Total = Step 1's. No Theory in the 5 files (MEASURED, grep) |
| Q1 pins PREDICTED `:337` 1040, `:338` 16, `:396` 206 | Q1 |
| `RegenerationTests.cs:180-181` 12 / 10 unchanged | Rule 3 (PREDICTED) |
| Step 6 gains (e) and (f) | Step 6 (e), (f) |
| 6(b) unchanged; generator exception STOP; compare `WROTE <n>` with X397's | Rule 2: `<n>` not 85 is a STOP question; Step 3 control `diff -rq` against X397's `scratch/b11-out-after` |
| New lane | `.tools/b2890a-x394r`, branch `b2890a/x394r-contracts-b11-refresh`. The old lane is "never touch it" |
Also carried from X394's DEVIATIONS: Step 1 runs the two assemblies alone for per-assembly Totals, and "never `cd`, not in a subshell either".

## SIDECAR LINES (`stamp_check.py`: 11 claims, all MISS; proposed `.measured` lines)
```
ddc03726 | gh api contents GU at 17d249c1, sed -n 274p/282p -> :274 `if (s.TryGetProperty("anyOf", ...) && ... GetArrayLength() == 1)`, :278 the R3 throw, :281 `return Resolve(doc, arms[0], name, key);`, :282 `}`
94dbffef | same file sed -n 472,477p -> :472 Meaningful, :474 `if (IsWrapper(s))`, :476 `return Meaningful(s.GetProperty("anyOf")[0]);`, :477 `}`
e1007177 | Oxpd2Generator.cs:27 at 17d249c1 -> Generate returns IReadOnlyList<(string Path, string Text)> (pointer, as X394's sidecar)
7d465378 | instruction to the seat (the writer's output folder); no literal output (as X394's sidecar)
795f52a0 | the writer's own print, written by the seat; X397 STATUS Step 4 printed WROTE 85 on the same B11 inputs (MEASURED there)
3162525d | 12:21:02 ls -d <project>/.tools/b2890a-x394r -> No such file or directory
38c5793f | 12:21:02 ls -d <project>/.tools/b2886a-x397/scratch/b11-out-after -> present (contents not read by the drafter)
5fd01105 | instruction (the seat's control command); no literal output
0b452f79 | template wording from X394/X397 (identity rule); no literal output
9cd1648a | as 0b452f79
c6248686 | as 0b452f79
```

## FOUND / TESTED / NOT TESTED / HOW
- FOUND: main 586ff2953b9738671fd8f7eb37f8eec6aabf734c (GET 12:17:10 and 12:21:02). Compare f810c296...586ff295 shows 3 Hub files (X396). Compare 586ff295...17d249c1 shows diverged 1/1, with GU M and GeneratorShapeTests.cs A. X396 hosted: 5950, rules 1172 (its STATUS:60, MEASURED). Generated/ has 86 blobs at 586ff295, `.gitattributes` among them (tree GET, not truncated). inputs.sha256 has 37 lines, 1 of them names types.authentication, and its sha256 is 6760314d at both shas. B11 `ls | wc -l` 35; types.authentication absent in B11. `<src>` 4 sha256s equal X394's S6. matching-refs heads/b2890a 0, heads/b2882b 0, control heads/b2836 4. Open PRs 0.
- TESTED (by reading): every Q1 pin line printed at 17d249c1. The values are 114 (x Hostile.Length), 1014, 16, 201 / 29, 17, 16, 716, 2117 / 16, 16, 16.
- NOT TESTED: every PREDICTED number (Rule 3 rows from B2882B's replica, 5958, 160, 89, the Q1 new values, 12 / 10). Also untested: whether gen-out is identical to X397's dry-run output, and whether the X397 squash leaves GU's blob at `f2a28184` (it does if landed unchanged).
- HOW: `gh api` contents/compare/trees/pulls/matching-refs; `sed -n`, `cmp`, `shasum -a 256`, `/usr/bin/grep -c -i`; python byte count for the non-ASCII check (0, kit).

## LAUNCH LINE (not in the kit)
`bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-X394R "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-09_B2890A_SEAT-X394R_oxpd2-contracts-b11-refresh.md'"`
Only after X397 lands and S8 is filled.

## OPEN QUESTIONS (defaults)
- QA The X397 check is by blob sha. If any later commit edits `GU` before launch, the kit refuses although X397 is in. **(a) refuse, re-stamp with the new blob** / (b) check by `GeneratorShapeTests.cs` presence only.
- QB Step 3's control reads X397's lane read-only. **(a) keep, recorded, never a STOP** / (b) drop the sentence.
- QC X394 put a Co-Authored-By trailer after the one body line and recorded it as a DEVIATION (its STATUS). The kit says "one body line". **(a) the same: trailer allowed, recorded** / (b) none.
- QD S2 hosted values once X397 lands on 586ff295: **PREDICTED total 5958, rules 1173**. Tuesday reads them from the landing's run.
- QE X394's old lane still holds uncommitted Rule 1 work (its STATUS). The kit forbids touching it, so clearing it is Tuesday's housekeeping.

DRAFTER B2890: DONE
