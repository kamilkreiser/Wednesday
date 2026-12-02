# COMMISSION B2496 (Tuesday s365, 2026-12-02): draft the kit for seat R390, the MPS Calculator records pass for 2026-12-02 after R385

**You are a read-only drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2496_SEAT-R390_mps-records-late.md`, its REQUIRED `.measured` sidecar (`python3 -I /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/stamp_check.py --init <kit>`, filled, exit 0), your report `..._B2496_DRAFTER-REPORT.md` (first line `STARTABLE: YES` or `STARTABLE: NO <why>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s365/d2496/`. `<MPS>` = `/Volumes/Datasec_DEV/!CODING/Datasec/Datasec MPS Commercial Calculator`; `<T>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs`. Model: Opus. Time box about 60 minutes.

**The form**: R385's kit `<T>/2026-12-02_B2464_SEAT-R385_mps-records-v4-api-tickets-and-readings.md` and its STATUS `<MPS>/1_Project_Definition/Briefs/2026-12-02_B2464_STATUS.md`. Read both whole. Its report's HISTORY-ENTRY says owed, not done: "the names card; the records pass for the landing of MPS #234 (the build of MPSCALC-360); the build of the quote lifecycle work".

## FIRST: where the records stand
Newest C-number in `<MPS>/1_Project_Definition/CLARIFICATIONS.md` and the newest history entry, read from `origin/main` by GitHub GET; state "recorded through C-N and PR N". Drop anything already recorded, naming the line.

## What the pass records (each checked at source; unsourced = a Q with a default)
1. **PR #234 landing** (MPSCALC-360, lane A, main `52121bed` per M182's STATUS: read the full sha, parents, files by GET) and its gate (find it under `<T>/` by M181 / B2435A).
2. **Kam's MPS words today, VERBATIM** (run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh`; Tuesday read at 21:13): 13:51 card `datasec-mps-supplier-models-1202` with his note "please draft something I can send Paul. Make suggestions so its easy for him to approve" (find whether that draft was made and sent: search `<T>/` and the board drawer by the card id; if not found, an OWED row, never "done"); 13:55 `datasec-mps-paul-eight-proposals-1202` a; 13:57 `datasec-mps-care-packs-unpriced-1202` a; 14:07 "Pauls response to MPS - No, I don't have any of price books as yet, but Care Packs will be first and either Elite or KKTS. this means approved as suggested and I will provide as we get them"; 15:45 `datasec-mps-approval-policy-proposal-1202` a, `datasec-mps-scale-plus-pool-1202` a, `datasec-mps-eight-open-questions-1202` a. Read each card with `decision_queue.sh show <id>` for its option text (read verb only). Each becomes a C-entry; any ticket each ruling creates or closes (search Jira MPSCALC first with a control) is a frozen text in the kit.
3. **M182's state** (lane 4: READY `a2cb2fd3...`, gate B2452 GO WITH FINDINGS, landing HELD on the names card that Tuesday is drafting now as B2495): an owed row only. Dependabot alert 12 (npm/minimatch, web/package-lock.json, dev dependency per M182's STATUS): a backlog row if none exists.

## Partition
No MPS build seat is live at commissioning. R390 owns only the records files R385 wrote (name them) and its lane folder; no code path. If M182 lands while R390 runs, R390 does not record it (the next pass does).

## Binding lines
No `cd`; quote every path. Recursive searches under `<MPS>` carry `--exclude-dir=4_Credentials --exclude-dir=3_Access_Keys`. Never type a clock. GETs only on GitHub and Jira at drafting. No Chrome. Pane `Datasec/MPS-R390`. Q-slots each with a default.
