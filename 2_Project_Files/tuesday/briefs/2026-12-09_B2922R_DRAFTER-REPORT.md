# B2922R drafter report (seat R444, OXPd records), Wed 2026-12-09 16:59 to 17:25 AEDT

STARTABLE: yes after the Stamp (8 slots, incl. S7 JIRA). Kit `2026-12-09_B2922R_SEAT-R444_oxpd2-records-rulings-vectors.md` (14305 bytes) and its `.measured` sidecar (stamp_check: 31 claims, 31 measured, rc 0). Seat `Datasec/OXPd2-R444`. Drafted after R443's READY (its STATUS last line read 17:01:05). Dry run on COPIES is clean: selftest 77 of 77, partition 0 with control 1, gather, words, check, build HOLD. The real records' sha256 were the same before and after (`shasum -c`, 17:17).

## AT THE HEAD
- **The 239-256 set is 18 PRs. They merged out of number order:** 243 and 244 merged before 242, and 255 and 254 before 253. The tool chains them by merge time (frozen). The parents are as GitHub reads them.
- **Merge-commit checks for 245-254 include cancelled runs**, and 246 still reads `not completed: rules` (17:16). They are recorded as read. One DERIVED history line blames the `cancel-in-progress` rule (Q-5).
- **C-85 already records the M577 discovery tree's Action/Security line.** My prior check caught it, so the firmware row cites C-85 (Q-4).
- **Item 140's "7757" is what R443 actually wrote** (premise held). The history line names 7757, 7761 and 7713. 7761 and 7713 are RELAYED from B2918.
- **VECTORS.md cites `PanelRoutes.cs:56` for the panel cookie. That line is a doc comment.** The item cites `PanelSignIn.cs:222` (no Max-Age, read at 898bfb32) instead.
- No merge after 276 at 17:16, and 0 open PRs.

## Decisions (each checked at source)
- **18 C-entries.** Words come from `kam_msgs.sh 150` (43 rows, double spaces kept), checked at the second. Each tap row is also checked for its card fragment and choice letter, and no card id goes into the text. The control row 14:02:16 must be present. Option and label texts are quoted from 10 pinned card dumps in my scratch `cards/`. Readings are written as the coordinator's.
- **2026-12-08 grouping:** 8 entries by topic. Not filed: 14:02:16 (the usage card, store scope Datasec/fleet), 14:03:00 and 18:23:28. Those are fleet operations, and the history entry names them (Q-2).
- **15 items:** F1-F3 of the gate of 276; 11 vectors in B2918's order, with V11 not filed; and N-CARD.
  - V01 frames the 3-choice change as a question for him.
  - V07-V09 name no coordinator path.
  - 391 is cited as a closed item.
- **Jira:** the tool derives the 11 Jira bodies from the items and scans them with the pinned b1785 `scan_jira` (clean). It searches first, and a hit is a STOP. It POSTs once per item and never retries, then reads each one back and compares. It refuses a second create. The `.env` is read only by b1785's transport at the seat's run.
- **Late merges** are accepted only from the five live lanes' branch prefixes (Q-3).
- **A title edge space is stripped.** A line break inside a title is a STOP. A title cut by GitHub at 120 characters ends ` ...`.

## Never run
- Any Jira request.
- The writes to the real records.
- The seat's whole flow.

## Could not read / not done
- The screenshots of 18:14:05 and 20:57:13. The 530035 error is RELAYED from the coordinator's reading.
- The store's 14:07:36 choice on the qr-carries card has no board tap row.
- cockpit/tmux pane state.
- The gates of 239-256.

## Deviations
- D1: one `kam_msgs.sh 150` read went to my scratch (`board150.txt`) before the lane copy.
- D2: card dumps from `decision_queue.sh show` are kept in scratch `cards/`, and the tool pins them.
- D3: one refused command used a `..` path; the hook blocked it and nothing was written.

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s515/d2922/)
- b2922r.py sha256 355e8cf15f691fa67ba89acf3fbed102f60e0367a6613580e810d1e6729a9831
- texts_b2922r.txt sha256 54c950fa21db41d214dc1c435183a668db41be4421dae9d822f5a58b36a68128
- Also: lane/ (dry lane with probes), dry/ (record copies), cards/, gather.out, check.out, build.out, selftest.out, hunks.out, partition.out, real_before.sha, tmp/ (selftest folders, never deleted).
