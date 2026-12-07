# BRIEF: Seat S 170th, Secuura/Blockchain-S. READ-ONLY MEASUREMENT of wallet sign-in exposure on Kintsugi and demo: COUNTS ONLY, nothing changed. PLAN FIRST (read, then ONE plan QUESTION), then WAIT for my written answer.

## model: claude-opus-5-5
Routing row to be confirmed by the coordinator. If the model field on your pane differs, say so in your first mail and touch no box.

Nothing here is a GO to change anything. This round writes nothing on any box: no INSERT, UPDATE, DELETE, DDL, no file, no container verb, no restart. You read, you count, you report. Every statement below is marked [R] (read today, where named) or [H] (hypothesis for you to check, not a fact).

## WHY YOU
Kam ruled card secuura-wallet-signin-key-not-tied-to-address-1208 (section RULED BY KAM). The card's finding [R, card output]: wallet sign-in accepts a challenge signed by ANY key as long as the signed message names the claimed address; nothing ties the key to the address; the challenge route is public; a second factor, where switched on, is the one thing in the way. Nothing was run: it is a code read. The fix is a build lane, not yours. Yours is the measurement that tells Kam how urgent the deploy is and whether Stuart and Peter need telling.
`REC` = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-170th/` (yours, new; reads, mail, tools, HANDOVER.md).

## RULED BY KAM, NOT YET IN AN ARTEFACT
Kam answered the card on the live board on 8 Dec 2026 at __TIME_SIGNIN__ local, verbatim: "Decision secuura-wallet-signin-key-not-tied-to-address-1208: c — Close all three, and measure both boxes".
Option c's detail on the card, verbatim: "Option a, plus one read-only check on Kintsugi and on demo: how many accounts carry a wallet, how many of those have no second factor, and whether the wallet sign-in route answers from outside. Counts only, no address or name leaves the box, nothing is changed. You then know how urgent the deploy is and whether Stuart and Peter need telling."
Scope: the measurement only. The fix (option a) is a separate build lane and is not yours. This card licenses no deploy.

## WHAT YOU MEASURE, on EACH box, COUNTS ONLY
1. Accounts carrying a wallet: count of users where wallet_address is not null and not empty. [R: column added by migrations 001 line 528 and 030 line 18, VARCHAR(255)]
2. Of those, how many have no second factor switched on. [H] the column is users.mfa_enabled BOOLEAN DEFAULT FALSE [R: migration 001 line 27]; confirm it is the column the auth code actually checks at sign-in (read services/auth in your own clone at develop's tip 4525dd2183c57d02892ce1d4d1175eee15f997c1, or the shared checkout, and say which). Count NULL as off, and say so.
3. Of those in 1: counts by role and by status (users.role, users.status exist [R: migration 001 lines 24 and 25]), so Kam sees whether an administrator account is among them. No id, address, email or name.
4. Created by wallet sign-in versus linked later. [H] users.auth_method VARCHAR(20) DEFAULT 'email' [R: migration 030 line 19]; read the auth code to learn which values wallet registration writes, and whether an email account that links a wallet keeps 'email'. If the schema cannot tell, say UNMEASURABLE and why; do not guess from a count.
5. Does the wallet sign-in route answer from OUTSIDE the box: ONE GET of `/api/auth/wallet/status/<address>` through the box's public address, from the Mac, with a syntactically valid address you make up that belongs to nobody. [R: the route is a read: it runs one SELECT through auth_find_user_by_wallet and answers exists true or false, shared checkout routes/wallet.ts; the coordinator read the same at the tip, lines 421 to 440.] Report the HTTP status and the JSON body. The box's public address: Kintsugi's from the records you find (name the file, not the value); demo's is in `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md` [R]. Never call /challenge (it WRITES a row), /verify, /authenticate or /link. No sign-in attempt on any box, ever.
6. Which commit each box runs (its REVISION record, head line), and whether the two auth files (services/auth/src/utils/cip8.ts and services/auth/src/routes/wallet.ts) equal develop's tip. Kintsugi: the coordinator measured equal by blob id at a884cf7f3765 [R: card BLUF]; re-measure it yourself. Demo: NOT measured by anyone; yours. Method: blob ids (git hash-object of the file at your clone's pin versus the box's deployed commit's blob), no file copied off a box.

## HOW YOU READ A BOX READ-ONLY (find, do not invent)
**Kintsugi [R, found today].** Seat D 104th's read-only pair, in place at `.../5_Project_History/2026-12-08_seatD-104th/plan_tools/`: `rodb_d104.sh` (a runner that refuses any tool not under its own tools folder and any write token, then calls D 102nd's boxrun for Kintsugi only, pinned host key, hostname checked) and `provscope_d104.sh` (a SELECT-only tool: docker exec into the postgres container, PGOPTIONS default_transaction_read_only=on, counts only). Its parent runner is `.../2026-12-08_seatD-102nd/tools/rodb_d102.sh` with `rorun_d102.sh` and `boxrun_d102.sh`. D 104th's STATE says it ran provscope through these at 23:34Z (18 keys, 16 live). They are keyed to D 104th's and D 102nd's folders: make YOUR copies in `REC/tools` with counted edits and a diff, leave the originals untouched (D 102nd's k49 evidence rests on them), prove with a positive control and a refusal control. The runner's write-token list refuses the words INTO, SET followed by a space, COPY, COMMENT, CREATE followed by a space and others: your SQL must not contain them.
**Demo [R, found today].** D 100th's kit under `.../5_Project_History/2026-12-07_seatD-100th/tools/`: `demo_hostkey_d100.sh` (pins the host key by fingerprint compare, STOP on mismatch), `demo_run_d100.sh` (runs ONE allowed remote script over ssh: refuses without a licence file and a pinned host key, allows only named scripts, greps the script for write-shaped tokens, checks the hostname before running), `demo_readD_d100.sh` (daemon reads) and `demo_readP_d100.sh` (a guarded psql shape: read-only session, asserted by 1/0 before any statement). D 100th's HANDOVER: six logins, nothing written; its licence was Wednesday's written answer and is DEAD for you. Wednesday's licence for this seat comes with my answer to your plan: you copy the runner into `REC/tools` re-keyed (licence file path, scratchpad host-key path, allowed scripts), proven the same way. The runner's own regex refuses `docker exec -it`, `curl`, `CREATE`, `INSERT` and others; plain `docker exec` with a psql read is the shape readP used. No demo connection before the licence file exists.
**DEMO versus DEMO-PK [R]:** I found ONE demo box, not two. The kit D 100th calls "demo-pk" checks one fixed VM hostname (the demo VM), and Blockchain/CLAUDE.md describes that VM as the demo (single VM running the compose stack, still on the Founders Hub tenant). So the word "demo" on Kam's card most plausibly means that one VM, and "demo-pk" is the seats' name for it (Platform K). Not certain: no file I read says so in words. **Your FIRST plan question:** confirm, from your own reads, that demo and demo-pk are the same VM; if you find a second box, stop and ask which one Kam means.
**Do not invent a path.** Any box or key path you need, you find in the records and name by file. If the tools refuse a read, that is a STOP for that box.

## THE SQL: TEXT FIRST, THEN RUN
Each count is ONE read-only SELECT returning numbers only; session read-only, asserted before the first count (the D 100th readP shape [R]). The SQL text of every statement goes into the plan mail BEFORE it is run, with: the guard, and a positive control on the same table for every count (total rows of users; a zero is read beside it). Shapes [H], yours to finalise: total = count(*) from users; wallet = count(*) filtered on wallet_address not null and not empty; no second factor = the same filter and mfa_enabled not true; by role and status = group by role, status with the same filter; by auth_method likewise.
**Row-level security [R]:** migration 039 enables and FORCES row level security on tables, with a lookup policy on users. A count run as a role that RLS binds can come back 0 or too small and look like good news. The total-users control is your guard: if the wallet count is 0 and the total is 0 or implausible, report it as NOT MEASURED (RLS), do not switch role, set a session variable or use any other route to get round it.
No query may return an id, address, email, name, key or hash. A group smaller than the whole is still only a count.

## ORDER
1. Read this brief whole, the card output (you may re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-wallet-signin-key-not-tied-to-address-1208`; it must read status ruled, choice c, else STOP and mail).
2. Identity check on your seat name in `5_Project_History/history.md` (a heading control, then zero hits for `seat s 170th` before you write your entry); a non-zero is a STOP and a mail.
3. Read the schema and auth code at the pin in your own clone or the shared checkout (name which): confirm columns 2 and 4, how sign-in checks the second factor.
4. Build your tool copies; prove them; no box connection yet.
5. ONE plan QUESTION: `[Secuura/Blockchain-S -> Wednesday] QUESTION: plan, wallet exposure counts (Seat S 170th)`, body line 1 exactly `Seat S 170th`, to Wednesday only. It carries: the SQL texts and controls, the tools and their proofs, the demo versus demo-pk answer, what you will NOT measure, the pane statusline figure read from the pane (never a token count), and launcher warnings VERBATIM. Then WAIT for my written answer. The answer carries the demo licence if granted.
6. Run, only what the answer allows. Outputs to files in `REC/reads`.
7. ONE results mail: `[Secuura/Blockchain-S -> Wednesday] STATUS: wallet exposure counts (Seat S 170th)`: the counts per box, the control beside each zero, the REVISION commit and auth-file equality per box, the status-route result per box, and what was NOT measured and why.
8. HANDOVER.md in `REC`, then WAIT. Mail Wednesday only; post nothing on Linear; tell no person; open no memory note.

