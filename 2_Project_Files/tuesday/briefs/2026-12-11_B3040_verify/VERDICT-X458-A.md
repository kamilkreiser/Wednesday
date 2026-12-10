# VERDICT X458 reader A (B3040, whole lane), Fri 11 Dec 2026 10:43 AEDT (clock by `date`)

Subject: datasecau/OXPd_2, main bb19c12c819a55b1ef045375f0ac84c43f59e1eb (GET), branch b3035d/x458-oxpd-release-guard-zip-budget at 991c881b4c69a47cd900e5cb83b19044498c8b4d (GET). Compare by GET: ahead 1, behind 0; 3 files, all `modified`: ci.yml 43e94374, release_guard.py efe0f8b0, test_release_guard.py 6290260e (equal to the kit's blob shas). Open PRs 0. Clone HEAD printed: 991c881b4c69a47cd900e5cb83b19044498c8b4d. Read whole: kit, drafter report, STATUS, CLAUDE.md, BACKLOG 130 and 498. Python 3.14.10, macOS, scratch copies under my scratchpad only (`git archive` of each commit).

## 1. Diff against Rules 1-3 and frozen texts
- RG: BASE :63 -> L1 (only "256" -> "65536"); :64 unchanged; :65-66 -> L2-L6; T1 after :121 (now :125); T2 after :263 (now :268); :358 -> T3 (now :363); T4 before :366 (now :371); T5 before :386 (now :392). Nothing else in RG. Text equal to the kit's frozen lines, leading spaces included.
- TRG: class C inserted before `if __name__` (BASE :631), verbatim, two blank lines after; BASE :1-630 unchanged (hunk @@ -628,5 +628,33 adds only).
- CI: :253 FLOOR=166 -> FLOOR=168 only.
- Commit message: raw body sha256 25aceccffb7fcc4d2cdebe6d0d5a5475b71f8d298a14f2c970f0bdea1a048eb3 = kit's M1, blank, M2-M6. Author = committer = the repo's configured address.
- Blob shas equal the drafter's prototype (built from the frozen texts by program). No unnamed change. Finding: none.

## 2. Truth of every changed comment / Limits sentence at 991c881b
- "one shorter than 65536 bytes is not" (RG:62-63): TRUE. DER_LONG_FRAME_MIN = 1 << 16 (RG:159), test `DER_LONG_FRAME_MIN <= size <= DER_LONG_FRAME_MAX` (RG:207). 130's wording point closed.
- "read up to 64 MiB in all (MAX_ZIP_BYTES)" (RG:65-66): TRUE. MAX_ZIP_BYTES = 1 << 26 = 67108864 (RG:125).
- "at every depth": TRUE. One counter `self.zip_read` (RG:268) is checked at RG:363 and added at RG:371 inside judge_zip at every depth; nested bytes count both as the inner ZIP member and as its own members.
- "a member that would pass it is a G3 finding and is not read": TRUE. The check (RG:363) is before `archive.read` (RG:367); `>` so a member that brings the total to exactly 64 MiB is read (pinned by cell 1, see 3).
- "in one file on disk": TRUE. Reset only at RG:392, immediately before `self.judge(path, data, 0)` in walk (RG:393); never per member or per depth. Only other Guard construction is main (RG:441).
- "about 18 minutes at the 30 83 rate above": ARITHMETIC, not measured: 64 MiB / 256 KiB = 256; 256 x 4.18 s = 1070 s = 17.8 min. True to the rounding.
- "a file on disk is read whole, whatever its size": TRUE (walk reads `handle.read()`, RG:~388, then judges it whole).
- "A certificate inside ... EnvelopedData is not read": unchanged sentence, moved only.

## 3. The two ZipReadBudget cells
- Both drive the product through `release_guard.main` (GuardCase.guard, TRG:89-93).
- Cell 1 (budget patched to 1000, stored ZIPs): a.zip reads 600 then 400 (=1000, not past), three.txt +1 fires; b.zip 1000 reads only because of the per-file reset; c.zip!inner.zip (~700 B stored) counted, then five.txt 600 fires (depth counting). Second run at 64 MiB: clean (3 files). Expected lines correct.
- Cell 2: pins MAX_ZIP_BYTES == 1 << 26 and plants one deflated member of 64 MiB + 1 byte: exactly one G3 for big.zip!big.bin. Expected line correct.
- RE-RUN BY ME (scratch copies, whole tree): 991c881b `Ran 168`, `OK`; bb19c12c `Ran 166`, `OK`. Mutants, each on its own copy:
  - mNoBudget (T3 back to BASE): FAIL both ZipReadBudget cells only. Matches STATUS.
  - mNoReset (T5 deleted): FAIL `..._of_their_file_fire` only. Matches.
  - mNoCount (T4 deleted): FAIL `..._of_their_file_fire` only. Matches.
  - mGeq (my own: `>` -> `>=` on the budget): FAIL `..._of_their_file_fire` only. The boundary is pinned.

## 4. BACKLOG
- 498 asks: "this item stays open until a time or size budget across a file's members lands with a cell"; fix shape "a budget of bytes read ... per file across its ZIP members, which fails red when spent, with a cell that plants a member over it". MET: the size budget across a file's members (all depths), G3 is exit 1 (red), cell 2 plants a member over it. 498 may be ticked at landing.
- 130: wording point ("names a 30 83 frame shorter than 256 bytes as not read, yet one of 256 to 65535 bytes is not read either") MET. Still open: NOT DECIDED 1 and 2, the empty deny-list, the record-only facts. 130 stays unticked.

## Findings
- Info 1: the "about 18 minutes" ceiling is arithmetic on one Mac's frame rate and counts only the frame search; other per-byte work (base64 and PEM regexes) is not in it. The sentence says "varies by machine"; UNMEASURED end to end.
- Info 2: the budget is per file on disk by design (D2): a folder of N crafted ZIPs costs up to N budgets. The Limits say "one file's"; true, not a defect.
- Info 3: MAX_MEMBER_BYTES (1 GiB) can no longer fire on its own (any member over 1 GiB is over 64 MiB first); kept by D3, harmless.
- Info 4: hosted check-runs at 991c881b by GET: 4 of 4 completed success (linux, windows, rules, secret-scan). The detailed counts are relayed from STATUS, not re-derived by me.
- Blocker 0, Major 0, Minor 0.

## PR BODY
Release guard: one file's ZIP members are read up to 64 MiB in all

What changed
- build/release_guard.py: a new budget MAX_ZIP_BYTES = 1 << 26 (64 MiB) of ZIP member bytes read per file on disk, counted at every depth. The counter is reset before each file on disk is judged and grows by each member read. A member that would take the total past the budget is a G3 finding and is not read. Before this, each member was bounded alone at 1 GiB, so a small deflated artefact could cost hours of certificate frame search.
- The Limits name the cap and its worst time (about 18 minutes of 30 83 frame search at the measured one-Mac rate; arithmetic, not measured), and correct the 30 83 sentence: a frame shorter than 65536 bytes is not read (the code's DER_LONG_FRAME_MIN), not 256.
- .github/workflows/ci.yml: unit-test FLOOR 166 to 168.

Cells (build/tests/test_release_guard.py, class ZipReadBudget, two)
- test_g3_zip_members_past_the_read_budget_of_their_file_fire: with the budget at 1000 bytes, a member that reaches the budget exactly is read, the next byte past it fires G3; the budget restarts for the next file; a nested ZIP's bytes count with its members'. At the real budget the same folder is clean.
- test_g3_a_zip_member_past_the_read_budget_is_not_read: pins the budget at 64 MiB; one deflated member of 64 MiB plus one byte is a G3 finding.

Mutants (measured on the seat's run, relayed; re-run by a reviewer with the same results)
- Budget check removed: both cells fail.
- Per-file reset removed: the first cell fails.
- Counting removed: the first cell fails.
- (Reviewer's own) the budget compared with >= instead of >: the first cell fails.

Runs
- Local: whole suite Ran 168, OK (base Ran 166, OK). Red first: with the cells and FLOOR only, exactly the two new cells errored.
- Hosted at 991c881b (relayed from the seat's run): PASS; total 6285; skipped 4 linux, 21 windows; failed 0; guard clean on the real publish folders, 48 linux and 49 windows files, so the budget fires on none; rules job Ran 168, floor 168; repository rules clean over 1217 files; secret-scan proof lines present.

NOT RUN
- No dotnet build or test (python and one workflow number only).
- The worst-case time is arithmetic, not measured. Windows runner python behaviour on a member whose declared size understates its stream is not measured locally.

Records
- Backlog 498 met (a 64 MiB budget of ZIP member bytes per file on disk, at every depth, two cells, FLOOR 168). Backlog 130: its wording point met; its other points stay open.

VERDICT B3040A: GO
