# SOURCES for OXPd_Security_Architecture_DRAFT.md (commission B2520, 2026-12-03)

Drafted read-only between about 09:00 and 09:40 AEDT 2026-12-03. Repository read by `gh api -X GET` only
(`GH_CONFIG_DIR` = the OXPd project's own), at main **`0fc4f43e8e14dd3bf94a4d199878888dbfce5c94`**, then **re-pinned at about 09:45 AEDT to main `a0b323bfdcd858d5e3655ccaa5d88fec6105603f`** (2026-12-02T22:26:57Z, pull request 147, squash; its parent `c2e8a815` is pull request 146, merged 22:19:29Z). Compare `0fc4f43e...a0b323bf` (by GET) changes 11 files: `ci.yml` (only `FLOOR=140` to `FLOOR=146` at line 253), `build/release_guard.py` (docstring now lines 1-87; lines 12-26 unchanged), two `build/tests/` files, and seven Teams panel files. No other file cited by this draft changed, so every other line number holds at both commits. At the first read
(2026-12-02T21:44:25Z, pull request 145; the commits list showed `15ff0000` (144) and `030e7ac3` (143) below it;
one pull request open, 146; both 146 and 147 have since merged). Nothing was written outside this folder except the drafter's session scratchpad (fetched
files, a pandoc conversion of the reference document and a test render of this draft with it as `--reference-doc`,
rc 0). No Jira, card, mail, tenant, Azure, device or printer call. `Source_Documents/`, `3_Access_Keys/` and
`4_Credentials/` were not read.

## 1. Source catalogue (the short names the document uses)

