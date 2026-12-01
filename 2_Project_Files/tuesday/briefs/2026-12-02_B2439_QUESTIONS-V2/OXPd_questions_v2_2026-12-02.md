---
title: "OXPd: open questions, version 2"
subtitle: "2 December 2026. Kam has answered the questions that were his (Appendix B). The 33 that remain go to Steve first."
---

Steve, Kam asks you to answer these first, as you hold the answers to most of them. Where a question is better answered by the Workpath team, please pass it on or say who should take it. Questions 1 to 19 and 27 to 30 are already Jira tickets assigned to you and due Tuesday 8 December. Why each question is asked is in Full detail, after the questions.

# For Steve

**1.** Is the store build of HPAM and the phone app made from the 4.4.1 source unchanged, so that the card key in that source is the live key?

**2.** Which card-decoding routines made the card strings customers have stored today: the older family (firmware before Android 12) or the newer one (Android 12)?

**3.** Which Conditional Access policy templates do Workpath customers use?

**4.** Which deployment tool do customers get today: HP AuthSuite Manager 1.1.0 or the HPK Deployment Utility 3.0.0?

**5.** When can the authors of AuthSuite Manager walk us through it?

**6.** How does Workpath licensing work today?

**7.** What defect level does the team accept before it calls a pilot a success?

**8.** How does the team track new HP firmware and re-test the apps on it?

**9.** On a panel set to a language other than English, do OneDrive and SharePoint show their screens in that language?

**10.** In SharePoint 4.4.6, how many of a library's custom fields can be filled in at the panel when scanning?

**11.** In OneDrive, does pressing Back at the list of sites show a sign-out confirmation on a printer?

**12.** When can the team walk us through the panel's admin menu as customers use it?

**13.** Do the HID OMNIKEY 076B:5428 and Inepro 1DA6:0110 card readers work on a Workpath printer today?

**14.** Of the eight Universal Print behaviours listed in the ticket, which are intended and which are bugs?

**15.** Does Universal Print ever answer with an attribute group other than operation, job, printer or unsupported?

**16.** Is the admin password in the old OXPd 1 repository's README the live password of a lab printer?

**17.** Can the team send the field list of the job record the apps send to Log Analytics, or real exported rows?

**18.** Has any customer changed the data-collection rule or tables from the template?

**19.** Which queries do the customer reports and workbooks run?

**20.** How does today's unattended Universal Print registration from a stored account work?

**21.** Are Universal Print job status and page counts reported for Secure printers only, or for Direct and Standard as well?

**22.** Does any customer use HPAM as the sign-in for HP Advance or LRS VPSX?

**23.** If so, how many customers?

**24.** For which of the two?

**25.** Does the shipped Mailflow app send the mail body as plain text or as rich text (HTML)?

**26.** Can you send the SHA-256 fingerprint of HP's development CA certificate (the public certificate in the HP SDK's certificates folder)?

**27.** What are the model and firmware of each printer in your lab?

**28.** When and where can we use a FutureSmart 6 printer that may be put into developer mode?

**29.** Where is the M577's setting "Enable HP home screen if OXPd app fails to load", or how is it set?

**30.** When can Artur deliver the swim-lane diagrams of every V4.4 sign-in path?

**31.** Is a batch of printers started from the deployment tool only, with the server console showing status and repairing one printer?

**32.** Does the deployment tool named in your answer to question 4 need changes of its own for OXPd printers?

**33.** Can OXPd printers use the unattended Universal Print registration of question 20?

# For Kam

None. Kam's answers of 2 December cover every question that was his alone (Appendix B); the three he passed on are questions 31 to 33 above.

<!--PAGEBREAK-->

# Full detail

Each question in the same order: why we ask, what we already know (with its source), what the answer unblocks, and its Jira key. "C-" numbers are entries in the project's record of Kam's rulings (CLARIFICATIONS.md). The meeting pack of 24 November is "the 24 Nov pack".

**1. Card key (OXPD2-26).** *Why:* the card key compiled into the 4.4.1 source cannot be rotated without re-enrolling every card; Kam said the keys in the library are old and rotated, so the team confirms which key is live (ticket text). *Known:* no answer on the ticket (0 comments, Backlog, read 2 Dec). The card path is now built (pull request 113, C-180). *Unblocks:* card sign-in for real customer cards.

