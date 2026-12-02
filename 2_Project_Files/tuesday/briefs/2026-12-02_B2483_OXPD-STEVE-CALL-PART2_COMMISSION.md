# COMMISSION B2483 (Tuesday s364, 2026-12-02): what part 2 of Kam's call with Steve answers, and the AuthSuite Manager scope

**You are a read-only analyst.** Write ONLY `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2483_ANALYSIS.md` (first line a one-sentence ANSWER) and scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s364/d2483/`. No Jira, GitHub, printer, board or message action; nothing written in any project. Client material: quote it only in your analysis. Time box about 60 minutes. **The form** is the part-1 analysis `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2470_ANALYSIS.md` (read it whole first; build on it, do not repeat it): section 0 says what was read and how, with keyword controls that fire.

## The source (Kam, live board 2026-12-02 18:08:23 view=tuesday, verbatim: "transcript from call with Steve", one attachment)
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1202/1808/f-46d12acb7acf_Call_with_Kamil_Kreiser__1_.docx`: the Teams transcript of the recording "Call with Kamil Kreiser-20261202_153232-Meeting Recording", 1h 20m 1s (its header, read by Tuesday). Convert with `textutil -convert txt` into your scratch and read it WHOLE with `cat -n`; cite positions as "P2:<line>". Speakers are Kam (Kamil Kreiser) and Steve (Steven Molnar, the Workpath side). The transcript mishears words: read for meaning, quote verbatim.

## What else to read (at source; cite lines)
- The question list sent to Steve: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2439_QUESTIONS-V2/OXPd_questions_v2_2026-12-02.md` (33 questions) and what B2470 found part 1 answered.
- The OXPdLib questions B2470 names (the daily note line and `..._B2461_ANALYSIS.md` `## FOR STEVE`).
- Kam's Q17 and Q29 today (run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh`, rows 16:39 and 16:47) and the Button Manager analyses `..._B2476_ANALYSIS.md` and `..._B2478_ANALYSIS.md` (HEADS ONLY: the five differences).
- The card Kam ruled at 15:44: `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show datasec-oxpd-authsuite-manager-deploy-change-1202` ("a — Wait for part 2, then scope it"; note "AuthSuite video walkthrough coming in 1 hour"). Read the option detail whole.
- Kam's 15:44 product line (same rulings read): "we should allow the client, through WebjetAdmin or EWS or our tool to define and deploy their CA".

## What the analysis answers
1. A table: each of the 33 questions (and each OXPdLib question) -> ANSWERED / PARTLY / NOT in part 2, with the transcript lines and the answer in a sentence; mark where part 2 CONTRADICTS part 1 or Kam's C-191 answers.
2. **Kam's own words** in part 2 that state a requirement, a decision, a task he takes on himself, or a scope line: verbatim with P2 lines, each tagged REQUIREMENT / DECISION / KAM-TASK / SCOPE. Steve's statements of fact about HP or Workpath are tagged STEVE-FACT (reported, unverified by us).
3. **The AuthSuite Manager change** (the card's subject): what part 2 shows of the AuthSuite Manager walkthrough and what changing it to deploy OXPd printers involves: screens or steps shown, data it holds, the deploy path, what it would need from us. Then a SCOPE DRAFT: numbered items, each with its source line, what is unknown, and the question that closes it. Say plainly if part 2 does not contain the walkthrough.
4. Anything bearing on: the M577 trust problem (OXPdLib, CA certificates, claiming through Command Centre), the home-screen button (the five Button Manager differences), card readers, pull print, Universal Print, Teams or SharePoint.
5. Proposed records items (C-entries, tickets) and proposed cards for Kam (one decision each, with a recommendation and a default), NOT filed.

## Binding lines
No `cd`; quote every path. Never type a clock (print `date`). Every negative ("not in part 2") carries a keyword scan with a control term that fires in the same file.