| Short name | Source |
|---|---|
| main `<path>:<line>` | `datasecau/OXPd_2` at `a0b323bf`, raw file by `gh api -X GET repos/datasecau/OXPd_2/contents/<path>?ref=a0b323bf...` |
| Server README | main `src/Datasec.Suite.Server/README.md` (481 lines) |
| Entra README | main `src/Datasec.Suite.Identity.Entra/README.md` |
| Secrets README | main `src/Datasec.Suite.Secrets/README.md` |
| Sessions README | main `src/Datasec.Suite.Sessions/README.md` |
| SignIn README | main `src/Datasec.Suite.SignIn/README.md` |
| Oxpd2 README / Oxpd1 README | main `src/Datasec.Suite.Adapters.Oxpd2/README.md`, `src/Datasec.Suite.Adapters.Oxpd1/README.md` |
| Registration README | main `src/Datasec.Suite.UniversalPrint/Registration/README.md` |
| AdminApi UP README | main `src/Datasec.Suite.AdminApi/UniversalPrint/README.md` |
| deploy README / azbridge README | main `deploy/azure/README.md`, `deploy/azure/site/azbridge/README.md` |
| ServerHost.cs, PanelPathGuard.cs, LibraryWiring.cs, EntraOptions.cs, StateAction.cs, DenyList.cs | main, `src/Datasec.Suite.Server/ServerHost.cs`, `.../Panel/PanelPathGuard.cs`, `.../Composition/LibraryWiring.cs`, `src/Datasec.Suite.Identity.Entra/EntraOptions.cs`, `src/Datasec.Suite.Panel/States/StateAction.cs`, `src/Datasec.Suite.Logging/DenyList.cs` |
| release_guard.py, ci.yml | main `build/release_guard.py` (docstring lines 1-87 at `a0b323bf`), `.github/workflows/ci.yml` (260 lines) |
| 02 | `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Design/02_architecture.md` (1453 lines) |
| 05 | `.../Design/05_readiness-to-build.md` |
| CL | `.../1_Project_Definition/CLARIFICATIONS.md` |
| A6 | `.../Analysis/A6_product-behaviour-spec-from-docs.md` (HP's setup guide as recorded; read at 286-300, 341-367 for cross-check of PERM) |
| PERM | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2517G_graph-permissions/PERMISSIONS.md` (approved by the product owner 09:12 AEDT 2026-12-03, commission line 3) |
| UPA | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2517U_universal-print-on-oxpd/ANALYSIS.md` |
| GV-1 | gate review of the server hardening change (later pull request 143): `.../2026-12-03_B2514_verify/VERDICT.md`, and its `landing.txt` (the pull request body, Limits at lines 65-72) |
| GV-2 | gate review of the OneDrive round 2 change (pull request 144): `.../2026-12-03_B2515_verify/VERDICT.md` |
| GV-3 | gate review of the SharePoint round 2 change (pull request 145): `.../2026-12-03_B2516_verify/VERDICT.md` |
| GV-4 | gate review of the release-guard change round 1: `.../2026-12-03_B2511_verify/VERDICT.md` |
| GV-5 | gate review of the release-guard change round 2 (pull request 147), GO WITH FINDINGS @ 6698c54, findings N1-N6: `.../2026-12-03_B2519_verify/VERDICT.md` |
| Teams README | main `src/Datasec.Suite.Panel/Apps/Teams/README.md` (59 lines at `a0b323bf`; the back link at 11-18, from pull request 146) |
| Ruling of 08:28 on the client CA | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/daily_tuesday/2026-12-03.md:86` (card `datasec-oxpd-client-ca-out-of-first-change-1202` = a, "Keep it out of the first change") |
| Round 2 landed | pull request 147 by GET: `merged_at` 2026-12-02T22:26:57Z, `merge_commit_sha` `a0b323bf...`, one parent (squash); gate GV-5 |
| REF | the reference document named in section 4 below |

## 2. Claims, a line each (by document section)

### Front matter and BLUF
- No part has run on a printer or tenant: Server README:11-13; 02:25.
- Product shape, printer shows server pages: 02:13. Customer Azure, one server per site: 02:14. Secrets once on server: 02:18, 02:591.
- What is built on the OXPd 1.x path: Server README:3-13. Other apps not served: Server README:216, 380-381. No admin console: Server README:10.
- Approved permission set: PERM:69-83; approval: commission B2520 line 3. Code still names scopes: LibraryWiring.cs:154 (and 119-120). `.default` owed: PERM:85.
- Release chain: ci.yml; release_guard.py:1-87. Round 2 landed as pull request 147: see catalogue; limits GV-5 N1-N4.
- Biggest open items: UPA:12-13; 05:221; Server README:391-405.

### 0A
- One tenant per installation: 02:573. Template shape: deploy README:5-31, 81.
- Matrix rows: 02:591, 02:659 (printer holds no secret); 02:805 (CSA shared); 02:373 (no user data held); 02:16 (gateway, licence options); 02:377 (Log Analytics); 02:638 (licence gets no user data).
- Connections: Server README:20-23, 37, 98-125, 261-263, 337; 02:843, 02:887, 02:562; 02:17. No printer-to-Microsoft for our apps: 02:676.

### 1
- In scope: 02:425-439, 02:551-569; Server README:127-169, 171-281. Release split: 02:23; Server README:81-94.
- Exclusions: 02:17, 02:429, 02:24, 02:812, 02:543, 02:18, 02:723-724.
- Principles: 02:18, 591, 722, 642; PERM:1, 67-83; 02:731; Entra README:54-58; Server README:378-482.

### 2
- Components: 02:365-382; Server README:20-79, 294-295, 96-125, 171-281, 237-265, 380-381, 10; SignIn README:1-30; Sessions README:5-40; Entra README:8-20; Secrets README:1-42, 153-160.
- Trust boundaries: 02:620-646 (632-638 the boundary list, 642 the B1 rule, 672 no trust-all).
- Text diagram: drawn by the drafter from the connection table; no new fact.

### 3
- CSA set and shared fleet: 02:805, 02:16. No card numbers at rest: 02:370. Shared key carried by ruling: 02:653, 02:724. OQ-8: 02:653.
- App-only permissions and roles inferred: 02:789. Not reviewed: PERM:89. App token source and secret read: Entra README:16, 31, 59-61, 75-78. W1: 02:722; cert preferred: 02:652; cert credential built: Entra README:79-83.
- Card sign-in actor and binding: SignIn README:12-30; binding rule: 02:443. Not wired: ServerHost.cs (no `SignInActor` registration in lines 49-172, read whole). Designed card path: 02:371, 445-533, 685. No-MFA as is: 02:680, 02:723. Admin does nothing new: 02:775, 780-781.

### 4
- Phone app: 02:429; gateway does not bind, broadcast: 02:685, 02:726; OQ-10: 02:685.

### 5
- Panel sign-in design: 02:17, 02:423. Built route: Server README:137-160. PKCE, prompt=login, tenant addresses: Entra README:10, 28-35, 40-43; id token checks: Entra README:45-51. Limits: Entra README:107-109; Server README:406-407.
- Conditional Access: 02:778, 02:758.
- Token custody table: 02:659, 02:676; Sessions README:5-40 (15-18 handle, 20-22 refresh margin, 38-39 subject check); Entra README:52-61.
- Session end: Server README:192-203, 266-276, 119-122, 423-426, 434; GV-1 (e) (VERDICT.md:26).
- Admin console: 02:379, 02:646, 02:846.

### 6
- Server as connector, recommendation: UPA:7, 9. Registration design and three printers: 02:561; CL:82-86.
- Keys, record name, certificate rules: Registration README:12-13, 33-50, 52-83. Submit and poll: AdminApi UP README:13-68. Not built: UPA:48; AdminApi UP README:5-9.
- Device-token messages and holder: AdminApi UP README:27-40; Registration README:96-123.
- Most valuable store, key providers: 02:567, 02:658. Built providers: Registration README:130; Secrets README:158-160. Issuer unknown: Registration README:131-132. Token in memory: Registration README:153. Renewal question: UPA:73.
- Job path: 02:562-565, 02:681. Open: UPA:12, 39, 49, 66-70; 02:783. The reference document's statement on connector printers and badge release: REF section 6 (paraphrased; the Microsoft page it cites was NOT read by this drafter: UNMEASURED).
- Customer admin: 02:561, 02:799.

### 7
- Call table: PERM:23-46. Served or not: Server README:27-31, 216, 380-381.
- Approved set, reasons, Microsoft URLs: PERM:5-19 (URL table), 69-83, 50 (quote), 87.
- Built scopes: EntraOptions.cs:15; LibraryWiring.cs:154; Server README:319-323. `.default` and consent policy: PERM:1, 85.
- Switch-off design: PERM:85; 02:795. Launcher today: Server README:216.
- Admin steps: PERM:91-97; 02:775, 02:781; redirect address: Server README:319.

### 8
- Table rows: Entra README:75-78; Oxpd2 README:38-45, 111-112; Server README:111-114, 340, 343-346, 348-359, 298, 200-211, 249-252, 264; 02:655, 02:370, 02:373; Registration README:43-50.
- Store: Secrets README:17-35, 57-60, 155-160; design for pairs and restore: 02:578, 02:847.
- Logs: Server README:463; ServerHost.cs:64-66; DenyList.cs:5-11; not referenced by the host: `grep -c 'Datasec.Suite.Logging' ServerHost.cs` = 0 (control `Datasec.Suite.Secrets` = 1); design: 02:585.

### 9
- Ports and DNS: 02:843, 02:844, 02:667. N-5: 05:221. No NAT on OXPd 1.x: 02:906.
- Azure template: deploy README:5-8, 19-31, 33-36, 83-121.
- M577 and test: 02:25; azbridge README:3-17; deploy README:9-12, 71-75, 87-90.

### 10
- SEC-01: 02:756.
- Hardening table: Server README:36, 43-45, 76-77, 101, 184-187, 212-215, 237-246, 277-279, 317, 456-457, 463-470; ServerHost.cs:62-66, 94-101; PanelPathGuard.cs:5-11, 21-43, 61-74; StateAction.cs:15-23 (the `PanelLink` rule at 22-23); 02:372; GV-1 (VERDICT.md:18-24, 42-49, 56-59); GV-1 landing.txt:65-70; GV-2 (VERDICT.md:17-21); GV-3 (VERDICT.md:29-35).
- Certificates table: Server README:92-93, 338, 360-374, 474-477; 02:645, 02:660, 02:668-672, 02:858-859, 02:879; Oxpd2 README:86-88, 175-176; Oxpd1 README:25-27; release_guard.py:12-26; CL:2934; client CA ruling: daily note line 86 (records line owed, same line).

### 11
- 02:778 (inference stated as such), 02:377, 02:585, 02:762, 02:379, 02:685; Server README:463.

### 12
- 02:577-581; Server README:406-407, 432-433. Responsibility split: drafter's table from sections 7.5, 9, 6 (no new fact).

### 13
- Entra README:70-71; Server README:311-312; 02:567, 02:783.

### 14
- ci.yml:11-12, 33-35, 37, 41, 82-83, 98, 102, 106, 122-237, 251-260; release_guard.py:1-87 (limits 51-73, G4 and format limits 64-73); ci.yml:253 `FLOOR=146`; Server README:81-94; GV-4 (VERDICT.md:25, 31, 38-79); GV-5 (a)-(d), (f), N1-N4, N6; GV-2 F3 (VERDICT.md:51-54); GV-1 conditions (VERDICT.md:70). Round 2 landed: catalogue row.
- Section 7.1 Teams line: Teams README:11-18; pull request 146 by GET (`merged_at` 2026-12-02T22:19:29Z).
- Validations: 02:421, 441, 643; PERM report (`.../B2517G_graph-permissions/REPORT.md`, OWED line); 05:221; 02:783.

### 15 (swim lanes)
- WF-01: Server README:119-122, 127-169, 388-390. WF-02: 02:445-533; SignIn README:12-30. WF-03: Server README:184-265. WF-04: PERM:23-46; Server README:380-381; PERM:85. WF-05: 02:561; Registration README; AdminApi UP README. WF-06: 02:562-565; AdminApi UP README:27-40. WF-07: PERM:91-97. WF-08: Server README:266-276.
- The diagrams are the drafter's drawing of those sources in Mermaid; the blocks hold no `;` or `#`. **Now rendered** with mermaid 10.9.1 (jsDelivr CDN, headless Chrome) to `render/diagrams/`: all 9 blocks parse (WF-01 drawn in two parts, WF-01a and WF-01b, for legibility at A4 width).

### 16
- Each row cites its source in the table itself.

## 3. What was not checked (UNMEASURED by this drafter)
- No Microsoft page was re-read; every Microsoft statement is as the permissions review and the Universal Print analysis recorded it on 2026-12-03.
- No code was built or run; line numbers are of the raw files at `a0b323bf` (identical to `0fc4f43e` for every cited file except `release_guard.py` and `ci.yml`, see the header).
- Whether CodeQL is configured as GitHub default setup (no CodeQL workflow file is in `.github/workflows/`; the tree holds `ci.yml` only): the gate reviews record its `Analyze (csharp|python|actions)` checks on pull requests and main.
- The 02 line numbers used by PERM (e.g. 02:737 for the first-run check) differ from the current file; this draft cites the current file (02:795).

## 4. Layout followed (LAYOUT)

Reference: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/kam_attachments_1203/f-ef2a44d1bb5a_HPAS_Enterprise_Architecture_Security_Reference_Design_Whitepaper_-_v1.2.docx`
(converted with `pandoc -t gfm` in the scratchpad: 1388 lines, 10 images; read whole; its text was not copied).

**Its structure:** front matter = logo, product name, document title, a one-line strapline of three themes separated by `|`,
a three-column document-control table (DOCUMENT ID, VERSION / DATE, STATUS), a company and edition line, a one-cell
document-use classification box; then a table of contents (Heading 1 and 2). Heading 1 sections, numbered: Executive
design position; 0A deployment and data-location baseline (with "Figure 0A" component matrix and a no-east/west
control table); 1 Requirements and scope (1.1 outcomes, 1.2 exclusions, 1.3 principles table); 2 Enterprise logical
architecture (two figures, 2.1 component catalogue with a Status column, 2.2 trust boundaries table); 3 Identity and
badge governance (3.1-3.3); 4 Mobile app and Intune (4.1); 5 Authentication, CA and token service (5.1-5.3, a token
artifact table approved/prohibited); 6 Universal Print (mode table, 6.1); 7 Microsoft 365 capture (destination table,
7.1); 8 Data classification (8.1); 9 Network (source/destination/protocol/review table); 10 Shared device and audit
(10.1, 10.2); 11 Logging; 12 Resilience (12.1 responsibility split); 13 Government tenants; 14 Validations (V-01..V-10
table); 15 Workflow specifications WF-01..WF-07 (each a two-column stage/checkpoint table); 16 Conditional Access
matrix; 17-28 deeper appendices (privileged assignment, Universal Print OEM, workload controls, device baseline,
SOC, runbooks, control mapping and open questions 23.1, release statement, interface contracts, permission register,
government matrix, claim-to-evidence traceability); then "verified Microsoft references" and "References and
provenance" (bracketed ids [M1], [MS01]).
**Tables:** three-column (sometimes four) with bold header row, short cells. **Swim lanes (images 4-10):** one figure per
workflow, title "WF-0n  <name>" in navy, five lanes as navy rounded header boxes (e.g. WF-02: Employee, HPAM / MFP,
CSA lookup, Entra ID / CA, Release service), dotted lifelines, alternating light lane shading, blue request arrows
and a green final arrow back to the user, a self-arrow for a local step, and a one-line footnote "Reference flow;
... require validation". Flows: WF-01 badge enrolment, WF-02 returning badge, WF-03 phone QR/BLE, WF-04 Microsoft
resource token, WF-05 Universal Print Anywhere, WF-06 scan to M365, WF-07 shared-device logout.

**What this draft follows:** the same front matter (title, strapline, three-column control table, edition line,
one-cell use note) plus a version table and a "how to read" mark table; the same section order and numbering for
Executive position, 0A, 1 to 14 (merged where we have less: 10 holds session end, server hardening and
certificates; 14 holds release, supply chain and the validations table); section 15 as swim lanes WF-01 to WF-08
in Mermaid sequence diagrams (lanes: User, Printer panel, HP device services, Datasec server, Entra ID, Microsoft
Graph, Universal Print, as each flow needs), each with a one-line Built/Designed mark in place of the reference's
footnote; section 16 is the single limits and open-questions table (the reference's 23.1, made a table with
owner and tracking); References last. **Added where the reference has none:** the Built/Designed/Open mark on every
row, the "which side starts each connection" table (in place of the no-east/west table), section 7's approved
permission set and admin-consent steps, section 10.2 server hardening, section 14 release chain. **Left out for this
draft** (little or no source yet): the reference's sections 16-28 as separate appendices (Conditional Access matrix,
SOC detections, runbooks, control-framework mapping, government matrix, traceability); they are candidates for
version 0.2. Headings are plain `#`/`##`; tables are simple pipe tables; a pandoc render with the reference as
`--reference-doc` ran rc 0.