**2. Card-decoding family (OXPD2-27).** *Why:* the two families give different strings from the same card in 7 of 13 compared inputs; cards enrolled under the other family would read as unknown on every OXPd printer (nobody is signed in as someone else; people are refused) (ticket text; OXPD2-1 comment 41450, RP-1). *Known:* the build uses the older family. *Unblocks:* card sign-in matching what customers have enrolled.

**3. Conditional Access templates (OXPD2-32).** *Why:* today a policy for Android or iOS catches the printer; whether an OXPd printer matches the same platform is unmeasured. The ticket also asks for the "Passwordless MFA" fix as customers are given it. *Known:* no answer on the ticket. *Unblocks:* the authorisation evidence work (OXPD2-77) and the sign-in test on the M577 (OXPD2-72).

**4. Deployment tool customers get (OXPD2-34).** *Why:* "newer" points to the Manager by file date and to the Utility by version number. Kam asked for this ask to be "very specific": product name, version, where a customer downloads it, and whether the other tool is still given to anyone (ticket text). *Known:* no answer. *Unblocks:* questions 31 and 32.

**5. AuthSuite Manager walkthrough (OXPD2-35).** *Why:* four points: does it import existing .cfg files; how a package kind beside the six fixed Workpath ids could be added; its job database; its password and TLS handling. *Known:* whether the Manager reads .cfg files is unmeasured (ticket text). *Unblocks:* the size of the OXPd change to the tool.

**6. Licensing (OXPD2-36).** *Why:* four points, one answer is enough: does any customer run its own licence server; the licence portal's source; how a printer app checks its licence; what a Workpath printer does when its licence expires. Kam: "ask Steve M how it works" (C-80). *Known:* fielded printers appear to fall back to a 20-day temporary state, and the same is planned for OXPd (ticket text). Kam's answer on a Datasec-hosted licence server is in Appendix B. *Unblocks:* the server's licence check.

**7. Pilot defect level (OXPD2-37).** *Why:* Kam's aim is "as close to commercial ready as possible" with no number (24 Nov pack, Q3). *Known:* no answer. Kam's answer on who runs the pilot is in Appendix B. *Unblocks:* the pilot's exit test.

**8. Firmware tracking (OXPD2-38).** *Why:* HP controls what reaches the printer, and new firmware can change what a printer sends; Kam asked "how do we stay up to date with updates" (C-61). *Known:* no answer. *Unblocks:* the re-test rule for new firmware.

**9. Panel language (OXPD2-40).** *Why:* English is the phase-1 language; the answer decides whether that is less than a full match. *Known:* no answer. *Unblocks:* localisation scope (OXPD2-17).

**10. SharePoint custom fields at the panel (OXPD2-43).** *Why:* the manual says four; the code has no limit. *Known:* no answer. *Unblocks:* the SharePoint scan screen (OXPD2-79).

**11. OneDrive Back and sign-out (OXPD2-44).** *Why:* the code has the screen; nobody has seen it on a printer. *Known:* no answer. *Unblocks:* OneDrive panel v2 (OXPD2-78).

**12. Panel admin menu walkthrough (OXPD2-45).** *Why:* two of the design differences from Workpath move card emulation and app settings to the server console; Kam approved them on 2 December and asked that they be noted (Appendix B); the team knows how often customers use them at the panel. *Known:* no answer. *Unblocks:* the note on those two differences.

**13. Two card readers (OXPD2-46).** *Why:* they stay in the reader table only if Workpath decodes them today. *Known:* no answer. *Unblocks:* the reader table.

**14. Universal Print behaviours (OXPD2-48).** *Why:* eight behaviours read from today's release code (none run), for example Acknowledge-Job carries no printer-uri and a failed open is never retried; the rebuild copies them unless told otherwise. The ticket lists all eight and one UUID question. *Known:* no answer. *Unblocks:* the Universal Print pages (OXPD2-81).

**15. Universal Print attribute groups (OXPD2-49).** *Why:* the reader now tolerates other groups; the answer says whether that path is ever used (OXPD2-1 comment 41450, RP-6). *Known:* no answer. *Unblocks:* closes a review point on the print-protocol reader.

