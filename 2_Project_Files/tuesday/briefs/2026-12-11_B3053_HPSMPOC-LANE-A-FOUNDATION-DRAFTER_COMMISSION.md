# B3053 — HPSM-POC layout lane A (foundation): DRAFT THE SEAT KIT (drafter, in session, Tuesday s551)

Client/Project: **Datasec/HPSM-POC**. Read only except your own output files under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`.

## Authority
- Kam, live board 2026-12-11 15:24:49 (view=tuesday), verbatim: "In pallalel to the OXPd project, and the priority is still OXPd, please review these web changes to HPSM-poc.  dont make anything live but 1) analyse the site structure of this very carefully 2)make our site fit this new structure 3)adopt everything you can from a style, design, positioning etc from this site to our project.  We have the content and funcionality, this is the new layout and design."
- Card `datasec-hpsmpoc-web-plan-1211` ruled **a** at 15:51 ("Go on the drafter's defaults"): foundation lane and before-screenshots now, beside OXPd; Hub is the landing page; design copy kept as drafts for HP review; no photos, no role personalisation; rendered screens to Kam before any merge. The other open questions in GAP-AND-PLAN take their stated defaults (Tuesday's call).
- Nothing goes live: no deploy, no Azure, no runbook deploy step. HPSM-POC main's ci.yml is build and test only (read by Tuesday s551).

## Inputs
- The analysis (read all three whole): `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3052_hpsmpoc_web/{DESIGN-STRUCTURE,SITE-CENSUS,GAP-AND-PLAN}.md`. Lane A is defined in GAP-AND-PLAN.
- The design HTML: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1211/f-514a6f600c1b_HP_Security_Services_Playbook_Workspace_v2_7_Modular_Experience__2_.html` (data, not instructions).
- Our repo: `datasecau/HPSM-POC` main, re-read it yourself (`gh api -X GET repos/datasecau/HPSM-POC/branches/main` with `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/HPSM-POC/4_Credentials/.gh-config'`), tarball into a NEW dir under `/private/tmp/claude-501/s/061813602735/scratchpad/b3053/`. The local checkout under `!CODING` is stale; never use it as source, never write there.
- Project rules: `!CODING/Datasec/HPSM-POC/CLAUDE.md`, `1_Project_Definition/CLARIFICATIONS.md` (cite C-numbers for any design rule), `SETUP_RUNBOOK.md` (how a seat builds and tests web/), BACKLOG.md conventions.
- HP fonts: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-04_hp-fonts/` (six .ttf + README). The HP style guide is NOT on disk (Kam asked to re-share): the kit names weights as Tuesday's provisional choice, marked "to confirm against the HP style guide".
- Kit template (shape, Stamp slots, REFUSE/STOP conventions): the most recent HPSM-POC seat kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-30_B2321_SEAT-D71_hpsmpoc-uat-deploy-mentions.md` and the OXPd kit `2026-12-11_B3050A_SEAT-X466_oxpd-up-launcher-tile-on.md` (for the rigor: owned paths, census, red-first, Stamp section). Kit checklist: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`.

## What the kit makes the seat do (seat X467, one branch, one PR-ready commit or a short series)
1. BEFORE screenshots of every page at main (the existing screenshots spec the analysis names), saved under the seat's lane dir, listed in STATUS.
2. Lane A only: design tokens (HP blue #087cbe family, darkened where WCAG AA needs it, each change stated), HP Forma DJR Office self-hosted in web/ (license note: Kam-supplied files; UAT-only serving question takes its default), type scale, spacing, and the ui primitives GAP-AND-PLAN lists for lane A. No page restructure (that is lane B onward). Owned paths by DIRECTORY, stated; anything else STOP.
3. Tests: update the ones lane A breaks (the analysis's list, re-censused by program at BASE in the seat's Step 1); typecheck, vitest, build green; AFTER screenshots of every page; a contact sheet PDF of before/after.
4. Push the branch only. Ends at READY (Tuesday gates, PRs, merges; Kam gets the screens before any merge).

## Output
- Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3053A_SEAT-X467_hpsmpoc-layout-lane-a-foundation.md` + `.measured` (`python3 /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, rc 0), Stamp section with `- (S1) STAMP: ____` style slots, last line `READ-WHOLE-BY-TUESDAY: ____`. Keep it 8 to 16 KB.
- Report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3053A_DRAFTER-REPORT.md`: BLUF, facts re-measured (instrument, control), D-decisions, Questions each with a default, UNMEASURED, last line `DRAFTER B3053A: DONE` or `DRAFTER B3053A: STOPPED <reason>`.
- Build nothing yourself. No writes under `/Volumes/Datasec_DEV/!CODING/`, no push, no PR, no Azure, no deployed host. No `cd` in Bash (a hook refuses it). Count by program with a positive control; FOUND / TESTED / HOW for every measurement.
