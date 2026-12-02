# B2521 ANSWER: Universal Print on OXPd: ports, admin tools, and a printer button

Read-only analysis for Tuesday, 3 December 2026, answering Kam's live-board message of 09:22. Nothing was run against the printer, a tenant, Azure or Microsoft. Confidence marks: **MEASURED** (Tuesday's 09:22:55 port check, or a project record), **DOCUMENTED** (HP's SDK library or Microsoft Learn, with the source named), **UNMEASURED** (not known).

## BLUF

1. **Option 1 does not need HP to open a port for us.** It uses the printer's own standard IPP print service. HP documents that service as present "on all OXPd-capable printers" at `:631`, `:80` and `https://…:443/ipp/print` (DOCUMENTED). On the test M577 it is already open: 631 completes TLS, and 443 and 9100 also answer (MEASURED). Nothing in the project's records shows our set-up seats changing any port or protocol setting (MEASURED by search of the records). ANALYSIS.md's "H2" was a request for HP to *confirm* this, not to open anything. That document should have said so plainly.
2. **The real constraint is the customer's network, not HP.** Our server has to reach the printer. OXPd itself already needs that: 7627 and 443 go from the server to the printer (N-5, R34). The print port travels the same path, including the project's site connector over Azure Relay. If a site will not allow 631, IPPS on 443 is the same service on a port OXPd already needs.
3. **An admin can turn these on or off** with the printer's EWS (Networking/Security pages, admin password), with Web Jetadmin across a fleet (configuration templates), or with HP Security Manager policies. HP's own hardening guidance is "disable IPP and 9100, keep IPPS", which suits us. OXPd's own SOAP and REST services **cannot** change network or protocol settings (HP's answer on its forum, DOCUMENTED).
4. **Yes, a printer button changes the structure, but only for release at the device.** OXPd has a documented print-by-reference operation (IPP **Print-URI**, extended by HP). HP's **OXPd JavaScript** library lets a page running in the printer's own browser call `PrintUri` or `PriorityPrintUri` on its own print service. The printer then downloads the document from our server over **outbound** HTTPS. So for Pull and Secure release, both the instruction and the document start at the printer, and our server never connects to the printer to print.
5. **What a button cannot do:** make the printer poll Microsoft, print unattended "Direct" jobs, or survive a factory reset. Direct printing still needs our server to push to the printer, as in option 1. The OXPd sign-in still needs server-to-printer on 7627 (OXPd 1.x).

**Recommended design: hybrid.** Keep option 1's server as the Universal Print connector: it registers the printers and polls Microsoft, all outbound. Deliver held jobs (Pull and Secure) through our panel button with Print-URI, with the printer fetching the document. Deliver Direct jobs by push (Print-Job over IPPS on 631, or on 443) along the network path OXPd already needs. This needs nothing from HP except confirmations. It needs two admin settings per printer that our onboarding or Web Jetadmin can apply: CORS on, and our CA in the printer's CA store (the CA step is already in the design).

## 1. Ports already open

| Port | Tuesday 09:22:55 (MEASURED, TCP connect) | What it is (DOCUMENTED unless marked) |
|---|---|---|
| 443 | open | EWS and OXPd 2 REST; **IPP at `https://<device>:443/ipp/print`** (HP: OXPd1 `oxpd-ipp-extensions-specification.md` "Service endpoint reference"; OXPd2 `guides/printJobIppExtensions.md` "IPP Service Endpoints") |
| 631 | open; TLS handshake, CN `NPI5A4E46.localdomain` | IPP. HP lists `http://<device>:631`; the measured TLS means IPPS on 631 too |
| 80 | open | EWS; HP also lists IPP on `:80` |
| 9100 | open | raw (JetDirect) print, no authentication and no TLS |
| 515 | open | LPD print, no authentication and no TLS |
| 7627 | open | OXPd 1.x SOAP web services (project records, X85 and X191) |
| 3910 | open | not identified (UNMEASURED) |
| 8080, 8443 | refused | controls |

