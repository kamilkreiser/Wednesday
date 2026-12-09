---
date: 2026-12-09
type: reference
source: Kam live board 2026-12-09 15:40:43 view=tuesday; read by Tuesday s512
status: live
---
# HP PolicyMapper (Policy Converter) — relevance review

**Kam, verbatim:** "one more thing to review.  This might only be relevant at code level but here is a HP migration tool that might be relevant to HPSM, OXPd or security composer (I think none but please check) /Volumes/DEV-Working/Datasec/WIP/PolicyMapper"

## FOUND
- Folder: `PolicyMapper Documentation.pdf` (4 pages, PDFium, 2026-02-17) + `Policy Converter 1.0.1.exe`, `Policy Converter 1.0.2.exe` (388 MB total; NOT opened or run).
- What it is (pdftotext, whole document read): a Windows desktop app that converts legacy **Web Jetadmin XML policy templates into JSON** for import into **HP Workforce Experience Platform (WXP)**; single or folder mode; a conversion report CSV lists unsupported settings; encrypted settings (passwords) are left blank. System requirements: Windows, admin rights may be needed. No API, no file format specification, no device or firmware list, no mention of OXPd, Security Manager, EWS scripting or certificates.
- Project records (CLAUDE.md + CLARIFICATIONS.md of each, `/usr/bin/grep -o -i -c`): WXP / Workforce Experience 0 in all three; Web Jetadmin 0 in Composer and HPSM-POC, 3 in OXPd_2 (CLARIFICATIONS.md:2670-2674 OXPD2-87: the client defines and deploys its own certificate authority "through WebjetAdmin or EWS or our tool"; :3010 opening a port through Web Jetadmin/EWS). Controls: 'polic' 187 / 4 / 22; 'security manager' 6 / 5 / 2.

## VERDICT (Tuesday's)
Not relevant to any of the three builds. It is a one-way migration helper between two HP management consoles (Web Jetadmin -> WXP). Nearest touch: OXPd's OXPD2-87 names Web Jetadmin as one route a client might use to deploy its CA; this tool converts policy templates and blanks encrypted values, so it does not serve that. Security Composer and HPSM-POC records never mention WXP or Web Jetadmin.

## TESTED / NOT TESTED
Tested: the PDF text whole; three projects' rules and clarifications files by grep with controls. Not tested: the installers (not opened); the projects' code and other documents (not searched); HP WXP's JSON schema (not on disk).
