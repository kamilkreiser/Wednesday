# CHANGES: OXPd Security Architecture v0.1 -> v0.2 (2026-12-03)

Base: v0.1 source `2026-12-03_B2520_security-architecture/OXPd_Security_Architecture_DRAFT.md` (the Mermaid source of
`render/OXPd_Security_Architecture_v0.1_DRAFT.*`). v0.2 source: `OXPd_Security_Architecture_v0.2_DRAFT.md` in this folder.
Nothing of v0.1 was deleted; every change is an addition or a narrowing marked "(new in 0.2)" or "(0.2)" in the text.

## Source keys used by the new text (the document names them; this file resolves them)
| Key | File | Read how |
|---|---|---|
| PT:n | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s367/x213/STATUS.md` line n (the M577 test record, final write 10:24:19) | read whole; X213 case folders `ha/ hb/ hc/ t1/ t2/ t0/ t9/` re-read for the 8-claim check (REPORT.md) |
| UPP:n | `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2527_up-release-plan/PLAN.md` line n | read whole |
| DN hh:mm:ss | `/Volumes/Datasec_DEV/TUESDAY/0_Brain/daily_tuesday/2026-12-03.md`: 09:22:55 measurement on line 98, 09:53:16 measurement and the coordinator's 443 design reading on line 109 | `grep -n` |
| PO hh:mm:ss | the product owner's live-board messages, view=tuesday, by `bash .../tools/kam_msgs.sh 40` at about 10:28 AEDT (output kept in the session scratchpad `kam40.txt`, lines 106-119) | quoted verbatim |
| main 7e2c053c | `fleet/state/s368/d2527/src/datasecau-OXPd_2-7e2c053c.../` (the planner's tarball); main confirmed `7e2c053c` by `gh api -X GET repos/datasecau/OXPd_2/commits/main` at 10:28:38 AEDT | `sed -n`, `grep -n` |

## Every change, with its source
| # | Where in v0.2 | Change | Source |
|---|---|---|---|
| 1 | Title table, edition line | 0.1 -> 0.2, "SECOND DRAFT FOR INTERNAL REVIEW" | this revision |
| 2 | Document control | Row 0.2 added | this revision |
| 3 | How to read | Two new marks: **Measured** (test printer, test tool, not product code) and **Relayed**; source keys PT, UPP, DN, PO; statement that Built marks stay at `a0b323bf`, main is now `7e2c053c` (PR 148), and only the lines 0.2 cites are re-read there | gh GET 10:28:38 |
| 4 | BLUF, new bullet "Port 443" | PO's 09:52:55 words verbatim; the coordinator's reading (443 for every UP leg and every server-to-printer IPP call, no new port; 7627 stays) labelled as NOT a ruling; IPP on 443 measured | PO 09:52:55; DN 09:53 (line 109); DN 09:53:16; PT:23 |
| 5 | BLUF, new bullet "Universal Print release" | Pull at sign-in, Secure pick page, push on 443: Designed, not built | UPP:15, 28-36 |
| 6 | BLUF, new bullet "What the test printer showed" | https fetch validates server (Hc printed; Ha/Hb refused in TLS, no request); one-use link refused on reuse; push on 443 printed with no credential; hardening pointer | PT:19-22 |
| 7 | BLUF, "Biggest open items" | Adds Q-13 (which CA store the fetch trusts via OXPd import); "first printer tests" reworded to "first test of the product's own code on a printer" (the printer itself has now been tested by a tool) | PT:184 |
| 8 | 0A connection table, server-to-printer IPP row | "631 or 443 by model" -> 443 (design reading), push measured on the test printer, other models Open | PT:22; section 9.1 |
| 9 | 0A connection table, new row printer-to-server | HTTPS 443 fetch of a one-use link, only if that branch ships; Designed | UPP:57; PT:19 |
| 10 | 2.2 text diagram | `IPPS 631-or-443` -> `443 (REST, IPPS) / 7627 (OXPd 1.x)` | section 9.1 |
| 11 | 6.3 job path | Notes 02:562 says 631 or 443; 0.2 takes 443; plan lists 631 unused | UPP:60 |
| 12 | **New 6.4** "Release flow: Pull at sign-in, Secure on a pick page" | Status Designed/not built; whose reading (UPP:7 own caveat; PO 10:08:03); shape; background poll (Pull/Secure listed, not fetched); per-sign-in release keyed on the verified sign-in event; three delivery branches with push the default; Print-URI not built (0 source files, control 10); http branch not recommended; where state lives; HP's behaviour **Relayed** (PO 09:51:40 and 09:55:44 verbatim, no person named) with the coordinator's reading; open items | UPP:7, 15, 23-49, 167-176; PO 09:51:40, 09:55:44, 10:08:03; 02:681; Server README:261-263; source search at 7e2c053c (REPORT check 9) |
| 13 | 9.1 outbound bullet | One sentence: 0.2 narrows IPP to 443 | section 9.1 sub-section |
| 14 | **New 9.1 sub-section** "The port 443 stance" | PO words verbatim; coordinator's reading (labelled, not a ruling); per-leg port table; 631/80/9100/515 unused; measured: 09:22:55 open/refused set and 631 TLS (factory default UNMEASURED), 09:53:16 IPP over TLS on 443, every test request on 443; customer admin step; 7627 default on all models UNMEASURED | PO 09:52:55; DN line 98 (09:22:55), line 109 (09:53, 09:53:16); UPP:55-60; PT:22-23, 180; Server README:337 |
| 15 | **New 9.4** "Print-by-reference and push on the test printer" | Setting (firmware, 443, no credential, test tool not product code, 3 pages); six-case table Ha, Hb, Hc, T2a, T2b, T1 each with PT lines; what the printer advertises on 443 (reference-uri-schemes http, uri-security none,tls, auth requesting-user-name; T0=T9 equal); what it shows; not measured | PT:22, 62-64, 73, 79-82, 85, 91-92, 97, 105-106, 110, 118, 120, 126, 128, 135, 139, 145, 151-155, 179, 180, 186, 187; request file `x213/tools/x213-print-job.test` (only `requesting-user-name`, lines 10 and 32) |
| 16 | 10.3 table, new row | "Our CA and the printer's print-by-reference fetch": Measured (certificate-page CA trusted, others refused); OXPd-import CA = Open Q-13, test being prepared (lane A of this commission, not named) | PT:19-20, 110, 184 |
| 17 | **New 10.4** "Printer-side hardening points from the test printer" | H-1 server validation + CA-store requirement (Designed: https-only link under onboarding's CA; Open: store, name/expiry/revocation); H-2 one-use links (Designed: ledger, not built; http not default); H-3 unauthenticated push on 443 (Designed: pinned TLS push to ipps/https addresses only, release only for a verified sign-in; Open: printer-side credential/restriction); H-4 `uri-security-supported = none` and `reference-uri-schemes = http` advertisements (Designed: server never reads them; Open: deployment-guide line). Each mitigation labelled the coordinator's reading | PT:19-22, 62, 64, 70, 82, 120; UPP:37-38, 48, 72; Server README:261-262 (same text at a0b323bf and 7e2c053c, md5 equal); main 7e2c053c `PanelDevices.cs:73-79` |
| 18 | 12.1 responsibility split, Printers row | Adds "port 443 reachable from the server (0.2)" | section 9.1 |
| 19 | 14.1 validations | V-06 (C2: OXPd-import CA, then removed), V-07 (release-flow device run, at most 4 pages) | PT:184; UPP:87-95 |
| 20 | WF-06 | Caption sentence added; push arrow now "over TLS on 443"; diagram re-rendered | section 9.1 |
| 21 | **New WF-09** swim lane | Background poll, verified sign-in as release key, Pull dialog vs Secure pick page, fetch + push on 443 + report state; Designed, not built | UPP:23-39 |
| 22 | 16, Q-04 | Reworded to 443; test-printer result and PIN unmeasured added; sources PT:22-23, UPP:174 | PT:22-23; UPP:174 |
| 23 | 16, new L-15 | Unauthenticated push on 443 | PT:22; 10.4 H-3 |
| 24 | 16, new L-16 | Misleading advertisements | PT:62-64; 10.4 H-4 |
| 25 | 16, new Q-13 | C2: CA via OXPd import trusted by the fetch? | PT:184 |
| 26 | 16, new Q-14 | Fetch checks name / expiry / revocation? | PT:180 |
| 27 | 16, new Q-15 | Printer-side IPP credential / restriction | 10.4 H-3 |
| 28 | 16, new Q-16 | HP application's delivery behaviour (relayed only) | UPP:176; PO 09:55:44 |
| 29 | References | Sentence naming the 0.2 sources and pointing to this file | this file |

## Not changed (deliberately)
- No Built claim of 0.1 was re-pinned to `7e2c053c`: the commission asks for the additions only; PR 148 (Mailflow pages) touches none of the security text 0.1 cites as far as this writer knows, but that was NOT checked (UNMEASURED).
- v0.1's `SOURCES.md` is not copied or edited; this file carries the 0.2 sources.
- No name of a person; HP's answers are attributed to "HP's answers, passed on by the product owner".
