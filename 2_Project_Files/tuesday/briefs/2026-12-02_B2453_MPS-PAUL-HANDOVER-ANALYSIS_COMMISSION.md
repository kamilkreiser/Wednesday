# COMMISSION B2453 (Tuesday s361, 2026-12-02): read-only analysis of Paul's MPS developer handover and the Synnex Q1 27 price book

**Read-only analyst (Opus).** Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2453_MPS-HANDOVER/` (make it). Write `ANALYSIS.md` there, plus your scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s361/d2453/`.

Fences:
- No write in any project folder, on GitHub or on Jira (GETs only).
- No `cd`; quote every path.
- Never read `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` (gh's own config excepted, in-process).
- Nothing leaves the machine. The material is commercially sensitive. Its READ_ME says "Internal review only ... do not distribute to customers or partners". Copy no price, cost or margin figure into any file but your ANALYSIS.md.
- Run nothing from the zip. The HTML files are prototypes: read them as text; never open them in a browser that loads remote content.

## The input
- Kam's live-board message, 2026-12-02 13:16:57, view tuesday, verbatim: "feedback from Paul RE security Composer.  -   Hi Kamil, some feedback on the questions and also an updated HTML site as reference in the Zip file. I looked at the design from before, we will need look at the new pricing structure from Synnex as that has also change. I have attached that as well. Not sure on the Care Packs as I am waiting for pricing.  HPSC_MPS_Developer_Handover_v1.0.zip Synnex - HP Managed Print Price Book - Q1 27 v1.0a - Datasec only.xlsx"
- **Tuesday's reading (unconfirmed with Kam):** the content is the MPS Commercial Calculator (HPSC = HP Solutions Centre, the calculator's brand), not Security Composer. Confirm or refute this from the files and say which in the BLUF.
- The files, in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1202/1316/`:
  - the zip, extracted under `unzipped/`: READ_ME.txt; `01_Developer_Documents/` MPS-RTM-001, MPS-CP-001 and MPS-CP-002 (docx; read them with `textutil -convert txt -stdout`); `02_Reference_Baseline/` HPSC_MPS_Quote_Builder.html, HPSC_MPS_Quote_Builder_v14.0.html and MPS_open_questions_2026-12-02.docx;
  - the price book xlsx. Read it with python `zipfile` and the sheet XML, or `openpyxl` if it imports. Do not install anything.
- The project: `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/`. Read its `CLAUDE.md`, the last ten C-entries of `1_Project_Definition/CLARIFICATIONS.md` and `BACKLOG.md`. Read the code at origin main by `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator/4_Credentials/.gh-config'` (repo `datasecau/MPS-Commercial-Calculator`). Read the Jira MPSCALC board by GET if the project's own tooling allows it without opening `4_Credentials/`; if it does not, say so.
- Our questions doc that went to Kam this morning is the same file name as the one in the zip. Diff the two by text, and pull out every answer or comment Paul added. Quote his words exactly, with where each one sits.

## What ANALYSIS.md holds (BLUF first)
1. **BLUF:** what Paul sent, which project it belongs to, and the three to five things that matter most.
2. **Paul's answers** to the eight questions, each quoted verbatim, with the MPSCALC ticket it answers. Questions he did not answer are listed as such.
3. **The developer documents:** RTM-001 (the requirements trace), then CP-001 and CP-002. For each requirement or change proposal: what it asks; whether the current build already does it (cite file:line at main, or say UNMEASURED); whether a ticket exists (key) or is needed. The READ_ME says "All proposed commercial rules require management approval": mark every commercial rule as needing Kam's approval.
4. **The v14 reference HTML against the build and against the older HTML:** layout and content changes, itemised. Use a text diff of the two HTMLs for what changed between them.
5. **The Synnex Q1 27 price book:** its structure (sheets, columns, row counts) and what changed against the pricing the calculator uses now (find where the build holds its rates; the READ_ME says "approved supplier rates are not included"). Name the Care Pack gap Paul mentions. No figures outside this file.
6. **Proposed tickets:** a table (title, what, source line, needs Kam's approval yes or no). Create nothing; Tuesday files them.
7. **Questions for Kam:** at most five, each with a recommended default.
8. **What you did NOT read or could not measure.**

Time box: about 60 minutes. Your final message: ANALYSIS.md's BLUF, verbatim.
