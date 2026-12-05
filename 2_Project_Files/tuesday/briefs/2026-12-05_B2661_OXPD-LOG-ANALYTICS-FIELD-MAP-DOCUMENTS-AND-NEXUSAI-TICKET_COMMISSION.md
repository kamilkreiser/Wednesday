# COMMISSION B2661 (Tuesday s426, 2026-12-05, written at 21:51:22 by `date`): land the WP0.8 Log Analytics field map in OXPd's design documents (kit A, seat X281) and file the NexusAI ticket Kam ruled (kit B, a NexusAI records seat)

**Why.** Kam, live board 2026-12-05 20:39, Datasec/OXPd, verbatim: "Please look at the information that HPAM feeds into Log analytics. It is desirable to have the OXPd app to also feed as much information 1)about the printer 2) about print jobs 3)about scan jobs into log analytics as we can. Reference NexusAI to see the reporting that we put together for reference". At 21:01:09, verbatim: "I got your email.  1st, we send things to log analytics.  Not every client will use nexus AI but the ones that do will get the reports as you specified.  Others will use their own systems to report on the data we send to log analytics". He ruled seven cards between 21:01 and 21:02:45: scope a, extra a, user a, names **b**, platform a, timing a, time a. FIELD_MAP.md's table lists the option labels; confirm each card yourself with `decision_queue.sh show <id>`, one call per id, output to your scratch folder only, never a bare `list`. The no-hardware field map (WP0.8) is DONE and read whole by Tuesday s426: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-05_B2658_field_map/` (FIELD_MAP.md, NOTES.md, SOURCES.md). **Read all three whole first.**

**Checked at source by Tuesday s426 (between the 21:49 note line and this commission), gap 3:** OXPd 2's wire values carry prefixes. `JobCategory` serialises as `jcDigitalSend`, and `JobDoneStatus` as `jdsSucceeded`, `jdsFailed` and the rest (`src/Datasec.Suite.Adapters.Oxpd2/Generated/JobStatistics/Enums.cs` at main 2e356dc0, fetched by `gh api` raw: `JsonStringEnumMemberName` attributes at lines 199-214 and 316-334). NexusAI's local working tree (the file was last changed 2026-09-05) tests `category === 'DigitalSend'` (`backend/azureLogAnalytics.js:1361`) and lower-case `succeeded`/`success`/`completed` (`backend/server.js:18075`, `:18201`, `:18253`; the drafter cited `:18346-18368`, so re-print the lines yourself).

