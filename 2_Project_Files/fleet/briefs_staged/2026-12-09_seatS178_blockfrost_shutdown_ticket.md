# BRIEF: Seat S 178th, Secuura/Blockchain-S. BOARD SEAT: DRAFT ONE ticket, send it to me, and FILE IT ONLY after my approval of its exact hashes.

## model: claude-sonnet-5-5
Routing row C7 (Sonnet posts only a body the coordinator approved byte for byte). If your pane's model differs, say so in your first mail and write nothing.

No box, code, PR, merge or deploy. Your only write: ONE new ticket, as Backlog, no assignee, no label, after my approval.

REC = `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/<machine date>_seatS-178th/` (new).
Form and tools to reuse: Seat S 177th's record (its HANDOVER, drafts and the filing and strict read-back tools; if S 177th has none yet, S 176th's `2026-12-09_seatS-176th/`). Re-key names and paths by counted edit.

## RULED BY KAM, NOT YET IN AN ARTEFACT
- secuura-blockfrost-shutdown-migration-1209: "a — Measure the boxes, then file the ticket" -> must land in the filed ticket
  Card text: Option a "[a] Measure the boxes, then file the ticket"; detail verbatim: "One read-only seat reads the network each box uses; a ticket for the move is filed with the dates and what it found". Kam ruled it on the live board 2026-12-09 10:23:17. Wednesday ruled it in the store at 10:27 after the drafter's show printed choice=None; re-run `bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh show secuura-blockfrost-shutdown-migration-1209`; if it does not read choice 'a', STOP and mail me.

