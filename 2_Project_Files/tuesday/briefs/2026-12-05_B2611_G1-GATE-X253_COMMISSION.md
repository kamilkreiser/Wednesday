# COMMISSION B2611 (Tuesday s395, 2026-12-05, written after X253's READY `a49799dccb9667ffddfa9876d8e58a5a7e6b65cb` and PR 180's opening by s395 at about 04:15): G1 gate of OXPd seat X253 (Panel common option pages C1 scan options, C2 scan preview, C3 print preview, C9 PDF protection; kit B2605A), round 1 of 2

**Read-only reviewer** on Opus 5.5 (the project's model line, `<project>/CLAUDE.md:7`). Row G1 (security surfaces: a PDF-protection page and forms that post to the panel). The verdict form is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2599_verify/VERDICT.md` (read it for the form only).

**Limits:** commission B2603's section Limits (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2603_G2-GATE-X249_COMMISSION.md`), token for token, with these changes: your copy folder is `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s395/d2611/`; the tarballs are of the head `a49799dccb9667ffddfa9876d8e58a5a7e6b65cb` and its parent main `413ca8e81631782d00caf99687d96a5aaf8c9d94`; the seat's lane `<project>/.tools/b2605a-x253/` is READ-ONLY to you. No dotnet. Never `cd` in Bash (a hook refuses it). **Token custody:** card `datasec-oxpd-token-custody-1204` is OPEN with the product owner. If any page, view or form added here holds, accepts, logs or relays a token, password or secret, that is a Blocker by itself.

`<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`.

Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2611_verify/` (create it; STOP if it already holds anything): `VERDICT.md`, whose LAST line is exactly `GATE B2611-X253: <GO|GO WITH FINDINGS|NO GO>`. The pull request exists (#180, opened by Tuesday s395; title = the seat's commit subject, body = the commit body, a GitHub compare and the seat's STATUS hosted line). GET `pulls/180`: if its title or body states something the diff does not do, grade it as a finding.

**Context:** the seat was relaunched once mid-lane (the first X253 seat handed over at Step 6 at 03:54; HANDOVER `<project>/1_Project_Definition/Briefs/2026-12-05_B2605A_X253_HANDOVER.md`). Its first local commit sat on e5faf6b5 and was rebased onto 413ca8e8 (PR 179's landing) before any push: check the rebase took in nothing of 179's paths and that the head's tree differs from 413ca8e8 only in the ten owned paths.

## Read whole
- The kit, stamped: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605A_SEAT-X253_oxpd2-common-option-pages.md` (90 KB: read in pages; S1 to S9 and the stamped Q-A answers above all), and ANSWER-1 `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2605A_ANSWER-1_X253_mutant-extra-reds.md` (three widened mutant rows, accepted by Tuesday).
- STATUS `<project>/1_Project_Definition/Briefs/2026-12-05_B2605A_X253_STATUS.md` and the HANDOVER above.
- The diff `413ca8e8..a49799dc` (ten files), read whole.
- The lane's logs `<project>/.tools/b2605a-x253/logs/` (the 13 MUTANT lines' logs, COMPILE FIRST, the hosted record).

## The ask (the kit's FOR TUESDAY G1 brief)
1. FIRST: does any page hold, or any view accept, a typed value (B4)? C9 above all: no password field, no secret in any cell, PageScan.cs unchanged (Q-A2: the C9 secrets cell allows exactly four uses of the word password).
2. Is O11's narrowing exactly four occurrences and nothing wider?
3. Does each form carry the key and post to a host-given panel path (no route added, no path invented)?
4. Is each refusal what D1 says?
5. Does any README or summary claim the host or the printer does something (the host is not built; FACT 6's fit and the device's report are UNMEASURED)?
6. Are the mutants real (each one edit, each red the expected cells as widened by ANSWER-1)? Every class the pages write is one the design system defines (no colour, font or stylesheet line of the lane's own).
7. Is every sentence of PR 180's body true of the diff? The hosted run on the head and the pull request's CodeQL / check-runs (GET; if still running, say so and give what you have).

Grade each finding Blocker / Major / Minor / Info with its evidence line. A NO GO means a fix round: say exactly what the round must change.