**16. Old README password (OXPD2-50).** *Why:* it is treated as live and never copied; whoever owns that printer should change it. A yes or no and the printer's owner is enough; never the password itself. *Known:* no answer.

**17. Log Analytics job record (OXPD2-52).** *Why:* the field list (StatisticsJobData and Supply) exists only inside a compiled HP SDK, so our map of the report rows is unmeasured in 47 places. Kam: reporting stays Log Analytics only (C-143, answer 13). *Known:* no answer. *Unblocks:* reporting that matches what customers' reports read.

**18. Data-collection rule (OXPD2-53).** *Why:* a customer's live rule may differ from the template. *Known:* no answer. *Unblocks:* as 17.

**19. Report and workbook queries (OXPD2-54).** *Why:* our report rows must match what those queries read. *Known:* no answer. *Unblocks:* as 17.

**20. Unattended Universal Print registration (no ticket).** *Why:* a fleet can be registered today without a person present, from a stored account; our design registers interactively. *Known:* the registration call is built (pull requests 73 and 79, C-120, C-130); nothing unattended is. 24 Nov pack W1. *Unblocks:* question 33.

**21. Universal Print counts (no ticket).** *Why:* this rests on an assumption in an analysis report, and decides whether one of the design differences from Workpath (DEV-17) is a difference at all. *Known:* Kam: "all reporting is done through microsoft log analytics" (C-80, w15), which says where reports go, not which printer types are counted. 24 Nov pack W2.

**22 to 24. HPAM for HP Advance or LRS VPSX (no ticket).** *Why:* the product documents this role today. Kam's answer on including it in release 1 is in Appendix B. *Known:* no answer; 24 Nov pack W3 to W5. *Unblocks:* whether that role is built.

**25. Mailflow body format (no ticket; work in OXPD2-80).** *Why:* Kam accepted "plain text, recorded as a deviation until the Workpath team says what the shipped app sends" (C-143, answer 11). *Known:* the Mailflow library sends plain-text drafts (pull request 82, C-133). *Unblocks:* closes or confirms that deviation.

**26. Fingerprint of HP's development CA (post on OXPD2-73).** *Why:* the release check for the 20 December build refuses a release publish until its deny-list holds the SHA-256 fingerprint of HP's development CA certificate, and the list holds none today (`build/denylist/dev_ca_sha256.txt`; the release mode's "0 fingerprints is exit 2" is OXPD2-24). The deny-list is there so that HP's development CA can never ship inside a customer build: its private key and passphrase come with every copy of the SDK (architecture document 02). Our copy of that certificate sits beside HP's development private key, and our agents do not open that folder. *What we ask:* the fingerprint of the public certificate only (`ExtSDKRootCA.pem` in `tools/certificates/` of HP's OXPd 2 SDK, Beta 10); never the `.key` file. One line on a Mac or Linux machine: `openssl x509 -in ExtSDKRootCA.pem -outform DER | shasum -a 256`. If the OXPd 1.x SDK carries a development CA of its own, its fingerprint as well. *Unblocks:* the release-mode publish of the 20 December delivery (OXPD2-73).

**27. Lab printers (OXPD2-28).** *Why:* fills the phase-0 kit: one FutureSmart 6, one FutureSmart 5 without Workpath, one FutureSmart 4.7 and one Workpath printer with the current suite. Kam: "Steve M has multiple printers and a full test lab. He will be in charge of testing" and "Final testing will be done against Datasec testing lab" (C-80, q1 and w7). *Known:* our own M577 is FutureSmart 5, firmware 5.10.0.7 (C-84). *Unblocks:* the final test plan.

**28. FutureSmart 6 in developer mode (OXPD2-29).** *Why:* every OXPd 2 claim is untested until one exists. *Known:* Kam on 30 Nov: "New printer is being sourced. Emulator is still being chased." (OXPD2-56, comment 41570). Kam's answer of 2 December on test environments is in Appendix B. *Unblocks:* the 12 January OXPd 2 delivery.

**29. M577 home-screen setting (OXPD2-62).** *Why:* Kam asked for this action for Steve (C-84). It is needed before the project adds a home-screen app to the printer; agents may add up to five test buttons during test runs (C-98). *Known:* no answer.