- **Does 631 accept a job from a remote host?** HP's SDK says the IPP service "provides a consistent RESTful web service API for remote printing from server-based applications" (DOCUMENTED). Our own lab tool's `print` command (PR 39) was built to send one Print-Job, but the records show it **never ran against the M577** (BACKLOG line 677: "a real printer's port, path… UNMEASURED"). Whether this M577 prints a job sent from another host: **UNMEASURED**. That is the one test to run next (one Print-Job of a synthetic PDF, already built and dry-run tested).
- **One IPP setting to know about:** "Verify Certificate for IPP/IPPS Pull Printing" (EWS > Network > Advanced Settings > IPP Printing). It is on by default from firmware 6.25.0.730, and it makes the printer check the server certificate when it *fetches* a document (OXPd2 `guides/ews.md` lines 182-195; DOCUMENTED). Our design trusts by CA anyway, so leave it on.
- **Did our set-up change them?** I searched every STATUS and ANSWER file under `OXPd_2/1_Project_Definition/Briefs/` for EWS networking pages (Advanced Settings, IPP Printing, Printer Features, Web Services Security, CORS, Network Security). There were no hits on the printer. The only device writes on record are OXPd service calls:
  - EnableTestService ×1 and DisableTestService ×6
  - ImportCaCertificate and RemoveCaCertificate (X85, undone)
  - RegisterTopLevelButton (B2100)
  - UnregisterSignInAgent
  - X191's swap of the network identity certificate (2026-12-02; 443 and 7627 now present the lab-CA-signed certificate).

  So the ports are as the printer had them (MEASURED by absence in the records; a search, not a device read). The printer's own self-signed certificate is dated `notBefore Nov 24 21:41:41 2026 GMT` (X191 STATUS line 61). That suggests the device was set up or reset on 24 Nov, so its protocol settings are probably close to factory defaults. HP's actual FutureSmart factory defaults for each protocol: **UNMEASURED**, because HP's support pages did not answer the fetch (see Sources).

## 2. Can an administrator open (or close) them?

| Route | Where | Needs | Status |
|---|---|---|---|
| **EWS, one printer** | Networking/Network Settings for the protocols (IPP, IPPS, 9100, LPD); Security > "Printer Features: enable or disable printer features and ports"; Network > Advanced Settings > IPP Printing; Security > Web Services Security > **Enable CORS** | the device admin password | DOCUMENTED (OXPd2 `ews.md` lines 156-209; OXPdJS KB "System and Device Requirements"). Exact menu names vary by firmware (X191 found pages moved on `2510156_069175`) |
| **Web Jetadmin, fleet** | Config tab; clone one device's settings or apply a configuration template to a group, scheduled | WJA server on the customer network; device credentials | DOCUMENTED for CORS, proxy and CA certificates ("To configure a fleet of devices, use WJA", OXPdJS KB). Protocol toggles by WJA template appear only in secondary sources: treat as likely, not proven |
| **HP Security Manager** | policy-based fleet hardening and compliance; HP's best practice is IPPS on, IPP, 9100 and LPD off | HPSM licence and server | from search summaries of HP hardening articles only (HP's site timed out); UNMEASURED in detail |
| **Our server, through OXPd** | CertificateManagement (import our CA: already in the design, `02:668`); UIConfiguration (buttons); OXPd 2 solution-scoped CA import | admin password (1.x) or admin token (2) | DOCUMENTED. **Cannot** change network or protocol settings: HP forum, 2017, "there is not a way to configure a printers network setup with the OXPd SDK" (`Support-Forum/2017-05-25-115007953848`) |

So the "open a port" step is a customer-admin step done with HP's ordinary tools, the same tier as the CA and proxy steps the onboarding already lists. HP's engineering does not have to change anything.

## 3. Can the printer fetch the job itself? Yes: IPP Print-URI

