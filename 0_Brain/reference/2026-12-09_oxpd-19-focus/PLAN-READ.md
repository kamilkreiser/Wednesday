# B2908 PLAN READ: OXPd 1.8 / 1.9 focus to a working copy on the M577 (read-only)

Written for Tuesday s512 by a planning reader, Wed 2026-12-09 (after 15:39). Read-only: no build, run, push, device run, Azure, Jira or message. The only write is this file, plus scratch files in the session scratchpad (`/private/tmp/claude-501/s/930016996248/scratchpad/b2908/`: the 1.9 jar pulled out of HP's zip, its WSDL folder, and the 35 committed contract files, used for the byte comparison below).
Marks: **MEASURED** (I ran the instrument named), **DERIVED** (follows from measured facts by reasoning), **RELAYED** (taken from a record and not re-checked), **UNMEASURED**.
`<P>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`. `<W>` = `/Volumes/DEV-Working/Datasec/WIP/OXpd1.9`. `<CL>` = `<P>/.tools/b2891a-x398/clone` (a seat's clone that holds main).

## FOUND

**F0. The project checkout is stale. Main was read from a seat clone (MEASURED).** `git -C <P>/2_Project_Files rev-parse main origin/main` gives `7e1a01cf` for both (2026-11-20 "Initial commit"), and the checkout is on branch `b1764/wp03-ci-skeleton`. `ls-remote origin refs/heads/main` gives `23369c110b64…`, matching the commission. Of the clones under `<P>/.tools/*/clone`, only `<CL>` holds 23369c11 (`cat-file -e`). Every code claim below is `git -C <CL> show/grep/ls-tree 23369c11`. No fetch was run.

### Q1. What main targets for the M577, and what is built vs stubbed

- **Protocol: OXPd 1.x, SDK 1.8.4.1 (MEASURED).**
  - `contracts/oxpd1/README.md:8`: the 35 files under `contracts/oxpd1/hp/` are "the entries `META-INF/wsdls/<folder>/<file>` of `OXPdLib-1.8.4.jar` in HP's SDK 1.8.4.1 package". Jar sha256 `f2bb325f…` (`:10`).
  - The same SDK is named at `src/Datasec.Suite.Adapters.Oxpd1/README.md:216,222,268`, `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md:316,325` and `src/Datasec.Suite.Server/README.md:232`.
  - The `git grep -i` for `oxpd ?1\.[0-9]|1\.9\.0|OXPd1\.9` over src, contracts, build and packaging found no 1.9 string. Those 8 lines are its only hits, and every one says 1.8.4.1.
  - The services the client is built on (namespaces in `inputs.sha256`): DeviceInfo, Authentication and AuthenticationAgent, Authorization (all 2013_03_01); Accessories with its callback, Scan with its callback, Test, CertificateManagement and UIConfiguration (all 2010_04_14).
  - The client is Datasec's own SOAP 1.2 code (`02_architecture.md:366`, "the OXPd 1.x client on main is Datasec's own"). It is not HP's OXPdLib: C-192 records that OXPdLib 1.8.4 failed TLS against the M577 (RELAYED, `CLARIFICATIONS.md:2536`).
- **Edition (MEASURED, `Server/README.md` "Editions"):** `-p:SuiteEdition=oxpd1` builds the OXPd 1.x edition, without the Oxpd2 adapter or the `/oxpd2/` routes. CI publishes `out/linux-oxpd1` and `out/windows-oxpd1`. Release mode exits 2 until the dev CA fingerprint is in `build/denylist/dev_ca_sha256.txt`.
- **Built vs stubbed, from `src/Datasec.Suite.Server/README.md:3-20` (MEASURED text; every behaviour in it is proved against fakes only, and the README says "No device has been called by this host"):**

| Feature | On main | Device-proven? |
|---|---|---|
| OXPd 1.x agent route `/oxpd1/agents/authentication` (callback credential check, 4 s bound) | built | UNMEASURED end to end. Lab verbs registered buttons on the M577 (RELAYED, C-343). |
| Sign-in hub: Microsoft sign-in on the panel | built | **failed at the M577** on 2026-12-06 with the general error page (owed 382, RELAYED). For OXPd 1.x it is superseded by the phone sign-in (C-337). |
| Phone sign-in link | **half**: PR 274 (b17d661, today 13:47) makes a one-time link and shows it as the QR. The commit message reads: "after this commit the QR leads to a path the host does not serve yet (/p/<link>), and nothing completes a sign-in until the link's phone page and callback land." | In flight: X398 (`B2891A…phone-link-routes`), X399 (`B2901A…xsite-post`). The 2026-12-08 printer test (device-code path) was refused by Microsoft (owed 420, the account not in the app's tenant) and had a flicker and a QR fault (421, 422) (RELAYED). |
| OneDrive browse, scan to folder, print from OneDrive over IPP | built | No (fakes and loopback only) |
| SharePoint: read pages, library-folder scan | built | No |
| Teams: read pages, channel scan | built | No |
| Mailflow: read pages, new message | built | No |
| Universal Print: pick page, pull dialog, auto-release settings | built **over no job source**: "the pick page and the pull dialog answer that the list is unavailable, and no release reaches the service" | No |
| Registry (no database start), admin API, writing a device's callback credential into its agent record | **not wired** (README:15-18) | n/a. Lab operator verbs stand in (`oxpd1-onboard-agent`, `oxpd1-enrol-panel-key`). |
| Card tap sign-in (WC-1) | Libraries exist (`Datasec.Suite.Cards`, `Datasec.Suite.Identity` CSA store, `Adapters.Oxpd1.Agents/Accessories`). The host does not use them: `git grep -c -E 'CardLookup\|ICardIdentityService\|CsaStore'` in `src/Datasec.Suite.Server` = **0**, control `Mailflow` = 59. | No. A reader on the M577 is UNMEASURED (OXPD2-64 was due 2026-12-07, RELAYED `history.md:430`). |

### Q2. "The initial 1.9 build" in the project's own records

- **Not found as a phrase (MEASURED).** `grep -o -i -c` counts: `initial (oxpd )?1\.9 build` = 0 and `1\.9 build` = 0 in each of `03_plan-of-attack-and-build.md`, `BACKLOG.md`, `CLARIFICATIONS.md` and `02_architecture.md`. Positive control `OXPd 1` = 122 / 135 / 98 / 163. Only `initial build` hits, twice, at `CLARIFICATIONS.md:2468,2520` (C-191, "focus on these during initial build", about the three card readers).
- **Nearest named milestone (MEASURED quotes):**
  - Kam's s4 "OXPd 1.9 by 20 Dec OXPd 2 by 12 Jan" (`CLARIFICATIONS.md:896`, C-80).
  - The plan row "**Sun 20 Dec: OXPd 1.x build (the last weekday before it is Fri 18 Dec)**" (`03_plan-of-attack-and-build.md` §0.5.2 week 4).
  - C-85 (`CLARIFICATIONS.md:1132-1146`): "Target HP's 1.9 … H7 asks HP for the 1.9 SDK; design updated once it arrives". The 02/03 text still says to build on 1.8.4.1 (`03:499`, `02:266`; owed 140 at `BACKLOG.md:1070`).
- **Reading (DERIVED):** "the initial 1.9 build" most plausibly means the first OXPd 1.x edition built from main once the 1.9 SDK is taken in, and run on the M577. That is the s4 / 03 week-4 milestone, now with the SDK in hand. Tuesday's board reading (bf-8cb575d6092b, RELAYED from the daily note 15:38) has the OXPd 2 simulator self-test come after it.

### Q3. 1.8 vs 1.9 from HP's documents on disk

- **The SDK package arrived today (MEASURED `ls -la <W>`):** `hp-ext-XX-oxpd-1.9.0.x07.zip` (19,568,073 B, 2671 files, 09:17), the demos 1.10, the cloud-auth pull-print demo 1.0 and `hp-ext-oxpd-simulator-1.4.x03.zip`. The daily note at 09:17 says Tuesday downloaded them (RELAYED). `grep -o -i -c` for `1\.9\.0\.x07` and `OXPdLib-1\.9` = 0 in the project's BACKLOG, CLARIFICATIONS and history (control `1\.8\.4\.1` = 4 / 4 / 0). **The project records do not yet know the package is in hand**, so owed 140 can now be discharged.
- **What 1.9 adds (MEASURED, `<W>/1.9.0 Release Notes.txt`):**
  - Dated February 9, 2026 (`:7`). "The first fleet release to support the full OXPd 1.9 feature set is FutureSmart 4.7" (`:28`).
  - The .NET library is renamed: legacy to `.NETFramework`, `.NETCore` to `.NET` (`:35-36`).
  - **Action Service**, "replacing the legacy Callback Operation service", with filtering and polling "in public cloud and zero trust environments" (`:38`).
  - **Security Service**, "cryptographic signatures … between devices and solution-hosted OXPd agents" (`:39`).
  - The package holds `OXPdLib/DotNet/bin/Release/net8.0/OXPdLib-1.9.0.dll`, a net48 build, `Java/lib/OXPdLib-1.9.0.jar`, `DotNet/EnhancedSecurity/*` (HMAC, message inspectors) and example agents including `ActionAgentService` (`unzip -l`).
- **NEW, MEASURED: the 35 contract files main is built on are unchanged in 1.9.0 apart from line endings.**
  - Method: I pulled `OXPdLib-1.9.0.jar` out of the zip into the scratchpad (sha256 `c900d787…2966`) and unzipped its `META-INF/wsdls/`. For each of the 35 paths in `contracts/oxpd1/inputs.sha256` I compared it with the 23369c11 blob.
  - Raw sha256: 0 same, 35 different. After removing CR and any BOM, `diff` gives **0 changed lines for all 35**. Positive control: authentication.xsd against scan.xsd = 7713 lines.
  - Cause: 1.8.4.1's files are CRLF and 1.9.0's are LF. authentication.xsd has 284 CRs and 18,083 B in 1.8.4.1, 0 CRs and 17,799 B in 1.9.0.
  - New in the 1.9 jar: `service_action_2025_01_29`, `service_actionagent_2025_01_29`, `service_security_2025_01_29`, `domain_action_2025_01_29`, plus `pushprintcontrol(agent)_dev`.
  - This corrects the 09:17 daily-note line ".wsdl and .xsd by name 0". The WSDLs are inside the jar, not loose in the zip.
- **Which 1.9 additions the project's features need (DERIVED):** none for the LAN working copy. Action and Security appear 0 times in the OXPd 1.x code: `git grep -i -c` for `callbackoperation` and for `service_action|service/action|ActionAgent` in src = 0, and all 32 hits for `service_security|SecurityAgent` are in `src/Datasec.Suite.Adapters.Oxpd2/Generated/Security/` (OXPd 2 code). The control `Accessories` = 381. Security and Action matter later, if the server talks to printers from a public cloud (the release notes' own words).
- **The M577 at 5.10.0.7 supports 1.9 services (MEASURED, with DERIVED support):**
  - The configuration page saved on 2026-11-24 (`<P>/.tools/b2044/ews/m1/m04__…ConfigurationPage.html`, tags stripped) reads "Firmware Bundle Version: 5.10.0.7 Firmware Revision: 2510156_069175 Firmware Datecode: 20260828 … HP FutureSmart 5".
  - The discovery tree from the same run (`m07__DevMgmt_DiscoveryTree.xml.html`) lists `service/action/2025/01/29` and `service/security/2025/01/29`, beside the 2010 and 2013 services main uses.
  - DERIVED: FS5 is above the 4.7 minimum and the device advertises the 1.9-only services. Whether every 1.9 operation works on it is UNMEASURED.
  - The OXPd 1.x upper bound "up to and including FutureSmart 5" is RELAYED from `FIRMWARE.md:17`.
  - The M577 appears on HP's compatibility guide (`…/OXPd1-NET-Java/Docs/sdk-compatibility-guide.md:133`, Java/.Net X, JavaScript X).
- **Is 1.8 on disk? Yes (MEASURED):**
  - SDK 1.8.4.1 throughout the code (above).
  - `02_architecture.md:15` "OXPd 1.8.4.1 (FutureSmart 4.7 to 5, SOAP)", `:50` (P16 OXPdLib kept), `:264` "None; no HP approval for 1.8".
  - `CLARIFICATIONS.md:258`, a print of the empty repository "HP Authentication Suite OXPD V1.8".
  - `<W>/hp-ext-oxpd-demos-1.9/Manifest.txt`: `OXPdLib-1.8.4` = 110.
- **Not readable:** `<W>/Understanding the HP OXPd 1.9SDK.docx` is `CDFV2 Encrypted` (`file`), one of the labelled documents. Its content is UNMEASURED.
- **Simulator (MEASURED `unzip -l`):** `OXPdSimulator/Simulator/bin/Release/OXPdSimulator.exe`, started by `Start.bat`, so it is a Windows program. It has Action and Security test responses. No Windows host for it is named on disk (UNMEASURED).

**Answer to "what 1.8 and 1.9 means for the build" (DERIVED):** the wire contract for every service the M577 copy uses is the same in 1.8.4.1 and 1.9.0. "Focus on 1.8 and 1.9" is therefore one OXPd 1.x edition. Moving it to 1.9 is a provenance re-pin (the files' source and the CRLF to LF bytes), not a protocol change.

### Q5. Self-test vs human test (the M577 is ON; device runs allowed per the product owner's 2026-11-27 word, RELAYED C-96)

- **Seats can do these themselves:**
  - Read-only device reads: discovery, DeviceInfo, `oxpd1 … --read GetScreenCapture` for a panel screenshot (Lab README:27).
  - Register or unregister buttons and agents (`oxpd1 write --execute`, lab verbs).
  - Print one synthetic PDF (`print … --execute`, paper comes out).
  - Start a scan from the panel route. The scan returns an empty platen page or whatever paper is in the ADF. Whether an empty-platen scan is useful is UNMEASURED.
  - Drive the phone sign-in **if a seat may open the QR's `/p/<link>` URL in the Mac's browser as the phone** (the QR is decoded from GetScreenCapture) and sign in as the tenant test user. This is UNMEASURED and needs a ruling (Q8 below).
  - OneDrive browse after sign-in, if the panel can be driven. **Pressing panel buttons remotely is not on main** (no verb found in the Lab command list: echo, print, probe, oxpd1). So a seat cannot tap the panel, and the panel half of every journey needs a person. DERIVED.
- **A person is needed for:**
  - Every panel touch (start sign-in, browse, choose folder, press scan, press print).
  - A real phone scanning the QR.
  - Paper on the glass for a real scan.
  - The card tap (WC-1) and the second tap to sign out.
  - Judging the layout and time-outs (owed 383).
  - The MFA prompt on the test user's second factor, if it is on a phone.

## TESTED (commands run, outputs as seen)

- `git -C <P>/2_Project_Files --no-optional-locks ls-remote origin refs/heads/main` gives `23369c110b648b4bf2f86bbfc705066863edc576`. Local `main` = `7e1a01cf…`.
- `git -C <CL> log -5 23369c11` shows 23369c1 (#275, 14:52), b17d661 (#274), 9a57f35 (#273), 326ff88 (#272), 586ff29 (#271).
- `unzip -l <W>/hp-ext-XX-oxpd-1.9.0.x07.zip | tail -1` gives `84276432 … 2671 files`.
- The 35-file comparison (Q3) printed `same=0 diff=35 missing=0 total=35` raw, and 35 rows of `0` after CR/BOM normalisation. Control 7713.
- Discovery tree: `grep -o -i -E 'service/[a-z]+/20…' | sort -u` gave 15 services, including action and security 2025/01/29 and callbackoperation 2019/11/11.
- `file "<W>/Understanding the HP OXPd 1.9SDK.docx"` gives `CDFV2 Encrypted`.

## HOW

Read: `<P>/CLAUDE.md`; CLARIFICATIONS.md by grep plus the line ranges cited; BACKLOG.md items 103, 118, 140, 382, 383, 395, 420-422; 03 §0.5.2; 02 lines 15, 50, 243-266, 366; history.md top entries; the newest STATUS heads (X388-X398); B2154 and B2156 (heads and section C); Tuesday's 2026-12-09 daily note lines 132-172; `FIRMWARE.md`. HP files were read only by `unzip -l` / `unzip -p` into the scratchpad. Nothing was written in `<P>` or `<W>`. No file under 3_Access_Keys or 4_Credentials was opened. One `ls-remote` ran through the repository's configured ssh command, which names the deploy key path. I did not open the key file.

## LANES

Target: **WC-0 by Fri 18 Dec** on the M577: phone sign-in, OneDrive browse, scan one page into a folder, print a PDF from OneDrive, sign out. **WC-1** (card tap) is a stretch to Wed 23 Dec. The size scale is B2154's: S about 1 builder-day, M 2-3, L 4+.

| # | Goal | Owns (disjoint) | Depends on | Size | Printer | PO |
|---|---|---|---|---|---|---|
| **L1** | Finish the phone-link sign-in: `/p/<link>` phone page and callback (X398), cross-site POST (X399), flicker fix (421). A sign-in completes against the test tenant. | `src/Datasec.Suite.Server/Oxpd1/{PanelPhoneSignIn,PhoneLink}.cs`, `src/Datasec.Suite.Panel/Hub/`, their cells in `tests/`; `src/Datasec.Suite.Server/README.md` (sole owner this wave) | in flight | M | to prove | yes: a test account that is in the app's tenant (owed 420) |
| **L2** | **1.9 re-pin** of the OXPd 1.x contracts: replace the 35 files with the 1.9.0 jar's (LF bytes, new sha256 list, jar sha256 `c900d787…`), add the Test callback pair only if needed, and move the README, contract cells and Lab README from "SDK 1.8.4.1" to "1.9.0 (services unchanged from 1.8.4.1)". No Action or Security client. | `contracts/oxpd1/`, `tests/Datasec.Suite.Adapters.Oxpd1.Tests/ContractTests.cs` (+ any count pins), `src/Datasec.Suite.Adapters.Oxpd1/README.md`, `src/Datasec.Suite.Lab/Commands/Oxpd1/README.md` | none | S | no | no (C-85 rules "Target HP's 1.9") |
| **L3** | Panel time-outs (383) and the entry page as the default path (384) | `src/Datasec.Suite.Panel/States/`, `src/Datasec.Suite.Panel/{PanelShell,PanelFrame,PanelProfile}.cs`, `src/Datasec.Suite.Server/Panel/{PanelSessions,PanelSessionEnder}.cs` | none | S-M | no (check at L6) | no (C-323 already gives the ask) |
| **L4** | **"Initial 1.9 build"**: build the OXPd 1.x edition from main after L1+L2, redeploy the lab test server, re-register or verify the M577's buttons against it, and capture a GetScreenCapture | `build/`, `packaging/`, `deploy/` (read), run folder under `<P>/.tools/<lane>/` | L1, L2 (L3 if landed) | S | yes (registration, read) | no (a deploy inside `oxpd2-dev-rg` follows earlier seats X325/X326 practice, RELAYED; Tuesday confirms the grant) |
| **L5** | **Agent self-test on the M577** (WC-0, the parts a seat can drive): discovery and agent reach; phone link via the Mac browser (if Q8 = yes); one IPP print; screenshots of each panel state reached; frame recorder on | run folders and STATUS only; fixes go back to the owning lane | L4 | S | yes | only Q8 |
| **L6** | **Human test session 1** (Kam at the printer, Thu 17 Dec): phone sign-in on a real phone, OneDrive browse, scan one page into a folder, print a PDF, sign out, layout and time-outs. Evidence per exit check E1.2 and E1.4-E1.8 on 1.x. | STATUS / Briefs record only | L5 | S (1 session) | yes | **yes (a person)** |
| **L7** | **Card tap sign-in wiring (WC-1)**: the host takes the Accessories card read, looks up the CSA store and signs in. A second tap signs out. Minimal enrolment. | `src/Datasec.Suite.Server/Oxpd1/{AgentHandlers,SignInFlow,AgentRoute}.cs` and new `Server/Oxpd1/Card*.cs`; `src/Datasec.Suite.Adapters.Oxpd1.Agents/`; `src/Datasec.Suite.Cards/`; `src/Datasec.Suite.Identity/`. `ServerHost.cs` is shared with L1: L7 rebases after L1 lands. | L1 landed | L | yes (reader) | yes: a reader and a test card on the M577 (OXPD2-64) |
| **L8** | Records: discharge owed 140 (02/03 text from "build on 1.8.4.1" to the 1.9 finding above), copy `FIRMWARE.md` into the project, record the package's arrival and the byte comparison | `<P>/1_Project_Definition/`, `<P>/BACKLOG.md`, `<P>/5_Project_History/` (records seat only) | none (cite L2 when landed) | S | no | no |
| **L9** | Stretch, after L6 passes: device runs of SharePoint library scan, Teams channel scan and Mailflow read on the M577 | run folders; fixes to the owning app lane | L6; a Teams team and a SharePoint site in the tenant | M | yes | yes (a person at the panel) |
| **L10** | **AFTER the initial 1.9 build (L4):** all OXPd 2 work: X400 (held, inbound vendor JSON), `src/Datasec.Suite.Adapters.Oxpd2/`, `contracts/oxpd2/`, `src/Datasec.Suite.Server/Oxpd2/`, and the OXPd 2 simulator self-test (HPExtSim 6.40 needs nested VT-x VMware, `FIRMWARE.md:19`) | those paths | L4 | M-L | no (the M577 is FS5 and cannot run OXPd 2) | no |

**Schedule sketch (DERIVED, not a commitment):**
- Wed 9 to Fri 11 Dec: L1 lands, L2 and L8, L3 starts.
- Mon 14 Dec: L4, the initial 1.9 build on the lab server.
- Tue 15 Dec: L5 agent self-test, fixes.
- Wed 16 Dec: L7 continues in parallel, L10 opens.
- Thu 17 Dec: L6 human session 1.
- Fri 18 Dec: fixes and a re-run, WC-0.
- Mon 21 to Wed 23 Dec: L7 on the device, and a human session 2 for WC-1 if a reader is in.

**Risks:**
- Owed 420: if no tenant account can complete the sign-in, nothing after L1 can be shown.
- L1 is the single gate, and nothing has completed a sign-in on the M577 yet.
- Remote panel tapping does not exist, so every end-to-end proof needs Kam at the printer.

## QUESTIONS FOR THE PRODUCT OWNER (each with a default)

1. **By "1.8 and 1.9", do you mean the one OXPd 1.x build for the older printers, with the wire format unchanged and 1.9 as the SDK it is pinned to?** *Default: yes. HP's 1.9.0 files for every service we use match 1.8.4.1 apart from line endings (measured), so one build covers both. Action and Security (1.9-only) stay out of the Christmas copy.*
2. **Is "the initial 1.9 build" the OXPd 1.x edition built from main after the phone sign-in lands, deployed to the lab server and run on the M577?** *Default: yes, aimed at Mon 14 Dec. The OXPd 2 simulator self-test starts after it.*
3. **Is the Christmas working copy WC-0 by Fri 18 Dec (phone sign-in, OneDrive browse, scan to folder, print a PDF, sign out), with the card tap as a stretch to Wed 23 Dec?** *Default: yes.*
4. **Which account should agents use for the phone sign-in test, given that Microsoft refused the last one because it is not in the app's tenant (owed 420)?** *Default: the test user agents made in the test tenant (datasec-rd).*
5. **Is a card reader and test card plugged into the M577 (OXPD2-64, due 7 Dec)?** *Default: if not by Mon 14 Dec, the card tap moves after Christmas and the copy is WC-0.*
6. **Can you be at the printer for two test sessions, Thu 17 Dec and Tue 22 Dec (about 45 min each)?** *Default: yes, at a time you choose. Agents prepare the run sheet.*
7. **May an agent open the printer's sign-in QR link in this Mac's browser, standing in for the phone, to self-test sign-in with the test user only?** *Default: yes, test tenant only. No real user's account.*

B2908 DONE: 10 lanes
