# DRAFTER REPORT: Seat D 94th brief (Kintsugi mail set-up, organisation census, lag census), 2026-11-30

Written by the drafter. Touched: the two files in this folder named D94, plus the session scratchpad. No box, no mail, no Linear, no git write, no `cd`, no `rm`, no az.

## 0. Slips and disclosures (read first)
- **C2 below is a slip against the commission's "no command against any server":** I ran ONE `git -C <shared checkout> ls-remote origin develop` (a read of GitHub, no write, no auth beyond the checkout's own config) to learn whether the shared checkout is stale. Result: develop head `013afdf5ed42a813cd3fb13ab30b1df1a4d58faf`. The brief says so in its first paragraph. The shared checkout's own HEAD and origin/develop ref read `0e6479d7b6c06b6f8a77aae1cbad167afbdaa089` (committed 2026-11-10); it is not shallow and has no promisor.
- My first two Bash calls were refused by hooks (a `cd` in a helper line; an unquoted `=====`). Neither ran. Not repeated.
- The brief's code quotes are of the STALE 10 Nov tree (the only full tree I could read without a clone). The brief says so and makes the seat re-read at develop's head and at auth's running base.

## 1. What I read
The D 92nd template and its report (whole); both cards and the Done-rule card (`decision_queue.sh show`, whole); history.md entries D 81st, D 82nd, D 84th, D 88th, D 91st, D 93rd (those entries) and the ordinal counts; `REC84` mailenv_d84.sh, orgadm_d84.sh, i0_mailenv.txt, i0_orgadm.txt (whole); `REC93` stream_d93.sh, kint_run_d93.sh, keyscan_d93.sh, clone_d93.sh, boxro_d93.sh, ro_doc.sql (head), the D 93rd and D 91st HANDOVERs (whole); D 93rd brief (grep hits); D 81st brief (grep hits); D 88th HANDOVER line 13 and `revision_entry_k46.txt`; `email.ts` (whole, 343 lines), `routes/auth.ts` (two ranges), `docker-compose.yml` (two ranges and a service-name map); model-routing.md row C6; project CLAUDE.md az and tenant lines. NOT read: send_d93.py, watch_d93.py, map_images_d88.py beyond its header, the Dockerfiles, any vendor page, the box.

## 2. Gate counts (by program, planted control read)
Brief size 44154 bytes (template was 43176). At-signs 0 (two hits on the ACS package name were rewritten), em dashes 0, clock times 0 (one hit, a "14:58", removed; control string read 1), uuid shapes 0, 64-hex strings 0, 40-hex strings 0. The brief's section 12 has no row that is not a read or marked carried. Ordinal: `seat d 94th` 0, control `seat d 93rd` 1, `seat d 92nd` 1; folder listing shows seatD-93rd and no seatD-94th.

## 3. Model and routing
claude-opus-5-5, routing row C6 (`model-routing.md` line 96: Deploy, Opus first, "2 Opus 5.5 deploy-seat rows, 0.96 each"). Same as D 92nd's read-only demo round. A Sonnet seat would be a C-row downgrade for a box read; I did not propose it.

## 4. Order: why M5 is third on the box, before M3 only
M5 cannot run first: its git leg needs the base shas the BOX leg (REVISION and container ids) names. So the box window carries M2, M5-box and M4 together (5 logins, ceiling 8), then M5's git leg runs BEFORE the vendor reads (M3), because M5 is the larger piece and is what lets Wednesday plan the deploy round that Kam's board word asks for; M3 is optional on a stamp. If context runs short, M3 is what is dropped and mailed as "not read".

