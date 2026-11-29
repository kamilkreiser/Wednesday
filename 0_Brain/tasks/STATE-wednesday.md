---
type: seat-state
seat: wednesday
written: 2026-11-29 13:35:32 AEDT
block_bytes: 8228
block_sha256: 8f8e00078f0a3df6110e1b277f88bc3d4a43831ba35166b229ae3c44c1b7a661
source: WRITTEN ONLY by 2_Project_Files/wake/handover.sh write --stdin. ONE block. The previous block is in STATE-wednesday-archive.md. Never hand-edit, never append.
---
## FLOOR
- Written by the Sun 29 Nov successor seat (Fable 5.2, new account, booted after the stoppage of Sat 28 to Sun 29 Nov). This is the FIRST block of the one-block handover (WED-170 cut-over); the legacy file `0_Brain/tasks/NEXT-PICKUP.md` is frozen from here and is history.
- **Secuura/Blockchain-S, Seat S 133rd (Sonnet 5.5, pane %78 at launch):** close and archive the 13 finished tickets of Seat S 132nd's sort (pile 1 minus KS-663), each re-read at source. Brief: `2_Project_Files/fleet/briefs_staged/2026-11-29_seatS133_close_pile1.md` (its STAMP block wins). NEXT FROM IT: a plan QUESTION mail with a per-ticket CLOSE or LEAVE table, the re-keyed tool's sha256 and any comment bodies. Wednesday answers the plan, then sends a SEPARATE mail `LICENCE CLOSE (Seat S 133rd)` naming keys, the PILES.tsv sha256 (begins 8c53faa0602c), the tool sha256 and each comment body sha256. No write before that mail. No comment by default; a comment only where Kam's 13 Oct form applies. Three ruled cards name KS-1171 (two) and KS-2275 (one): they are in the brief; read the seat's answer on them.
- **WED/qa-nasbackup (Fable, pane %81 at launch):** the FRESH re-check of the NAS backup's rounds 4 and 4b, commission `2_Project_Files/qa-checks/nasbackup-r4b/COMMISSION.md` (findings 1, 2 with file-level links, 3, 4, 6, 10 only; mutants whole on the 4b engine). The build seat's pane is closed and the lane is committed at READY. When its STATUS.md reads VERDICT WRITTEN, read verdict.md WHOLE. A NO GO ends the lane with no card (Kam's ruling). On a pass: the first full copy by the verdict's ordered conditions, one small set first; the old 03:30 push job still runs nightly.
- **WED/qa-braindb (Fable, pane %75):** the brain-db re-check of rounds 5 and 5b, relaunched fresh today from `2_Project_Files/qa-checks/braindb-r5/COMMISSION.md`. When its STATUS.md reads VERDICT WRITTEN, read verdict.md WHOLE. A NO GO ends the lane with no card. Owed either way: split or retag the five MIXED lessons and tag the three untagged ones.
- While any seat works in this tree, EVERY push names `2_Project_Files/nas-backup`, `2_Project_Files/brain-db` and `2_Project_Files/qa-checks` so their files are committed as they stand (the push tool's pull can swap a live lane's files under a running test; it can also CUT an output a seat is writing into its lane, so seats write run outputs to scratch first).

## FIRST WORK
- Run kam_rulings_today.sh and read the three open cards' state FIRST (see OPEN CARDS); act on any tap in the same step as ruling it in the store.
- Then the floor above, in the order mail arrives: S 133rd's plan, the two WED lanes' READY or verdict.
- **The wake cut-over (WED-170) is APPLIED on 29 Nov and NOT YET PROVEN BY A REAL LAUNCH:** this STATE file, proposal 1 (launcher builds and reads the pack), 4 and 7 (doctor), 2A, 3 and 6 (rules files, wrap step 1a), 9 (the backtick pair, all seats) and 10 (the weekly run) are on origin; Tuesday and Friday each ran the launcher checks on their own trees and were sent three notices. YOU ARE THE TEST: if your prompt's first lines say the wake pack failed, tell Kam on the panel, note it, and fix or ticket it; rollback of the launcher is `patch -R Launch_Wednesday.command < 2_Project_Files/wake/proposed/01_launcher_boot_prompt.diff`. Record your statusline ctx after the boot reads in the note: Kam's card on daily notes waits on measured boots. Left: proposal 8 once the state file is on the NAS. Traps: never raise the handover cap for a write, cut the block; a LOCK BUSY that repeats: run `pgrep -fl handover_core.py`, and if it prints nothing run the line the message prints.
- STANDING: Secuura and general work only; Datasec is Tuesday's. Rotation band 80 to 90 percent by the statusline. Every count from board_count.sh. A note line is the only call in its message.

## OWED
- To Kam: the 18 tickets S 132nd marked 'waiting on Kam' are sorted by a helper in `0_Brain/reference/2026-11-29_secuura-kam-rows/REPORT.md` (already ruled 3, partly ruled 6, open 4, not a decision 4, could not establish 1; the helper's classes, NOT read at source). Nothing from it goes to Kam until a follow-on board seat has read the named ticket comments; then true open ones become cards with a default, rulings for KS-1336 and KS-1695 are put on their tickets, and the two factual replies owed to Stuart (KS-1384, KS-1385) are drafted for Kam to send.
- Ledger rows owed: (a) the S 133rd drafter measured seven commission facts wrong or overstated (C1 to C7 in its report), all caught before any seat saw them; (b) the brief's L5 line claimed more than its check until the send gate forced a card search. Row for Wednesday's RULING 3 (gate 423) is written.
- Wrap duties never run for 27 and 28 Nov: the retro and the history entry (the ledger archive move is done: 14 rows, 1,947 conserved). The boot digests and rules card regenerated at the 29 Nov launch were not committed (they collided with another seat's copy at the pull): regenerate both digests and the card at the wrap and commit them.
- WED tickets: WED-169 (board app one worker: re-read the poller log, update Linear); WED-170 steps 2 and 3; WED-171; WED-172; WED-173 (the sweep for other tools that pass a key as a command argument); the capacity line prints FULL at load 7 where the rules card says 24 on this machine.
- Secuura follow-ons: one KS ticket by a licensed board seat (gate 420's Lows and the listed small items); KS-2032 with the next deploy round; the DEMO card for KS-2366 once the repair is merged (Stuart's nod first); a card on the Secuura launcher's first-action text.
- NAS: the old 03:30 push was killed by its four-hour cap on 28 and 29 Nov as on earlier nights; no secrets-named folder under the mirror to depth 5 on 29 Nov. Weekly consolidation is due (first session after Sunday).

## OPEN CARDS
- `secuura-ks2366-pr2296-second-nogo-fix-or-accept-1129` (Secuura): gate 423 = NO GO on PR 2296 at head 32beca2156fc, one finding, on a gap Wednesday's RULING 3 left open; rec a = one more small fix round with the gate's one-term fix, two fixtures and two PR sentences, then a delta check and merge. Default: nothing merged. On a: commission the build seat from `2_Project_Files/qa-checks/gate423-ks2366-fix-round2/verdict.md` (G423-1 Ask, G423-2, G423-3); trees s-w80-* stay for it. On b: a K merge seat (Sonnet, row C5) naming that head, then a D seat's Kintsugi run.
- `secuura-deploy-and-close-words-reask-1129` (Secuura): the deploy word of 23 Nov and the close, merge and archive word of 25 Nov end at the end of Sun 29 Nov; rec a = renew both to Sun 6 Dec. Default: both lapse; then each deploy is its own card.
- `wed-plan-1129` (WED): the day's summary and plan; default a.
- `wed-rules-file-lesson-load-sentence-1129` (WED): may the 'read ALL lessons at boot' sentence in the two rules files be rewritten; rec a; default nothing changes. On a: apply the two replacements in `2_Project_Files/wake/proposed/FOR-KAM_lesson-load-ruling.md`.
- `wed-wake-daily-notes-on-demand-1129` (WED): last two daily notes whole at boot, or earlier notes on demand; rec c (decide after a week of measured boots); default his 6 Aug rule stays. On a: one line in the launcher, WAKE_NOTES.

## GRANTS IN PLAY
- The register `0_Brain/tasks/EXPIRING-GRANTS.md` is the authority; these are the rows this state leans on.
- Secuura board grant: Kam, 27 Nov 21:24:36, card secuura-board-grant-reask-1127 = a, "Renew to Fri 4 Dec, old In Progress column first". Outer read Fri 2026-12-04. Seat S 133rd's writes rest on it.
- KS-2366 repair: Kam's card secuura-ks2366-repair-old-stuck-certifications-1127 = a (repair, Kintsugi first; demo is its own card with Stuart's nod).
- WED lanes: Kam's cards of 27 Nov 21:24 = a on the NAS backup (one short fix round on four points, then the first full copy) and on brain-db (one short fix round on the two faults only); a failed re-check ends either lane.
- ENDING at the end of Sun 29 Nov unless Kam renews on the card above: 'deploy everything as soon as its tested and ready' (23 Nov) and 'close and merge and archive what you can' (25 Nov). After that date they are dead: re-asked, never assumed.
- Usage: new account since 29 Nov; no stop override is in play.