- **OXPd 1.x (1.7 and later):** IPP **Print-URI** is extended by HP with `print-uri-user-name` and `print-uri-password` (HTTP Basic), `print-uri-cookie` (up to 4 sets, 4092 characters), and `priority-print-auth-cookie` (the current OXPd `uiContextId`). It comes with Priority-Print-Enter/Exit (0x4029/0x402A), which reserve the printer for the signed-in user. Helpers: `PrintURI(...)` and `PrintURIWithFinishing(...)` (copies, duplex, colour, finishings). An HTTPS document URL is validated against **the OXPd CA certificate store**. A failure aborts the job with `document-access-error` (`OXPd1-NET-Java/Docs/oxpd-ipp-extensions-specification.md`). DOCUMENTED.
- **OXPd JavaScript (FutureSmart 3.7 and later):** `oxpdprint.PrintUri(printTicket)` and `oxpdprint.PriorityPrintUri(uiContextId, printTicket)` run **in the printer's browser** and call the device's own IPP service over CORS. File types: PDF, PCL5, PCL6, PostScript, JPEG, TIFF, text. Copies 1 to 999, plex, colour, finishings (`OXPd-JavaScript/SDK/oxpd-javascript-2.6.0/doc/oxpdprint*.html`). Needs **CORS enabled on the device** and, for a server behind a firewall, the device's web proxy (`Knowledge-Base/General--226812527`). DOCUMENTED.
- **OXPd 2:** the same Print-URI attributes exist, but **"submit print jobs by reference to a reserved print device: currently not supported"** (priority mode), and the app must register a Print Job Agent (`OXPd2/Docs/SDK-Documentation/guides/printJobIppExtensions.md`, `printJobServiceOverview.md`). Plain Print-URI outside priority mode, and OXPdJS on OXPd 2 firmware: **UNMEASURED**.
- **Size limits:** none stated by HP. Microsoft limits a user to 1 GB per 15 minutes (UP FAQ). The printer gives up on a held fetch at its UI inactivity timeout (default 60 s per the 2017 forum post; it can be reset from page JS).
- The project already lists Print-URI as option (b) of D13 (`02_architecture.md:971`) and as "Print-URI fetch" in the device-to-server direction (`02:249`). What is new here is that the instruction can also come from the printer's own page, not only the server.

## 4. The printer button: what runs where

An OXPd button is a bookmark. When it is tapped, the printer's browser loads **our page from our server** (printer to server, outbound). Our HTML and JavaScript then run in that browser **only while the page is open**. Nothing of ours runs on the printer when nobody is at it. Universal Print itself needs no inbound connection anywhere: "There are no incoming requests to printers or connectors (all requests are outgoing)" (UP FAQ, DOCUMENTED).

| | (a) Run once at deployment (option 4) | (b) After a reset | (c) User signs in and releases (pull print) |
|---|---|---|---|
| What runs | An admin taps "Register this printer". The page asks our server to start a Microsoft **device-code** sign-in and shows the code or QR on the panel. The admin finishes it on a phone as Printer Administrator. **Our server** then makes the key and certificate request and calls the registration, and holds the device certificate and token | Power cycle: nothing to do; the registration lives on our server. **Factory reset**: our button, sign-in agent and CA import are erased with everything else, so there is no button left to press. The printer also makes a new self-signed certificate, which breaks our pin | Our sign-in (card or Entra) as today. The page lists the user's held Universal Print jobs, which our server already fetched from Microsoft outbound. On "Release", page JS calls `PriorityPrintEnter` and then `PriorityPrintUri` (on 1.x) with a one-time URL and a cookie. **The printer downloads the PDF from our server** |
| Connections | printer to server (page); phone to Microsoft; server to Microsoft. None into the printer | onboarding must run again from the server (server to printer on 7627 or 443), or through Web Jetadmin | printer to server (page and document); in-device page to its own IPP; server to Microsoft. **None from server to printer for the print** |
| Does UP need a sign-in? | Yes, delegated `Printer.Create` only (Graph `printer-create`): the device code fits exactly | No, as long as the server's registration survives | No; the server's device token polls |
| Removes the inbound port? | n/a | No | **Yes, for the print leg only.** OXPd 1.x's own sign-in calls still go from server to printer on 7627 |

What a button **cannot** do:
- Make the printer poll Universal Print. No code runs while the page is closed.
- Print Direct, unattended jobs.
- Put the printer into a lasting "pull print mode". Priority print lasts one user session and ends at the inactivity timeout. "Hold everything" is a Universal Print share setting (job release), set by our server, not a printer mode.
- Register the printer by itself. The registration material has to live on whatever polls, which is our server.

What (a) does give Kam is exactly his "self-registers at deployment" experience: the admin stands at the printer, taps once and signs in on a phone. It also answers "1000 printers" two ways: batch from the console (as today), or one tap per printer during rollout.

## 5. Recommendation and the three questions

