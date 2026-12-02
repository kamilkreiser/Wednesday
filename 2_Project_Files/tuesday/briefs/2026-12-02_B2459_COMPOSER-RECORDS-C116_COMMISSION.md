# COMMISSION B2459 (Tuesday s362, 2026-12-02): draft the kit for seat R384, the Security Composer records pass for today's demo deploy (C116)

**You are a read-only drafter.** Read `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` whole first; it binds you. Write ONLY: the kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2459_SEAT-R384_composer-records-c116-deploy.md`, its REQUIRED `.measured` sidecar (`stamp_check.py --init`, filled, exit 0), your report `..._B2459_DRAFTER-REPORT.md` (first line `STARTABLE: YES` or `STARTABLE: NO <why>`), scratch under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s362/d2459/`.

**The form:** the newest Security Composer records kit under `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/` (find it with `ls -t` and a case-insensitive match on `composer` and `records`; read it whole with its STATUS). The Composer project lives under `/Volumes/Datasec_DEV/!CODING/Datasec/` (find its folder; read its `CLAUDE.md` first: which files are its records, how it lands).

## FIRST: where the records stand
The newest C-number and the newest history entry of the Composer project, read from `origin/main`. State "recorded through C-N" in the kit from that read.

## What the pass writes (each item from its source; anything unsourced is a Q)
1. **C116's deploy**, from its kit `tuesday/briefs/2026-12-02_B2437_SEAT-C116_composer-demo-deploy-58ccf134.md`, its ANSWER-1 (`..._B2437_ANSWER-1_c116-resend-helpers-at-33-and-37.md`), its STATUS (find it from the kit) and its FOR RECORDS section: the demo on `58ccf134` / release `5db37614`; EXAMPLE A and B released 1.0.0; 16 of 16 exports (quote the STATUS lines).
2. **Gate B2454 (G1)**: `tuesday/briefs/2026-12-02_B2454_verify/VERDICT.md`: GO WITH FINDINGS @ 58ccf13; its Major (the seat extended its own comparator seven times; outcome re-verified clean) is a process finding, recorded as such.
3. **Kam's words that ruled it, verbatim** (live board): 10:02 card `datasec-composer-two-looks-ride-on-deploy-1130` = a "Let both ride along; deploy tonight"; 12:15 card `datasec-composer-word-footer-same-look-1202` = a "Same look: deploy tonight with the Word footer too"; 13:51 "fantastic. thank you. once the review finishes and its all good, please deploy". **And the disclosed timing miss**: the demo was swapped at 13:12, hours before the evening his "tonight" named; Tuesday disclosed it to him (bf-92bb30c72e0c). Record it plainly as Tuesday's miss.
4. **BACKLOG row 21 / PCOMP-8**: tick or update per the project's form, from the row's own text read at source.
5. Jira (PCOMP): the comment the form writes for a deploy, text frozen in the kit.

## After the seat's READY (for Tuesday)
`decision_queue.sh --delivered datasec-composer-demo-deploy-new-release-1130`. Say so in FOR TUESDAY.

## Hold that binds (at the top of Tuesday's pickup, Kam 2026-11-20, card `composer-pr85-land-held-deploys-1120`): no deploy of a changed content release without Kam's own card. This pass deploys nothing.

## Binding lines
No `cd`; quote every path. Never enter `Source_Documents/`, `3_Access_Keys/` or `4_Credentials/` except the in-process credential reads DRAFTER_RULES allows; every recursive search excludes them. Never type a clock. GETs only. Seat model per `fleet/specs/model-routing.md` (name the row). Pane `Datasec/Composer-R384`. Name every live Composer pane at drafting (expected none).