## CONTEXT LINES (the pane statusline, never a token counter)
At 78 percent: stop, write HANDOVER, one STATUS mail, WAIT for a successor. Long outputs go to files in `REC`.

## STOPS
Any write of any kind on any box (INSERT, UPDATE, DELETE, DDL, a file, a container verb, a restart, a tool-copy onto a box). Any query returning an id, address, email, name, key or hash. Any call to /challenge, /verify, /authenticate or /link. Any sign-in attempt, on any box. Production. An authorization error: report it, never work round it. Anything on a box the tools refuse. A card that does not read ruled, choice c. A second demo box you cannot tell from the first. A demo connection with no licence file.

## NOT YOURS
Any fix, PR, merge or deploy. Any other box or service. No az. Never open a file in 4_Credentials or 3_Access_Keys, and never print a key, token, hostname, address or password. Read, decode or print no secret.

## AUTHORITY
Kam's card above and nothing wider: counts and one public status GET per box, read-only. The demo read also needs my written licence. NOT covered: any change, any person told, anything on a ticket.

I did not read: the auth code at develop's tip (I read the shared checkout's wallet.ts, which may differ from the tip), any box, any mail of D 100th or D 104th, the history.md entries.

PROVENANCE:
- card ruled c, BLUF, option c detail | /private/tmp/claude-501/s/362622702822/scratchpad/card.txt | read 2026-12-08
- form, section order, rules | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-08_seatD104_kintsugi_k50_at_4525dd21.md | read 2026-12-08
- Kintsugi read-only runner and its 2 counted edits | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/plan_tools/rodb_d104.sh | read 2026-12-08
- SELECT-only counts shape on Kintsugi | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/plan_tools/provscope_d104.sh | read 2026-12-08
- tools moved to plan_tools, runs through D 102nd runners | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/DECLARED.md | read 2026-12-08
- provscope ran 23:34Z, 18 keys | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-08_seatD-104th/STATE.md | read 2026-12-08
- demo-pk read kit, licence dead, six logins | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/HANDOVER.md | read 2026-12-08
- demo runner guards, hostname check | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/tools/demo_run_d100.sh | read 2026-12-08
- demo host key pin | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/tools/demo_hostkey_d100.sh | read 2026-12-08
- demo daemon read shape | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/tools/demo_readD_d100.sh | read 2026-12-08
- guarded psql shape | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-07_seatD-100th/tools/demo_readP_d100.sh | read 2026-12-08
- users columns role status mfa_enabled | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/001_initial-schema.sql | read 2026-12-08
- wallet_address and auth_method columns | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/030_auth_user_columns.sql | read 2026-12-08
- row level security forced, users lookup policy | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/migrations/039_rls_fail_closed.sql | read 2026-12-08
- status route is a read | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/auth/src/routes/wallet.ts | read 2026-12-08
- the demo VM, its public address file | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md | read 2026-12-08

SELF-CHECK: re-read end-to-end for contradictions | __TIME_SELF__
