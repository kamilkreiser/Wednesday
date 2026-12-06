STARTABLE: YES - after the stamp, once X309 and X313 have landed, X314 is READY and the hour is named
Read list: 71681 bytes before the stamp text (kit 20699)

# B2729 lane B, drafter report: seat X315, the printer path for the retest hour

**In short.** The kit, four small tools and the step sheet are ready to stamp. The seat makes no printer write. It needs at least 25 minutes between launch and the hour. One finding needs your eyes first: the server's sign-out call, and its scan start, will probably be refused by this printer.

## Finding: the server speaks an addressing version this printer refused
- `PanelSessionEnder.cs:55` (sign-out) and `Oxpd1PanelScanStarter.cs:44` (scan) build the printer client without naming a WS-Addressing version. The default is 2005/08 (`Oxpd1ClientOptions.cs:128`). Read at X309's first head `ec5d62a6`; X309 changes none of these files.
- The project's `history.md:448` records that the M577 answered 2005/08 with an empty HTTP 400, and 2004/08 with 200. That was a device information read. These two calls themselves are UNMEASURED.
- **Effect on the retest:** Part A (sign in, apps, OneDrive) does not use either call. Sheet step 10 (sign out) probably will not bring the home screen back at once, and the sheet says so. A scan from the panel would probably fail. The sheet asks for no scan; please do not add one.
- It probably needs a fix lane. I found no BACKLOG line naming it, by a search for the two version names and `EndUserSession` only.

