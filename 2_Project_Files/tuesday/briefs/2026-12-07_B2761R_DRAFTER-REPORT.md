STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-5 default-answerable); no other seat needed first. Kit 11123 bytes; stamp_check 26 of 26 claims measured. S3: no OXPd2 pane at drafting (20:09).

# B2761 drafter report: seat R435, OXPd records (QR host landing 224, deploy to afe5ebfa, landing 225, gate findings)

## Decisions
- Form of R434: frozen texts beside a small tool (b2761r.py, texts_b2761r.txt), 5 sha256-pinned sources (STATUS of X328, X330, X331; verdicts B2756, B2759), 55 quotes each checked in its source and in the texts, 6 premises of the records, 45 lines read at the merge commits by GET.
- Three C entries: 224 landing with its security gate (F2 UNMEASURED host documentation, F3, F5); X331's deploy (live QR image NOT seen, server one commit behind main bd13ab89); 225 landing (tree 977c686d = tested merge ref 54c48b13, read by GET) with its gate. No product-owner quote: nothing he said bears on these.
- BACKLOG: tick 395 (its text: open until the fix lands) and 349 (X330: done on landing; gate agrees); 155 and 270 get an evidence line only (X330: 155 open until the lab reads the mark; 270 open on its first note). Two new items: one with four boxes for F-1 to F-4 on 225, one for the security gate's F3 on 224 (EntraOptions.cs 29-37, no allow-list; related to open item 171).
- The next C-number and item numbers are read at source by the tool (C-345, item 395 last at drafting), never assumed.
- Real records untouched: sha256 20c78642 / f92fb1ef / bb6b9b27 before and after the dry run.

## Questions (defaults in the kit)
- Q-1: tick 395 and 349; 155/270 evidence only (alternative: tick 155). Q-2: one four-box item + one F3 item. Q-3: three entries. Q-4: F2/F5 in the entry, no item. Q-5: README cited at lines 277-279 (gate wrote 278-279).

## Never run
- write against the real records, and the seat's whole flow.
- Run: selftest 43 of 43 PASS (two planted STOP lines above it); gather (GET); check, build, write CLAR/BACK/HIST, cmp (rc 0 each), manifest on COPIES in <d>dry/.

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s468/d2761/)
- b2761r.py sha256 22bc49dc90e2774d30553133d2f2119478bbb24c32f61dda3e5f7edf53c28a52
- texts_b2761r.txt sha256 3fceaf840fa89f2b5d6a320c2112554600fe55abdfe6acb7d090dbaa75556bd4
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2761R_SEAT-R435_oxpd2-records-qr-fix-pr225-landings.md, with .measured.
- Note: the earlier first dry run copy is in <d>_quarantine/dry-1 (moved, not deleted).
