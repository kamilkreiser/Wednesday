# B2297: "OXPd 1.x Development Feedback v1.1" itemised against the OXPd_2 design, plan, code and owed list

Analysis for Tuesday s345 (commission `2026-11-30_B2297_OXPD-1X-DEV-FEEDBACK-ANALYSIS_COMMISSION.md`). READ-ONLY work: nothing was written in the project folder or repository, no Jira ticket was created, nothing was sent. Clock at drafting: 2026-11-30 07:43 +1100 (from `date`).

## 0. Sources and frames (what was read, at what ref)

- **The feedback**: `0_Brain/reference/2026-11-30_kam-oxpd-feedback/feedback_v1.1.txt`, 469 lines, read whole. Cited below as `FB:<line>`. The .docx was not opened: the text gave every table's structure (each table extracts as one cell per line, in order).
- **Design**: `<OXPd_2>/1_Project_Definition/Design/02_architecture.md` (1391 lines, cited `02:<line>`) and `03_plan-of-attack-and-build.md` (873 lines, cited `03:<line>`), read by section and by keyword (each keyword's count was printed beside controls that fired: e.g. `token` 133 hits in 02, `iframe` 21).
- **Clarifications**: `<OXPd_2>/1_Project_Definition/CLARIFICATIONS.md` (1884 lines, C-1 to C-136), by grep for the screen subjects (cited `CL:<line>`).
- **Owed list**: `<OXPd_2>/BACKLOG.md`, 223 numbered items (134 open `- [ ]`, 89 ticked), by grep; the panel-pages items are 221 and 222.
- **Code on origin**: `gh api -X GET` under the project's own `GH_CONFIG_DIR`. main = `ca735b72b52112065bf39007f09b6273991de23e` (pull request 87; tree 884 blobs, not truncated). Pull request 86 (panel pages) is MERGED as `21bf8ff8` (head `e5939b4a`), so its files are read at main. Pull request 89 is OPEN, head `338f49e8d18a92d421480a3c52edc824fa0750db` (tree 890 blobs: the 6 extra are its sign-in files). Raw copies saved in `fleet/state/s345/d2297/main/` and `.../pr89/`; line numbers below are printed by `grep -n` over those raw copies.
- **The screen designs B2158**: `tuesday/briefs/2026-11-27_B2158_screen-designs/` `INDEX.md`, `REPORT.md`, `STYLE.md` (cited `B2158-INDEX:<line>` etc.).
- **Jira OXPD2**: two GET searches (`project = OXPD2 AND (...)`), login from the project `.env` in-process, never printed. Control: `key = OXPD2-1 OR key = OXPD2-2` returned both. No ticket exists for screen designs v2, a design system or the feedback (search on summary ~ screen/design/panel/iframe/frame/style returned 6 unrelated tickets).
- Not opened: `Source_Documents/`, the NAS library, any Azure, any device.

Status words: **MET**, **PARTLY**, **NOT MET**, **CONFLICTS** (with an approved design line or a recorded word of the product owner), **n/a** (kind b, f or g rows, which the source cannot meet yet). Kinds as the commission defines them: (a) design-document change, (b) screen-design v2 change, (c) code change in a landed module, (d) code not built yet, (e) test/acceptance, (f) decision for Kam, (g) fact to confirm with HP or the SDK. Where a row has two kinds the first is its primary kind (the one counted in section 6).

## 1. The two named checks

### (i) H3 / AT-03: does open PR 89's sign-in depend on an interactive Entra prompt inside an iframe?

**No. It is a top-level navigation of the panel browser.** At head `338f49e8`:
- `src/Datasec.Suite.Server/Oxpd1/SignInRoutes.cs:14-20`: per HP's authentication service specification Step 3, "the device open[s] its browser on the agent record's prompt page"; the start route binds the context id and "sends the browser to the sign-in page"; "whether its browser follows the redirect [is] UNMEASURED" (line 20).
- `SignInRoutes.cs:109-111`: the answer is `302 Found` with `Location = start.Address.AbsoluteUri` (Microsoft's authorize address) and `Cache-Control: no-store`, no body. No page of ours wraps Microsoft's page.
- `SignInRoutes.cs:42` / `:45`: the callback answers a fixed page whose one script is `window.close();` (ends HP's prompting); `:148-152` an `error` value cancels (the cancel path AT-03 asks for).
- `src/Datasec.Suite.Server/README.md:97` and `:102` (PR 89): "opens its browser on the agent record's prompt page ... whether its browser follows a redirect to Microsoft's page, are UNMEASURED"; `:108-109` "the answer is `302` with `Location` exactly the sign-in page address it made".
- A scan of every fetched file at both refs for `iframe|frame-ancestors|X-Frame|<frame` (case-insensitive) found ONE hit, and it forbids framing: `src/Datasec.Suite.Panel/PanelFrame.cs:39` CSP `frame-ancestors 'none'`. Control: the same scan does find that line, so the scanner reads these files.
- **But the design still defaults to the frame:** `02:1271` N-2 "Microsoft's page inside a frame (his word "iframe") or as a full page in the panel browser? | Page written for either; test 1 tries the frame first" (same at `03:569`), resting on the product owner's words `CL:562` (C-60 message 1) "initiate, display 2 digit in iframe, enter 2 digit in authenticator app"; and the B2158 mock H3 draws a step bar above Microsoft's page (`B2158-INDEX:9`, "whether the page may be framed at all is UNMEASURED (02 R33)"). So: code MET in shape (untested on a device); design CONFLICTS (conflict K1).

### (ii) "Keep any OXPd2 adapter out of the initial release" / "no OXPd2 dependency" (FB:106, FB:419, AT-08 FB:442)

**NOT MET by what the repository builds and ships today.**
- The solution lists it: `Datasec.Suite.slnx:5` `src/Datasec.Suite.Adapters.Oxpd2/Datasec.Suite.Adapters.Oxpd2.csproj` (118 files under that folder at main).
- The shipped Server references it: `src/Datasec.Suite.Server/Datasec.Suite.Server.csproj:4` `ProjectReference ... Datasec.Suite.Adapters.Oxpd2.csproj` (beside the OXPd 1.x agents at `:10`).
- The Server serves OXPd 2 routes: `ServerHost.cs:25` `DeviceRoot = "/oxpd2/devices"`, `:80` and `:81` map the OXPd 2 notification and five callback routes (unchanged in PR 89 at `:92-93`); Server README `:14`.
- CI publishes that Server as the release artefact: `.github/workflows/ci.yml:48` `dotnet publish src/Datasec.Suite.Server ... -o out/linux` (and `:78` windows), then `:50` runs the release guard on it.
- The release guard refuses only HP's beta library, not Datasec's own OXPd 2 adapter: `build/release_guard.py:8` "G1 No file of a release artefact is HP's OXPd2Lib assembly or a build against it". The adapter's csproj references no HP library (`Datasec.Suite.Adapters.Oxpd2.csproj`, 6 lines, no PackageReference), so G1 passes it.
- Records: the product owner's tap "a, OXPd 1.x ships first" (`CL:914`, C-81; `03:825` "two deliveries, OXPd 1.x first ... 20 December 2026 and OXPd 2 second (12 January 2027)") AGREES with the feedback; but `02:941` D33 still reads "(b) both adapters are built in parallel and both ship in release 1" and `02:23` (BLUF 11) "on both OXPd 2 and OXPd 1.x" (03 says it reads these with §0.5 beside them, not edited). Conflict K2.

## 2. Itemised rows

Ids: the document's own (H1 ... C9, SEC-01 ... SEC-08, WP0 ... WP5, AT-01 ... AT-11) where it has one. Where it has none, the id is this analysis's (prefix G general, DS design system, PF platform, AU authentication, SC section notes, ST states, CR closure register, OD open decisions, RD deliverables, CI implementation instruction, GT gates); each such row quotes its line.

### 2.1 Document control, executive decision, instructions (FB:1-31)

| Id | Pri | Instruction (one sentence) | Kind | Source has | Status |
|---|---|---|---|---|---|
| G1 | — | "Retain the existing functional-parity scope, using OXPd 1.x as the provisional target" (FB:16). | f (+a) | Parity: C-16 "Full match of everything" (`CL:98`), C-48 (`CL:322`). Target: C-81 1.x ships first (`CL:914`); C-85 "Target HP's 1.9" (`CL:1132`); but D33 (`02:941`) both in release 1 | PARTLY; CONFLICTS with D33 (K2) |
| G2 | — | "Amend the embedded design system before implementing the 52 screens" (FB:16). | b (+c) | B2158 STYLE.md tokens (playbook); Panel has "no colour ... no style guide exists yet" (`Panel/README.md:29`) | n/a (design); code waits on it |
| G3 | — | "Prioritise lightweight, task-first workflows over desktop Microsoft 365 layouts" (FB:16). | b | B2158 mocks follow Workpath layouts (e.g. M1 three-pane, `B2158-INDEX:37`) | n/a |
| G4 | P0 def | A P0 is resolved, or an approved technical exception documented, before the affected workflow is implemented or released (FB:20-21). | a | Deviation register draft (`03:54`, WP6.7); no P0 class in 02/03 | NOT MET (no P0 gating rule) |
| G5 | P1 def | A P1 goes into the v2 screen design and is tested against agreed acceptance criteria (FB:22-23). | b (+e) | No v2; no acceptance list (`acceptance` 0 hits in 02, 1 in 03) | NOT MET |
| G6 | P2 def | A P2 is a separate product-owner decision and backlog item; never expand parity silently (FB:24-25). | f | OQ-3 (`03:500`) "Full match ... and no more?" default yes | PARTLY (rule matches OQ-3's default) |
| G7 | — | Use the v1 mock IDs, source requirement references and STYLE.md traceability; preserve all approved functionality (FB:28). | b | B2158-INDEX traces each mock to F rows; STYLE.md traces tokens | MET for v1; carry into v2 |
| G8 | — | Resolve the OXPd 1.x SDK version, authentication, native navigation and device capability dependencies first (FB:29). | g (+a) | C-85 1.9 SDK asked of HP (H7; `CL:1132`); SDK in hand is 1.8.4.1 (C-107); Home/Back bar UNMEASURED (B2158-REPORT line 3) | PARTLY |
| G9 | — | Create reusable components and explicit state variants; submit revised designs and test evidence for review before production changes (FB:30). | b (+c) | Panel pages landed before any design approval (PR 86, `BACKLOG` item 222 "the screen designs awaiting his reading") | CONFLICTS with current lane order (K8) |
| G10 | — | Confirm exact SDK versions and deployment architecture before implementation; the 19 conditional items remain open (FB:31). | g | Deployment: C-99 Azure Marketplace in the client's Azure (`CL:1404`); SDK: as G8 | PARTLY |

### 2.2 Design system (FB:33-85)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| DS-1 | — | Adopt the token set: primary navy #0D293C (header), action blue #0075AD, canvas #F1F5F9, selected #E5F3FA, surface #FFFFFF, secondary text #475569, success #16734A, warning #926000, error #B42318 (FB:41-55). | b (+c) | B2158 STYLE.md: `--navy #0a2940`, `--blue #087cbe`, page `#f3f7fb` (STYLE.md lines 11-13, 39), from the playbook as C-95 asked (`CL:1282`); code has no colour (`PanelAssets.cs:30-34`) | CONFLICTS with B2158 tokens (K4); code NOT MET (no colour yet, no conflict) |
| DS-2 | — | Use HP Forma DJR Office only if licensed and supported by the target browser; otherwise a tested resident sans-serif (FB:58). | g (+f) | B2158-REPORT: "No web font (the panel has HP Simplified only)"; code `font-family: sans-serif` (`PanelAssets.cs:30`) | PARTLY (licence and device font unmeasured) |
| DS-3 | — | Prefer optimised opaque PNG and solid borders; avoid SVG, alpha, gradients, unsupported glyphs and decorative effects (FB:58). | b (+c) | 02:257 "no SVG, pop-ups, downloads"; code: no image, no colour (`Panel/README.md:29`); STYLE.md still lists shadows and a gradient band (STYLE.md:63) | PARTLY (code MET; v1 design token sheet not) |
| DS-4 | — | Type scale at 800 x 600: screen title 24-28 px, section 20-22, body 16-18, filenames 17-18, metadata 14-16, primary button text 18-20 (FB:63-72). | b (+c) | Code: `h1` 22px (`PanelAssets.cs:31`), body and buttons 18px (`:30`, `:34`); STYLE.md page title 24px, body 13px | PARTLY (title below range; no section/metadata styles) |
| DS-5 | — | Touch target 44 x 44 px minimum; primary action 48-56 px high; file rows 56-64 px with 8-12 px gap (FB:73-78). | b (+c) | Code `min-height: 40px` (`PanelAssets.cs:34`), `li { padding: 8px 0 }` (`:33`); B2158 "44px or more ... a design choice" (REPORT line 4) | NOT MET in code |
| DS-6 | — | Shared anatomy: header (app, navigation, user, Sign out), context (breadcrumb/search/selection), bounded paginated content, footer (primary action, cancel/back); measured native nav/keyboard clearances; verify CSS positioning on device (FB:80-81). | b (+c, e) | `PanelFrame.cs` writes `<h1>` + body + script only (lines 56-58): no header bar, no footer; 25-entry pages (`Panel/README.md:34`) | PARTLY (bounded lists only) |
| DS-7 | — | Target WCAG 2.2 AA: 4.5:1 normal text, 3:1 large text and non-text controls; no colour-only status (FB:83). | e (+a) | `WCAG` 0 hits and `accessib` 0 hits in both 02 and 03 (controls: `token` 133/33 hits) | NOT MET (absent from design) |
| DS-8 | — | Use the 44 x 44 enhanced target for essential actions (AA minimum 24 x 24); measure physical hit areas (FB:84). | e | As DS-5; no on-device measure planned | NOT MET |
| DS-9 | — | Labelled controls, visible selection, meaningful focus order, accessible names, keyboard clearance, alternatives to swipe/pinch/long-press (FB:85). | b (+c) | Swipe replaced by a visible Print button in B2158 (REPORT Q3; F94 `02:202`); `lang="en"` (`PanelFrame.cs:48`) | PARTLY |
| DS-10 | — | Test localisation, timeout warnings and seated use (FB:85). | e | WP3.12 English for Phase 1 (`03:314`, his A18); E1.7 inactivity (`03:213`); no timeout warning, no seated-use test | PARTLY |

### 2.3 Platform and identity (FB:87-109)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| PF-1 | — | Three layout profiles: Compact 4.3-inch (single column, sequential preview/settings, reduced metadata), Standard 8-inch (800 x 600, list/tile, simple split), Large 10.1-inch (expanded previews, optional columns) (FB:92-100). | a (+b, c) | 02:149 N11 panel classes (8-inch whole suite; 4.3-inch sign-in + print apps; below, sign-in only); code: one template (`Panel/README.md:53` "no second template is built"); owed item 222 asks a 640 x 240 monochrome layout test | PARTLY |
| PF-2 | — | Mailflow excluded in v1 at 4.3 inches or smaller (FB:93). | a | 02:149 "4.3-inch touch, sign-in and the apps Workpath offers at that size (the print apps, not Mailflow)" | MET |
| PF-3 | — | Compact validation: QR eligibility, viewport, touch targets, native keyboard (FB:94). | e | none | NOT MET |
| PF-4 | — | Standard validation: M577 FS 5.10.0.7 capture, actual native bar and usable viewport (FB:97). | e (+g) | 800 x 600 measured from the M577 capture (B2158-REPORT line 3); Home/Back bar UNMEASURED (40px reserved); firmware 5.10.0.7 update reported by him (C-83, `CL:1044`) | PARTLY |
| PF-5 | — | Large: measure actual resolution and layout; do not upscale blindly (FB:100). | e | no 10.1-inch device in hand | NOT MET |
| AU-1 | P0 | Do not use interactive Entra prompts in an iframe; no work-around of frame protections, no proxying/collecting credentials; evaluate supported top-level auth with HP, or a customer-tenant-hosted phone transaction bound to the device session; device code only where tenant policy permits (FB:102-103). | a (+c, g) | Code PR 89: top-level 302 (check (i)); no credential handled by us. Design: N-2 default frame first (`02:1271`); phone route rejected by C-60 msg 1 (`CL:562`); device code not built (`Identity.Entra/README.md:39`) | Code MET; design CONFLICTS (K1, K3) |
| AU-2 | P0 | Separate passkey from device-code sign-in (FB:104). | a (+b) | 02:76 F12 "Passkey / device-code sign-in (no card)" is one row; 02:423 M1 device code "already in HPAM ("Sign-in with Passkey")"; C-86 passkey "Park it ... the design is unchanged" (`CL:1166`); OXPD2-31 asks what V4.4's Passkey button does | NOT MET; touches K5 |
| AU-3 | P0 | Do not assume the printer browser supports WebAuthn; cross-device FIDO2 needs supported client/browser, Bluetooth, connectivity; a phone-side passkey is a proposal, not validated (FB:104). | g | `FIDO` 0, `WebAuthn` 0 hits in 02/03; passkey parked (C-86) | n/a (consistent with the park) |
| AU-4 | P0 | Verify Entra token audience, delegated scopes, CA claims challenges and session binding; a badge or a compliant phone never automatically satisfies printer/resource policy (FB:104). | c (+e) | PR 62 checks id token audience, tenant, issuer, nonce, oid (C-106 `CL:1588`); binding rule `oid` = card's user (`02:439`); claims challenge: `Conditional` 0 hits in the Entra README | PARTLY |
| PF-6 | P0 | Record the exact 1.x SDK/API version, firmware, browser, usable viewport, font support, keyboard, lifecycle and device capabilities (FB:106). | g (+a) | 02:257 AppleWebKit 534/605, 10 s, 2-3 MB (from report C2); SDK 1.8.4.1 contracts (C-107); 1.9 awaited (C-85) | PARTLY |
| PF-7 | P0 | Use only documented 1.x interfaces (FB:106). | c | 38 OXPd 1.x description files committed under `contracts/oxpd1/` (tree count), clients tested against them (C-107) | MET (on 1.8.4.1) |
| PF-8 | P0 | Keep any OXPd2 adapter out of the initial release (FB:106). | c (+a, f) | Check (ii): Server references and serves the OXPd 2 adapter; guard checks HP's lib only | NOT MET; CONFLICTS with D33 (K2) |
| PF-9 | P0 | Treat the 2-3 MB budget, 10 s script cap, ES5 and no SVG/alpha/gradients as provisional, confirmed against the SDK and devices (FB:107). | g (+a) | 02:921 D12 and 02:257 state them as facts sourced to report C2; page budget 65536 bytes per page (`PanelFrame.cs:36`) | PARTLY (design words them as known) |
| PF-10 | P0 | Server-rendered HTML, minimal ES5, bounded DOM, paginated lists, compressed preview images; no SPA frameworks, modern CSS/JS or untested APIs (FB:107). | c (+d) | D12 server-rendered, Firm (`02:921`); Panel ES5 only (`Panel/README.md:39`), 25 entries a page (`:34`); previews not built (`:57-59`) | MET for landed pages; previews NOT built |
| PF-11 | P0 | Test TLS, certificate trust, reachability to the customer service, identity endpoints and the authorised HP/Microsoft API paths; no insecure fallback (FB:108). | e | C-76 test measures "memory and certificate trust" (`CL:788`); routes refuse non-HTTPS (`SignInRoutes.cs:75-79`); owed item 199 (forwarded headers) | PARTLY |
| PF-12 | P0 | Candidate devices: M577 first, then eligible 5800, 6800, 8801, 4301 and installed base; verify 1.x support and firmware one by one (FB:109). | g (+e) | 03:362 real devices by firmware family; model numbers 5800/6800/8801/4301: 0 hits in 02 and 03 (control: `M577` 18 and 30 hits) | PARTLY |

### 2.4 Sign-in hub and pull print, H1-H7 (FB:111-143)

All panel pages of the sign-in hub are NOT BUILT (`Panel/README.md:57` "The sign-in prompt page, the QR device-code page ..."), so code status below is for the server side.

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| H1 | P0/P1 | Badge first (physical badge, HP Secure Authentication digital badge); keep approved QR/BLE and Microsoft methods; separate passkey and device code; show only eligible methods; validate QR scanning and reader status (FB:117-119). | b (+d) | B2158 H1 shows a passkey/code button (inferred, `B2158-INDEX:7`); F2/F4/F10/F7/F12 rows | n/a design; page NOT built |
| SC-H1a | — | Hierarchy: title "Sign in to this printer"; two prominent options (tap badge, digital badge); Microsoft and conditional passkey/device code beneath; QR with quiet zone, readable size and which app scans it; never a simulated QR or unsupported option in production (FB:139-140). | b (+d) | as H1 | n/a |
| SC-H1b | — | Pull-print identity and cloud-app authorisation stay distinct; a badge mapping may authorise release without broad M365 access; step-up enforced whenever the resource requires it (FB:141). | a (+d) | 02:81 F17 "a Pull release precedes, and does not need, the Microsoft step"; step-up per resource: not designed | PARTLY |
| SC-H1c | — | Evidence: every method x policy, unknown/disabled badge, replayed/expired QR, wrong tenant/device session, cancellation, inactivity, next-user isolation; Entra sign-in evidence and redacted correlation IDs (FB:142-143). | e | E1.2-E1.4, E1.7 (`03:208-213`); QR and phone sign-in not built (`SignIn/README.md:104`) | PARTLY |
| H2 | P1 | Show actual method and confirmed state; indeterminate progress unless real milestones; recoverable failure/timeout (FB:120-122). | b (+d) | not built | n/a |
| H3 | P0 | Replace iframe-dependent interaction with a supported flow; keep Microsoft's UI untouched; demonstrate success, cancel, MFA and CA denial (FB:123-125). | b (+c, e) | Code top-level (check (i)); B2158 H3 step bar over Microsoft's page (`B2158-INDEX:9`); N-2 frame-first (`02:1271`); first test C-76 not run; needs his test user (OXPD2-61) | Code MET (unmeasured); design CONFLICTS (K1) |
| H4 | P0/P1 | Verify identity and enrolment authorisation before binding; cover duplicate badge, rejection, expiry, cancellation, confirmed completion; do not imply mandatory enrolment for every tenant (FB:126-128). | b (+d, e) | Enrolment binds the card to whoever signs in "as today" (`02:439`); WP3.3 (`03:305`); not built on the panel | PARTLY (design); NOT built |
| H5 | P0/P1 | Explicit release/cancel; define whether declining continues to apps or signs out; countdown reflects policy; never release after timeout unless expressly authorised (FB:129-131). | b (+f, d) | F17 release/stay/cancel and per-user auto-release UPAR (`02:81`) | PARTLY; decision Q10 |
| H6 | P1 | Distinguish submitted, released, device-reported completion and failure; cancel affects only cancellable jobs; define stay-signed-in and timeout (FB:132-134). | b (+d) | not built | n/a |
| H7 | P1 | Map real AI01-AI09 codes to safe user language, contextual retry/alternate sign-in, support reference; QR help to an approved destination; no tokens or account data shown (FB:135-137). | b (+d) | F79 help portal as text and QR (`02:168`); W38 meanings on the public site (`CL:1036`); error page with reference (`ErrorPage.cs`, `PanelStrings.cs` ErrorReference) | PARTLY |

### 2.5 OneDrive, O1-O12 (FB:145-188)

Landed: `BrowsePage`, `ScanPage`, `PrintPage` (PR 86); OneDrive library: browse, upload with `conflictBehavior: fail` (`OneDrive/README.md:68`); not yet thumbnails, sort, search, rename, delete, create folder, Shared libraries (`:47`).

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| O1 | P1 | Default to list; larger filenames, row hit targets, visible Print/Select; label the scan destination "Scan to this folder" (FB:151-153). | b (+c) | `PanelStrings.cs:133` "Scan to this folder"; list only; targets 40px (`PanelAssets.cs:34`) | PARTLY (label MET; targets NOT MET) |
| O2 | P1 | Keep optional tile view; constrain thumbnails; readable/truncated names with access to the full name (FB:154-156). | b (+d) | names over 80 shortened to 77 + `...` (`Panel/README.md:25`); no full-name access; tiles not built | PARTLY |
| O3 | P1 | Clear distinction of Exit, app navigation and Sign out; closing the drawer never activates controls beneath (FB:157-159). | b (+d) | launcher + sign-out page; no drawer | n/a |
| O4 | P1 | Visible Select mode instead of long-press; selection count; print separate from destructive actions (FB:160-162). | b (+d) | not built | n/a |
| O5 | P1 | Separate rename, details, delete; fix clipped modal controls; preserve extension rules; confirm destructive operations (FB:163-165). | b (+d) | rename/delete not built (`OneDrive/README.md:47`) | n/a |
| O6 | P1 | Inline duplicate/invalid-name errors; keep input; verify keyboard clearance; server enforces conflicts (FB:166-168). | b (+d, e) | server conflict rule `fail` for uploads (`OneDrive/README.md:68`); create folder not built | PARTLY |
| O7 | P1 | Bigger recent-search targets; loading/empty/failed states and result location; no cross-user history (FB:169-171). | b (+d) | search not built and not called (`OneDrive/README.md:19`) | n/a |
| O8 | P1 | Recent authorised sites without blocking on full enumeration, if supported; accurate paging/loading (FB:172-174). | b (+d, g) | Shared libraries not built | n/a |
| O9 | P1 | Long names and paging; never imply an exhaustive list when the API gave the first page only (FB:175-177). | b (+c) | SharePoint libraries/lists/columns first page only, as the source app (`SharePoint/README.md:41`) | PARTLY (the screen must say so) |
| O10 | P1 | Essential metadata by default; actual field definitions; synthetic status/amount/due values are examples only (FB:178-180). | b | B2158 marks synthetic columns (closure row CR-3) | n/a |
| O11 | P1 | Validate types, required fields, write permission and error recovery; test keyboard and compact exclusions (FB:181-183). | b (+c, e) | SharePoint column values checked against offered kinds (`SharePoint/README.md:67`); write-permission read not built (`:111`) | PARTLY |
| O12 | P1 | Show full destination, filename, settings and preview; confirm upload outcome; protect against duplicate retry (FB:184-186). | b (+c) | ScanPage shows the folder ("The scan will be saved in:"); form buttons disabled after send, second job "the host must still refuse" (`Panel/README.md:46`, owed item 222) | PARTLY |
| SC-O | — | Do not add Recent or Shared with me; no delete/edit beyond approved permissions; administrator control only as a separately approved enhancement (FB:188). | f (+a) | Shared with me dropped (C-82 `CL:1028`), Recent dropped (C-83 `CL:1050`); OneDrive never calls them (`OneDrive/README.md:18-19`) | MET (Recent/Shared); admin control: decision Q14 |

### 2.6 SharePoint and Teams, S1-S6, T1-T5 (FB:190-232)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| S1 | P1 | Authorised sites, existing recent items first; administrator-published destinations need separate approval (FB:196-198). | b (+f) | site search built in the SharePoint library (`SharePoint/README.md:4`) | PARTLY; admin destinations Q14 |
| S2 | P1 | Explicit site-search scope; empty state; safe retry; no cross-user recent terms (FB:199-201). | b (+d) | panel page not built | n/a |
| S3 | P1 | Validate the inferred layout against source behaviour; long names; supported pagination (FB:202-204). | b (+g) | no source screenshot (B2158 cover) | n/a |
| S4 | P1 | Actual library schemas, not synthetic pills; limit default columns by profile (FB:205-207). | b (+c) | columns read from the list, kinds filtered (`SharePoint/README.md:47`) | PARTLY |
| S5 | P1 | Advanced sort/group/column settings; readable results; permitted preferences (FB:208-210). | b (+d) | not built | n/a |
| S6 | P1 | Guide destination, scan/preview, required metadata, upload; validate required field types and partial success (FB:211-213). | b (+c, e) | scan into a library then write column values (`SharePoint/README.md:5`) | PARTLY |
| T1 | P1 | Validate the inferred team list; names and permitted access, not counts (FB:214-216). | b (+g) | no source screenshot | n/a |
| T2 | P1 | Validate the channel selection path and supported channel types; correct destination and permission (FB:217-219). | b (+g) | no source screenshot | n/a |
| T3 | P1 | Reuse the file browser; enforce channel/drive permissions; capability-aware actions (FB:220-222). | b (+d) | Teams module reads the stored file again before a post (C-134) | PARTLY |
| T4 | P2 | Quick access is conditional; obtain a product-owner ruling before build; reuse across apps as a separate enhancement (FB:223-225). | f | F82 is a requirement row (`02:171`); B2158 marks the whole screen conditional (`B2158-INDEX:35`) | CONFLICTS with F82 as written (K6) |
| T5 | P1 | Show the actual channel file destination; distinguish upload from any notification outcome (FB:226-228). | b (+c) | channel message with one reference attachment (C-134) | PARTLY |
| SC-S1 | — | Capture order: destination, scan and preview, required metadata, upload and verify; a failed metadata write after upload is a partial failure; keep the object id; recover without silently creating another document (FB:230-231). | a (+d, e) | `partial` 0 hits in the SharePoint README (control: `column` hits); stored item with no key leaves the write to the caller (`SharePoint/README.md:95`) | NOT MET |
| SC-S2 | — | Revalidate access to any pinned or recent destination at execution time (FB:232). | d (+a) | Teams re-read before post (C-134); pins not built | PARTLY |
| SC-S3 | — | Keep the source restriction: no metadata on the OneDrive shared-library scan route unless approved (FB:232). | a | F97 "no metadata input at scan from the OneDrive tile" (`02:224`; also `02:543`) | MET (design) |

### 2.7 Mailflow, M1-M9 (FB:234-271)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| M1 | P1 | List-first layout instead of three panes; dedicated reading view; keep folder/filter/search (FB:240-242). | b (+d) | F35/F86 (`02:96`, `:175`); Mailflow library: one page of a folder, header read (C-117) | PARTLY (library); page n/a |
| M2 | P1 | Attachments and "Attach scans and reply" first; sanitise message HTML; restrict external content/links (FB:243-245). | b (+d) | sanitiser not built (`Mailflow/README.md:9`) | NOT built |
| M3 | P1 | Simplify recipients/subject/preview/Send; confirm recipient and attachment state; resolve plain text vs rich text before parity sign-off (FB:246-248). | f (+b, c) | PR 82: plain-text drafts only (`Mailflow/README.md:116`); B2158 cover lists M3 "Plain text instead of rich text" | PARTLY; decision Q11 |
| M4 | P2 | Quick messages: obtain a product ruling; if approved, reusable approved messages (FB:249-251). | f | F87 not a requirement by the source switch (`02:176`); but W32 answered yes, shown in the user guide (`CL:1032`); OQ-3 open (`03:500`); OXPD2-42 open | open (K7) |
| M5 | P2 | Quick message editor conditional; on device or in a tenant portal; do not remove a required function without approval (FB:252-254). | f | as M4 | open (K7) |
| M6 | P1 | Remove-attachment distinct from delete-source-document; verify preview and attach state (FB:255-257). | b (+d) | attachments not built (`Mailflow/README.md:116`) | n/a |
| M7 | P1 | Show printable/unsupported types and print capability; confirm selected files (FB:258-260). | b (+d) | F88 printable types (`02:177`) | PARTLY (design) |
| M8 | P1 | Descriptive buttons (Save draft, Discard, Continue editing); no Yes/No (FB:261-263). | b | n/a | n/a |
| M9 | P1 | Approved sender/subject/attachment filters; result scope, empty and error states (FB:264-266). | b (+d) | filters wait for a tenant (`Mailflow/README.md:101`) | n/a |
| SC-M1 | — | Primary operations: scan and send, scan and reply, print attachments; Scan to Myself / Scan to Me is optional and not parity scope without approval (FB:269). | f | not in 02 (`Scan to me` 0 hits; control `Mailflow` 19 hits) | open (Q12) |
| SC-M2 | — | Enforce recipient/send restrictions through Microsoft and customer policy; validate labels, DLP and attachment limits, never claim the panel enforces Purview (FB:271). | a (+e) | sensitivity labels left out by ruling C-38 (`03:313`); `Purview`, `DLP` 0 hits | PARTLY |
| SC-M3 | — | Sanitise mail HTML server-side; restrict navigation, scripts and remote content (FB:271). | d | not built; WP3.6 sanitiser + fuzz planned (`03:308`) | NOT built (planned) |
| SC-M4 | — | A send retry can never send a second message (FB:271). | c (+e) | no re-send of POST after 429/503 (C-125 `CL:1762`, PR 78); draft kept after an uncertain send (C-133); owed 212 | MET in the Graph layer; deviation owed (212) |

### 2.8 Universal Print and common components, U1-U4, C1-C9 (FB:273-319)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| U1 | P1 | Simplify metadata; prominent Print selected; Print all only where policy permits; wording "Unclaimed print jobs expire after three days." [R9] (FB:279-281). | b (+g) | B2158 notes the 3-day text came from an AI-generated article (`B2158-INDEX:46`); `three days` 0 hits in 02/03 | n/a; fact to confirm (CR-8) |
| U2 | P0/P1 | Validate legitimate access to job content and permitted overrides; keep original settings; explicit apply-to-all; hide unsupported finishing (FB:282-284). | b (+g, d) | F76 finishing limited to what the device reports (`02:165`); IPP encoder landed (PR 18 era) | PARTLY |
| U3 | P0/P1 | Keep the pull auto-release preference subject to admin policy; confirm change and impact (FB:285-287). | b (+f) | F17 per-user auto-release UPAR (`02:81`) | PARTLY |
| U4 | P1 | Explain registration status and admin next action; no unapproved device registration from a user session (FB:288-290). | b (+a) | UP registration lives in the admin API project (C-130) | PARTLY (design matches) |
| C1 | P1 | Resolve Basic/Image/Pages grouping; Reset/Done footer never overlaps settings; capability-gate options (FB:291-293). | b (+d) | scan settings not built (`Panel/README.md:57-58`); WP3.11 (`03:313`) | n/a |
| C2 | P1 | Larger page actions, explicit destination, "Upload" label; confirm remove/rescan; protect temporary data (FB:294-296). | b (+d) | F32 preview (`02:93`); job files wiped/expire after 60 minutes (`Jobs/README.md:67`) | PARTLY |
| C3 | P1 | Essential print settings first, finishing under advanced; verify paper/tray/colour against the device (FB:297-299). | b (+d) | print options not built (`Panel/README.md:58`) | n/a |
| C4 | P1 | Separate in-progress from final state; item outcomes; retry failed items where safe; no Cancel upload after completion (FB:300-302). | b (+d) | not built | n/a |
| C5 | P1 | Separate app version, service connectivity and cloud availability; measured statuses (FB:303-305). | b (+d) | "Server: Connected" tile is a proposal (`B2158-INDEX:54`) | n/a |
| C6 | P1 | Short contextual help; no untested swipe instructions; match actual controls (FB:306-308). | b | B2158 tip 5 reworded (F94) | PARTLY |
| C7 | P2 | Admin status conditional on D19/OQ-6; if approved, read-only policy version and last sync, no secrets (FB:309-311). | f | D19 (b) server console, not ruled, OQ-6 (`02:928`); F43 read-only status on panel (`02:104`) | open (Q8) |
| C8 | P1 | Contextual recovery, severity and support reference; no OK-only where recovery exists (FB:312-314). | b (+c) | ErrorPage: kind text, optional reference, link to launcher (`Panel/README.md:13`) | PARTLY |
| C9 | P0/P1 | Masked entry and confirmation; keyboard clearance; password lifecycle, no logs/cache; verify the encryption feature (FB:315-317). | b (+d, g) | PDF password dialog in WP3.11 (`03:313`); not built | n/a |
| SC-U | — | Do not assume preview, job mutations or override support from the mockups; Badge Release for UP Anywhere [R8] and OEM requirements [R10] (FB:319). | g | 02:554 secure release with server-rendered preview and overrides (designed, unproven) | open fact |

### 2.9 Security and states (FB:321-346)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| SEC-01 | | No user content, account, search history, thumbnails or cached access visible to the next user; test Home/Back, exit, timeout, browser restart, sign-out (FB:325-326). | e (+c) | session erased at sign-out, expiry, new sign-in, mismatch, restart (`Sessions/README.md:75`); E1.4 (`03:210`); pages `no-store` only on sign-in routes; Panel pages carry no cache header yet (host not built) | PARTLY |
| SEC-02 | | Device/session-bound, short-lived, single-use QR transactions; reject replay and mismatched tenant/device; revalidate badge enrolment and policy (FB:327-328). | d (+a) | QR sign-in not built (`SignIn/README.md:104`); single shared card and QR key carried by ruling W3/C-28 (`02:18`) | NOT built; note W3 |
| SEC-03 | | Least-privilege server-side permissions; identity distinct from authorisation; never bypass CA or claim compliance without evidence (FB:329-330). | a (+c) | user's own token and access (C-58 A2, `CL:522`); 13 delegated scopes as shipped (`CL:1024`) | PARTLY |
| SEC-04 | | Services, processing, temp content, secrets and preferences in the approved customer-controlled environment; no unapproved external vaults, telemetry or east-west device traffic (FB:331-332). | a | client's own Azure (C-60 msgs 3-5, C-99); secrets on the customer server (`02:18`) | MET (design) |
| SEC-05 | | No persistent sensitive browser caching; clear temp previews/files on completion, expiry, cancel per retention policy (FB:333-334). | c (+d) | job files wiped or expire (`Jobs/README.md:67`, `:124` "No timer"); panel cache headers owed to the host lane (owed 222) | PARTLY |
| SEC-06 | | Idempotent/correlated operations; reconcile ambiguous results before retrying print, upload, send or enrolment; no duplicate jobs (FB:335-336). | c (+e) | POST never re-sent after 429/503 (C-129); PUT/DELETE re-sent, owed 201; upload `fail` on conflict | PARTLY |
| SEC-07 | | Safe support IDs, redacted diagnostics; never log tokens, passwords, contents; exclude names/recipients by default (FB:337-338). | c (+e) | logging deny-list landed (`03:13`); E1.8 log scan with planted marker (`03:214`); routes leak no value (`SignInRoutes.cs:21-22`) | PARTLY (names/recipients default unmeasured) |
| SEC-08 | | Test cloud protection, resource permissions, release controls and admin restrictions; never infer enforcement from a hidden button (FB:339-340). | e | Security layer of the test strategy (`03:365`) | PARTLY |
| ST-1 | — | Common state variants: loading; no results; service unavailable; internet unavailable; timeout warning; session expired; CA blocked; badge unknown/already registered; printer not ready; scan failure; partial completion; restricted document; licence unavailable; secure sign-out (FB:343). | b (+d) | ErrorPage has 5 kinds (`PanelStrings.cs` ErrorNotFound, NotAllowed, TryLater, SignInAgain, General) | PARTLY (5 of 14) |
| ST-2 | — | Common templates, each declaring operation phase, permitted next action, whether data is committed, and what happens if the user leaves (FB:344). | b (+c) | none | NOT MET |
| ST-3 | — | Advertise only approved offline functions (FB:344). | a | internet essential for now; local no-internet server is phase 2 (A5, `CL:522`) | MET |
| NX-1 | P2 | Optional tenant-local telemetry (Nexus AI): minimal schema, access control, retention, redaction; no content/credentials; Sentinel/Log Analytics separately approved (FB:345-346). | f | his w15 "all reporting is done through microsoft log analytics.  Clients can use Nexus ... but they have choice" (`CL:871`) | open (Q13) |

### 2.10 Closure register of the 19 conditional screens, and open decisions (FB:348-397)

| Id | Pri | Screens | Required disposition (one sentence) | Kind | Source has | Status |
|---|---|---|---|---|---|---|
| CR-1 | P0 | H1, H3 | Separate methods; approve a supported authentication flow (FB:354-356). | f | as AU-1, AU-2 | open (Q1, Q5) |
| CR-2 | — | H4, H7 | Validate enrolment with the requirement owner; map real AI01-AI09 text (FB:357-359). | g | W38 meanings public (`CL:1036`); OXPD2-51 swim lanes asked | open |
| CR-3 | — | O10, S4 | Validate real schema, selection and colour semantics (FB:360-362). | g | columns from the list (`SharePoint/README.md:47`) | open |
| CR-4 | — | S3, T1, T2 | Confirm layout and navigation against requirements/API (no source screenshots) (FB:363-365). | g | none | open |
| CR-5 | — | T4 | Product decision before implementation (FB:366-368). | f | K6 | open (Q6) |
| CR-6 | — | M3 | Resolve parity or approve an explicit plain-text deviation (FB:369-371). | f | PR 82 plain text | open (Q11) |
| CR-7 | — | M4, M5 | Resolve "F87/C-82 W32" and ownership of the editor (FB:372-374). | f | K7 | open (Q7) |
| CR-8 | — | U1 | Public Microsoft docs support expiry of unclaimed jobs; verify the actual queue path and revise copy [R9] (FB:375-377). | g | none | open |
| CR-9 | — | C1 | Approve the option-group mapping; test capability-based settings (FB:378-380). | f (+e) | WP3.11 | open |
| CR-10 | — | C5 | Define source and meaning of the connectivity status (FB:381-383). | a | none | NOT MET |
| CR-11 | — | C6 | Confirm actual gesture support; labelled alternative stays (FB:384-386). | g | F94 swipe untested | open |
| CR-12 | — | C7 | Obtain the product decision; no speculative admin access (FB:387-389). | f | D19/OQ-6 | open (Q8) |
| CR-13 | — | C9 | Measure and test password/confirm field visibility with the native keyboard (FB:390-392). | e | none | NOT MET |
| OD-1 | — | — | Record native navigation and keyboard dimensions, the exact 1.x SDK version, device support and budgets, supported auth and UP preview/override paths, font and asset licences; resolve the cover/runtime discrepancy (FB:394-395). | g (+a) | as PF-4, PF-6, DS-2 | PARTLY |
| OD-2 | — | — | Decision record per open item: id, screen, source requirement, proposed resolution, owner, SDK/API evidence, test results, approval date, status; pending items stay visible in the requirements matrix (FB:396-397). | a | OQ/OP/N registers in 03 §8 and `Registers/` (not in this form) | PARTLY |
| OD-3 | — | — | No invented API endpoints or capabilities (FB:397). | c | project rule "No invented facts" (project CLAUDE.md); contracts committed | MET |

### 2.11 Work packages, deliverables, implementation instruction (FB:399-421)

| Id | Pri | Instruction | Kind | Source has | Status |
|---|---|---|---|---|---|
| WP0 | P0 | Inventory mocks, STYLE.md and the licensed 1.x SDK; confirm SDK, firmware, browser; close auth, native navigation and UP dependencies; record decisions (FB:403-404). | g (+a) | 03 WP0.1-WP0.10 (`03:25-34`); no inventory of mocks | PARTLY |
| WP1 | P1 | Shared tokens, server-rendered shell, controls, modal, list, preview and status templates; minimal ES5, conservative CSS; test on an actual 1.x device; label the simulator (FB:405-406). | d (+c) | Panel shell only (PR 86); 1.x simulator "UI results do not count for 1.x" (`03:361`) | PARTLY |
| WP2 | P0 | Implement only the approved auth flow and policy gates; prove session binding, cleanup, fallback restrictions and badge enrolment in a test tenant (FB:407-408). | d (+e) | PR 89 open; tenant user pending (OXPD2-61; licence C-126) | PARTLY |
| WP3 | P1 | Bounded file lists, compressed previews, shared job states, verified OXPd 1.x adapters; evidence each screen id (FB:409-410). | d | OneDrive pages landed; adapters unproven on device | PARTLY |
| WP4 | P0-P1 | Device regression, accessibility, security, policy, failure recovery, performance tests; screenshots, logs and traceability matrix (FB:411-412). | e | 03 §5 test strategy (`03:355-367`), no accessibility layer, no traceability matrix | PARTLY |
| WP5 | P2 | Separate backlog: Smart Document Exchange launcher, Quick Workflows, passkey badge, Scan to Me, guest portal, Nexus AI; no build without approval (FB:413-414). | f | none of these is in 02/03 (`Smart Document`, `Quick Workflow` 0 hits; passkey parked C-86) | MET by absence; record as backlog |
| RD-1 | — | OXPd Screen Designs v2.0, all 52 original ids (FB:417). | b | v1 only (B2158) | NOT MET |
| RD-2 | — | Embedded Design System v1.0 (FB:417). | b | `design system` 0 hits in 02/03 | NOT MET |
| RD-3 | — | Lightweight HTML prototype and device-profile simulator with 1.x constraints (FB:417). | d | B2158 mocks are HTML (`mocks/<id>.html`), no profile simulator | PARTLY |
| RD-4 | — | Screen requirements matrix: source ids, priority, SDK/API dependency, permission, capability gate, acceptance test, disposition (FB:418). | a | B2158-INDEX maps screens to F rows only | PARTLY |
| RD-5 | — | Device compatibility matrix and UAT/security validation guide (FB:418). | a (+e) | none | NOT MET |
| RD-6 | — | Shared server-rendered templates, small ES5 scripts, bounded lists, compressed PNG previews, capability/policy configuration, test fixtures and changelog (FB:419). | d (+c) | Panel templates/ES5/bounds landed; previews, capability config not | PARTLY |
| RD-7 | — | Separate mock APIs from production; no OXPd2 dependency (FB:419). | c (+a) | fakes live in test projects; OXPd2 dependency present (check (ii)) | NOT MET (OXPd2 half) |
| CI-1 | — | Inspect the repository and the licensed OXPd 1.x SDK before code changes (FB:421). | e | standing PRIOR-WORK CHECK in kits | MET (process) |
| CI-2 | — | Confirm the target generation; report conflicting requirements (FB:421). | f | this document, section 3 | MET by this pass |
| CI-3 | — | Do not invent methods, simulate production success, change token boundaries, or add dependencies/scope without approval (FB:421). | c | project rules; every README marks UNMEASURED | MET (process) |
| CI-4 | — | Prove H1/H3, U1/U2, O1 and C1/C2 on a physical reference device before rollout (FB:421). | e | nothing run on a device (`02:25`); C-76 test not run | NOT MET |

### 2.12 Acceptance tests and gates (FB:423-452)

| Id | Pass criterion (short) | Kind | Source has (nearest plan exit) | Status |
|---|---|---|---|---|
| AT-01 | No clipped/overlapping controls, horizontal overflow, hidden keyboard actions or obscured footer at each approved viewport; actual-device screenshots (FB:427-428). | e | WP2.3 UX review (`03:296`); owed 222 device test (800 x 600, 640 x 240) | NOT MET (not run) |
| AT-02 | Essential targets meet approved dimensions; no gesture-only actions; contrast, focus, labels, localisations (FB:429-430). | e | 40px targets (`PanelAssets.cs:34`) | NOT MET |
| AT-03 | Supported methods succeed; denied/expired/replayed/wrong-device fail safely; no interactive Entra iframe dependency (FB:431-432). | e | E1.2 (`03:208`); code top-level (check (i)); design N-2 frame-first | PARTLY; K1 |
| AT-04 | Next-user isolation across sign-out, Home/Back, timeout, network interruption, browser restart (FB:433-434). | e | E1.4, E1.7 (`03:210`, `03:213`) | PARTLY (no Home/Back, restart cases) |
| AT-05 | Job ownership, selection, release state, cancel, overrides; no duplicate jobs after ambiguous failure (FB:435-436). | e | Graph re-send rule (C-129); E4.x phase 4 exits | PARTLY |
| AT-06 | Target, metadata, preview, file conflict, upload, partial success; safe retry (FB:437-438). | e | E1.5 (`03:211`); OneDrive `fail` conflict | PARTLY (partial success not covered) |
| AT-07 | Recipient/attachment verification; reply/draft/send; sanitised HTML; safe recovery after uncertain send (FB:439-440). | e | E3.4 (`03:233`) built with a deviation (owed 212); sanitiser not built | PARTLY |
| AT-08 | Correct 1.x SDK/browser and device eligibility; unsupported features absent/explained; no unapproved OXPd2 dependency (FB:441-442). | e | check (ii) | NOT MET; K2 |
| AT-09 | Proposed: local touch feedback within 200 ms; first list results within 2 s; report percentiles and network conditions (FB:443-444, FB:452). | e | N6: server work under 1.5 s p95, first paint under 2 s on 1.x (`02:144`); no 200 ms target | PARTLY |
| AT-10 | Repeated sessions and long lists stay within verified DOM, memory, image and script budgets; no leaks, stale state, duplicates (FB:445-446). | e | 64 KB page budget, 25 entries; soak 1,000 taps (`03:362`) | PARTLY |
| AT-11 | All P0 closed or excepted; P1 traced to tests; P2 approved; no open security-critical finding (FB:447-448). | e (+a) | no P0/P1/P2 classes; pen test E6.2 | NOT MET |
| GT-1 | Gates: A SDK and identity proof; B component and representative mock approval; C functional parity and device/security UAT; D release readiness and approved exceptions (FB:451). | a | 03 phases 0-6 with E-exits (`03:152-254`), not these four gates | PARTLY |
| GT-2 | Record hardware, firmware, tenant policy, expected/actual outcome, evidence reference and reviewer for every test (FB:451). | a (+e) | history and STATUS files record runs; no per-test record form | PARTLY |

### 2.13 Reference boundaries (FB:454-469)

| Id | Instruction / statement | Kind | Note |
|---|---|---|---|
| RB-1 | "OXPd 1.x SDK and actual hardware are authoritative ...; OXPd2 is reference context only" (FB:456). | f (+a) | Same question as K2: the project, its board and repository are named OXPd 2, and his s4 "OXPd 2 by 12 Jan" (`CL:896`) keeps OXPd 2 as the second delivery. |
| RB-2 | The reviewer did not have the Internal Analysis, STYLE.md, the SDK, hardware, or the code (FB:468). | g | So FB items already MET in code (e.g. top-level sign-in, Scan to this folder, Mailflow excluded at 4.3) were not known to the reviewer; this itemisation supplies that. |

## 3. Conflicts with Kam's recorded words or the approved design (not reconciled here; his)

| K | Feedback says | Against | Evidence |
|---|---|---|---|
| K1 | No interactive Entra prompt in an iframe (AU-1, H3, AT-03). | His words C-60 msg 1: "initiate, display 2 digit in iframe, enter 2 digit in authenticator app" (`CL:562`); the design's N-2 default "test 1 tries the frame first" (`02:1271`, `03:569`); B2158 H3's step bar above Microsoft's page (`B2158-INDEX:9`). | The open code (PR 89) is already top-level (check (i)), so only the design and the v1 mock conflict. |
| K2 | Keep any OXPd2 adapter out of the initial release; no OXPd2 dependency; OXPd2 reference only (PF-8, RD-7, AT-08, RB-1). | D33 "(b) ... both ship in release 1" (`02:941`) and BLUF 11 (`02:23`); the build (Server references and serves OXPd 2: `Server.csproj:4`, `ServerHost.cs:80-81`, published by `ci.yml:48`). Agrees with his C-81 tap "OXPd 1.x ships first" (`CL:914`) and his s4 two dates (`CL:896`). | Whether "initial release" = the 20 Dec 1.x delivery (then exclusion from that artefact is enough) or OXPd 2 leaves scope is his. |
| K3 | Evaluate a "customer-tenant-hosted smartphone authentication transaction bound to the specific device session" as an alternative (AU-1). | His C-60 msg 1: "if my ruling moved it to the phone that is a mistake" (`CL:562`); D10 (a) on-panel (`02:919`); N-3 open on what follows a failed test (`02:1272`). | Feedback offers the phone route he reversed. |
| K4 | Token set #0D293C / #0075AD / #F1F5F9 ... (DS-1). | B2158 STYLE.md tokens traced to the playbook (#0a2940, #087cbe, #f3f7fb; STYLE.md:11-13, 39), made on his C-95 "design each screen using a similar style to the playbook" (`CL:1282`). | Both are his; the later one likely governs, but it is his to say. |
| K5 | H1 keeps "conditional passkey/device-code options", separated (H1, SC-H1a, AU-2); WP5 lists a passkey badge as P2. | His C-86 tap "c, Park it ... the design is unchanged" (`CL:1166`); 02 F12 one combined row (`02:76`); N-11 (`02:1280`). | Whether v2 H1 shows any passkey control in v1. |
| K6 | T4 Teams quick access is P2: ruling before build (T4, CR-5). | 02 F82 is a requirement row, its Recent entry point already removed (`02:171`); C-16 full match (`CL:98`). | |
| K7 | M4/M5 quick messages are P2 (M4, M5, CR-7). | C-16 full match (`CL:98`) with W32 answered "yes" from the user guide (`CL:1032`); 02 F87 not a requirement by the dead source switch (`02:176`); OQ-3 open (`03:500`). | The design's own default already agrees with the feedback; his record does not decide it. |
| K8 | Submit revised designs and test evidence for review before production changes (G9); Gate B before components. | Current lane order: panel pages landed before the designs were read (PR 86; owed 222); his C-114 "as many tasks and as many parallel agents as you can handle on OXPd" (`CL:1652`). | Pace versus design-first; affects the next panel lanes only. |

Conflict count: **8**.

## 4. Proposed tickets for Jira OXPD2 (NOT created)

Questions do NOT become tickets: the project rule puts every question on the master list OXPD2-1 (project CLAUDE.md; C-41). Each ticket cites WP and F rows when created.

| # | Title (BLUF) | Items covered | Kind | Size | Lane / owned paths | Depends on | Waits on |
|---|---|---|---|---|---|---|---|
| TK-01 | Records: enter the 1.x feedback v1.1 as a clarification and seed the screen requirements matrix from this itemisation | G1-G10, RD-4, OD-2, CI-2, RB-1, RB-2 | a | S | records seat: `CLARIFICATIONS.md`, `Registers/`, `BACKLOG.md` | none | none |
| TK-02 | Design docs: amend 02 and 03 for the feedback (N-2 default, D33 split, panel profiles, design-system section, SEC-01..08 mapping, gates A-D onto the E-exits, device list, P0/P1/P2 rule) | G4, PF-1, PF-6, PF-9, PF-12, AU-1, AU-2, SC-H1b, SC-S1, SC-S3, SC-M2, SEC-03, SEC-04, ST-3, CR-10, GT-1, GT-2, WP0, RD-5 | a | M | design author: `1_Project_Definition/Design/02_*.md`, `03_*.md` | TK-01 | Kam (Q1, Q2, Q3) |
| TK-03 | Screen Designs v2.0: all 52 ids revised for every P1 row, the anatomy, the state variants, H3 without a frame | G2, G3, G5, G7, DS-1, DS-3, DS-4, DS-6, DS-9, H1-H7, SC-H1a, O1-O12, S1-S6, T1-T3, T5, M1-M3, M6-M9, U1-U4, C1-C6, C8, C9, ST-1, ST-2, RD-1 | b | L | design lane (Tuesday tree, like B2158) | TK-04 tokens | Kam (Q4; Gate B approval) |
| TK-04 | Embedded Design System v1.0 and a device-profile HTML prototype (Compact / Standard / Large) | DS-1-DS-10, PF-1, RD-2, RD-3 | b | M | design lane | none | Kam (Q4, Q15) |
| TK-05 | Panel shell v2: tokens, header/context/content/footer frame, 44 px targets and 48-56 px primary actions, type scale, modal/list/preview/status templates, profile classes | DS-4, DS-5, DS-6, DS-9, PF-1, PF-10, WP1, RD-6, G9 | c | M | `src/Datasec.Suite.Panel/` (PanelAssets, PanelFrame, PanelHtml), `tests/Datasec.Suite.Panel.Tests/` | TK-04 approved (Gate B) | Kam (Q9) |
| TK-06 | Common state templates (14 variants, each declaring phase, next action, commit state, leave-device outcome) and AI01-AI09 error mapping | ST-1, ST-2, H7, C8, CR-2 | d | M | `src/Datasec.Suite.Panel/` (ErrorPage, new StatePage), PanelStrings | TK-05 | none |
| TK-07 | Sign-in prompt page and hub screens H1, H2, H4, H5, H6 (badge first, eligible methods only, no simulated QR) | H1, H2, H4, H5, H6, SC-H1a, SC-H1b, AU-2 | d | L | `src/Datasec.Suite.Panel/`, `src/Datasec.Suite.Server/Oxpd1/`, `src/Datasec.Suite.SignIn/` | TK-05, PR 89 landed | Kam (Q5, Q10) |
| TK-08 | H3 proof on the M577: the top-level Microsoft sign-in (success, cancel, MFA, CA denial, two users in sequence), frame-or-full-page recorded, redacted correlation ids | H3, AU-1, AU-4, SC-H1c, AT-03, PF-11, CI-4 (H3), WP2 | e | M | lab seat; `src/Datasec.Suite.Lab/` if a probe is needed | PR 89 landed | Kam test user (OXPD2-61) |
| TK-09 | Release artefact: the OXPd 1.x delivery carries no OXPd 2 adapter (composition switch or separate publish, a release-guard rule naming `Datasec.Suite.Adapters.Oxpd2`, a red-first test) | PF-8, RD-7, AT-08 | c | M | `src/Datasec.Suite.Server/` (csproj, ServerHost), `build/release_guard.py`, `build/tests/`, `.github/workflows/ci.yml` | none | Kam (Q2) |
| TK-10 | OXPd 1.x implementation contract and device compatibility matrix (SDK/API version, firmware, browser, viewport, native bar, keyboard, fonts, lifecycle, capabilities; M577 first, then 5800, 6800, 8801, 4301) | G8, G10, PF-4, PF-5, PF-6, PF-7, PF-12, OD-1, RD-5, WP0, DS-2 | g | M | records + lab seat | none | HP (1.9 SDK, OXPD2-57), devices |
| TK-11 | Next-user isolation and cache suite: Home/Back, exit, timeout, browser restart, sign-out, interrupted network; no-store on every panel page; temp preview cleanup | SEC-01, SEC-05, AT-04, C2 | e | M | `tests/Datasec.Suite.Server.Tests/`, `src/Datasec.Suite.Sessions/`, host routes | host panel routes | device |
| TK-12 | Ambiguous-result reconciliation for print, upload, send, enrolment (no duplicate jobs, SharePoint partial success keeps the object id) | SEC-06, SC-M4, SC-S1, O12, C4, AT-05, AT-06, AT-07 | c | M | `src/Datasec.Suite.Jobs/`, `src/Datasec.Suite.Graph/` (owed 201), `src/Datasec.Suite.SharePoint/`, `src/Datasec.Suite.Mailflow/` (owed 212) | none | none |
| TK-13 | Support ids and redaction defaults: names and recipients excluded from logs by default, a planted-marker scan | SEC-07 | c | S | `src/Datasec.Suite.Logging/` | none | none |
| TK-14 | Authorisation and policy evidence: CA claims challenges, step-up per resource, QR single-use device binding, badge-policy revalidation | AU-4, SC-H1b, SEC-02, SEC-03, SEC-08 | d | M | `src/Datasec.Suite.Identity.Entra/`, `src/Datasec.Suite.SignIn/` | PR 89 | tenant (test user) |
| TK-15 | OneDrive panel v2: list default, tiles with full-name access, drawer, Select mode, item actions, create folder, search states | O1-O9, SC-O, WP3 | c | L | `src/Datasec.Suite.Panel/Apps/OneDrive/`, `src/Datasec.Suite.OneDrive/` | TK-05, TK-03 | none |
| TK-16 | SharePoint and Teams panel pages with the capture workflow (destination, scan and preview, metadata, upload and verify) | S1-S6, T1-T3, T5, SC-S1, SC-S2, SC-S3, O10, O11, CR-3, CR-4 | d | L | `src/Datasec.Suite.Panel/Apps/` (new SharePoint, Teams), the two libraries | TK-05, TK-12 | Kam (Q14) |
| TK-17 | Mailflow panel pages and the server-side HTML sanitiser (list-first, reading view, compose, attachments, print attachments, draft buttons, search) | M1-M3, M6-M9, SC-M1, SC-M2, SC-M3, AT-07, CR-6 | d | L | `src/Datasec.Suite.Panel/Apps/` (new Mailflow), `src/Datasec.Suite.Mailflow/` | TK-05 | Kam (Q11, Q12) |
| TK-18 | Universal Print and common pages: job list, preview/options, settings drawer, registration-required, scan options, scan and print preview, progress/result, information, guide, PDF password | U1-U4, C1-C6, C9, SC-U, CR-8, CR-9, CR-11, CR-13 | d | L | `src/Datasec.Suite.Panel/` (new UP and common pages), `src/Datasec.Suite.UniversalPrint/` | TK-05 | HP/Microsoft (UP preview/override paths) |
| TK-19 | Accessibility, layout and performance validation on device (WCAG 2.2 AA contrast, targets, focus, 200 ms / 2 s with percentiles, DOM/memory budgets) | DS-7, DS-8, DS-10, PF-3, AT-01, AT-02, AT-09, AT-10, CI-4, WP4 | e | M | test seat; `tests/` | TK-05 | device |
| TK-20 | Traceability and gates: requirements matrix rows to tests, decision records in the feedback's form, gates A-D, evidence record per test, P0 exception rule | G4, G6, OD-2, OD-3, GT-1, GT-2, AT-11, CI-1, CI-3 | a | M | records seat: `Registers/`, 03 | TK-01, TK-02 | none |
| TK-21 | P2 backlog (one ticket, one line per item, each "no build without approval"): T4, M4, M5, C7, Scan to Me, Nexus AI telemetry, passkey badge, Smart Document Exchange launcher, Quick Workflows, guest portal, admin delete/edit control, admin-published destinations | T4, M4, M5, C7, CR-5, CR-7, CR-12, SC-M1, NX-1, WP5, CR-1 (passkey part), AU-3 | f | S | records | TK-01 | Kam (Q5-Q8, Q12-Q14) |
| TK-22 | HP and Microsoft facts to confirm: font licence and device fonts, 1.x budgets (2-3 MB, 10 s, ES5), WebAuthn on the panel, UP preview/job mutation/override via OEM integration, the three-day expiry path, gesture support | DS-2, PF-9, AU-3, SC-U, CR-8, CR-11, OD-1 | g | S | records (HP asks through Kam, never sent by an agent) | none | HP, Kam |

Proposed ticket count: **22**. Every itemised row appears in at least one ticket's "Items covered" column except PF-2 (MET in the design, no work owed; TK-01 records it), checked by `fleet/state/s345/d2297/coverage.py` (ranges such as `O1-O9` expanded; 0 ticket ids that are not row ids).

## 5. Questions for Kam (one decision each, with a recommended default)

1. **Microsoft sign-in frame (K1).** The new feedback says no Microsoft sign-in inside a frame; your note of 20 Nov said "display 2 digit in iframe". Default: Microsoft's page opens as a full page of the printer's browser, never in a frame (the open code already does this); the design's frame-first default is dropped.
2. **OXPd 2 in the first release (K2).** Default: the 20 December OXPd 1.x delivery ships without the OXPd 2 adapter (a build switch and a release check prove it); OXPd 2 stays on main for the 12 January delivery.
3. **Phone-side sign-in alternative (K3).** Default: not built; it comes back to you with options only if the full-page test on the M577 fails.
4. **Colours (K4).** Default: the feedback's colour set replaces the playbook colours in the v2 designs.
5. **Passkey on the sign-in screen (K5).** Default: stays parked; v2's sign-in screen shows no passkey button, and device code is not built unless a customer's policy needs it.
6. **Teams quick access (K6, T4).** Default: not in the first release; moved to the optional backlog.
7. **Mailflow quick messages (K7, M4/M5).** Default: not in the first release (switched off in today's code); backlog, editor in a tenant portal if approved later.
8. **Administrator status screen (C7, D19).** Default: not built until you rule on the server-console design choice; read-only if approved.
9. **Designs before more panel code (K8).** Default: library and server work carries on; new panel screens wait for your approval of the v2 components (Gate B); the landed OneDrive pages are restyled after.
10. **Release prompt, if the user declines (H5).** Default: continue to the apps (not sign out), and never release on timeout.
11. **Mail body: plain or rich text (M3).** Default: plain text, recorded as a deviation until the Workpath team says what the shipped app sends.
12. **Scan to Me tile (Mailflow).** Default: not in the first release.
13. **Nexus AI telemetry (P2).** Default: not in the first release; reporting stays Log Analytics only, as your w15 answer said.
14. **Administrator controls over delete/edit and administrator-published destinations (OneDrive scope note, S1).** Default: not in the first release; the user's own Microsoft permissions decide.
15. **Font.** Default: the printer's resident sans-serif; HP Forma only once its licence and panel support are confirmed.

## 6. Counts

Instrument: `python3 -I fleet/state/s345/d2297/count_rows.py <this file>` over the tables of section 2 (primary kind = first letter of the Kind cell; controls: 160 rows, 160 unique ids, 0 duplicates, 0 rows without a kind; the hand sum of the thirteen sub-tables is also 160).

- **Rows: 160.** By primary kind: (a) design-document 18, (b) screen-design v2 63, (c) code change in a landed module 11, (d) code not built 8, (e) test/acceptance 25, (f) decision for Kam 19, (g) fact to confirm with HP/SDK 16.
- **By the document's own priority:** P0 16 (G4 is the P0 definition row; the rest: AU-1 to AU-4, PF-6 to PF-12, H3, CR-1, WP0, WP2), P0/P1 6 (H1, H4, H5, U2, U3, C9), P0-P1 1 (WP4), P1 44 (G5 the definition row, 43 screen rows), P2 7 (G6 the definition row; T4, M4, M5, C7, NX-1, WP5); no priority given 86 (63 rows the document leaves unprioritised, 8 SEC rows, 15 rows of tables with no priority column: AT, GT, RB).
- **Status of the 62 rows of kinds a, c, d, e:** MET 9, PARTLY 32, NOT MET 19, CONFLICTS 2 (AU-1, PF-8; the other conflicts sit in kind b and f rows and are in section 3).
- **Conflicts: 8** (section 3). **Proposed tickets: 22** (section 4). **Questions for Kam: 15** (section 5).
