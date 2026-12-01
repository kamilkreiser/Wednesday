---
title: "OXPd: questions for the Workpath team"
subtitle: "For Kam's meeting with the team, Wednesday 2 December 2026. 50 open questions: 25 for the Workpath team, 6 for Steve, 19 for Kam."
---

Write the answer under each question. A short answer is enough: "yes", "no", "4", "Steve, by Friday". Questions 1 to 19 and 27 to 31 are already Jira tickets assigned to Steve and due Tuesday 8 December; an answer here can be copied into the ticket. Why each question is asked is in Full detail, after the questions.

# The Workpath team

**1.** Is the store build of HPAM and the phone app made from the 4.4.1 source unchanged, so that the card key in that source is the live key?

Answer: ____________________________________________________________

**2.** Which card-decoding routines made the card strings customers have stored today: the older family (firmware before Android 12) or the newer one (Android 12)?

Answer: ____________________________________________________________

**3.** Which Conditional Access policy templates do Workpath customers use?

Answer: ____________________________________________________________

**4.** Which deployment tool do customers get today: HP AuthSuite Manager 1.1.0 or the HPK Deployment Utility 3.0.0?

Answer: ____________________________________________________________

**5.** When can the authors of AuthSuite Manager walk us through it?

Answer: ____________________________________________________________

**6.** How does Workpath licensing work today?

Answer: ____________________________________________________________

**7.** What defect level does the team accept before it calls a pilot a success?

Answer: ____________________________________________________________

**8.** How does the team track new HP firmware and re-test the apps on it?

Answer: ____________________________________________________________

**9.** On a panel set to a language other than English, do OneDrive and SharePoint show their screens in that language?

Answer: ____________________________________________________________

**10.** In SharePoint 4.4.6, how many of a library's custom fields can be filled in at the panel when scanning?

Answer: ____________________________________________________________

**11.** In OneDrive, does pressing Back at the list of sites show a sign-out confirmation on a printer?

Answer: ____________________________________________________________

**12.** When can the team walk us through the panel's admin menu as customers use it?

Answer: ____________________________________________________________

**13.** Do the HID OMNIKEY 076B:5428 and Inepro 1DA6:0110 card readers work on a Workpath printer today?

Answer: ____________________________________________________________

**14.** Of the eight Universal Print behaviours listed in the ticket, which are intended and which are bugs?

Answer: ____________________________________________________________

**15.** Does Universal Print ever answer with an attribute group other than operation, job, printer or unsupported?

Answer: ____________________________________________________________

**16.** Is the admin password in the old OXPd 1 repository's README the live password of a lab printer?

Answer: ____________________________________________________________

**17.** Can the team send the field list of the job record the apps send to Log Analytics, or real exported rows?

Answer: ____________________________________________________________

**18.** Has any customer changed the data-collection rule or tables from the template?

Answer: ____________________________________________________________

**19.** Which queries do the customer reports and workbooks run?

Answer: ____________________________________________________________

**20.** How does today's unattended Universal Print registration from a stored account work?

Answer: ____________________________________________________________

**21.** Are Universal Print job status and page counts reported for Secure printers only, or for Direct and Standard as well?

Answer: ____________________________________________________________

**22.** Does any customer use HPAM as the sign-in for HP Advance or LRS VPSX?

Answer: ____________________________________________________________

**23.** If so, how many customers?

Answer: ____________________________________________________________

**24.** For which of the two?

Answer: ____________________________________________________________

**25.** Does the shipped Mailflow app send the mail body as plain text or as rich text (HTML)?

Answer: ____________________________________________________________

# Steve

**26.** Can you send the SHA-256 fingerprint of HP's development CA certificate (the public certificate in the HP SDK's certificates folder)?

Answer: ____________________________________________________________

**27.** What are the model and firmware of each printer in your lab?

Answer: ____________________________________________________________

**28.** When and where can we use a FutureSmart 6 printer that may be put into developer mode?

Answer: ____________________________________________________________

**29.** Which card readers can the lab lend us?

Answer: ____________________________________________________________

**30.** Where is the M577's setting "Enable HP home screen if OXPd app fails to load", or how is it set?

Answer: ____________________________________________________________

**31.** When can Artur deliver the swim-lane diagrams of every V4.4 sign-in path?

Answer: ____________________________________________________________

# Kam

**32.** For older printers, does the shipped product use HP's OXPdLib library or our own client?

Answer: ____________________________________________________________

