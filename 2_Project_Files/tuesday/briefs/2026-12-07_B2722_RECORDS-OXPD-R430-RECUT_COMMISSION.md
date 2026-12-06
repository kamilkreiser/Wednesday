# COMMISSION B2722 (Tuesday s455, Mon 2026-12-07): re-cut records kit B2718A (seat R430) so that it is true today and takes PR 216, X307, X308 and gate B2719

You are a read-only DRAFTER, one agent, one kit. Kit B2718A was never stamped or run. Tuesday s455 read it to line 230 and found it cannot be stamped:
1. Its line 17: `WRITE-DATE` is the fixed fill 2026-12-06 and "A write on another date than 2026-12-06 is refused". The seat runs on a later date.
2. Its frozen texts CT-214 (last paragraph), N-382, BL-KEYSTORE, H-NOTES and H-NOTDONE say that no device's button carries a panel key, or that the enrolment is not done. On 2026-12-06, after the kit was drafted, X307 made the M577's key and set `PanelKeySha256` on the mock server, and X308 registered the M577's button with the key. (Stamp checklist item 16.)

**Read whole first:** this file; `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/DRAFTER_RULES.md`; commission B2718 (`/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-06_B2718_RECORDS-OXPD-R430_COMMISSION.md`: its house rules bind you, with the changes here); kit B2718A and its report in the same folder; the stamp checklist `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/2026-11-18_the-kit-stamp-checklist.md`.

`<OXPd_2>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2` (single-quote it; READ-ONLY). Never cd; never /tmp; no az, ssh or docker; no Jira, GitHub or project write (GETs allowed under `GH_CONFIG_DIR='<OXPd_2>/4_Credentials/.gh-config'`); no mail, no board, no decision_queue.sh. Never read `<OXPd_2>/3_Access_Keys/`; no key value and no address in any text. The shell is zsh: quote every heredoc. Never edit B2718A or its tool: copy the tool into your scratch `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s455/d2722/seat-tools/b2722a.py` and adapt that.

**Facts read by Tuesday s455 at 05:41:24 (re-read):** main `89f9a3b54745131e1c96c8a56640d91e522d284e` (PR 216); open PRs 0; pins unchanged: BACKLOG `813db185c7d1637d`, CLARIFICATIONS `7550d4701f81a80c`, history `63e355b0284dd3ec`. Six other lanes of commission B2721 (same folder) are being drafted and may land before your seat runs: a moved main is a NOTE, as in B2718A, never a STOP by itself.

**CLOSED list for the new kit:**
1. Everything B2718A records (PR 214, PR 215, the 375 tick, the 382 note, R429's held history), with each text made true at the time of writing. Line numbers cited at c1226a92 may stay cited at that commit; a claim about the state NOW is read now.
2. PR 216 (X305, OXHR2 B2a): one C-entry in the same form, with gate B2719's verdict (`briefs/2026-12-06_B2719_verify/VERDICT.md`). Read which owed items it bears on (the sweep names 314, 303, 324) and tick or note each only as its own text holds at main. Findings F3 and F4: a new owed item or a note, your call stated per finding.
3. X307 and X308 (their STATUS files in `<OXPd_2>/1_Project_Definition/Briefs/`, 2026-12-06, kits B2717A and B2717B): one C-entry of what was done on the mock server and the M577, relayed as from their records. It says plainly that the dry run passed and that nobody pressed the button in the window: **nothing is proved at the printer by a person.** 382 stays open.
4. Item 389 re-scoped to what is true: one key was made and placed by hand for one device; whatever enrolment for every device is still unbuilt at main stays owed. 390 and 391 stand unless PR 216 changed them.
5. ONE history entry covering R429's writes and this pass's.
No Jira write, no code, README, register or design text, nothing of the B2721 lanes, no HPSM.

**Tool changes:** the write date is read from `date` at the seat's run, one date for the whole pass, and a pass that crosses midnight stops between writes with a stated resume. Extend STATE WORDS to the class that failed here: every phrase stating that something does not exist yet or has not been done (no device, not built, nothing writes, yet, waits on, until it lands) is a declared claim with the read that checks it, and the selftest plants B2718A's own "no device's button carries a key" and must refuse it. Keep the GET time limit and retry.

**Output:** kit `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2722A_SEAT-R430_oxpd2-records-prs-214-215-216-m577-key.md`, its `.measured` sidecar, report `.../2026-12-07_B2722A_DRAFTER-REPORT.md` (first line `STARTABLE: YES|NO - <one line>`, second line read-list bytes; then a table of each B2718A text: kept, changed and why, with the source line). STOP if a target exists. Aim for a kit under 60 KB: cut the narrative about how it was drafted, keep the texts, checks and steps. Run selftest, check, build and every write in prototype lanes against copies, and stamp_check.

**Reply** under 80 words: paths and bytes, STARTABLE, selftest and stamp_check results, Question count and any STOP-class one, what you found different from the facts above.
