STARTABLE: YES - after the stamp (S1 to S7; Q-1 to Q-7 default-answerable). No OXPd2 pane live at drafting (MEASURED 11:53: cockpit and tmux show `tuesday` only); X347's kit S3 allows Datasec/OXPd2-R442. Kit 15.5 KB; stamp_check 45 of 45 claims measured.

# B2805 drafter report: seat R442, OXPd records (pull requests 236 to 238, the phone test, the product owner's words)

## Head
- The set by program (GET, every page of closed PRs, 11:51): merged after 235 = [236, 237, 238], count 3; control with 235 included 4. Main 94f0dd29. Matches Tuesday's expectation (236 -> 257208a8, 237 -> edf85d1e, 238 -> 94f0dd29). No open PR.
- 236: squash 257208a8, one parent 2272b752, tree b1fdfe51 = tree of the merged head 6263140 = tree of the gated head b07e86a8 (6263140 is X346's empty commit). 237: squash edf85d1e, one parent 257208a8; head 622de9e (empty, tree a21bde30 = 142a12a4's), cut from 2272b752, so file changes are compared: equal (3 files). 238: squash 94f0dd29, one parent edf85d1e; head ce736978 cut from 257208a8: changes equal (4 files). Merge-commit checks 7 of 7 success each. The head checks of 622de9e hold one cancelled windows run (19 of 20 success), which matches the run accepted as superseded.
- CodeQL on 6263140 and 622de9e now reads success, the same run X346 read as neutral (same start times). So GitHub updated the run in place. MEASURED and written into the cqwait item.
- Partition: R442 edits CLARIFICATIONS.md, BACKLOG.md and history.md only. X347's owned_x347.txt has 8 rows and none is a records file: overlap 0, planted control 1. X347's pane was not live at 11:53, and its STATUS has no READY line yet.

## Decisions (each checked at source first: 27 needles found on 0 lines of all three records)
- C-349 to C-352, his words only, with times from the live board (kam_msgs.sh rows matched to the second, 4 compared whole with their double spaces) and the cards' rulings. C-349: the v2 approval at 06:54:56 plus its note. C-350: the test reports at 10:52:34, 10:52:52 and 10:57:23, and his words at 11:01:13. C-351: the six-digit tap at 11:26:28 and the 11:30 email, which Tuesday read as superseding the tap. C-352: the access-reads tap at 11:26:33 and X348's DERIVED result, relayed. I wrote "The coordinator's reading" instead of "Tuesday's reading" because the scanner refuses the name.
- Ticks: 306 (236 landed, R441's drafted form, reworded for the empty-commit head), 152 (U09, the code half), 313 (L02, the last open part).
- Evidence lines: 392 (237's link) and 155 (238's README wording; the close stays Tuesday's call). Addition under 376: gate F1, README.md line 352 contradicts the item's two other causes; the item stays open.
- New items 419 to 423: DA15 (with gate I5's port-race cause, DERIVED), access refused (DERIVED: account not in tenant ec01829b; F1 re-test with the lab user), the flicker (RefreshMeta at PhoneSignInPage.cs:67; the lane is named by what it does, because seat ids are scanned out; not ticked), the QR link (AADSTS165000; B2804 section 0: verification_uri_complete not supported), the cqwait wording.
- History only: gate on 238, I1 to I4 and I6.

## Questions (defaults in the kit)
- Q-1: tick 152 and 313 (alternative: evidence only).
- Q-2: 155 gets evidence only (alternative: tick).
- Q-3: 376 stays open with F1 added (alternative: tick it and file F1 as a new item).
- Q-4: gate Infos to the history.
- Q-5: the email is RELAYED.
- Q-6: the cqwait item goes in OXPd's BACKLOG.
- Q-7: another merge after 238 is a STOP. The flicker item says "in flight"; if X347 lands first, the kit needs a redraft.

## Never run
- The write against the real records and the seat's whole flow.
- Run by the drafter: selftest 65 of 65 PASS; partition; gather (GET); words (board, 3 cards); check, build, then write CLAR/BACK/HIST, cmp and manifest on COPIES in <d>dry/. The real records' sha256 were equal before and after.

## Could not read / not done
- His 11:30 email itself: the mailbox needs credentials. It is quoted from Tuesday's 11:31 note line and the six-digit card's delivered_artefact, which match each other.

## Files (scratch /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s482/d2805/)
- b2805r.py sha256 2b6a9a9b33933a47d06f8cdd8d023a596e57103f4f6b43b1d1511fa8d27c17b8
- texts_b2805r.txt sha256 705ab172d6b250d74c00aa09194be4ae231ec4bc9468984536e69461ad7c80dc
- Kit /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-08_B2805R_SEAT-R442_oxpd2-records-prs-236-238.md, with .measured.
- GET copies main/, dry run dry/, gather.out, check.out, selftest.out, rulings.txt, board.txt, card_*.txt; the selftest temp folders are left in tmp/ (never deleted).
