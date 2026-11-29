(Saved by Wednesday on 2026-11-30 from the drafter's final message, by program and unedited: the drafter's own write of this file was refused by its harness.)

The brief is written. The drafter report is not: the Write tool refused it ("Subagents should return findings as text"), and I did not work around that. The full report text is below instead.

- **Brief:** `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD92_demo_chain_lookup_ks2366.md`
- **Report file:** `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatD92_demo_chain_lookup_ks2366_DRAFTER-REPORT.md` was not created.
- **Size:** `wc` gives 140 lines and 43176 bytes. The under-40 KB aim is missed by about 3.2 KB. The whole authority card (3.1 KB) and the absolute-path provenance rows are the weight. I moved the second card into this report.
- **Rating:** RUNNABLE WITH A NAMED GAP. The gap is the lookup instrument. It was built and run for ten rows, and its replay harness is gone. It has twice returned `[]` for real transactions. Demo's lowest stored block (4537560) is older than any block it has looked up before (4670511).
- **C points:** 19. The ones that carry weight are C1 to C9:
  - C1: D 88th and D 89th made no chain call.
  - C2: the instrument cannot run on 36 rows as it stands.
  - C3: the "8 requests" figure holds for ten rows only.
  - C4: Cardano has no "chain id".
  - C5: history.md cannot prove the ordinal.
  - C6: D 90th's runner has no licence check and still carries a dry arm and a non-read-only control session.
  - C7: the split needs the box, because no file on the drive holds per-row creation times.
  - C8: the card's "no box touched" sentence sits beside "the one small read".
  - C9: the tool does not read confirmations.
