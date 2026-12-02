# B2508 COMMISSION (one in-session sweeper, READ-ONLY) -- Datasec: the morning ticket sweep of 2026-12-03

Commissioned by Tuesday s366 under Kam's standing order of 2026-10-24 (Tuesday terminal, verbatim: "check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request") and the morning sweep grant of 2026-08-12. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole. **The form:** yesterday's commission `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2418_MORNING-SWEEP_COMMISSION.md` and its output `..._B2418_SWEEP.md` (read both whole; re-measure everything, the sweep is dated the hour it ran; report what changed since it).

## SCOPE
Boards (read each project's own `4_Credentials/.env` by variable NAME only for its tracker key, under Kam's read-only tracker grant; never print, copy or echo a key; a `JIRA_SITE` value may lack its `https://` scheme, prefix it):
- **Datasec/OXPd_2** (Jira project in its `.env`; also `<OXPd_2>/BACKLOG.md` owed items that are open) - FIRST priority (Kam 2026-11-27: OXPd first, a working copy before Christmas).
- **Datasec/NexusAI** (Jira RD).
- **Datasec MPS Commercial Calculator** and **Datasec Security Composer** (their own trackers as their CLAUDE.md names them).
- **NOT HPSM / HPSM-POC** (Kam's hold to 2026-12-10). **NOT** myPKI, CypherKey, Lead_Bot.
- Composer: Kam's card `composer-pr85-land-held-deploys-1120` refuses deploys of a changed content release; flag any ticket that would need one.

## LANES ALREADY IN FLIGHT (do NOT re-propose; name any ticket they close)
- OXPd PR 141 (X202, the five PageScan.Origin copies; head 3c052718 waiting on GitHub's Actions outage for CodeQL).
- OXPd app round 2, four kits drafted and waiting on PR 141: X204 OneDrive (M-1 fence + README only), X205 SharePoint, X206 Teams, X207 Mailflow (`tuesday/briefs/2026-12-03_B2505*_SEAT-*.md`). Tuesday's rule: a panel control is written only where a route exists.
- OXPd L11 round 2 waits on Kam's Graph scopes card; the M577 button test kit (owed item 284) waits on the printer (OFF until Kam confirms).
- MPS PR 235 (Dependabot alert 12, minimatch pin 11.0.8; open, waiting on CI). The held MPS lane-4 branch (M182/M183) waits on Kam's names card.
- Owed records passes: OXPd (after 141 and round 2), MPS (C-199 correction, B2496-OWED-1..5, MPSCALC-421 alert 11 withdrawn), NexusAI RD-1076 nit.

## WHAT TO PRODUCE
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2508_SWEEP.md`:
1. Per board: the unbounded count of open tickets with the predicate stated (status names), from a query whose total you print (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/board_count.sh` if it serves the board).
2. **Agent-actionable now** (no client-human word, no Kam ruling, no production, money, external comms, device run or tenant act needed, and NOT needing a main that holds PR 141 unless you say so): each ticket with key, title, the files or folders it touches (read the code, not only the title), the reason it is actionable, and whether it is already fixed on main (spot-check at source). Group into DISJOINT LANES by folder per project, ranked by value toward Kam's priorities (OXPd first). Note which lanes overlap the in-flight ones above.
3. **Blocked**: each with what blocks it and whether a card exists (search `/Volumes/Datasec_DEV/TUESDAY/0_Brain/dashboard/data/decisions.json` by key and subject).
4. **Open Dependabot / code-scanning alerts** per Datasec repo by GET (counts with severity), so Tuesday can lane the security ones.
Every count with its control; every 'none' with a positive control. First line `SWEEP B2508: <n> actionable in <m> lanes`.

## FENCES
READ-ONLY toward every project, repository, tracker, board and mail; GET only; never write a ticket, comment or label; never cd; never delete; every recursive search under a project folder carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`; never read a key folder. Never type a clock (`date` in the command). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s366/d2508/`. Final message under 1500 characters, its first line the sweep's first line.
