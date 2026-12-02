# COMMISSION B2528 (Tuesday s368, 2026-12-03): kam_msgs.sh --fetch-attachments must not fetch 0 silently (ledger w=2: s359 2026-12-02, s367 2026-12-03)

**You are a tooling builder for Tuesday's OWN tree** (Opus). You may write ONLY: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_msgs.sh` (after a backup `cp -n` to `kam_msgs.sh.pre-1203-fetchsince`), and scratch under a NEW folder `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2528/`. Report: `/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tuesday/briefs/2026-12-03_B2528_REPORT.md` (first line `DONE B2528: <fire path proven|...> | <quiet path proven|...>` or `STOPPED: <why>`). No `cd`; never send stderr to /dev/null; no write to `dashboard-cloud/` (READ its `seat/get_files.py` header and argument parser only). **Before editing: `pgrep -fl kam_msgs.sh` must print nothing (never edit a running bash script); if it prints a process, wait 30 s and re-check, three times, then STOP.** No board post, no card, no mail. Read the ledger rows that ask for this: `/Volumes/Datasec_DEV/TUESDAY/0_Brain/learnings/_ledger_laptop_datasec.md` lines 19 and 37 (by `sed -n`).

## The defect (measured twice)
`kam_msgs.sh <n> --fetch-attachments <dir>` calls `get_files.py --ids <ids> --fetch <dir> --json` (line 66) WITHOUT `--since`/`--limit`. get_files.py lists files with a default cap over an OLDEST-first listing, so today's newest files fall outside the list: it printed `fetched 0 failed 0`, rc 0, and kam_msgs.sh printed nothing loud. `get_files.py --since <today's UTC start> --limit 1000` fetched them at once.

## The change (the smallest that closes both halves)
1. The fetch call passes `--since <the oldest SHOWN live row's minute, UTC, ISO 'YYYY-MM-DDTHH:MM'>` and `--limit 1000` (read get_files.py's parser first: use its real flag names; if it lacks either flag, STOP and say so).
2. After the listing, the script counts the attachments of the SHOWN rows (the att=N sum) and the files `fetched`; when fetched < that count it prints to stderr `kam_msgs: ⚠️  FETCHED <k> OF <N> ATTACHMENTS: <missing ids>` and exits 4 (after printing the messages, so the reader still sees them). rc 0 only when every attachment of the shown rows is fetched (or none was asked).
3. The header comment gains three lines naming this fix, its date and the ledger rows.

## Prove it (all in your report, each with the command and its output)
- `bash -n` on the edited script.
- **Fire path (the defect would be caught):** a run where at least one shown row has att>0 and the fetch cannot get it. Make this WITHOUT touching the live board: e.g. run with `KAM_LIVE_BASE` pointing at an unreachable or stub base, or by calling the counting part against a saved listing JSON in your scratch; say exactly how. Expect rc 4 and the warning line.
- **Quiet path:** `bash /Volumes/Datasec_DEV/TUESDAY/2_Project_Files/tools/kam_msgs.sh 30 --fetch-attachments '/Volumes/Datasec_DEV/TUESDAY/2_Project_Files/fleet/state/s368/d2528/fetch-real'` on the live board (this reads Kam's messages; it writes only into your folder): the rows within the last 30 include his 09:14:39 message with att=1 (the WorkPath document); expect it FETCHED and rc 0. Print the fetched file's NAME and byte size only (never its content).
- Run the unchanged script (the backup) the same way into a second folder and print its result, as the before/after control.
- The default call without `--fetch-attachments` (`kam_msgs.sh 2`) still prints the same two rows as the backup (diff of the two outputs: empty).
