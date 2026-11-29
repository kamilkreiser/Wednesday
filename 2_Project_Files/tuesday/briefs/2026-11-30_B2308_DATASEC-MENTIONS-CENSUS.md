# Where the site shows the word "Datasec" (HPSM-POC, main d8a1de6d, 30 Nov 2026)

**Short answer:** "Datasec" appears in **32 places** on the site, across 10 screens or outputs. The pending change removes the **5 on Home** (the section you sent). The other **27 stay** unless you say otherwise: 26 a user can see or download, plus the page description.

**How this was counted.** A program read every piece of text the site can show: words on screen, button and hint text, messages, page titles and descriptions, content packages, and report text. It skipped code comments, tests and internal provenance notes. The program found 1,683 raw hits. Almost all are internal source notes inside the content files, which partners are never sent. Checking the program works: it found the product name "HP Security Services Playbook" in 16 places, as expected. On the Home page, a real browser on a local copy counted **15** "Datasec" words in the phase-flow section before the change and **0** after.

## 1. Home (partner): **5. ALL REMOVED by the pending change**
| Where | What it says now | After the change |
|---|---|---|
| `phase-flow.ts:19` section heading | DATASEC IMPLEMENTATION PATH | IMPLEMENTATION PATH |
| `phase-flow.ts:22` key beside the heading | Optional Datasec services touchpoints (paid or no-fee) | Optional services touchpoints (paid or no-fee) |
| `phase-flow.ts:23` read aloud to screen-reader users after each of the 11 starred activities | (Optional Datasec services touchpoint) | (Optional services touchpoint) |
| `phase-flow.ts:66` banner caption | Datasec-HP Playbook Platform Enabler | HP Playbook Platform Enabler |
| `phase-flow.ts:67` banner | Datasec HP Security Services Playbook Web Platform | HP Security Playbook Web Platform |

## 2. The Feedback button (on every signed-in screen): **8, stay**
- `FeedbackButton.tsx:32` option hint: "Something to ask Datasec"
- `FeedbackButton.tsx:177`: "Tell Datasec what works, what doesn't, or what is missing. ..."
- `FeedbackButton.tsx:203`: "Datasec keeps it with your sign-in. What goes on to Jira and e-mail says your role, not your name or e-mail."
- Messages after sending, `feedbackApi.ts:81, 86, 87, 92, 95`: "...It goes on to Datasec's Jira board only if it is approved." / "It is on Datasec's Jira board and was e-mailed to the Datasec team." / "It was sent to Datasec's Jira board and the Datasec team." / "...Sending it on to Datasec's Jira board and e-mail is switched off for now..." / "...queued to go to Datasec's Jira board and e-mail..."

## 3. Feedback review (admin only): **2, stay**
- `admin/feedback/review/page.tsx:13`: "...Approve sends one on to Datasec's Jira board. Delete removes its text for good."
- `FeedbackReview.tsx:73`: "Approved. It will go to Datasec's Jira board in the next few minutes."

## 4. Customer snapshot and assessment results: **5, stay**
- Ruleset title (`content/client/snapshot-policy-aligned.v0.1.4.json:6`, the version UAT runs): "Customer snapshot: DRAFT rules aligned to the Datasec Policy Composer (for HP to vet)"
- The recommended action on 13 findings (same file, 13 lines from 1379 to 1820, one sentence): "Apply the HP Security Manager settings listed for this finding (the Datasec baseline). ..."
- `SnapshotResult.tsx:95`: "...When the Datasec SME's rules exist, the rules engine scores the snapshot..."
- `FindingDetail.tsx:127`: "...Its written rationale is Playbook content the Datasec SME has not authored yet."
- `api/client.ts:290` (if scoring is refused): "...complete it again once Datasec has approved the rules."

## 5. Playbook, the "Customer security snapshot" module: **2, stay**
- `content/client/playbook-placeholder.v0.7.2.json:1596` ("Questions for HP to vet"): "These customer snapshot questions are a DRAFT proposed by Datasec and aligned to the Datasec Policy Composer, for HP to vet. ..."
- same file `:4088` (module description): "DRAFT for HP to vet: 16 questions proposed by Datasec, aligned to the Datasec Policy Composer ..."

## 6. Revenue calculator and results, and the "Sample" tags: **3, stay**
- `content/client/partner-showcase.v0.1.0.json:5`, shown under "Scenario assumptions" on Revenue results and on hover over every "Sample" tag (Home included): "Sample data for demonstration only. These are not HP or Datasec figures, rates or commitments."
- `OneCustomerEstimate.tsx:95`: "Sample model: not a quote, and not HP or Datasec pricing. ..."
- The CSV download's first line (`revenue-model.ts:114`): "Sample model: not HP or Datasec figures"

## 7. Offer sheets (Phase 1 to 3): **1, stay**
- `OfferSheet.tsx:25`: "What this offer includes will be listed here once Datasec's offer content is supplied."

## 8. Automation metrics (two screens): **2, stay**
- `MetricsScreen.tsx:62` and `MetricsDashboardScreen.tsx:152`: "The comparison with today's manual delivery needs Datasec's baseline hours. ..."

## 9. PDF reports (executive report and readiness report): **3, stay**
- The cover of both reports (`ReportModelBuilder.cs:24`): "Prepared by Datasec"
- The readiness report (`ReadinessReportModelBuilder.cs:179`): "...Nothing in it was verified by Datasec or HP."
- PDF file properties, Author (`PdfPigReportRenderer.cs:50`): "Datasec"

## 10. Browser page description (not on screen; seen in link previews and search): **1, stay**
- `app/layout.tsx:8`: "...Digital proof of concept (Datasec): clickable prototype, synthetic data."

**Count: Home 5 (removed), Feedback button 8, Feedback review 2, Snapshot and results 5, Playbook 2, Revenue 3, Offer sheets 1, Metrics 2, PDF reports 3, Page description 1 = 32 places. The 13 findings that share one action sentence count as 1.** After the pending change: 27 (26 seen or downloaded, plus the page description).

Not counted: older content versions the site still holds for older assessments. Their wording repeats sections 4 and 5. Comments, tests and internal provenance notes are also not counted.
