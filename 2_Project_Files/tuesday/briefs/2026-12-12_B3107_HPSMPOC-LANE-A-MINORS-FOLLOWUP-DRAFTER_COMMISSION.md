# COMMISSION B3107 (Tuesday s566, Sat 2026-12-12, written after `date` printed 00:40:46 +1100 in s566's shell): draft the HPSM-POC layout lane A FOLLOW-UP kit B3107A (seat X488): the G1 Minors of X467 as one commit on its branch, fresh before/after screens, READY. Nothing goes live.

Drafter, Opus, in session. Read only except your own outputs, in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`: the kit `2026-12-12_B3107A_SEAT-X488_hpsmpoc-layout-lane-a-minors.md` (Stamp slots and READ-WHOLE left `____`), its `.measured` sidecar (via `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit> --init` if that is its form: read its header), and a report `2026-12-12_B3107_DRAFTER-REPORT.md`, LAST LINE `DRAFT B3107: DONE` or `DRAFT B3107: BLOCKED <why>`.

## Why (Kam's instruction; Tuesday's sequencing)
Kam, live board 2026-12-11 15:24:49 view=tuesday, verbatim: "In pallalel to the OXPd project, and the priority is still OXPd, please review these web changes to HPSM-poc.  dont make anything live but 1) analyse the site structure of this very carefully 2)make our site fit this new structure 3)adopt everything you can from a style, design, positioning etc from this site to our project.  We have the content and funcionality, this is the new layout and design." Lane A (X467, kit `2026-12-11_B3053A_SEAT-X467_hpsmpoc-layout-lane-a-foundation.md`) ended `READY B3053A-X467: a624d15ceb3c17d120e3d9bf186c12b052f6bddd`; its G1 gate B3058 returned GO x2 with Minors. Tuesday's sequencing (s553, yesterday): Minors in ONE follow-up commit, then screens PDF to Kam, then a PR; a merge waits until what a merge to HPSM-POC main triggers is read (if it deploys, the merge is Kam's card). This kit is the Minors commit only.

## Inputs (read whole)
- Verdicts `2026-12-11_B3058_verify/` (both readers; list each Minor with its file:line). Known from the handover (CONFIRM each at source): A: '15 body' label; 'Kam-supplied'/'Q1' words in brand.css:24-25 and fonts.ts:2; stale comments. B: HP font licence terms recorded nowhere (keep UAT-only; a RECORD, not code: put it in the kit's Limits and the report for a records lane); PageHeader.test.tsx:69 weaker floor guard; accent stripe lacks a TOKEN_PAIRS row; target size only on a11y-spec screens.
- The X467 kit (shape and fences), X467 STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/1_Project_Definition/Briefs/2026-12-11_B3053A_X467_STATUS.md`, its ANSWER-1..4, `/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/CLAUDE.md` (deploy rules: grep what a push or merge triggers and state it).
- The branch at a624d15c by `gh api -X GET` (GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/4_Credentials/.gh-config'; find its name by listing ALL branch pages, there are more than 100) and main by GET: ahead/behind; print every line you cite.
- Lessons: HP projects default to HP Forma (`/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-12-04_hp-projects-default-to-hp-forma-fonts.md`); never mix client style guides.

## The kit must
- Work ON X467's branch, one commit on top of a624d15c (rebase only if main moved and the kit says how), lane folder `<project>/.tools/b3107a-x488/` with its own clone. OWNED = only the files the Minors touch.
- Cells for the code Minors (floor guard, TOKEN_PAIRS row); mutants with PREDICTED red sets; counts PREDICTED.
- Re-take the before/after screenshots X467 took (same routes, same harness shape) into the lane's shots folder, so Tuesday can render the screens PDF for Kam.
- Launch line for Tuesday: `LWC_HOLD_OVERRIDE='Kam live board 2026-12-11 15:24:49: "please review these web changes to HPSM-poc ... make our site fit this new structure"'` (the HPSM hold file stays for all other HPSM work).
- HOLDS in the kit: no PR, no merge, no deploy, no Azure, no hosted host; push the branch only; end READY.

## Holds (you)
No code written or compiled by you; no write under `!CODING`; no Jira; no human message; never type a clock (print `date`); quarantine, never delete. Report anything new; do not rule it.