**30. Swim-lane diagrams (OXPD2-51).** *Why:* Kam called the sign-in paths critical; Kam's word is that Steve assigns this to Artur (C-80, w8). Wanted: one diagram per path (MFA and No-MFA, card, QR, BLE, security key, first-use self-registration). *Known:* no answer; the sign-in now goes to Microsoft's page as a full page (C-143, answer 1; C-144). *Unblocks:* the remaining sign-in paths on the panel.

**31. Starting a batch of printers (24 Nov pack Q13; no ticket).** *Why:* Kam passed this one to Steve on 2 December (Appendix B). *Known:* the server side of printer onboarding is built (pull requests 93 and 108, C-154, C-176); which tool customers use is question 4. Kam on the tool: it "currently helps in the initial setup but not relevant once printers are configured" (Appendix B). *Default meanwhile:* the tool only.

**32. The deployment tool's own work (24 Nov pack Q14; no ticket).** *Why:* Kam linked this to question 4 on 2 December (Appendix B). *Known:* the tool is not on the build list today. *Default meanwhile:* not on the build list until questions 4 and 31 are answered.

**33. Unattended registration on OXPd (24 Nov pack Q24; no ticket).** *Why:* Kam linked this to question 20 on 2 December (Appendix B). *Known:* see question 20. *Default meanwhile:* interactive registration only for release 1.

<!--PAGEBREAK-->

# Appendix A: dropped, already answered

Twelve questions from the last list (the 24 Nov pack) and from the open Jira tickets are left out because a later ruling or record answers them.

| Question as last asked | Status | Where it was answered |
|---|---|---|
| Q1. What printer and lab work may the build do without asking each time? | ANSWERED | C-98: "this printer is yours for the project. We can wipe it after. do what you need, install what you need, provision what you need" (27 Nov). OXPd 2 lab work waits on a device (question 28). |
| Q7. Should the OneDrive work package be re-sized? | ANSWERED (overtaken) | "Shared with me" and "Recent" were dropped (C-82, C-83, C-84) and OneDrive is now built in slices under the working-copy plan (C-94, C-105). |
| Q9. In phase 1, what shape is "hosted through Azure"? | ANSWERED | C-99 and C-101: in phase 1 the server runs in the client's own Azure, installed from the Azure Marketplace; on-site later. |
| Q10. Which packagings ship in release 1? | ANSWERED | C-99 and C-101: the Azure Marketplace deployment first; a local install is not phase 1. |
| Q12. Does the deployment tool also install the OXPd server? | ANSWERED (our reading) | C-99 and C-101: the server is installed from the Azure Marketplace, so the tool does not install it. |
| Q17. If Microsoft's sign-in cannot run on the panel, what then? | ANSWERED | C-143, answer 3: no phone-side alternative is built; it comes back with options only if the full-page test on the M577 fails. |
| Q18. Must older and newer printers use the same sign-in step? | ANSWERED | C-143, answers 1 and 3: Microsoft's page as a full page; no other route unless the M577 test fails. |
| Q21. Is a full-page sign-in acceptable if the frame is refused? | ANSWERED | C-143, answer 1: always a full page, never a frame; the landed sign-in already does this (C-144). |
| Q23. A token-free address on each customer's gateway for the phone relay? | ANSWERED (not needed) | C-143, answer 3: the phone route is not built, so the relay is not needed. |
| Q28. Which certificate authority does the lab use for the M577? | ANSWERED (in effect) | C-98 gives the project the M577; the mock client's own certificate authority was made on 30 Nov (C-155). Whether the M577 accepts a development root is a device test still owed (backlog item 103), not a question. |
| OXPD2-31. Do V4.4 customers see the Passkey button? | ANSWERED | The ticket records Kam's own "no"; the passkey is parked (C-86) and the v2 sign-in screen shows no passkey button (C-143, answer 5). The ticket can be closed. |
| OXPD2-42. If Mailflow showed quick messages, in which version? | ANSWERED (not needed) | Our own Mailflow guide shows them (C-82, OXPD2-41 closed); quick messages are not in the first release (C-143, answer 7). The ticket can be closed. |

Also not asked again: the 24 Nov pack's Q3 (pilot defect level) is question 7 and its Q29 (firmware updates) is question 8. OXPD2-33, OXPD2-39, OXPD2-41 and OXPD2-47 were closed on 24 November as answered by Datasec's own guides (C-82).

