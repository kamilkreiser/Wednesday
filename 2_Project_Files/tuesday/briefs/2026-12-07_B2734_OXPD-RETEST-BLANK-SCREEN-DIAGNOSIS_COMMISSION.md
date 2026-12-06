# COMMISSION B2734 (Tuesday s464, written 10:13:16 AEDT Mon 2026-12-07): why the M577 showed a blank screen at the retest. READ-ONLY DIAGNOSIS, Datasec/OXPd only.

## What happened (Kam on the live board, 10:11:52 AEDT, verbatim)
"I clicked the datasec icon.  Top bar was saying sign into your account.  after waiting nothing appeared on the screen and the printer went back to the Home Screen (no taps from me other than clicking the icon initially)"

## What Tuesday measured
- Seat X315's watch (`/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2729b-x315/logs/watch.txt`) and the forwarder log `.../logs/azb-2.azb.out`: a connection from the printer started 23:10:07 UTC (10:10:07 AEDT) and ended 23:10:23 UTC; a second started 23:12:07 UTC. Read those two files yourself.
- The dry run passed at 09:52 (X315 STATUS, `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/1_Project_Definition/Briefs/2026-12-07_B2729B_X315_STATUS.md`, PROBE3: PASS): the press POST to `/panel/entry` with an empty token, the serial and the key gave 302 to Microsoft. Its GAPS section lists what the probe does not copy from the printer. Read it.
- The test server runs OXPd main c3f26116 (seat X314 READY).

## The question
What did the server receive from the printer at 23:10:07 and 23:12:07 UTC, and what did it answer? Then: which code path produced that answer, and why the printer showed a blank screen. One leading cause with its evidence, other candidates ranked, and the smallest test that would tell them apart.

## How (read only)
1. The server's own log for 23:09:30 to 23:13:30 UTC. The VM, group, subscription and identity are the ones in `/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/.tools/b2730a-x314/gate/vm2729.py` (lines 70 to 76, and its dep module): the OXPd agent login with `AZURE_CONFIG_DIR=<project>/4_Credentials/.azure-oxpd2-sp`. Run `az account show` first; an authorisation error is reported, never worked round. At most THREE `az vm run-command invoke --command-id RunShellScript` calls, each a READ script you write (journalctl or docker logs of the suite's container for that window; list the containers first if you need the name). Each script prints request lines only: method, path, status, timing, and header NAMES. Never a header value, query string, body, cookie, token, key or serial: strip them in the script itself (sed) before anything prints.
2. The code at c3f26116 for the path the log shows (`src/Datasec.Suite.Panel/`, read by `gh api` GET under `GH_CONFIG_DIR=/Volumes/Datasec_DEV/!CODING/Datasec/OXPd_2/4_Credentials/.gh-config`, repo datasecau/OXPd_2).
3. The project's history and CLARIFICATIONS for the earlier blank page (C-262, 2026-12-04) and the 2026-12-06 failure: same cause or not?

## Not allowed
No write anywhere: no restart, no file change on the VM, no setting, no deploy, no repository write, no Jira, no board, no mail. No connection to the printer (192.168.8.157) and no azbridge: seat X315 holds the printer path until 11:05. No other Azure call than `account show` and the three run-commands. Nothing HP-facing. Never print or copy anything under `3_Access_Keys/` or `4_Credentials/`.

## Output
ONE file: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-07_B2734_DIAGNOSIS.md`, under 10 KB: BLUF (two sentences), FOUND (each line with its instrument), TESTED and NOT TESTED, the leading cause, the ranked others, the smallest next test, and whether a code change is needed before Kam tries again (and if so, which file). Last line `LAST READ: <clock printed by date>`. Reply to Tuesday in under 100 words. Speed matters: Kam is at the printer and the path closes at 11:05; aim for 15 minutes.
