# COMMISSION B2665 (Tuesday s429, 2026-12-05, written after a `date` that printed 23:45:33 and the B2664 gate launch): draft ONE records kit, B2665A, seat R421 — the OXPd records pass after PR 196 (X280), PR 197 (X279), the Log Analytics rulings and documents pass (X281), the NexusAI ticket RD-1082 (R422) and the VM deploy (X237)

**You are a read-only DRAFTER (Opus).** Same limits as commission B2656 (read it whole: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2656_RECORDS-OXPD-R420_COMMISSION.md`), with these paths: write ONLY the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2665A_SEAT-R421_oxpd2-records-loganalytics-prs-196-197-vm.md`, its sidecar `<kit path>.measured` beside it, and the report `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2665A_DRAFTER-REPORT.md`; scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s429/d2665a/`. STOP if a target exists. Never cd; `<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (single-quote it). Rules: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole). `/usr/bin/grep -i` with a positive control for every count. Do NOT read or touch `<OXPd_2>/.tools/b2570b-x237/` beyond reading files (a gate reviewer is reading it now) and do not run any az command.

**THE FORM:** kit B2656A (seat R420) is your model, section for section, records half AND Jira half, and its tool is your base: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2656A_SEAT-R420_oxpd2-records-documents-299-and-jira-02.md` (read whole), its drafter report `..._B2656A_DRAFTER-REPORT.md`, and R420's STATUS in `<OXPd_2>/1_Project_Definition/Briefs/` (find it by `ls | /usr/bin/grep -i R420`; read whole). Prototype in scratch against COPIES; Jira dry-run only (GETs allowed).

**Sources for the items (every fact below is from Tuesday's handover, REPORTED, UNVERIFIED by s429: re-read each at its source and state what you found):**
- X281 STATUS `<OXPd_2>/1_Project_Definition/Briefs/2026-12-05_B2661A_X281_STATUS.md` (READY 0b1c9010..., section FOR RECORDS; read whole) and its kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2661A_SEAT-X281_oxpd2-documents-loganalytics-field-map.md`; the commission `..._B2661_OXPD-LOG-ANALYTICS-FIELD-MAP-DOCUMENTS-AND-NEXUSAI-TICKET_COMMISSION.md` (Tuesday's gap-1/2/3 calls).
- Kam's words: run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh` (read-only) — his 20:39 and 21:01 messages and the seven cards `datasec-oxpd-loganalytics-{platform,time,timing,names,user,extra,scope}-1205` (21:01:xx-21:02:45); `decision_queue.sh show <id>` for each card's option detail.
- R422 STATUS `/Volumes/Datasec_DEV/!CODING/Datasec/NexusAI/1_Project_Definition/Briefs/2026-12-05_B2661B_STATUS.md` (RD-1082 created; card loganalytics-time-1205's delivery).
- X280 STATUS `<OXPd_2>/1_Project_Definition/Briefs/2026-12-05_B2659D_X280_STATUS.md` (FOR RECORDS: 274 E08 reads), gate `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2662_verify/VERDICT.md` (M1: seven rows, re-plant five, candidates `.../B2662_verify/evidence/replant.out`; I1 as a LIMIT), PR 196 landed main 3d313ea2.
- X279 STATUS `<OXPd_2>/1_Project_Definition/Briefs/2026-12-05_B2659C_X279_STATUS.md` (FOR RECORDS: eight stale README sentences), gate `..._B2663_verify/VERDICT.md`, PR 197 landed main 1dd593c6.
- X237 STATUS `<OXPd_2>/1_Project_Definition/Briefs/2026-12-05_B2659B_X237_STATUS.md` (the VM serves main 1dd593c6 with the Microsoft sign-in; `entra/client-secret` store record has no delete verb: owed) and, if it exists by the time you draft, `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2664_verify/VERDICT.md` (else leave a stamp slot `X237 GATE` for Tuesday).
- Older owed items named in the handover: R420's "selftest-into-jira" owed tool fix and X238's UNMEASURED az-files note (find them in R420's STATUS and X238's STATUS; say if you cannot).

**The pass covers exactly these items (CLOSED list; anything else is a candidate in the report):**
1. Kam's 20:39 and 21:01 words VERBATIM and the seven Log Analytics rulings into CLARIFICATIONS.md, each with card id, option and time; any coordinator's call (Tuesday's) marked as Tuesday's, never as Kam's.
2. The X281 documents pass: one C-entry + one history entry (map file, 02 and 03 changes, change-log entries, 02 rendered and its page count, 03 not rendered: link to owed 226 or the item that owns it).
3. Jira OXPD2-55: attach the NEW 02 Word and PDF (sha256 pinned at Step 0, equal to X281's STATUS if recorded) + one comment, per R420's Jira half. JIRA slot for Tuesday.
4. RD-1082 recorded as the delivery of card `datasec-oxpd-loganalytics-time-1205` (records only; no NexusAI write).
5. PR 196 / X280: 339 closure (C-entry, tick) as the project's text decides; M1 as ONE owed item (the five rows to re-plant, candidates path); I1 as a LIMIT line in 339's note; 274's E08 reads.
6. PR 197 / X279: its landing recorded; the eight stale README sentences as ONE owed item (unless BACKLOG holds it: state the search and control).
7. X237: one history entry for the deploy; the `entra/client-secret` no-delete as ONE owed item; the G1 verdict cited (or the slot).
8. R420's selftest-into-jira tool fix and X238's az-files note: each ONE owed item, or "already held" with the search.

**NOT in this pass:** any code; anything of MPS or HPSM; any NexusAI board write; the README sentences themselves; any Azure action.

If the closed list is too large for one seat to finish inside about 60 minutes, say so as the report's FIRST Q with a proposed split (records-only vs Jira), default: one seat.

**Report:** as B2656's. First line `STARTABLE: YES|NO — <one line>`. Reply under 100 words: kit path, STARTABLE, selftest result, stamp_check result, Q count.
