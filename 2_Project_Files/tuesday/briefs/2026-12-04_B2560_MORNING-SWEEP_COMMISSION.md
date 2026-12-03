# B2560 COMMISSION (one in-session sweeper, READ-ONLY) -- Datasec: the morning ticket sweep of 2026-12-04

Commissioned by Tuesday s373 under Kam's standing order of 2026-10-24 (Tuesday terminal, verbatim: "check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request") and the morning sweep grant of 2026-08-12; Kam ruled the day's plan card `datasec-morning-plan-1204` = a ("Go with this plan": OXPd printer chain first, other projects after the usage reset) on the live board 08:11:10. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole. **The form:** yesterday's commission `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2508_MORNING-SWEEP_COMMISSION.md` and its output `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2508_SWEEP.md` (first line `SWEEP B2508: 114 actionable in 23 lanes`; read both whole). Re-measure everything: a sweep is dated the hour it ran. Report what changed since B2508 (tickets closed, new, moved), and which of B2508's lanes have since landed (OXPd PRs 159 to 162 and NexusAI PR 292 merged on 2026-12-03, MPS PR 238 merged: read each at GitHub by GET to confirm; do not take this sentence as the fact).

## SCOPE
Boards (read each project's own `4_Credentials/.env` by variable NAME only for its tracker key, under Kam's read-only tracker grant; never print, copy or echo a key; a `JIRA_SITE` value may lack its `https://` scheme, prefix it):
- **Datasec/OXPd_2** (its Jira project per its `.env`; also `<OXPd_2>/BACKLOG.md` owed items that are open) - FIRST priority (Kam: MVP and early changes by mid January 2027, a working copy before Christmas).
- **Datasec/NexusAI** (Jira RD).
- **Datasec MPS Commercial Calculator** and **Datasec Security Composer** (their own trackers as their CLAUDE.md names them).
- **NOT HPSM / HPSM-POC** (Kam's hold to 2026-12-10). **NOT** myPKI, CypherKey, Lead_Bot.
- Composer: card `composer-pr85-land-held-deploys-1120` and Kam's 2026-11-30 ruling (`datasec-composer-stop-waiting-review-round-1130` = a) allow cutting the content release and rebuilding the examples ON MAIN, but a DEPLOY of a changed content release stays refused: flag any ticket that would need one.

## LANES ALREADY IN FLIGHT OR OWED (do NOT re-propose; name any ticket they close)
- OXPd printer chain on the M577 (device seats, one at a time): X227 DONE today 08:25 (the printer reaches the Azure mock server by name over TLS; mock root kept in its CA store); X228 (test button, K1) this afternoon; X233 S-RUN (server's credentialed onboarding, K2) after it. Never propose a device or azbridge lane beside these.
- OXPd dev-CA fingerprint: Kam ruled `datasec-oxpd-dev-ca-fingerprint-1202` = c ("Not now") at 08:11:44: the release lane builds everything except the release-mode publish; do not propose the fingerprint.
- OWED round-2 minors (one bundle): X224 gate M1 (IppRequestBuilder.cs:197-198 doc over-claims) and M2 (DEL clause no row/mutant); X223 gate F1 (DeviceCodePrompt.cs:7-8) and F2-F4; X230 gate F1-F3, F7; X222 gate m-1..m-3; Oxpd1CredentialedOnboarding.cs:38 doc; X231 gate F-1. Say which are still open at main by reading the lines.
- OWED records: OXPd R396 v3.3 (`tuesday/briefs/2026-12-03_B2544R4_SEAT-R396_oxpd2-records-v3-3.md`) needs an ADDENDUM for PRs 159-162 before its stamp; NexusAI records (RD-1079/1076/1073, B2550 F-3/F-4); MPS records (MPSCALC-440/-121; B2546M F-2..F-5).
- NexusAI pinning cells (B2550 F-1 both comparisons of _confirmKeptLinksRemoved, F-2 copy-loop note).

## WHAT TO PRODUCE
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-04_B2560_SWEEP.md`:
1. Per board: the unbounded count of open tickets with the predicate stated (status names), from a query whose total you print (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/board_count.sh` if it serves the board).
2. **Agent-actionable now** (no client-human word, no Kam ruling, no production, money, external comms, device run or tenant act needed): each ticket with key, title, the files or folders it touches (read the code, not only the title), the reason it is actionable, and whether it is already fixed on main (spot-check at source). Group into DISJOINT LANES by folder per project, ranked by value toward Kam's priorities (OXPd first). Mark the TOP SIX lanes that can start today and say for each whether it needs a heavy build lock (OXPd wave lock, NexusAI jest lock).
3. **Blocked**: each with what blocks it and whether a card exists (search `/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/decisions.json` by key and subject).
4. **Open Dependabot / code-scanning alerts** per Datasec repo by GET (counts with severity, each named by KIND and number).
Every count with its control; every 'none' with a positive control. First line `SWEEP B2560: <n> actionable in <m> lanes`.

## FENCES
READ-ONLY toward every project, repository, tracker, board and mail; GET only; never write a ticket, comment or label; never cd; never delete; every recursive search under a project folder carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`; never read a key folder. Never touch the M577 or any azbridge. Never type a clock (`date` in the command). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s373/d2560/`. Final message under 1500 characters, its first line the sweep's first line.
