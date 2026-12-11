# COMMISSION B3065 (Tuesday s555, Fri 2026-12-11): ONE kit drafter for OXPd sign-in FLOW 2, the second phone app (our OXPd path). Datasec / OXPd_2. Read only, except your own output files.

## Why (Kam's words, live board, view=tuesday, verbatim)
- 17:25:56: the three flows; whole text in `/Volumes/Datasec_DEV/TUESDAY/0_Brain/reference/2026-12-11_kam-oxpd-three-flows/kam_1725_verbatim.txt` (READ WHOLE). Flow 2 = our phone app registers a BLE card the WorkPath way, then the same email shortcut to MFA.
- 17:49:43: "please build the second phone app (our oxpd path)  proximity works.  It has multiple levels.  NFC is absolute, authentication is not bad alternative.   Admin chooses whether to enforce one or the other."
- 17:49:47: "build it please"
Tuesday's reading (posted to Kam, bf-94b5b61e3959, his to correct): proximity works, with levels the ADMIN sets: enforce NFC (strongest) or allow phone authentication as the alternative. Name this reading in your kit; where Kam's words leave a choice open, it is a Question with a default, never a design fact.

## Read WHOLE
1. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3063_FLOWS-1-2-GAP-AND-LANES.md` (flow 1 = 6 lanes, flow 2 = 3 lanes incl. a conditional phone app; its line refs were taken at 894acec6: RE-MEASURE at today's main).
2. The kit shape and drafter rules exactly as the B3057 drafters followed them: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057_OXPD-UP-BUILD-OUT-FOUR-KIT-DRAFTERS_COMMISSION.md` and one finished kit as an example: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-11_B3057C_SEAT-X470_oxpd-up-pull-at-sign-in.md`.
3. The OXPd project rules: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/CLAUDE.md`; CLARIFICATIONS.md entries the B3063 doc cites.
4. Prior phone work, for the PRIOR-WORK CHECK: the existing phone sign-in (src/Datasec.Suite.Server/Oxpd1/PanelPhoneSignIn.cs, PhoneLink*.cs at main) and any phone-app code base the project holds (search the WHOLE project folder, not only the repo).

## Job
Draft the FIRST lane(s) of flow 2 as stampable kits, at most TWO kits, each disjoint by directory from the four live/queued Universal Print lanes (A X468, B X469, C X470, D X471: their OWNED and PARTITION lists are in their kits under the same briefs folder) and from PH X455. Name ids B3065A (seat X474) and, if a second disjoint lane exists, B3065B (seat X475). Server-side first (the admin's enforcement setting and the registration path a phone app calls), behind a setting OFF by default, against FAKES only. If a lane needs a native phone app codebase that does not exist in the project, do NOT invent one: write it as a Question with a default (default: hold the native app; build the server half and a test client) for Tuesday.
Outputs (beside the commission): each kit `2026-12-11_B3065<x>_SEAT-<X>_oxpd-flow2-<slug>.md` (<= 18 KB, ASCII, last line `READ-WHOLE-BY-TUESDAY: ____`) + `.measured` sidecar (run `python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py <kit>`, rc 0), and `2026-12-11_B3065_DRAFTER-REPORT.md` (PRIOR WORK, the partition against A-D and PH, Questions with defaults, what you did NOT measure), last line `DRAFT B3065: DONE`.

## Holds
No code written in the project; no git write verb in any project checkout (read with gh api -X GET, project GH_CONFIG_DIR, or a tarball into your own scratch); no device, tenant, Azure, Apple/Google developer account, HP or human contact; no Jira write. Every behaviour sentence cites file:line at the main sha you measured. No seat id or person name in product text.