# Appendix B: answered by Kam on 2 December

Kam's words are quoted exactly as he wrote them in his note "Answers for OXPd" of 2 December. "Old" numbers are those of the list of 2 December (version 1).

| Old | Question | Kam's answer (verbatim) |
|---|---|---|
| 29 | Which card readers can the lab lend us? | "I have (photos attached, focus on these during initial build)." Removed from the list at Kam's word. His three photos show the labels of three readers: an HP Multi-protocol Proximity Card RFID Reader, model BOISB-1600-00, product X3D03B; an RF IDeas reader, model RDR-30581BKU; and an rf IDEAS reader, model RDR-80536BKU (read from the photos). |
| 32 | For older printers, does the shipped product use HP's OXPdLib library or our own client? | "our call.  What do you recommend.  I think we should use the OXPdLib unless you have a good reason not to" |
| 33 | Who runs the pilot: our build team, the Workpath team, or both? | "us first.  Workpath team gets it when we have done the initial test.  Intention is to deliver a fully working MVP to them no later than 15 Jan (tested and vetted by us).  They will then work with us" |
| 34 | Is HPAM's role as the sign-in for HP Advance and LRS VPSX in release 1? | "no unless its easy" |
| 35 | Is OneDrive personal (consumer accounts) in release 1? | "No.  this is a corporate solution.  OneDrive, and all other apps sign into the users corporate tenant.  Entra auth, entra token and azure / entra controlled accounts" |
| 36 | When scanning into a SharePoint library, does each tile (SharePoint, and OneDrive's "Shared libraries") keep its own behaviour of today? | "Mirror what is currently there.  If this is not clear from the code let me know" |
| 37 | Is QR sign-in without MFA offered on OXPd printers? | "yes, and other flows that are currently operational.  Exact copy of what is available through workpath.  If this is not clear from the code let me know" |
| 38 | Do you approve the six design differences from Workpath, DEV-14 to DEV-19? | "yes but note these so we know" |
| 39 | Is a Datasec-hosted licence server an allowed exception to "everything is deployed in the client's tenant"? | "no.  we will need to emulate the environment for testing.  During dev, you can use our setup in whatever way you need." |
| 40 | Does a runbook exist for moving a customer from Workpath to OXPd? | "No.  it is more likely to go the other way.  Corporate clients will have a either 1) OXPd only, 2)Workpath only, 3) mix of workpath and OXPd devices.  The solution needs to cater to all 3.  Ideally in a way that is invisible to the user" |
| 41 | In your brief, does "integration into intra-environments" mean "Entra environments"? | "yes" |
| 42 | Does the deployment tool only start and follow jobs, with the server doing the work on each printer? | "yes but it needs to be the most efficient path for admins and users while following the security rules set in Entra.  The deployment tool currently helps in the initial setup but not relevant once printers are configured" |
| 45 | For two servers in the client's Azure, do we use Azure's own load balancing in place of the designed virtual-IP pair? | "yes Azure" |
| 46 | When the server runs in the client's Azure, is Azure Key Vault its default secret store? | "yes with ability to configure different ones (this can be later phase if difficult)" |
| 47 | Does "we cannot interfere with the token management done by Microsoft" still let the server hold and refresh users' tokens? | "only if it is inline with best practice and Microsoft guidelines.  This is a hot topic of concern and 1) we cannot manage their tokens 2)cannot see their tokens.  If its in their environment, controlled by them and inline with what they do now, its fine" |
| 48 | May the server keep an encrypted copy of a newer (OXPd 2) printer's admin password? | "not if there is an alternative.  We are limited with how the printer works but best practice security is paramount" |
| 50 | Is the empty repository OXPD1 meant to receive anything? | "no" |

Passed on by Kam, now in the list above: old 43 ("this is for Steve M") is question 31; old 44 ("related to q4") is question 32; old 49 ("related to q20") is question 33.

# Sources read

The list of 2 December (version 1, 50 questions) and its sources; Kam's note "Answers for OXPd" and his three photos of 2 December; Jira OXPD2-1, the master question ticket (read 2 December 2026, read only). Nothing was sent, posted or changed in making this document.
