# OXPd: how an OXPd printer can take Universal Print jobs

Read-only analysis, 3 December 2026, from Kam's card "start a read-only look at how an OXPd printer gets Universal Print jobs" (option a, "Start it now"). Written by an analyst agent for Tuesday; saved by Tuesday from the agent's returned text (the agent could not write files). Nothing was built, run against a tenant or printer, or sent.

## BLUF

The problem from part 2 ("a web server cannot go and grab a print job") does not block the plan we already have. Our server is not only a web server: its Universal Print part (component C12) is a background worker that asks Microsoft for jobs over outbound HTTPS and sends each job to the printer's own secure print port (IPP over TLS). HP's Workpath app does exactly this today from the printer, and Microsoft's own connector does it from a Windows machine. Microsoft says a connector can run "using an Azure VM" in regions "with access to your WAN", and that "Microsoft partners offer different implementations of the Universal Print connector, such as appliances". So the printer does not need an app of ours on it.

**Recommendation: keep the current design (option 1: our server is the connector, three registrations per device).** It fits Kam's three-printers ruling (C-14) unchanged.

It needs three things we do not have yet:
- **A Microsoft answer** that a third-party server may register printers it does not run on, which registration route to use, and which client id (open question OQ-9).
- **The network path (N-5):** server to printer must also carry the print port, 631 or 443.
- **The loop itself:** today only the registration pieces and the print-protocol code exist.

Two methods Microsoft documents are fallbacks, not replacements: its Windows connector at each site, and Graph's pull-print extension. A printer registering itself looks unavailable on OXPd-only HP printers, because Microsoft's partner list sends "HP" to the Workpath app; HP has not confirmed this.

## 1. The problem as part 2 left it
- Question 33: Steve said "No clue", that the physical printer must be registered, that a connector is possible but undesired, and "The printer would need an app on it. I'm guessing here to poll... I'm speculating". Kam replied "We need to come back to that." (`tuesday/briefs/2026-12-02_B2483_ANALYSIS.md:58`)
- Kam on registering one printer at a time: "which is a problem if you're doing 1000" (P2:177, B2483 line 103).
- Steve's two must-haves: Universal Print and Microsoft's sign-in flow (P2:338-342, B2483 line 117).
- How Workpath works today: the app on the printer registers up to three cloud printers per device; every 10 s it asks Microsoft for jobs, then pushes each one to `https://<printer-ip>:631/ipp/print`. The job already travels over the network to the printer's print port; the app only does the asking. (`OXPd_2/1_Project_Definition/Analysis/A3_onedrive-sharepoint-universalprint-source.md:24-28, 189-203`)

## 2. Kam's rulings that bind the answer
- **C-14** (card q17, "a — As assumed", `CLARIFICATIONS.md:82-86`): keep the three printers per device with the same naming, register with an interactive admin sign-in in the server console, and hold "Secure" jobs in the cloud/server rather than on the device (`Design/03_plan-of-attack-and-build.md:481`).
- **C-97** (2026-11-27 17:51:05): a separate test registration (`CLARIFICATIONS.md:1330, 1358`).
- The design built on these: requirements F50-F54 (`Design/02_architecture.md:110-114`), decisions D15 and D16 (`02:973-974`), section 5.6.5 (`02:558-570`). OQ-9 is still open (`02:783`).

## 3. What Microsoft documents (all read 2026-12-03, learn.microsoft.com/en-us/...)
| Page | What it says |
|---|---|
| universal-print/fundamentals/universal-print-connector-overview | A printer that cannot talk to Universal Print itself needs a connector, which "fetches print jobs from Universal Print and delivers them to their target printer". Partners offer their own connectors. |
| universal-print/plan-your-architecture | Run the connector "on an on-prem machine or using an Azure VM", in regions "with access to your WAN"; use it to register many printers in bulk. |
| universal-print/fundamentals/universal-print-connector-installation | Windows 11 / Server 2025, .NET 4.8, running 24x7, Printer Administrator plus a licence to register. Warning: never run a cloned connector in parallel ("The connectors will interfere with each other"). |
| universal-print/fundamentals/universal-print-connector-how-many-printers | 150 printers on a B2s VM, 600 on a B2ms; each printer prints one job at a time. |
| graph/api/printer-create | Registers a printer from a certificate request. Delegated `Printer.Create` only; app-only "Not supported". Optional `connectorId`: "ID of the connector acting as a proxy to the printer". |
| graph/universal-print-concept-overview | Pull printing: a virtual printer plus a trigger holds jobs; on a badge swipe your app lists the user's jobs and redirects them to the physical printer. |
| graph/api/printjob-redirect | App-only `PrintJob.Manage.All`; works only while a task started by the app's own trigger is processing. |
| universal-print/fundamentals/universal-print-configure-job-release-settings; universal-print-qrcode | Holding jobs is set per printer share. QR-code release is always on and works for connector printers. Badge release counts once only if the printer provider has integrated it with Universal Print. |
| universal-print/fundamentals/universal-print-anywhere-overview | Printers can be registered "through some proxy component, such as the Universal Print connector". |
| universal-print/fundamentals/universal-print-partner-integrations | The "HP" entry points to Workpath devices and "The HP for Universal Print Workpath app". Datasec is already listed as a partner. ezeep Hub and Y Soft OMNI Bridge are connector appliances; Kofax ControlSuite is tagged #connector. |

