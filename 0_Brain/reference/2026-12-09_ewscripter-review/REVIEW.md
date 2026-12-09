# EWScripter review (Kam's forwarded files, 2026-12-09)

Verdict: NOT RELEVANT to the OXPd work (a small, indirect usefulness for test-printer housekeeping is possible but inferred, not measured).

## FOUND

### 1. What EWScripter is
Vendor is HP (copyright "HP Development Company, L.P.", User Guide p.8; Rev. 1, February 2016). It is a small Windows command-line utility (EWScripter.exe -a play -f script.xml -d device-or-list.csv, User Guide p.2) that reads or writes configuration on one or many printers of the same model family (User Guide p.2). It does so by replaying scripted HTTP GET/POST/PUT against the device's Embedded Web Server (EWS), plus SNMP and bi-directional PJL, and can save results to CSV for import into HP Web Jetadmin (Admin Guide p.11, p.38-39, User Guide p.2).
Decisive sentence, Admin Guide p.11: "EWScripter is a small command line utility with which you can script any device webserver by sending a series of HTTP Get and HTTP Post commands contained in a XML file."

### 2. Does it touch OXPd 1.9, OXPd2, Workpath, or M577 / FutureSmart 5 (5.10.0.7)?
Answer: NO, with one passing mention of the word OXPd that points away from it.
- Only OXPd hit (Admin Guide p.11 under Introduction; identical text Quickstart p.12): "If the customer wants to integrate configuration capabilities into his own processes/scripts/applications other than using OXPd/SNMP/PJL." This lists OXPd as an ALTERNATIVE route that EWScripter is a substitute for. The tool does not use, install, enable or configure OXPd.
- OXPd 1.9, OXPd2, SDK Beta 10/11, Workpath, M577, LaserJet, FS5, "5.10": zero hits in all three PDFs.
- FutureSmart is mentioned (12 hits admin, 5 quickstart) but only as a family label for the EWS login/wizard style; no FutureSmart version beyond FS3/FS4/FS4.5 is named. FutureSmart 5 is never mentioned.
- Search method: pdftotext -layout on each PDF, then case-insensitive /usr/bin/grep -o -i -c per term on the full untruncated text. Counts (admin / quickstart / user guide): OXPd 1/1/0; OXP 1/1/0; Workpath 0/0/0; "Work path" 0/0/0; M577 0/0/0; LaserJet 0/0/0; FS5 0/0/0; "5.10" 0/0/0; OpenExtensibility 0/0/0; OAuth 0/0/0; Solution 0/0/0.
- Positive controls that DID hit, proving the extraction and search work: OXPd (1/1/0, line quoted above), FutureSmart (12/5/0), SNMP (61/15/0), PJL (13/7/0), "Web Jetadmin" (3/2/16).
- The binary (.exe) was NOT read, so what it does beyond the documents is unknown.

