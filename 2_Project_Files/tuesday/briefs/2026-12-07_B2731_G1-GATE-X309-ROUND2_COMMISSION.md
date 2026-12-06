# COMMISSION B2731 (Tuesday s461, written 2026-12-07 07:56:20): ONE Opus G1 gate of OXPd_2 branch b2721a/x309-signin-start-page, round 2 of 2, the DELTA

**You are a read-only, adversarial gate reviewer** (Opus 5.5, class G1: a sign-in surface). Subject: `ec5d62a66f566dce750dca1924cb7d30bf3130e3..d679bce5959d2127216b2ae0a7d2614198a22397` in `datasecau/OXPd_2` (by the seat's STATUS: one commit, 6 files, +63 -35; re-measure). Main is now `bd6f12b11dd48bdddd2b59d11a81a59bdc4c552e`, so the branch is one landing behind (pull request 218).

**Read whole first:**
- round 1's commission `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2726_G1-GATE-X309_COMMISSION.md` if that is its name (else the one file matching `2026-12-07_B2726_*COMMISSION.md`): its "Limits" and "How to report" bind here;
- round 1's verdict `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2726_verify/VERDICT.md`;
- in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/`: `2026-12-07_B2721A_X309_ANSWER-1.md`, `..._ANSWER-2.md`, `..._STATUS.md`.

**Answer each:**
1. M-1: is the untrue sentence gone from every page, README and test, and is every sentence that replaced it true of the code at the head, including the "opens by itself" sentence of ANSWER-2? Name who would read it and find it false.
2. M-3: can cell E07 now fail when a GET starts a sign-in for a held device with its right key? Read its mutant's raw log: which assertion failed? A time-out or a compile error is not a kill. Does its control show that a POST does start?
3. Does the delta change anything beyond ANSWER-1 and ANSWER-2? Each extra change is attacked first.
4. Are round 1's answers 3, 4 and 5 still true at the head (no caller value reaches a page, cookie, session or log line; `EntryAsync` and `PanelSignIn.cs` unchanged; two new public members)?
5. Does the branch merge cleanly with main `bd6f12b1`, with no shared file and no text in either that the other makes false? Was anything the seat skipped or excused ("check (2) pins old page hashes") right to excuse?
6. The hosted run on `d679bce5`: totals and failures on each leg, guards, unit, rules, secret scan. If it is still running, say so and finish the rest first, then read it.
M-2 is not this lane's: seat X313 builds it.

**Where you may write:** `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2731_verify/` (create it; STOP if it already holds anything): VERDICT.md, whose LAST line is exactly `GATE B2731-X309: <GO|GO WITH FINDINGS|NO GO>`, plus evidence. Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s461/g2731/`. No .NET build or test run: say NOT RUN. Scripts in files, one plain command per call.