## 4. The ways an OXPd printer could get Universal Print jobs

**Option 1 — our server is the connector, three registrations per device (the current plan).**
- How it works: a Printer Administrator signs in once in the console and registers a batch. Each printer-and-flavour gets its own key, certificate and device token. The server asks Microsoft for jobs, streams each document and sends it to the printer on port 631 or 443 (spike S6), passing on any PIN. For Pull it releases the user's jobs at card sign-in; for Secure the user picks jobs on a page. Asking Microsoft is outbound, so the server can sit in the client's Azure; only the send to the printer needs a route in, the same N-5 route OXPd already needs for 443 and 7627 (`05_readiness-to-build.md:221`).
- Needs: from Microsoft, a yes plus the route and client id (M1-M3); from HP, the secure print port open and accepting a job with a PIN from a remote server (H2); from the client, an admin, the network path, licences, and sharing the printers in the portal.
- Code at main 030e7ac3 (read by GET 2026-12-03): built so far are the registration material, the registration submit and status check, the device-token message builders, the print-protocol codec and the resumable document stream. Not built: the admin sign-in, the wait loop, sending the device-token request, the Direct and Pull loops, the job map, and the send to the printer.
- Risk: medium. Whether Microsoft accepts a server registering printers for others is UNMEASURED; up to three private keys per printer sit in one store (R14); two server nodes on the same registration would clash like cloned connectors, so the HA pair (R11) must poll from one node only; no certificate renewal; jobs registered through Graph failed on some models (R8).
- Fit: full. Keeps all of C-14; batch registration answers the "1000 printers" worry.

**Option 2 — Microsoft's Windows connector, or a partner appliance, at each site.**
- Each HP printer is a Windows print queue with a driver on a 24x7 Windows host. Our server does nothing for Direct printing; release becomes Microsoft's QR-code portal instead of the card tap (Microsoft names no way for a third party to integrate badge release).
- Risk: low technically, high against the requirements: it breaks C-14 and F53 and adds Windows hosts; Steve called it "undesired". Fit: poor. Fallback only.

**Option 3 — Graph pull-print extension for Pull and Secure.**
- A virtual queue plus a trigger holds jobs; at sign-in the server redirects them to the device's own registered printer. Needs app-only permissions with admin consent; the task-definition permission name and production support are UNMEASURED.
- It still needs option 1 or 2 for the physical printer, so it adds to option 1 and replaces nothing. It changes the naming to one shared pull queue plus one printer per device, which departs from C-14 and would need Kam's ruling. Fit: partial; worth asking Microsoft later.

**Option 4 — the printer registers itself (native firmware).**
- OXPd apps are pages and callbacks served by our server; nothing of ours runs on the printer to poll. Microsoft's "HP" entry is the Workpath app, so a printer without Workpath appears to have no native route. Whether any FutureSmart firmware has one is UNMEASURED (H1). Fit: none today.

## 5. Which fits
Option 1. It is already the plan (D15, F50-F56, 5.6.5), keeps C-14 whole, and matches a pattern Microsoft names (a partner connector, including on an Azure VM on the client's network). The "app that polls" is our server's background worker. What blocks it is M1-M3 and N-5.

## Questions for Microsoft
- M1. May an ISV's server act as a Universal Print connector for physical printers it does not run on, and does that need a partner agreement or validation?
- M2. Which registration route is supported for such a server: Graph `printer: create` with `connectorId`, or the `register.print.microsoft.com` service the HP Workpath app uses?
- M3. May the device token's `client_id` be the ISV's own multi-tenant app registration, and must anything be enabled for it on Microsoft's side?
- M4. Can a third party's badge sign-in show as an integrated "Printer-supported" release method on a connector-registered printer, so users release only once?
- M5. Can a `printJob: redirect` target be a printer registered through a third-party connector?
- M6. Is an active/passive pair of servers holding the same printer registrations supported, given the warning against cloned connectors?
- M7. Is there a supported way to renew a printer's Microsoft-issued device certificate without registering it again?
- M8. Is the registration's `notification_url` a supported way to learn of new jobs instead of polling, and where is it documented?

## Questions for HP
- H1. Does any FutureSmart firmware on OXPd devices without Workpath offer native Universal Print registration?
- H2. On OXPd 1.x and OXPd 2 printers (the M577 first), is the secure print port (IPP over TLS, 631 or 443) on by default, and does it accept a print job with a PIN from a remote server?
- H3. Does HP expect the "HP for Universal Print" protocol logic to be reused on a server for OXPd printers, or does HP plan its own server-side Universal Print for OXPd?

## Not measured
Whether Microsoft allows a third-party server to register printers it does not run on, and which route and client id (OQ-9); the task-definition permission name and whether Graph pull-print is in production use; whether any HP firmware has native Universal Print; whether the print port is open on the M577; whether badge release can be integrated for a connector-registered printer; licence cost; whether `notification_url` is supported; the part-2 transcript itself (B2483's quotes were relied on, not the transcript). Nothing was run against a tenant, a printer or Microsoft's services.