**33.** Who runs the pilot: our build team, the Workpath team, or both?

Answer: ____________________________________________________________

**34.** Is HPAM's role as the sign-in for HP Advance and LRS VPSX in release 1?

Answer: ____________________________________________________________

**35.** Is OneDrive personal (consumer accounts) in release 1?

Answer: ____________________________________________________________

**36.** When scanning into a SharePoint library, does each tile (SharePoint, and OneDrive's "Shared libraries") keep its own behaviour of today?

Answer: ____________________________________________________________

**37.** Is QR sign-in without MFA offered on OXPd printers?

Answer: ____________________________________________________________

**38.** Do you approve the six design differences from Workpath, DEV-14 to DEV-19?

Answer: ____________________________________________________________

**39.** Is a Datasec-hosted licence server an allowed exception to "everything is deployed in the client's tenant"?

Answer: ____________________________________________________________

**40.** Does a runbook exist for moving a customer from Workpath to OXPd?

Answer: ____________________________________________________________

**41.** In your brief, does "integration into intra-environments" mean "Entra environments"?

Answer: ____________________________________________________________

**42.** Does the deployment tool only start and follow jobs, with the server doing the work on each printer?

Answer: ____________________________________________________________

**43.** Is a batch of printers started from the deployment tool only, with the server console showing status and repairing one printer?

Answer: ____________________________________________________________

**44.** Does the deployment tool's own work join the build list now?

Answer: ____________________________________________________________

**45.** For two servers in the client's Azure, do we use Azure's own load balancing in place of the designed virtual-IP pair?

Answer: ____________________________________________________________

**46.** When the server runs in the client's Azure, is Azure Key Vault its default secret store?

Answer: ____________________________________________________________

**47.** Does "we cannot interfere with the token management done by Microsoft" still let the server hold and refresh users' tokens?

Answer: ____________________________________________________________

**48.** May the server keep an encrypted copy of a newer (OXPd 2) printer's admin password?

Answer: ____________________________________________________________

**49.** Does OXPd offer today's unattended Universal Print registration from a stored account?

Answer: ____________________________________________________________

**50.** Is the empty repository OXPD1 meant to receive anything?

Answer: ____________________________________________________________

<!--PAGEBREAK-->

# Full detail

Each question in the same order: why we ask, what we already know (with its source), what the answer unblocks, and its Jira key. "C-" numbers are entries in the project's record of Kam's rulings (CLARIFICATIONS.md). The meeting pack of 24 November is "the 24 Nov pack".

## The Workpath team

**1. Card key (OXPD2-26).** *Why:* the card key compiled into the 4.4.1 source cannot be rotated without re-enrolling every card; Kam said the keys in the library are old and rotated, so the team confirms which key is live (ticket text). *Known:* no answer on the ticket (0 comments, Backlog, read 2 Dec). The card path is now built (pull request 113, C-180). *Unblocks:* card sign-in for real customer cards.

**2. Card-decoding family (OXPD2-27).** *Why:* the two families give different strings from the same card in 7 of 13 compared inputs; cards enrolled under the other family would read as unknown on every OXPd printer (nobody is signed in as someone else; people are refused) (ticket text; OXPD2-1 comment 41450, RP-1). *Known:* the build uses the older family. *Unblocks:* card sign-in matching what customers have enrolled.

**3. Conditional Access templates (OXPD2-32).** *Why:* today a policy for Android or iOS catches the printer; whether an OXPd printer matches the same platform is unmeasured. The ticket also asks for the "Passwordless MFA" fix as customers are given it. *Known:* no answer on the ticket. *Unblocks:* the authorisation evidence work (OXPD2-77) and the sign-in test on the M577 (OXPD2-72).

**4. Deployment tool customers get (OXPD2-34).** *Why:* "newer" points to the Manager by file date and to the Utility by version number. Kam asked for this ask to be "very specific": product name, version, where a customer downloads it, and whether the other tool is still given to anyone (ticket text). *Known:* no answer. *Unblocks:* questions 42 to 44.

**5. AuthSuite Manager walkthrough (OXPD2-35).** *Why:* four points: does it import existing .cfg files; how a package kind beside the six fixed Workpath ids could be added; its job database; its password and TLS handling. *Known:* whether the Manager reads .cfg files is unmeasured (ticket text). *Unblocks:* the size of the OXPd change to the tool.

**6. Licensing (OXPD2-36).** *Why:* four points, one answer is enough: does any customer run its own licence server; the licence portal's source; how a printer app checks its licence; what a Workpath printer does when its licence expires. Kam: "ask Steve M how it works" (C-80). *Known:* fielded printers appear to fall back to a 20-day temporary state, and the same is planned for OXPd (ticket text). *Unblocks:* the server's licence check, and question 39.

**7. Pilot defect level (OXPD2-37).** *Why:* Kam's aim is "as close to commercial ready as possible" with no number (24 Nov pack, Q3). *Known:* no answer. This also answers the 24 Nov pack's Q3, which is not asked again. *Unblocks:* the pilot's exit test.

**8. Firmware tracking (OXPD2-38).** *Why:* HP controls what reaches the printer, and new firmware can change what a printer sends; Kam asked "how do we stay up to date with updates" (C-61). *Known:* no answer. This also answers the 24 Nov pack's Q29. *Unblocks:* the re-test rule for new firmware.

**9. Panel language (OXPD2-40).** *Why:* English is the phase-1 language; the answer decides whether that is less than a full match. *Known:* no answer. *Unblocks:* localisation scope (OXPD2-17).

**10. SharePoint custom fields at the panel (OXPD2-43).** *Why:* the manual says four; the code has no limit. *Known:* no answer. *Unblocks:* the SharePoint scan screen (OXPD2-79).

**11. OneDrive Back and sign-out (OXPD2-44).** *Why:* the code has the screen; nobody has seen it on a printer. *Known:* no answer. *Unblocks:* OneDrive panel v2 (OXPD2-78).

**12. Panel admin menu walkthrough (OXPD2-45).** *Why:* DEV-15 and DEV-16 move card emulation and app settings to the server console (question 38); the team knows how often customers use them at the panel. *Known:* no answer. *Unblocks:* question 38.

**13. Two card readers (OXPD2-46).** *Why:* they stay in the reader table only if Workpath decodes them today. *Known:* no answer. *Unblocks:* the reader table.

**14. Universal Print behaviours (OXPD2-48).** *Why:* eight behaviours read from today's release code (none run), for example Acknowledge-Job carries no printer-uri and a failed open is never retried; the rebuild copies them unless told otherwise. The ticket lists all eight and one UUID question. *Known:* no answer. *Unblocks:* the Universal Print pages (OXPD2-81).

**15. Universal Print attribute groups (OXPD2-49).** *Why:* the reader now tolerates other groups; the answer says whether that path is ever used (OXPD2-1 comment 41450, RP-6). *Known:* no answer. *Unblocks:* closes a review point on the print-protocol reader.

**16. Old README password (OXPD2-50).** *Why:* it is treated as live and never copied; whoever owns that printer should change it. A yes or no and the printer's owner is enough; never the password itself. *Known:* no answer.

**17. Log Analytics job record (OXPD2-52).** *Why:* the field list (StatisticsJobData and Supply) exists only inside a compiled HP SDK, so our map of the report rows is unmeasured in 47 places. Kam: reporting stays Log Analytics only (C-143, answer 13). *Known:* no answer. *Unblocks:* reporting that matches what customers' reports read.

**18. Data-collection rule (OXPD2-53).** *Why:* a customer's live rule may differ from the template. *Known:* no answer. *Unblocks:* as 17.

**19. Report and workbook queries (OXPD2-54).** *Why:* our report rows must match what those queries read. *Known:* no answer. *Unblocks:* as 17.

**20. Unattended Universal Print registration (no ticket).** *Why:* a fleet can be registered today without a person present, from a stored account; our design registers interactively. *Known:* the registration call is built (pull requests 73 and 79, C-120, C-130); nothing unattended is. Not ticketed; 24 Nov pack W1. *Unblocks:* question 49.

**21. Universal Print counts (no ticket).** *Why:* this rests on an assumption in an analysis report, and decides whether DEV-17 (question 38) is a deviation at all. *Known:* Kam: "all reporting is done through microsoft log analytics" (C-80, w15), which says where reports go, not which printer types are counted. 24 Nov pack W2.

**22 to 24. HPAM for HP Advance or LRS VPSX (no ticket).** *Why:* the product documents this role today; it is in release 1 only if a customer uses it. *Known:* no answer; 24 Nov pack W3 to W5. *Unblocks:* question 34.

**25. Mailflow body format (no ticket; work in OXPD2-80).** *Why:* Kam accepted "plain text, recorded as a deviation until the Workpath team says what the shipped app sends" (C-143, answer 11). *Known:* the Mailflow library sends plain-text drafts (pull request 82, C-133). *Unblocks:* closes or confirms that deviation.

## Steve

**26. Fingerprint of HP's development CA (new; post on OXPD2-73).** *Why:* the release check for the 20 December build refuses a release publish until its deny-list holds the SHA-256 fingerprint of HP's development CA certificate, and the list holds none today (`build/denylist/dev_ca_sha256.txt`; open item 2 of the project's backlog; the release mode's "0 fingerprints is exit 2" is OXPD2-24). The deny-list is there so that HP's development CA can never ship inside a customer build: its private key and passphrase come with every copy of the SDK (architecture document 02). Our copy of that certificate sits beside HP's development private key, and our agents do not open that folder. *What we ask:* the fingerprint of the public certificate only (our analysis of HP's OXPd 2 SDK, Beta 10, names it `ExtSDKRootCA.pem` in `tools/certificates/`); never the `.key` file. One line on a Mac or Linux machine: `openssl x509 -in ExtSDKRootCA.pem -outform DER | shasum -a 256` gives the 64 characters in the form the deny-list takes. If the OXPd 1.x SDK carries a development CA of its own, its fingerprint as well. *Known:* Kam: "Utilisation of the work path team should go through Steve first" (C-80, w8). *Unblocks:* the release-mode publish of the 20 December delivery (OXPD2-73); everything else in that release work can be built now.

**27. Lab printers (OXPD2-28).** *Why:* fills the phase-0 kit: one FutureSmart 6, one FutureSmart 5 without Workpath, one FutureSmart 4.7 and one Workpath printer with the current suite. Kam: "Steve M has multiple printers and a full test lab. He will be in charge of testing" and "Final testing will be done against Datasec testing lab" (C-80, q1 and w7). *Known:* our own M577 is FutureSmart 5, firmware 5.10.0.7 (C-84). *Unblocks:* the final test plan.

**28. FutureSmart 6 in developer mode (OXPD2-29).** *Why:* every OXPd 2 claim is untested until one exists. *Known:* Kam on 30 Nov: "New printer is being sourced. Emulator is still being chased." (OXPD2-56, comment 41570). *Unblocks:* the 12 January OXPd 2 delivery.

**29. Card readers to lend (OXPD2-30).** *Why:* the card decoders are checked against known values only; real readers settle them. *Known:* Kam plugs one reader and one test card into the M577 by Monday 7 December (C-97; OXPD2-64). *Unblocks:* the other readers in the table.

**30. M577 home-screen setting (OXPD2-62).** *Why:* Kam asked for this action for Steve (C-84). It is needed before the project adds a home-screen app to the printer; agents may add up to five test buttons during test runs (C-98). *Known:* no answer.

**31. Swim-lane diagrams (OXPD2-51).** *Why:* Kam called the sign-in paths critical; Kam's word is that Steve assigns this to Artur (C-80, w8). Wanted: one diagram per path (MFA and No-MFA, card, QR, BLE, security key, first-use self-registration). *Known:* no answer; the sign-in now goes to Microsoft's page as a full page (C-143, answer 1; C-144). *Unblocks:* the remaining sign-in paths on the panel.

## Kam

**32. OXPdLib or our own client (24 Nov pack Q26).** Kam: "left for kickoff" (C-80, q32); no later ruling found. *Known:* our own OXPd 1.x client is built, and its reads ran on the M577 on 24 Nov (C-84); the target is HP's OXPd 1.9 once its SDK arrives (C-85). *Recommended before:* our own client.

**33. Who runs the pilot (24 Nov pack Q2).** No ruling found. *Known:* Kam: Steve is in charge of testing (C-80, q1); question 7 asks the team's threshold. *Recommended before:* jointly: Workpath owns the customer, the build team owns the fixes.

**34. HPAM for HP Advance and LRS VPSX in release 1 (24 Nov pack Q5).** Waits on questions 22 to 24. *Recommended before:* out, unless a customer you will sell to uses it.

**35. OneDrive personal (24 Nov pack Q4).** No ruling found. *Recommended before:* out: not a shipped product.

**36. SharePoint tiles (24 Nov pack Q6).** No ruling found. *Recommended before:* each tile matches its own Workpath app.

**37. QR sign-in without MFA (24 Nov pack Q20).** The customer's existing gateway does not check who sends an unlock message, so in No-MFA mode a QR message is a full sign-in. No ruling found. *Recommended before:* switched off on OXPd until the gateway is fixed.

**38. DEV-14 to DEV-19 (24 Nov pack Q25).** Phase 3 cannot exit until they are approved or struck; questions 12 and 21 feed DEV-15, DEV-16 and DEV-17. No ruling found. *Recommended before:* approve all except DEV-18, which waits for its test.

**39. Datasec-hosted licence server (24 Nov pack Q27).** Kam's later rulings put the server in the client's own Azure (C-99, C-101); the licence server is not covered by them. *Recommended before:* yes, as the one exception.

**40. Migration runbook (24 Nov pack W6; OXPD2-58, Kam's action).** Kam: "needs discussion. action on Kamil" and chose to take it at the kick-off (C-80, w29; C-81). The ticket is open with no comment.

**41. "Intra-environments" (24 Nov pack Q8).** No ruling found. *Recommended before:* Entra.

**42 to 44. The deployment tool (24 Nov pack Q11, Q13, Q14).** *Known:* the server side of printer onboarding is built (pull requests 93 and 108, C-154, C-176), as the default of question 42 assumed; which tool customers use waits on question 4. *Recommended before:* 42 yes; 43 tool only; 44 wait until 42 and 43 are settled.

**45. Two servers in Azure (24 Nov pack Q15).** The server now runs in the client's Azure in phase 1 (C-101). *Recommended before:* Azure's own load balancing.

**46. Key Vault in Azure (24 Nov pack Q16).** *Known:* the mock client environment already keeps its server's secrets in Key Vault (C-138, C-156); the product's default is not ruled. *Recommended before:* yes, in Azure.

**47. Users' tokens (24 Nov pack Q19).** *Known:* the server's Microsoft sign-in token code is built on the recommended reading (pull requests 62 and 91, C-106, C-152). No ruling found. *Recommended before:* the server may hold them.

**48. OXPd 2 admin password (24 Nov pack Q22).** Waits on HP's answer about what a reboot does (HP ask H8; Kam's message of 25 Nov is read as the asks sent, C-85). *Recommended before:* never stored until that is known.

**49. Unattended Universal Print registration (24 Nov pack Q24).** Waits on question 20. *Recommended before:* interactive only for release 1.

**50. The OXPD1 repository (24 Nov pack W7).** No ruling found. New work goes to the OXPd_2 repository meanwhile.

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

# Appendix B: open, not for tonight

Twelve engineering points from the 24 Nov pack's "for Kam alone, after the meeting" part. None needs the team; the build keeps each default until Kam says otherwise, and no later ruling answers them.

| 24 Nov pack | Point | Default meanwhile |
|---|---|---|
| Q30 | Adapter-to-core interface: before more printer work, or after the M577 first run? | After the M577 first run |
| Q31 | What "sealed" means for the secret store's key file on Linux | Owner-only key file |
| Q32 | DPAPI-NG descriptor for a stand-alone Windows server | None; the Windows test skips |
| Q33 | Descriptor for a two-server Windows pair | Not built |
| Q34 | Is the logging filter's cost acceptable (108 of 230 harmless events lose a value)? | The filter as built |
| Q35 | A ceiling on print-job fetches per document? | No ceiling |
| Q36 | Confirm HP's OXPd 1.x description files stay in the repository | They stay |
| Q37 | WS-Addressing default for older printers. PARTLY: the M577 answered over the 2004 version (backlog item 96, run of 24 Nov) | As built |
| Q38 | Judge the model and firmware before the write lanes? (work now in OXPD2-74) | Read, not judged |
| Q39 | Revisit strict reading at the first OXPd 2 run? | Strict |
| Q40 | Switch off Virtual Machine Platform on the simulator PC? | Nothing changed |
| Q41 | Move VMware on that PC to the free licence? | Nothing changed |

# Sources read

Jira OXPD2, all 86 issues and their comments (read 2 December 2026, read only), including the master list OXPD2-1 (24 comments) and the 30 tickets assigned to Steve (OXPD2-26 to OXPD2-54 and OXPD2-62; 26 open, 4 closed); the project's CLARIFICATIONS.md, every ruling from C-79 to C-189; BACKLOG.md open items 2, 96 and 103; the 24 Nov kick-off pack (v4); the 30 Nov review of Kam's OXPd 1.x feedback v1.1 and its 15 questions; the open decision card on the development CA. Nothing was sent, posted or changed in making this document.
