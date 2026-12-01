# B2418 COMMISSION (one in-session sweeper, READ-ONLY) -- Datasec: the morning ticket sweep of 2026-12-02

Commissioned by Tuesday s357 under Kam's standing order of 2026-10-24 (Tuesday terminal, verbatim: "check tickets that can be actioned and if there are any, always start the process of working through it.  You dont need to wait on me to request") and the morning sweep grant of 2026-08-12. `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md` binds whole.

## SCOPE
Boards (read each project's own `4_Credentials/.env` by variable NAME only for its tracker key, under Kam's read-only tracker grant; never print, copy or echo a key; note: a `JIRA_SITE` value may lack its `https://` scheme, prefix it):
- **Datasec/OXPd_2** (Jira project in its `.env`; also `<OXPd_2>/BACKLOG.md` owed items that are open) - FIRST priority (Kam 2026-11-27: OXPd first until Christmas).
- **Datasec/NexusAI** (Jira RD).
- **Datasec MPS Commercial Calculator** and **Datasec Security Composer** (their own trackers as their CLAUDE.md names them).
- **NOT HPSM / HPSM-POC** (Kam's hold of 2026-11-19, to about 2026-12-10). **NOT** myPKI, CypherKey, Lead_Bot.
- Composer: Kam's card `composer-pr85-land-held-deploys-1120` refuses deploys of a changed content release; flag any ticket that would need one.

## WHAT TO PRODUCE
`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-02_B2418_SWEEP.md`:
1. Per board: the unbounded count of open tickets with the predicate stated (status names), from a query whose total you print (never a capped list as a count; `2_Project_Files/fleet/board_count.sh` if it serves the board).
2. **Agent-actionable now** (no client-human word, no Kam ruling, no production, money, external comms, device run or tenant act needed): each ticket with key, title, the files or folders it touches (read the code, not only the title), and the reason it is actionable. Group them into DISJOINT LANES by folder per project, ranked by value toward Kam's priorities (OXPd working copy before Christmas first).
3. **Blocked**: each with what blocks it (a ruling, a device window, a tenant act) and whether a card already exists for it (search `0_Brain/dashboard/data/decisions.json` by key and subject).
4. Lanes already in flight tonight (do NOT re-propose): OXPd X176 (Server sign-out EndUserSession), X177 (owed 247 stall diagnosis, kitted not launched), OXPd PR 120 (card path cells); NexusAI: a ticket for the flaky Build cells rd798/rd523 is owed by Tuesday; alert 282's fix is owed.
Every count with its control; every 'none' with a positive control. First line `SWEEP B2418: <n> actionable in <m> lanes`.

## FENCES
READ-ONLY toward every project, repository, tracker, board and mail; GET only; never write a ticket, comment or label; never cd; never delete; every recursive search under a project folder carries `--exclude-dir=Source_Documents --exclude-dir=3_Access_Keys --exclude-dir=4_Credentials`; never read a key folder. Never type a clock (`date` in the command). Scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s357/d2418/`. Final message under 1500 characters, its first line the sweep's first line.