## 5. Corrections to the commission (C1..)
- **C1.** The card says "3 organisation admins and 29 other users ... have no organisation". D 84th's census (i0_orgadm.txt, read) says 29 non-platform users have organisation NULL, and those 29 INCLUDE the 3 ORG_ADMINs (ISSUER_ADMIN 6, ORG_ADMIN 3, OWNER 9, USER 9, VERIFIER 2). The commission's "users with no organisation, by role (ORG_ADMIN and others)" is right; the card BLUF double-counts if read as 3 plus 29. Wednesday's card should say 29 in all, 3 of them admins. (History's D 84th line says "3 ORG_ADMINs and all 29 non-platform users": same meaning.)
- **C2.** Disclosure above: one GitHub read by the drafter.
- **C3.** D 84th's mail reader (and so D 81st's rule as the brief carries it) defines "mail transport configured" as ACS pair OR (SMTP enabled AND SMTP_HOST). The code's own `isEmailConfigured` (stale tree, email.ts lines 338 to 343) and `getTransporter` (lines 82 to 96) also need `SMTP_FROM` (falling back to EMAIL_FROM, then the ACS sender). The brief makes the seat add SMTP_FROM and EMAIL_FROM to the reader. At the 23 Nov read SMTP was off anyway, so the verdict (not configured) stands.
- **C4.** The commission says "Seat D 82nd (k40)" measured; the card says the mail absence was "measured by Seat D 81st". History: D 81st measured it (k39, R3, `mail_transport_configured=false`); D 82nd delivered the originate-without-mail round (k40). The brief uses D 81st for the measure and D 82nd for the delivery. The 14 unverified figure is D 82nd's LC-B; I did not find or read its source file.
- **C5.** The commission lists "Seat D 88th (27 Nov, 'auth HELD')": true, and D 88th's HANDOVER line 13 is the only per-service base table on record (27 Nov). It is NOT current evidence: nothing in D 89th to D 93rd deployed to Kintsugi by their history entries, but I did not read the box. The brief treats the table as a starting point the seat re-derives.
- **C6.** The commission says "use the method the latest D seats used to name a running base". There is no label-based method: D 88th and D 93rd both record image labels as unknown/empty. The method is the box's REVISION file entries (`built=` lines) mapped to container image ids by `map_images_d88.py` (unread beyond header) and the rollback-tag idfp. The brief says so and makes the seat read the tool first.
- **C7.** The `email.ts` comment says the ACS resource was "Provisioned 2026-04-29 in secuura-dev-rg". Project CLAUDE.md says the Founders Hub tenant has a single demo env and NO dev, and the old tenant (decommissioned 2026-06-25) probably held that group. So the April ACS resource is probably gone (inference only). The commission's "whether the tenant already holds an ACS resource" is therefore "not measured, needs Kam": no authorised read-only az identity for a D seat is on record (az commands count 0 in the D 92nd template and D 93rd brief; the project's `4_Credentials/.azure` exists and was not opened).
- **C8.** Auth's mail log trap (links with one-time tokens logged at INFO when no transport and NODE_ENV is not production; Kintsugi auth runs development per D 81st) means ANY log read is forbidden in this round. The commission did not say so; the brief does, first.
- **C9.** The template's route is DEMO. The Kintsugi route (host, key, pin, hostname, runner shape) comes from D 93rd's tools, not from the template; I re-keyed from those, read whole.
- **C10.** originate also carries SMTP and allow-list settings in compose (lines 635 to 647 of the stale tree). M1 therefore also asks which other services can send mail, not only auth.
- **C11.** The shared checkout lacks auth's carried running base `d4ffc8308249` (`fatal: Not a valid object name`), so the base's code cannot be read without the seat's own clone. The seat needs a GitHub read (Q2).

## 6. Open questions for Wednesday's stamp (Q1..)
- **Q1.** Is the order (box window, then M5 git leg, then optional M3) right, or do you want M3 dropped now to save context?
- **Q2.** Licence the one blobless GitHub clone (read only, the deploy key path of clone_d93.sh)? Without it M1 and M5 cannot run on current code.
- **Q3.** Box budget: 5 logins expected, ceiling 8, 20 minutes: acceptable? (D 93rd used 17 logins in three stages; this round has one stage.)
- **Q4.** Keep the six mailenv controls that run short `node -e` processes inside `secuura-timestamping` (precedent D 81st, D 84th)? They are the only controls that can fail for the reader.
- **Q5.** License the vendor price-page reads (GET only, public pages)? And which relays beyond ACS: the brief says ACS, ACS's SMTP endpoint, and two general relays chosen from vendor pages (SendGrid named by the code comment, Amazon SES). Do you want other names?
- **Q6.** License a public DNS lookup (TXT and MX) of `secuura.net` and `kintsugi.secuura.net`? It tells whether SPF and DKIM already exist; who controls the DNS stays unknown either way.
- **Q7.** Keep the unforced control session in proof pb (D 92nd's)?
- **Q8.** License one extra read in `secuura_platform` for the platform-admin count (default NO)?
- **Q9.** Confirm Seat D 94th and that no seat is on Kintsugi at launch.
- **Q10.** Does the M5 table need the shared-code column, or only per-service paths? (The brief reports shared-only hits apart; confirm that is what you want for the Done rule.)
- **Q11.** Should the seat compare tickets against Linear states? The brief forbids any Linear read; you may prefer to join the table to Linear yourself.

## 7. Exact send and launch commands the template's round used
The D 92nd DRAFTER-REPORT carries no command text. The record that does is the D 93rd launch pair: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_launch_d93.txt` (output of the launcher) and `2026-11-30_D93_answer_plan_send.txt`. The launcher's own usage line, read in `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/brief_and_launch.sh` (header, lines 1 to 30), is:

`bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/brief_and_launch.sh --to "Secuura/Blockchain-D" --subject "<topic>" --body-file /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD94_kintsugi_mail_and_org_census_readonly.md`

The D 93rd launch printed `sent: [Wednesday -> Secuura/Blockchain-D] BRIEF: <topic> (Seat D 93rd)`, so the subject Wednesday passes should be of the form `BRIEF: Kintsugi, read-only: mail set-up, organisation census and lag table, plan first (Seat D 94th)` with the prefix added by the tool (inferred from that output; I did not run it and did not read the tool beyond its header). The brief requires the seat to act only on mails whose subject carries `(Seat D 94th)`. Launch is gated on the stamp (Q9), on the pane list, and on the launcher's usage gate; send first, read the result, then launch (the script does that by construction).

## 8. Files by path
- `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD94_kintsugi_mail_and_org_census_readonly.md` (44154 bytes)
- `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD94_kintsugi_mail_and_org_census_readonly_DRAFTER-REPORT.md` (this file)

## 9. Cards shown whole
`secuura-kintsugi-mail-delivery-1123` is quoted in the brief section 1 item 2 and section 10 (options a, b, c, ruling b 2026-11-23, delivered by D 82nd k40 per its `delivered_artefact` line); the card's full text is reproducible with `decision_queue.sh show secuura-kintsugi-mail-delivery-1123`.
