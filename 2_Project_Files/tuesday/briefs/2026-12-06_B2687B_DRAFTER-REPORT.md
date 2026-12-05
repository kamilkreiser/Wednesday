STARTABLE: YES — kit B2687B (seat X293, lane DOCSD) changes six stale lines in place (02:82, 02:613, 03:247, 03:342, matrix:118, matrix:258), appends one change-log entry each to 02 and 03, and makes 02's and 03's Word and PDF again. Both render paths were proved on copies. Selftest 40/0; the whole write sequence passed on copies; stamp_check 78 of 78, rc 0. No item dropped.
READ LIST: 58992 bytes (kit 46826 + <project>/CLAUDE.md 12166); the seat reads 02, 03, the matrix and CLARIFICATIONS only through the tool.

# DRAFTER REPORT B2687B (lane DOCSD, seat X293). SAVED BY TUESDAY s440 from the drafter's reply text: the harness refused the drafter's own file write ("Subagents should return findings as text"). Content is the drafter's, RELAYED; unverified by Tuesday until the stamp.

## Differences from the sweep
1. No line moved. Main cdd36548 GET at 06:21:50: 7 of 7 check-runs success, 0 open PRs. Documents passes X278 (C-302) and X281 (C-304) landed after item 353 was filed; neither moved a line above its change-log entry: all six line numbers hold, each still stale at the pins.
2. 03's Word and PDF lag more than item 353 says: still the 2026-12-02 pair (C-304: "still lag its Markdown"). The new 03 PDF will therefore also carry X281's Log Analytics plan rows (WP0.8, WP5.5), already in its Markdown. The kit writes no new Log Analytics word (Q5).
3. Jira is not the seat's: X278 did no Jira write (READY ends `jira none`); its records pass R420 attached the files after C-302. Attaching the new 02/03 Word and PDF to OXPD2-55 is Tuesday's or R426's after landing.

## BLUF
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2687B_SEAT-X293_oxpd2-documents-353-f18-design-system.md`: 46826 bytes, sha256 `eddfd016...`, ASCII only, 9 four-underscore lines; `.measured` sidecar 9018 bytes.
- Tool `<d>seat-tools/b2687b.py`, sha256 `4a8b520c...`. Write order PRE, ARCH, PLAN, MATRIX. Slots ARCH (HOLD/WRITE) and RENDER (YES/NO). No network call; no .env opened.
- Edits: 02:82 (F18) cell 5 replaced, old words quoted (F18C5); 02:613 (design system) whole line replaced, old words quoted (L613); 03:247 (E3.1) passage inserted after the approval sentence (E31A); 03:342 (WP3.13) scope cell extended (W313T); matrix:118 (row 97) disposition cell extended, itemisation's words kept (M118T); matrix:258 (DR-12) status cell extended, status word kept so section 5's counts hold (M258T).
- Diffs exactly: 02 `82c82 613c613 1457a1458,1459`; 03 `247c247 342c342 924a925,926`; matrix `118c118 258c258`.
- Renderproof: 02 Word parts 8 of 8 equal, HTML equal to X281's (2194b916), PDF 135 pages text equal; 03 Word parts 8 of 8 equal, HTML equal to R379's (ed4950aa), PDF 79 pages text equal. New renders: 02 136 pages, 03 82 pages; all 6 needles new in both Word and PDF.
- Prototypes: final copy ran every write rc 0; refusal cases refused (out of order, written twice, live file moved, slot HOLD). RENDER NO wrote Markdown only. No process left running.
- Disjointness: `<d>disjoint2687b.py` printed `pairs 78 overlapping 0`, all 8 controls True.
- Kit name scan: 1 `Kam`, inside the quoted 03:247 anchor only; 0 card ids.
`<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s440/d2687b/`

## Who decided
- C-191 (approval of 2026-12-02): Kam's message 2026-12-02 10:37:04 in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1202/1037/fetch.out` line 2; attachment `f-8f7d5a0edddb_Answers_for_OXPd.docx` sha256 `2ab7183d...` = C-191's; its textutil text (`<d>answers_1202.txt`, sha256 `5304f31b...` = C-191's) line 10: "Q38 – yes but note these so we know".
- C-233 (ruling of 2026-12-03): card `datasec-oxpd-dev16-default-print-scan-both-1202` via `decision_queue.sh show` (`<d>card_datasec-oxpd-dev16-default-print-scan-both-1202.txt`): ruled, choice a, 2026-12-03T08:29:57; option a "Both, in the first build", detail "Default print and scan options editable on the panel and in the server console; DEV-16 is amended now".
- C-193 (design system, 02:613): card `datasec-oxpd-design-system-approval-b-1202` (`<d>card_datasec-oxpd-design-system-approval-b-1202.txt`) ruled a at 2026-12-02T13:22:07, entered by the coordinator on his message (he did not tap the card). His message of 13:21:17 is past the live board reader's 3-day window, so not re-read at the board; found word for word at `/Volumes/Datasec_DEV/TUESDAY/0_Brain/daily_tuesday/2026-12-02.md` line 216 and in C-193 itself: RELAYED by those two records.
- Register check: DEV-15 to DEV-19 each "APPROVED ... C-191" (register lines 33 to 37, 5 of 5). The tool checks all 10 quotes against their C-entries at `check`.

## Questions (each default already assumed in the kit) — 8 Qs, 4 STOP-class
- Q1 (STOP-class), the authority. Default: as frozen. Alternative: hold line 613 until his board row is re-read.
- Q2 (STOP-class), the scope. Default: the six lines and the two change-log entries only. DEV-15's citation `02:81` (F18 is at line 82) left for a later pass.
- Q3 (STOP-class), the Word and PDF of 02 and 03. Default: RENDER YES.
- Q4, the matrix. Default: extend the two cells, keeping the status word and section 5's counts.
- Q5 (STOP-class), Log Analytics. Default: YES (the 03 render carries only text already in its Markdown).
- Q6, C-193's source. Default: accept the two agreeing records.
- Q7, names. Default: X293, b2687b-x293, pane Datasec/OXPd2-X293, suffix .pre-1206.
- Q8, the window. Default: READY by Step 0 + 60 minutes; HARD STOP at Step 0 + 90.

## For records (R426) and for Tuesday
- Tick item 353 when the seat's READY lands. Note on item 226: 02:613 done and 03's Word and PDF made again; 226 stays open.
- Attach the new 02 and 03 Word and PDF to OXPD2-55, with one comment naming them the latest.
- Later pass, not edited: DEV-15's `02:81`, 02:204, 03:150, 03:247's console-bound list (E5.8), the matrix's section 5 counts.

## UNMEASURED
- The seat's Word and PDF sha256 (change per run with zip and creation stamps; byte counts and pages held across 2 runs).
- Whether "as proposed" in C-193 takes the design system's section 13 recommendations (the text says not settled).
- Any ruling after 06:31 (the RULINGS-NEW slot).

## Fences
- Read only outside the project: the saved board attachment; Tuesday's daily note (one line); the X281 and R379 lanes.
- Hooks refused two commands (a `======` separator; an unscoped recursive grep); neither ran. One background `find` finished on its own. One zsh slip: an unquoted variable passed `write PRE` as one word; the tool printed usage and wrote nothing. Project files copied into scratch with `cat >` (a read). Nothing written in the project, Jira or GitHub.

LAST READ: Sun 6 Dec 2026 06:31:27 AEDT (pins unchanged; main cdd36548)
