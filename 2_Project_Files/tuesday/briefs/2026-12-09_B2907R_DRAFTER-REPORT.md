# B2907R drafter report (seat R443, OXPd records), Wed 2026-12-09 15:51 to 16:10 AEDT

STARTABLE: yes after the Stamp. Kit `2026-12-09_B2907R_SEAT-R443_oxpd2-records-prs-272-275-firmware.md` (14318 bytes) and its `.measured` sidecar (25 of 25 measured, stamp_check rc 0). Seat `Datasec/OXPd2-R443`. Dry run on COPIES is clean (selftest 66 of 66, partition 0 with control 1, gather, words, check, build). The real records' sha256 were the same before and after (`shasum -c`, 16:09).

## AT THE HEAD: the set differs from Tuesday's list
- **By program the set is 257 to 275, 19 PRs, not 272 to 275.** Nothing merged after 256 has a landing record: history's newest entry names 238, X383 named PRs up to 256 in its ticks, and `grep -i -c` gives 0 for each of 257 to 275 in BACKLOG and in history. The kit records all 19 landings as facts only (Q-1 default). The gates of 257 to 271 are not read, and the history entry says so.
- **PR 257's merge commit reads 5 of 7 success: the linux and windows runs were cancelled.** Recorded as read (Q-7).
- **The phone-link PR (X398) opened as #276** on `b2891a/x398-phone-link-routes` and was open at 16:09. Main is still 23369c11. The tool records #276 if it is the only merge after 275. Any other merge is a STOP.

## Decisions (each checked at source first)
- **CLARIFICATIONS, C-353 to C-359.** His words are taken from kam_msgs.sh rows, matched to the second, with their double spaces. 7 rows are compared whole; 07:25:05, 15:36:51 and 15:40:43 are matched by contained text (card id prefix or path stripped). The two review verdicts and the 15:36:51 reading are written as the coordinator's.
- **Tick 428.** Point 1: PrintTests.cs:198. Point 2: PrintStub.cs:144 and :189, read at 23369c11. The R99 figures are RELAYED from X389's STATUS.
- **Evidence under 140**, no tick. I re-ran the 35-file comparison myself, so it is MEASURED: pins 35/35, raw same 0, changed lines 0 after CR/BOM removal, control 7757. The tool re-runs it at gather. The package sizes come from `ls -la`.
- **New items 431 to 436.** In project text, X400 is described by what it does and gets no tick.
- **FIRMWARE-COMPATIBILITY.md**, 7 rows. Every cited line is re-read by the tool. Dropped: the relayed "HP's M577 readme had 0 'Version 6' lines", because its source is a brief, not an HP file (Q-8). The Beta 11 minimum stays RELAYED from the board.
- **SV README :307.** No item held it. X395's pointer is at README.md:309-310, so this is a history line only (Q-5).
- **8(c).** Lane L2 (X401) has not landed. The project text says the re-pin is "in its own lane, not landed".

## Questions (defaults in the kit)
Q-1: all 19 landings. Q-2: no edit to 02/03; 140 gets evidence only and an OWED Word+PDF attach to OXPD2-55. Q-3: tick 428. Q-4: 273's Info items as one item. Q-5: :307 in history only. Q-6: "phone designs": words only. Q-7: 257's 5 of 7 recorded as read. Q-8: the dropped row.

## Never run
The writes to the real records and the seat's whole flow.

## Could not read / not done
- Which drawings "the phone designs" means (Q-6).
- The EWScripter attachments: only the coordinator's review was read.
- The gates of PRs 257 to 271.
- cockpit/tmux pane state.

## Deviations
- D1: one drafter command contained a no-op `( cd /dev/null ...; true )` subshell. The cd failed: /dev/null is not a directory. It read and changed nothing.
- D2: the kit sits at 14318 bytes, under the 14 KB limit (14336) by 18 bytes.
- D3: the `.measured` sidecar is a third file in briefs, written by stamp_check per B2749's form.

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s513/d2907/)
- b2907r.py sha256 f9af5391d3ad83dabfd4f81fcaa070d4a3a14d799c104a9b123e01864e791f57
- texts_b2907r.txt sha256 4c9e5d9c0d9cf10dc9a42c65583a820823a3027ecf44a7369b1595d8931687d9
- Also there: lane/ (the dry lane with its probes), dry/ (record copies), gather.out, check.out, build.out, selftest.out, board.txt, rulings.txt, cmp/ (jar and 35 blobs), main/ (GET copies), and tmp/ (selftest folders, never deleted).
