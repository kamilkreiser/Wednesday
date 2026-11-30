# DRAFTER REPORT: Seat S 147th board round 3 brief
Drafted 2026-11-30 about 20:05 to 20:10 AEDT. No Linear, GitHub or server contact; every ticket and PR fact is read from S 145th/S 146th files on disk. Brief: `/Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatS147_board_round3.md`.

## WHAT I READ
- Template: the S 146th brief whole; S 146th HANDOVER.md and DECLARED.md whole; S 145th HANDOVER.md lines 1-45 and 255-290 (census piles, "for the next board seat"); S 145th `census/piles.tsv`, `route2.json`, `screen.json` by program; tools folder listings and sha256 of move/lin/ghread/read12/show/am/run_reopen/reopen (S 146th) and run_s145; `lin_s146.py` count code; `move_s146.py` lines 20-25.
- The rules: grant row line 17 whole (scope cell pasted whole, incl. "(and on Kintsugi where it ships)"); Done-rule line 18 whole (pasted); the payment lesson (first 30 lines).
- Today's note lines 170-187 (S 146th launch/ready/wrap, Kam 20:00:26 and the D 94th M5 plan); `send_brief.sh` gate code (provenance, scope words, self-check, lane tag); history.md D-seat "Kintsugi now runs" lines (first 400 chars only) and the D 89th/D 93rd entries.
- Ordinal: 'seat s 147th' 0, control 'seat s 146th' 1, needle 'seat s zzz9th' 0 (`/usr/bin/grep -i -c`); folder seatS-146th exists, seatS-147th does not.
- I ran the send gate as `SEND_BRIEF_DRY_RUN=1` (it stops before any network call): "DRY RUN, all gates PASSED, nothing sent".
- NOT read: any ticket, PR or code; the D seat HANDOVER files; D 90th-D 92nd entries; the body of the D entries beyond their first 400 characters; model-routing.md; the S 145th brief (relied on S 146th's quoting and on the S 146th brief's pointer).

## THE BATCH (program-computed from S 145th's carried census; the seat re-applies the rule live)
Pool 88 = the 77 + 11 phrase-routed (S 145th HANDOVER lines 268-269; all 88 confirmed 4b in piles.tsv; 77 + 11 + 14 targeted-read + 13 read-in-part = 115). Screen leaves 57 (open or closed-unmerged PR, open child or related, duplicate, parent, client human, payment hit, no merged PR, open item named in title/body all removed). Order: tier 1 (newest comment begins "Verified by code read", 6 tickets) first, then oldest `updatedAt`, ties by key.
**The 15:** KS-1284, KS-1491, KS-629, KS-1524, KS-1605, KS-1579 (tier 1), then KS-1468, KS-1253, KS-1300, KS-1035, KS-1036, KS-1033, KS-851, KS-937, KS-1724. **Reserve:** KS-1499, KS-1031, KS-1548.
None overlaps the 12 S 146th read, KS-2075, the four reopened, or KS-2272. Expect most of the tier-2 nine to land in Class D (their newest comment says "left open"/"stays open").

## C-LIST: corrections to this commission and to the S 146th brief
- **C1. "The 12 S 146th read" and "the 77 + 11 exclude them":** the 12 are NOT inside the 77 + 11 (the 12 were separate 4b rows); the exclusion changes nothing, and 115 = 77 + 11 + 14 + 13 (the 12 and KS-2075 are exactly the 13 "read in part" rows, checked by program; the 14 "targeted read" rows are others). Stated so the seat does not look for them in the pool.
- **C2. Kintsugi evidence is thinner than the commission implies:** there is no per-service "running base" table in any D record I could find. The only evidence on disk is the "Kintsugi now runs develop <sha> for <services>" sentence in individual D-seat history entries (eight found, lines 376-923), plus S 146th's carried statements (auth held, base `d4ffc8308249`; demo-service not running). A service-by-service running base must be assembled by the seat from several entries, or taken whole from Seat D 94th's M5 census if it lands first (Q5). Expect Class B to dominate until then.
- **C3. Guard, test, script and document tickets do not ship to any service.** 7 to 9 of the 15 look like that kind (mock-completeness guard, wallet ordering guard, readYaml suite, merge-gate overlay, re-link guard). Under the grant's "(and on Kintsugi where it ships)" they could close with no Kintsugi record, but Kam's Done rule says "in the running Kintsugi build". The brief splits Class A into A-run and A-ns and does NOT license A-ns until you rule (Q2). This is the largest lever on the close count and the one place I made a judgement call.
- **C4. S 146th's count tool (`lin_s146.py ids_of`) has no includeArchived** (confirmed lines 140-150): the brief makes it the one named logic edit in `lin_s147.py` and asks for both frames (excluded 187/7/3 and included).
- **C5. S 146th's "no code reading" vs "re-read the current code line":** the brief resolves it (targeted develop-line reads, cap 5 per ticket).
- **C6. S 146th's stale Q5/Q6 (filing, create tool, `filetk`) removed entirely.** No create this round; KS-2272's orphan stays unfiled.
- **C7. The "gate-note-only" label** was wrong for KS-2066 and KS-2123 (S 146th): the brief turns that into the item-tick rule for every "residue" ticket (most of the 15 are residue tickets).
- **C8. Brief size:** 40 KB, bigger than the S 146th brief (33 KB) because it pastes the grant scope cell and Done rule whole and carries the class procedure. The send gate passes; the seat's boot may feel it. Wednesday may want to cut the provenance block.
- **C9. run tool:** S 146th's close run tool was never re-keyed for Done (its `run_reopen_s146.py` targets In Progress). The brief has the seat derive `run_s147.py` from `run_s145.py` (the Done shape) and check the plan-file key shape first; I did not open `run_s145.py` beyond lines 4-15 and 66-87, so that edit list is the seat's to count.
- **C10. I could not find the literal S 146th launch command line** in any file (the daily note cites only the receipt). Reconstructed below from the receipt output; it is marked as reconstructed.

