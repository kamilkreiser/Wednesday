STARTABLE: YES (kit A, N226, after Tuesday's stamp) | NO (kit B: lane N2 part 1 DROPPED, premise no longer holds at main; no kit written)

# B2831 DRAFTER REPORT (commission B2830-B2832, drafter 2, Tue 2026-12-08, drafted 21:38 to 21:49 AEDT, clocks by `date`)

## BLUF
- Kit A `2026-12-08_B2831A_SEAT-N226_nexusai-rd387-seed-guard.md` (10230 bytes, sidecar 3344 bytes): RD-387's three Minors. F-1: the not-seeded warning gets a cell. F-2: a near-miss value is warned as ignored. F-3: `BEGIN IMMEDIATE`, with the count inside the transaction. Polish F-4 to F-6 are left out (Q-2). Recipe: N225's STATUS and tools (PR 305). `stamp_check.py` exits 0: 12 of 12 claims measured.
- Kit B is NOT written. Every part-1 site (scan file names, print-log user names, printer host names in `static/js/index.js`) already landed:
  - **PR 274** (RD-1014 comment 2026-11-30T17:23, merge 13f8d36d, merged 2026-11-30T01:29:58Z by GET): scan file name and destination, anomaly/risk/full-results user names, printer table data-arg, supply colour.
  - **PR 297** (merged 2026-12-04T12:54:21Z, d9800db3): the last two printer data-arg rows.
  - The sweep read PR 297 only. My census at main (below) finds 0 open part-1 sites.

## Kit A facts (instrument; sidecar holds the lines)
- NexusAI main `2370e3b4`: GET at 21:39:16 and again at 21:48:39, unchanged. Open PRs: 0.
- Blobs: seedDemoData `a5fbba703412`, server.js `390ef48b2ffb`, counts `615075585dbb` (7071/460). The T1 path is absent.
- RD-387: Jira GET at 21:38:41 (the sweep's `jq.py`, copied to `fleet/state/s487/d2831/`). Status To Do, 0 comments. Control RD-1083 read.
- Probe (plain node v24.22.2 against the tarball's backend, NOT jest):
  - Two connections on one file, seeded at once: 2890 rows, 3 of 3 runs. Serial: 1445 rows.
  - Six near-miss values: 0 rows and 0 lines.
  - So W2 and R1 are red at BASE as measured, and W1 is red because its function does not exist yet.
- Deploy: `deploy-demo.yml` triggers on a push to main. On main's run 47901541459 its jobs read skipped (the run is gated by `vars.CI_DEPLOY_ENABLED`). The kit is branch only either way.
- Seat **N226**: `ls briefs | grep -c SEAT-N226` gave 0 before I wrote the kit and 2 after (the kit and its sidecar). Control N225 gave 2.
- Ports: slots are lane 2 and vf 7 (`worktreeSlot()`, SLOT_COUNT 19). Controls b2784a 18/4 and b2753b 18/0 match the template. LISTEN count was 0 on both bands. The SEAT kits of 12-07 and 12-08 name neither band edge (0 files). No NexusAI pane in `tmux`.
- READY line `READY B2831A-N226: <sha40>` matches `status_watch.sh:56` `"READY B"[0-9]*`. Note: the template's `READY FOR QA B2784A:` form matches none of that line's patterns.
- Read list: about 126 KB. It is the kit 10230, CLAUDE.md 36904, the B2784A STATUS 26151, `.tools/b2784a/tools` 30516, runcq 526, seedDemoData 6681, the rd293 test 10206, the server.js block about 2.6 KB and rd774 lines 55-95.
- Model and gate: C2 Sonnet (`model-routing.md:92`), G1 (`:108`, because it deploys).

## Partition (program `fleet/state/s487/d2831/partition2831.py`, 21:48:39)
- Inputs: 11 sources, 0 hits on kit A's 8 owned tokens.
  - PR 244 and PR 242 file lists (`gh pr view`, which is a GraphQL read the commission named).
  - `owned_x357.txt`, and the B2817B, B2821A-D, B2829A, B2830A and B2830B kits.
- Planted control (`+ backend/seedDemoData.js`): 1 hit, so the check FIRED.
- B2832 kits were absent at my end, so B2832A was not checked. Tuesday should re-run the program once they exist.

## Census for the kit B drop (`census1014.py`, `census1014_all.py`)
- Frame: index.js at main outside the chat region (addAIMessage to the end of askAIAssistantStreaming, :3184-:3591).
- Names test (user, host, file, scan or printer named in an unescaped interpolation on an HTML line): 25 rows. I read all 25 by hand. Each is escaped through `userNameWithInfo` (escapeHtml plus escapeAttrValue, :6264), a code-set class or type, or a number.
- `escapeHtml` inside an attribute: 0.
- Broader pass: all 94 non-numeric raw interpolations, read. None is a part-1 value.
- Plant control: 2 R rows and 1 A row, so the census FIRED.

## Questions (defaults in the kit)
- Q-1: kit A runs on Sonnet C2 with a G1 gate, round 1 of 2. Alternative: Opus C3.
- Q-2: F-4, F-5 and F-6 stay out. F-5 contradicts F-1's warn line, and F-4 and F-6 sit on paths no lane owns.
- Q-3: on `SQLITE_BUSY`, retry 50 times at 100 ms, then return `database busy`. Never set a busy timeout on the shared connection.
- Q-4: use the ticket's wording.
- Q-5 (Tuesday): B2832A may also pick N226. Default: kit A keeps N226 (it was written first), and B2832 takes N227.
- Q-6 (Tuesday): RD-1014 has no part 1 left. Default: drop the lane. A records note can say so. What remains is server-text rows, the first-run lines (RD-1070 owns 8) and settings.js, and these are a decision about the ticket's own split. None needs Kam.

## UNMEASURED / never run
- jest, the lock, counts, CodeQL. P1, P2 and T1 are not written or compiled.
- Whether jest's red-first set matches the probe. A real two-boot run on a volume. The demo.

## Outside-the-fences disclosure
- Written:
  - the kit, its sidecar and this report;
  - scratch `fleet/state/s487/d2831/`: the tarball, Jira text, probes, censuses, the partition program, and `probe/db` sqlite files.
- Probes ran plain node with `NODE_PATH` set to `NexusAI/b2784a-nodot/lane/node_modules`. They only read it.
- Jira reads (RD-387, RD-1014 with all 7 comments, RD-1008, RD-1083) went through `jq.py`, which reads NexusAI `.env` in-process. Nothing was printed and nothing was written to Jira.
- `gh` ran under each project's `.gh-config`. Everything was GET, except `gh pr view`, which the commission named.
- No project, repo, card, mail or board was written. No `cd`.
