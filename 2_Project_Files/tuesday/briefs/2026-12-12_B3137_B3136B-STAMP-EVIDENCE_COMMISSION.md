# COMMISSION B3137 (Tuesday s575, Sat 2026-12-12): stamp evidence for kit B3136B (seat X500, OXPd PART C)

You are a READ-ONLY verifier for Tuesday, the Datasec coordinator. Tuesday stamps kit B3136B from your evidence; you stamp nothing.

## Inputs (read whole)
- KIT: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3136B_SEAT-X500_oxpd-sunday-part-c-card-reader-registration.md`
- DRAFTER REPORT: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3136_DRAFTER-REPORT.md`
- TOOL: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/kit-tools-partc/`
- X465 STATUS: `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-12_B3135A_X465_STATUS.md`
- GRANTS: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/tasks/EXPIRING-GRANTS.md`
- Code: GitHub `datasecau/OXPd_2` at commit `ea74931e7177473824812344cb567f01b5911f17`, read ONLY with `gh api -X GET` under `GH_CONFIG_DIR='/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config'` (file content: `repos/datasecau/OXPd_2/contents/<path>?ref=<sha>`, base64).

## Rules
- READ-ONLY. Write ONE file only: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-12_B3137_STAMP-EVIDENCE.md`. Scratch goes in your own session scratchpad.
- Never write under `!CODING`. No git write verb, no az, no azbridge, no printer, no mail, no board, no pane. Never open `4_Credentials/.env` or `3_Access_Keys/`.
- Never `cut -c` a line you report on; a zero or absence needs a positive control from the same file.
- Clocks come from `date` in the same command. Mark each row MEASURED (you ran it now) or UNMEASURED.

## Jobs (one evidence row each: FOUND | TESTED | HOW)
1. **Tool pins.** Print sha256 and byte size of the four files in `kit-tools-partc/` and compare with the report's table. Run `TMPDIR=<your scratchpad> python3 -I -B <tool>/pc3136.py --selftest` and `... list` (read the tool's header first for the exact subcommand words). Quote each run's LAST line verbatim and its rc. Print `stamp3136.json` whole.
2. **Image.** Quote X465 STATUS's `PART A: READY` line whole (with its line number). Does its `datasec-suite-server:<sha12>` equal `stamp3136.json`'s `image`?
3. **Behaviour sentences (checklist item 3).** For EVERY file:line citation in the kit's WHY, THE TOOL and WAY BACK sections (for example `CardTapWiring.cs:167-187`, `Oxpd1RegisterCardReaderVerb.cs:71-72, :88, :106-137, :152-163, :169-172, :209-211, :241-245, :49-50`, `CardTapWiring.cs:23-24`, `Oxpd1CardTriggerHandler.cs:359`, `deploy/azure/README.md:33-35`): find the path in the tree at the commit, print the cited lines, and give a verdict: SUPPORTS, DIFFERS (say how), or NOT FOUND. List any citation you could not resolve.
4. **Slots and last line.** Count the 4-underscore slot marks in the kit with `/usr/bin/grep -c -E '_''_''_''_'` (expected 8), print `wc -c` and `tail -n 1`. Is there a line beginning `READ-WHOLE-BY-TUESDAY:`? (It is expected ABSENT before the stamp: just report it.)
5. **Who decided (checklist item 2).** Run `/usr/bin/grep -i -n -E 'product owner|ruling|ruled|Kam|decided|agreed'` over the kit. For each card id found, run `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/decision_queue.sh show <id>` and report its `client_project`, its state, and whether the quoted label matches the card word for word.
6. **Grant rows.** The kit's S1 says the rows are at lines 19, 21 and 23 of EXPIRING-GRANTS.md. Print the first 200 characters and the EXPIRES cell of the rows that actually sit at those lines now, and find by content the rows a PART C seat needs: the M577 printer grant (device runs, the card-reader registration) and the OXPd emulated-client / datasec-rd Azure grant. For each: its line number now, its EXPIRES cell, and whether it is SPENT, DEAD or past its date (today Sat 2026-12-12; Sunday 2026-12-13 is the run day). Say plainly if the printer grant covers a REGISTRATION WRITE on the M577 or only reads.
7. **REFUSE AT ONCE read as the seat will act (checklist item 14).** For each bullet in that section, say whether it would FIRE on a correctly stamped kit on Sunday at about 10:30 with X465 holding in W1. Measure what you can NOW on this Mac and say it is today's reading: `/usr/bin/pgrep -fl azbridge`, `/usr/bin/pgrep -fl 'Caskroom/azure-cli'`, `lsof -nP -iTCP:443 -sTCP:LISTEN` (control: `/usr/bin/pgrep -fl zsh`). Does `<project>/.tools/b3136b-x500` exist? Flag any bullet a correct state trips.
8. **Main moved? (checklist item 16).** Read OXPd_2 main's current sha by GET. If it is not ea74931e, list commits since, and whether any touched the files cited in job 3 or the server image.
9. **Outside the frame (item 11), one paragraph.** The tool's gate allows exactly one `-R lab-to-site` forwarder. Name three things on this Mac that could look like or interfere with that (another seat's azbridge, X465's own forwarder if it starts early, a stale process) and say whether the kit or tool covers each.

## Output
The evidence file: a BLUF of at most 8 lines (anything that would make Tuesday NOT stamp goes first), then one section per job. Its LAST line exactly: `STAMP-EVIDENCE B3137: DONE` or `STAMP-EVIDENCE B3137: INCOMPLETE <why>`.