### 3. Firmware / device-model / OS requirements stated (verbatim)
The documents state NO minimum firmware version, NO supported-model list and NO explicit OS/.NET requirement. What they do say:
- Admin Guide p.12 (Prerequisites): "Usually if you create a script for Oz, it will be compatible with other Oz devices with the same EWS (mostly firmware dependent). Same for FutureSmart. So if you like to create a script for a FutureSmart device but don't have the exact model handy, in most cases it will do if you create it on any another FutureSmart device with the same feature-set/EWS." (Quickstart p.13 near-identical.)
- Admin Guide p.12 required components: text editor, "Wireshark or Fiddler for Network Traces (free)", "Any Browser", "A Device".
- Admin Guide p.18: "Basically, we have two types of Log-Ins on our devices. The HTTP Basic authentication (Pro, Oz) and authentication through a custom form and cookies (FutureSmart)." and "**NOTE: The EWS login post has changed with SF4 compared to FS3." (sic)
- Quickstart p.17: "STEP 1 - COPY/PASTE **For FutureSmart 4.5 or higher**" (login block); Admin Guide p.20 heading "HTTP POST (New FS4 login with CSRF support)"; Admin Guide p.30 refers to "a FS4.5 sign in hhtps post".
- Admin Guide p.10 / p.18 (CSRF): "CSRF needs HTTPS, it will not work over HTTP." and "<protocol>https</protocol>" must be in the playlist.
- Admin Guide p.4 (v4.8.0): SNMP v3 needed for reboot and SNMP commands; "<snmpv3authprotocol> can be: MD5, SHA, SHA256, SHA384, SHA512 / <snmpv3privacyprotocol> can be: AES128, AES192, AES256, DES, TripleDES"; "Match to the settings in the printer (printer has less setting choices)".
- Admin Guide p.17: concurrent connections on "Port 7627" (p.4: "MaxThreads ... network connections opened (Port 7627)").
- Admin Guide p.6 (v4.4): "This version is now digitally signed".
- OS: only indirect. Samples are Windows paths (c:\temp\...), a Windows Task Scheduler remark (User Guide p.7) and the tool is a .exe (zip listing). User Guide p.4: Web Jetadmin import steps are for "HP Web Jetadmin 10.4 or earlier" (SR1 spring 2016 noted, p.7).
- Zip: single member EWScripter4.8.1.0.exe, 1,710,152 bytes, dated 12-05-2025 (listed only; not extracted or run).
- Version drift note: PDFs are v4.8; the zip is 4.8.1.0 (newer than the guides' 4.8.0 changelog).
For the firmware compatibility register: no row can be filled from these files for FutureSmart 5 / 5.10.0.7 / M577. The register entry would be "not stated by vendor; FS4.5+ login documented; FS5 untested".

### 4. Usefulness to the OXPd project
Measured (from the documents): it can log in to a FutureSmart EWS (FS4.5+ login documented, admin password via XML/CSV), replay recorded EWS form posts across a list of printers, read values (including firmware via SNMP OID 1.3.6.1.4.1.11.2.3.9.4.2.1.1.3.6.0, labelled GetDeviceFirmware, Admin Guide p.38), reboot devices (p.17), and push WS tickets (p.40). Inferred (not tested, nothing here proves it for FS5 / M577): in principle it could bulk-apply EWS settings or collect firmware strings across several test printers, e.g. as a convenience for a fleet inventory. But every capability is a generic EWS replay that you must trace and author yourself per setting; there is no OXPd, Workpath or solution-install function, nothing to enable OXPd, and no stated FutureSmart 5 support. HP's own documents also call it a fallback for when Web Jetadmin/other HP tools do not cover a need (p.11). The user guide itself is largely about Web Jetadmin user-defined-setting import. Running an unvetted Windows exe that handles printer admin passwords is a risk that outweighs this marginal benefit for the OXPd work.

### 5. Verdict
NOT RELEVANT (generic EWS/SNMP/PJL scripting utility; OXPd mentioned only as an alternative it replaces; no FS5, M577, OXPd2 or Workpath content).

## TESTED
- Read in full: User Guide (8 pages, all text), Quickstart (22 pages, all text), Admin Guide (45 pages, all text via pdftotext; pages 1-45 text read; screenshots/images inside the PDFs were NOT viewed, so content that exists only as picture, e.g. sample XML screenshots on Admin pp.7-9, 22-30, 31-37, User Guide pp.2-6, could contain words not in the text layer).
- Term counts run on the full text for OXPd, OXP, Workpath, Work path, M577, LaserJet, FS5, FS4, FutureSmart, firmware, 5.10, OpenExtensibility, OAuth, Solution, Oz, Pro, Windows, .NET, SNMP, PJL, Web Jetadmin, 7627; positive controls hit as listed above.
- Zip: `unzip -l` listing only. NOT extracted, NOT executed, NOT scanned or hashed. Nothing about the exe's behaviour or real device support is verified.
- Not tested: no printer was contacted; no claim here is verified against an M577 or FS5.

## HOW
pdfinfo/pdftotext -layout to the session scratchpad (not the project), reads of the text, case-insensitive counted greps on untruncated text with positive controls, page numbers taken from the "Page N of M" footers (Admin, Quickstart) and printed page numbers (User Guide). Only this file was written.

EWSCRIPTER REVIEW: DONE
