# Drafter report: Seat S 170th brief (wallet exposure counts, read-only)

Brief: 2026-12-08_seatS170_wallet_signin_exposure_counts_readonly_DRAFT.md, 14,191 bytes (wc -c), cap 20,000. At-sign count: 0. Token sites: __TIME_SIGNIN__ at line 13 (Kam's answer time), __TIME_SELF__ at line 78 (last line). No dotted-number address in the brief; no hostname or key path value.

## Read
- Card output (saved to scratchpad card.txt): status ruled, choice c, ruled_ts 10:40:30; BLUF and option c detail quoted verbatim in the brief.
- The form brief (D 104th k50) whole.
- D 104th STATE.md, DECLARED.md, tools rodb_d104.sh, provscope_d104.sh (found in plan_tools/, moved there after its plan answer).
- D 100th HANDOVER.md and tools demo_run_d100.sh, demo_hostkey_d100.sh, demo_readD_d100.sh, demo_readP_d100.sh.
- Migrations 001 (columns), 030, 039 (lines on RLS), shared-checkout services/auth wallet.ts (status route), Blockchain CLAUDE.md lines 6-17.

## NOT read
D 102nd tools (rodb_d102, rorun_d102, boxrun_d102: only their names and D 104th's description of them), any box, any mail, history.md, auth code at develop's tip (the shared checkout may differ), cip8.ts, the REVISION record. The status route was read in the shared checkout, not at the tip; the coordinator's tip read is cited as hers.

## Demo
I found ONE demo VM. D 100th's kit calls it "demo-pk" and its runner checks the hostname of the demo VM that Blockchain/CLAUDE.md describes. No file I read says in words that demo equals demo-pk, so the brief makes it the seat's FIRST plan question. Read-only path found: D 100th's kit (hostkey pin, runner with licence file + pinned host key + allowed-script list + write-token grep + hostname check, readP guarded psql shape). Its licence is dead; the seat copies and re-keys the runner, and needs Wednesday's written licence before any demo connection. Kintsugi path: D 104th's rodb/provscope pair via D 102nd's runners, copied into the seat's own tools.

## Doubts
1. The demo runner's write-token regex refuses some words an SQL text might contain (CREATE, INSERT...); the Kintsugi runner also refuses INTO, SET plus space, COPY, COMMENT. Brief warns; untested.
2. RLS: migration 039 FORCES row level security on users. A count by a bound role may read 0. Brief makes total-users the control and bans working round it. Whether the container's psql role is a superuser is unread.
3. Columns mfa_enabled and auth_method are from migrations, not confirmed as what the auth code checks or writes; marked [H].
4. The status route has no address validation in the shared checkout, so "syntactically valid" is loose; the seat decides.
5. The brief is 191 bytes over the 14,000 aim. Kintsugi's public address file is not named (I did not find it); the seat is told to find it.
6. Provenance lists wallet.ts and migrations from the shared checkout, not the tip.
