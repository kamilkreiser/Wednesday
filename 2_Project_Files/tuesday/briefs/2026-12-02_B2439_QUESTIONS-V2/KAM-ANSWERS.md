# Kam's answers to the OXPd question list of 2 December 2026 (version 1)

Source: Kam's Word note `Answers for OXPd` (attachment `f-8f7d5a0edddb_Answers_for_OXPd.docx`, 16943 bytes, live board 2026-12-02 10:37:04), text extracted with `textutil`; answers are quoted VERBATIM from that text, spacing and spelling as he wrote them (the extracted text is the source: `fleet/state/s359/d2439/answers.txt`). Question numbers and texts are those of `2026-12-02_B2436_WORKPATH-QUESTIONS/OXPd_Workpath_team_questions_2026-12-02.md`. Nothing here is paraphrased as a ruling; records seat to file as CLARIFICATIONS.

His doc answers questions 29 and 32 to 50 only; it gives no answer to questions 1 to 28 or 30 to 31.

## Q29

**Question:** Which card readers can the lab lend us?

**Kam (from doc, verbatim):** "I have (photos attached, focus on these during initial build).  "

**Note:** Answered and removed at Kam's word (board message 2 Dec: "remove Q29,"). The photos he names are three card-reader labels; see the photo transcription below.

## Q32

**Question:** For older printers, does the shipped product use HP's OXPdLib library or our own client?

**Kam (from doc, verbatim):** "our call.  What do you recommend.  I think we should use the OXPdLib unless you have a good reason not to"

**Note:** PARTLY: he states a preference (OXPdLib) and asks for our recommendation.

## Q33

**Question:** Who runs the pilot: our build team, the Workpath team, or both?

**Kam (from doc, verbatim):** "us first.  Workpath team gets it when we have done the initial test.  Intention is to deliver a fully working MVP to them no later than 15 Jan (tested and vetted by us).  They will then work with us"

## Q34

**Question:** Is HPAM's role as the sign-in for HP Advance and LRS VPSX in release 1?

**Kam (from doc, verbatim):** "no unless its easy"

## Q35

**Question:** Is OneDrive personal (consumer accounts) in release 1?

**Kam (from doc, verbatim):** "No.  this is a corporate solution.  OneDrive, and all other apps sign into the users corporate tenant.  Entra auth, entra token and azure / entra controlled accounts"

## Q36