## THE TICKET (what it must say)
Title direction: Blockfrost is closing: move Platform K's Cardano access off it before the closing dates, Kintsugi first (Preview, 15 Dec 2026).
Facts, each marked [R] (a source I read today) or [H] (hypothesis); the ticket keeps the marks.
1. Dates [R, Blockfrost's announcement as relayed on the card; you do NOT re-fetch the web]: Preview closes 15 Dec 2026, Preprod and IPFS 30 Dec 2026, Mainnet 31 Jan 2027. Successor named: Demeter by TxPipe, which has no IPFS and no webhooks. Candidate only: opening a Demeter account, any plan or spend, and the choice of provider are KAM's decisions; the ticket names them as his and decides nothing.
2. Measured networks, per box (values by name and hash only):
   - Kintsugi (host secuura02-kintsugi-vm): network PREVIEW, on anchoring and nft-certificate, wallet-connector carries CARDANO_NETWORK only, preview. Seat D 132nd, 2026-12-09, `r_ks535_ro.txt` lines 4, 7, 9.
   - Demo (host secuura02-demo-vm): anchoring network PREVIEW, Seat D 130th, read 2026-12-08T21:16Z (before and after a swap), `S_anchoring.out` lines 2 and 30; readiness line "network: preview" counted 1 in `HW_anchoring.out` line 26.
   - "demo" and "demo-pk" are ONE box as far as the records show: D 130th's demo-pk batch and D 131st's reads both ran on host secuura02-demo-vm (`R1.out` line 1; `X1.out` line 1), and the Blockchain CLAUDE.md names that VM as the demo. I found no record of a second demo box [H: absence not proven].
   - Preprod and Mainnet are not in use on any box I found [H]. The example env files name preprod (anchoring and nft-certificate) and preview (wallet-connector).
3. NOT MEASURED (list each in the ticket as NOT MEASURED): nft-certificate and wallet-connector networks ON DEMO (only anchoring was read there); the gateway and transfer; auth on demo carries CARDANO_NETWORK with sha16 db9c2f3d943127dd, which is NOT the sha16 of "preview" (5975cf1bba432391), value unread, and auth has no Blockfrost key (D 131st `X1.out` lines 23 and 109); the running env against compose and .env, name by name (D 132nd item 4b, still to do); whether any Blockfrost key is on a paid plan; request volume per service; staging, local and any other environment; the production-bound Platform K deployment, if any.
4. Where the Blockfrost URL comes from (code at the shared checkout, commit 0e6479d7b6c0, branch develop; line numbers drift at develop's tip: re-read at the live tip and name that commit): the base URL is chosen by CARDANO_NETWORK (allowlist mainnet, preprod, preview, devnet; default `preprod` in anchoring `index.ts:107-108`), mapped to a hard-coded blockfrost.io host in three places: anchoring `cardano/provider.ts:263-267`, anchoring `cardano/threadTokenMint.ts:64-72` (devnet reads BLOCKFROST_URL), nft-certificate `services/blockchain-verifier.service.ts:53-58`; plus the gateway's admin connection test `routes/admin.ts:1001` (builds `cardano-<network>.blockfrost.io`) and a status entry `routes/system-status.ts:275-278` (env BLOCKFROST_API_KEY). Key env names: BLOCKFROST_API_KEY (compose passes it to two services, `docker-compose.yml:1310` and `:1693`) and BLOCKFROST_PROJECT_ID (in `requiredEnvVars` of anchoring `index.ts:96`, nft-certificate `server.ts:26`, wallet-connector `server.ts:26`). `.env.example` of anchoring also lists BLOCKFROST_URL. Both libraries are Blockfrost's own: the blockfrost-js package (Blockfrost scope) (anchoring, nft-certificate) and Lucid's Blockfrost provider (anchoring `threadTokenMint.ts:275`). So a move is a code change (the URL is hard-coded per network), not a settings change [H until the seat reads the live tip].
5. IPFS and webhooks: no Blockfrost IPFS and no Blockfrost webhook use found. nft-certificate's IPFS goes to Infura or Pinata (`services/ipfs.service.ts:168-240`, `.env.example` lines 20-26), not Blockfrost; control: the same search finds the known Blockfrost hosts (`provider.ts` count 3). My search covered anchoring, nft-certificate, wallet-connector, api-gateway, blockchain and packages/shared `src`; the seat re-runs it at the live tip and keeps the control.
6. Work to ticket (scope, not instructions to anyone): Kintsugi first (Preview, 15 Dec); Preprod 30 Dec; Mainnet 31 Jan 2027; replace the hard-coded hosts or add a base-URL setting; provider choice and any account or spend are Kam's; a test that pins the URL choice. Priority: Urgent or 2, propose one in the draft (the first date is six days out).
The ticket text: no at-sign anywhere, nothing addressed to or naming Stuart or Peter, no key, mnemonic or token (hashes only, never a value). It is for Kam and Platform K's team to read; it asks nothing of a person.

## ORDER
1. The card check above. Read S 177th's and S 176th's HANDOVER and tools.
2. Search the KS board for an existing ticket on this (words: Blockfrost, Demeter, Cardano provider, shutdown; include Done and archived; give a control that finds a known ticket). A duplicate = STOP and name it in your mail (no new ticket).
3. Re-read the code facts in item 4 and 5 at develop's live tip (name the commit); correct my line numbers by what you read, marking [R].
4. Draft title and body into REC/drafts/. ONE QUESTION mail, topic `approve ticket draft, Blockfrost shutdown`: the draft whole, sha256 of title then body, files and lines read, develop's tip, the proposed priority.
5. On my GO with the same two hashes: file it, read it back with the strict tool (title=True body=True), ONE STATUS mail with the KS id. Then HANDOVER, history.md entry, wrap mail, WAIT.

## CONTEXT LINES
At 70 percent on the pane statusline: stop, write HANDOVER, one STATUS mail, WAIT for a successor.

## STOPS
Any message to a person. Any change to an existing ticket (no comments). Any repository, CI or box change; no ssh. A key, mnemonic or token value printed anywhere. A hash that differs from my GO. The card not ruled choice a. An authorization error: report it, never work round it. Anything the tools refuse. Opening a Demeter account or any web sign-up: never.

## AUTHORITY
Kam's ruling above and my approval of the draft, nothing wider. NOT covered: the migration itself (build lanes, later), the demo boxes' reading of nft-certificate and wallet-connector (a later read-only seat, its own card), any provider account or spend.

PROVENANCE:
- the card, its text and the 2026-12-09 10:23 ruling | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/tools/decision_queue.sh | read 2026-12-09 (show; ruling line printed choice=None locally, ruling relayed by Kam's board entry)
- Kintsugi network preview (anchoring, nft-certificate, wallet-connector) | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-132nd/reads/r_ks535_ro.txt | read 2026-12-09 (lines 4, 7, 9)
- D 132nd plan mail item 4 | /private/tmp/claude-501/s/201108108546/scratchpad/d132_plan.txt | read 2026-12-09
- Demo anchoring network preview, before and after | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-130th/evidence/S_anchoring.out | read 2026-12-09 (lines 2, 3, 30, 31)
- Demo readiness line, preview count 1 | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-130th/evidence/HW_anchoring.out | read 2026-12-09 (line 26)
- host secuura02-demo-vm for demo-pk batch | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-130th/evidence/R1.out | read 2026-12-09 (line 1)
- demo VM name and role | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/CLAUDE.md | read 2026-12-09 (lines 7-12)
- auth on demo, CARDANO_NETWORK sha16 not preview | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-12-09_seatD-131st/evidence/X1.out | read 2026-12-09 (lines 1, 23, 109)
- URL choice and hard-coded hosts | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/anchoring/src/cardano/provider.ts | read 2026-12-09 (lines 255-285, commit 0e6479d7b6c0)
- anchoring default network and required env | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/anchoring/src/index.ts | read 2026-12-09 (lines 96, 107-108)
- nft-certificate URL map | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/nft-certificate/src/services/blockchain-verifier.service.ts | read 2026-12-09 (lines 48-62)
- nft-certificate IPFS is Infura or Pinata | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/services/nft-certificate/src/services/ipfs.service.ts | read 2026-12-09 (grep, lines 168-240)
- compose passes BLOCKFROST_API_KEY | /Volumes/DevMASTER/!CODING/Secuura/Blockchain/2_Project_Files/Blockchain/Dev/docker-compose.yml | read 2026-12-09 (grep, lines 1310, 1693)
- form | /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-12-09_seatS177_draft_then_file_link_logging_ticket.md | read 2026-12-09 (whole)

COORDINATOR'S STAMP. A drafter wrote this brief from Wednesday's research order; Wednesday stamps it. Unread by Wednesday today: the Blockfrost closing dates at their source (relayed on the card), the KS board, the code at develop's live tip, S 177th's tools. Not measured by anyone: demo's nft-certificate and wallet-connector networks. Model: Sonnet, routing row C7.
SELF-CHECK: re-read end-to-end for contradictions | 2026-12-09 10:27