## Q-LIST (stamp questions, as in the brief's STAMP)
- **Q1.** Model: default claude-sonnet-5-5, row C7. (Row text carried from the S 146th brief, not re-opened by me.)
- **Q2.** A-ns (ships to no service): does it close under the grant's "(and on Kintsugi where it ships)" without a Kintsugi record? Default yes, only for rows you name in the LICENCE; ask Kam first if you prefer.
- **Q3.** Close comment text: default a new BLUF with a Kintsugi sentence (A-run) and a "ships to no running service" sentence (A-ns); replaces the S 145th v3 line that had none. Check the words "No live check possible: [reason]" (Kam's card text) before stamping.
- **Q4.** The 15 and the 3 reserve, hard cap 18 reads; trim or reorder.
- **Q5.** Kintsugi evidence source: D history entries only, or Seat D 94th's lag census by path if it has landed. If it has not, the seat classes unknown services as B.
- **Q6.** Closes ride the standing grant (default yes, no per-batch Kam nod).
- **Q7.** Backlog out of this round (Kam's 20:00:26 words name it); widen only by naming keys.

## THE SEND AND LAUNCH COMMANDS (S 146th's, from today's note 17:26 and the receipt `2026-11-30_launch_s146.txt`)
Reconstructed (the receipt shows the `sent:` line, the send_brief output and `launched: Secuura/Blockchain-S`; the command text itself is not in any file I found). `brief_and_launch.sh` sends, verifies at the destination, then launches; usage in its header:
```
bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/brief_and_launch.sh --to "Secuura/Blockchain-S" --subject "BRIEF: board round 3, read 15 phrase-routed Pile-4b tickets whole, Kintsugi test first, close the Class A on a licence (Seat S 147th)" --body-file /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_seatS147_board_round3.md > /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/briefs_staged/2026-11-30_launch_s147.txt 2>&1
```
(send_brief prepends `[Wednesday -> Secuura/Blockchain-S] `; the dry-run subject I tested is the one above.) The receipt for S 146th shows the usage_gate advisory at 87% and no model flag on the command; the daily note line says the model field read Sonnet 5.5 at 17:26:48 and the receipt convention "model: <id> -- <row> -- <P1-P4> -- <gauge %>" goes in your daily note, not on the command.
Answers and the licence went by `send_brief.sh` with `--kind answer`, per `2026-11-30_S145_answer_plan_send.txt` (output `sent: [Wednesday -> Secuura/Blockchain-S] ANSWER: plan confirmation (Seat S 145th)`). I did NOT confirm the `--kind` used for the LICENCE send (the S 145th licence receipt shows only the `sent:` line); check before sending.
Gate dry run (no mail): `SEND_BRIEF_DRY_RUN=1 bash /Volumes/DevMASTER/WEDNESDAY/2_Project_Files/fleet/send_brief.sh --to "Secuura/Blockchain-S" --subject "<topic>" --body-file <brief>`.

## SELF-CHECK
Re-read the brief for contradictions at 20:08 (it carries its own SELF-CHECK line, six items). One more I would watch: the brief says "In Progress 187" and the grant clear-the-board row is only carried from the S 146th brief (the grant file's line 48 was not re-opened by me); the seat re-measures the count and quotes line 48 from the file.