- **Endpoint and what leaves this Mac:** `preview.koios.rest/api/v1`, no key or account. Out go the 36 hashes (batches of 14, body `{"_tx_hashes":[...],"_inputs":true}`), one Kintsugi known-good hash, a random hash and public control data, plus this Mac's address and curl's agent string.
- **Stop-launch items:** nothing stops the launch.
  - Before launch, Kam should hear that leg 2 does touch demo (STAMP Q1).
  - At boot, confirm the ordinal by the folder test.
  - Finding: `hashes_s131.out` (Kintsugi's ten) is mode 644.

# DRAFTER REPORT: Seat D 92nd (text for the report file)

Nothing was touched outside the two staged files and the scratchpad. No box, no network, no mail, no git write, no `cd`, no `rm`.

## Gate counts (by program, with planted controls)
- PROVENANCE: one line, 18 rows, each exactly three fields. Every path is absolute and every third field reads "read 2026-11-30 by ...".
- RULED BY KAM, NOT YET IN AN ARTEFACT: the heading is present once (section 11). There is one SELF-CHECK line.
- At-signs 0, em dashes 0, clock times 0, uuid shapes 0. The card's stamp clock is replaced by a marked omission.
- The four banned words read 0. A planted control read 1, and the control word Kintsugi read 15.

## Record answers

**1. The lookup**
- **Tool:** `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-11-27_seatS-131st/tools/legc2_s131.py`.
  - 227 lines, sha256 `636a3ca4e8a4ed185ab1b9710432215d49d3e4f4ca202c86f370c38bef5a15a5`.
  - It was run once, on 27 Nov, by S 131st: R7 found Kintsugi's ten, 10 of 10.
  - Its first version failed that morning because the positive control read `[]` twice.
- **Endpoint:** `https://preview.koios.rest/api/v1`, with every URL matched by a regular expression (lines 8, 9, 54). It calls `curl -sS -m 20`.
- **Requests:** GET genesis, GET tip, GET blocks, POST block_txs, POST tx_info.
- **What leaves the Mac:** not the hash alone. The body is `{"_tx_hashes":[...],"_inputs":true}`. S 131st's HANDOVER says the bare body returned `[]` for a real transaction; the cause is not established.
- **Credential:** none. S 131st's brief line 168 says the preview public tier is unauthenticated. That is their reading of Koios's OpenAPI; I did not re-read it.
- **Limits:**
  - In the code: `-m 20`, one 60 second wait on HTTP 429 (lines 95 to 99), a 1 kb body guard (line 59), a request ceiling of 8 (line 23).
  - Carried from S 131st's brief: 100 requests per 10 seconds per address. 14 hashes is a 969 byte body and 15 is 1036.
- **Missing or failed transaction:**
  - A missing hash prints `NOT FOUND on preview (box block_number=N)` and exits 8.
  - Anything other than HTTP 200 with a JSON list is a STOP, exit 7.
- **How it decides "found":**
  - `tx_info` returns an entry whose `tx_hash` matches, with integer `block_height`, `tx_timestamp` and `absolute_slot` (lines 188 to 203).
  - It then compares block and slot with the stored values.
  - It does not read `num_confirmations`. That belongs to the `tx_status` pass, which was replay-tested only and never run live by S 131st. AA 8th (25 Nov) used `tx_status` live on a different tool.
  - The brief adds depth, meaning the tip height minus the block height.
- **Controls:**
  - Genesis must read magic 2 and label Testnet.
  - A positive control taken from a block: one element, block height equal.
  - A negative control: a made-up hash must return HTTP 200 and body exactly `[]`. R7 request 6 shows this.
  - Kintsugi's ordinal 1 is a known-good control. It is on the same network: S 131st's A leg read `preview`, and R7's genesis read magic 2.
- **The script's own precondition** (header lines 42 to 51):
  - "EITHER that the box's anchoring service was NOT in DEMO_MODE over the stuck range, OR that the transactions are on chain (looked up). A seat that can show neither does NOT apply."
  - It defines nothing further: no depth, no payload, no meaning of "looked up".
  - It says the script "does NOT detect the mock".
  - The rule is a seat's, not code. No script line reads a chain.
- **The script's per-row WRITE rule** (lines 170 to 292):
  - The demo table's own row must read confirmed and not simulated, with a 64-hex hash.
  - The payload and timestamp window must match.
  - "Not in demo mode" and "on chain" are not predicates.

**2. Hash source: the drive**
- **File:** `/Volumes/DevMASTER/!CODING/Secuura/Blockchain/5_Project_History/2026-11-29_seatD-90th/ks2366-dry.out`. Mode 600, 14824 bytes, 40 lines, sha256 `3a2d4c4d0749cb640a87269cb67c4897eddb96811e3637f614253aa163832f24`.
- **Contents, read by program (hashes never printed):**
  - 37 ROW lines, of which 36 are WRITE.
  - All 36 hashes are 64-hex and distinct.
  - Network `preview` on all 36, blocks 4537560 to 4896158.
  - The one REFUSE row's text begins `mock_tx_`.
- **Fingerprints** (first 16 hex of sha256 over the sorted values joined by a newline):
  - The 36 hashes: `78e165e8a8f4c9ee`. This is my computation.
  - The 37 certification ids: `d5094fe20a324aa6`. It equals D 90th's `compare.out` line 12, and the id set equals its `ro_before.out` `RO_STUCK_ID` lines.
- **Per-row creation times** are on no file on the drive. Only deltas and aggregates exist. So the box read is needed for the split, and not for the hashes.

**3. The one small read**
- **Runner:** `stream_d92.sh`, a counted edit of D 90th's `stream_d90.sh`.
  - It is a forced read-only session through `docker exec secuura-postgres ... psql -X -At`.
  - The `dry`, `pc`, `pd`, `pe`, `pf`, `ro_b` and `ro_a` arms and the `R_DRY` and `R_SHA` strings are deleted, so the repair script cannot be streamed at all.
  - One mode `ro_s` is added, plus a licence refusal. Modes left: `pa`, `pb`, `ro_s`.
- **Statement file:**
  - It prints show transaction_read_only, the box clock, the pg_stat counters, row counts, the stuck total, and D 90th's `RO_STUCK_VS_START` statement byte-equal.
  - One new statement prints a line per stuck certification: `RO_SPLIT_ROW <id> doc_after=<t/f> anchor_after=<t/f/null>`.
  - The start time is read by program from `ro_before.out`. The stuck predicate is copied by program from script lines 155 to 162.
  - Output goes to an owner-only file and the mail carries counts only.
- **Logins:** 3 (proof pb 2, the read 1). The ceiling is 6 logins and 15 minutes.
- **Difference from D 90th's HANDOVER item 2:** the read uses ids from the dry file and last night's verdicts. Controls on the id set and the counters show whether the box moved.

**4. What the result can and cannot establish**
- **On chain:** established for F of the 36.
- **Not in demo mode:** established only for the group made at or after the running container's start. That rests on D 90th's carried reads, and "container unchanged since" is not established unless Q6 runs. It stays not established for the older group.
- **Rows short of the rule:** N, the older-group WRITE rows that are NOT FOUND. If F is 36, N is 0. The header reads per box; the brief counts per row, which is stricter.
- **Cannot establish:** that a found transaction carries this certification's payload, today's verdicts, the REFUSE row, or whose nod.
- **An apply would still lack:**
  - Kam's ruling on these numbers.
  - The nod (Stuart or Peter).
  - Wednesday's separate go, naming:
    - script sha256 `e325a9f367ef4e7863c2323f26dfcd563e8a5b8a136e3250b2f2f0fbdea48685`;
    - merged commit `5e6f287b591a34129e34bfd7ec503e9af00f9b92`;
    - the expected row set.
  - A ruling on the REFUSE row.
  - A before-image taken immediately before (the script commits at line 437 and prints its manifest at 438).
  - A demo apply runner.
  - Awareness that demo's build is 52 commits behind the fix.

**5. Rating: RUNNABLE WITH A NAMED GAP.**
- Both legs have their inputs on the drive and their routes in the record.
- The named gap is the instrument described above.
- A NOT FOUND on the older rows could mean retention, not absence. The round would then end with "on chain" short of 36. That is a result, not a failure.
- A smaller gap: the split uses last night's WRITE and REFUSE labels.

## C points (commission facts measured wrong, overstated or unfounded)
- **C1 (weight).** Only S 131st looked up Kintsugi's ten. D 88th and D 89th made no chain call. Zero files in either name Koios, history copies aside, and D 89th HANDOVER line 8 says "not a chain lookup".
- **C2 (weight).** The instrument cannot run on 36 rows as it stands.
  - Ten rows are hard-coded at lines 40 to 45 and 220 to 227.
  - Its input is a box tool's five-field file.
  - It sends one POST and its budget is 8.
  - The brief lists nine counted edits (section 5 item 3).
- **C3 (weight).** D 90th's "figure was 8" requests holds for ten rows only. For 36 the brief expects 10 requests with a ceiling of 20.
- **C4 (weight).** There is no chain id on Cardano.
  - The name is `preview` and the identifier is network magic 2. The label Testnet is shared by other test networks.
  - It was read in the dry file (36 of 36), D 90th's mail section 6 (i), project rules line 9, and R7's genesis.
  - Magic 2 rests on R7 and S 131st's brief line 169, not on a Koios document I read.
- **C5 (weight).** history.md reads 0 for `Seat D 91` because D 91st is live and its entry is unwritten. The count cannot prove "D 92nd". Use the folder test: `2026-11-30_seatD-91st` exists and `seatD-92nd` does not.
- **C6 (weight).** D 90th's runner still has write-adjacent features.
  - It holds a `dry` arm that streams the repair script.
  - It holds a `pc` arm.
  - It holds `R_CTL`, which is not read-only.
  - It checks only the pinned key file, not a licence (line 50). Only `demo_run_d90.sh` checks the licence.
  - The brief deletes the dry and sha arms and adds a licence refusal.
- **C7 (weight).** The split needs the box. The commission left open that the hashes might be held only on the box, but they are on the drive. So the card's one read is the split, not the hashes.
- **C8 (weight).** The card pairs "no Secuura box is touched" and "makes the one small read" in one sentence. Reading the first as the lookup only is Wednesday's, and Kam's own words may differ (Q1).
- **C9 (weight).** The instrument does not read confirmations. The brief defines "on chain and confirmed" as found, with block and slot equal, with depth reported.
- **C10.** Verified: 36 distinct hashes, none shared in a batch.
- **C11.** The "8" counts the 37 stuck rows at or after the container's start, not the 36. The REFUSE row could be one of them, making 7 WRITE; the brief names that as a finding.
- **C12.** 14 hashes per POST matches S 131st's measurement.
- **C13.** `hashes_s131.out` (Kintsugi's ten) is mode 644, world-readable. It is not mine to change; the brief tells the seat to report it in mail 2.
- **C14.** Kintsugi and demo are on the same network by those reads.
- **C15.** D 90th's HANDOVER has no "FOR THE LAUNCHER'S NEXT EDIT" section. The brief makes it new.
- **C16.** The id-based read is smaller than copying the 95-line classification block.
- **C17.** Koios's limits and "unauthenticated" are S 131st's reading, not verified.
- **C18.** Size: 43176 bytes against an aim under 40 KB.
- **C19.** The card's stamp has a clock time and the gate forbids typed clock times, so quote exactness is limited to that one stamp part.

## Checked and found as commissioned
- **Cards:**
  - Both option texts are identical to the commission.
  - The card is ruled a on 2026-11-30.
  - The earlier card is ruled a and delivered.
- **Figures:** 37, 36, 1, 8, 29 and "52 behind" equal D 90th's.
- **Script:** sha256, 640 lines and 49920 bytes recomputed equal.
- **Stuart against Peter:** read at project rules lines 232, 238, 239, 247.
- **Card search:** seven ruled cards name ks2366 (the search returned them as its positive control). No card rules on a chain service. The nearest precedent is Wednesday's 27 Nov licence to S 131st, a STAMP ruling.

## Could not open or establish
- **Koios:** its OpenAPI file, any live answer, retention from block 4537560, and whether the `[]` answers recur.
- **The demo box:** today's stuck set and container start.
- **D 90th's files not read:** its plan, brief and wrap mails, `demo_id`, `boxro` and `demo_anc`, and the first-version `legc_s131.py`.
- **S 131st's replay harness:** gone.
- **Carried and unread:** the live pane list, routing row C6, Stuart's KS-2196 comment.
- **Kintsugi's control transaction:** whether it is still retained on preview.

## STAMP questions (all in the brief, each with default, cost and what it protects)
- **Q1:** what Kam hears before launch.
- **Q2:** hash source.
- **Q3:** chain licence scope.
- **Q4:** `tx_status` fallback (default NO).
- **Q5:** `_metadata` (default NO).
- **Q6:** identity read, 2 more logins (default NO).
- **Q7:** keep the non-read-only control session in proof pb.
- **Q8:** order, chain first.
- **Q10:** live seats and ordinal.
- **Q11:** time of day.
- **Q12:** limits.
- **Q13:** whose nod.

## Card 2 whole (`decision_queue.sh show secuura-ks2366-repair-demo-1129`, clock parts left out)
```
id:      secuura-ks2366-repair-demo-1129
status:  ruled   (Secuura/Blockchain)
title:   KS-2366: the repair worked on Kintsugi (10 stuck certifications, now 0). Run it on demo too? Demo needs Stuart's nod.
bluf:    No action needed for work to continue; the default leaves demo as it is. Your card of 27 Nov chose 'Repair, Kintsugi first' and said demo would be its own card with Stuart's nod: this is that card. KINTSUGI, tonight: the script ran once; stuck certifications 10 before, 0 after; 10 written; the 141 other document rows, the anchor table, the wallet values and the containers unchanged (the deploy seat's measures; I read the dry run file whole and the apply file's summary lines myself). DEMO, as last measured on 27 Nov, read-only: 37 stuck certifications, 36 with an anchor that reads confirmed in demo's own table, 1 that reads failed and simulated. By the script's own text, read by me tonight, such a row is not written and gets a REFUSE verdict, and the script's standing rule says a REFUSE on any box is a stop for a ruling; so on demo the dry run is expected to stop with that one row named, and whether to apply the other 36 comes back to you with the dry run's numbers. NOT MEASURED ON DEMO: whether demo's anchoring was in demo mode over those dates, and whether the 36 transactions are on chain; the script's own rule says a seat that can show neither does not apply, so on demo that check comes before anything is written. ONE RISK you should know, the same as on Kintsugi: the script commits before it prints the record its own undo needs; the remedy used tonight is a saved copy of the rows taken before the apply, and using that copy to restore by hand would be your decision. Demo is the shared test box Stuart and Peter use, which is why his nod is required (KS-2196). No agent messages Stuart; the ask is yours to send, and I can draft the line. Prior-rulings gate overridden after reading its matches: 38 matches: four messages of August and September on other subjects, cards on other demo matters that share the word demo, and the five earlier KS-2366 cards (what anchored means; measure demo; read the anchors; repair, Kintsugi first; the second no-go round), all ruled and now all delivered; none decides the demo run, and the 27 Nov card itself named this card as the next step.
options (recommended: a):
  [a] Measure first, then ask Stuart
        detail: A deploy seat makes read-only measures on demo only (the demo-mode setting over those dates, today's stuck count, a dry run that writes nothing) and I bring you the numbers with a draft line for Stuart. Nothing is written on demo until you say he has agreed; then the same steps as Kintsugi, with my separate go.
  [b] I ask Stuart now; run it on his yes
        detail: You ask Stuart; when you tell me he agrees, a deploy seat does the precondition check, the dry run and, on my separate go, the apply, and I bring you demo's before and after.
  [c] Leave demo as it is
        detail: The 36 old certifications keep reading 'not anchored' on demo wherever the KS-2366 fix is deployed there. Nothing runs.
default: If no answer: c for now, nothing is read or written on demo.
ruling:  choice='a'  ruled_ts=2026-11-29 [clock part of the stamp left out]
delivered_artefact: Seat D 90th's results mail of 2026-11-29 [clock part left out] (fleet/briefs_staged/2026-11-29_D90_status_demo_measures.txt; dry output read by Wednesday): demo measured read-only, stuck 37, dry run write 36 refuse 1, nothing written; the numbers go to Kam with a draft line for Stuart; demo is NOT repaired and the script's precondition is NOT met for 29 rows
delivered_ts: 2026-11-29 [clock part of the stamp left out]
```

SELF-CHECK: re-read end-to-end for contradictions | 2026-11-30 | Drafter, brief and report text re-read after the last edit. Both agree on 43176 bytes, 36, 37, 8, 29, 20 requests ceiling, 3 logins.
