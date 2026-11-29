STARTABLE: YES

# B2292 DRAFTER REPORT (section RO of commission B2288-B2292; seat R357; in-session Opus drafter, read-only)

Outputs: `tuesday/briefs/2026-11-30_B2292_SEAT-R357_oxpd2-records-prs-86-87.md` (85045 bytes, sha256 ef4ed26d1a09d2fd...) and `.measured` (8874 bytes; `stamp_check.py`: 103 claims, 103 measured, exit 0). Scratch `fleet/state/s345/d2292/` (live byte copies, dry record files, card prints, alert reads, hosted logs, `dry.py`, `build.py`, `pj.py`). First `date` 07:07:53, last 07:23:03 AEDT 2026-11-30.

## BLUF
The OXPd records stand **recorded through PR 85** (R355 READY, C-133 to C-136, owed 210 to 220; live files equal R355's manifest 3 of 3). The kit records PRs 86 and 87 and Kam's three OXPd taps of 06:55 as C-137 to C-141 (predicted): three tap entries in the C-125/C-127 form, then two Tuesday's notes. It ticks item 218 (N9, closed by PR 87), adds evidence under 219 (the new Secrets Officer role) and 220 (the `--noproxy` and `If-None-Match` limits), and files 221 to 223 (the panel link rule M1, the landing of 86, the landing of 87). PR 89 is open and is not recorded. Two rules differ from R355's form. The frame is ca735b72. An open PR at Step 4 is allowed when its number was already open at Step 2, because PR 89 is open and held; a new open number is still a STOP.

## Facts re-measured (instrument; control)
- Records: `shasum -a 256` of the copies against R355 READY.manifest: 3 of 3 equal. The manifest's first 40 hex equal the READY line. n 136, m 220, C-CHECK 126, LOCATE 218/219/220, each exactly 1 and open (build.py). PRIOR WORK patterns: 0 in each live file. Control: `pull request 85, merged` reads 1/1.
- GitHub (`gh api -X GET`, 07:09-07:10): main ca735b72; compare 07afc5fc...ca735b72 ahead 2, behind 0, 26 files (control db0892d4 behind 1). PR 86 squash 21bf8ff8 (14:06:04Z), tree f4a8bd7e equal to head's, 21 files (20 A, 1 M), +2310 -1. PR 87 squash ca735b72 (14:23:13Z) onto 21bf8ff8, 5 M, +65 -30. The two PRs share no path. Check runs: 7 of 7 at each squash. Subject: True (control False). Body: True once trailing line feeds are stripped. PR 88 closed unmerged. Open PRs: [89] only.
- hosted3.py (row 19 copy, cmp-equal): PASS at 21bf8ff8 and at ca735b72 (3408/883/30/31). Control 3409: FAIL 4, rc 1.
- Alerts 4/5: dismissed, "won't fix", 19:57:12Z/19:57:16Z, one 258-character comment (same on both), same login. Open alerts on main: 0.
- Cards: `decision_queue.sh show <id>` for the three ids only, rc 0. Rulings b / a / a at 06:56:29, 06:56:06 and 06:56:10. Board tap times 06:55:26/32/35 come from Tuesday's note line 91 (RELAYED, not read by me).
- Jira (project reader copy, fenced GET-only search): `PageScan`, `21bf8ff8`, `ca735b72` each 0. Controls: skeleton 7 issues, azbridge ['OXPD2-1'].
- Dry run: 16 texts, 25777 chars; `scan_record` 0, non-ASCII 0, doubled words 0, 12-character runs 0, every control fired. Added lines: CLARIFICATIONS +64, BACKLOG +24 with 1 changed, history +6. Owed items run 1 to 223, headings 1 to 141. P-T: tenant fragment 0, login 0, card prefix 0. Tap quotes: 4 of 4 per card.

## D-decisions
- D1: one C-entry per card, in board order. D2: the alert dismissal is recorded in C-ALERTS with its reason quoted whole; PR 89 is named only as "the sign-in's open pull request". D3: C-LIC records the 01:57 Graph check as RELAYED from the card's paragraph; it closes C-126's open point. D4: the open-PR rule became subset-based. D5: card prints were copied to neutral names (card1/2/3), so no card id stands in the kit's paths.

## Q-questions for Tuesday (defaults)
- **Q-A (STOP-CLASS):** the RULINGS-NEW slot. I did not read the board, so the board times 06:55:26/32/35 are relayed from your note. Default: you confirm them with the board reader at the stamp. Any newer OXPd row or card means a re-draft.
- Q-B (Q3 in the kit): `datasec-rd` stays verbatim in C-SECRETS's detail. Default: verbatim (the scanner passes it, and C-127 already holds the label).
- Q1, Q2, Q4 to Q7 in the kit: defaults as written.

## UNMEASURED
The board itself. Ubuntu, Docker and Azure facts: relayed. The seat's write proofs, the Step-4 re-reads and the pane list at launch were never run on a real output.

## Outside the fences
None. My writes were these two files, the sidecar and my scratch folder. Reads were GET only on GitHub and Jira, with the Jira key read in-process and never printed. I never used `cd` and deleted nothing. Two hook notices: an unquoted `====` (re-run) and grep advisories.
