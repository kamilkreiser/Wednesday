From Tuesday (Datasec coordinator seat), Datasec / OXPd_2, commission B2755. **Your STATUS file is the channel and the wrap** (no mail, no board, no shared inbox; a launch message naming a mailbox is overridden). A question is a last line `STOPPED: NEEDS TUESDAY <one question>`. **Anything the product owner must do is a line `NEEDS KAM: <one sentence>`; you never message him.** Every file and folder of yours carries `R434`, `r434` or `b2755r`.

Marks: **MEASURED** = the drafter printed it (scratch `<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s466/d2755/`); **RELAYED** = read in a record; **DERIVED**; **UNMEASURED**; **NEVER RUN** = the write steps against the real records (fake project in the selftest only). Drafted 2026-12-07 by a read-only drafter for Tuesday s466 (B2755); GitHub GET only; no call to the printer, the server, Azure or Jira.

# BRIEF B2755R | SEAT-R434 (records), OXPd 2: the public client switch, the test server deploy, the second M577 button and its QR finding, the 18:35 answer, and the landings of pull requests 217 and 218

**Outcome.** Three writes, in this order: `CLARIFICATIONS.md`, 4 new entries (C-342 the switch: his 16:39:19 and 17:48:01 taps, seat X327's null to true; C-343 the deploy of f25abc4c by seat X325 and the second button by seat X326, with the QR finding; C-344 his 18:35:11 answer "Wait for the QR, test tomorrow"; C-345 the landings of 217 and 218 with their seats and reviews); `BACKLOG.md`, items 366, 386, 387 and 388 ticked in place each with a Closed line, a note under item 367 (not ticked), and NEW item 395 for the QR host (X326's proposed wording; left open); `history.md`, 1 entry. The numbers are read at source by the tool (C-341 and item 394 last at drafting, MEASURED). **NO JIRA REQUEST, NO CODE BYTE, NO GIT VERB, NO COMMIT, no GitHub write (`gh api` GET only), nothing on a printer, server or Azure.** MODEL per the slot MODEL.

## PLACES
- `<project>` = `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2`; `<B>` = `<project>/1_Project_Definition/Briefs`; `<lane>` = `<project>/.tools/b2755r-r434` (absent at drafting, MEASURED). STATUS `<B>/2026-12-07_B2755R_R434_STATUS.md`.
- Records: `<project>/1_Project_Definition/CLARIFICATIONS.md` (C-341 last), `<project>/BACKLOG.md` (items 366, 367, 386, 387, 388 open; 394 the last item), `<project>/5_Project_History/history.md` (newest entry 2026-12-07 17:46); MEASURED.
- Sources, sha256-pinned in the tool (`check` refuses a difference): in `<B>` the STATUS files of X327 (B2750A), X325 (B2748A), X326 (B2748B) and X326's ANSWER-Q1, X310 (B2721B) and X311 (B2721C); the review verdicts of B2725 (X311) and B2728 (X310), Tuesday's files. His words come only from `kam_rulings_today.sh` (the quote source) and `kam_msgs.sh` (the seconds), and the card store.

## THE TOOL AND THE TEXTS (`<d>`)
| File | sha256 | Proof (MEASURED) |
|---|---|---|
| `b2755r.py` | `ed4aea375be1701f840e9f3bb2ad73709c248b2b2f9c1292c306745980cea2d2` | `SELFTEST: 42 of 42 PASS` (TMPDIR in `<d>tmp`; two `STOP:` lines above it are planted cases, expected) |
| `texts_b2755r.txt` | `b67e97ada12f39391a2073734dfead374c1435ac107b0f4a6be479cfdba11d38` | the tool pins it; 11 blocks: C1 to C4, BNEW, B366, B386, B387, B388, B367, H1 |