**Design that needs least from HP (hybrid of options 1 and 4):**
1. Our server is the connector: it registers the printers (batch from the console, or the deployment button with a device code) and polls Microsoft, all outbound.
2. **Pull and Secure** (C-14's held flavours) are released at the panel. The page calls Print-URI and the printer fetches the document from our server over HTTPS, trusted through the CA we already push at onboarding.
3. **Direct** is pushed by our server with IPP Print-Job over IPPS on 631 (or 443) along the same server-to-printer path OXPd already needs (N-5). If a site will not allow any server-to-printer print path, offer it with all three flavours held (release at the panel), which needs a ruling from Kam against C-14.
4. Per-printer admin settings, set by our onboarding where OXPd allows it and otherwise by EWS or Web Jetadmin: our CA (OXPd, already designed), **CORS on** (EWS or WJA; not settable by OXPd), and IPPS on (it already is on the M577).

Next measurements, read-only or one job, each needing Kam's word for the device: (i) one Print-Job from this Mac to `ipps://192.168.8.157:631/ipp/print` using the built lab `print` command; (ii) one Get-Printer-Attributes to see whether `operations-supported` lists Print-URI (0x0003); (iii) one OXPdJS `PrintUri` from a test button page.

**One question each, sharper than ANALYSIS.md:**
- **HP:** "On OXPd 1.x (M577, FutureSmart 5) and on OXPd 2 printers, may a solution page call `oxpdprint.PriorityPrintUri` (OXPdJS 2.6) so the printer pulls a PDF over HTTPS from our server, and is Print-URI to a reserved OXPd 2 device on the roadmap ('currently not supported' in Beta 10)?"
- **Microsoft:** "May an ISV's multi-tenant server register physical printers with Universal Print through a device-code sign-in by a Printer Administrator (Graph `printer: create` with `connectorId`), hold the device certificates, and deliver jobs to the printer itself? Must anything be enabled for our app ID?" (This combines M1-M3.)
- **Steve:** "If held jobs (Pull and Secure) are released from our button on the printer, and only Direct jobs are pushed from the server, does that meet your Universal Print requirement? Will customers' networks let our server reach the printers on 631 or 443, as they already must for OXPd on 7627?"

## Sources (fetched 2026-12-03)
- HP SDK library (local, read-only): `/Volumes/DEV-Working/Datasec/Friday/2026-11-19_oxpd-friday-work-and-library/OXPd/`. Files used:
  - `OXPd1-NET-Java/Docs/oxpd-ipp-extensions-specification.md`
  - `OXPd2/Docs/SDK-Documentation/guides/printJobIppExtensions.md`, `printJobServiceOverview.md`, `ews.md`, `pullPrintDemoGuide.md`
  - `OXPd-JavaScript/Docs/oxpd-javascript.md`, `SDK/oxpd-javascript-2.6.0/doc/oxpdprint.html` and `oxpdprint.PrintTicket.html`
  - `OXPd-JavaScript/Knowledge-Base/General--226812287-SDK-Architecture.md`, `General--226812527-System-and-Device-Requirements.md`
  - `OXPd1-NET-Java/Support-Forum/2017-05-25-115007953848-Configure-printers-without-Jetadmin.md`, `2017-06-28-115006992087-Printing-large-IPP-jobs.md`
- Microsoft Learn: https://learn.microsoft.com/en-us/universal-print/fundamentals/universal-print-faqs (updated 2025-11-11) and https://learn.microsoft.com/en-us/universal-print/fundamentals/universal-print-connector-overview (updated 2024-06-11).
- HP web: https://support.hp.com/gb-en/document/ish_6894762-6894831-16 and https://support.hp.com/id-en/document/c05064941 both **timed out** (no data in 30 s). The hardening points in section 2 come from search-result summaries of those pages and are marked as such. The Web Jetadmin protocol-template claim rests on secondary sources (Scribd WJA guide, a training video).
- Project records: `OXPd_2/1_Project_Definition/Briefs/` (X85, X191 and B2100 STATUS files), `BACKLOG.md` line 677, `Design/02_architecture.md` lines 249, 260, 565, 668, 971 and 1035, `Design/05_readiness-to-build.md` lines 199 and 221, `CLARIFICATIONS.md` lines 2104-2220 (Relay site connector).