**Question:** When scanning into a SharePoint library, does each tile (SharePoint, and OneDrive's "Shared libraries") keep its own behaviour of today?

**Kam (from doc, verbatim):** "Mirror what is currently there.  If this is not clear from the code let me know"

**Note:** Conditional: "If this is not clear from the code let me know".

## Q37

**Question:** Is QR sign-in without MFA offered on OXPd printers?

**Kam (from doc, verbatim):** "yes, and other flows that are currently operational.  Exact copy of what is available through workpath.  If this is not clear from the code let me know"

**Note:** Conditional: "If this is not clear from the code let me know".

## Q38

**Question:** Do you approve the six design differences from Workpath, DEV-14 to DEV-19?

**Kam (from doc, verbatim):** "yes but note these so we know "

## Q39

**Question:** Is a Datasec-hosted licence server an allowed exception to "everything is deployed in the client's tenant"?

**Kam (from doc, verbatim):** "no.  we will need to emulate the environment for testing.  During dev, you can use our setup in whatever way you need."

## Q40

**Question:** Does a runbook exist for moving a customer from Workpath to OXPd?

**Kam (from doc, verbatim):** "No.  it is more likely to go the other way.  Corporate clients will have a either 1) OXPd only, 2)Workpath only, 3) mix of workpath and OXPd devices.  The solution needs to cater to all 3.  Ideally in a way that is invisible to the user"

## Q41

**Question:** In your brief, does "integration into intra-environments" mean "Entra environments"?

**Kam (from doc, verbatim):** "yes"

## Q42

**Question:** Does the deployment tool only start and follow jobs, with the server doing the work on each printer?

**Kam (from doc, verbatim):** "yes but it needs to be the most efficient path for admins and users while following the security rules set in Entra.  The deployment tool currently helps in the initial setup but not relevant once printers are configured"

## Q43

**Question:** Is a batch of printers started from the deployment tool only, with the server console showing status and repairing one printer?

**Kam (from doc, verbatim):** "this is for Steve M"

**Note:** NOT ANSWERED: routed to Steve. Now question 31 of version 2.

## Q44

**Question:** Does the deployment tool's own work join the build list now?

**Kam (from doc, verbatim):** "related to q4"

**Note:** NOT ANSWERED: linked to question 4 (a Steve / Workpath question). Now question 32 of version 2.

## Q45

**Question:** For two servers in the client's Azure, do we use Azure's own load balancing in place of the designed virtual-IP pair?

**Kam (from doc, verbatim):** "yes Azure"

## Q46

**Question:** When the server runs in the client's Azure, is Azure Key Vault its default secret store?

**Kam (from doc, verbatim):** "yes with ability to configure different ones (this can be later phase if difficult) "

**Note:** Partly phased: other stores "can be later phase if difficult".

## Q47

**Question:** Does "we cannot interfere with the token management done by Microsoft" still let the server hold and refresh users' tokens?

**Kam (from doc, verbatim):** "only if it is inline with best practice and Microsoft guidelines.  This is a hot topic of concern and 1) we cannot manage their tokens 2)cannot see their tokens.  If its in their environment, controlled by them and inline with what they do now, its fine"

**Note:** Conditional answer.

## Q48

**Question:** May the server keep an encrypted copy of a newer (OXPd 2) printer's admin password?

**Kam (from doc, verbatim):** "not if there is an alternative.  We are limited with how the printer works but best practice security is paramount"

**Note:** Conditional answer.

## Q49

**Question:** Does OXPd offer today's unattended Universal Print registration from a stored account?

**Kam (from doc, verbatim):** "related to q20"

**Note:** NOT ANSWERED: linked to question 20 (a Steve / Workpath question). Now question 33 of version 2.

## Q50

**Question:** Is the empty repository OXPD1 meant to receive anything?

**Kam (from doc, verbatim):** "no"

## Photos (read from photo; three HEIC attachments of the same message, converted to JPEG)

All three show the underside label of a card reader lying on a blue-and-white fabric. No screens, no handwriting, no answer text. They belong to Kam's Q29 answer ("I have (photos attached, focus on these during initial build)").

1. `IMG_6111` (read from photo): HP "Multi-protocol Proximity Card RFID Reader". Model No: BOISB-1600-00. Product: X3D03B. Product of USA. Serial No: USE50937200. FW: WN5020500UHP380. Next line "[unreadable, cable covers the first character(s)]IR: 2020-03-I-00161". DC: 2517E. FCC ID: CNTBOISB160000. IC: 466I-BOISB160000. Lower label: HP Inc UK Ltd regulatory address (Reading), CMIIT ID 2016DJ6020, MSIP-CRM-hpi-BOISB-1600-00, Anatel 04568-17-01728, ICASA TA2016/2315. A 4-wire cable (red, white, green, black) is plugged into its connector.
2. `IMG_6112` (read from photo): RF IDeas. Model: RDR-30581BKU. FCC ID: M9MLC3XX8U. IC: 6571A-LC3XX8U. FW: LNC160800UBP700.H/LNR020300. DC: 1921Q. PCB-1066-0F. BGM113: LNB010700.s37. S/N: BT05E00142. "Contains FCC ID: QOQBLE113 IC: 5123A-BGTBLE113" (a Bluetooth LE module). The edge of a second black device shows at top right.
3. `IMG_6113` (read from photo): rf IDEAS (www.rfIDEAS.com). Model RDR-80536BKU (the small prefix before it [unreadable]). FCC ID: M9MRNA0200. IC: 6571A-RNA0200. DC: 2428QS. PCB-1125-04 / 1098-09. FW: WNC020506UPX70M.H. SN: W20H000061. COO: US. UKCA, CE marks; USB cable attached.