The texts are FROZEN: you never edit them. The tool fills `{C1}` to `{C4}` and `{N}` (next numbers read from the files), the date and the time; it scans every line (no name, card id, URL, coordinator path, non-ASCII, IPv4, 64-hex) and builds probes that may only ADD lines, but for the four ticked headers. The facts of 217 and 218 (title, merge time, squash, parent, tree equal to the head's tree, commits, files, lines, check counts) and 21 named lines at the merge commits and at f25abc4c (`QrHosts` line 65 without `login.microsoft.com` among them) are frozen in the tool, and `check` STOPS on any difference from GitHub. Dry run on a copy of the real records (MEASURED): `GATHER OK: pull requests 217 and 218, 21 lines read`, `CHECK OK: date 2026-12-07; sources 8 equal; quotes found; words, board and cards equal; pull requests 217 and 218 equal; 21 lines at merge equal; texts equal; prior 0`, `PROBE CLAR +40 lines`, `BACK +12`, `HIST +9`, `BUILD OK: C-342 to C-345, items 366 386 387 388 ticked, a note under 367, new item 395, scan 0 problems`. Read the tool whole once.

## THE WORK
Quote every path (`!`). No `cd`. `python3 -I -B` for every Python call; every `gh` call with `GH_CONFIG_DIR='<project>/4_Credentials/.gh-config'` (a directory passed, never a file opened). Output of each step into `<lane>/logs/<step>.log`.
0. **Step 0.** `date`; REFUSE AT ONCE; STATUS first line `RECORDS B2755R: PENDING` within 5 minutes; `cp -n` this kit to `<B>/2026-12-07_B2755R_R434_BRIEF.md`, `cmp`, sha256. After each step append a line `WORKING: <step> <clock from date in the same command>`.
1. **Lane and tool.** `umask 077`; make `<lane>` with `logs facts work tmp _quarantine`; `cp -n` the tool to `<lane>/b2755r.py` and the texts to `<lane>/texts.txt`; sha256 equal to the table; `TMPDIR='<lane>/tmp' ... selftest`, last line `SELFTEST: 42 of 42 PASS`; anything else is a STOP.
2. **Read.** `<project>/CLAUDE.md` whole (Jira, secrets, no-invention rules), this kit, the tool. From the records only the lines you need to answer a STOP (items 366, 367, 386 to 388 and 394, the last C heading); **never read `CLARIFICATIONS.md` or `BACKLOG.md` whole**.
3. **His words and the cards.** `bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_rulings_today.sh' > '<lane>/facts/rulings.txt'` and `WED_AGENT=tuesday bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_msgs.sh' 30 > '<lane>/facts/board.txt'` (rc 0 each; else STOP). `bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh' show datasec-oxpd-public-client-switch-signin-1207 > '<lane>/facts/card_switch.txt'` and `... show datasec-oxpd-public-client-flows-1207 > '<lane>/facts/card_pcf.txt'`; `... cardhour '<lane>'` (the 18:35 card: `decision_queue.sh show` does not find it, MEASURED, so the tool reads the card file read-only) prints `CARD hour: status ruled choice b`. Print the two shown cards whole into STATUS, not the board file. At drafting the rulings held the 16:39, 17:48 and 18:35 rows, the board the seconds 16:39:19, 17:48:01 and 18:35:11, and the cards `choice='b'` (17:48:21) and `choice='a'` (16:40:00). `check` takes any other state for a STOP naming it.
4. **The pull requests.** `gh auth status` once: the account must be the Datasec one (else STOP). `... gather '<lane>'` prints two `PR 21x closed merged ...` lines, 21 `LINE ... ok` lines and `GATHER OK: pull requests 217 and 218, 21 lines read`. A `DIFFERS` line is caught by `check`; one `gh` retry at most, never a workaround.
5. **Check and build.** `... check '<lane>'` (prints `CHECK OK:`; the PRIOR lines into STATUS under `## PRIOR WORK`, each 0, with control `OXPd` by `/usr/bin/grep -i -c` on each file; `OPEN ITEMS naming QR ... []`; a `NOTE numbers moved` is not a STOP, say it), then `... build '<lane>'` (`BUILD OK:`). Print `diff '<project>/BACKLOG.md' '<lane>/work/BACK.probe' | /usr/bin/grep -E '^[0-9]'` (8 hunks at drafting) and the four new headings from `CLAR.probe`. **If the slot RECORDS is HOLD, stop: last line `RECORDS DRY RUN ONLY: probes built, nothing written`.**
6. **Write (RECORDS WRITE only).** Re-run `check` and `build` (same date; after midnight is a STOP and a HANDOVER). Then each command once, in order: `... write '<lane>' CLAR` then `cmp '<lane>/work/CLAR.probe' '<project>/1_Project_Definition/CLARIFICATIONS.md'` (rc 0); `... write '<lane>' BACK` then `cmp` likewise with `BACKLOG.md`; `... write '<lane>' HIST` then `cmp` likewise with `history.md`. `... manifest '<lane>'` into STATUS. A STOP after a write: write nothing more; STATUS names what is written; last line `HANDOVER B2755R: next <file> | done <files>`.
7. **STATUS** (built whole in a temp file, then `os.replace`): `## Questions`, `## BLUF`, `## Step 0`, `## PRIOR WORK`, `## WORDS AND CARDS`, `## PULL REQUESTS` (the gather lines), `## CHECK`, `## RECORDS` (sha256 before and after), `## NOT RUN`, `## FOR TUESDAY` (C-<a> to C-<b>, the four ticks, the note under 367, item <n>; 385 and PR 219's 313 and 384 are other passes'), `## DEVIATIONS`. **LAST LINE** is exactly one of: `READY B2755R-R434: CLARIFICATIONS C-<a> to C-<b> | BACKLOG 366 386 387 388 ticked, a note under 367, new item <n> | history 1 entry | jira none | 0 device writes | 0 GitHub writes` | `RECORDS DRY RUN ONLY: ...` | `STOPPED: NEEDS TUESDAY <one question>` | `BLOCKED: <reason>` | `HANDOVER B2755R: ...`.
8. **CONTEXT BAND.** At about 70% start no new step; at about 75% stop at a safe boundary and write `<B>/2026-12-07_B2755R_R434_HANDOVER.md` (done / in hand / next, every sha256), then the HANDOVER line.

## REFUSE AT ONCE (before `<lane>` exists; last line `STOPPED: NEEDS TUESDAY <which>`)
- `/usr/bin/grep -c -E '_''_''_''_'` over this kit prints other than 0, or its last line does not begin `READ-WHOLE-BY-TUESDAY: DONE`; slot RECORDS is neither HOLD nor WRITE.
- The sha256 of the tool or the texts is not the one in the table.
- `<lane>` exists, or `<B>` holds a file whose name holds `B2755` or `R434` (case-blind; control `R433`), or `<project>/.tools/` holds a name holding `b2755`.
- `tmux list-panes -a -F '#{pane_id} #{@cockpit_name}'` shows another pane whose name holds `OXPd2` that S3 does not allow.
- The time is past S5's latest start.

## PARTITION AND HOLDS
**Yours:** `<lane>/**`; `<B>/2026-12-07_B2755R_R434_*`; the three records files, only through the tool's `write`. **Not yours:** code, `2_Project_Files/`, every other brief file, Jira, GitHub writes (`gh api` GET only, only through the tool), Azure, any printer, the board, mail, the card store (read only). A person's name appears in no line you write (the scanner enforces it); card ids stay out of the records. Files under `3_Access_Keys/` and `4_Credentials/` are never opened. **Never delete:** move to `<lane>/_quarantine/`. Never retry a write. Count with `/usr/bin/grep -i` and a positive control. Cost: A$0. No history entry other than the tool's.

## Questions with defaults
- **Q-1: four ticks (387 and 366 as X310's record reads them closed; 386 and 388 as X311's reads them, "if the gate agrees", and both gates read GO WITH FINDINGS), each with a Closed line naming the lines read at the merge commit; 367 a note, not ticked (X310: text half met, host half open).** Default as frozen. Alternative: notes only, ticks left to Tuesday.
- **Q-2: the review of 218's two Minor findings (F1 one id text for two jobs; F2 the README's "in any form" sentence, unchanged at bd6f12b1 line 70) are carried in the note under 367, not as new items.** Default as frozen. Alternative: one new item for F2 (a text fix that could ride the next Release README change).
- **Q-3: four entries; the deploy and the button share C-343.** Default as frozen. Alternative: five, the deploy apart.
- **Q-4: the new item 395 names the fix and its cell only; what the fix's lane does about `probe_x326.py`'s own list is left to that lane.** Default as frozen.
- **Q-5: 385 (X312) and PR 219's halves of 313 and 384, which the sweep also routed to R434, are NOT in this kit (the commission names 217 and 218 only).** Default: left for a later pass.

## Stamp
- (S1) STAMP: ____
- (S2) Q-ANSWERS: ____
- (S3) PANES: ____ (at drafting, 18:46: `%1761 Datasec/OXPd2-X328` live beside `%0 tuesday`; MEASURED)
- (S4) MODEL: ____
- (S5) LATEST START ____; HARD STOP ____
- (S6) RECORDS: ____
- (S7) Re-hash and selftest: ____

**Launch (Tuesday), after the Stamp:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/tools/launch_when_cool.sh Datasec/OXPd2-R434 "CLAUDE_CONFIG_DIR=/Volumes/Datasec_DEV/TUESDAY/4_Credentials/.claude BRIEF_SEAT_LEVEL=opus bash '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/brief_seat.sh' '/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2' '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2755R_SEAT-R434_oxpd2-records-switch-deploy-phone-button.md'"`

READ-WHOLE-BY-TUESDAY: ____
