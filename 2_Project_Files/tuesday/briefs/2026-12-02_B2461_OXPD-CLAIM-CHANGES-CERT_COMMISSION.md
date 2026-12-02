# COMMISSION B2461 (Tuesday s362, 2026-12-02): does claiming or provisioning the M577 change its 7627 certificate? And what the CA certificate route costs

**You are a read-only desk analyst. NO device contact of any kind** (no handshake, no GET to the printer, no EWS). Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY your report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2461_ANALYSIS.md` (first line `ANSWER: <one sentence>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2461/`.

## Kam's question, verbatim (live board 2026-12-02 14:25:54)
"RE OXPd Lib - the printer is currently unprovisioned. When a company deploys printers, they have to claim them. Once they do through Command Centre (or through our tool) this puts the printer in the organisations cluster. Would this process change the status and state of a printer? If yes, this might address the issue. Alternatively we should look at the CA Certificate approach."

## What is measured already (read, do not redo)
- `tuesday/briefs/2026-12-02_B2456_ANALYSIS.md` and `..._B2448_ANALYSIS.md`: the M577's 7627 certificate is self-signed, CN = SAN = `NPI5A4E46.localdomain`, no IP in the SAN; HP's OXPdLib on modern .NET exposes no setting reaching 7627, so .NET rejects the name and the chain.
- So the question is precisely: **does claiming/enrolling the printer (HP Command Center, HP Security Manager, HP Web Jetadmin, or our own tool's provisioning) replace or re-issue the printer's identity certificate, and if so, with one whose chain and name a .NET client can trust by default (or via a CA we hold)?**

## Where to look (cite file:line or URL for every claim; mark MEASURED-from-source or UNMEASURED)
1. The OXPd project's analysis and design records: `<OXPd_2>/1_Project_Definition/Analysis/` (C1, C2 and others), `Design/`, `CLARIFICATIONS.md`, `Review/`, the printer-needs list `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-11-23_B1968_PRINTER-NEEDS.md`. Search for: claim, enrol, enroll, provision, Command Center, Security Manager, Jetadmin, certificate, SCEP, CSR, identity certificate, cluster.
2. HP's public pages by GET (HP support/developer docs on Command Center device claiming, HP Security Manager certificate management (it is known to manage device identity certificates, e.g. via SCEP or a CA; confirm from the page), Web Jetadmin certificate deployment, FutureSmart identity certificate behaviour).
3. Whether the M577 (FutureSmart 5.10, OXPd 1.x) is supported by whichever claim path you find.

## The answer Kam needs
- **Claim path:** YES/NO/UNKNOWN that claiming or enrolling changes the identity certificate, by which tool, and whether that new certificate would be trusted by our .NET client (issuer, name). If a tool can push a CA-issued identity certificate (SCEP or a CA template), say which, what it needs (licence, a CA, the printer's admin password), and whether that IS the CA route done at scale.
- **CA route, costed:** the steps (EWS CSR or a management tool), who does each (a seat with the printer grant vs Kam), whether it survives the printer re-issuing its own certificate, and what a customer site would have to do.
- **Recommendation**, one line, with its reason.
- **Questions for Steve (and then HP), only where the sources leave it UNKNOWN.** Kam, 14:26:41 verbatim: "If you need more info on this, I can involve Steve and then HP to clarify". Write each as one plain question with a blank answer line, in a section `## FOR STEVE`, at most five, none already answered by the project's records or Jira OXPD2 (search Jira by GET with the OXPd project's credentials as DRAFTER_RULES allows; say which searches you ran).

## Binding lines
No `cd`; quote every path (`<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`, holds `!`). Every recursive search under `<OXPd_2>` carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`; never open those folders. Never type a clock. No device, Jira, GitHub, Azure or mail action; GETs to public HP pages only.