## Files
| File | What |
|---|---|
| `briefs/2026-12-07_B2729B_SEAT-X315_oxpd2-m577-retest-hour-path.md` | the kit, 20699 bytes; `.measured` beside it |
| `<d>/step_sheet_template.md` | the sheet with slots, sha256 `974032d6869498554d64797e2aa179d52da1bfeac3fe8dc04a89ddc1694194de` |
| `<d>/step_sheet_PREVIEW.md` | the sheet as it reads with today's unlanded texts; for your reading, not for sending |
| `<d>/seat-tools/` | `m577_x315.py`, `probe_x315.py`, `watch_x315.py` (the seat's), `texts_x315.py` (yours) |

`<d>` = `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s460/d2729b`

## What you do at the stamp, in order
`<sha40>` is the commit X314 deployed. `<t>` = `<d>/seat-tools/texts_x315.py`, sha256 `6aa38274835324d92d763ed8f024bd6df8ff5bdf5f1af68f7cc24060fe6dddd1`.
1. Take the texts from the landed code: `env GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config' python3 -I -B <t> extract <sha40> <d>/expect.json`. It refuses when X309 or X313 is missing. I ran it on main `4e0ea180` and it refused, naming ten missing texts.
2. Fill the sheet: `python3 -I -B <t> sheet <d>/expect.json <d>/step_sheet_template.md '<day>' '<hour>' '<end>' <d>/step_sheet.md`. Every on-screen text comes from that file, so none is typed. Read the result whole: the sentences around the texts are mine.
3. `shasum -a 256 <d>/expect.json` goes into S8.
4. Fill S2 with X314's STATUS path and READY line. **The kit needs X314's last line to begin `READY B2729A-X314:` and to hold the first 12 characters of the sha.** Lane A's kit was not written when I finished, so please compare the two.

## Decisions the drafter made
- **The probe walks the sheet.** It adds the way back from Microsoft (as after Cancel), the new "How to sign in" page and the new sign-in-again page to X308's probe. The new return step also ends the sign-in the probe started.
- **The button check is a new read-only tool.** The lab tool can list buttons only inside a write command, and that command would register the button if it were missing.
- **The window counts from the moment the path is open,** about 10 minutes before the hour, because he began 6 minutes early last time.
- **A 5-second watch** replaces the 3-minute socket reads, which missed the printer's connections on 2026-12-06.
- **The time-out setting** is read without a sign-in first, as the page allowed on 2026-11-24.

## Questions (4; one STOP-class)
- **Q-1 (STOP-class, S3 must answer):** open the second forwarder with the window. Default yes. It differs from B2721E, which opened it just before the sign-out step and made him wait at the printer for a "go".
- **Q-2:** keep the sign-out steps although they will probably show the fault above. Default yes.
- **Q-3:** leave the printer's own Sign In (old Part B) off the sheet. Default yes: its last press showed a blank page (C-262), and no probe can send the printer's first call to that agent. His answer C-327 keeps both ways in the product; this only leaves one out of this visit.
- **Q-4:** window at most 45 minutes from the hour. Default yes.

## Minimum notice
X308: first clock 15:11:43, dry run passed 15:17:21, so 5 min 38 s. Its second opening: 17:09:50 to 17:10:42. Plus about 5 minutes to launch and read (ESTIMATE), 10 of open path and 4 spare: **25 minutes**. 45 or more leaves time to look at a failed dry run. X314's deploy time is not in this figure.

## WAIT LINES
The literals on which the seat needs you or waits for you:
- `HOLD X315: dry run passed, path closed, waiting for the hour` (inside a `WORKING:` line; ANSWER-1 can change the hour or say `START NOW`)
- `NEEDS KAM: PATH OPEN X315 until` (tell him the path is open; the sheet asks him to wait for that)
- `FOR TUESDAY NOW: the sign-out path is down; sheet steps 8 to 10 prove nothing`
- `FOR TUESDAY NOW: the printer path is down`
- `STOPPED: NEEDS TUESDAY`, `BLOCKED:`, `HANDOVER B2729B-X315:`, `READY B2729B-X315:`

ANSWER-2 carries his words and times, and `DONE`.

## Checked
- `stamp_check.py`: 28 of 28, exit 0. STOP pairs (path and sha256) hashed by program in the last pass: **6 of 6**. `expect.json` is the seventh; it exists only at the stamp.
- Selftests: `texts` 7 of 7, `probe` 15 of 15, `m577` 15 of 15, `watch` PASS. Mutants: 20 of 20 killed (`<d>/selftests-r2.out`). `watch` also ran over two sleeping processes.
- **Never run:** `probe`, `m577` and the second forwarder's use in this form against the real server or printer. The shape of the printer's button answer is taken from HP's schema as the product code writes it. X308's log hides the real answer, so a FAIL there may be the tool's fault; the seat stops and asks.

**Stamp checklist items:**
- **11, outside the frame:** THE GAPS name six things the printer sends or does that the probe does not.
- **13, rules against each other:** "no connection of your own in the window" against Step 7's re-open: no probe there. "Two reads of the M577" against Step 3: two. "One plain command per call" against the RECIPE's `/bin/sh -c`: the RECIPE's own form, as X308 ran it. The RECIPE's "did not start" STOP against Step 6: Step 6 wins for `azb-r` only.
- **14, REFUSE lines on a correct stamp:** on a mock-stamped copy the slot count is 0 and the last line passes. The X314 rule passes a ready line and refuses another sha and a `WORKING` line. The pane rule fires on X309, X310 and X313 if they are still open and S4 does not name them.
- **15, other lanes and who else can call:** the kit owns no repository path. While open, port 443 on this Mac serves the test server to the whole office network, as on 2026-12-06. The second forwarder lets anyone with send rights on `lab-to-site` reach the printer's port 7627; which identities hold that right was not read.
- **16, moved main:** the texts are read from S2's commit at the stamp. The source lines cited above are at `ec5d62a6`: read them again at S2.

## Different from the commission
- X308's READY line reads as relayed.
- The grant rows are at lines 10 and 19 of EXPIRING-GRANTS, as s455 said.
- The retest-hour card is open with no ruling. Its default, in its words: "Hold the setup as it is (button and server unchanged); reopen the path only when you name an hour." X314's new image changes the server before he names an hour, so that default no longer covers it. Please settle that before X314 is launched.
- X309's page text changed in its fix round. The preview uses its uncommitted working copy.

## Outside the fences
One short stand-in process named like azbridge ran for 6 seconds to test a `pgrep` pattern. A `cp` from X308's lane into my scratch was refused by the path guard; nothing was copied and I did not need it. Two small helper outputs are in the session scratchpad. DRAFTER_RULES allows two files; the commission also asks for the sidecar, the scratch tools and the sheet, and I followed the commission.