**Tuesday's design calls inside the scope ruling (mine, not Kam's; write them as Tuesday's):**
- **Gap 1 (supply keys): (a).** OXPd writes the Workpath keys and values and keeps its own OXPd 2 keys beside them. The Workpath names come only from NexusAI's parser (O1), so the re-key freezes only after S11's export.
- **Gap 2 (`totalPages`): neither for OXPd.** Keep the OXPd 2 impression names. The NexusAI `parseNestedRow` fallback is an optional line in kit B's ticket, not a separate ticket.
- **Gap 3 (enum prefixes): OXPd maps each enum through a fixed table to the Workpath value** (`jcDigitalSend` to `DigitalSend`, `jdsSucceeded` to `succeeded`; the case follows what NexusAI tests, marked UNMEASURED against a real Workpath row, O2). An unknown value is sent unchanged and counted in the diagnostic log; it is never dropped.
- **Gaps 4 and 5:** as FIELD_MAP says (the wrap; gap 5 waits for S11).
- **NOTES Q1 to Q4: the drafter's defaults, all four.** `fromAddress` follows the user switch; `fullyQualifiedUserName` joins the allow-list under the hash switch; `driverInfo.userName`/`userDomain` follow the switch and destination account names are ON (hashed too when the switch is on); the supply/status/counters row is sent hourly plus after jobs.
- **Section 6 (the logger separation) is a C14 rule.** WP5.5 is resized to **M** (the drafter's estimate; say "estimate").

**You are a read-only DRAFTER** (Opus). Rules: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` (read whole). Write ONLY under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s426/d2661/**` and the kit and report files named below in `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/`. No write in any project. Git read verbs only. No Jira, no board, no mail.

## Kit A: `2026-12-05_B2661A_SEAT-X281_oxpd2-documents-loganalytics-field-map.md` (+ `.measured`, + `2026-12-05_B2661A_DRAFTER-REPORT.md`)
**The format template is kit X278** (`2026-12-05_B2654A_SEAT-X278_oxpd2-documents-299-f43-d19.md`, landed READY B2654A; its commission is `2026-12-05_B2654_OXPD-DOCUMENTS-F43-D19_COMMISSION.md`). Read both whole and copy the form: the base pin, the before and after hashes, the register, the Word and PDF re-render with `.pre-` copies, and siblings listed but never edited (list them, then STOP).

What the seat lands in OXPd's `1_Project_Definition/`:
- **02_architecture.md:**
  - C14 "Reporting forwarder" (`02:377`): the record shapes (the 17 job columns and 3 supply columns as FIELD_MAP maps them, the four mandatory transforms, the `deviceInfo` keys including `platform`, the status keys and `counters`), the gap 1 and gap 3 calls above, the user wrap with its allow-list and per-tenant HMAC switch, names ON, and the section 6 logger rule with its two-sided test.
  - C14 also names the OXPd 1.x job feed (NOTES item 11).
  - F63 (`02:128`) and §7.4: only where FIELD_MAP or NOTES name them.
  - The deviation register from FIELD_MAP.
  - The 13 open items as UNMEASURED, each with what settles it.
  - Every line that cites a ruling names the card id and its option.
- **03_plan-of-attack-and-build.md:** WP0.8 (`03:297`) is marked filed, with the map's path. WP5.5 (`03:363`) is resized S to M (estimate) and names what the map added.
- **Kam's 20:39 and 21:01 words and the seven rulings go to records, not into this kit.** The next records pass (R421) writes them into CLARIFICATIONS; say so in the kit's FOR RECORDS.
- The seat edits documents only: no code, no Jira, no Azure.
- Print the exact line numbers at the base you pin, with OXPd main read by `gh api` at drafting.
- Check every predicted diff shape on a scratch copy, or say it was not checked.
- Run `stamp_check` yourself and say whether it passes.

## Kit B: the NexusAI ticket (ruling `datasec-oxpd-loganalytics-time-1205` = a, "Yes, NexusAI ticket, no offer change")
- Find the latest NexusAI records-seat kit that created a ticket on NexusAI's board. One is `2026-12-05_B2604B_SEAT-R405_nexusai-rd1014-pr297-records-and-feedback-admin-ticket.md`; look for a newer one with `ls -t`.
- Write `2026-12-05_B2661B_SEAT-R422_nexusai-loganalytics-time-ticket.md` (+ `.measured`, + the report) in that kit's form.
- **The ticket:**
  - Body: FIELD_MAP section 8, verbatim, as its scope.
  - One line on gap 3: NexusAI already accepts lower-case `succeeded`; the `DigitalSend` equality stays as it is because OXPd maps to it.
  - One optional line on gap 2: the `parseNestedRow` `*Impressions` fallback.
  - BLUF format.
  - Duplicate check: search NexusAI's board by `TimeGenerated` and `jobDoneTimestamp` first and state the search in the ticket. If a ticket already exists, the kit adds a comment there instead of making a new one.
- **Read NexusAI's own `CLAUDE.md` for who may create tickets and how, and quote the line.**

## Return
Under 200 words:
- the two reports' first and last lines (`DONE B2661: <paths>` or `STOPPED B2661: <why>`);
- whether each kit is STARTABLE;
- its STOP-class questions;
- every NEEDS KAM item (none expected).
