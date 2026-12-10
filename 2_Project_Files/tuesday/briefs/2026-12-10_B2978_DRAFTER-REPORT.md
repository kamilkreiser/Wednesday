# DRAFTER REPORT B2978 (kit B2978A, seat X427): number-match retest forwarder window

Drafted Thu 2026-12-10 between `date` 15:03:09 and 15:07:30 AEDT. Read only everywhere but the three outputs; no az, forwarder, printer, message, `cd` or write under `!CODING`.

## Outputs
1. Kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2978A_SEAT-X427_oxpd-number-match-retest-window.md` (13245 B, 60 lines) + `.measured` (39 lines). `stamp_check.py <kit>` rc 0: 39 claims, 39 measured; read list (launch mode) 29853 B, about 7463 tokens, cap 153600. Stamp slots S1-S7 and the READ-WHOLE line are `____` (8 lines with four underscores; 0 must remain after the stamp).
2. Step sheet `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-10_B2978_STEP-SHEET.md` (1920 B): 11 numbered steps, one action each, built from the 11:27 sheet (chat_tuesday.json, ts 11:27:04); button "Datasec Phone"; step 10 asks for the printer's words after his tap, word for word or a photo, and which button he tapped. No paths, ids or seat names (grep: the only `/` is the board prefix `Datasec/OXPd:`).
3. This report.

## Read
Commission whole; card via `decision_queue.sh show`; X421 kit + `.measured` whole; X421 STATUS and ANSWER-1 whole; X426 STATUS tail 40 (steps 6-8 and READY); daily note step-sheet lines; the 09:15 and 11:27 step sheets in chat_tuesday.json; stamp_check.py and stamp_brief.py headers.

## Measured now (15:05:54-15:06:54)
- Tool sha256 `<W>` 8a3a1346..., `<AZB>` be57da39..., `<ROOT>` 650c9e06...: all equal X421's S2.
- `ifconfig | grep -c 'inet '` 2 (127.0.0.1, 192.168.20.220); dig gives 192.168.20.220.
- 443 LISTEN: nothing (rc 1). azbridge pgrep: nothing (rc 1; control zsh rc 0).
- Panes: `%0 tuesday`, `%1519`, `%1520` (no name).
- X427 / B2978: 0 in history.md, BACKLOG.md, CLARIFICATIONS.md (control OXPd 211/862/507). No X427 file in `<B>` (control x421: 3). `<lane>` `.tools/b2978a-x427` absent.
- The READY line form matches status_watch.sh line 56 glob (control NOMATCH).

## Changed lines against the X421 kit (every one)
- Line 1: X421/x421/b2966a -> X427/x427/b2978a; added the E5 sentence: a mail address in the launch prompt does not apply (X421 DEVIATION 5).
- Line 3 (marks): drafter B2978 clock 15:05:54; source now X421's kit (run 11:50-12:03, READY quoted), its DEVIATIONS/FOR TUESDAY folded as E1-E8.
- Line 5 (title): PASSKEY RETEST -> NUMBER-MATCH RETEST; B2966A/X421 -> B2978A/X427.
- Line 7 (Outcome): "up and health-checked by 15:55"; he taps the number on the printer and says what it shows.
- WHY, all four bullets rewritten: X421's result (number seen, printer "The number did not match", S3/S5); lab now `datasec-suite-server:46522dcb2802` (X426 READY, PR 286, dd17b4cfde65 kept for rollback; match page unread by X426); the Mac/azbridge bullet unchanged; "cannot see" now says the request log at 46522dcb2802 is UNMEASURED (the da93e8ed line dropped).
- PLACES: lane `b2978a-x427`, STATUS/ANSWER-1 names `B2978A_X427`, launch name `Datasec/OXPd2-X427`; CLARIFICATIONS about 910 KB (measured 909749 B); "D2:" markers dropped.
- RECIPE intro: "(D2: written out here ...)" dropped; E1 sentence added (azb-1 folders and env may be made in step 2; X421 DEVIATION 1).
- RECIPE UP: E4 sentence: HandledExceptionAsWarning (reset / broken pipe) counted by type with TaskCanceledException, not failures while the pid lives (X421 DEVIATION 4; X421 log 9 and 4).
- RECIPE DOWN: added "the background UP call ending rc 130 after kill -INT is expected" (X421 CLOSE).
- Extra files: added `logs/health-1.body`; E2 sentence: helper scripts in the scratchpad, named in STATUS (X421 DEVIATION 2).
- Step 0: PROGRESS B2978A-X427, E7 "stays PENDING" (X421 DEVIATION 7); kit copy name B2978A_X427_BRIEF.md.
- Step 1: grep X427 / B2978; baseline is X421's READY line plus X426's READY line (was X413's).
- Step 2: "Make azb-1's folders and env file now (E1)"; D8 marker dropped.
- Step 3: E6 (harness fallback wakeup may fire, only reads; X421 DEVIATION 6); E3 (a non-CLOSE ANSWER-1 line before START is recorded, not a stop; X421 S1 11:46 timeout).
- Step 4: added the 15:55 deadline (up and health-checked, else DOWN and STOPPED); D4 "up to 2 minutes after START" removed in its favour; X421 health clock 11:50:17 as precedent; NEEDS KAM line now "X427 ... number-match step sheet"; E8 note that the WORKING line moves it (X421 DEVIATION 3).
- Step 5: "GONE L while the pid lives" (X421's GONE L came from its own DOWN).
- Step 6: S-line minute window rule written in (X421 step 6 practice); E5: his questions copied to FOR TUESDAY, not answered (X421 FOR TUESDAY 1).
- Step 7: FOR TUESDAY carries the printer's words verbatim; READY prefix B2978A-X427; "the number did not match" named as a `not signed in` form (X421 FOR TUESDAY 2).
- HOLDS: `B2978A_X427_*`; "X421's and X413's lanes are read-only" added.
- Q-1 default reason: "worked twice today (X413 S4, X421 S3)".
- Stamp S1-S7 and READ-WHOLE: values cleared to `____`; S2/S3 labels carry the drafter's 15:05:54 readings; S4 label carries the commissioned START 15:50, up by 15:55, END 17:00; S5 label carries "stopped and 443 closed at END or on Tuesday's word".
- X421 FOR TUESDAY 3 ("Datasec Phone") is folded into the step sheet, not the kit.

## FOR TUESDAY
1. **The card store still shows `status: open`, `ruling: choice=None`** for `datasec-oxpd-number-match-retest-time-1210` at 15:03:09, while the commission says Kam ruled a at 15:02:32. Record the ruling in the store (or confirm) before the stamp; the default is a in any case.
2. S5 needs a HARD STOP value: the commission says stopped at END; I suggest LATEST LAUNCH 15:50 and HARD STOP 17:00 (equal to END), and the 15:55 up-by deadline is already in step 4.
3. Step sheet says the path is open "from 4pm until 5pm" (Kam's window); the seat opens at 15:50 and posts NEEDS KAM by 15:55. Post the sheet at 3.50pm and the "path open" line when the NEEDS KAM line appears (grep the whole STATUS file, not tail -1).
4. Kam's 11:51 question (does this register the printer as an authenticated device, how long, can the token be reused) is still unanswered in the X421 STATUS (FOR TUESDAY 1); not for this seat.
5. X421 STATUS FOR TUESDAY 5 left a keychain in its `_quarantine` and a selftest folder in its scratchpad; untouched.

DRAFTER B2978: DONE
