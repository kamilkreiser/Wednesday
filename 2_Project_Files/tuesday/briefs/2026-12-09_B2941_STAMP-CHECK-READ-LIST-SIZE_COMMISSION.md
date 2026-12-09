# B2941 — stamp_check.py refuses an oversized read list (Tuesday's own tooling)

Commissioned by Tuesday s520 on 2026-12-09. Worker: an in-session Opus agent. Scope: Tuesday's OWN tree only
(`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/`). Read anything; write only the files named below.
Never edit any file under `/Volumes/Datasec_DEV/!CODING/` (other projects are read-only).

## Why
Ledger `0_Brain/learnings/_ledger_laptop_datasec.md` line 19 (w=5 REGRESSION, 2026-12-09): five times a heavy build kit
was stamped without summing the bytes of the files it tells the seat to read whole, and the seat used about half
its context window on setup (X407 read ctx 55% while still in Step 1). The rule lives in the checklist
(`0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`) and was not followed. Kam's rule is that safeguards go in
the path: a stamp must be refused until the size is measured.

## The job
1. Read `tuesday/tools/stamp_check.py` whole (147 lines) and its `--selftest`. Read how `launch_when_cool.sh` (same
   folder) calls it, so you know whether a non-zero rc from stamp_check blocks a launch.
2. Learn how kits name their read list. Read whole, as samples:
   - `tuesday/briefs/2026-12-09_B2930A_SEAT-X407_oxpd1-security-core-fix1.md` (uses the words READ WHOLE),
   - `tuesday/briefs/2026-12-09_B2927A_SEAT-X405_oxpd1-19-new-contracts.md` (holds no "read whole"; find what wording it uses),
   - `tuesday/briefs/2026-12-09_B2940A_SEAT-X410_oxpd1-docs-accessories-fix1.md`.
   Path placeholders like `<OXPd_2>`, `<B>`, `<project>`, `<src>`, `<lane>`: find where each kit defines them (usually
   an S-section or a header table) and resolve them the same way.
3. Add a READ-LIST SIZE check to stamp_check.py:
   - Collect every file the kit tells the seat to read whole (all the wordings you found in step 2). Resolve the
     placeholders. Print one line per file: path, bytes. A path that does not resolve or does not exist is printed as
     UNRESOLVED and counts as a refusal (a read list you cannot size is not sized).
   - Print the total bytes and total/4 as approximate tokens.
   - Refuse (non-zero rc, its own distinct code, a message that says what failed and how to fix it) when the total is
     over 150 KB (153600 bytes), UNLESS the kit names ranges for its large files (a line range, a section name) or
     the kit's S7 names a HANDOVER step and a resume kit. Say in the refusal which of those two would let it pass.
   - The existing claim check stays exactly as it is.
4. Extend `--selftest` with fixtures for: under the cap (passes), over the cap (refuses), over the cap with ranges
   (passes), over the cap with a handover step (passes), an unresolved path (refuses), a kit with no read list
   (passes, prints total 0 and says "no read list found", so a kit that hides its list cannot pass silently: if that
   case is ambiguous, refuse it and say why in your report).
5. Before editing, copy stamp_check.py to `stamp_check.py.pre-1209-readlist`. Write the new file through a temp file and
   `os.replace`. Then run: `python3 stamp_check.py --selftest`, and a real run on each of the three kits above.
   Report each real run's total. X407's total should be over the cap: if your tool says it is under, your instrument
   is missing files: find them before you report.

## Report
Write `tuesday/briefs/2026-12-09_B2941_REPORT.md`: FOUND (the read-list wordings, the placeholder resolution), TESTED
(selftest output pasted, three real runs with totals, what was not tested), HOW, the diff (`diff -u` of the .pre
copy and the new file). Last line exactly: `B2941: DONE` or `B2941: STOPPED <reason>`.
Do not commit or push; Tuesday reviews and commits.
